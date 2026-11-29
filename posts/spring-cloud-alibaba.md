# Spring Cloud Alibaba：服务治理组件

> Spring Cloud Alibaba 提供阿里巴巴开源中间件与 Spring Cloud 的集成，常见组件包括 Nacos、Sentinel 和 Seata。

## 组件各自解决什么问题？

| 组件 | 常见用途 | 需要额外考虑 |
| --- | --- | --- |
| Nacos | 服务发现与配置管理 | 命名空间、权限、配置变更 |
| Sentinel | 流量控制与保护 | 规则来源、阈值和降级效果 |
| Seata | 分布式事务方案 | 事务模式、锁、补偿与业务约束 |

微服务不一定需要同时使用所有组件。先明确故障场景和一致性要求，再选择适合的解决方案。

## 配置示意

以下仅展示配置项的含义，并非包含依赖、认证和服务端部署的完整可运行示例。不同版本的配置导入方式可能不同。

```yaml
spring:
  application:
    name: order-service
  cloud:
    nacos:
      server-addr: localhost:8848
```

开发时启动 Nacos、引入与 Spring Boot 和 Spring Cloud 版本匹配的依赖，再按所选版本文档配置注册发现和配置导入。生产环境不要沿用示例地址、默认凭据或关闭认证。

## 实践注意

集中配置的发布应有权限控制、审计和回滚；配置热更新要考虑并发状态。Sentinel 限流规则需要压测和监控。Seata 不能替代正确的业务建模，跨服务事务还应评估延迟、可用性和补偿成本。

[Spring Cloud Alibaba 官方文档](https://sca.aliyun.com/)
