# Vue 工程：路由、状态与接口

Vue Router 管理路由；Pinia 适合跨组件或跨页面共享状态；仅在单个组件使用的数据先保留在组件内。请求封装应区分 HTTP 错误、网络错误和空数据。

```typescript
export async function ask(question: string) {
  const res = await fetch('/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  })
  if (!res.ok) throw new Error('接口请求失败')
  return res.json()
}
```

该函数需要同源后端或开发代理，服务端负责输入验证与授权。组件应显示加载、成功、无资料和失败四种状态。

练习：把来源列表拆成子组件，通过 props 传值、通过 emits 回传用户操作。

[Vue Router](https://router.vuejs.org/zh/) · [Pinia](https://pinia.vuejs.org/)
