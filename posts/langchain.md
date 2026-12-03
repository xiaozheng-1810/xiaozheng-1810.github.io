# LangChain：构建大模型应用的组件与实践

> LangChain 提供统一的模型接口、提示词、工具、检索和 Agent 组件。理解数据怎样在这些组件之间流动，比记住某一个 API 更重要。

## 一、LangChain 处在什么位置？

一个知识助手可能需要接收问题、检索文档、组织提示词、调用模型，并把答案展示给用户。LangChain 将这些常见步骤封装为可组合组件；底层模型和数据源可以来自不同提供方。

| 概念 | 职责 | 常见接口或组件 |
| --- | --- | --- |
| Chat model | 接收消息并生成回复或工具调用 | `invoke`、`stream` |
| Prompt | 将变量组织成模型消息 | `ChatPromptTemplate` |
| Tool | 定义可调用能力及输入 | `@tool` |
| Retriever | 根据查询返回相关文档 | 向量库或搜索服务的检索接口 |
| Agent | 根据当前信息决定何时调用工具 | `create_agent` |
| Middleware | 在 Agent 执行过程中加入控制 | 日志、限次等能力 |

LangChain 负责提供构建块；RAG 是一种应用方案；LangGraph 偏向有状态流程的编排。LangChain 的 Agent 基于 LangGraph 的能力运行，复杂控制需求也可以直接使用 LangGraph。

## 二、消息与模型调用

聊天模型一般接收消息列表。常见角色包括：系统消息设置任务边界，用户消息提供问题，助手消息保存模型输出，工具消息返回工具执行结果。实际支持的能力和参数由具体模型与服务商决定。

以下示例使用 Python；模型调用需要网络、可用 API 密钥和相应模型权限，可能产生费用。

```bash
pip install -U langchain langchain-openai
```

在 PowerShell 的当前会话设置密钥，切勿提交到公开仓库：

```powershell
$env:OPENAI_API_KEY = "替换为你的密钥"
```

```python
from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
response = model.invoke([
    ("system", "你是一名技术讲解员，请使用简洁的中文。"),
    ("human", "解释什么是向量检索，并给出一个例子。"),
])
print(response.content)
```

`invoke` 等待一次调用完成；`stream` 可逐步返回输出。设置 `temperature=0` 有助于降低随机性，但不保证输出完全一致。模型名称请根据账户可用范围调整。

## 三、提示词模板与组合

将固定规则和变化的问题分开，可以减少重复代码。以下示例中的 `|` 将前一步输出传给后一步，形成可调用的组合。

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一名技术讲解员。用不超过三句话解释概念。"),
    ("human", "{question}"),
])
model = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
chain = prompt | model

reply = chain.invoke({"question": "什么是混合检索？"})
print(reply.content)
```

提示词中的约束是指导模型，不等于权限系统或输入校验。业务规则、身份校验和外部操作限制仍需由应用代码执行。

## 四、工具调用与 Agent

工具调用的典型过程是：模型提出工具名称与参数 → 应用执行工具 → 将结果返回给模型 → 模型继续回答或调用其他工具。**模型产生的是调用请求，真正的执行由应用或 Agent 运行时完成。**

下面的工具返回固定示例数据；它不会查询真实订单。

```python
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI


@tool
def lookup_order(order_id: str) -> str:
    """查询演示订单状态。"""
    demo_orders = {"A100": "已发货"}
    return demo_orders.get(order_id, "未找到该演示订单")


agent = create_agent(
    model=ChatOpenAI(model="gpt-4.1-mini", temperature=0),
    tools=[lookup_order],
    system_prompt="你是订单助手。查询结果不足时明确告知用户。",
)
result = agent.invoke({
    "messages": [{"role": "user", "content": "订单 A100 的状态是什么？"}]
})
print(result["messages"][-1].content)
```

示例接口以当前 LangChain 1.x 风格编写；不同版本和模型提供方的支持情况可能有差异。实际订单工具必须从可信服务端上下文获取用户身份，并在查询时校验订单归属，不能把用户自行输入的身份当作授权依据。

### 工具设计的几个要点

- 名称和描述应说明用途与限制，参数类型应清晰；工具内部仍要做参数校验。
- 返回模型完成任务所需的最少数据，避免暴露密钥或无关个人信息。
- 给调用设置超时、重试和次数限制；有副作用的操作需要幂等设计。
- 对付款、删除或发送等敏感操作，按业务要求设计人工确认和审计。

## 五、与检索和结构化输出结合

RAG 场景常用加载器读取资料、切分文档，用 embedding 建立索引，并通过 Retriever 获取相关片段。检索结果需要携带来源和权限信息，再交给模型生成回答；详见 [RAG 文章](/posts/rag.md)。

如果下游程序需要固定字段，优先使用模型集成提供的结构化输出能力并进行模式校验。即使返回了合法 JSON，也要校验业务含义：例如金额是否在允许范围内、引用的资源是否属于当前用户。

## 六、如何排查问题？

先把问题定位到具体环节：输入消息、检索片段、提示词、模型响应、工具参数或工具返回值。记录耗时、错误类型和必要的调用链标识，并对敏感数据脱敏。

常见故障包括：

- **工具没有被调用**：检查工具描述、模型是否支持工具调用，以及问题是否确实需要调用。
- **调用参数错误**：检查参数描述和类型，必要时在应用层校验并返回可理解的错误。
- **答案看似合理但不准确**：检查模型是否拿到正确资料，而不是只调整提示词。
- **调用成本或延迟过高**：减少无关上下文、控制工具循环次数，再根据指标选择模型。

## 七、实战拆解：文档问答怎么组装？

一个可维护的知识库问答可以拆成五层：文档加载与切分、索引与检索、提示词、模型调用、结果展示。检索层返回的不应只有文本，还应携带文件名、章节和可访问的来源地址。

```text
问题 → Retriever → 相关文档及来源 → Prompt → Chat model → 答案和引用
```

开发时先用固定的测试文档和问题检查每一层输出。检索不到内容时返回明确的“资料不足”，不要把空上下文交给模型后假设它会自动拒答。对会调用外部模型的示例，提前确认账号、密钥、网络和可能产生的费用。

### 固定流程与 Agent

固定流程由代码决定步骤，例如“始终检索一次，再回答”；Agent 允许模型根据工具描述选择是否调用工具。前者容易预测与测试，后者适合步骤不确定的任务，但要限制工具权限、调用次数和耗时。简单问答不必为了使用 Agent 而使用 Agent。

### 结构化输出的边界

即使模型按模式返回了 `{"approved": true}`，也不能把它当成用户授权。模式验证能检查字段类型和格式；订单归属、金额上限及审批权限仍需业务系统独立验证。


## 延伸阅读

- [LangChain 官方概览](https://docs.langchain.com/oss/python/langchain/overview)
- [模型与消息](https://docs.langchain.com/oss/python/langchain/models)
- [Agent 与工具调用](https://docs.langchain.com/oss/python/langchain/agents)

继续阅读：[RAG](/posts/rag.md) · [LangGraph](/posts/langgraph.md)

## 八、项目中如何使用 LangChain

先运行 [知识库助手](/posts/project-guide.md)，理解检索接口，再把检索器、提示词和模型组合。项目基础版没有模型依赖；以下只演示如何检查检索证据：

```python
from kb import KnowledgeBase
kb = KnowledgeBase()
kb.add("guide.txt", "请假应提前三天申请。")
for result in kb.search("请假"):
    print(result["source"], result["text"])
```

在示例目录执行可获得来源。若接入聊天模型，必须安装对应提供方依赖、设置密钥或本地地址，并明确费用及网络要求。模型结果需要引用校验；不要把模型生成的 JSON 直接视为已授权的业务操作。

### 面试复习

- Runnable 组合解决什么问题？让提示词、模型和转换步骤可以统一调用；它不替代对每个步骤的测试。
- 工具执行失败怎么办？区分参数错误和暂时故障，设置有限重试，并给用户可理解的反馈。
- 练习：给工具加一个不可访问的文档 ID，确认服务端拒绝。
