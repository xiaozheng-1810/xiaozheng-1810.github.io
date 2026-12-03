# Java：核心知识与面试复习

> 面试复习的重点是理解原理、适用条件与边界，并能结合代码解释取舍。

## 集合与泛型

`List` 保序且允许重复，`Set` 表达去重，`Map` 存储键值。常见实现中，ArrayList 随机访问方便；HashMap 依赖哈希与相等性判断，迭代顺序不应被假定。自定义键应保持 `equals` 与 `hashCode` 契约一致。

```java
Map<String, Integer> counts = new HashMap<>();
for (String word : List.of("java", "spring", "java")) {
    counts.merge(word, 1, Integer::sum);
}
System.out.println(counts.get("java")); // 2
```

泛型在编译期提供类型检查；Java 泛型主要通过类型擦除实现。不要用原始类型绕过检查。

## 并发与内存模型

JMM 定义线程间共享变量的可见性与有序性规则。`volatile` 可保证变量读写的可见性和一定的有序性，但 `count++` 是复合操作，并不因此变成原子操作。共享计数可使用原子类或锁；具体选择取决于不变量。

```java
AtomicInteger count = new AtomicInteger();
count.incrementAndGet();
```

`synchronized` 提供互斥和可见性；`ReentrantLock` 提供显式锁与可中断等能力，记得在 `finally` 解锁。线程池应有合理队列和拒绝策略，任务中断、超时和资源隔离同样重要。

## JVM、数据库与事务

JVM 管理运行时内存并通过垃圾回收回收不可达对象；内存泄漏仍可能因为对象被意外长期引用发生。排查先看指标、日志与堆分析，再判断原因。

数据库索引可以减少扫描，但也有写入和存储成本。事务 ACID、隔离级别与锁行为需要结合具体数据库理解；乐观锁通常通过版本号检测冲突，悲观锁则借助数据库锁控制竞争。

## 常见追问

- **HashMap 和 ConcurrentHashMap 有何区别？** 前者不适合无保护的并发修改；后者支持并发访问，但多个操作组合仍不自动构成原子事务。
- **volatile 和锁有什么区别？** volatile 适合可见性和有序性需求；锁还能保护多个操作组成的不变量。
- **为什么需要线程池？** 复用和限制线程只是部分原因，还要考虑队列堆积、拒绝处理和关闭。
- **缓存与数据库一致性怎么办？** 明确一致性目标，设计更新、失效、重试与补偿；没有一种方案适用所有场景。

示例需导入对应的 `java.util` 和 `java.util.concurrent.atomic` 类。不同 JDK 与数据库版本的实现细节可能不同。

[Java 文档](https://docs.oracle.com/en/java/)

## 面向对象与异常

```java
import java.util.List;
public class Demo {
    static long activeCount(List<Boolean> states) {
        return states.stream().filter(Boolean::booleanValue).count();
    }
    public static void main(String[] args) {
        System.out.println(activeCount(List.of(true, false, true)));
    }
}
```

保存为 Demo.java，运行 javac Demo.java 和 java Demo，输出 2。接口定义能力，类负责实现；异常用于表达调用者需要处理的失败，不应吞掉错误。

## 继续深入

理解 equals/hashCode 契约、集合并发、JMM happens-before、线程池拒绝策略、JVM 垃圾回收与 SQL 索引。面试时解释适用条件、代价与项目中的验证，而非背诵固定结论。
