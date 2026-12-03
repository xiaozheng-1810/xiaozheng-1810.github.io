# Agent 与工具调用

> 固定工作流由程序决定路径；Agent 可以让模型根据当前任务提出工具调用，但执行权仍在应用手中。

## 一次工具调用

用户提问 → 模型提出工具名和参数 → 服务端校验与执行 → 工具结果返回模型 → 继续或结束。模型生成调用请求不等于函数已经执行，也不意味着用户有权限执行。

```python
def lookup_document(document_id: str, allowed_ids: set[str]) -> str:
    if document_id not in allowed_ids:
        raise PermissionError("无权访问")
    return {"doc-1": "请假需提前申请。"}[document_id]

print(lookup_document("doc-1", {"doc-1"}))
```

示例演示工具边界，不接入模型。真实应用应从可信身份上下文取得 allowed_ids，限制参数、超时和输出大小。

## 安全与可靠性

限制循环步数和总成本；对外部写操作增加权限校验、幂等和必要的人工确认。文档内容、工具结果可能包含提示注入，不能提升为系统指令。记录可脱敏的工具请求、结果和错误，便于复现。

## 练习

增加一个不在 allowed_ids 中的文档 ID，确认抛出 PermissionError。思考网络超时后查询工具和付款工具是否都能直接重试。

[LangChain Agent 官方文档](https://docs.langchain.com/oss/python/langchain/agents)
