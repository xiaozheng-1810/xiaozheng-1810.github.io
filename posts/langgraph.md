# LangGraph：设计可控制的 AI 工作流

> LangGraph 将流程表示为状态、节点和边，适合需要分支、循环、持久化或人工介入的应用。

## 一、为什么要用图？

一次模型问答可以直接调用模型；但实际助手可能要先检索资料、判断证据是否足够、必要时请求人工审核，再生成结果。流程出现分支、重试和恢复需求时，显式定义执行路径会更容易理解和排查。

```text
开始 → 检索资料 → 判断证据
                    ├─ 充分 → 生成回答 → 结束
                    └─ 不足 → 提示补充 → 结束
```

LangGraph 不要求每个节点都是大模型：节点也可以是普通函数、检索服务或业务校验。图负责组织执行，实际权限与业务规则仍由应用保证。

## 二、理解 State、Node 和 Edge

| 概念 | 说明 | 例子 |
| --- | --- | --- |
| State | 流程中共享的数据结构 | 问题、资料、回答 |
| Node | 执行一步并返回状态更新的函数 | 查询知识库 |
| Edge | 决定节点接下来的执行路径 | 检索后选择回答或拒答 |
| START / END | 图的开始与结束标记 | 从入口进入，完成后退出 |
| Compile | 检查并编译图，得到可运行对象 | `builder.compile()` |

节点通常返回**需要更新的字段**，而不是手动传递整个状态。默认情况下，同一字段的新值覆盖旧值；使用 reducer 可以改变合并方式，例如追加消息列表。并行节点更新同一个字段时，要明确定义合并方式并考虑顺序。

## 三、完整示例：根据检索结果选择路径

这是一个不依赖 API 密钥的 Python 示例。它用受控的关键词模拟检索，并用条件边选择回答或提示补充资料；没有调用大模型。

```bash
pip install -U langgraph
```

```python
from typing import Literal, TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict, total=False):
    question: str
    context: str
    answer: str


def retrieve(state: State) -> dict:
    question = state["question"]
    if "RAG" in question.upper():
        return {"context": "RAG 先检索相关资料，再结合资料生成回答。"}
    return {"context": ""}


def route(state: State) -> Literal["answer", "no_context"]:
    return "answer" if state.get("context") else "no_context"


def answer(state: State) -> dict:
    return {"answer": state["context"]}


def no_context(state: State) -> dict:
    return {"answer": "没有找到相关资料，请补充问题或资料。"}


builder = StateGraph(State)
builder.add_node("retrieve", retrieve)
builder.add_node("answer", answer)
builder.add_node("no_context", no_context)
builder.add_edge(START, "retrieve")
builder.add_conditional_edges("retrieve", route)
builder.add_edge("answer", END)
builder.add_edge("no_context", END)

graph = builder.compile()

print(graph.invoke({"question": "什么是 RAG？"})["answer"])
print(graph.invoke({"question": "公司的报销制度是什么？"})["answer"])
```

第一条问题会走 `answer`，第二条走 `no_context`。在真实 RAG 系统中，可以将 `retrieve` 替换为受权限约束的检索服务，并由模型基于证据生成答案。是否证据充分需要更细致的判断，不能仅凭“非空”确定。

## 四、分支、循环与状态更新

**条件边**根据状态返回下一节点，适合判断证据、选择工具或决定是否进入审核。流程中出现循环时，要显式限制重试次数，并为达到上限设计退出路径，避免无限调用和成本失控。

当状态中需要累计信息时，可以为字段指定 reducer：

```python
import operator
from typing import Annotated, TypedDict


class State(TypedDict):
    notes: Annotated[list[str], operator.add]
```

这个声明表示对 `notes` 的更新按列表相加合并；它本身不是一张可执行的图。对于对话消息，还可以参考官方提供的消息状态和消息 reducer。不要把数据库连接、密钥或不可序列化的大对象直接塞进需要持久化的状态。

## 五、持久化与人工介入

**Checkpointer** 将图运行的状态保存为检查点，并通过 `thread_id` 区分执行线程，可用于持续对话、恢复和人工介入。内存实现适合本地演示；进程重启后不应期待它保留数据，生产环境需要选择合适的持久化后端。

人工审核的典型流程：生成草稿 → 暂停 → 人工查看 → 恢复并继续。恢复执行时，节点可能从头再次运行；因此，发送消息、写数据库等副作用要有幂等键、去重或事务保护，避免重复执行。审核也需要由业务系统校验操作者身份。

持久化状态还涉及访问控制和保留期限。不要把不同用户的 `thread_id` 混用，也不要将日志或检查点当作永久存储且无限保留。

## 六、流式输出、错误处理与测试

- **流式输出**：可以按应用需要展示节点更新或模型生成过程；不要将内部敏感状态直接输出给前端。
- **失败处理**：区分临时网络错误与业务拒绝，设置有限重试，并为超时或依赖不可用提供降级。
- **副作用**：外部写操作需要幂等和可追踪的结果；重试并不等于事务回滚。
- **测试**：分别测试节点和条件路由，再测试完整流程；覆盖空检索、错误、循环上限与恢复后的重复执行。

## 七、如何选择？

| 需求 | 合适的起点 |
| --- | --- |
| 一次调用模型 | 直接调用模型接口 |
| 固定的线性步骤 | 普通函数或 LangChain 组件组合 |
| 模型根据任务选择工具 | LangChain Agent |
| 明确的复杂分支、循环、持久化和人工介入 | 直接设计 LangGraph 工作流 |

从最小可用流程开始，只有在流程确实需要时再增加图、检查点和恢复机制。图可以让过程更可见，但不会自动保证答案正确或业务安全。

## 八、从流程图到可上线工作流

以“制度问答，证据不足时交给人工”为例，可以将状态设计为问题、可访问文档范围、证据、回答草稿和审核结果。节点负责检索、生成、审核或返回结果；条件边根据证据和审核结果选择路径。

设计时先问清楚三个问题：哪些信息在节点间传递？失败后从哪里恢复？哪些操作可能产生副作用？状态中保存可序列化的数据与引用，不直接保存数据库连接或密钥。

### 检查点和线程

检查点记录图的执行状态，`thread_id` 用来标识所属线程；恢复时必须使用相应线程配置。线程 ID 只是定位信息，业务服务仍须检查当前用户是否有权访问该线程。不同会话不应错误复用标识。

### 恢复与幂等

人工审核或故障恢复后，节点可能重新执行。如果节点包含“发邮件”或“扣款”，应给外部写操作设计稳定的业务幂等键，并保存执行结果。将“准备请求”和“执行外部操作”拆开也有助于测试；仅依靠图状态并不能保证外部系统恰好执行一次。

### 最小测试清单

单测每个节点和路由函数，集成测试覆盖有证据、无证据、依赖超时、循环达到上限、审核拒绝及恢复后重复执行。使用测试替身模拟模型和外部服务，固定输入输出，避免把模型随机性误认为流程正确性。


## 延伸阅读

- [LangGraph 概览](https://docs.langchain.com/oss/python/langgraph/overview)
- [Graph API：状态、节点与边](https://docs.langchain.com/oss/python/langgraph/graph-api)
- [持久化与检查点](https://docs.langchain.com/oss/python/langgraph/persistence)
- [人工介入与中断](https://docs.langchain.com/oss/python/langgraph/interrupts)

继续阅读：[RAG](/posts/rag.md) · [LangChain](/posts/langchain.md)

## 九、从线性流程扩展到有状态流程

在知识库助手中，可将流程拆为“检索→判断→回答或拒答”。每个节点只负责一步，状态包含问题、证据和结果；不要把 API 密钥放入状态。

```python
def route(state: dict) -> str:
    return "answer" if state.get("sources") else "no_evidence"

assert route({"sources": []}) == "no_evidence"
assert route({"sources": [{"text": "示例"}]}) == "answer"
```

这是普通函数，用于单测路由，不需要 LangGraph。正式接入图时用条件边连接节点；先设置最大循环次数，再考虑检查点和人工审核。恢复时有副作用的节点可能重试，外部写操作应按业务幂等键去重。

练习：增加证据过期分支，写三个测试覆盖有效、过期和无证据。
