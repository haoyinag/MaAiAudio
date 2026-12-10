# 数字人口播用人声表演引导节奏

- 主维度：`types`
- 来源：[HeyGen Help Center](https://help.heygen.com/en/articles/17756130-how-to-use-speech-to-speech-voice-mirroring-in-heygen)
- 发布日：未记录明确发布日期。采集日：2026-12-10（Asia/Shanghai）。
- 来源等级与状态：官方文档，单一来源，已打开核对。
- 来源事实：Studio 的 Voice Mirroring 用录音引导节奏和表达，选定声线决定声音身份。Speech to Speech API 生成 WAV，后续的视频生成和口型同步需要独立的步骤，接口仅支持工作区中可用的 Instant Voice。
- 分析与做法：先用单人干声录短段，检查停顿、强调和转写；选定有权使用的声线后预览场景，合成后复核口型与节拍。
- 已知困境与边界：重叠人声和背景音乐会降低输入质量。Professional Voice Clone 当前不适用于该 API；上线前按工作区权限复查。
- 适用范围与时效：上述产品与入口，以当前公开文档为准。上线前按地区和账号复核，本轮未实测。
- 与既有条目关系：补充 [数字人口播质量验收](../2026-11-15/类型技巧-数字人口播按场景与四项质量轴验收.md) 的表演输入和 WAV 中间产物。
