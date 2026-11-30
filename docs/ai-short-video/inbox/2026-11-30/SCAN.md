# SCAN 2026-11-30

> 每日采集，Asia/Shanghai。50 条去重候选，国内 34 条、海外 16 条（68:32）。六维分别计数，跨维证据在总数只计一次；同一来源的语言及追踪参数变体合并。只计纳入下表判定的线索。

- 爬虫先验为 3 条独立线索，国内 2、海外 1。按维标签计数为 general 1、platforms 2、types 1、pipeline 1、growth 0、compliance 2，全部低于目标 8。36 条 Google News RSS 请求被 robots 拒绝；使用公开网页搜索补扫，无绕过访问控制。
- 先补扫制作控制、类型打法、端到端交付、失败与积分、分发限制、投流 ROI 和版权合规，再打开原文并按 URL 和主题对照全库日摘要、原子稿、版本精选及 PLAYBOOK。最近两个有记录的采集日（11-26、11-27）六维均有晋升。
- 六维均晋升 1 条；候选池地区比例用于发现，原子按证据与增量晋升。厂商和平台口径未做账号实测；新闻报道未替代监管正文。

## general

- 候选 9 条，已晋升 1、待核验 3、淘汰 5。
- 检索 `AI 视频 口型 字幕 动作 失败 site:help.aliyun.com 万相`、`AI video motion generation troubleshooting failure site:help.runwayml.com`、`AI 视频 生成 提示词 运镜 首尾帧 失败 万相 可灵 火山 官方`、`AI短剧 漫剧 失败 复盘 成本 返工 废片率 制作团队 2026`。
- 缺口 缺相同原镜头、遮挡样片与修复／重做的实际工时和成本对照。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [万相局部补镜先选跟踪或固定掩码](https://help.aliyun.com/zh/model-studio/wan-vace-guide) | 内 | 已晋升 | [万相局部补镜先选跟踪或固定掩码](./general-wan-mask-repair.md) |
| [note.com 创作工作流](https://note.com/ikirudakesa/n/n037bd3d7d53b?hl=en) | 外 | 淘汰 | 原文不可访问，无法判定工作流是否有增量 |
| [万相3.0视频生成Prompt指南-大模型服务平台百炼(Model Studio)-阿里云帮助中心](https://help.aliyun.com/zh/model-studio/wan3-video-generation-prompt-guide) | 内 | 淘汰 | 打开超时，且 11-16、11-20 已有同源原子 |
| [Image to Video Prompting Guide – Runway](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | 外 | 淘汰 | 图生视频运动描述的通用建议与 11-12 冲突运动线索重叠 |
| [Why am I receiving errors when trying to generate? – Runway](https://help.runwayml.com/hc/en-us/articles/32880432736659-Why-am-I-receiving-errors-when-trying-to-generate) | 外 | 淘汰 | 与 11-23 Runway 生成错误分流原子重复 |
| [视频生成教程 - 火山方舟文档](https://console.volcengine.com/ark/region%3Acn-beijing/docs/video-generation-tutorial) | 内 | 待核验 | 缺针对首尾帧失效的同素材对照 |
| [Doubao Seedance 2.5 系列提示词指南 - 火山方舟文档](https://console.volcengine.com/ark/region%3Acn-beijing/docs/seedance-2-5-prompt-guide) | 内 | 淘汰 | 与 11-13 的 Seedance 参考约束笔记重叠，未提炼额外结论 |
| [AI 视频怎么更稳定：参考图、首尾帧、运镜、时间轴四个控制位 · COVAKA](https://www.covaka.com/articles/ai-video-controllability-guide) | 内 | 待核验 | 缺原始分镜、生成设置及留存失败样片 |
| [如何调用万相Wan文生视频模型-大模型服务平台百炼(Model Studio)-阿里云帮助中心](https://help.aliyun.com/zh/model-studio/text-to-video-guide) | 内 | 待核验 | 缺接口示例与生成结果对应的连续性验收记录 |

## platforms

- 候选 9 条，已晋升 1、待核验 4、淘汰 4。
- 检索 `抖音 快手 短视频 发布 审核 失败 site:open.douyin.com`、`YouTube Shorts blocked Content ID one minute site:support.google.com`、`site:open.douyin.com 视频发布 审核 回调 失败 视频状态`、`11月28日 广电总局 网络视听节目不良传播行为专项治理 AI魔改 site:nrta.gov.cn`、`抖音开放平台 视频发布 审核 回调 video.create video.data 公开视频`。
- 缺口 缺 11 月专项逐案正文及国内账号从拒审到申诉的完整事件记录。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [抖音旧数据字段缺失时回到端内核对可见性](https://developer.open-douyin.com/forum/bulletin/post/6736c38048f043667b75f70a) | 内 | 已晋升 | [抖音旧数据字段缺失时回到端内核对可见性](./platforms-douyin-review-fields.md) |
| [新浪转述 11 月专项治理](https://finance.sina.com.cn/roll/2026-11-30/doc-inkanstp3261226.shtml) | 内 | 待核验 | 转载与所指 11 月广电原文均未打开，缺逐案详情及处置范围 |
| [新浪平台审核评论](https://news.sina.cn/bignews/insight/2026-11-29/detail-inkakceq8792585.d.html?vt=4) | 内 | 淘汰 | 原文不可访问，摘要把个案和普遍平台责任混在一起 |
| [国家广播电视总局 工作动态 网络视听节目不良传播行为治理典型案例](https://www.nrta.gov.cn/col/col114/art/2026/art_ffde1ff68d7d48038fd4838b3b7baba5.html) | 内 | 待核验 | 11 月官方结果入口无法取正文，需可访问的原始公告或官方存档 |
| [发布抖音视频_抖音开放平台](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/develop/api/open-interface/video-capacity/upload-douyin-video) | 内 | 淘汰 | 原页明确逐步废弃，替代引导只取得空白正文 |
| [Understand three-minute YouTube Shorts - YouTube Help](https://support.google.com/youtube/answer/15424877) | 外 | 淘汰 | 与 11-15 超一分钟 Shorts 版权门禁重复 |
| [Learn about copyright claims - Android phone & tablet - YouTube Help](https://support.google.com/youtube/answer/6013276) | 外 | 淘汰 | 该次命中的 Shorts 屏蔽分支与 11-15 及手册重复 |
| [Music eligibility for YouTube Shorts - YouTube Help](https://support.google.com/youtube/answer/13486873) | 外 | 待核验 | 缺歌曲及地区许可对照，现有音乐笔记已覆盖一般限制 |
| [国家广播电视总局 工作动态 国家广播电视总局部署开展“AI魔改”视频治理工作取得实效](https://www.nrta.gov.cn/art/2026/4/8/art_114_73035.html) | 内 | 待核验 | 仅验证 4 月专项历史事实，缺 11 月案例的原文，无法推断当前推荐处理 |

## types

- 候选 9 条，已晋升 1、待核验 7、淘汰 1。
- 检索 `数字人 口播 视频 口型 音频 限制 site:help.aliyun.com`、`HeyGen avatar product video translation limitations site:help.heygen.com`、`AI 漫剧 制作 失败 瓶颈 分镜 数字人 口播 site:volcengine.com OR site:help.aliyun.com`、`AI短剧 漫剧 失败 复盘 成本 返工 废片率 制作团队 2026`、`AI microdrama production failure breakdown cost credits ROI creator case study`。
- 缺口 缺国产漫剧、剧情短剧和无脸系列逐集弃剧样本，以及同一口播样片的中外工具对照。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [定制数字人口播按换背景需求选试录环境](https://help.aliyun.com/zh/ims/user-guide/lingjing-avatar-selection-and-customization) | 内 | 已晋升 | [定制数字人口播按换背景需求选试录环境](./types-avatar-background-capture.md) |
| [新浪转述 11 月专项治理](https://finance.sina.com.cn/roll/2026-11-30/doc-inkanstp3261226.shtml) | 内 | 待核验 | 缺广电原文逐案条目，无法区分类型创作失败与内容违规 |
| [数字人视频创作FAQ提供了关于创建和管理虚拟数字人视频的常见问题解答，涵盖技术实现与最佳实践。-虚拟数字人(DVH)-阿里云帮助中心](https://help.aliyun.com/zh/avatar/avatar-application/support/digital-people-video-creation-faq) | 内 | 待核验 | 缺不同口播脚本与嘴型失败的对应样片 |
| [How to Get Started with Video Translation ｜ HeyGen Help Center](https://help.heygen.com/en/articles/10029081-how-to-get-started-with-video-translation) | 外 | 待核验 | 缺同段原声与翻译成片的术语和口型比对 |
| [Avatar Shots- Powered by Seedance2 🎬 ｜ HeyGen Help Center](https://help.heygen.com/en/articles/14448006-avatar-shots-powered-by-seedance2) | 外 | 待核验 | 缺同镜头多次生成的一致性及废片记录 |
| [从创意到落地，SOLO 如何让短剧制作更高效 - 文章 - 开发者社区 - 火山引擎](https://developer.volcengine.com/articles/7633255140056629275) | 内 | 待核验 | 缺逐集返工记录及独立工时日志 |
| [漫剧自动分镜软件：8款AI创作工具功能与适用场景梳理 - 文章 - 开发者社区 - 火山引擎](https://developer.volcengine.com/articles/7655291504432922651) | 内 | 淘汰 | 工具汇编缺同题材对照和失败样片 |
| [怎么看待国内兴起的漫剧？ - 文章 - 开发者社区 - 火山引擎](https://developer.volcengine.com/articles/7680861856257376266) | 内 | 待核验 | 缺弃剧或完播口径与样本范围 |
| [The Unbearable Mediocrity of Microdramas](https://www.theatlantic.com/culture/2026/11/microdramas-festival-vertical-entertainment/689361/) | 外 | 待核验 | 行业评论缺可对齐的逐集留存及流失分母 |

## pipeline

- 候选 9 条，已晋升 1、待核验 6、淘汰 2。
- 检索 `视频生成 失败 计费 任务 并发 积分 site:help.aliyun.com`、`video generation failed credit burn cost bottleneck site:help.runwayml.com`、`AI 短剧 端到端 分镜 渲染 废片率 成本 site:volcengine.com OR site:help.aliyun.com`、`AI短剧 漫剧 失败 复盘 成本 返工 废片率 制作团队 2026`、`AI microdrama production failure breakdown cost credits ROI creator case study`。
- 缺口 缺端到端同项目的重试数、废片率、净扣分及可交付秒成本。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [电商成片任务按状态恢复并及时转存](https://help.aliyun.com/zh/aidge/frequently-asked-questions-and-troubleshooting-video-generate) | 内 | 已晋升 | [电商成片任务按状态恢复并及时转存](./pipeline-aidge-task-recovery.md) |
| [note.com 创作工作流](https://note.com/ikirudakesa/n/n037bd3d7d53b?hl=en) | 外 | 淘汰 | 原文不可访问，无法核对制作链或总成本 |
| [Why do I see a charge and a refund for the same generation? – Runway](https://help.runwayml.com/hc/en-us/articles/55412733862675-Why-do-I-see-a-charge-and-a-refund-for-the-same-generation) | 外 | 淘汰 | 11-23 预扣对账原子、11-26 精选与手册已登记 |
| [Token Plan（个人版）-大模型服务平台百炼(Model Studio)-阿里云帮助中心](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) | 内 | 待核验 | 索引称异步集中结算，打开正文未命中该句，需当前用量说明或实际账单 |
| [电商视频生成基础版-电商经营助手-阿里云帮助中心](https://help.aliyun.com/zh/aidge/e-commerce-video-generation-basic-edition) | 内 | 待核验 | 索引所示参数允许分辨率与计费表分档有差异，需当前完整接口与账单 |
| [Why is my generation stuck? – Runway](https://help.runwayml.com/hc/en-us/articles/32881061675795-Why-is-my-generation-stuck) | 外 | 待核验 | 缺取消前后的扣分及对应任务记录，暂限于工具说明线索 |
| [AI视频创作-云原生数据仓库AnalyticDB(AnalyticDB)-阿里云帮助中心](https://help.aliyun.com/zh/analyticdb/analyticdb-for-postgresql/use-cases/ai-video-creation) | 内 | 待核验 | 缺同片从分镜到交付的工时、重试数与实际账单 |
| [短剧创作-阿里云帮助中心](https://help.aliyun.com/zh/analyticdb/analyticdb-for-mysql/short-drama-creation) | 内 | 待核验 | 缺制作完工率与可交付秒数 |
| [ArkClaw 漫剧虾工作流实测：从一个主题到爆款漫剧成片 - 文章 - 开发者社区 - 火山引擎](https://developer.volcengine.com/articles/7645132613325160454) | 内 | 待核验 | 缺失败样例与净支出，无法验证爆款或效率承诺 |

## growth

- 候选 9 条，已晋升 1、待核验 5、淘汰 3。
- 检索 `抖音 巨量 广告 短剧 ROI 归因 退款 site:oceanengine.com`、`YouTube Shorts demonetization invalid traffic revenue adjustments site:support.google.com`、`短剧 漫剧 投流 亏损 ROI 分账 巨量 红果 快手 官方`、`AI短剧 漫剧 失败 复盘 成本 返工 废片率 制作团队 2026`、`AI microdrama production failure breakdown cost credits ROI creator case study`。
- 缺口 缺国内同一剧的投放、制作、退款与实际回款全账，也缺 Shorts 无效流量扣回样本。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [YouTube 无效流量按实际扣回对账](https://support.google.com/youtube/answer/10285842?hl=en) | 外 | 已晋升 | [YouTube 无效流量按实际扣回对账](./growth-youtube-invalid-traffic-clawback.md) |
| [YouTube Shorts monetization policies - YouTube Help](https://support.google.com/youtube/answer/12504220) | 外 | 淘汰 | Shorts 计入合格观看和未来 YPP 门槛已有原子 |
| [〖创作者-虚假交易〗实施细则-巨量学官网](https://school.oceanengine.com/product_help/content/668400000020/127913) | 内 | 待核验 | 缺短剧具体成交、退款或无效订单到结算的完整案例 |
| [广告投放平台｜落地页分析报表 - 巨量帮助](https://support.oceanengine.com/support/content/130516) | 内 | 待核验 | 缺转化事件到结算的映射、归因窗口与退款口径 |
| [短剧苦红果久矣-36氪](https://ad.36kr.com/p/3996927846355077) | 内 | 待核验 | 缺按剧披露的投流成本、退款与结算单 |
| [短剧的素材已基本完成，后期工作量较小。鉴于当前真人短剧的商业价值潜力以及 2026 年 AI 短剧市场的预期爆发，参考同类题材短剧作品播放情况及 2025 年成本回收数据等综合分析后将在产品中的短剧按照同类库存剧的比例计提存货跌价准备。](https://static.cninfo.com.cn/finalpage/2026-06-30/1225397242.PDF) | 内 | 淘汰 | 同一披露已用于 11-27 短剧 ROI 原子 |
| [200部才出1个爆款！超九成AI短剧处于亏损状态](https://m.yicai.com/news/103361330.html) | 内 | 待核验 | 需回溯亏损样本数、统计周期、全成本定义及原始数据 |
| [En Chine, l'IA produit désormais 90 % des miniséries pour smartphones et fait plonger les revenus des créateurs](https://www.lemonde.fr/economie/article/2026/10/22/en-chine-l-ia-produit-desormais-90-des-miniseries-pour-smartphones-et-fait-plonger-les-revenus-des-createurs_6798594_3234.html) | 外 | 待核验 | 缺创作者同批作品的原始收入账和统计分母 |
| [Monetization icon guide for YouTube Studio - Computer - YouTube Help](https://support.google.com/youtube/answer/9208564) | 外 | 淘汰 | 广告适配图标与 11-26 Studio 通知分流主题重复 |

## compliance

- 候选 9 条，已晋升 1、待核验 3、淘汰 5。
- 检索 `生成式AI 短视频 侵权 案例 证据 site:court.gov.cn`、`AI short video advertising disclosure synthetic endorsement site:ftc.gov`、`短视频 AI 广告 标识 处罚 案例 site:samr.gov.cn OR site:gov.cn`、`11月28日 广电总局 网络视听节目不良传播行为专项治理 AI魔改 site:nrta.gov.cn`。
- 缺口 缺重庆案例最终处置及 11 月广电官方逐案详情。

| 候选 | 地区 | 分层 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [AI 广告中的排队热销也要有事实依据](https://www.samr.gov.cn/ggjgs/sjdt/gzdt/art/2026/art_b7e3389885694f2cb66f5bd1ab6764ae.html) | 内 | 已晋升 | [AI 广告中的排队热销也要有事实依据](./compliance-ai-fake-demand-ad.md) |
| [新浪转述 11 月专项治理](https://finance.sina.com.cn/roll/2026-11-30/doc-inkanstp3261226.shtml) | 内 | 待核验 | 未取得所指 11 月专项治理原文，无法逐案确认违规事实 |
| [新浪平台审核评论](https://news.sina.cn/bignews/insight/2026-11-29/detail-inkakceq8792585.d.html?vt=4) | 内 | 淘汰 | 原文不可访问，未提供可追溯的案号与判决全文 |
| [最高人民法院发布人民法院网络法治典型案例 - 中华人民共和国最高人民法院](https://www.court.gov.cn/zixun/xiangqing/512041.html) | 内 | 淘汰 | 委托拟声带货的共同侵权案例已有 11-14 原子 |
| [最高人民法院发布2024年人民法院知识产权典型案例 - 最高人民法院知识产权法庭](https://ipc.court.gov.cn/zh-cn/news/view-4205.html) | 内 | 待核验 | 需对照案例全文和现有换脸风险稿，核定源视频许可的可执行增量 |
| [最高法发布《关于依法审理涉人工智能纠纷案件的意见》 - 中华人民共和国最高人民法院](https://www.court.gov.cn/zixun/xiangqing/511101.html) | 内 | 淘汰 | 最高法意见已由 11-15 AI 侵权处置原子覆盖 |
| [Disclosures 101 for Social Media Influencers ｜ Federal Trade Commission](https://search.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers) | 外 | 待核验 | 原指引是商业关系披露，缺适用于具体 AI 广告形态的对应执法材料 |
| [北京查处首例滥用AI技术发布虚假广告案](https://www.samr.gov.cn/xw/df/art/2025/art_021c832229aa4e07a8cf55cd3df8fdfb.html) | 内 | 淘汰 | 主持人仿冒加食品疗效与现有仿冒及医疗内容门槛高度重叠 |
| [网信部门从严整治传播无AI标识的虚假不实信息问题_中央网络安全和信息化委员会办公室](https://www.cac.gov.cn/2026-02/12/c_1772636033171974.htm) | 内 | 淘汰 | 同一通报已用于 11-11 标识和内容审核原子 |
