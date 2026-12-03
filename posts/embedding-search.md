# Embedding 与检索：找到有用的证据

> 关键词检索匹配词面，向量检索比较语义，混合检索结合两者。

## 从文档到索引

文档解析 → 按章节或段落切分 → 保存来源和权限 → 生成 embedding → 建立索引。查询时，对问题生成同模型的向量，与文档向量比较相似度；更换 embedding 模型后通常需要重新建立索引。

下面的示例只解释余弦相似度，不生成真正的 embedding。

```python
from math import sqrt

def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("向量长度必须相同且非空")
    norm = sqrt(sum(x*x for x in a) * sum(x*x for x in b))
    return sum(x*y for x, y in zip(a, b)) / norm if norm else 0.0

print(round(cosine([1, 0], [0, 1]), 2))  # 0.0
```

相似度并不等于事实正确。错误码与编号往往适合关键词检索，语义相近的表达可使用向量检索；召回后可重排，代价是更多延迟与计算。

## 如何评估

准备包含问题和正确证据的测试集，分别看 Recall@K、排名和生成答案。检查数据范围、生效版本、召回片段和上下文截断。不要把所有候选文档无条件交给模型。

## 练习

用同一测试集比较不同分块长度，记录命中率、平均上下文长度和失败问题。索引中的来源标识应能追溯到具体文件和章节。

[Microsoft RAG 设计与评估](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
