# 抖音小程序把发布结果和锚点挂载分开验收

- 主维度 `platforms` · 采集日期 2026-12-15（Asia/Shanghai）
- 来源与等级　[抖音开放平台 UploadParam](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/api/open-interface/retweet/video-publish/upload-param) · 平台或厂商一手文档
- 发布或更新日期　未标明
- 核验状态　已核验（公开原文）
- 适用范围与时效　国内 · 抖音小程序视频发布组件。以采集日所读口径为准，实际使用前复核。

## 来源明确事实

`complete` 在成功和失败时都执行。按 `UploadParam` 的成功回调契约，发布且成功挂载锚点时才返回 `videoId`。`anchorType` 默认 `none`，挂小程序需要相应权限。

## 分析与可执行做法

要挂载的作品在出片单记录锚点类型和落地页，发布后分别记成功或失败回调以及返回的 `videoId`。缺 ID 时先核对是否要求挂载、权限和发布结果，再决定是否重发。

## 已知困境与避坑边界

单凭完成回调不能计为发布成功；没有锚点 ID 也不足以认定视频上传失败。回调没有证明曝光、审核时长或成交。

## 与既有条目的关系

[12-14 快手挂载页验收](../2026-12-14/platforms-kuaishou-mount-page-preflight.md)查页面；此处核对抖音小程序的回执字段。
