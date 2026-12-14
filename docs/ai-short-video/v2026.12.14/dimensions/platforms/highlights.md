# 平台技巧

## 当前最优解法 (Do)

TikTok API 分记草稿交接、发帖和公开可见，按实际帖子 ID 去重。快手小程序挂载从首页普通路径复走，核对实际页与视频及提审承诺。

## 已知困境与避坑边界 (Don't / Bottlenecks)

一份 TikTok 草稿可产生多条帖子。撤权或明确不可重试的失败停止重发。快手条款限小程序挂载，检查隐藏路径、自动弹窗和站外导流。

## 溯源

2026-12-14 复核公开材料。操作步骤为编辑建议。

- [platforms-tiktok-post-status](../../../inbox/2026-12-11/platforms-tiktok-post-status.md) · [来源 1](https://developers.tiktok.com/docs/en/content-posting-api-reference-get-video-status)
- [platforms-kuaishou-mount-page-preflight](../../../inbox/2026-12-14/platforms-kuaishou-mount-page-preflight.md) · [来源 1](https://open.kuaishou.com/docs/operate/specification/plcRelevanceStandard/plcRelevanceGuide)
