# JavaScript：让网页响应用户

> JavaScript 处理数据、响应事件和访问网络。浏览器提供 DOM 等 Web API，JavaScript 本身也可在其他运行环境中使用。

## 数据、函数与作用域

`const` 用于不重新赋值的绑定，`let` 用于需要重新赋值的变量。数组和对象可以通过函数组织数据；对象的 `const` 绑定并不意味着内容不可修改。

```javascript
const tasks = [{ id: 1, title: "学习 DOM", done: false }];
function completedCount(items) {
  return items.filter(item => item.done).length;
}
console.log(completedCount(tasks));
```

`===` 比较时不会进行宽松相等的隐式类型转换。闭包指函数可以访问其创建时所处词法作用域中的变量，常用于封装状态和事件处理。

## DOM 与事件

```html
<button id="add" type="button">增加</button>
<output id="count">0</output>
<script>
  let count = 0;
  const output = document.querySelector('#count');
  document.querySelector('#add').addEventListener('click', () => {
    count += 1;
    output.textContent = String(count);
  });
</script>
```

使用 `textContent` 插入文本，避免将不可信字符串直接赋给 `innerHTML`。事件会传播；给父元素绑定事件并判断目标，适合动态列表的事件委托。

## 异步与网络

```javascript
async function loadPosts() {
  try {
    const response = await fetch('/api/posts');
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return await response.json();
  } catch (error) {
    console.error('加载失败', error);
    return [];
  }
}
```

`fetch` 遇到网络错误会拒绝 Promise，但 HTTP 404 或 500 通常需要检查 `response.ok`。异步代码不能假设请求总按发起顺序完成；搜索场景应处理过期响应。

## 实践要点

- 用模块组织代码，避免全局变量；对输入和接口响应进行校验。
- 浏览器同源策略与 CORS 影响跨域请求；CORS 不能替代服务端认证授权。
- 使用浏览器开发者工具查看 Console、Network 和断点。

[MDN JavaScript 指南](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Guide)

## 异步、错误和事件循环

同步代码执行完后，事件循环会在适当时机处理任务和微任务。Promise 的 then 回调属于微任务；不要仅凭“写在后面”判断异步结果顺序。

```javascript
async function ask(question) {
  const response = await fetch('/ask', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({question})
  });
  if (!response.ok) throw new Error('请求失败：' + response.status);
  return response.json();
}
```

这个函数需要先启动知识库示例服务。页面应分别展示加载、无结果和失败状态；使用 textContent 输出不可信文本。练习：连续发送两个问题时，防止较早请求覆盖较新结果。
