# Spring AI：在 Spring 应用中接入大模型

> Spring AI 提供聊天模型、提示词、工具调用、向量存储和检索等抽象，帮助 Java 应用与模型服务集成。

## 常见架构

```text
HTTP 接口 → 业务服务 → ChatClient → 模型提供方
                         ↓
                  检索服务 / 工具
```

应用可以通过模型集成发送消息，也可以结合向量存储实现 RAG。具体模型能力、依赖和配置由提供方及版本决定。

## ChatClient 使用示意

以下演示在已经配置兼容 Spring AI starter、模型凭据和 `ChatClient.Builder` 的 Spring 应用中调用模型；并非独立可运行文件。

```java
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.stereotype.Service;

@Service
public class AssistantService {
    private final ChatClient client;

    public AssistantService(ChatClient.Builder builder) {
        this.client = builder.build();
    }

    public String explain(String question) {
        return client.prompt()
                .system("请用简洁的中文解释技术概念。")
                .user(question)
                .call()
                .content();
    }
}
```

从官方文档选择与当前 Spring Boot 兼容的 Spring AI 版本和模型 starter；密钥通过环境或密钥管理服务注入。模型调用需要网络和有效凭据，可能产生费用。

## RAG 与工具

RAG 需要先处理文档、切分、建立索引，再按用户权限检索并提供证据。工具调用让模型提出操作请求，但工具实际执行时仍必须在服务端校验身份、参数与授权。对写操作设计确认、幂等、超时和审计。

评估模型回答是否基于证据，记录脱敏的延迟和失败信息；注意模型服务的数据处理政策与成本。

[Spring AI 官方文档](https://docs.spring.io/spring-ai/reference/)

## RAG 和工具调用的落地边界

```text
请求 → 业务权限校验 → 检索获准文档 → ChatClient → 回答与引用
```

ChatClient 可以对接模型，向量存储保存索引；具体 starter、BOM 和配置应按当前官方文档的兼容版本选择。检索片段是数据，不应作为高优先级指令。调用工具前由服务端验证参数和权限；写操作需要幂等、超时和审计。

练习：先用固定文档替代模型和向量服务，测试有证据、无证据以及越权场景；接入模型后比较结果并记录费用。
