# Spring Cloud：微服务的基础能力

> Spring Cloud 为分布式系统中的服务发现、配置、网关与容错等问题提供组件和集成，并不是一个单独的服务器。

## 为什么需要它？

当系统拆成多个服务后，调用方需要发现服务地址，网关需要统一入口，故障需要超时和降级控制。拆分同时引入网络延迟、部分失败和数据一致性挑战，不能只看部署数量。

```text
客户端 → 网关 → 订单服务 → 库存服务
                 ↑            ↑
             服务发现与配置中心
```

常见能力包括服务发现、客户端负载均衡、集中配置、网关路由、链路追踪和容错。每项能力有不同实现，需结合实际部署选择。

## 网关路由示意

以下片段展示 Spring Cloud Gateway 常见路由配置思路；需要在兼容版本的 Gateway 项目中配置，`lb://` 还需要服务发现及负载均衡支持。

```yaml
spring:
  cloud:
    gateway:
      routes:
        - id: orders
          uri: lb://order-service
          predicates:
            - Path=/orders/**
```

不同 Gateway 版本和 WebFlux / MVC 变体的配置前缀与依赖可能不同，使用时按所选版本的官方文档核对。

## 设计与排错

为跨服务请求设置超时；重试只能用于安全或有幂等保障的操作。考虑限流、熔断、降级、链路追踪和配置变更回滚。发布前核对 Spring Boot 与 Spring Cloud 的版本兼容矩阵。

[Spring Cloud 官方文档](https://docs.spring.io/spring-cloud/reference/)
