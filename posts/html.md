# HTML：网页内容与语义

> HTML 描述网页的内容和结构。浏览器根据标记构建 DOM，再结合 CSS 和 JavaScript 展示和交互。

## 从一份页面开始

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>学习记录</title>
</head>
<body>
  <header><h1>学习记录</h1></header>
  <main>
    <article>
      <h2>今天的目标</h2>
      <p>理解网页的语义结构。</p>
      <a href="https://developer.mozilla.org/zh-CN/docs/Web/HTML">阅读 HTML 文档</a>
    </article>
  </main>
  <footer>持续学习</footer>
</body>
</html>
```

`head` 放标题、编码等元数据；`body` 是页面内容。标签通常由开始标签、内容和结束标签组成；`img`、`input` 等是空元素。

## 用语义组织内容

标题按内容层级使用；`nav` 表示导航、`main` 表示主要内容、`article` 适合独立内容。使用按钮执行操作，用链接导航；不要为了外观选择元素。语义有助于键盘用户和辅助技术理解页面。

图片应提供有意义的替代文本：`<img src="diagram.png" alt="用户请求经过服务端后访问数据库的流程图">`。纯装饰图片可用空的 `alt=""`。

## 表单与验证

```html
<form action="/search" method="get">
  <label for="keyword">关键词</label>
  <input id="keyword" name="q" required>
  <button type="submit">搜索</button>
</form>
```

`label` 将名称关联到控件；`name` 决定提交字段名。浏览器的 `required` 能提供即时提示，但服务端仍必须验证输入和权限。

## 实践要点

- 一个页面的标题结构要反映内容关系，不要为了字体大小跳级。
- 表格用于表格数据；布局交给 CSS。确保文字在缩放时仍可阅读。
- 对用户输入进行恰当的转义和服务端验证，避免把不可信内容当作 HTML 注入。

[MDN HTML 文档](https://developer.mozilla.org/zh-CN/docs/Web/HTML)
