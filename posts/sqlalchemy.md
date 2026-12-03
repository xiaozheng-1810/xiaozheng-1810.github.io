# SQLAlchemy：Python 的数据库访问

> SQLAlchemy 提供 SQL 表达式和 ORM。ORM 将对象映射到表，但理解 SQL、事务与索引仍然重要。

## 模型、会话与查询

以下示例采用 SQLAlchemy 2.x 风格和本地 SQLite，安装 `pip install sqlalchemy` 后可运行。

```python
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

class Base(DeclarativeBase):
    pass

class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))

engine = create_engine("sqlite:///notes.db")
Base.metadata.create_all(engine)  # 演示；生产库使用迁移工具

with Session(engine) as session:
    with session.begin():
        session.add(Note(title="学习事务"))

with Session(engine) as session:
    notes = session.scalars(select(Note).order_by(Note.id)).all()
    for note in notes:
        print(note.id, note.title)
```

`Session` 管理对象和事务，`session.begin()` 成功时提交，异常时回滚。一次请求通常使用独立会话；不要在并发请求之间共享同一个 Session。

## 事务和生产实践

将需要原子完成的操作放在同一事务；避免在事务中等待慢速网络。使用参数化查询，按业务条件限制数据范围。数据结构演进可使用 Alembic，索引和查询计划应在目标数据库验证。SQLite 示例不能证明 MySQL 或 PostgreSQL 的锁和并发行为。

[SQLAlchemy 统一教程](https://docs.sqlalchemy.org/en/20/tutorial/)

## 查询与事务边界

```python
from sqlalchemy import select
from sqlalchemy.orm import Session
# engine 与 Note 按上文示例创建
with Session(engine) as session:
    statement = select(Note).where(Note.title == "学习事务")
    for note in session.scalars(statement):
        print(note.id, note.title)
```

示例依赖上文定义的 engine 和 Note。Session 不应跨并发请求共享；一次业务事务需要同时成功或回滚。索引、隔离级别和锁行为依赖数据库，不能拿 SQLite 的表现推断 MySQL。

练习：在同一个 session.begin() 中添加两条记录并主动抛异常，确认两条都没有提交。
