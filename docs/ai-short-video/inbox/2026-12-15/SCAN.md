# 2026-12-15 六维扫描账本

采集日按 Asia/Shanghai。先按技巧、端到端工作流、失败与成本、增长与变现双语发现，再打开原文，按来源、适用范围与历史增量决定去向。下文的更新日和政策日期各归其来源，今天是采集日。

## 起点与覆盖

爬虫给出 6 个 URL，国内 6、海外 0。原始标签可交叉，按下表次序命中 1 / 4 / 5 / 5 / 0 / 0；Google News RSS 记录 robots 拒绝。另走网页检索、厂商与开放平台文档、监管原文、创作者访谈。前两次运行（[12-11](../2026-12-11/DIGEST.md)、[12-14](../2026-12-14/DIGEST.md)）六维都有晋升，无连续两次空缺；本轮优先补爬虫零命中的增长、合规和海外来源。

| 主维度 | 爬虫标签命中 | 纳入账本 | 国内 | 海外 | 晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 1 | 8 | 5 | 3 | 2 | 2 | 4 |
| platforms | 4 | 8 | 5 | 3 | 2 | 0 | 6 |
| types | 5 | 8 | 5 | 3 | 2 | 2 | 4 |
| pipeline | 5 | 8 | 5 | 3 | 2 | 3 | 3 |
| growth | 0 | 8 | 5 | 3 | 2 | 4 | 2 |
| compliance | 0 | 8 | 4 | 4 | 3 | 1 | 4 |
| 合计 | 15 次标签命中 | 48 | 29 | 19 | 13 | 12 | 23 |

每行计一条发现线索，只归一个主维，按来源机构或报道市场归区。C1–C6 对应爬虫原文。独立检出的镜像和重复报道计入淘汰；行内追加的追源链接不另计数。去重范围包括历日 DIGEST、inbox 与历史原子稿、PLAYBOOK。原子稿列出与旧条目的分界。

## general

检索词（含追源与共享检索）：`图生视频 提示词 运镜 首尾帧 失败 镜头抖动 通义万相 官方 指南` · `AI video image to video camera motion failure artifacts motion blur Runway Adobe official guide` · `AI视频 逐镜 成本 废片率 抽卡师 返工 复盘 12月` · `LibTV Arena leaderboard / 官方网址` · `Runway inpainting failure masking subject background camera movement`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [组合运镜先写清每一步落在哪里](https://jimeng.jianying.com/tutorials/video-3-0-guide) | 国内 | 晋升 | [原子稿](./general-jimeng-camera-sequence.md)。保留该型号的组合顺序与失败条件。 |
| [延长反应镜头前先听缺的是环境声还是台词](https://helpx.adobe.com/premiere/desktop/edit-projects/edit-with-generative-ai/generative-extend-faq.html) | 海外 | 晋升 | [原子稿](./general-premiere-extend-seam.md)。可直接区分补画面、接底噪和补录对白。 |
| [C2 · LibTV Arena 八模型盲测](https://tech.ifeng.com/c/8yqoBxmuDjq) | 国内 | 待核验 | 凤凰原链和[竞技场](https://www.libtv.com/arena)均未取得正文。转载中的分榜、任务条件及单秒价格缺可复核的首期官方快照和原始对照样片。 |
| [万相提示词公式](https://help.aliyun.com/zh/model-studio/text-to-video-prompt) | 国内 | 淘汰 | 主体、动作和镜头描述已由手册处理，此线索未增加组合失败的对照。 |
| [Seedance 2.0 提示指南](https://docs.volcengine.com/docs/ark/seedance-2-0-prompt-guide?lang=zh&redirect=1) | 国内 | 淘汰 | 原链接无法打开，不能据此改动模型契约。 |
| [RooYun 首帧提示写法](https://www.rooyun.com/learn/image-to-video-prompt) | 国内 | 淘汰 | 首帧承载外观、文本描述运动与既有图生视频做法重合。 |
| [首帧即全速的失败反馈](https://www.reddit.com/r/runwayml/comments/1rc05vz/tips_on_getting_objects_to_move_at_full_speed_on/) | 海外 | 待核验 | 缺同一模型、同一输入的提示与输出配对，无法判断是输入姿势还是运镜问题。 |
| [Runway 旧 Inpainting 工作流](https://help.runwayml.com/hc/en-us/articles/19155664495379-Inpainting) | 海外 | 淘汰 | 原页开头已指向 Edit Studio，旧工具操作不可直接当作现行入口。 |

缺口：同一分镜的生成、废弃和留用记录不足，不能换算组合运镜的成功率。

## platforms

检索词（含追源与共享检索）：`抖音 开放平台 视频 发布 视频回调 审核失败 错误 官方 快手 短视频` · `YouTube Shorts related video links limitations TikTok recommendation ineligible appeal demonetization official` · `广电总局 微短剧 专项治理 推进会 12月1日` · `YouTube Shorts related video advanced features clickable Shorts links demonetization suspended appeal` · `TikTok ineligible for recommendation account posts appeal monetization`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [抖音小程序把发布结果和锚点挂载分开验收](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/api/open-interface/retweet/video-publish/upload-param) | 国内 | 晋升 | [原子稿](./platforms-douyin-anchor-receipt.md)。新参数页复核了 ID 返回条件；[旧文](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/api/open-interface/video-capacity/upload-douyin-video/)标明将停维。 |
| [抖音分享 SDK 在跳转前领单次分享标识](https://partner.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/video-management/douyin/search-video/video-share-result) | 国内 | 晋升 | [原子稿](./platforms-douyin-share-correlation.md)。新增单次分享的配置和关联条件。 |
| [C3 · 短剧题材被点名](https://www.thepaper.cn/newsDetail_forward_34697102) | 国内 | 淘汰 | 原稿不可读；[12 月 1 日广电总局原文](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html)限制同质化分发。[12-04](../2026-12-04/platforms-nrta-discovery.md)已收，无依据将其改成全题材禁令。 |
| [C5 · 小红书、B 站、知乎参展](https://36kr.com/p/3909205752747905) | 国内 | 淘汰 | 只到安全检测页；线索为展会观察，没有发布、推荐或审核契约。 |
| [C1 · 国产创作平台推荐榜](https://news.qq.com/rain/a/20261214A0AQTV00) | 国内 | 淘汰 | 原文未能打开。推荐排序缺官方能力对照与可复验交付，不作平台选型。 |
| [Shorts 关联视频](https://support.google.com/youtube/answer/14075157?hl=en) | 海外 | 淘汰 | 与[12-01 条目](../2026-12-01/platforms-youtube-shorts-related-video.md)同源同条件。 |
| [Shorts 外链可点范围](https://support.google.com/youtube/answer/13748639) | 海外 | 淘汰 | 同一关联视频场景已入库，链接分类表不提供额外导流效果证据。 |
| [TikTok 推荐解释](https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content) | 海外 | 淘汰 | 原页无可读正文；不能认定某账号被限流或以此估计恢复期。 |

缺口：取得两份发布契约；仍缺从回调到可见和曝光的同作品样本，无法量化限流或恢复时长。

## types

检索词（含追源与共享检索）：`数字人 口播 照片 驱动 失败 牙齿 遮挡 多人 阿里云 悦动人像 参考图 漫剧` · `talking head avatar performance capture animation failure breakdown facial expressions hands Runway Act-Two official guide` · `AI短剧 漫剧 LibTV Arena 盲测 官方 分镜` · `AI video filmmaker production breakdown failed shots retries credits`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [表演驱动口播按手势与机位选择角色参考](https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two) | 海外 | 晋升 | [原子稿](./types-act-two-gesture-reference.md)。单人角色输入决定手势和机位由谁控制。 |
| [数字人口播清理变音规则前先核对引用脚本](https://help.aliyun.com/zh/me/user-guide/2d-digital-human-offline-synthesis-operation-manual) | 国内 | 晋升 | [原子稿](./types-aliyun-avatar-pronunciation-rules.md)。规则失效能解释同一批口播重生后读法改变。 |
| [C6 · 北宋题材横屏短剧的网梗](https://news.qq.com/rain/a/20261214A0FSRB00) | 国内 | 待核验 | 原稿不可读。缺原集时间码、同口径留存曲线和对照片段，无法归因于台词。 |
| [Act-Two 双人同框对白](https://help.runwayml.com/hc/en-us/articles/41748090660499-Creating-Multi-Character-Dialogues-with-Act-Two) | 海外 | 淘汰 | 与[11-27 原子](../2026-11-27/types-act-two-dialogue.md)同一教程。 |
| [Runway 角色动画课程](https://academy.runway.com/course/character-animation-act-two) | 海外 | 淘汰 | 课程入口与本日产品文档同路线，未另取一条效果结论。 |
| [阿里云旧 DVH 形象定制](https://help.aliyun.com/zh/avatar/avatar-application/user-guide/customized-digital-2d-video-guide) | 国内 | 淘汰 | 产品文档标明停止维护，不能替代当前营销引擎契约。 |
| [开发者社区照片口播](https://developer.aliyun.com/article/1777701) | 国内 | 淘汰 | 通用入门展示，缺驱动失败的具体对照片段。 |
| [腾讯云数智人制作手册](https://staticintl.cloudcachetci.com/doc/pdf/product/pdf/1211_62052_zh.pdf#page=107) | 国内 | 待核验 | 换背景的实拍交付效果仍缺同一形象的导出和剪辑回读样片；既有透明输出规格已于 12-08 归档。 |

缺口：文档可核输入分支、规则依赖；跨模型口型通过率和特定台词的留存贡献仍无对照。

## pipeline

检索词（含追源与共享检索）：`阿里云 视频生成 任务 失败 计费 积分 消耗 视频剪辑 智能媒体服务 工作流 成本 瓶颈` · `AI video production bottlenecks failed jobs credits burn retries editing workflow Adobe Firefly generative extend limitations premiere` · `AI短剧 逐镜 成本 废片率 抽卡师 返工 复盘 12月` · `Adobe Premiere generative extend limitations credits dialogue music`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [阿里云 IMS 视频剪辑按每条成片分别取整](https://help.aliyun.com/zh/ims/video-clip) | 国内 | 晋升 | [原子稿](./pipeline-ims-per-output-billing.md)。明确计量对象是成功合成的单条成片。 |
| [Premiere 交接工程前固化 AI 延长段](https://helpx.adobe.com/premiere/desktop/troubleshooting/limitations-and-known-issues/generative-extend-known-issues.html) | 海外 | 晋升 | [原子稿](./pipeline-premiere-extend-handoff.md)。工程交接能定位到具体漏收的资产和补救步骤。 |
| [阿里云 IMS 智能拆条计量](https://help.aliyun.com/zh/ims/billing-of-ai-video-splitter) | 国内 | 待核验 | 同页模式表将 UserDefined 写为按输出、BasicClipSplit 按输入；两组算例均把输入和输出相加。缺分模式账单或官方勘误，[国际站镜像](https://www.alibabacloud.com/help/zh/ims/billing-of-ai-video-splitter)本次打不开。 |
| [20 秒镜头多次重做的自述](https://www.youtube.com/watch?v=9ND_zAsckSE) | 海外 | 待核验 | 视频页未取得正文，缺失败尝试记录、可用秒数和实际扣点。 |
| [潮新闻短剧抽卡采访](https://tidenews.com.cn/news.html?id=3547147) | 国内 | 待核验 | 缺可复核的逐镜输入、淘汰原因、返工工时和账单，不能估行业废片率。 |
| [IMS 国际站中文剪辑计费](https://www.alibabacloud.com/help/zh/ims/video-clip) | 国内 | 淘汰 | 同一服务的语言／站点镜像，合入原文核对，不作独立证据。 |
| [每分钟算力支出标题](https://post.smzdm.com/p/avgppqd4/) | 国内 | 淘汰 | 消费社区个案标题没有可沿用的结算口径；不作预算基准。 |
| [Premiere 延长功能概览](https://helpx.adobe.com/premiere/desktop/edit-projects/edit-with-generative-ai/generative-extend-overview.html) | 海外 | 淘汰 | 功能介绍与 FAQ、已知问题同源；正文已按镜头接缝和工程交接分开处理。 |

缺口：普通剪辑逐条计量可核；智能拆条待账单澄清，摄制团队的废片和人工返工仍缺完整记录。

## growth

检索词（含追源与共享检索）：`抖音 电商 精选联盟 退款 佣金 结算 投流 ROI 陷阱 短视频 收益 官方 巨量引擎` · `YouTube Shopping affiliate commissions returns payout ROI pitfalls Shorts demonetization TikTok Shop refunds creator academy` · `AI漫剧 爆款 有效期 很短 几亿播放 12月 采访` · `YouTube December 2026 AI music payouts partner generated music official`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [YouTube Shopping 按购买日与履约卖家核佣](https://support.google.com/youtube/answer/17263096?hl=en) | 海外 | 晋升 | [原子稿](./growth-youtube-shopping-purchase-rate.md)。能解释下单商品或履约市场变化时的费率差。 |
| [全 AI 曲目单列 YouTube 音乐订阅分配风险](https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/) | 海外 | 晋升 | [原子稿](./growth-youtube-ai-music-subscription.md)。平台原文解答 12-07 账本中的订阅收益问题。 |
| [C4 · 漫剧播放与收入倒挂](https://www.msn.cn/zh-cn/entertainment/tv/ai%E6%BC%AB%E5%89%A7%E7%88%86%E6%AC%BE-%E6%9C%89%E6%95%88%E6%9C%9F-%E5%BE%88%E7%9F%AD-%E6%B4%97%E7%A8%BF-%E5%BE%88%E5%B8%B8%E8%A7%81-%E5%87%A0%E4%BA%BF%E6%92%AD%E6%94%BE%E6%8D%A2%E4%B8%8D%E6%9D%A5%E9%AB%98%E6%94%B6%E5%85%A5-%E8%BF%98%E6%9C%89%E4%BA%BA%E4%B8%BA%E5%9C%86%E6%A2%A6%E5%8D%96%E6%88%BF/ar-AA2jyQig) | 国内 | 待核验 | 聚合原文不可读；缺原采访、合同分成、广告与投流支出、退费及同期净回款。 |
| [精选联盟推广费结算](https://school.jinritemai.com/doudian/web/articlev0/112620) | 国内 | 待核验 | 平台动态页无可读正文；缺当期正式条款、生效日和退佣订单流水。 |
| [精选联盟修订公示](https://school.jinritemai.com/doudian/web/articlev0/aJr9UHPCrEHH) | 国内 | 淘汰 | 原页无可读内容；公示链接无法独立证明最终条款。 |
| [AI 综艺单期成本与扶持](https://yule.360.com/detail/5260788) | 国内 | 待核验 | 第三方报道含团队口述；缺剔除扶持积分后的自付成本、回款与工时。 |
| [发行人披露的推广服务费率](https://static.cninfo.com.cn/finalpage/2026-08-13/1225469508.PDF#page=2) | 国内 | 待核验 | 单家公司披露不能给出创作者净佣；缺同一订单的创作者结算单和退款。 |
| [YouTube Shopping 计划总览](https://support.google.com/youtube/answer/13376398?hl=en) | 海外 | 淘汰 | 退货冲回作为购买日核佣的补充来源；项目资格无独立增量。 |

缺口：费率时点与音乐订阅政策可核；缺逐单净回款以及逐账户切换日，无法给出创作者回本期。

## compliance

检索词（含追源与共享检索）：`短视频 AI 声音 侵权 判例 配音 广告 AI 标识 微短剧 专项治理 监管 官方` · `FTC influencer video endorsements affiliate disclosure short video description synthetic voice testimonials enforcement official` · `广电总局 微短剧 专项治理 推进会 12月1日` · `YouTube December 2026 AI music payouts partner generated music official`。

| 来源与线索 | 地区 | 去向 | 核验结果或具体缺证 |
| --- | --- | --- | --- |
| [音乐视频交付时分别核对录音和画面的 AI 用途](https://support.google.com/youtube/answer/17124251?hl=en) | 海外 | 晋升 | [原子稿](./compliance-youtube-music-partner-declaration.md)。独立核对音乐合作伙伴交付分类。 |
| [美国带货口播在推荐出现时让观众听见、看见商业关系](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) | 海外 | 晋升 | [原子稿](./compliance-ftc-endorsement-disclosure.md)。FTC 两份材料共同说明关系和披露位置，适用 Demo C 的美国商业背书分支。 |
| [版权预警与有效侵权通知到达后分别处理](https://www.nrta.gov.cn/col/col114/art/2026/art_926fff0003144e06a7d5c4e151558887.html) | 国内 | 晋升 | [原子稿](./compliance-nrta-repeat-infringement.md)。区别作品预警、有效通知与重复侵权处置。 |
| [委托主播仿声带货案例](https://www.court.gov.cn/zixun/xiangqing/512041.html) | 国内 | 淘汰 | [11-23 原子](../2026-11-23/compliance-commissioner-likeness-voice-audit-duty.md)已覆盖同一判例和审核责任。 |
| [司法部转载人格权案例](https://legalinfo.moj.gov.cn/zhfxfzzx/fzzxyw/202506/t20250612_520815.html) | 国内 | 淘汰 | 多案汇编，不能补出新的短视频账号处置或音乐授权结果。 |
| [可识别虚拟形象的权利边界](https://ipc.court.gov.cn/zh-cn/news/view-6039.html) | 国内 | 待核验 | 司法解释读物讨论可识别性；要判断某一生成角色仍需角色对照、使用场景及相应授权，不能给相似度阈值。 |
| [美国 Title 16 汇编](https://www.govinfo.gov/content/pkg/CFR-2026-title16-vol1/xhtml/CFR-2026-title16-vol1-chapI.html) | 海外 | 淘汰 | 整编法条范围宽；本次背书披露的载体问题已有 FTC 的 TikTok 定向答复。 |
| [旧年度联邦法规背书定义](https://www.govinfo.gov/content/pkg/CFR-2025-title16-vol1/pdf/CFR-2025-title16-vol1-sec255-0.pdf#page=2) | 海外 | 淘汰 | 单条定义不足以核对视频中放置位置，保留现行 FTC 指引。 |

缺口：可核披露方式、交付分类与行业自律条文；单案结果依赖具体素材及投放或分发情境。

## Demo 复核

A 的三镜剧情与 B 的旁白漫剧不依赖新增的后期工具，D 的普通 Shorts 发布也无需音乐合作伙伴交付。C 直接包含美国带货视听推荐，新增有商业关系时的片内声画披露，已同步[中文](../../demos/C-digital-human-15s.md)与[英文](../../demos/en/C-digital-human-15s.md)。本轮为公开资料核验，无创作者实测、付费生成或账号结算样本。
