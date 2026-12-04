import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore

# 🌟 这里改成了调用阿里云百炼的真实向量模型
from langchain_community.embeddings import DashScopeEmbeddings

# ==========================================
# 1. 读取环境变量 & 初始化模型
# ==========================================
api_key = os.environ.get("DASHSCOPE_API_KEY")
base_url = os.environ.get("DASHSCOPE_BASE_URL")
model_name = os.environ.get("DASHSCOPE_MODEL", "qwen-plus")

llm = ChatOpenAI(
    model=model_name, api_key=api_key, base_url=base_url, temperature=0.1, streaming=True
)

# ==========================================
# 2. 读取本地知识库并切分 (RAG 的核心第一步)
# ==========================================
print("📚 正在加载本地知识库 faq.txt...")
with open("faq.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

# 将长文本切分成小段，方便 AI 阅读
text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
docs = [Document(page_content=raw_text)]
splits = text_splitter.split_documents(docs)

# ==========================================
# 3. 初始化真实向量库 (RAG 核心：文本向量化)
# ==========================================
# 使用百炼的 text-embedding-v3 模型将文本变成向量
embeddings = DashScopeEmbeddings(
    model="text-embedding-v3",
    dashscope_api_key=api_key
)
vectorstore = InMemoryVectorStore.from_documents(splits, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 1})  # 每次检索最相关的1个片段

# ==========================================
# 4. 定义 Prompt
# ==========================================
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "你是一个专业的电商智能客服助手。请根据以下提供的参考信息回答用户问题：\n\n{context}\n\n如果参考信息里没有答案，请直接说“抱歉，我暂不清楚这个问题”，不要自己编造。"),
    ("placeholder", "{chat_history}"),
    ("human", "{input}")
])

# ==========================================
# 5. 对话循环
# ==========================================
chat_history = []
print("\n🤖 智能客服（带知识库）已上线（输入 '退出' 结束对话）")

while True:
    user_input = input("\n👤 你: ")
    if user_input.lower() in ["退出", "exit", "quit"]:
        print("🤖 客服: 感谢您的咨询，再见！")
        break

    # 🌟 RAG 核心第二步：根据用户问题，去本地知识库检索相关片段
    retrieved_docs = retriever.invoke(user_input)
    context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

    # 打印一下检索到了什么（让你直观看到 RAG 的工作原理）
    print(f"\n[系统后台：已从知识库中检索到 {len(retrieved_docs)} 条相关片段]")

    chain = prompt | llm | StrOutputParser()
    print("🤖 客服: ", end="", flush=True)
    full_response = ""

    try:
        # 将检索到的知识库内容和用户问题一起发给大模型
        for chunk in chain.stream({
            "context": context_text,  # 注入知识库内容
            "chat_history": chat_history,
            "input": user_input
        }):
            print(chunk, end="", flush=True)
            full_response += chunk
        print()

        chat_history.extend([HumanMessage(content=user_input), AIMessage(content=full_response)])

    except Exception as e:
        print(f"\n❌ 发生错误: {e}")