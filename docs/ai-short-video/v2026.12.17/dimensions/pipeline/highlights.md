# 分阶段计量

[返回制作管线](./README.md) · 2026-12-17 已核验（一手文档）

**来源事实**：PixVerse V7 API 计费秒数为输出秒数加全部参考视频总秒数向上取整一次。IMS 剪辑按成片独立计时，不足一分钟按一分钟；字幕提取另按实际处理时长收费。

## 当前最优解法 (Do)

登记参考片长度和任务号；先框选字幕 roi 试片，再确认输出短边与版本数。按账单核扣款和退款。

## 已知困境与避坑边界 (Don't / Bottlenecks)

两条 15 秒 IMS 成片各计一分钟，不合并。已执行的提取即使为空也收费；不要照搬剪辑合成失败免扣规则。

## 采集稿与复核依据

- [PixVerse V7 先合计参考视频秒数，再向上取整一次](../../../inbox/2026-12-16/pipeline-pixverse-v7-billable-input.md) · [一手原文](https://docs.platform.pixverse.ai/billing-and-usage-2394984m0)
- [阿里云 IMS 视频剪辑按每条成片分别取整](../../../inbox/2026-12-15/pipeline-ims-per-output-billing.md) · [一手原文](https://help.aliyun.com/zh/ims/video-clip)
- [IMS 提取字幕为空时，先检查字幕区域再决定是否重跑](../../../inbox/2026-12-16/pipeline-ims-caption-roi.md) · [一手原文](https://www.alibabacloud.com/help/zh/ims/support/faq-about-video-translation-and-subtitle)
