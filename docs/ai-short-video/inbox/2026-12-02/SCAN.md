# 2026-12-02 六维扫描账本

采集日按 Asia/Shanghai。爬虫报告 4 条唯一线索，国内 2、海外 2，六维标签覆盖分别为 1 / 3 / 2 / 3 / 0 / 1。Google News RSS 记录 robots 拒绝，未绕过。先按六维补做两轮中英文检索，再打开晋升候选原始文档或署名通稿、核验事实并与历史比对。

下表统计进入账本的**线索归属次数**，同一事件或来源跨维只按各维语境计一次。转载与替代来源因可访问性和证据角色不同分别记录。国内 32、海外 18，按归属约 65:35。待核验含尚缺原始证据或实测的方向。11-30 和 12-01 均有六维晋升，当前无连续两次缺项；本日优先补爬虫为零的增长维度。

| 维度 | 爬虫标签数 | 入账 | 已晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: |
| general | 1 | 8 | 1 | 2 | 5 |
| platforms | 3 | 8 | 1 | 1 | 6 |
| types | 2 | 8 | 2 | 3 | 3 |
| pipeline | 3 | 10 | 1 | 2 | 7 |
| growth | 0 | 8 | 1 | 5 | 2 |
| compliance | 1 | 8 | 1 | 1 | 6 |

去重范围覆盖 PLAYBOOK、正式精选、历日摘要和新旧 inbox 原子，用 URL、源文标题及关键术语匹配。重复判断按可执行结论，跨工具仅在新入口、验收条件或成本口径确有增量时落条。

## general

检索词（两轮）`阿里云 万相 视频 首尾帧 镜头 失败 局部编辑 画面 运动 官方` · `AI video production failure breakdown motion artifacts camera control Luma Adobe official` · `万相 AI 视频 失败样本 负面提示词 镜头约束 site:help.aliyun.com` · `Runway AI video motion failure limitations prompt site:help.runwayml.com` · `Adobe Firefly video camera motion reference limits site:helpx.adobe.com`

晋升原子 [商品展示短片先按同一 SKU 审参考图](./general-sku-reference.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [阿里云商品视频基础版](https://help.aliyun.com/zh/aidge/e-commerce-video-generation-basic-edition) | 中 | 已晋升 | 同款参考图与后台 SKU 校验 |
| [万相 2.7 视频编辑](https://docs.bailian.console.aliyun.com/zh/model-studio/wan-video-editing-guide) | 中 | 待核验 | 缺同镜头局部编辑和重生的有效成片率、工时与账单对照 |
| [万相 3 生成指南](https://www.alibabacloud.com/help/zh/model-studio/wan3-video-generation-guide) | 中 | 淘汰 | 控制输入家族与既有 11-20、11-30 条目重复 |
| [万相首尾帧](https://help.aliyun.com/zh/model-studio/legacy-image-to-video-by-first-and-last-frame-api-reference) | 中 | 淘汰 | 12-01 已记画幅约束 |
| [万相通用编辑](https://www.alibabacloud.com/help/zh/model-studio/wan-vace-guide) | 中 | 淘汰 | 旧编辑入口，和遮罩修复无新结论 |
| [ContinuumGlobal 报道](https://www.demandgenreport.com/industry-news/news-brief/continuumglobal-launches-ai-video-assistant-for-marketing-workflows/55427) | 外 | 淘汰 | 原链接不可访问；[厂商原稿](https://www.prnewswire.com/news-releases/continuumglobals-smart-marketing-engine-releases-new-feature-to-connect-video-concept-development-storyboarding-and-production-with-human-review-and-control-302930230.html) 已确认先审分镜，实操与 PLAYBOOK 重复 |
| [Runway 图生视频提示](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | 外 | 淘汰 | 运动提示与 11-12 冲突线索预检已覆盖 |
| [Firefly 匹配相机运动](https://helpx.adobe.com/africa/firefly/web/work-with-audio-and-video/work-with-video/match-camera-motion-to-reference-video.html) | 外 | 待核验 | 缺竖屏快速运镜失败样片及帧间对照 |

## platforms

检索词（两轮）`抖音 快手 短视频 审核失败 拒审 申诉 AI 微短剧 官方 开放平台` · `YouTube Shorts TikTok rejected recommendation analytics appeal ineligible support` · `微短剧 专项治理 推进会 八个方面 2026 12 1 广电总局` · `site:nrta.gov.cn 微短剧 专项治理 推进会 12月1日` · `site:support.tiktok.com For You feed ineligible appeal analytics`

晋升原子 [个人上传微短剧先确认专门入口与人审](./platforms-microdrama-ugc-review.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [广电总局 12 月部署](https://xinwen.bjd.com.cn/content/5f2a12bbe4b0d7d5fee7a10d/s6b0eee7fe4b039a8e2f446ad.html) | 中 | 已晋升 | 个人专门入口、全量审核；[新华社现场交叉证据](https://www3.xinhuanet.com/politics/20261202/ffed5874fd214298a937449fd1a5d75b/c.html)并入同一事件 |
| [网易报道](https://m.163.com/news/article/LD4J489C05119QDB.html) | 中 | 淘汰 | 原链接不可打开，事件由通稿与现场报道核实 |
| [新浪报道](https://finance.sina.com.cn/wm/2026-12-02/doc-inkasuir2659201.shtml) | 中 | 淘汰 | 原链接不可打开，同一事件重复 |
| [抖音挂载使用规范](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/operation/platform-capabilities/video/mount-usage-spec) | 中 | 淘汰 | 挂载预检已有 11-27 原子，未据申诉页外推成功率 |
| [抖音信息流审核申诉](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/flow-entrance/toutiao/recommend/information-flow-audit-complaints-resolve-common-reason-for-rejection) | 中 | 淘汰 | 文档为指定信息流入口，不能外推一般短视频推荐 |
| [VisionStory 新闻转载](https://finance.yahoo.com/technology/ai/articles/visionstory-expands-ai-avatar-development-152500922.html) | 外 | 淘汰 | 原链接不可访问，厂商更新属于制作工具能力，归制作管线 |
| [TikTok 账号执法系统](https://newsroom.tiktok.com/supporting-creators-with-an-updated-account-enforcement-system/?lang=en) | 外 | 待核验 | 需当前针对单条推荐资格与账号处罚的端内界面及申诉状态样本 |
| [第三方 TikTok 限流排查](https://www.post2all.com/blog/tiktok-not-eligible-for-for-you) | 外 | 淘汰 | 营销页面无法证明推荐阈值 |

## types

检索词（两轮）`阿里云 数字人 口播 漫剧 视频 失败 多语言 发音 停顿 官方` · `AI lip sync dubbing short video limitations overlapping speakers YouTube HeyGen official` · `AI漫剧 制作 失败 返工 角色 连续 复盘 2026 广电` · `site:support.google.com/youtube automatic dubbing mispronunciations overlapping speakers` · `site:help.aliyun.com 视频翻译 说话人 重叠 限制`

晋升原子 [中文数字人口播先试听品牌词和金额](./types-avatar-pronunciation-preflight.md) · [出海口播先审核自动配音，再放出语言轨](./types-youtube-dub-review.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [阿里云数字人 SSML](https://help.aliyun.com/zh/avatar/avatar/developer-reference/use-ssml) | 中 | 已晋升 | 口播读音预检 |
| [国内微短剧治理：类型占比](https://xinwen.bjd.com.cn/content/5f2a12bbe4b0d7d5fee7a10d/s6b0eee7fe4b039a8e2f446ad.html) | 中 | 待核验 | 总体部署可核，缺平台实施口径和可比题材样本；故事差异化已见 11-23 |
| [网易报道](https://m.163.com/news/article/LD4J489C05119QDB.html) | 中 | 淘汰 | 不可访问且与治理通稿重复 |
| [新浪报道](https://finance.sina.com.cn/wm/2026-12-02/doc-inkasuir2659201.shtml) | 中 | 淘汰 | 不可访问且与治理通稿重复 |
| [人民日报地方频道 AI 漫剧观察](https://sc.people.com.cn/GB/n2/2026/0924/c345167-41706759.html) | 中 | 待核验 | 缺分类型、可复核的弃剧曲线及制作失败样本 |
| [YouTube 自动配音](https://support.google.com/youtube/answer/15569972?hl=en-386) | 外 | 已晋升 | 源语言、人工试听与发布门禁 |
| [HeyGen 视频翻译](https://help.heygen.com/en/articles/10029081-how-to-get-started-with-video-translation) | 外 | 待核验 | 缺多人重叠对白及语言版本同片对照 |
| [YouTube 自动配音失败社区帖](https://support.google.com/youtube/thread/464793699/auto-dubbing-failed-how-to-retry-it?hl=en) | 外 | 淘汰 | 单个社区帖无法证明重试可用性 |

## pipeline

检索词（两轮）`火山引擎 阿里云 视频 生成 异步 失败 计费 积分 并发 工作流 文件过期` · `AI video generation workflow credit burn failed tasks artifact expiry official Runway fal` · `site:volcengine.com/docs 视频生成 失败 任务 过期 24小时 计费` · `site:help.aliyun.com 视频生成 任务 id 过期 24 小时 并发` · `site:docs.dev.runwayml.com outputs expire 24 48 hours video`

晋升原子 [VisionStory 视频先按参考时长报价，再对账](./pipeline-visionstory-reference-quote.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [网易报道](https://m.163.com/news/article/LD4J489C05119QDB.html) | 中 | 淘汰 | 不可访问，治理报道归平台及增长 |
| [阿里云电商视频故障 FAQ](https://help.aliyun.com/zh/aidge/frequently-asked-questions-and-troubleshooting-video-generate) | 中 | 淘汰 | 异步任务恢复已见 11-30 Aidge 原子 |
| [阿里云基础版规格和计费](https://help.aliyun.com/zh/aidge/e-commerce-video-generation-basic-edition) | 中 | 待核验 | 页面分辨率与计费表规格有落差，需当前契约或实际账单核实 1080P |
| [Seedance 批量按次计费文章](https://www.volcengine.com/article/2686269) | 中 | 待核验 | 产品站文章不足以核对具体单价和并发，需当前正式 API 计费协议与账单 |
| [万相 3 端到端生成](https://docs.bailian.console.aliyun.com/zh/model-studio/wan3-video-generation-guide) | 中 | 淘汰 | 镜头生成和输入计费已有历史原子 |
| [ContinuumGlobal 报道](https://www.demandgenreport.com/industry-news/news-brief/continuumglobal-launches-ai-video-assistant-for-marketing-workflows/55427) | 外 | 淘汰 | 不可访问，厂商稿的人工审分镜已被手册覆盖 |
| [VisionStory 新闻转载](https://finance.yahoo.com/technology/ai/articles/visionstory-expands-ai-avatar-development-152500922.html) | 外 | 淘汰 | 不可访问，以厂商更新日志替代 |
| [VisionStory 更新日志](https://developers.visionstory.ai/guides/changelog) | 外 | 已晋升 | 含参考视频的预报价；固定单价、报价误差与失败退款仍缺实账 |
| [Runway 临时输出](https://docs.dev.runwayml.com/assets/outputs/) | 外 | 淘汰 | 11-13 已覆盖 24–48 小时和转存 |
| [Runway 生成扣费与退款](https://help.runwayml.com/hc/en-us/articles/55412733862675-Why-do-I-see-a-charge-and-a-refund-for-the-same-generation) | 外 | 淘汰 | 11-23 已有预留与最终积分对账 |

## growth

检索词（两轮）`抖音 短剧 ROI 投流 退款 回传 千川 巨量引擎 官方` · `Shorts demonetization ROI pitfalls TikTok Creator Rewards RPM qualified views retroactive deductions official` · `微短剧 投流 亏损 失败 复盘 2026 单剧 账本` · `site:support.tiktok.com creator rewards qualified views disqualified rewards deducted` · `site:developer.open-douyin.com 微短剧 广告结算 无效流量`

晋升原子 [微短剧把观看现金激励单列做零补贴测算](./growth-microdrama-cash-reward.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [广电总局观看激励措施](https://xinwen.bjd.com.cn/content/5f2a12bbe4b0d7d5fee7a10d/s6b0eee7fe4b039a8e2f446ad.html) | 中 | 已晋升 | 年底取消面向观众的现金激励，检查无激励情景 |
| [抖音短剧媒资账单](https://developer.open-douyin.com/docs/resource/zh-CN/developer/tools/cloud/charge/short-drama-billing) | 中 | 淘汰 | 12-01 已记 |
| [随心推 ROI 保障](https://lf3-cdn-tos.draftstatic.com/obj/ies-hotsoon-draft/Data-douecp/6a71af1f-2908-4d26-8280-40b261f1e4d9.html) | 中 | 待核验 | 缺短剧业务适用范围及当前计划资格确认 |
| [抖音暂停启航计划公告](https://developer.open-douyin.com/forum/bulletin/post/6ac87148b193441d1caa6f38) | 中 | 待核验 | 旧阶段公告不能推断今日补贴条款，缺当前扶持政策 |
| [短剧项目亏损报道](https://finance.sina.com.cn/tech/roll/2026-09-09/doc-inirfcpy8663606.shtml) | 中 | 待核验 | 缺完整项目样本、分母、实收、退款和投流账单 |
| [抖音流量主行为规范](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/operation/management/publisher/LLZ) | 中 | 待核验 | 缺短剧小程序扣减结算样本和同周期回传 |
| [YouTube Shorts 收益政策](https://support.google.com/youtube/answer/12504220?no_head=1) | 外 | 淘汰 | 11-16 YPP 月度门槛和 11-30 无效流量已覆盖 |
| [TikTok Creator Rewards 公告](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program/?lang=en) | 外 | 待核验 | 旧公告缺当前地区资格和视频取消资格后实际扣回账单 |

## compliance

检索词（两轮）`网信办 AI 短视频 标识 处罚 案例 微短剧 著作权 官方` · `AI video creator disclosure removal provenance TikTok YouTube impersonation enforcement official` · `2026 AI生成短视频 处罚 标识 典型案例 site:cac.gov.cn` · `site:spp.gov.cn AI短剧 盗录 牟利` · `site:support.google.com/youtube AI labels disclosure appeal 2026`

晋升原子 [用剪辑工具导出后复核生成内容标识](./compliance-tool-label-enforcement.md)

| 候选 | 地区 | 处置 | 依据或缺口 |
| --- | --- | --- | --- |
| [网信办标识执法通报](https://www.cac.gov.cn/2026-04/28/c_1779119736411711.htm) | 中 | 已晋升 | 发布前复核生成与剪辑交付物 |
| [新浪治理转载](https://finance.sina.com.cn/wm/2026-12-02/doc-inkasuir2659201.shtml) | 中 | 淘汰 | 原链接不可访问，同一治理事件已由通稿与现场报道核对 |
| [最高检 AI 短剧盗录案](https://www.spp.gov.cn/spp/zdgz/202605/t20260509_727052.shtml) | 中 | 淘汰 | 原始网页返回 403，未据摘要采信判决细节 |
| [微短剧发展管理办法](https://weihu.nrta.gov.cn/art/2026/7/31/art_1588_73827.html) | 中 | 淘汰 | 备案、许可与标注已见 10-22 |
| [网信办公众人物仿冒处置](https://www.cac.gov.cn/2026-11/06/c_1795720746219974.htm) | 中 | 淘汰 | 11-09 已记 |
| [网信办短视频内容标注部署](https://www.cac.gov.cn/2026-05/12/c_1780328273038196.htm) | 中 | 淘汰 | 六类标签已有 10-23 记录 |
| [YouTube AI 披露标签更新](https://support.google.com/youtube/blog/424874071/updates-to-ai-content-disclosure-and-labels?hl=en) | 外 | 待核验 | 需确认入口覆盖范围及自动标识争议的实际处理反馈 |
| [TikTok Shop AI 内容限制](https://seller-us.tiktok.com/university/essay?knowledge_id=491489038501663) | 外 | 淘汰 | 10-28 已覆盖 AI 商品真实性约束 |
