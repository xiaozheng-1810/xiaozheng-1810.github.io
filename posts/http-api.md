# HTTP 与 API：前后端如何交谈

HTTP 请求包含方法、路径、头和可选请求体；响应包含状态码、头和响应体。GET 常用于读取，POST 常用于创建或提交操作；是否可重试取决于操作语义与幂等设计。

```http
POST /ask HTTP/1.1
Content-Type: application/json

{"question":"请假怎么申请？"}
```

知识库助手返回 JSON：answer 是说明，sources 是来源列表。200 表示请求已处理，400/422 常用于输入错误，401 表示未认证，403 表示无权限，500 表示服务端异常。

浏览器同源策略会限制跨域读取；CORS 是浏览器的跨域访问机制，不是授权。真实服务必须在服务端校验身份与资源归属。

练习：使用浏览器开发者工具 Network 查看一次 /ask 请求和响应；输入空字符串比较错误响应。

[MDN HTTP 指南](https://developer.mozilla.org/zh-CN/docs/Web/HTTP)
