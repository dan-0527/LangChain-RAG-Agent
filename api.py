import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_chroma import Chroma

app = FastAPI(title="电商智能客服 API")

# 解决跨域问题
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. 配置模型
api_key = os.environ.get("DASHSCOPE_API_KEY")
base_url = os.environ.get("DASHSCOPE_BASE_URL")
llm = ChatOpenAI(model="qwen-plus", api_key=api_key, base_url=base_url, temperature=0.1)

# 2. 加载向量库 (确保左侧项目里有 chroma_db 文件夹)
embeddings = DashScopeEmbeddings(model="text-embedding-v3", dashscope_api_key=api_key)
vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})


class QueryRequest(BaseModel):
    question: str


# 3. 核心问答接口
@app.post("/ask")
async def ask_question(request: QueryRequest):
    user_input = request.question
    docs = retriever.invoke(user_input)

    # 提取内容并拼接
    context = "\n\n".join([d.page_content for d in docs])

    # 🌟 提取来源文件（核心）
    # 这里的 get("source", "本地知识库") 保证了就算没有元数据，也会显示"本地知识库"
    sources = list(set([doc.metadata.get("source", "本地知识库") for doc in docs]))

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "你是一个专业的电商智能客服。请根据以下信息回答用户问题：\n\n{context}\n\n如果不知道，请直接说不知道，不要编造。"),
        ("human", "{input}")
    ])

    chain = prompt | llm | StrOutputParser()
    answer = chain.invoke({"context": context, "input": user_input})

    # 返回给前端的数据
    return {"code": 200, "answer": answer, "sources": sources}


# 4. 托管网页
@app.get("/")
async def read_index():
    return FileResponse("index.html")