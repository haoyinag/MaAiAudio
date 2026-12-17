# 抖音小程序挂载

[返回平台技巧](./README.md) · 2026-12-17 已核验（一手文档）

**来源事实**：UploadParam 默认不挂载；发布并挂载成功才返回 videoId。锚点文案应描述实际服务。

## 当前最优解法 (Do)

核权限，填 app 类型、具体服务名和目标路径。分别记录发布结果、videoId，再点开核对落地页。

## 已知困境与避坑边界 (Don't / Bottlenecks)

不要只写“查看详情”。成功和失败都会触发 complete，缺 ID 时先查挂载配置，别直接重发。

## 采集稿与复核依据

- [抖音小程序把发布结果和锚点挂载分开验收](../../../inbox/2026-12-15/platforms-douyin-anchor-receipt.md) · [一手原文](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/api/open-interface/retweet/video-publish/upload-param)
- [抖音小程序锚点要写出点开后能做什么](../../../inbox/2026-12-16/platforms-douyin-anchor-copy.md) · [一手原文](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/operation/platform-capabilities/video/mount-usage-spec)
