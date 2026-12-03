"""最小可运行的本地检索：字符二元组，不依赖模型或向量数据库。"""
import re


def _tokens(text: str) -> set[str]:
    text = re.sub(r"\s+", "", text.lower())
    return {text[i:i + 2] for i in range(max(0, len(text) - 1))}


class KnowledgeBase:
    def __init__(self):
        self._documents = []

    def add(self, source: str, text: str) -> None:
        text = text.strip()
        if not source.strip() or not text:
            raise ValueError("文件名和文本不能为空")
        if len(text) > 200_000:
            raise ValueError("文本不能超过 200000 字符")
        for start in range(0, len(text), 360):
            chunk = text[start:start + 400]
            self._documents.append({"source": source, "text": chunk})

    def search(self, question: str, limit: int = 3) -> list[dict]:
        query = _tokens(question)
        normalized = re.sub(r"\s+", "", question.lower())
        scored = []
        for item in self._documents:
            if len(normalized) == 1:
                score = int(normalized in item["text"].lower())
            else:
                score = len(query & _tokens(item["text"]))
            if score:
                scored.append((score, item))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [dict(item) for _, item in scored[:limit]]
