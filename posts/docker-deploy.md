# Docker 与应用部署

> Docker 将应用和依赖打包成镜像，以容器方式运行。镜像可复现运行环境，但不会自动解决数据持久化、权限或网络安全。

## 示例 Dockerfile

在知识库示例目录创建 Dockerfile：

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py kb.py index.html vue.html ./
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t knowledge-demo .
docker run --rm -p 127.0.0.1:8000:8000 knowledge-demo
```

打开本机 http://127.0.0.1:8000。构建需要网络下载基础镜像和依赖；此配置只用于本地教学，容器停止后内存数据丢失。

## 部署要点

生产中需单独设计认证、TLS、密钥管理、持久存储、备份和监控。使用固定且受信任的镜像版本，限制权限，检查依赖漏洞；日志不能包含敏感文档或密钥。

练习：停止并重启容器，观察内存文档是否保留，再解释为什么不能用本示例存储重要资料。

[Docker 官方指南](https://docs.docker.com/get-started/)
