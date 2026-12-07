# 2026-12-07 六维扫描账本

采集日期按 Asia/Shanghai。先扫描六维的技巧、端到端工作流、制作失败与成本边界、增长变现，再打开拟采用的来源并与全库 digest、原子及 PLAYBOOK 按来源与主题去重。12-03 与 12-04 六维均有晋升，本轮优先补的是 crawler 的 general 与 growth 缺口。

爬虫记录 23 条不同链接，国内 20、海外 3。标签覆盖 general 3、platforms 11、types 9、pipeline 14、growth 0、compliance 9。多标签会重复计入维度。爬虫记录了 Google News RSS 的 robots 拒绝，直接网页搜索仍可用。补扫记入账本 31 条，补扫后的链接记录为国内 36、海外 18（约 67:33）。按来源所属市场归类，中文厂商的英文站仍算国内。这里只统计进入账本的链接，同事件的多篇报道可能共享证据，不能当作独立案例。

| 维度 | 爬虫标签数 | 补扫 | 合计 | 晋升线索 | 待核验 | 淘汰 | 普通原子 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 3 | 6 | 9 | 1 | 3 | 5 | 1 |
| platforms | 11 | 4 | 15 | 1 | 1 | 13 | 1 |
| types | 9 | 4 | 13 | 1 | 4 | 8 | 1 |
| pipeline | 14 | 5 | 19 | 3 | 1 | 15 | 2 |
| growth | 0 | 8 | 8 | 2 | 4 | 2 | 1 |
| compliance | 9 | 4 | 13 | 1 | 2 | 10 | 1 |

## general

- 网页检索 `即梦 可灵 万相 视频生成 运镜 失败 提示词 局限 官方`；`AI video generation motion failure breakdown prompting Kling Wan Runway limitations`。
- 爬虫线索见 C01、C05、C14，判定集中列在下表。
- 缺口：缺跨模型局部编辑与同镜重跑的废片率、积分损耗。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [6 Limitations of Current AI Video Generation Technology and Workarounds](https://kling.ai/blog/limitations-of-current-ai-video-generation-technology?tab=video-creation) | 国内 | 晋升 | 局部修改可能牵动无关画面。 [原子](./general-kling-local-edit.md) |
| [Image to Video Prompting Guide – Runway](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | 海外 | 淘汰 | 运动优先描述和尾帧续接已在既有分镜路由和状态链覆盖。 |
| [即梦视频生成失败怎么办？按提示词、参考图、时长与额度逐项排查](https://biegao.ai/jimeng-video-generation-failed-troubleshooting-steps/) | 国内 | 待核验 | 缺即梦原始错误码和单变量复跑记录。 |
| [通义万相提示词怎么写：万相 3.0 文生与图生视频写法 · iosur](https://iosur.com/zh/posts/wan-prompt-guide/) | 国内 | 淘汰 | 二手提示词概括，单变量打样与结构化提示已收录。 |
| [Autodesk's own AI film has a continuity error nobody could prompt away](https://www.creativebloq.com/3d/autodesks-own-ai-film-has-a-continuity-error-nobody-could-prompt-away) | 海外 | 待核验 | 缺原片连续镜头与制作记录，不能归因到具体工具。 |
| [Runway Gen 4.5 Motion Sketch – Image to Video: Beginners Guide - YouTube](https://www.youtube.com/watch?v=hZHy0f7Uy-s) | 海外 | 待核验 | 缺官方适用入口、版本与重跑对照。 |

## platforms

- 网页检索 `抖音 快手 B站 微短剧 投稿 驳回 限流 创作者 官方`；`YouTube Shorts TikTok creator upload rejection analytics demonetization official`。另查红果导航标签与 TikTok For You 资格申诉。
- 爬虫线索见 C01、C02、C03、C04、C06、C07、C12、C13、C20、C21、C23，判定集中列在下表。
- 缺口：缺红果平台公告、账号分层数据、审核工单与推荐实装证据。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [微短剧强监管落地，红果清理“重生”“甜宠”“穿越”等分类标签，大量同质化套路化劣质剧退场_京报网](https://news.bjd.com.cn/2026/12/06/12056336.shtml) | 国内 | 晋升 | 记者对比证实导航实装，关键词仍有结果。 [原子](./platforms-hongguo-search-surface.md) |
| [短视频创作者管理规范_小程序_抖音开放平台](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/operation/platform-capabilities/video/video-creator-promote-mount-mgmt-spec) | 国内 | 淘汰 | 与 11-27 抖音达人挂载规范重复。 |
| [TikTok 推荐资格与申诉](https://support.tiktok.com/en/safety-hc/account-and-user-safety/content-violations-and-bans?invalid_lang=de) | 海外 | 淘汰 | 原链接打开失败，本轮仅有搜索索引。 |
| [YouTube Shorts monetization policies - YouTube Help](https://support.google.com/youtube/answer/12504220?trk=article-ssr-frontend-pulse_little-text-block) | 海外 | 淘汰 | Shorts 原创与频道变现门槛已有条目。 |

## types

- 网页检索 `AI 漫剧 数字人 口播 解说 制作 失败 案例 官方`；`AI avatar faceless vertical microdrama production failure case official HeyGen`。
- 爬虫线索见 C01、C02、C03、C05、C07、C12、C13、C18、C21，判定集中列在下表。
- 缺口：缺数字人口播试产通过率与竖屏剧情弃看对照。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [Digital Twin Creation Error Codes ／ HeyGen Help Center](https://help.heygen.com/en/articles/9824740-digital-twin-creation-error-codes) | 海外 | 晋升 | 官方列出了三类授权录制故障。 [原子](./types-heygen-consent-preflight.md) |
| [AI is rewriting China’s filmmaking rulebook, but the script isn’t finished - CNA](https://www.channelnewsasia.com/east-asia/ai-microdrama-china-film-industry-actors-jobs-6229191) | 海外 | 待核验 | 采访提到竖屏掩盖空间漂移，缺同场横竖屏对照素材及弃看数据。 |
| [AI漫剧，下一站去何方](https://sc.people.com.cn/n2/2026/0924/c345167-41706759.html) | 国内 | 待核验 | 行业观察需补具体剧集与分集留存，才能形成类型操作规则。 |
| [从月入20万到集体停更，AI漫剧“赛博淘金热”怎么凉了？_短剧_澎湃新闻-The Paper](https://www.thepaper.cn/newsDetail_forward_34073275) | 国内 | 待核验 | 采访记录了停更与返工，缺作品级匿名账单、留存口径和可比样本。 |

## pipeline

- 网页检索 `火山引擎 阿里云 视频生成 工作流 积分 扣费 失败 异步`；`AI video end to end workflow generation credit burn errors retry Runway Google official`。另查《疍家风云》主创、可灵与累计镜头，以及 OiiOii 批产宣传。
- 爬虫线索见 C01、C04、C05、C06、C08、C09、C10、C11、C14、C15、C16、C17、C19、C22，判定集中列在下表。
- 缺口：缺可交付时长、各镜耗费及实际账单，长片总量无法外推。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [AI短剧月月出爆款，百分钟AI长片却磨了19个月 可灵押注的“慢生意”算得过来账吗？ ／ 每日经济新闻](https://m.nbd.com.cn/articles/2026-12-05/4669862.html) | 国内 | 晋升 | 主创采访说明部分剪辑衔接失败会退回分镜补镜。 [原子](./pipeline-danjia-layout-rework.md) |
| [对话 丨 跨越“抽卡玩具”之后：从《疍家风云》看AI如何切入工业电影？](https://kandian.sina.cn/article_1651428902_626ece2602001md8s.html) | 国内 | 晋升 | 同项目主创详述实拍预演、三维布局与补镜。 [原子](./pipeline-danjia-layout-rework.md) |
| [阿里云电商视频裂变](https://help.aliyun.com/zh/aidge/ecomvideorecreation) | 国内 | 晋升 | 厂商接口文档说明模式与字幕跳过边界。 [原子](./pipeline-aidge-reference-rebuild.md) |
| [turn3search0](https://www.volcengine.com/article/2686269) | 海外 | 淘汰 | 积分退款与 11-18、12-03 Runway 条目重叠。 |
| [Creating an AI Short Film (Full Workflow) ／ Runway - YouTube](https://www.youtube.com/watch?v=TM8hd2lnrEk) | 海外 | 待核验 | 缺可追溯的工序账单、各镜生成次数和可用片段数。 |

## growth

- 网页检索 `红果 快手 抖音 AI漫剧 分账 投流 ROI 回本 退款 官方`；`YouTube Shorts TikTok demonetization creator rewards ROI ad attribution pitfalls official`。另查巨量引擎短剧退款／实际支付／归因，以及 TikTok GMV Max organic orders／refunds。
- 爬虫线索见 本维无爬虫线索，判定集中列在下表。
- 缺口：缺国内平台最新合同、到账、退款及全成本同周期对账。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [About attribution for GMV Max ／ TikTok Seller Center](https://ads.tiktok.com/help/article/about-attribution-for-gmv-max?lang=en) | 海外 | 晋升 | 平台原文确认商品自然订单可归入活动。 [原子](./growth-tiktok-product-gmv-max.md) |
| [How to Evaluate Product GMV Max Performance ／ TikTok Ads Manager](https://ads.tiktok.com/resources/help/article/how-to-evaluate-the-performance-of-product-gmv-max?lang=en) | 海外 | 晋升 | 同机构评估页给出口径差异与促销干扰。 [原子](./growth-tiktok-product-gmv-max.md) |
| [YouTube Shorts monetization policies - YouTube Help](https://support.google.com/youtube/answer/12504220?no_head=1) | 海外 | 淘汰 | 音乐许可池与 2027 月收益资格已有 11-14、11-16 原子。 |
| [How engagement metrics are counted - YouTube Help](https://support.google.com/youtube/answer/2991785?hl=en) | 海外 | 待核验 | 公开观看与 TrueView 有官方定义，缺当前 Shorts 投放报表与自然收益口径的对应样本。 |
| [传媒专题会议／AI_新浪财经_新浪网](https://finance.sina.com.cn/roll/2026-03-12/doc-inhqtusm4722250.shtml) | 国内 | 待核验 | 会议转述缺红果现行合同、适用范围和结算模板。 |
| [AI短剧商业逻辑实测：爆款分账收益到底怎么算？_IT互联网_什么值得买](https://post.smzdm.com/p/a5rxqolk/) | 国内 | 待核验 | 回本比例缺抽样范围、成本分母、结算期和原始记录。 |
| [快手科技发布2025年第三季度未经审核财务业绩](https://ir.kuaishou.com/zh-hans/node/11091/pdf#page=2) | 国内 | 待核验 | 企业财报披露模式，缺创作者分账合同与到账流水。 |
| [◆上海市为22 个](https://www.cnsa.cn/module/download/down.jsp?colID=2019&i_ID=48047#page=2) | 国内 | 淘汰 | 历史转述的活动奖励无法当作当前收益口径。 |

## compliance

- 网页检索 `网信办 AI 短视频 标识 搬运 侵权 处罚 官方`；`AI shorts disclosure copyright enforcement content provenance official YouTube TikTok`。
- 爬虫线索见 C02、C03、C07、C08、C09、C10、C11、C12、C22，判定集中列在下表。
- 缺口：缺 YouTube 背景生成音乐的细颗粒场景解释，音乐订阅收益须另查。

| 补扫线索 | 地区 | 判定 | 理由／证据去向 |
| --- | --- | --- | --- |
| [Disclosing use of GenAI content - Computer - YouTube Help](https://support.google.com/youtube/answer/14328491?co=GENIE.Platform%3DDesktop&hl=en-424) | 海外 | 晋升 | 帮助中心明确音乐作为视频主体时的披露要求。 [原子](./compliance-youtube-ai-music-disclosure.md) |
| [中央网信办指导网站平台全面规范短视频内容标注工作_中央网络安全和信息化委员会办公室](https://www.cac.gov.cn/2026-03/21/c_1775746586601999.htm) | 国内 | 淘汰 | 与既有六类内容标注条目重叠。 |
| [中央网信办全面部署推进规范短视频内容标注工作_中央网络安全和信息化委员会办公室](https://www.cac.gov.cn/2026-05/12/c_1780328273038196.htm) | 国内 | 淘汰 | 六类标签机制已归档。 |
| [YouTube cracks down on AI-generated music](https://www.axios.com/2026/12/04/youtube-ai-music-artist-protections) | 海外 | 待核验 | AI 音乐订阅分成需平台官方条款、适用市场与生效日，不能外推 Shorts。 |

## 爬虫逐条归档

| 编号及原链 | 地区 | 爬虫维度 | 判定 | 理由 |
| --- | --- | --- | --- | --- |
| C01 [一天100集! OiiOii短剧工作室2.0，AI精品剧制作效率提升10倍](https://www.msn.cn/zh-cn/entertainment/movies/%E4%B8%80%E5%A4%A9100%E9%9B%86-oiioii%E7%9F%AD%E5%89%A7%E5%B7%A5%E4%BD%9C%E5%AE%A42-0-ai%E7%B2%BE%E5%93%81%E5%89%A7%E5%88%B6%E4%BD%9C%E6%95%88%E7%8E%87%E6%8F%90%E5%8D%8710%E5%80%8D/ar-AA2j1fij) | 国内 | general、platforms、types、pipeline | 淘汰 | 原链未能打开。百集与效率倍率另缺时间、人力、审核及可发布产出日志。 |
| C02 [“短剧进入大改名时代”！红果短剧，重大调整](https://finance.sina.com.cn/wm/2026-12-07/doc-inkchzes3390611.shtml) | 国内 | platforms、types、compliance | 淘汰 | 原链未能打开。相近导航变化另有现场观察，改名机制仍缺正式通知。 |
| C03 [红果短剧清理“重生”“穿越”等分类标签！低质内容为何禁而不绝？](https://www.thepaper.cn/newsDetail_forward_34641305) | 国内 | platforms、types、compliance | 淘汰 | 聚合稿部分转引北京日报，导航观察并入当天平台原子，改名传闻仍缺平台工单。 |
| C04 [AI动画长片《疍家风云》上线，制作团队：生成了10万个镜头，动画 ...](https://finance.sina.com.cn/wm/2026-12-07/doc-inkchzem3460773.shtml) | 国内 | platforms、pipeline | 淘汰 | 原链未能打开。另由主创采访核验工序，生成总数无法推出废片率。 |
| C05 [AI长片19个月磨一剑，慢生意能算得过来账吗？](https://www.sohu.com/a/1110834511_122094386) | 国内 | general、types、pipeline | 淘汰 | 原链未能打开。另由主创访谈核验工序，项目账单仍缺。 |
| C06 [AI长片做出来了，还需算清成本账](https://www.sohu.com/a/1111285237_122014422) | 国内 | platforms、pipeline | 淘汰 | 原链未能打开。另有同项目采访，缺总支出与回款。 |
| C07 [有传言称短剧平台每日审核配额降至500部，踩刹车背后，"铺量时代 ...](https://www.sohu.com/a/1110728129_121347613) | 国内 | platforms、types、compliance | 淘汰 | 原链未能打开。每日配额传言缺官方分账号口径和时间范围。 |
| C08 [生成式人工智能安全 需要我们共同维护](https://news.qq.com/rain/a/20261206A0EBVQ00) | 国内 | pipeline、compliance | 淘汰 | 原链未能打开。同题凤凰转载已查，为通用安全背景。 |
| C09 [超六成AI企业训练数据不合规，备案不是安全证明](https://www.sohu.com/a/1111092912_99978709) | 国内 | pipeline、compliance | 淘汰 | 原链未能打开。比例欠缺可核对样本与短视频业务边界。 |
| C10 [销售易完成生成式人工智能服务登记，企业数据安全再添国家级合规 ...](https://www.ithome.com/1/038/237.htm) | 国内 | pipeline、compliance | 淘汰 | 原链未能打开。销售 CRM 登记主题偏离短视频制作。 |
| C11 [公安部网安局：生成式人工智能安全，需要我们共同维护](https://tech.ifeng.com/c/8ydVe3XLbTo) | 国内 | pipeline、compliance | 淘汰 | 通用生成式安全提示，缺创作者短视频具体新增操作。 |
| C12 [红果AI短剧上线量锐减，UGC创作者和中腰部公司承压](https://eu.36kr.com/zh/p/4097605259625735) | 国内 | platforms、types、compliance | 待核验 | 行业采访可读，缺红果正式发布规则、分账号类型的送审分母和后台时间序列。 |
| C13 [AI短剧收紧风暴带出一场产业链的压力测试](https://news.qq.com/rain/a/20261205A0716G00) | 国内 | platforms、types | 淘汰 | 原链未能打开。缺审单样本和可核对的同期分母。 |
| C14 [AI长片的挑战与机遇：19个月磨一部《疍家风云》，慢生意能否逆袭？](https://www.sohu.com/a/1110826111_121814834) | 国内 | pipeline、general | 淘汰 | 原链未能打开。同片重新定位至直接主创访谈。 |
| C15 [一个动画电影剧组，如何用可灵AI找到「最恰当的镜头」](https://news.qq.com/rain/a/20261207A0AMSG00) | 国内 | pipeline | 淘汰 | 原链未能打开。同片另有可访问主创采访。 |
| C16 [可灵AI深度参与动画长片制作，《疍家风云》呈现专业创作与AI技术 ...](https://news.tom.com/202612/4683266556.html) | 国内 | pipeline | 淘汰 | 原链未能打开。同片制作方数据另有采访，勿重复计数。 |
| C17 [对话丨跨越“抽卡玩具”之后：从《疍家风云》看AI如何切入工业电影？](https://cj.sina.com.cn/articles/view/7567741913/1c31293d900101iee4) | 国内 | pipeline | 淘汰 | 原链未能打开。追回新浪看点可访问版本，证据已合入管线原子。 |
| C18 [小屏微短剧，应有大担当｜文汇·文化视点](https://www.sohu.com/a/1111217374_120244154) | 国内 | types | 淘汰 | 原链未能打开。未取得可验证的类型方法或失败样本。 |
| C19 [Telling a Duet’s Story With an AI Music Video Generator](https://www.gigwise.com/telling-a-duets-story-with-an-ai-music-video-generator) | 海外 | pipeline | 淘汰 | 原链未能打开。缺原视频及可复现对照。 |
| C20 [YouTube Music cuts payouts for fully AI-generated tracks, but keeps them on the platform](https://www.msn.com/en-us/news/other/youtube-music-cuts-payouts-for-fully-ai-generated-tracks-but-keeps-them-on-the-platform/ar-AA2j1fJC) | 海外 | platforms | 淘汰 | 原链未能打开。同题海外报道转入合规待核验，缺官方音乐收益条款。 |
| C21 [“全量人审”落地，AI短剧“跑量”时代要结束了？](https://finance.sina.com.cn/wm/2026-12-04/doc-inkayizp2510350.shtml) | 国内 | types、platforms | 淘汰 | 原链未能打开。全量人审范围与例外仍需平台原文或后台通知。 |
| C22 [刺猬星球做 AI TVC 广告，2026 全案外包、工作台自制与出海工作室选](https://cj.sina.com.cn/articles/view/2640293035/9d5facab00101yzud) | 国内 | pipeline、compliance | 淘汰 | 原链未能打开。缺供应商原案例、合同和验收记录。 |
| C23 [YouTube to Stop Subscription Royalties for Fully AI-Generated Music](https://english.dainikjagranmpcg.com/technology/-youtube-to-stop-subscription-royalties-for-fully-ai-generated-music/article-49201) | 海外 | platforms | 淘汰 | 原链未能打开。同题且缺平台原文，线索见合规补扫。 |
