# SQL 与数据库基础

关系数据库按表组织数据，用主键唯一标识记录，用外键表达关联。索引加快合适的查询，但消耗空间并增加写入成本。

```sql
CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
INSERT INTO notes (id, title) VALUES (1, 'RAG 笔记');
SELECT id, title FROM notes WHERE id = 1;
```

事务将多次写入组织成原子单元：成功提交，失败回滚。隔离级别和锁依赖数据库实现。应用中使用参数化查询，避免把用户输入拼入 SQL。

练习：添加文档与片段两张表，按文档 ID 查询片段；删除文档时明确片段如何处理。基础项目使用内存，数据库是后续扩展，并不声称已实现持久化。
