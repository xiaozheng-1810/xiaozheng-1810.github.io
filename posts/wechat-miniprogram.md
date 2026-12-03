# 微信小程序：页面、数据与交互

> 小程序运行在微信提供的环境中，使用 WXML 描述视图、WXSS 描述样式、JavaScript 实现页面逻辑，并通过配置组织页面。

## 文件与运行方式

一个页面通常包含 `.wxml`、`.wxss`、`.js` 和 `.json`。项目在 `app.json` 注册页面；用微信开发者工具创建项目、编译并预览，实际设备体验仍需真机检查。

## 示例：计数器页面

页面路径 `pages/index/index` 应在 `app.json` 的 `pages` 中注册。

```json
{"pages": ["pages/index/index"], "window": {"navigationBarTitleText": "学习笔记"}}
```

```html
<!-- pages/index/index.wxml -->
<view class="page">
  <text>当前数量：{{count}}</text>
  <button bindtap="increment">增加</button>
</view>
```

```javascript
// pages/index/index.js
Page({
  data: { count: 0 },
  increment() {
    this.setData({ count: this.data.count + 1 });
  }
});
```

```css
/* pages/index/index.wxss */
.page { padding: 32rpx; }
```

`data` 保存页面数据，`setData` 更新视图；`bindtap` 绑定交互。页面生命周期用于初始化和清理，避免重复注册监听器。

## 网络与发布

使用 `wx.request` 访问服务端时，需要按平台要求配置合法域名及 HTTPS。登录态应由服务端校验；前端隐藏按钮不能代替权限控制。开发者工具和真机在网络、权限与性能上可能不同，发布前应验证目标机型和异常状态。

[微信小程序官方文档](https://developers.weixin.qq.com/miniprogram/dev/framework/)

## 设备能力与页面生命周期

小程序并非普通浏览器网页。页面通过 onLoad、onShow 等生命周期处理不同阶段，网络、存储和设备能力使用平台 API；界面与逻辑层的更新通过 setData 进行。

```javascript
Page({
  data: { loading: false, message: '' },
  onShow() { this.setData({ message: '页面已显示' }); },
  onUnload() { /* 清理定时器或监听 */ }
});
```

接入网络时配置合法域名，并在开发工具和真机验证 HTTPS、授权、失败提示与弱网行为。练习：为上传按钮增加加载和失败状态；不要将密钥硬编码在小程序。
