# 2026-12-09 · 六维扫描账本（Asia/Shanghai）

先读爬虫覆盖：`general 0 / platforms 1 / types 1 / pipeline 1 / growth 0 / compliance 1`；地区 `国内 1 / 海外 0`。四个命中来自同一 URL。Google 新闻 RSS 36 条检索受 robots 限制，未绕过。另用公开网页补扫六维，先留发现池，再按主题、关键词和来源 URL 对全库原子稿、日摘要与 PLAYBOOK 去重。12-07、12-08 摘要六维均有晋升，不触发连续两日缺项优先规则。

下面按维度计数；内/外按服务市场或来源归类；同一爬虫条目跨维保留但去重计入全池一次。只统计下列有处置的线索，不把同文镜像、关键词数或搜索结果总数算作发现成果。

| 维度 | 候选（内/外） | 晋升 | 待核 | 淘汰 |
| --- | --- | --- | --- | --- |
| general | 8（5/3） | 1 | 3 | 4 |
| platforms | 8（6/2） | 1 | 2 | 5 |
| types | 8（6/2） | 1 | 4 | 3 |
| pipeline | 8（7/1） | 1 | 4 | 3 |
| growth | 9（5/4） | 1 | 6 | 2 |
| compliance | 10（6/4） | 1 | 4 | 5 |

按表合计 51 条归类，减去第一财经跨维重复计数 3 次，得到 **48 条：国内 32、海外 16（约 67:33）**。六维均达到至少 8 条发现目标；技术失败样本和项目损益证据仍有缺口，见逐维处置。

## general — 通用镜头技巧

检索：`AI 短视频 制作 画面失真 镜头 失败 排查 万相 可灵 运镜 景别 官方 文档`；`AI video production failure flicker artifact camera motion troubleshooting official Runway Adobe Veo`；`AI 视频 制作 失败 运镜 主体 太小 参考图 官方 阿里云 万相 视频 提示词`。

- 晋升（内）：[万相 3.0 故事板与角色分工](./general-wan-storyboard.md)。
- 待核（内）：Director Ready 失败归类缺可复现对照；搞懂AI镜头诊断缺逐镜输入与验收记录。待核（外）：Runway 图生视频静止镜头建议缺不同首帧运动线索下的可复现成功率。
- 淘汰（内）：万相旧通用 Prompt 指南（通用结构重复）；万相 VACE（姿态驱动与既有局部编辑/参考能力相邻，未证实新增具体门槛）。淘汰（外）：runway.movie 闪烁指南（非 Runway 官方，所见未给原始对照数据）。 另淘汰（外）：TechRadar 工具横评，概览未给可复用的逐镜对照和积分分解。

## platforms — 投稿、拒审、可见性

检索：`抖音 快手 B站 AI短视频 投稿 审核 限流 失败 官方 创作者 规则`；`YouTube Shorts TikTok AI short video upload rejection audio claim visibility official help`；`site:support.google.com/youtube Shorts claimed over one minute blocked Content ID three minute Shorts`；`广电总局 2026 12月1日 微短剧 专项治理 推进会 同质化 UGC site:nrta.gov.cn`。

- 晋升（内）：[抖音挂载中的实际制作工具核对](./platforms-douyin-anchor-provenance.md)，不是重发原规范。
- 待核（内）：抖音电商健康分指南，缺具体账号处罚通知和恢复记录；快手本地生活 AIGC 规则，直开只见页面壳，缺可读现行条款。
- 淘汰（内）：[第一财经爬虫线索](https://www.yicai.com/news/103473104.html)原页不可读，不能证实撤标签或改名原因；[12-01 广电总局部署](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html)与 12-02 个人入口审核原子重复；抖音 AI 滥用专项与既有声明门禁重复。淘汰（外）：YouTube 一分钟以上版权阻断与 11-15 原子及手册重复；民间 YouTube October 更新视频缺对应官方原文。

## types — 剧情、漫剧、口播与无脸切条

检索：`AI 漫剧 端到端 工作流 分镜 连载 配音 数字人 短视频 官方 阿里云 腾讯云 失败 字幕`；`AI faceless audio Shorts vertical clips captions workflow official Adobe auto reframe podcast clip failure`；`Adobe Premiere auto reframe nested clips existing motion adjustments official Descript clips active speaker`。

- 晋升（外）：[Premiere 访谈转竖屏的嵌套/转场取舍](./types-premiere-reframe.md)。
- 待核（内）：腾讯云创建 AI 漫剧任务缺失败后分镜级重跑样本；阿里云短剧漫剧场景页缺连载角色漂移及废片口径；腾讯云点播配音缺多人交叉对白的错分段样本。待核（外）：Reddit 多说话人播客切条复盘缺原片、成片与人工返工记录。
- 淘汰（内）：第一财经原页不可读，个案延期未核；清华社对口型书摘只有操作路径，未体现新增失效边界；AI 多智能体微短剧专利公开不证明上线可用或验收质量。

## pipeline — 从分镜到渲染与扣费

检索：`阿里云 火山引擎 视频生成 任务 失败 积分 并发 超时 拒审 计费 工作流`；`video generation API credits cost failed retry webhook polling official Luma Google Veo fal Runway`；另交叉检查 types 的剧本至成片检索。

- 晋升（内）：[IMS 时间线上限与试单对账](./pipeline-ims-duration-cap.md)。
- 待核（内）：火山方舟创建任务的超时设置缺同工作负载的队列/账单对照；方舟任务查询的状态缺重试前后任务 ID 和计费流水；火山 AI 风格转换的并发边界缺对应地域账号试跑。待核（外）：Runway Workflow 节点退款说明缺一次部分失败的逐节点实际扣退记录，不能推出成功废片退费。
- 淘汰（内）：第一财经原页不可读、无可用返工数据；阿里云 Aidge 故障排查与 11-30 恢复原子重复；火山媒体转码通用任务管理与生成积分/时间线成本的本轮主题不符。

## growth — 投流 ROI、去变现与回款

检索：`AI短剧 漫剧 亏损 投流 ROI 结算 分账 创作者 官方 抖音 快手 红果 成本 失败`；`YouTube Shorts creator demonetization ROI costs ad revenue estimated finalized TikTok creator rewards disqualified official`；`site:support.google.com youtube finalized earnings adsense 7th 12th estimated earnings adjustments shorts tax`；`AI 短视频 带货 ROI 失败 数字人 投流 商家 抖音 官方 案例`；`site:ir.kuaishou.com AIGC marketing material short video conversion rate 2025 Kuaishou`；`site:ads.tiktok.com/business Keyzar Symphony ROAS case study`；`TikTok Creator Rewards AI generated videos disqualified originality one minute official`。

- 晋升（外）：[YouTube 估算、定稿、到账三层账期](./growth-youtube-cash-cycle.md)。
- 待核（内）：[从业者投流亏损采访](https://jishuzhan.baijing.cn/article/3474)缺同期广告消耗、合同、分账单与实收；澎湃号红果分成报道缺现行平台协议和适用主体；快手 Q2 AIGC 营销财报缺商户增量利润；什么值得买 92 秒短剧成本线索缺原作者逐项账单及未采用镜头开销。待核（外）：TikTok Keyzar 缺可比较对照与退款后利润、不可把案例 ROAS 归功单个工具；Creator Rewards 宣传缺目标市场当前资格条款和实付凭证。
- 淘汰（内）：2024 艾瑞微短剧报告不用于推断当下平台分账或 ROI。 淘汰（外）：Meta Reels 非原创内容去变现指导，通用原创性门禁已覆盖，无新增 AI 短视频到账失败样本。

## compliance — 标识、版权和执法失败样本

检索：`AI短视频 侵权 标识 处罚 判决 2026 短剧 数字人 官方 法院 市场监管`；`AI generated short video copyright voice licensing music advertising synthetic case regulator FTC YouTube official`；`site:gov.cn 2026 AI生成 视频 典型案例 侵权 音乐 短视频 法院`；`site:asa.org.uk ruling AI generated video ad TikTok misleading deepfake upheld`；`site:eur-lex.europa.eu 2024 1689 article 50 deep fake 2 August 2026`；`抖音 电商 AI 生成 短视频 低质 同质化 处罚 带货 规则 官方`。

- 晋升（内）：[古风换脸模板的底片版权审核](./compliance-face-swap-footage.md)。
- 待核（内）：抖音电商 AI 内容规则冻结/扣减线索缺可读现行条文和实际执行案例。待核（外）：TikTok Shop AI 原创申诉材料缺适用市场与正式生效日期（美国域名、菲律宾入口）。 另待核（外）：英国 ASA SoulTalk 案需提取裁决与实际素材的对应关系；欧盟 AI 法案第 50 条需逐项确认短视频适用主体、生效日期与例外。
- 淘汰（内）：第一财经不可读，不推断个案审核原因；最高法拟声带货委托方案与 11-23 原子重复；广州知识产权法院 AI 短剧盗录页直开失败；中央网信办短视频标注部署与既有上线标识门禁重复，未发现新增个案处置。淘汰（外）：YouTube AI 音乐披露已见 12-07 原子。
