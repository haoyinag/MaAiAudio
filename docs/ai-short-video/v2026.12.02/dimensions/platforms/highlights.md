# 平台技巧精选

文档复核于 2026-12-02（Asia/Shanghai）。来源事实和项目执行建议分列。

## 当前最优解法 (Do)

- **个人微短剧排期纳入人工审核**。来源事实为广电总局 12 月 1 日部署提出个人上传走专门入口、全量纳审，并要求人审和存量治理。执行建议为向目标平台核实入口与资格，保存送审回执，预留返修时间并复核存量。 [12-02 原子稿](../../../inbox/2026-12-02/platforms-microdrama-ugc-review.md) · [原始来源](https://xinwen.bjd.com.cn/content/5f2a12bbe4b0d7d5fee7a10d/s6b0eee7fe4b039a8e2f446ad.html) · [原始来源](https://www3.xinhuanet.com/politics/20261202/ffed5874fd214298a937449fd1a5d75b/c.html)
- **Shorts 用相关视频连接下一集**。来源事实为YouTube 帮助说明高级功能频道可在 Studio 为 Short 添加本频道的公开视频或不公开列出的视频。执行建议为确认权限和目标视频可见性，再配置预告、正片或下一集，最后用观众视角验链接。 [12-01 原子稿](../../../inbox/2026-12-01/platforms-youtube-shorts-related-video.md) · [原始来源](https://support.google.com/youtube/answer/14075157?hl=en)
- **抖音旧看板缺字段时核端内**。来源事实为抖音公告列明部分移动与网站应用接口移除 `is_reviewed` 或 `video_status`。执行建议为将公告范围内的缺值标为待确认，按账号及接口核对，并查端内可见性和处理通知。 [11-30 原子稿](../../../inbox/2026-11-30/platforms-douyin-review-fields.md) · [原始来源](https://developer.open-douyin.com/forum/bulletin/post/6736c38048f043667b75f70a)

## 已知困境与避坑边界 (Don't / Bottlenecks)

- **个人微短剧排期纳入人工审核**。部署文件无法证明各平台入口已上线、审核耗时或通过率。普通投稿的上传状态不足以确认剧集过审。
- **Shorts 用相关视频连接下一集**。私密视频和其他频道视频不符合此入口条件。点击与续看需要自行测量。
- **抖音旧看板缺字段时核端内**。旧 `is_reviewed=true` 覆盖通过和失败。不可据缺值判审核结果或推荐量。
