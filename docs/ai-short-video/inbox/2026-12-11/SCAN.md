# 2026-12-11 六维扫描账本

采集日按 Asia/Shanghai。先用爬虫覆盖和中英文补扫建立候选池，覆盖制作技巧、端到端工作流、失败样本及成本边界、增长与合规。再以官方原文和历史条目的 URL、主题、字段与操作口径分层核验，范围含现行 PLAYBOOK、历日 DIGEST、原子稿及历史快照。12-09 与 12-10 六维均有晋升，无连续两次空窗维度。

爬虫原始覆盖为 general 2、platforms 0、types 0、pipeline 4、growth 0、compliance 0。国内 2、海外 2，共 4 条唯一线索，跨维标签可重复。Google News RSS 因 robots 被拒，改用公开网页搜索和原站。下表按维度记录候选主题，每组佐证只算一个主题，同一线索跨维可重复（如 Xconda）。国内按来源归属统计，中文在线虽研究海外市场，仍计国内。总计 53 个维度候选记录，国内 32、海外 21（约 60:40）。

| 维度 | 爬虫 | 补扫 | 国内/海外 | 已晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 2 | 6 | 5/3 | 1 | 3 | 4 |
| pipeline | 4 | 6 | 6/4 | 1 | 4 | 5 |
| platforms | 0 | 8 | 5/3 | 2 | 4 | 2 |
| types | 0 | 8 | 5/3 | 1 | 2 | 5 |
| growth | 0 | 10 | 6/4 | 2 | 2 | 6 |
| compliance | 0 | 9 | 5/4 | 2 | 0 | 7 |

## general · 通用技巧

检索式：`万相 可灵 Vidu Seedance 图生视频 运动 控制 提示词 失败 使用限制 阿里云 火山引擎 镜头 技巧`；`阿里云 万相 视频 运镜参考 相机轨迹 参考视频 镜头 失败 提示词 海螺 Hailuo 官方`；`AI video generation prompting production failure motion control framing Runway Luma Adobe Google first last frame constraints documentation`；`Cubeberry Xconda rehearsal 3D official Magnific Hollywood AI 2026 research report HappyWan 阿里 45 秒 官方`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 淘汰 | [产品经理提示词（爬虫）](https://www.36kr.com/p/3671174024258438) | 主题为产品经理协作，缺少短视频动作或成片证据 |
| 外 | 待核验 | [Xconda 三维预排（爬虫）](https://www.prnewswire.com/news-releases/xconda-developed-by-cubeberry-lets-producers-rehearse-ai-video-in-3d-before-they-generate-it-302963298.html) | 厂商通稿可核功能自述，返工降幅缺逐镜日志、配对基线和样本选择说明 |
| 中 | 已晋升 | [HappyWan 分段容量](https://help.aliyun.com/zh/model-studio/happywan-video-generation-prompt-guide) | 官方明确动作压缩、语速和遗漏边界 |
| 中 | 淘汰 | [Vidu 运动词表](https://help.aliyun.cn/zh/model-studio/vidu-video-generation-prompt-guide) | 与 12-03 Vidu 主体及运镜分写重叠 |
| 中 | 淘汰 | [Seedance 提示词建议](https://console.volcengine.com/ark/region%3Acn-beijing/docs/video-generation-tutorial) | 主体和镜头运动分写已覆盖 |
| 中 | 淘汰 | [多模型提示词词表](https://www.lmylab.com/guides/ai-video-prompt-guide) | 二手整理，版本契约回到各厂商官方资料 |
| 外 | 待核验 | [轨迹控制失败图例](https://openaccess.thecvf.com/content/CVPR2025/papers/Geng_Motion_Prompting_Controlling_Video_Generation_with_Motion_Trajectories_CVPR_2025_paper.pdf#page=7) | 论文证实角被锁进背景及棋子增殖，待补可用生产模型的同条件复现和输入契约 |
| 外 | 待核验 | [CATACOMBES 对话越轴](https://www.creativebloq.com/ai/how-a-filmmaker-turned-a-10-year-old-unmakeable-movie-idea-into-reality-with-ai) | 导演口述可追溯，缺可逐镜对照的失败原片、站位板及验收记录 |

晋升原子：[HappyWan 先为动作与台词留足每段时长](./general-happywan-time-budget.md)。

剩余缺口：没有带分母的跨模型废片率。

## pipeline · 制作管线

检索式：`AI 短视频 端到端 分镜 生成 合成 剪辑 云 API 制作瓶颈 失败 重试 计费 积分 万相 火山引擎 腾讯云 官方`；`视频生产 腾讯云 阿里云 智能媒体 制作 异步 合成 失败 OSS 任务有效期 视频 费用 官方`；`AI video end to end production workflow generate edit stitch failure cost credit burn Runway Luma Adobe API documentation credits retry`；`video production failure case breakdown AI animation Catacombs Mendiboure 3229 original production workflow credits Luma failed refund API`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 淘汰 | [产品经理提示词（爬虫）](https://www.36kr.com/p/3671174024258438) | 与视频制作管线无直接关系 |
| 外 | 待核验 | [Xconda 预排（爬虫）](https://finance.yahoo.com/technology/ai/articles/xconda-developed-cubeberry-lets-producers-120000773.html) | 已追到公司通稿；缺预排工时和生成重试明细，不能估净成本 |
| 中 | 淘汰 | [HappyWan 长叙事报道（爬虫）](https://news.qq.com/rain/a/20261209A0FPZ100) | 原页不可达；官方 45 秒上限已见 12-08，时长不证明成片率 |
| 外 | 待核验 | [Magnific 行业积分报告（爬虫）](https://www.prnewswire.com/news-releases/magnific-releases-inaugural-hollywood-and-ai-in-2026-report-revealing-how-film-professionals-are-driving-the-next-wave-of-ai-video-creation-302963276.html) | 通稿可读，完整报告入口不可读，缺分组样本及分母、废片与成片成本口径 |
| 中 | 淘汰 | [腾讯云文档生视频](https://cloud.tencent.com/document/product/862/138039) | 12-10 已收阶段审核与临时链接 |
| 中 | 淘汰 | [混元失败不扣积分](https://cloud.tencent.cn/document/product/1616/118994) | 12-01 已收平台失败与人工弃片区分 |
| 中 | 待核验 | [阿里云 IMS 素材与异步合成](https://www.alibabacloud.com/help/zh/ims/developer-reference/api-ice-2020-11-09-submitmediaproducingjob) | 原文允许公网源但更慢，与检索摘要不一致；缺区域和素材大小固定的时延对照 |
| 中 | 待核验 | [多厂商重复请求与双扣](https://developer.volcengine.com/articles/7683060714466902025) | 社区建议，缺各 API 幂等契约、同请求任务与扣费流水 |
| 外 | 已晋升 | [Runway 后期阶段恢复](https://dev.runwayml.com/learn/edit-and-finish-video-api) | 官方明确重试范围与 Workflow 已成功步骤账单 |
| 外 | 淘汰 | [Runway 积分计费总览](https://help.runwayml.com/hc/en-us/articles/15124877443219-How-do-credits-work) | 通用费率无法回答阶段失败问题，积分对账已覆盖 |

晋升原子：[快手分片上传后单独验转码](./platforms-kuaishou-upload-transcode.md) · [TikTok API 将草稿交接、发帖与公开可见分开](./platforms-tiktok-post-status.md)。

剩余缺口：缺含弃片、重试和可用成片秒的可审计全成本记录。

## platforms · 平台技巧

检索式：`site:open.douyin.com 抖音 视频发布 接口 失败 超时 分片 上传 短视频`；`site:open.kuaishou.com 快手 短视频 发布 接口 审核 失败 状态`；`site:member.bilibili.com 视频 投稿 二创 审核 退回 封面 创作中心`；`site:support.google.com/youtube Shorts 上传 可见性 Shorts 编辑 封面 禁止 限制 广告`；`TikTok developer Content Posting API upload status PULL_FROM_URL download failure no retry Direct Post verified audit YouTube Shorts upload processing failed Instagram recommendations original duplicate content official`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 已晋升 | [快手内容开放上传 FAQ](https://open.kuaishou.com/platformDocs/other/commonProblem.html) | 上传收件与转码失败分开 |
| 中 | 淘汰 | [快手小说剧上传 FAQ](https://open.kuaishou.com/docs/operate/specification/integrationGuide/apiGuide.html) | 重复 11-26 |
| 中 | 待核验 | [抖音分片上传](https://open.douyin.com/platform/resource/docs/openapi/video-management/douyin/create/slice-upload/) | 画幅措辞矛盾，需平台勘误；失败缺请求与网关日志 |
| 中 | 待核验 | [抖音通用状态码](https://open.douyin.com/platform/resource/docs/develop/common-tools/status-code/) | 缺各端点的重试规则与回执 |
| 中 | 待核验 | [快手 SDK](https://open.kuaishou.com/platform/openApi?group=GROUP_OPEN_PLATFORM&menu=11) | 缺对应 SDK 版本、设备及失败复现 |
| 外 | 已晋升 | [TikTok 发帖状态](https://developers.tiktok.com/docs/en/content-posting-api-reference-get-video-status) | 官方分发、发帖与公开状态语义可核 |
| 外 | 淘汰 | [Shorts 广告与不合格内容](https://support.google.com/youtube/answer/12929256?co=YOUTUBE._YTVideoType%3Dshorts&hl=zh-Hans) | 重复 11-09 合格观看和 11-23 原创门槛 |
| 外 | 待核验 | [跨平台短视频自动发布失败](https://www.reddit.com/r/n8n/comments/1ybjopv/what_actually_breaks_when_wiring_n8n_video/) | 缺带日期的脱敏请求、状态以及各目标的官方对应文档 |

晋升原子：[多语配音先按下一句空档选择重生模式](./types-elevenlabs-dub-timing.md)。

剩余缺口：未确认跨平台通用重试规则或新限流门槛。

## types · 类型技巧

检索式：`site:cloud.tencent.com AI数字人 口播 音素 停顿 音频 克隆 录制 齿音 视频 透明 幕布 数字人`；`site:volcengine.com AI 漫剧 漫画 气泡 字幕 分镜 漫剧 角色 批量 生产 失败 剪辑 端到端 工作流`；`site:bilibili.com AI漫剧 创作扶持 原创 分镜 投稿 动画 动态漫画 审核 官方`；`site:jinritemai.com 数字人口播 短视频 商品 展示 商品卡 无实物 平台 低质`；`animated comics animatic hold frames speech balloons webtoon motion comic official clip studio Runway multi character performance dialogue occlusion failure HeyGen lip sync pronunciation ElevenLabs dubbing timing`；`site:elevenlabs.io/docs dubbing studio fixed duration dynamic duration overlap speaker clips dubbing video timing`；`site:helpx.adobe.com premiere pro dialogue enhance speech music clip short audio podcast captions limitations`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 待核验 | [腾讯 SEND_AUDIO](https://cloud.tencent.com/document/product/1240/100398) | 实时互动约束已读，缺短视频录制与输出链证据 |
| 中 | 淘汰 | [火山直播商品场景](https://docs.volcengine.com/docs/video-live/digital-human-brain?lang=zh) | 无法读取原页 |
| 中 | 淘汰 | [火山视频改口型](https://docs.volcengine.com/docs/large-model-of-image-generation/product-introduction-1?lang=en) | 无法读取原页 |
| 中 | 淘汰 | [火山 MediaKit 口型](https://docs.volcengine.com/docs/intelligent-processing/lip-sync-guide?lang=en) | 无法读取输入契约原页 |
| 中 | 淘汰 | [ArkClaw 漫剧](https://docs.volcengine.com/docs/arkclaw/scenarios?lang=zh) | 无法读取原页，搜索摘要与角色卡条目重叠 |
| 外 | 已晋升 | [ElevenLabs 配音重生](https://elevenlabs.io/docs/eleven-creative/products/dubbing/dubbing-studio) | 可核定长与动态的不同失败边界 |
| 外 | 待核验 | [Premiere Enhance Speech](https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/enhance-speech.html) | 版本与计费文档可读，缺同片段 A/B 以判断重度杂音是否值得升级 |
| 外 | 淘汰 | [Toon Boom 分镜时序](https://docs.toonboom.com/help/storyboard-pro-24/storyboard/timing/about-timing.html) | 原页无法读取 |

晋升原子：[Runway 后期链按阶段存档并从失败点续跑](./pipeline-runway-finish-checkpoints.md)。

剩余缺口：国内多个产品原页不可读，缺漫剧或录播短视频的可复现失败样片。

## growth · 增长变现

检索式：`site:open.douyin.com 短剧 推广 ROI 退款 回款 结算 分账 短视频 归因`；`短剧 广告 消耗 回收 周期 数据 2026 投流 收入 红果 财报 片方 site:gov.cn OR site:ir.kuaishou.com`；`抖音 电商 达人 橱窗 短视频 带货 佣金 结算 冻结 site:school.jinritemai.com`；`site:support.google.com/youtube Shorts revenue music third party content claimed paid views monetization demonetization ROI`；`site:seller-us.tiktok.com university shop video creator affiliate commission payout refund attributed account demonetization`；`中文在线 2026 半年度报告 FlareFlow 1.52 2.53 官方 巨潮 site:cninfo.com.cn OR site:cnalliance.com`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 已晋升 | [FlareFlow 小样试投](https://disc.static.szse.cn/disc/disk03/finalpage/2026-08-26/a3484b7e-ddfa-4a68-aade-95433fe1ca76.PDF#page=15) | 半年报及广告担保公告界定小样与支出核算 |
| 中 | 淘汰 | [快手 Q3 供给及商业化汇总](https://ir.kuaishou.com/zh-hans/node/11901/pdf#page=2) | 与 10-27 总量解读重叠，缺创作者 ROI |
| 中 | 淘汰 | [快手星火任务](https://open.kuaishou.com/docs/develop/functionAccessGuide/sparkProject.html) | 11-13 已覆盖，此次原页无可读正文 |
| 中 | 淘汰 | [抖音带货违规页](https://school.jinritemai.com/doudian/web/articlev0/102115) | 仅网页外壳，无可读条款 |
| 中 | 待核验 | [抖音机构 CPS 征询](https://school.jinritemai.com/doudian/web/articlev0/aJuCbZRak3ck) | 缺已采纳版本及生效时间 |
| 中 | 淘汰 | [上海门户转载回本访谈](https://desk.sh.gov.cn/zxfw/xwzx/20261130/2e1ce6874adc4f50bac5171e0e6d313a.html) | 缺可审计分组与实收数据 |
| 外 | 已晋升 | [TikTok Shop 活动奖金](https://seller-us.tiktok.com/university/essay?knowledge_id=6592498219337492&lang=en) | 官方分别说明归因与奖金资格 |
| 外 | 待核验 | [TikTok Shop 结算周期口径](https://seller-us.tiktok.com/university/essay?knowledge_id=2163045977507636&lang=en) | 需核对市场、商家与达人角色及订单状态 |
| 外 | 淘汰 | [Shorts 广告分配](https://support.google.com/youtube/answer/12504220?hl=en) | 与 11-16 收益门槛和历史分配口径重叠 |
| 外 | 淘汰 | [YouTube 非真实内容变现](https://support.google.com/youtubecreatorstudio/answer/1311392?hl=en) | 与 11-23 原创门槛重叠 |

晋升原子：[TikTok Shop 归因订单与活动奖金分账](./growth-tiktok-bonus-attribution-cap.md) · [出海短剧按题材小样验证后再扩大预算](./growth-flareflow-genre-test-spend.md)。

剩余缺口：无可审计片方 ROI 或普适回本周期。

## compliance · 合规风控

检索式：`site:gov.cn AI生成 短视频 广告 违规 典型案例 AI换脸 标识 2026 案件`；`site:cac.gov.cn AI 生成 短视频 仿冒 科普 标识 典型案例 2026`；`site:ftc.gov AI avatar short video endorsement advertising disclosure settlement 2026 synthetic copyright takedown`；`site:asa.org.uk ruling AI-generated influencer advert simulated AI voice misleading synthetic testimonial ASA 2026`；`site:copyright.gov AI copyright digital replicas 2026 synthetic video short film generated authorship`；`site:seller-us.tiktok.com unoriginal AI-generated video appeal supporting documentation September creator synthetic proof`。

| 地区 | 处置 | 候选 | 核验结果或所缺证据 |
| --- | --- | --- | --- |
| 中 | 淘汰 | [市场监管广告身份案例](https://www.samr.gov.cn/xw/zj/art/2026/art_1f7e94c469ac485aa4131de447e3375b.html) | 12-08 同案 |
| 中 | 淘汰 | [网信仿冒人格案例](https://www.cac.gov.cn/2026-09/30/c_1792520301987752.htm) | 历史仿冒与标识治理已覆盖 |
| 中 | 淘汰 | [最高法素材改编案例](https://www.court.gov.cn/zixun/xiangqing/463041.html) | 与 12-09 换脸素材案重叠 |
| 中 | 淘汰 | [网信虚假摆拍治理](https://www.cac.gov.cn/2026-07/10/c_1785427788435908.htm) | 重复 12-03 |
| 中 | 淘汰 | [河北网信案例](https://www.caheb.gov.cn/system/2026/12/02/030404067.shtml) | 原页无法访问，事实不可直接复核 |
| 外 | 已晋升 | [ASA 商品表现执法案例及指引](https://www.asa.org.uk/rulings/uab-commercecore-g25-1321974-uab-commercecore.html) | 两宗不同广告案例与指引合并为同一证据主题，完整链接见原子 |
| 外 | 已晋升 | [TikTok Shop 非原创 AI 素材申诉](https://seller-ph.tiktok.com/university/essay?knowledge_id=4293090979333905&lang=en) | 菲律宾官方申诉清单可核，其他市场与公告生效年份仍待核验 |
| 外 | 淘汰 | [FTC 评价和代言问答](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) | 与 12-01 代言证据重叠 |
| 外 | 淘汰 | [美国版权局 AI 索引](https://www.copyright.gov/ai/) | 索引和提案不足以证明上线新增强制门禁 |

晋升原子：[英国投放逐镜核查 AI 商品表现能否举证](./compliance-asa-visual-product-claims.md) · [菲律宾 TikTok Shop 非原创 AI 视频申诉先备来源链](./compliance-tiktok-ph-ai-appeal.md)。

剩余缺口：无可核验的国内新增上线门禁。菲律宾申诉资料不能推及美国站。
