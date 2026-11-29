# FastAPI：构建 Python HTTP 接口

> FastAPI 利用 Python 类型注解定义请求、校验与接口文档，适合构建 API 服务。

## 基础请求与数据验证

安装 `pip install fastapi "uvicorn[standard]"`，将以下代码保存为 `main.py`，运行 `uvicorn main:app --reload`。

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class NoteIn(BaseModel):
    title: str = Field(min_length=1, max_length=100)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    if not note.title.strip():
        raise HTTPException(status_code=400, detail="标题不能为空")
    return {"title": note.title.strip()}
```

访问 `http://127.0.0.1:8000/docs` 查看交互式接口文档。`--reload` 用于本地开发。示例没有持久化，只展示请求与响应。

## 参数、依赖和异步

路径参数定位资源，查询参数用于过滤和分页，请求体承载结构化输入；Pydantic 负责解析和校验。依赖注入 `Depends` 可复用会话、认证等逻辑。外部输入校验不能代替身份、权限和资源归属校验。

使用 `async def` 时，应配合异步数据库或 HTTP 客户端；阻塞 I/O 不应直接长期占用事件循环。同步和异步接口选择取决于所用依赖。

## 上线关注点

明确响应模型、错误码、超时和日志脱敏；使用数据库事务保护写入，配置跨域时限制允许来源。生产环境按部署场景配置进程、反向代理和健康检查。

[FastAPI 官方教程](https://fastapi.tiangolo.com/tutorial/)
