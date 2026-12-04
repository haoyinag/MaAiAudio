# 2026-12-04 六维扫描账本（Asia/Shanghai）

先按中外词扫技巧、类型、全链生产、失败和变现，再开原文并按 URL、术语与机制对照全树 Markdown（含历史原子稿、日摘要与 PLAYBOOK）；相同主题只增加具体新证据或新操作边界。12-02、12-03 六维都有晋升，无两日缺席触发项。

爬虫 4 个独立 URL（国内 3 / 海外 1）；跨维标记分别 1/3/3/2/0/0，均低于每维 8 条发现目标。Google News RSS 因 robots 拒绝，未绕过；补扫覆盖所有维度。下表以每维实际列入分层的独立线索计数，不计同题佐证、同维同项的多份文件、未入池的搜索结果。地区按来源机构归属，而非语言或发布服务器；以国内一手为先，不为了 65:35 强行纳入弱线索。

| 维度 | 爬虫 | 补扫 | 晋升 / 待核验 / 淘汰 | 残余缺口 |
| --- | ---: | ---: | --- | --- |
| general | 1 | 7 | 1 / 3 / 4 | 缺按任务分层的近期重复试产 |
| platforms | 3 | 5 | 2 / 2 / 4 | 缺账号后台与逐平台治理实装 |
| types | 3 | 5 | 1 / 3 / 4 | 缺分类型完播、国产 SKU 实拍失败率 |
| pipeline | 2 | 6 | 1 / 4 / 3 | 缺预算、账单与验收可联结的样本 |
| growth | 0 | 8 | 1 / 5 / 2 | 缺实收、退款、投入可对照的 ROI 样本 |
| compliance | 0 | 8 | 1 / 4 / 3 | 缺逐平台处置与 AI 小程序类目适用证明 |

## 爬虫原始线索处置

- C1 [腾讯工具推荐](https://news.qq.com/rain/a/20261203A0D0T300)（平台/类型/管线）：淘汰，原链不可读，摘要是选型清单而无可核验对照。
- C2 [新浪巴西短剧](https://finance.sina.com.cn/jjxw/2026-12-03/doc-inkaviwr0503047.shtml)（平台/类型）：待核验，原链不可读；[同题转载](https://www.thepaper.cn/newsDetail_forward_34610883)不是独立佐证，缺分地区、题材、时间窗的第一方受众和投流数据。
- C3 [腾讯短剧整顿解读](https://news.qq.com/rain/a/20261203A0AJM900)（平台/类型）：淘汰原链，不可读且不能证明题材红利终止；追回[广电总局原文](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html)单列补搜；原文在类型维不另开稿。
- C4 [Inven Global 音乐视频工具](https://www.invenglobal.com/articles/29513/top-ai-music-video-tool-picks-for-musicians-and-gaming-creators-in-2026)（通用/管线）：淘汰，原链不可读，无法取到比较方法或计费依据。

## general · 8

- 检索：`AI 视频 生成 镜头 失败 案例 性能 基准 VBench 2.0 官方 即梦 可灵 万相 提示 负面`；`AI video generation workflow shot failure benchmark prompt consistency VBench 2.0 camera movement official`；`AI 漫剧 制作 分镜 连贯 失败 视频 基准 多镜头 2026 arxiv narrative storyboard benchmark`。
- 晋升：[PersonaShot](./general-personashot.md)。
- 待核验：VI-Bench（缺提示词反推对真实镜头验收的收益）、VMBench（缺现用模型同题重复测试）、FlyAIgh 运行日志（缺按可用镜头而非供应商返回划分的成本/良率）。
- 淘汰：C4；SuperCLUE-I2V（2025 模型榜不能当现行推荐）；VBench 初版（通用一致性指标与已有验收建议重复）；白鲸横评（少量旧模型样例，不能比较当前版本）。

## platforms · 8

- 检索：`抖音 快手 B站 AI 漫剧 短视频 平台 创作 工具 作品 审核 拒绝 官方 2026`；`YouTube Shorts TikTok AI video platform creator studio vertical A/B testing related video limitations official`；`site:bilibili.com 创作中心 视频 封面 标题 测试 数据 创作学院 官方`。
- 晋升：[YouTube Shorts A/B](./platforms-shorts-ab.md)、[国内微短剧分发治理](./platforms-nrta-discovery.md)。
- 待核验：C2；抖音 AI 剧预检（仅追到媒体，缺官方入口和真实失败样例）。
- 淘汰：C1、C3；YouTube AI Playground（与旧内接生成条目重叠）；TikTok Ads Split Testing（与 11-26 付费分组条目重复，不当自然流证据）。

## types · 8

- 检索：`AI 漫剧 动态漫 制作 口型 分镜 失败 案例 实战 官方 可灵 Vidu 参考生视频`；`AI talking avatar product demo hands occlusion lip sync failure official HeyGen avatar IV limitations screen recording`；`site:cloud.tencent.com 数字人 录制 遮挡 下巴 口型 官方 腾讯云`。
- 晋升：[腾讯云数字人录制](./types-tencent-avatar.md)。
- 待核验：C2；Chequeado 西语口型失败案例（缺匹配输入和现行版本复测）；Reddit Avatar IV/V 点头对照（缺可复核输入和输出样本）。
- 淘汰：C1、C3；HeyGen 道具重影（12-03 已收）；清华出版社可灵对口型教程节选（仅能确认基本上手步骤，无独立失败边界）。

## pipeline · 8

- 检索：`火山引擎 Seedance 视频 生成 计费 失败 任务 不收费 有声 官方 阿里云 万相 错误码 计费`；`AI video end to end editing export workflow credit burn retry failed generation official Google Veo Adobe Firefly Runway`；`site:cloud.google.com veo video generation pricing unsuccessful rejected audio billing credits`；`AI 漫剧 制作 分镜 连贯 失败 视频 基准 多镜头 2026 arxiv narrative storyboard benchmark`。
- 晋升：[DramaChain 对白错配](./pipeline-dramachain.md)。
- 待核验：DramaFlow（需复跑和对照工时）；火山 LAS Seedance（直开未获得完整计费段，需账单与精确产品范围）；火山企业直播分镜扣点（原页打不开，需可读规则和账单）；火山开发者社区异步重试（缺厂商幂等保证和账单复现）。
- 淘汰：C1、C4；Sandbase Seedance 费率（第三方代理，不能替代原厂计费）。

## growth · 8

- 检索：`抖音 开放平台 微短剧 分账 结算 退款 投流 无效 流量 运营规则`；`哔哩哔哩 创作激励 结算 有效播放 作弊 扣除 site:bilibili.com`；`AI 漫剧 分账 官方 微短剧 投流 ROI`；`site:ads.tiktok.com conversion lift incremental ROAS attribution TikTok split test`；`site:support.google.com/youtube Shorts monetization ineligible views third party rights advertiser friendly yellow icon review`；`site:support.tiktok.com creator rewards qualified views promoted views disqualified deductions appeals`。
- 晋升：[TikTok 增量测量](./growth-tiktok-lift.md)。
- 待核验：B 站历史激励终止结算公告（缺当期处置口径及分母）；中文在线半年报（公司/行业描述不能代替项目实收和投放明细）；TikTok Creator Rewards（未读到适用地区完整扣除条款）；Apple 小企业佣金与退款（缺短剧自发行适用合同及实际退款记录）；YouTube 黄标（需区分对应 Short 的状态、人工复核与结算影响）。
- 淘汰：YouTube 2027 年 2 月门槛（11-16 已收，不误写为已生效）；B 站广告分成指南（原链无可读正文）。

## compliance · 8

- 检索：`site:court.gov.cn 2026 AI 短视频 著作权 模仿 侵权 判决 数字人 声音`；`site:samr.gov.cn 2026 短视频 广告 标识 互联网 广告 执法 网红 测评 购物链接`；`site:open.kuaishou.com 短剧 小程序 付费 退款 违规 封禁`；`AI short video synthetic disclosure commercial privacy YouTube privacy complaint TikTok AI likeness official`；`site:ads.tiktok.com misleading claims synthetic media ads policy AI generated disclosure rejection`。
- 晋升：[监管文件：切片广告复核](./compliance-live-cut.md)。
- 待核验：抖音开放平台付费与冻结结算（原文业务说明写真出镜，缺纯 AI 微短剧类目覆盖）；快手广告解锁约束（缺具体短剧播放器规则适用证据）；TikTok 付费 AI 标签拒审（缺当期投放界面及拒审/重审记录）；美国版权局人类作者贡献（缺拟发布作品可归属的人类表达修改记录）。
- 淘汰：YouTube 肖像主张（11-09 已收）；网信办工具出口标识执法（12-02 已有同类出口检查，不再另开）；最高法院合成肖像/声音解读（已有逐项授权主张，不把新增解读当统一判责保证）。
