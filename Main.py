import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader

# ==========================================
# 1. 环境与模型初始化
# ==========================================
api_key = os.environ.get("DASHSCOPE_API_KEY")
base_url = os.environ.get("DASHSCOPE_BASE_URL")

# ==========================================
# 2. 读取本地知识库并切分
# ==========================================
print("📚 正在加载本地知识库 faq.txt...")
loader = TextLoader("faq.txt", encoding="utf-8")
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
splits = text_splitter.split_documents(docs)
print(f"✅ 文档切分完成，共生成 {len(splits)} 个文本片段。")

# ==========================================
# 3. 构建 Chroma 向量库
# ==========================================
embeddings = DashScopeEmbeddings(model="text-embedding-v3", dashscope_api_key=api_key)
persist_directory = "./chroma_db"

# 强制重建（防止你有旧的空库）
print("🧠 正在重新构建本地 Chroma 向量库...")
vectorstore = Chroma.from_documents(
    documents=splits,
    embedding=embeddings,
    persist_directory=persist_directory
)
print("🎉 向量库构建完成！你可以关闭这个程序，去运行 api.py 了。")