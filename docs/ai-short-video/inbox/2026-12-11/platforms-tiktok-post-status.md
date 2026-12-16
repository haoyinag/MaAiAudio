# TikTok API 将草稿交接、发帖与公开可见分开

- 主维度：`platforms`（平台技巧）
- 来源：[TikTok for Developers](https://developers.tiktok.com/docs/en/content-posting-api-reference-get-video-status)，未列明
- 采集：2026-12-11（Asia/Shanghai）
- 来源等级：平台或厂商官方文档
- 核验状态：已核验（来源核验）

## 来源明确事实

SEND_TO_USER_INBOX 表示上传已交给创作者继续处理，PUBLISH_COMPLETE 表示发帖完成，post.publish.publicly_available 是面向公开可见的独立事件。INBOX_SHARE 的一个 publish_id 可对应多条帖子。

## 分析推断与可执行做法

保存 publish_id 与实际 post_id，内部表分记待创作者操作、已发帖与已公开。遇到拉取失败先查 URL 有效性，再按官方错误类型决定是否重试。

## 已知困境与边界

撤权与文档明确不可重试的封禁类失败不应盲目重发。仅靠发帖完成无法判断公开可见；同一 publish_id 不足以给草稿路径的帖子去重。

## 地区、时效与既有条目

TikTok Content Posting API，采集时有效。补充 [抖音 H5 手动交接](../2026-12-10/platforms-douyin-h5-publish.md) 的海外回执边界。
