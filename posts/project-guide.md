# 实战：从零搭建文档知识库助手

> 这个项目以免费离线体验为起点：上传文本，检索相关片段并展示来源。基础版本不调用大模型，后续专题解释如何接入模型。

## 项目能做什么

- 上传 UTF-8 的 .txt 或 .md 文档，保存在服务进程的内存中。
- 输入问题，按字符二元组匹配检索片段并显示文件名。
- 没有匹配时明确提示；不声称本地检索结果是模型生成答案。

这是单用户本地教学示例：重启即清空，不提供登录、持久化、语义向量搜索或生产级权限。

## 安装与启动

需要 Python 3.10 或更高版本。将仓库中的 [示例目录](https://github.com/xiaozheng-1810/xiaozheng-1810.github.io/tree/main/examples/knowledge-base) 下载到本地，在该目录执行：

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

打开 http://127.0.0.1:8000/，上传一个包含“员工请假需要提前三天申请”的 UTF-8 文本文件，提问“请假需要提前申请吗”，应看到文件名和匹配原文。换一个无关问题，应看到没有找到资料。也可使用 /docs 查看接口。

## 理解接口

| 接口 | 输入 | 输出 |
| --- | --- | --- |
| POST /documents | multipart 文件，限 .txt/.md 和 400 KB | 上传结果 |
| POST /ask | JSON question | answer 和 sources |
| GET / | 无 | 本地交互页面 |

文件内容与问题不会发给模型；若要生成自然语言回答，需将证据传给模型并进行引用验证。不要在公开网络直接部署此示例：它没有身份认证与持久化，资料也不按用户隔离。

## 学习路线

阅读 [Python 基础](/posts/python.md) → [FastAPI](/posts/fastapi.md) → [RAG](/posts/rag.md) → [向量检索](/posts/embedding-search.md) → [Agent](/posts/agent-tools.md) → [评测](/posts/ai-evaluation.md)。练习为每个片段添加段落编号，再编写测试验证来源。

## 可选：真正调用本地模型

安装 [Ollama](https://ollama.com/) 并启动服务，运行下面两条命令下载示例模型（会占用磁盘和内存，具体要求以模型页面为准）：

```powershell
ollama pull nomic-embed-text
ollama pull qwen2.5:0.5b
python rag.py notes.txt "请假需要提前多久申请？"
```

先在示例目录创建 UTF-8 文件 notes.txt。脚本调用本机 Ollama 的 embedding 和生成接口，使用余弦相似度挑选片段；它不属于网页接口，且不包含多用户权限或持久化。模型可能不遵循证据或标错引用，要人工核对，不能将它用于真实制度决策。安装模型与调用服务需要联网或已下载模型。

测试示例：在虚拟环境中运行 `python -m unittest discover -s tests -v`。当前环境已验证基础接口和辅助函数，可选本地模型调用需要自行安装模型后验证。

打开 http://127.0.0.1:8000/vue 可以查看 Vue 版本页面；它通过 CDN 加载 Vue，因此需要网络。基础页面不依赖 Vue CDN。可选模型脚本的相似度阈值只是演示值，需要根据模型和测试集校准，不能保证证据正确。模型未下载、服务未启动或超时时请检查 Ollama 服务及模型名称。
