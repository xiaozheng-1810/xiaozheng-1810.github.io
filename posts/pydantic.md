# Pydantic：解析与验证数据

> Pydantic 根据 Python 类型注解解析外部数据、验证约束并生成结构化结果。FastAPI 常用它定义请求与响应。

## 定义模型

以下采用 Pydantic 2.x；安装 `pip install 'pydantic>=2,<3'`。

```python
from pydantic import BaseModel, Field, ValidationError

class UserIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    age: int = Field(ge=0, le=150)

try:
    user = UserIn.model_validate({"name": "小正", "age": 20})
    print(user.model_dump())
except ValidationError as exc:
    print(exc.errors())
```

`model_validate` 从外部数据创建模型，`model_dump` 导出数据；字段约束失败会产生可检查的验证错误。Pydantic 默认可能转换某些输入类型，如需禁止转换可配置严格模式。

## 请求模型与业务模型

请求模型描述客户端允许提交的字段，响应模型控制返回字段；数据库实体与它们的职责不同。字段格式通过验证后，仍需检查业务规则，例如用户名是否已存在或当前用户能否修改该记录。

避免把密码、令牌等敏感字段写入日志或返回。数据库查询和网络请求通常不宜藏在简单字段验证里。

[Pydantic 模型文档](https://docs.pydantic.dev/latest/concepts/models/)
