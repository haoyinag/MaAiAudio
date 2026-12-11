# 多语配音先按下一句空档选择重生模式

- 主维度：`types`（类型技巧）
- 来源：[ElevenLabs](https://elevenlabs.io/docs/eleven-creative/products/dubbing/dubbing-studio)，未列明
- 采集：2026-12-11（Asia/Shanghai）
- 来源等级：平台或厂商官方文档
- 核验状态：已核验（来源核验）

## 来源明确事实

Dubbing Studio 文档说明固定时长重生默认保持片段时间，台词改动较大可能影响语速。动态重生可调整时长，在下一片段前没空档时可能失步或失败；此配音功能没有内置唇同步。

## 分析推断与可执行做法

按画面与下一句的入点验收。镜头紧贴时先压缩译文，再对单条配音重生。留有空档时才试动态模式，并回放接缝。

## 已知困境与边界

适用于重配已有视频的台词。原始旁白 TTS 是另一工作流。画面对口型有要求时需单独验收。

## 地区、时效与既有条目

ElevenLabs Dubbing Studio，采集时文档所列模式。补充 [YouTube 自动配音审核](../2026-12-02/types-youtube-dub-review.md) 的逐句重生边界。
