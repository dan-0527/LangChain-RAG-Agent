项目简介
本项目是一个基于 LangChain 框架与通义千问大模型开发的智能问答 Agent。针对企业内部文档检索效率低的问题，实现了从文档解析、向量化存储到 RAG（检索增强生成）检索问答的完整闭环。通过构建本地私有知识库，解决了通用大模型缺乏企业垂直领域知识以及容易产生“幻觉”的痛点，实现了私有知识的高效提取与精准问答。

🛠️ 技术栈
核心语言: Python 3.10+

核心框架: LangChain 1.x

大语言模型: 通义千问 (qwen-plus) / OpenAI 兼容接口

向量数据库: ChromaDB (本地持久化存储)

文档解析: PyPDFLoader / Docx2txtLoader / TextLoader

Web 框架: FastAPI + Uvicorn

交互体验: astream_events 实现 Token 级流式输出

✨ 核心功能
多格式文档解析：自动识别并解析 .pdf、.docx、.txt 等格式的企业文档。

持久化向量检索：使用 Chroma 向量数据库进行本地持久化存储，避免重复计算 Embedding，降低 API 调用成本。

引用溯源与防幻觉：检索出的内容自带来源文件标签（Metadata），并在 Prompt 中严格约束模型依据上下文作答，有效降低大模型的“幻觉”问题。

多轮对话记忆：支持 ChatPromptTemplate 与消息历史缓存机制，使 Agent 能结合上下文理解用户追问意图。

企业级 API 封装：使用 FastAPI 将 Agent 核心逻辑封装为 RESTful API 接口，方便前端或其他业务系统进行调用对接。
