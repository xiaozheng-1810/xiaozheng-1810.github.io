# TypeScript：给 JavaScript 增加类型

TypeScript 在开发阶段检查类型，编译后运行的是 JavaScript。类型标注不会自动验证来自网络的真实数据。

```typescript
type Source = { source: string; text: string };
type Answer = { answer: string; sources: Source[] };

function render(answer: Answer): string {
  return answer.sources.map(item => item.source).join(', ');
}
console.log(render({ answer: '结果', sources: [] }));
```

将代码保存为 demo.ts；安装 TypeScript 后运行 npx tsc demo.ts，再用 Node 运行输出的 JavaScript。实际网络响应应通过运行时验证或显式检查，不能仅用类型断言消除错误。

练习：为 loading、success、error 建立联合类型，并在页面上分别显示。

[TypeScript 手册](https://www.typescriptlang.org/docs/handbook/intro.html)
