# Spring Boot：构建 Java 服务

> Spring Boot 基于 Spring，提供自动配置、依赖管理和嵌入式服务器，让开发者更快建立可运行的应用。

## 核心概念

Spring 容器管理 Bean 的创建与依赖注入；Spring Boot 根据依赖和配置启用适用的自动配置。Controller 处理 HTTP，Service 组织业务，数据访问层负责持久化；请求 DTO、业务对象与响应 DTO 可以按职责分离。

## 一个 HTTP 接口

使用 Spring Initializr 创建包含 Spring Web 的 Maven 项目。下面是单文件演示；Spring Boot 3.x 要求 Java 17 或更高版本。

```java
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.util.Map;

@SpringBootApplication
@RestController
public class DemoApplication {
    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }

    @GetMapping("/hello")
    Map<String, String> hello() {
        return Map.of("message", "你好，Spring Boot");
    }
}
```

启动后访问 `http://localhost:8080/hello`。实际项目应将控制器、服务与数据访问分层，并使用配置文件和环境变量管理环境差异。

## 事务与上线

`@Transactional` 常用于服务层事务边界，但要理解代理调用、异常回滚规则和数据源配置；同类内部调用等情况可能绕过代理。对外接口还需认证授权、校验、统一错误处理和日志脱敏。

[Spring Boot 官方文档](https://docs.spring.io/spring-boot/reference/)

## 请求、服务与数据访问

Controller 接收 HTTP 和验证输入；Service 定义业务用例与事务；Repository 或 Mapper 执行查询。DTO 控制对外字段，实体表示持久化数据。对当前用户的权限与数据范围应在服务端执行。

```java
@RestController
@RequestMapping("/api")
class GreetingController {
    @GetMapping("/greetings")
    Map<String, String> greeting(@RequestParam(defaultValue = "朋友") String name) {
        return Map.of("message", "你好，" + name);
    }
}
```

代码片段需要 Spring Web 项目和对应 import。事务由 Spring 代理管理，内部自调用可能绕过代理；异常回滚规则也要明确。练习：使用 MockMvc 验证默认参数、正常参数和输入错误。
