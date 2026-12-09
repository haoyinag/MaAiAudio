# IMS 批量合成前拦截异常时间线时长

- 主维度 `pipeline` · 2026-12-09（Asia/Shanghai）· 已核验（文档，未跑任务）。
- [阿里云 IMS 智能生产制作常见问题](https://www.alibabacloud.com/help/zh/ims/support/intelligent-production-making-faq)，一手厂商故障文档；发布日期未确认。适用于 IMS 时间线剪辑；生产前复核所选地域、接口与计费条款。
- **来源事实：** 厂商记录过单任务异常合成到十万秒量级；剪辑按处理时长计费。只设 `TimelineIn` / `TimelineOut` 可能按原始素材时长处理，应核对它们与素材 `In` / `Out` 的成对设置。
- **推断与做法：** 从分镜表定成片上限，渲染提交前校验源裁切和时间线终点，超界即拦截；先用 1–2 条代表任务对账再放量。
- **边界：** 成功状态也可能代表超长且已计费的废片；个案不代表发生率或退款承诺。补充[模型延长计费](../2026-12-08/pipeline-happywan-extension-billing.md)之后的剪辑成本门禁。
