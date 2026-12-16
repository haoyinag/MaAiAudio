# 2026-12-14 六维扫描账本

采集日为 Asia/Shanghai。先按国内、海外分别补扫技巧、端到端流程、失败与废片成本、拒审/取消变现及 ROI，再打开晋升来源并按主题和 URL 对照历史 DIGEST、原子稿（含 v0）和 PLAYBOOK。

爬虫 4 个唯一 URL，国内 2 / 海外 2；多标签覆盖依次为 general 0、platforms 3、types 2、pipeline 2、growth 0、compliance 0。六维全部低于 8 条发现目标。爬虫记录两种语言的 Google News RSS 被 robots 拒绝，补扫使用公开网页与官方文档，无绕过访问控制。

本账本共 61 条维度线索（国内 36 / 海外 25，约 59:41）。同 URL 跨维重复记账，补充法条不单计，比例是维度线索口径。共晋升 9 篇普通原子。12-10、12-11 两期各维均有晋升。

## general 通用技巧

- 爬虫 0。定向补扫 9 条入账（国内 5 / 海外 4）。晋升 1、待核验 3、淘汰 5。
- 国内检索 `万相 图生视频 镜头 提示词 视频生成 失败 抖动 快速运动 阿里云`、`可灵 生成 失败 视频 参考图 模糊 多主体 官方`。海外检索 `Runway Veo image to video prompt troubleshooting motion scene cuts video artifacts official`、`AI video production case study failed shots rerenders credits animation studio official`；另找 `Autodesk AU26 AI film continuity Flow Studio` 的一手案例。
- 已晋升 · [百炼固定镜头位移验收](./general-happyhorse-landmark-displacement.md)。新增以静态参照物区别真实走位与原地迈步，厂商案例给定空间验收取点。
- 待核验 · [可灵 4.0 媒体演示](https://xiaohu.ai/article/kling-4/)，缺厂商原页可确认的多参考视频版本规格及失败样例；[百度智能云运镜](https://bce-cdn.bj.bcebos.com/p3m/pdf/bce-doc/online/VOD/VOD.pdf?timeStamp=1731801600081#page=83)，缺当前产品版本、失败例与实际入口对应；[Autodesk 连续性问题报道](https://www.creativebloq.com/3d/autodesks-own-ai-film-has-a-continuity-error-nobody-could-prompt-away) 仅作制作瓶颈线索，缺创作者原始逐镜重拍对照及实际开销。
- 淘汰 · [千问办公图生视频](https://help.aliyun.com/zh/qwenwork/cn-ecommerce-core-image-to-video)，主体运动及重新生成与[万相提示词结构](../2026-10-22/通用技巧-万相视频结构化提示词.md)重叠，入口换名无新方法；[可灵动作控制](https://docs.qingque.cn/d/home/eZQAl5y8xNSkr0iYUS8-bpGvP?identityId=1uX4dFq8Jtr) 已记[面部绑定](../2026-12-10/general-kling-face-binding.md)；[Runway 图生视频提示](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) 与[清除冲突运动线索](../2026-11-12/通用技巧-图生视频先清理冲突运动线索.md)及前日时长预算重叠；[Runway 生成错误](https://help.runwayml.com/hc/en-us/articles/32880432736659-Why-am-I-receiving-errors-when-trying-to-generate) 已收[错误分流](../2026-11-23/general-runway-error-state-triage.md)；[Reddit 已移除讨论](https://www.reddit.com/r/runwayml/comments/1y328ad/removed/) 缺完整素材、提示词与出片对照。
- 缺口 · 固定场景走位缺多批样本的废片比例、用量记录和跨机位可重复性。12-10、12-11 两期均有晋升。

## platforms｜平台技巧

- 候选 **11 条**（爬虫 3、补搜 8，国内 6／海外 5）。搜索包括「抖音开放平台 短剧 小程序 发布审核 失败 违规 限流」「快手开放平台 短剧 短视频 投稿 审核 下架」「B站 短视频 流量 退回 审核 原因」「快手 短剧 挂载 预览 拒绝」及 “YouTube Shorts upload failed feature restriction recommendation copyright”, “TikTok post not eligible for recommendation appeal delete upload”, “Instagram Reels account status recommendation eligibility”。
- 已晋升（1） [快手挂载页验收](./platforms-kuaishou-mount-page-preflight.md)。
- 待核验（2） [大众网记者实测](https://www.dzwww.com/news/yw/202612/t20261212_18382789.htm) 提供记者观察及从业者陈述，需平台署名政策、账号和样本配置及实际审核队列证据方可归因；[B 站流量受影响通知](https://www.bilibili.com/opus/658165963880923157) 需补当前创作中心路径、规则版本或一份当期脱敏通知。
- 淘汰（8） [光明网采访](https://legal.gmw.cn/2026-12/11/content_39149840.htm) 原文访问失败；[Gigwise 工具榜](https://www.gigwise.com/best-ai-music-video-generators-in-2027) 原文访问失败且搜索摘要只到生成工具推荐；[B 站版权保护规则页](https://www.bilibili.com/blackboard/activity-pGSE04VDLK.html) 原页无可读取正文；[抖音小程序运营规范](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/operation/management/specification/standard) 泛规则，未补充 [抖音挂载审核](../2026-11-27/platforms-douyin-anchor-review.md) 已收录的审查动作；[YouTube Studio Notices](https://support.google.com/youtube/answer/17011221) 重复 [通知分流](../2026-11-26/platforms-youtube-studio-notice-triage.md)；[YouTube 上传预检查](https://www.youtube.com/watch?v=-wymgcEJWyM) 旧发布公告且与已有版权、广告适投通知的排查流程重叠；[TikTok 推荐机制说明](https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content/) 未提供特定低流量判罚阈值；[TikTok 内容违规与封禁](https://support.tiktok.com/en/safety-hc/account-and-user-safety/content-violations-and-bans) 与已有 [帖子状态](../2026-12-11/platforms-tiktok-post-status.md) 重叠。
- 缺口：尚缺当前 B 站真实通知和跨平台推荐对照样本，未形成新限流阈值。

## types 类型技巧

- 爬虫 2，定向补扫 9 条入账，合计 11（国内 7 / 海外 4）。晋升覆盖 2 条来源、待核验 4、淘汰 5。
- 国内检索 `腾讯云 数字人 视频 合成 音频 口型 字幕 数字人 失败 文档`、`AI漫剧 制作 流程 失败 分镜 对口型 中文 官方 案例`、`微短剧治理后记者实测多平台 央广网 管昕 孙欣 2026`，另按标题和地址回查光明网线索。海外检索 `AI dubbing short films lip sync limitations multi speaker translation HeyGen ElevenLabs official documentation`、`AI comic animation microdrama soundtrack caption silent short video workflow official case study Adobe CapCut`。
- 已晋升 · [多语译声、对口型和混音分步验收](./types-dub-lip-sync-cutaways.md)。原页为 LipDub 和 sync. labs 两家帮助中心。分别核对出镜人数路由、原声丢失、反应镜头保留和两阶段成本边界。
- 待核验 · [央广网记者观察的转载](https://www.dzwww.com/news/yw/202612/t20261212_18382789.htm) 有明确账号及时段，但缺同账号治理前基线、跨账号重复观察和平台总体数据，不能推广推荐机制或题材配比；[腾讯数智人基础版 API](https://cloud.tencent.com/document/product/1240/81268) 记录单次回调与音频规格，缺失败回调后的取件实测和当前账号入口适用情况；[湖南日报 AI 动态漫采访](https://hnrb.hunantoday.cn/hnrb_epaper/images/2026-01/27/08/2026012708_pdf.pdf#page=1) 有比例、透视和手脚返工线索，缺逐镜原始对照与修复工时；[海外 AI 衍生短剧制作访谈](https://www.creativebloq.com/ai/this-indie-dev-found-a-use-for-ai-but-says-the-project-was-still-firmly-human-led) 缺制作方原始工单、按集成本及排除人工制作影响的对照。
- 淘汰 · [光明网 AI 短剧评论](https://legal.gmw.cn/2026-12/11/content_39149840.htm) 原页本次不可访问；[昆仑万维季报](https://static.cninfo.com.cn/finalpage/2024-10-30/1221559323.PDF#page=10) 是早期工具流程，缺当前契约和可复核失败记录；[AI 漫剧制作六步报告](https://hulianhutongshequ.cn/upload/tank/report/2026/202603/1/f6d17c1f7ffb40bdb0ddd13b9e536515.pdf#page=5) 与 [PLAYBOOK](../../PLAYBOOK.md) 角色锚定、分镜、配音及验收步骤重叠；[HeyGen Academy 本地化](https://www.heygen.com/en-gb/academy/Localization/how-to-translate-your-video) 已被本条更细的跳过同步场景覆盖；[Dreamina 动画流程](https://dreamina.capcut.com/ai-video/how-to-make-ai-animated-short-film) 是常规分镜、剪辑留工程与声音分轨，无独立增量。
- 缺口 · 漫剧返工样本多为采访，缺按镜记账的一手工程；本地化覆盖出片流程，缺可比重生账单。12-10、12-11 两期均有晋升。

## pipeline 制作管线

- 候选 10（爬虫 2、补搜 8，国内 5 / 海外 5）。晋升 2、待核验 2、淘汰 6。
- 国内检索 `AI 视频 云端 制作 工作流 生成失败 积分 计费 排队 火山引擎 阿里云 腾讯云`、`AI 视频 剪辑 导出 工作流 回调 字幕 成本 瓶颈 火山 腾讯云`、`site:volcengine.com 视频生成 任务 取消 结果过期 下载 Seedance 计费`。海外检索 `AI video production workflow failure breakdown credit burn Adobe Firefly Luma Google Flow official`、`Runway API fal video queue retry timeout billing credits official Google Veo`、`fal.ai documentation queue request cancellation already in progress billing request timeout video`、`Luma Dream Machine credits failed generations refunds official Runway Google Flow credit refunds failed generation`。
- 已晋升 · [TokenHub 视频重试按结果对账](./pipeline-tokenhub-video-retry-billing.md)、[fal 队列超时与取消](./pipeline-fal-queue-timeout-cancel.md)。
- 待核验 · [火山引擎点播计费 FAQ](https://docs.volcengine.com/docs/video-on-demand/billing-faqs?lang=zh) 的分片残留需要短视频批次的实际留存时长、生命周期配置与存储账单才能量化；[冰川 GPT 创作工坊](https://chat.q1.com/help/04_workshop) 的参考视频附加费缺所用模型当期价格和实际费用对账。
- 淘汰 · [Gigwise 工具榜](https://www.gigwise.com/best-ai-music-video-generators-in-2027) 原页不可访问；[Fetra 集成稿](https://www.oklahoman.com/press-release/story/266636/fetra-brings-ai-visual-creation-into-five-leading-ai-platforms-through-mcp-integration) 原页不可访问、摘要无可复现的制作验收合同；[腾讯 MPS 文档生视频](https://cloud.tencent.com.cn/document/product/862/138039) 阶段门禁与临时预览已在 [12-10](../2026-12-10/pipeline-tencent-mps-stage.md)；[IMS 排障 FAQ](https://help.aliyun.com/zh/ims/support/intelligent-production-making-faq) 的长时间线费用已在 [12-09](../2026-12-09/pipeline-ims-duration-cap.md)；[Runway 积分冲销](https://help.runwayml.com/hc/en-us/articles/55412733862675-Why-do-I-see-a-charge-and-a-refund-for-the-same-generation) 重复 [预留和净扣款](../2026-11-23/pipeline-runway-reserved-final-credit-reconciliation.md)；[Luma 生成排障](https://lumalabs.ai/learning-hub/generation-issues) 未提供这轮要补的按镜重试用量与失败成本数据。
- 缺口 · 排队与取消有文档证据，仍缺跨模型、同素材的废片率与实际账单。

## growth｜增长变现

- 候选 **10 条**（爬虫 0、补搜 10，国内 6／海外 4）。搜索包括「抖音开放平台 短剧推广 结算 订单 退款 归因 ROI 巨量引擎」「巨量引擎 短剧推广 转化 成本 归因 ROI 投放失败」「快手 磁力引擎 短剧 投流 激励 收益 ROI 退款」及 “TikTok Shorts demonetization ROI pitfalls”, “TikTok ad attribution window time to conversion conversion lift”, “Meta content monetization non qualified views”。
- 已晋升（2） [抖音小程序推广按日活计费](./growth-douyin-dau-user-day.md)、[巨量本地推并行投放的全域支付 ROI](./growth-douyin-local-roi.md)。
- 待核验（2） [千川标准投放成本保障规则](https://school.jinritemai.com/doudian/web/articlev0/aJq5ye7vuAih) 缺短剧或本账户具体计划的适用条件与生效保障金额，不能据此承诺补差；[TikTok Conversion Insights](https://ads.tiktok.com/resources/help/article/about-attribution-analytics?lang=en) 已确认可对比归因窗口、转化用时且第三方对比受可用性限制，缺新的账户级报告条件或同任务 TikTok／GA 导出对照以形成现有归因条目之外的实操结论。
- 淘汰（6） [抖音短剧媒资计费](https://developer.open-douyin.com/docs/resource/zh-CN/developer/tools/cloud/charge/short-drama-billing) 重复 [分发成本](../2026-12-01/growth-douyin-short-drama-delivery-cost.md)；[抖音小程序推广课](https://developer.open-douyin.com/school/course/74) 的退款和分佣流程已由 [退款对账](../2026-12-01/growth-douyin-split-refund-reconciliation.md) 归档；[2024 短剧小程序分佣通知](https://developer.open-douyin.com/forum/bulletin/post/665d6c605eaaf48630d540c4) 限历史上线口径，不可用作当前通用报价；[TikTok Conversion Lift](https://ads.tiktok.com/resources/help/article/about-conversion-lift-study?lang=en) 重复 [增量实验](../2026-12-04/growth-tiktok-lift.md)；[Meta 合格播放培训](https://business-auth.facebook.com/business/learn/lessons/how-make-money-facebook) 重复 [合格播放分账](../2026-11-19/growth-facebook-qualified-view-ledger.md)；[YouTube Shorts 收益政策](https://support.google.com/youtube/answer/12504220) 的 2027 合格播放门槛已收录于 [YouTube 收益门槛](../2026-11-16/增长变现-YouTube-2027分开计算入驻活跃与Shorts月度收益门槛.md)。
- 缺口：缺快手与海外 AI 短剧从素材支出到实际结算的逐项一手账单，未从官方功能说明或付费投放报告推算项目利润。

## compliance 合规风控

- 候选 10（爬虫 0、补搜 10，国内 7 / 海外 3）。晋升 2、待核验 2、淘汰 6。法律正文作为晋升条目的补充证据，不单计候选。
- 国内检索 `AI 生成 视频 肖像 配音 版权 侵权 判决 短剧 最高法院 网信办`、`AI 广告 短视频 虚拟人 生成 标识 拒审 市场监管 总局 平台`、`site:court.gov.cn AI声音 生成 授权 配音 视频 典型 案例`、`site:gov.cn AI 微短剧 侵权 标识 典型案例 2026`、`AI短剧 盗播 覃 沙 黄埔 人民法院 检察院 1716 AI 独创性`、`AI 续写 改编 著作权 著作权法 第十三条 第十条 中国 人大 gov.cn`。海外检索 `AI video copyright voice clone short video enforcement FTC copyright office digital replicas case`、`synthetic AI video disclosure content credentials takedown advertiser official UK ASA EU YouTube`、`site:ftc.gov AI fake reviews prohibited incentives disclosure video testimonials final rule`、`site:copyright.gov AI copyrightability human authorship audiovisual selection arrangement`。
- 已晋升 · [AI 短剧权属留存](./compliance-ai-drama-rights-evidence.md)、[YouTube 合成信号检测边界](./compliance-youtube-provenance-negative-result.md)。
- 待核验 · [江苏检察网 AI 续写讨论](https://www.jsjc.gov.cn/yaowen/202612/t20261214_1378842.shtml) 原页直开失败，相关个案需要可读原文及授权或裁判记录；[日本声音克隆案报道](https://apnews.com/article/a2a9596a197f149398771a9166043ef9) 缺可取得的原裁判、救济范围及后续程序状态。
- 淘汰 · [广州知识产权法院报道](https://www.gipc.gov.cn/front/showArticle?id=2942) 和 [最高检站点同案报道](https://www.spp.gov.cn/spp/zdgz/202605/t20260509_727052.shtml) 未取得可读正文，改用含办案人直接陈述的可读来源；[广电治理通报](https://www.nrta.gov.cn/col/col114/art/2026/art_ffde1ff68d7d48038fd4838b3b7baba5.html) 重复 [制作机构提级审核](../2026-12-10/compliance-nrta-producer-escalated-review.md)；[重庆 AI 虚假广告](https://www.samr.gov.cn/ggjgs/sjdt/gzdt/art/2026/art_b7e3389885694f2cb66f5bd1ab6764ae.html) 与 [虚构需求风险](../2026-11-30/compliance-ai-fake-demand-ad.md) 重叠；[北京虚假 AI 广告](https://www.samr.gov.cn/ggjgs/tpxw/art/2025/art_4b6f8322fe664db7818374ac5896ac68.html) 重复人物冒用和无依据功效边界；[FTC 假评价规则](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials) 已由 [证言证据条目](../2026-12-01/compliance-ftc-avatar-testimonial-evidence.md) 覆盖本轮短视频问题。
- 缺口 · 尚缺 AI 续写个案的权利人授权、裁判原文与实际处置；未据采访推定统一侵权结论。
