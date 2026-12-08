# 2026-12-08 六维扫描账本

采集日按 Asia/Shanghai。爬虫 coverage（general / platforms / types / pipeline / growth / compliance）为 0 / 0 / 0 / 1 / 0 / 0，region_counts 为国内 0 / 海外 1。Google News RSS 被 robots 拒绝，公开网页搜索返回了候选。先按六维分别中英补扫，再打开原始页面核验及用来源标识、机制关键词在全库（含历史摘要、原子与 PLAYBOOK）查重。前两次采集（12-04、12-07）六维均有晋升。

以下按可辨识线索或待查问题计数，同题同帖合并；包含待核验和淘汰项。国内 23 / 海外 15（约 61:39）。各维仍低于 8 条发现目标，缺口见各节。

## general

候选 **6**（国内 4 / 海外 2）。定向检索：万相 可灵 视频生成 运镜 失败样本 动作 崩坏 官方；万相 视频生成 负面提示词 失败 闪烁 局部；Seedance 运镜 提示词 遮挡；AI video generation camera motion prompting failure breakdown Runway Veo limitations。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [万相 3.0 用编号路径约束复杂运镜](./general-wan-camera-path.md) | 内 | 已晋升 | 原文已核，操作增量见原子 |
| [可灵动作控制 API](https://docs.qingque.cn/d/home/eZQAyImcbaS0fz-8ANjXvU5ed?identityId=1oEG9JKKMFv) | 内 | 待核验 | 需与旧可灵主体绑定和路由记录区分，并确认产品版本下多人参考提取策略 |
| [Veo 26 次失败的创作者视频](https://www.youtube.com/watch?v=3lzMkigMvD8) | 外 | 待核验 | 缺逐次输入、完整输出及选择口径 |
| [CVPR Motion Prompting 拉伸与新增物体样本](https://openaccess.thecvf.com/content/CVPR2025/papers/Geng_Motion_Prompting_Controlling_Video_Generation_with_Motion_Trajectories_CVPR_2025_paper.pdf) | 外 | 待核验 | 缺生产模型同条件复现，研究模型失败不能外推 |
| 派派提示词汇编 | 内 | 淘汰 | 汇编重复原厂指南 |
| 成都理工可灵 1.0 运镜案例 | 内 | 淘汰 | 型号旧，未提供当前边界 |

发现缺口：商业废片率缺逐镜数据，若干搜索命中为旧型号或转载。

## platforms

候选 **6**（国内 4 / 海外 2）。定向检索：抖音 快手 短剧 审核 拒审 限流 规则；抖音 短剧 审核 驳回 重审 修改 回调；YouTube Shorts TikTok recommendation demonetization reused content appeal；Shorts appeal video monetization channel production process。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [YouTube YPP 申诉先保存频道级制作证据](./platforms-youtube-channel-appeal.md) | 外 | 已晋升 | 原文已核，操作增量见原子 |
| [抖音短剧小程序广告送审公告（两个版本合并）](https://developer.open-douyin.com/forum/bulletin/post/6576d8dc41dcfdfb21a9ff40) | 内 | 待核验 | 缺当前公告生效状态与仍在使用的后台入口 |
| 抖音正片、二创及广告素材治理公告 | 内 | 淘汰 | 已覆盖题材审核，未给出新的后台处置口径 |
| [抖音违规片名治理](https://developer.open-douyin.com/forum/bulletin/post/67769bdfcdcd33230b320560) | 内 | 待核验 | 缺新版审核执行样本与通用范围 |
| 中国网络视听协会平台下架汇总 | 内 | 淘汰 | 历史二手汇总，具体处置需回官方公告 |
| Shorts 原创推荐公告（同帖多 URL 合并） | 外 | 淘汰 | 10-23 已有原创分发原子 |

发现缺口：国内当前拒审样本和后台状态缺公开证据。

## types

候选 **6**（国内 5 / 海外 1）。定向检索：AI漫剧 数字人口播 制作 同质化 废片 失败；腾讯云 数智人 多音字 字幕 SSML、透明 WebM 绿幕；faceless vertical microdrama avatar production failure lip sync HeyGen。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [腾讯云口播数智人先确定透明输出格式](./types-tencent-avatar-alpha.md) | 内 | 已晋升 | 原文已核，操作增量见原子 |
| 腾讯云进阶接口 SSML | 内 | 待核验 | 缺按音色区分的读音修正短样及失败反馈 |
| [腾讯云多人播报产品说明](https://cloud.tencent.com/document/product/1240/101987) | 内 | 待核验 | 缺多人角色与时间段的请求字段 |
| 腾讯云播报录制指引 | 内 | 淘汰 | 11-30 已有拍摄背景边界 |
| [腾讯云透明 WebM 播放 FAQ](https://cloud.tencent.com/document/product/1240/93163) | 内 | 待核验 | 缺目标剪辑器导入与导出验证 |
| 海外无脸连载/口型失败 | 外 | 待核验 | 缺可复核分集留存与逐镜口型失败样本 |

发现缺口：剧情和无脸样本缺可复算留存或口型验收。

## pipeline

候选 **7**（国内 3 / 海外 4）。定向检索：HappyWan 45秒 万相 视频 制作 瓶颈 积分 计费 失败；阿里云 HappyWan API 计费；fal HappyWan 45 seconds workflow credits cost burn failure retry。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [HappyWan 先按延长方向核对计费时长](./pipeline-happywan-extension-billing.md) | 内 | 已晋升 | 原文已核，操作增量见原子 |
| [Unite.AI HappyWan（爬虫）](https://www.unite.ai/alibabas-happywan-arrives-on-fal-with-45-second-ai-video-generation) | 外 | 淘汰 | 核心上限由百炼和 fal 核验，二手稿不另立条目 |
| [fal HappyWan 文生视频端点](https://fal.ai/models/alibaba/happy-wan/text-to-video) | 外 | 淘汰 | 本次网页工具无法访问，未用作事实 |
| [fal HappyWan 首发页](https://fal.ai/happy-wan) | 外 | 已晋升 | 与国内 API 组成同一原子；仅互证单次生成上限 |
| [百炼 HappyWan 优速计费回退](https://help.aliyun.com/zh/model-studio/video-generate-edit-model/) | 内 | 待核验 | 缺订单账单对应的实际推理档位证据 |
| 万相公开网页作为视频参考 | 内 | 待核验 | 缺公开网页正文提取失败的对照样本 |
| HappyWan 商业样片评测 | 外 | 待核验 | 缺镜头验收、废片和实际账单 |

发现缺口：新模型真实废片账单和跨端点计费样本不足。

## growth

候选 **6**（国内 2 / 海外 4）。定向检索：巨量引擎 短剧 投流 ROI 退款 亏损 分账；抖音短剧投流 ROI 退款数据；short video monetization ROI pitfalls incremental ROAS refunds YouTube demonetization；TikTok Shop Ads Maximize Net Sales。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [TikTok 净销售额优化要对账退款广告费](./growth-tiktok-net-sales.md) | 外 | 已晋升 | 原文已核，操作增量见原子 |
| TikTok Product GMV Max 归因与报表 | 外 | 淘汰 | 12-07 已入库；报表与归因文档合为一条 |
| [YouTube Shorts 收益政策](https://support.google.com/youtube/answer/12504220) | 外 | 淘汰 | 已有收益门槛与收益池条目 |
| 短视频低 RPM 个案 | 外 | 待核验 | 缺账单、周期与合格观看分母 |
| 国内短剧投流失败与退款对账 | 内 | 待核验 | 缺同剧收入实收、投流支出和退款明细 |
| 国内投放平台机会与政策材料 | 内 | 待核验 | 缺可匹配的订单归因和成本对照 |

发现缺口：短剧项目盈亏明细稀少，海外结果多为既有规则。

## compliance

候选 **7**（国内 5 / 海外 2）。定向检索：AI短视频 标识 肖像 声音 侵权 典型案例；网信 AI 标识 删除 篡改；市场监管总局 AI 广告典型案例；AI video disclosure copyright likeness takedown synthetic video official case。

| 线索 | 来源侧 | 处置 | 理由或缺失证据 |
| --- | --- | --- | --- |
| [AI 广告封面应合审职业形象、文案与促销场景](./compliance-samr-ai-ad-role.md) | 内 | 已晋升 | 原文已核，操作增量见原子 |
| [最高法委托带货合成肖像声音案](https://www.court.gov.cn/zixun/xiangqing/512041.html) | 内 | 淘汰 | 11-23 已有委托商家审核义务条目 |
| [最高法 AI 配音侵权典型案例](https://www.court.gov.cn/zixun/xiangqing/467631.html) | 内 | 待核验 | 需核对完整案例对不同参与者义务的区分 |
| [网信办无 AI 标识虚假信息通报](https://www.cac.gov.cn/2026-02/12/c_1772636033171974.htm) | 内 | 淘汰 | 11-11 已收录同一通报 |
| 网信办短视频标注治理 | 内 | 淘汰 | 既有六类标签和摆拍执法条目已覆盖 |
| 海外 Seedance 权利人指控 | 外 | 待核验 | 缺对相关主张的原始文件和可确认的处理结果 |
| Carlin 合成节目和解报道 | 外 | 待核验 | 缺法院原始和解文件及条款适用范围 |

发现缺口：境外权利争议缺可核对的原始处置材料。
