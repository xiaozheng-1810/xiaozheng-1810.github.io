# LangChain 入门：搭建大模型应用

> LangChain 提供模型、提示词、工具和检索等组件，帮助我们把大模型接入应用。

## 它能做什么？

当一个应用需要调用模型、读取文档或使用外部工具时，LangChain 提供统一的组件接口。常见场景包括知识库问答、文档摘要和能够调用工具的助手。

| 组件 | 作用 | 例子 |
| --- | --- | --- |
| Chat model | 接收消息并生成回复 | 回答用户问题 |
| Prompt | 组织输入和约束 | 规定回答格式 |
| Tool | 让模型请求执行外部操作 | 查询订单或搜索资料 |
| Retriever | 找到相关文档 | 检索知识库 |

## 最小示例：调用聊天模型

以下示例使用 Python 和 OpenAI 集成，运行需要可用的 API 密钥和对应模型的访问权限；调用可能产生费用。

先安装依赖：

```bash
pip install -U langchain-openai
```

在 PowerShell 中设置密钥（仅对当前终端会话生效）：

```powershell
$env:OPENAI_API_KEY = "你的 API 密钥"
```

然后运行：

```python
from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)

response = model.invoke("用一句话解释什么是 RAG。")
print(response.content)
```

模型名称可替换为你有权使用的模型。请通过环境变量管理密钥，不要将真实密钥提交到公开仓库。

## 组合提示词和模型

当同一类任务会重复执行时，可以把固定要求写成模板：

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一名耐心的技术讲解员，请用简洁的中文回答。"),
    ("human", "{question}"),
])

model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
chain = prompt | model

response = chain.invoke({"question": "什么是向量检索？"})
print(response.content)
```

这里的 `|` 表示把提示词的输出传给模型。模型调用仍然需要网络、凭据和服务端支持。

## 和 RAG、LangGraph 的关系

- **RAG** 是一种应用方案：先检索资料，再结合资料生成回答。
- **LangChain** 提供构建应用的组件，可用于实现 RAG，也可用于其他场景。
- **LangGraph** 用图管理有状态流程；需要分支、循环或恢复执行时，可以使用它。

不需要一开始就把所有组件都用上：先从一次模型调用开始，再按需求增加检索或工具。

## 延伸阅读

- [LangChain 官方概览](https://docs.langchain.com/oss/python/langchain/overview)
- [LangChain 模型文档](https://docs.langchain.com/oss/python/langchain/models)
- [OpenAI 聊天模型集成](https://docs.langchain.com/oss/python/integrations/chat/openai)

继续阅读：[RAG 入门](/posts/rag.md) · [LangGraph 入门](/posts/langgraph.md)
