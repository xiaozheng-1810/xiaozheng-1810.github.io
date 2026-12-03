# RAG 与 Agent 评测

> 评测不是只看回答是否流畅，而是用固定问题集对证据、答案和工具行为做可重复检查。

## 构建测试集

每条样本包含问题、适用用户、应命中的资料、参考答案或判分标准。覆盖正常、无答案、过期资料、权限不匹配和恶意指令。将检索质量与生成质量分开记录。

```python
def recall_at_k(expected: set[str], retrieved: list[str], k: int) -> float:
    if not expected:
        raise ValueError("需要至少一个正确证据")
    return len(expected & set(retrieved[:k])) / len(expected)

print(recall_at_k({"a", "b"}, ["b", "c", "a"], 2))  # 0.5
```

Recall@K 取决于标注是否完整；高召回不代表引用正确或答案忠实。可增加人工抽检，记录引用有效性、无答案拒答、延迟、费用和工具调用次数。

## Agent 怎么测

固定工具响应或使用测试环境，检查选用工具、参数、权限拒绝、重试上限以及有副作用操作的幂等。模型输出存在波动，应重复实验并记录模型、提示词和数据版本。

## 练习

把正确证据改为三个，再比较 k=1 和 k=3；设计一条不应该访问其他用户文档的测试。
