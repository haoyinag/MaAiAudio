# 制作管线精选

文档复核于 2026-12-02（Asia/Shanghai）。来源事实和项目执行建议分列。

## 当前最优解法 (Do)

- **生成任务与交付状态分开**。来源事实为阿里云电商视频生成基础版区分受理、规划、生成、成功与失败，成功结果链接有时效。执行建议为按镜头记任务 ID。轮询既有任务，成功后及时转存，再验商品与画幅后入库。 [11-30 原子稿](../../../inbox/2026-11-30/pipeline-aidge-task-recovery.md) · [原始来源](https://help.aliyun.com/zh/aidge/frequently-asked-questions-and-troubleshooting-video-generate) · [原始来源](https://help.aliyun.com/zh/aidge/e-commerce-video-generation-basic-edition)
- **报价、任务失败和业务弃片分别对账**。来源事实为VisionStory 更新日志记录参考视频计价与自动或小数时长报价。腾讯云混元计费页说明按量接口调用失败不计费，资源耗尽默认不转后付费。执行建议为登记模型、分辨率、输入与目标时长，提交前报价并确认额度和后付费开关，完结后用任务 ID 关联账单和可用镜头。 [12-02 原子稿](../../../inbox/2026-12-02/pipeline-visionstory-reference-quote.md) · [原始来源](https://developers.visionstory.ai/guides/changelog) · [12-01 原子稿](../../../inbox/2026-12-01/pipeline-hunyuan-billing-failure-vs-discard.md) · [原始来源](https://cloud.tencent.com/document/product/1616/118994)

## 已知困境与避坑边界 (Don't / Bottlenecks)

- **生成任务与交付状态分开**。受理状态不足以确认结果可用。超时或报错先查任务状态与失败原因，避免盲目重复提交。
- **报价、任务失败和业务弃片分别对账**。已生成但弃用的镜头及人工等待仍需记成本。按产品和账号复核价格及扣费，勿互套。
