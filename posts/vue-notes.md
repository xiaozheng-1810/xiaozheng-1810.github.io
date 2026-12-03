# Vue：响应式界面与组件

> Vue 用声明式模板和响应式状态驱动界面。状态变化后，框架根据依赖更新视图，适合构建交互式页面。

## 从组件开始

Vue 3 常用单文件组件：`<template>` 描述界面，`<script setup>` 定义状态与行为，`<style>` 定义样式。

```vue
<script setup lang="ts">
import { computed, ref } from 'vue'

const name = ref('')
const greeting = computed(() => name.value.trim() ? `你好，${name.value}` : '请输入名字')
</script>

<template>
  <label for="name">名字</label>
  <input id="name" v-model="name">
  <p>{{ greeting }}</p>
</template>
```

`ref` 创建响应式值；脚本中用 `.value` 访问，模板中通常自动解包。`computed` 适合由现有状态推导结果。需要执行异步请求等副作用时，可使用 `watch`，并处理请求取消或过期结果。

## 常用模板能力

使用 `v-if` 表示条件渲染，`v-for` 渲染列表并提供稳定的 `:key`，`@click` 监听事件，`:disabled` 绑定属性。用户输入使用插值默认按文本处理；不要对不可信内容直接使用 `v-html`。

## 组件与数据流

父组件通过 props 传入数据，子组件通过 emits 通知事件；不要直接修改 props。跨页面共享状态可以使用 Pinia 等状态管理工具，简单的局部状态不必提前全局化。

## 工程实践

通过 Vue Router 组织页面和参数；API 请求封装在独立模块，区分加载、空数据和失败状态。服务端仍需校验身份与权限。使用键盘、手机尺寸及慢网络检查交互。

[Vue 官方指南](https://cn.vuejs.org/guide/introduction.html)

## 列表、组件和请求状态

```vue
<script setup lang="ts">
import { ref } from 'vue'
const loading = ref(false)
const error = ref('')
async function search() {
  loading.value = true
  error.value = ''
  try {
    const res = await fetch('/ask', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ question: '请假' }) })
    if (!res.ok) throw new Error('请求失败')
  } catch {
    error.value = '服务暂不可用'
  } finally { loading.value = false }
}
</script>
<template>
  <button :disabled="loading" @click="search">查询</button>
  <p v-if="error" role="alert">{{ error }}</p>
</template>
```

示例要求 Vue 3 和可访问的同源 /ask；开发服务器与后端分端口时需配置代理。跨域和服务端授权是不同问题。练习：把响应中的来源显示为列表，为每项使用稳定 key。
