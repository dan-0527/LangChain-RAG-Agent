# 🛒 电商智能客服 Agent - 项目演示 (Demo)

## 📌 项目简介
本项目是一个基于 LangChain 框架与通义千问大模型开发的智能问答 Agent。针对电商业务场景，实现了从本地文档解析、向量化存储、RAG 检索到 Web 前端交互的完整闭环。彻底摆脱了可视化平台的依赖，具备高度可定制性与工程化基础。

---

## 🎯 核心功能演示

### 1. RAG 知识库精准检索与来源溯源
当用户询问具体的业务规则时，Agent 会自动在本地知识库（`faq.txt`）中进行语义检索，并严格依据检索到的上下文进行回答，同时在底部标注来源，有效降低大模型“幻觉”。

![退换货政策演示](./退换货.png)

### 2. 多轮对话与上下文记忆
系统支持结合上下文理解用户的追问意图。无论是在命令行终端（支持打字机流式输出）还是 Web 网页端，都能保持流畅的多轮交互体验。

![Web端多轮对话演示](./erji.png)

---

## 🛠️ 技术栈与实现架构

- **核心语言**：Python 3.10+
- **核心框架**：LangChain 1.x
- **大语言模型**：通义千问 (`qwen-plus`) / OpenAI 兼容接口
- **向量数据库**：ChromaDB (本地持久化存储)
- **文档解析**：`TextLoader` (支持拓展 PDF/Word 解析)
- **Web 服务**：FastAPI + Uvicorn
- **前端界面**：原生 HTML + CSS + JavaScript

**底层逻辑链路**：
`本地文档 (faq.txt)` -> `RecursiveCharacterTextSplitter (语义切分)` -> `DashScope text-embedding-v3 (向量化)` -> `ChromaDB (持久化存储)` -> `Retriever (语义检索)` -> `Prompt 模板 (上下文注入)` -> `qwen-plus (生成回答)` -> `FastAPI 接口返回前端`。

---

## 🚀 快速开始

### 1. 配置环境变量
请确保在系统的环境变量中配置了你的阿里云百炼 API 密钥：
```env
DASHSCOPE_API_KEY=你的APIKey
DASHSCOPE_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
2. 安装依赖
bash
pip install -r requirements.txt
3. 构建本地向量知识库
bash
python Main.py
(注：首次运行会在项目根目录生成 chroma_db 文件夹，后续修改文档需重新运行)

4. 启动 Web 服务
bash
uvicorn api:app --reload
5. 访问应用
打开浏览器，访问：http://127.0.0.1:8000 即可体验网页版智能客服。

💡 项目亮点
全栈闭环：不仅完成了 AI 核心逻辑的编写，还通过 FastAPI 封装了标准 RESTful 接口，并开发了前端交互页面，告别“黑框框”玩具级演示。

工程化规范：使用 venv 隔离虚拟环境，通过 .gitignore 忽略敏感文件和本地缓存，环境变量安全管理 API 密钥，符合企业级开发标准。

引用溯源：通过元数据提取（Metadata），实现了回答的出处展示，大幅提升了回答的可信度与可解释性。


