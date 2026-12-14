# 制作管线

## 当前最优解法 (Do)

腾讯云 MPS 先审大纲与配音动效阶段，再确认合成。Runway 后期保存阶段产物与参数。补跑前按原任务核状态、返回结果与实际用量，用全成本除以验收可用秒。

## 已知困境与避坑边界 (Don't / Bottlenecks)

等待人工确认属于流程状态。Runway 前置成功步骤可已扣费。fal 排队截止在起跑前执行，客户端超时或在途取消受理后仍可能出片。TokenHub 核最终返回与模型账单，厂商返回与剪辑验收分别判断。

## 溯源

2026-12-14 复核公开材料。操作步骤为编辑建议。

- [pipeline-tencent-mps-stage](../../../inbox/2026-12-10/pipeline-tencent-mps-stage.md) · [来源 1](https://cloud.tencent.com.cn/document/product/862/138039)
- [pipeline-runway-finish-checkpoints](../../../inbox/2026-12-11/pipeline-runway-finish-checkpoints.md) · [来源 1](https://dev.runwayml.com/learn/edit-and-finish-video-api)
- [pipeline-fal-queue-timeout-cancel](../../../inbox/2026-12-14/pipeline-fal-queue-timeout-cancel.md) · [来源 1](https://fal.ai/docs/documentation/model-apis/inference/queue)
- [pipeline-tokenhub-video-retry-billing](../../../inbox/2026-12-14/pipeline-tokenhub-video-retry-billing.md) · [来源 1](https://cloud.tencent.com/document/product/1823/130054)
