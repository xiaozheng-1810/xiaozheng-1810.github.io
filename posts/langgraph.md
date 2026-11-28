# LangGraph 入门：用图组织 AI 工作流

> LangGraph 用状态、节点和边来组织流程，适合需要分支、循环或持续执行的应用。

## 为什么需要工作流？

简单问答可能只需要一次模型调用。随着应用增加检索、判断和人工审核等步骤，流程可能变成：

```text
用户提问 → 检索资料 → 判断资料是否充分
                         ├─ 充分 → 生成回答
                         └─ 不充分 → 提示补充资料
```

LangGraph 可以把每一步写成节点，通过边决定下一步去哪里，并在节点间传递状态。

## 三个核心概念

| 概念 | 作用 | 示例 |
| --- | --- | --- |
| State（状态） | 保存流程当前需要的数据 | 用户问题、检索结果、回答 |
| Node（节点） | 执行一步操作并返回状态更新 | 检索资料 |
| Edge（边） | 定义节点之间的执行顺序 | 检索后生成回答 |

编译图之后，可以通过 `invoke` 运行。更复杂的应用还可以配置持久化、暂停与恢复等能力。

## 最小示例：两个节点

这个示例不需要模型或 API 密钥，用两个普通函数展示状态如何流转。

安装依赖：

```bash
pip install -U langgraph
```

```python
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    question: str
    context: str
    answer: str


def retrieve(state: State) -> dict:
    # 示例中使用固定资料；真实项目可替换为检索服务
    return {"context": "RAG 先检索相关资料，再基于资料生成回答。"}


def answer(state: State) -> dict:
    return {"answer": f"问题：{state['question']}\n参考资料：{state['context']}"}


builder = StateGraph(State)
builder.add_node("retrieve", retrieve)
builder.add_node("answer", answer)
builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "answer")
builder.add_edge("answer", END)

graph = builder.compile()
result = graph.invoke({"question": "什么是 RAG？"})

print(result["answer"])
```

运行时，`retrieve` 写入资料，`answer` 读取状态并写入结果。这里的回答是字符串拼接；接入真实模型后才会进行模型生成。

## 什么时候使用？

- 只有一次模型调用或简单线性流程时，可以先使用普通函数或 LangChain 组件。
- 需要根据结果选择不同步骤时，可以使用条件边。
- 需要循环重试、人工介入或从中断处恢复时，可以进一步了解 LangGraph 的持久化与中断机制。

使用图并不会自动解决数据质量或权限问题：检索仍需控制数据范围，外部操作也需要适当的校验。

## 延伸阅读

- [LangGraph 官方概览](https://docs.langchain.com/oss/python/langgraph/overview)
- [Graph API 概念与用法](https://docs.langchain.com/oss/python/langgraph/graph-api)

继续阅读：[RAG 入门](/posts/rag.md) · [LangChain 入门](/posts/langchain.md)
