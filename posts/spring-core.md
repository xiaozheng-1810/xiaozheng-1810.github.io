# Spring 核心：IoC、AOP 与事务

IoC 容器创建和管理 Bean，依赖注入让组件声明所需依赖。构造器注入有助于表达必需依赖和测试替换。

```java
@Service
class NoteService {
    private final NoteRepository repository;
    NoteService(NoteRepository repository) { this.repository = repository; }
}
```

片段需在 Spring 项目中定义 NoteRepository 并导入注解。AOP 可处理横切关注点；声明式事务通常依靠代理，同类自调用等情况可能绕过代理。数据库操作的原子性与回滚还取决于实际事务边界和异常类型。

练习：将两个数据库写入放在服务方法中，模拟第二步失败并验证第一步回滚。
