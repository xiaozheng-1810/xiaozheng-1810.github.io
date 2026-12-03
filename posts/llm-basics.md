# 大模型应用基础：从消息到可靠输出

> 学完本文，你能解释 token、上下文和模型调用，并能为业务系统设计最小的输入输出边界。

## 大模型解决什么问题

语言模型根据上下文预测后续内容，可用于总结、分类、生成和抽取。它不天然知道最新业务数据，也不保证事实正确。应用通常包含用户界面、服务端、模型接口以及可选的检索和工具。

| 概念 | 含义 | 工程影响 |
| --- | --- | --- |
| Token | 模型处理文本的单位 | 长输入可能超出窗口并增加成本 |
| 上下文窗口 | 一次调用可容纳的输入和输出范围 | 历史会话和文档需筛选 |
| 系统消息 | 设置任务和输出要求 | 无法代替权限系统 |
| 结构化输出 | 按指定结构返回结果 | 结果仍需业务校验 |
| 流式响应 | 逐步接收模型输出 | 前端需处理断线和完成状态 |

## 第一个离线示例

```python
import json

def validate_answer(raw: str) -> dict:
    data = json.loads(raw)
    if not isinstance(data.get("answer"), str):
        raise ValueError("answer 必须是字符串")
    if not isinstance(data.get("sources"), list):
        raise ValueError("sources 必须是列表")
    return data

print(validate_answer('{"answer":"证据不足","sources":[]}'))
```

这里模拟了模型返回的 JSON；它不调用模型。真实服务应使用提供方的结构化输出能力、处理格式错误，并对资源归属等业务约束独立校验。

## 云端与本地如何选择

云端 API 上手简单，但可能收费，且必须评估数据处理政策；本地模型有硬件、存储和性能要求。两种方式都应通过环境变量管理配置，切勿将 API 密钥提交到仓库。超时、限流、重试和降级由应用负责；重试写操作之前先确保幂等。

## 练习与面试

1. 修改示例，让 sources 必须是字符串列表；试验非法 JSON。
2. 为什么上下文越长不一定越准确？因为无关资料会引入噪声，还可能造成截断和延迟。
3. 系统提示能阻止越权吗？不能，权限应由服务端和数据访问层检查。

[OpenAI 模型与应用开发](https://developers.openai.com/tracks/ai-application-development)
