# 抖音分享 SDK 在跳转前领单次分享标识

- 主维度 `platforms` · 采集日期 2026-12-15（Asia/Shanghai）
- 来源与等级　[抖音开放平台「查询视频发布结果」](https://partner.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/video-management/douyin/search-video/video-share-result) · 平台或厂商一手文档
- 发布或更新日期　未标明
- 核验状态　已核验（公开原文）
- 适用范围与时效　国内 · 已接入抖音分享 SDK 的应用。以采集日所读口径为准，实际使用前复核。

## 来源明确事实

官方要求在分享前获取 `share_id`，调用 SDK 时传入。需要成功回调时，生成标识需设置 `need_callback=true`；标识有效期一小时。`create_video` 事件示例包含 `share_id` 和作品标识。

## 分析与可执行做法

用户准备分享时再领标识，将其与本次素材和发起时间关联；接到事件后按标识回填作品记录。排查漏记时先看领取时间、SDK 参数和回调配置。

## 已知困境与避坑边界

标识的一小时有效期不等于审核或回调承诺时限。尚无回调时只能标记结果未确认，避免把同一作品重复投稿。

## 与既有条目的关系

与[小程序锚点回执](./platforms-douyin-anchor-receipt.md)互补。此处通过分享 SDK 关联一次分享，不复用小程序的字段契约。
