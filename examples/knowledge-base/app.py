from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from kb import KnowledgeBase

app = FastAPI(title="本地知识库演示")
kb = KnowledgeBase()


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)


@app.get("/", response_class=HTMLResponse)
def index():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")


@app.get("/vue", response_class=HTMLResponse)
def vue_page():
    return Path(__file__).with_name("vue.html").read_text(encoding="utf-8")


@app.post("/documents", status_code=201)
async def add_document(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith((".txt", ".md")):
        raise HTTPException(400, "请上传 UTF-8 编码的 .txt 或 .md 文件")
    raw = await file.read(400_001)
    if len(raw) > 400_000:
        raise HTTPException(400, "文件不能超过 400 KB")
    try:
        text = raw.decode("utf-8-sig")
        kb.add(file.filename, text)
    except (ValueError, UnicodeDecodeError) as exc:
        raise HTTPException(400, "文件为空、过长或不是 UTF-8 文本") from exc
    return {"message": "文档已加入当前进程的内存", "source": file.filename}


@app.post("/ask")
def ask(body: Question):
    sources = kb.search(body.question)
    if not sources:
        return {"answer": "没有找到相关资料，请换个问题或上传文档。", "sources": []}
    return {"answer": "以下是匹配的原文片段（本演示未调用模型）：", "sources": sources}
