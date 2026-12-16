# 2026-12-16 六维扫描账本

按 Asia/Shanghai 采集。先读爬虫覆盖，再并行检索六维与两地来源，然后打开原文、核历史和分层。下列日期为采集日期；收录的旧文只代表今天核到的知识增量。

## 候选池与口径

爬虫于上海时间 08:30 生成 14 条独立线索（国内 11、海外 3）。原始 coverage 允许跨维；36 个中英文 Google News RSS 入口报告 robots denied，保留限制，改走独立网页检索及公开原文。12-14、12-15 两份摘要均有六维晋升。优先补扫原始计数不足 8 的 general、types、growth、compliance，同时复查 platforms、pipeline 的来源质量。

纳入人工评议 48 条（爬虫 14 + 补搜 34），国内 30、海外 18，占 62.5% / 37.5%。地区按来源服务市场或编辑入口归类；爬虫保留其输入标记，PixVerse 英文国际 API 按海外入口。多页支持一个结论时合为一条线索。爬虫转载与另行找到的原始证据分别记去向。只计进入评议的主题，不计搜索引擎返回的全部结果。按唯一编号计，晋升 12、待核验 7、淘汰 29。

| 维度 | 原始覆盖 | 补搜入池 | 总候选 | 晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 2 | 7 | 9 | 1 | 2 | 6 |
| platforms | 8 | 4 | 12 | 1 | 1 | 10 |
| types | 5 | 5 | 10 | 3 | 1 | 6 |
| pipeline | 14 | 5 | 19 | 3 | 1 | 15 |
| growth | 3 | 6 | 9 | 2 | 2 | 5 |
| compliance | 4 | 7 | 11 | 2 | 0 | 9 |

爬虫候选保留原始多维标签，同一 C 编号可出现在多行；普通原子稿各归一个主维度。对照范围为现有各日 DIGEST、原子稿（含 v0 历史目录）及 PLAYBOOK，按来源 URL、产品名、操作及失败条件去重。未用厂商展示、采访自述或传播量推算废片率和 ROI。

## 分维检索与判定

### general

中文检索：`万相 图生视频 提示词 遮挡 运镜 失败 首帧 阿里云 教程`、`即梦 可灵 多主体 一致性 动作 失败案例 分镜 提示词 官方`。
海外检索：`image to video failure breakdown unwanted cuts locked camera blurry input Runway prompting guide`、`Adobe Premiere optical flow artifacts cuts speed interpolation footage limitations`。

- 晋升　J01
- 待核验　J04、J06
- 淘汰　C12、C13、J02、J03、J05、J07
- 证据边界　源片帧率、输出参数和可比较的横摇样片仍缺；不发布普遍失真率。

### platforms

中文检索：`抖音 开放平台 视频 挂载 被拒 短视频 自主挂载 申诉`、`哔哩哔哩 创作中心 转载 自制 选错 退回 充电 规则`。
海外检索：`YouTube Shorts related video unlisted advanced features Shorts thumbnail mobile help`、`TikTok For You ineligible posts check analytics appeal official`。

- 晋升　F01
- 待核验　F03
- 淘汰　C01、C02、C03、C04、C07、C09、C10、C11、F02、F04
- 证据边界　没有具体账号的解绑通知与功能状态；锚点规则不足以解释流量变化。

### types

中文检索：`阿里云 数字人 播报 SSML 停顿 字幕 发音 错位 口播 限制`、`中国新闻网 AI漫剧 抽卡师 盲盒 镜头 生产瓶颈 废片 返工`。
海外检索：`Adobe Character Animator automatic lip sync transcript audio poor results multiple characters`、`AI micro drama vertical series retention drop off failure interview production bottlenecks faceless shorts`。

- 晋升　T01、T02、T03
- 待核验　T04
- 淘汰　C01、C02、C04、C05、C06、T05
- 证据边界　现场试做支持一个具体镜头的改写，团队可用率仍缺连续逐镜日志。

### pipeline

中文检索：`阿里云 视频全流程方案 AI视频 创作 海外发行 智能拆条 字幕 翻译 失败 计费`、`可灵 4.5 即梦 积分 视频制作成本 失败 扣费 积分 过期 官方`。
海外检索：`PixVerse V7 official video pricing credits failed generation credit burn production workflow retry`、`Adobe Media Encoder watch folders multiple outputs missing assets automated encoding limitations short video`。

- 晋升　P01、P02、P03
- 待核验　P04
- 淘汰　C01、C02、C03、C04、C05、C06、C07、C08、C09、C10、C11、C12、C13、C14、P05
- 证据边界　取得两种可核算的成本边界。即梦接入传闻、整条出海发行能力与真实客户账单尚缺一手凭据。

### growth

中文检索：`抖音精选联盟 佣金 退款 结算 运费 创作者 佣金 官方`、`微短剧 培训 亏损 投流 ROI 失败 复盘 致富课 成本 到账`。
海外检索：`YouTube Shorts demonetization appeal scheduled suspension earnings withheld ROI creator help`、`TikTok Creator Rewards qualified views disqualified revenue deducted appeal promoting paid views ROI`。

- 晋升　G01、G02
- 待核验　G04、G06
- 淘汰　C01、C03、C05、G03、G05
- 证据边界　有充电协议和一次培训调查；投流亏损率、承诺接单收益及取消获利后的实际回款仍缺同项目明细。

### compliance

中文检索：`网信办 AI二创 经典影视 魔改 违规 微短剧 下架 版权 广电总局 案例`、`互联网广告管理办法 短视频 体验分享 附加购物链接 广告 市场监管总局 案例`。
海外检索：`YouTube privacy complaint AI likeness realistic synthetic voice face removal parody official`、`TikTok synthetic media impersonation youth private figures AI label official policy`。

- 晋升　H01、H02
- 待核验　—
- 淘汰　C01、C02、C03、C08、H03、H04、H05、H06、H07
- 证据边界　国内有具名执法机关的个案，海外有平台争议流程；未取得可核的申诉成功率或统一处罚幅度。

二次追源使用了 `AI漫剧 抽卡师 盲盒 找镜头的人 12月16日`、`site:cctv.com AI短剧 致富课 接单 退款 12月 2026`、`AI视频精品化创作出海全流程方案 site:aliyun.com`、`PixVerse V7 December 2026 reference video official API changelog`、`site:support.google.com/youtube privacy complaint blur person private video 48 hours audio synthetic likeness`，以及鹤壁市场监管局探店案例、Kling 3.0 面部绑定的中英文出处。查询词中的日期、期限和产品说法仅为检索线索。

## 逐条去向

### 爬虫原始线索

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| C01 | 境内 | [AI二创持续走红 版权风险与商业化难题待解](https://www.sohu.com/a/1115246771_362225) | **淘汰**。转载正文不可读。百万播放缺权利人授权、平台结算与成本记录，不能证明盈利。 |
| C02 | 境内 | [AI绘苏州·智遇江南丨微短剧智能审核，让文旅创作合规又出新](https://www.sohu.com/a/1115232596_121106832) | **淘汰**。转载正文不可读；未取得系统责任范围、样本与漏审记录。 |
| C03 | 境内 | [B站反诈失守被官方约谈绝非偶然？是商业化焦虑下的必然！](https://www.sohu.com/a/1115219046_613239) | **淘汰**。评论原页不可读，商业化焦虑导致约谈的因果推测无监管材料支持。 |
| C04 | 境内 | [“学AI短剧”低门槛高收益？如此“致富课”靠谱吗](https://www.dzwww.com/news/yw/202612/t20261216_18391345.htm) | **淘汰**。原页不可读。沿题追到中国之声调查，另列 G02；不把转载当独立印证。 |
| C05 | 境内 | [对话｜当AI短剧以天计，这部动画电影为何做了19个月？](https://news.qq.com/rain/a/20261215A0BAL400) | **淘汰**。原访谈不可读，电影总周期不能推导单条竖屏短剧工时。 |
| C06 | 境内 | [AI漫剧“抽卡师”：在“盲盒”里找镜头的人](https://www.chinanews.com/cj/2026/12-16/10749420.shtml) | **淘汰**。该报道原页不可读。另查到杭州日报独立现场试做 T01，不能互证同一团队。 |
| C07 | 境内 | [字节即梦AI接入快手可灵4.5 视频生成竞合再添新案例](https://www.msn.cn/zh-cn/news/other/%E5%AD%97%E8%8A%82%E5%8D%B3%E6%A2%A6ai%E6%8E%A5%E5%85%A5%E5%BF%AB%E6%89%8B%E5%8F%AF%E7%81%B545-%E8%A7%86%E9%A2%91%E7%94%9F%E6%88%90%E7%AB%9E%E5%90%88%E5%86%8D%E6%B7%BB%E6%96%B0%E6%A1%88%E4%BE%8B/ar-AA2jA4UH) | **淘汰**。聚合页不可读，缺双方对即梦入口、地区、计价及替代关系的确认。 |
| C08 | 境内 | [宙包AI获批国家级大模型备案，泉州第三家，福建省第十九家](https://hainan.ifeng.com/c/8ys7gTFRhpR) | **淘汰**。转载不可读；服务备案标题也不能证明具体短剧享有发行许可。 |
| C09 | 境内 | [视频大模型价格战开打，对手模型都被搬上了货架](https://www.sohu.com/a/1115235856_122496371) | **淘汰**。转载不可读，缺相同分辨率、输入时长及账户规则下的费表。 |
| C10 | 境内 | [阿里云上线AI视频全流程方案 覆盖创作到海外发行](https://www.sohu.com/a/1115263271_362225) | **淘汰**。聚合原页不可读。跟查只定位到阿里云单项能力，缺整条发行路径。 |
| C11 | 境内 | [阿里云推出AI视频全流程方案，助力创作与全球发行](https://www.sohu.com/a/1115272625_121885030) | **淘汰**。与 C10 同一方案的重复报道，原页也不可读。 |
| C12 | 海外 | [Aurora Mobile’s Modellix.ai Brings Decision Models to AI Workflows](https://www.manilatimes.net/2026/12/15/tmt-newswire/globenewswire/aurora-mobiles-modellixai-brings-decision-models-to-ai-workflows/2490425) | **淘汰**。新闻稿原页不可读，题目为通用决策模型，无短片制作样本。 |
| C13 | 海外 | [From Prompt to Production: How AI Image and Video Generation MCP Streamlines Creative Workflows](https://www.analyticsinsight.net/artificial-intelligence/from-prompt-to-production-how-ai-image-and-video-generation-mcp-streamlines-creative-workflows) | **淘汰**。原页不可读，没有可复核的分镜、任务记录或具体失败环节。 |
| C14 | 海外 | [PixVerse Unveils V7: Frontier AI Video Model With Greater Speed, Precision, and Lower Cost](https://www.bastillepost.com/global/article/6457314-pixverse-unveils-v7-frontier-ai-video-model-with-greater-speed-precision-and-lower-cost-2) | **淘汰**。新闻稿原页不可读。追到厂商 API 表 P01，仅采计费口径，不采横向降本结论。 |

### general 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| J01 | 海外 | [慢放动作镜头时，按运动和边缘选择补帧方式](https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html) | [晋升](./general-premiere-retime.md)。选一小段按目标速度导出，检查轮廓后再决定是否用光流。 |
| J02 | 海外 | [Runway 静止车辆的尘土和运动模糊](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | **淘汰**。11-12 原子稿与手册已记同一官方对照样例。 |
| J03 | 境内 | [万相首尾帧输入](https://help.aliyun.cn/zh/model-studio/image-to-video-first-and-last-frames-guide) | **淘汰**。查到的是指定接口的两帧输入，没有新证据说明参考图能保证道具在中段不变。 |
| J04 | 境内 | [即梦短剧首镜排查表](https://developer.cloud.tencent.com/article/2755986?from=15425&frompage=seopage) | **待核验**。社区作者模板；缺同一素材、模型版本与仅改一项的前后成片。 |
| J05 | 境内 | [可灵动作控制指南](https://docs.qingque.cn/d/home/eZQAl5y8xNSkr0iYUS8-bpGvP?identityId=1oEFzU43FYK) | **淘汰**。正文可读，朝向须跟参考视频一致、面部主体不含服化道等边界与 12-10 可灵面部绑定原子重复。 |
| J06 | 海外 | [Premiere 加速横摇卡顿](https://community.adobe.com/t5/premiere-pro-discussions/how-do-i-stop-this-stutter-on-a-sped-up-pan-shot/td-p/10361572) | **待核验**。个案缺本项目可比的源帧率、速度和输出样片，不能锁定原因。 |
| J07 | 境内 | [商品图生视频单条低清试片](https://help.aliyun.com/zh/qwenwork/cn-ecommerce-core-image-to-video) | **淘汰**。先小样再提高分辨率的动作已在手册；入口显示的积分不证明不同产品线通价。 |

### platforms 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| F01 | 境内 | [抖音小程序锚点要写出点开后能做什么](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/operation/platform-capabilities/video/mount-usage-spec) | [晋升](./platforms-douyin-anchor-copy.md)。把“查看详情”换成实际服务名称，点开检查是否直达。 |
| F02 | 海外 | [YouTube Shorts 关联视频](https://support.google.com/youtube/answer/14075157?hl=en-26) | **淘汰**。12-01 已收录；此次带语言参数的入口也未读到新增条款。 |
| F03 | 境内 | [抖音小程序自主挂载](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/flow-entrance/douyin/video/self-mount/) | **待核验**。官方说明可定位功能；缺拟分析账号的权限状态与拒挂通知，无法归因一次挂载失败。 |
| F04 | 海外 | [TikTok 帖子推荐资格与申诉](https://support.tiktok.com/en/safety-hc/account-and-user-safety/content-violations-and-bans?invalid_lang=de) | **淘汰**。本次帮助页未返回可读正文，未据搜索摘要新增规则。 |

### types 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| T01 | 境内 | [漫剧里道具揭示失焦时，把剧情句改写成可剪的景别](https://hzdaily.hangzhou.com.cn/hzrb/2026/07/28/article_detail_1_20260728A022.html) | [晋升](./types-drama-prop-reveal.md)。给取物戏标出必须看清的瞬间，再决定在哪里切特写。 |
| T02 | 境内 | [阿里云数字人连续做手势时，先决定后一个动作能否打断前一个](https://help.aliyun.com/zh/avatar/avatar/developer-reference/use-ssml) | [晋升](./types-avatar-action-interrupt.md)。口播手势相邻时验动作是否被打断或跳过。 |
| T03 | 海外 | [动画口播补录一个动作时，只启用要重录的表演](https://www.adobe.com/learn/adobe-character-animator/web/recording-editing-performances) | [晋升](./types-character-animator-retake.md)。先锁定已满意的行为，只重录需要修正的动作。 |
| T04 | 海外 | [Character Animator 转录口型报错](https://community.adobe.com/questions-571/transcript-based-lip-sync-error-message-252653) | **待核验**。论坛个案缺可比较的工程、音轨和当前版本复测。 |
| T05 | 境内 | [数字人口播的通用语音合成 FAQ](https://help.aliyun.com/zh/isi/support/faq-about-speech-synthesis) | **淘汰**。通用合成的发音问题与 12-02 已有题目重叠，不能外推到角色动作。 |

### pipeline 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| P01 | 海外 | [PixVerse V7 先合计参考视频秒数，再向上取整一次](https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0) | [晋升](./pipeline-pixverse-v7-billable-input.md)。预算把参考视频计入秒数，多段合计后只取整一次。 |
| P02 | 境内 | [IMS 提取字幕为空时，先检查字幕区域再决定是否重跑](https://www.alibabacloud.com/help/zh/ims/support/faq-about-video-translation-and-subtitle) | [晋升](./pipeline-ims-caption-roi.md)。先用短样确认字幕区域，空结果也要记入成本。 |
| P03 | 海外 | [用监视文件夹从同一母版批量交付不同编码版本](https://helpx.adobe.com/media-encoder/desktop/encoding-and-exporting/encode-export-video-audio.html) | [晋升](./pipeline-ame-watch-folder.md)。锁定母版后再投入监视文件夹，按输出逐项验收。 |
| P04 | 境内 | [AI 视频精品化创作出海全流程](https://finance.eastmoney.com/a/202612153955872116.html) | **待核验**。新闻转述未补齐阿里云方案清单、发行渠道条件和真实成片回执。 |
| P05 | 海外 | [PixVerse V7 发布页](https://app.pixverse.ai/guide/pixverse-v7) | **淘汰**。此页不可读。官网 API 费表足以核定 P01，发布稿和榜单不能核定制作 ROI。 |

### growth 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| G01 | 境内 | [B 站充电收入分开记用户支持、贝壳奖励和实际提现](https://www.bilibili.com/blackboard/charge-privacy.html) | [晋升](./growth-bilibili-charge-cash.md)。分别记贝壳与实际到账，按提现结果核现金回本。 |
| G02 | 境内 | [评估短剧接单培训前，把可验证订单与学费、工具费分开](https://news.cctv.com/2026/12/11/ARTI6ad58o40eEZYUlzbUpiE261211.shtml) | [晋升](./growth-training-promised-orders.md)。预估回本时，只认能追到委托、验收和付款的订单。 |
| G03 | 境内 | [抖音精选联盟技术服务费调整](https://school.jinritemai.com/doudian/web/articlev0/aJkY84jEGbWa) | **淘汰**。学习中心页面无可读条款。缺生效费率、适用订单和退款后结算明细。 |
| G04 | 境内 | [短剧高投流占比](https://m.bjnews.com.cn/detail/1762482502168394.html) | **待核验**。采访有经营压力描述，缺同一剧的消耗、退款、分账和实际回款，无法核实单剧 ROI。 |
| G05 | 海外 | [YouTube 停止获利申诉](https://support.google.com/youtube/answer/9564590?hl=en-386) | **淘汰**。12-08 已记频道申诉证据。原文流程不证明某类 AI 频道的通过率。 |
| G06 | 海外 | [TikTok 失去奖励资格后收入未恢复](https://www.reddit.com/r/Tiktokhelp/comments/1my5rtx) | **待核验**。缺官方裁决、同笔奖励台账和结算日期，个帖不足以定义普遍扣款规则。 |

### compliance 补搜

| 编号 | 地区 | 线索／来源 | 去向及理由 |
| --- | --- | --- | --- |
| H01 | 境内 | [受托体验带货附购买链接时，发布前显著标明“广告”](https://zzsfj.zhengzhou.gov.cn/u/cms/sfj/202512/171721543pp1.pdf) | [晋升](./compliance-douyin-commissioned-review.md)。受托推广的体验视频附购买方式时，预览成片上显著的“广告”字样。 |
| H02 | 海外 | [YouTube 肖像主张进入争议后，按人物和 30 天答复期跟踪](https://support.google.com/youtube/answer/17134332?hl=en) | [晋升](./compliance-youtube-likeness-dispute.md)。收到肖像主张后逐人核材料，跟踪争议结果及答复期限。 |
| H03 | 境内 | [广电总局 AI 魔改治理案例](https://www.nrta.gov.cn/col/col114/art/2026/art_ffde1ff68d7d48038fd4838b3b7baba5.html) | **淘汰**。12-10 已收录机构整改与误导青少年的 AI 魔改处置。 |
| H04 | 境内 | [市场监管总局广告可识别性指南](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/ggjgs/art/2024/art_89824524f2804c5594e95408fbdf8602.html) | **淘汰**。指南本身见 12-04，本日作为 H01 的法规依据，未单独立卡。 |
| H05 | 海外 | [YouTube 合成人物隐私投诉](https://support.google.com/youtube/answer/2801895?hl=en) | **淘汰**。既有肖像主张稿已区分隐私投诉。本次增量在 H02 的争议答复流程。 |
| H06 | 海外 | [TikTok 合成内容标识](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content?trk=public_post_comment-text) | **淘汰**。原页无法读取；存档副本未作为采集日规则。 |
| H07 | 境内 | [烟台探店合规指引](https://scjgj.yantai.gov.cn/col/col30851/art/2026/art_b30680317cee45a7b7a1d8cf95f573f2.html) | **淘汰**。未读到指引原文，缺适用范围及当地指引与全国指南的差异。 |

[日摘要](./DIGEST.md) · [当日目录](./README.md)
