# Python：语言基础与 Web 开发

> Python 是一门通用编程语言，语法简洁、生态丰富，常用于自动化、Web 服务和数据处理。

## 运行与环境

在项目目录创建虚拟环境，让依赖与其他项目隔离：

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

项目依赖可通过 `pyproject.toml` 等方式管理；不要提交虚拟环境或密钥。执行环境可能需要根据本机策略选择激活方式。

## 数据、函数和类型

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    active: bool = True

def active_names(users: list[User]) -> list[str]:
    return [user.name for user in users if user.active]

print(active_names([User("小正"), User("小明", False)]))
```

类型注解便于阅读和静态检查，但通常不会自动强制运行时类型；需要验证外部输入时可使用 Pydantic。列表、字典、元组和集合各有不同的数据访问和去重用途。

## 异常与资源

`try/except` 处理可预期错误，异常不应被无条件吞掉；`with` 用于确保文件等资源及时释放。`async def` 适合与兼容的异步 I/O 一起使用，CPU 密集计算不会因为加上 `async` 自动变快。

## 后端学习路径

先了解 HTTP 与 Python 类型，再学习 [FastAPI](/posts/fastapi.md) 的路由与依赖、[Pydantic](/posts/pydantic.md) 的输入输出模型，以及 [SQLAlchemy](/posts/sqlalchemy.md) 的会话与事务。

[Python 官方教程](https://docs.python.org/zh-cn/3/tutorial/)
