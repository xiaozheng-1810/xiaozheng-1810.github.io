# CSS：让页面有秩序地呈现

> CSS 控制元素的颜色、排版和布局；浏览器根据选择器、层叠规则与盒模型计算最终样式。

## 选择器、层叠与盒模型

选择器决定规则作用范围。样式冲突时，浏览器综合来源、重要性、层叠层、选择器优先级和出现顺序决定结果；不要依赖大量 `!important` 解决设计问题。

每个元素可看作内容、内边距、边框和外边距构成的盒子。设置 `box-sizing: border-box` 后，指定宽度包含内边距和边框，计算布局更直观。

```css
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.6; }
.card {
  padding: 1.5rem;
  border: 1px solid #d7dfea;
  border-radius: 12px;
  background: #fff;
}
.card h2 { margin-top: 0; }
```

## Flex、Grid 与响应式

Flex 适合一维排列，例如工具栏；Grid 适合二维布局，例如卡片网格。媒体查询可以根据视口调整结构，同时使用相对单位支持用户字体设置。

```css
.toolbar { display: flex; gap: 1rem; align-items: center; flex-wrap: wrap; }
.cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
@media (max-width: 48rem) {
  .cards { grid-template-columns: 1fr; }
}
button:focus-visible { outline: 3px solid #2456c0; outline-offset: 3px; }
```

## 实践要点

- 使用 CSS 变量管理颜色和间距，避免同一设计值散落各处。
- 检查对比度、键盘焦点、文字放大和窄屏布局。
- 避免只用颜色表达状态；为动画考虑 `prefers-reduced-motion`。

[MDN CSS 文档](https://developer.mozilla.org/zh-CN/docs/Web/CSS)

## 层叠、布局与响应式练习

计算样式时考虑来源、重要性、层叠层、特异性和顺序；不要认为“最后一条总是胜出”。Flex 适合一维布局，Grid 适合二维布局。

```css
:root { --space: 1rem; --ink: #1f2937; }
.layout { display: grid; grid-template-columns: minmax(0, 1fr) 18rem; gap: var(--space); }
@media (max-width: 48rem) { .layout { grid-template-columns: 1fr; } }
:focus-visible { outline: 3px solid #2563eb; outline-offset: 3px; }
```

练习：把问答区和来源区做成双列，窄屏改成单列；放大到 200% 检查文字不被截断。盒模型使用 border-box 时，声明宽度包含内边距和边框。
