# 类型技巧精选

文档复核于 2026-12-02（Asia/Shanghai）。来源事实和项目执行建议分列。

## 当前最优解法 (Do)

- **双人同框对白分人驱动**。来源事实为Runway Act-Two 官方教程以同一底片裁出单人，分别驱动后合成。执行建议为先对齐表演与底片时长，叠回同一位置，查对白轮次、背景运动与接边。 [11-27 原子稿](../../../inbox/2026-11-27/types-act-two-dialogue.md) · [原始来源](https://help.runwayml.com/hc/en-us/articles/41748090660499-Creating-Multi-Character-Dialogues-with-Act-Two)
- **数字人口播分开验读音和字幕**。来源事实为阿里云虚拟数字人支持部分 SSML 读音标签，IMS 云剪辑支持同步字幕轨。执行建议为先试听品牌词、人名、金额和单位，再入口型合成。保留显示稿和独立字幕轨，复查竖屏遮挡。 [12-02 原子稿](../../../inbox/2026-12-02/types-avatar-pronunciation-preflight.md) · [原始来源](https://help.aliyun.com/zh/avatar/avatar/developer-reference/use-ssml) · [12-01 原子稿](../../../inbox/2026-12-01/types-ims-avatar-editable-caption-track.md) · [原始来源](https://help.aliyun.com/zh/ims/user-guide/creating-a-digital-human-video-synthesis-task)
- **出海口播试听后发布配音**。来源事实为YouTube 帮助列出自动配音语言轨的预览和发布控制。执行建议为设置源语种，逐轨听专名、剧情线索和商品承诺，人工决定是否放出配音。 [12-02 原子稿](../../../inbox/2026-12-02/types-youtube-dub-review.md) · [原始来源](https://support.google.com/youtube/answer/15569972?hl=en-386)

## 已知困境与避坑边界 (Don't / Bottlenecks)

- **双人同框对白分人驱动**。时长差可能造成倒放填充。遮挡无法隔离时可先试拍正反打。
- **数字人口播分开验读音和字幕**。`phoneme` 不支持英文文本，2D 流式接口不支持 SSML。自动字幕仍须人工校词、断句。
- **出海口播试听后发布配音**。自动配音无法直接编辑，语种和视频资格按 Studio 实际显示复核。
