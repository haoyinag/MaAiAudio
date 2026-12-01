# 2026-12-01 六维扫描账本

采集日期为 Asia/Shanghai 的 2026-12-01。先检查爬虫覆盖，再以中英文补扫制作技巧、分镜到剪辑交付、拒审和失败样本、积分与投流结算、变现及合规；随后打开晋升条目的原始文档，并按来源、术语和相邻主题在全库历史摘要、原子稿及 PLAYBOOK 去重。11-27 与 11-30 的摘要均有六维晋升，今日没有连续两次采集缺席的维度。

爬虫覆盖为 `0 / 0 / 1 / 0 / 1 / 0`（依下表维度顺序），地区为国内 0／海外 1。Google News RSS 的 robots 拒绝记录未绕过。VerSe 一条同时计入类型与增长。表内为从搜索结果与爬虫筛出的候选，搜索命中总数不计；共 50 个维度归档，去重后 49 个 URL，国内 32／海外 17（约 65:35），按发布者或所述产品市场归类。

| 维度 | 爬虫 | 补扫入账 | 总候选 | 晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 0 | 9 | 9 | 1 | 2 | 6 |
| platforms | 0 | 8 | 8 | 1 | 2 | 5 |
| types | 1 | 7 | 8 | 1 | 4 | 3 |
| pipeline | 0 | 8 | 8 | 1 | 3 | 4 |
| growth | 1 | 8 | 9 | 2 | 3 | 4 |
| compliance | 0 | 8 | 8 | 1 | 2 | 5 |

## general

检索词

- `AI 视频生成 运镜 失败 运动模糊 可灵 万相 官方`
- `AI image to video motion artifacts troubleshooting Runway guide`
- `site:help.aliyun.com 视频生成 万相 视频延展 最后一帧 失败`
- `site:klingai.com motion control camera video guide limitations`
- `阿里云 2.2 API 宽高比 首帧 尾帧`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 中 | [万相 2.2 首尾帧成片在剪辑端验收画幅](https://help.aliyun.com/zh/model-studio/legacy-image-to-video-by-first-and-last-frame-api-reference) | 晋升 | [原子稿](./general-wan-keyframe-export-ratio.md) |
| 中 | [万相 3 提示词](https://help.aliyun.com/zh/model-studio/wan3-video-generation-prompt-guide) | 淘汰 | 既有结构化提示、显式空约束及高频运动条目覆盖相关做法 |
| 中 | [万相 3 生成指南](https://help.aliyun.com/zh/model-studio/wan3-video-generation-guide) | 淘汰 | 既有万相 3 分镜路由已覆盖，不能拿来证明 2.2 行为 |
| 中 | [万相 2.7 图生视频](https://help.aliyun.com/zh/model-studio/image-to-video-general-api-reference) | 淘汰 | 已有 2.7 素材与输入模式迁移条目 |
| 中 | [万相通用视频编辑](https://help.aliyun.com/zh/model-studio/wan-vace-guide) | 淘汰 | 局部掩码修复与 11-30 重复 |
| 外 | [Runway 图生视频提示](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide) | 淘汰 | 运动描述和已知初始画面约束与既有手册重叠 |
| 外 | [Runway Gen-4 提示](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide) | 淘汰 | 已有从最小运动描述迭代 |
| 外 | [伪影现场指南](https://aifilmchallenge.com/resources/guides/artifact-field-guide) | 待核验 | 缺同分镜、模型版本、输入和多次出样的失败对照 |
| 中 | [可灵百炼接口参考](https://help.aliyun.com/zh/model-studio/kling-video-generation-api-reference/) | 待核验 | 缺同镜头的多关键帧出样，以及失败后可复验的画幅或动作记录 |

缺口：伪影线索缺可复现对照，无法给废片率或跨模型画幅规律。

## platforms

检索词

- `抖音 B站 快手 短视频 投稿 驳回 限流 原因 官方`
- `YouTube Shorts upload restrictions related video advanced features TikTok ineligible recommendation appeal`
- `site:open.kuaishou.com 短视频 挂载 审核 下架 申诉`
- `site:support.google.com/youtube add related video Shorts advanced feature`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 外 | [YouTube Shorts 的下一集入口先验频道权限和可见性](https://support.google.com/youtube/answer/14075157?hl=en) | 晋升 | [原子稿](./platforms-youtube-shorts-related-video.md) |
| 中 | [快手短视频挂载代管理](https://open.kuaishou.com/docs/saas/develop/api/authMiniapp/traffic/plc) | 待核验 | 2023 文档虽有审核和开通字段，缺现行后台权限及代管账号验证 |
| 中 | [抖音短视频挂载常见问题](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/flow-entrance/douyin/video/faq) | 淘汰 | 同 11-27 挂载审核及故障分流 |
| 中 | [抖音开放平台发布规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/useclue) | 淘汰 | 通用发布规范，缺 AI 短视频独立拒审样本 |
| 中 | [抖音信息流拒绝原因](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/flow-entrance/toutiao/recommend/information-flow-audit-complaints-resolve-common-reason-for-rejection) | 淘汰 | 头条推荐入口，不能解释抖音视频端内分发 |
| 中 | [抖音规则中心](https://www.douyin.com/rule/policy) | 淘汰 | 入口页，缺可定位的新规则 |
| 外 | [YouTube Shorts 原创内容公告](https://support.google.com/youtube/thread/470890423?hl=en&msgid=473692699) | 淘汰 | 已有 Shorts 原创与内容分发条目 |
| 外 | [TikTok 推荐不合格申诉二手指南](https://www.post2all.com/blog/tiktok-not-eligible-for-you) | 待核验 | 缺 TikTok 当前规则正文与同账号通知，不能由低播放推断限流 |

缺口：国内挂载的近期验证不足；海外推荐申诉缺当前规则与账号样本。

## types

检索词

- `AI漫剧 数字人 短剧 制作 失败案例 瓶颈 官方 腾讯 阿里`
- `AI avatar product demo failure scene camera gestures HeyGen Synthesia help`
- `site:cloud.tencent.com 数字人 视频 口播 制作 限制 商品 画布`
- `site:help.aliyun.com 数字人 视频 配音 字幕 口播 漫剧 分镜`
- `VerSe Innovation’s Next Act Umang Bedi Outlook Business microdramas`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 中 | [数字人口播用独立字幕轨保留竖屏剪辑余地](https://help.aliyun.com/zh/ims/user-guide/creating-a-digital-human-video-synthesis-task) | 晋升 | [原子稿](./types-ims-avatar-editable-caption-track.md) |
| 外 | [VerSe 印度微短剧访谈（爬虫）](https://www.outlookbusiness.com/corporate/verse-innovations-next-act-ai-tools-microdramas-and-a-path-to-profitability-2) | 待核验 | 原页首次访问失败，按原题复搜后已读；缺成片样本、集数和同品质对照制作记录 |
| 中 | [羊城晚报 AI 短剧成本报道](https://ep.ycwb.com/epaper/ycwb/resfile/2026-03-14/A07/ycwb20260314A07.pdf#page=1) | 待核验 | 缺带返工和完整人工成本的项目明细；网传口径不可外推 |
| 中 | [阿里云数字人视频 FAQ](https://help.aliyun.com/zh/avatar/avatar-application/support/digital-people-video-creation-faq) | 淘汰 | 一般性创作 FAQ，未提取有独立证据的增量 |
| 中 | [阿里云数字人定制流程](https://help.aliyun.com/zh/ims/user-guide/lingjing-avatar-selection-and-customization) | 淘汰 | 形象试录与 11-30 背景策略重叠 |
| 中 | [腾讯云播报数智人](https://cloud.tencent.com/document/product/1240/102025) | 待核验 | 缺口播插镜与字幕成片和对照失败样例 |
| 外 | [HeyGen 数字孪生错误码](https://help.heygen.com/en/articles/9824740-digital-twin-creation-error-codes) | 待核验 | 已核官方错误分类；缺与既有形象采集清单对比后的工单或样片以确定实践增量 |
| 外 | [HeyGen 手势提示](https://help.heygen.com/en/articles/12805098-fine-tune-avatar-gestures-and-movements-with-custom-motion-prompts-avatar-iv-v) | 淘汰 | 已有口播动作与镜头状态分工；当前优先保留字幕交接增量 |

缺口：AI 漫剧与无脸解说缺可追溯的成片及返工记录。

## pipeline

检索词

- `火山引擎 阿里云 视频生成 制作 管线 下载 过期 失败 扣费 积分`
- `AI video generation workflow bottleneck expired output URL failure credit burn Runway Veo API`
- `site:help.aliyun.com 视频生成 任务 查询 24小时 结果 URL 视频 水印 下载`
- `site:cloud.tencent.com 混元生视频 计费 失败 积分 任务`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 中 | [混元视频把接口失败与成片报废分开对账](https://cloud.tencent.com/document/product/1616/118994) | 晋升 | [原子稿](./pipeline-hunyuan-billing-failure-vs-discard.md) |
| 中 | [阿里云电商成片排障](https://help.aliyun.com/zh/aidge/frequently-asked-questions-and-troubleshooting-video-generate) | 淘汰 | 11-30 异步任务恢复已收录 |
| 中 | [混元计费 FAQ](https://cloud.tencent.com/document/faq/1616/106108) | 淘汰 | 与晋升的混元计费原文合并 |
| 中 | [腾讯云 Vidu 图生视频提交](https://cloud.tencent.com/document/product/1616/130530) | 待核验 | 缺该入口真实账单及终止／过期任务的实际恢复样本 |
| 中 | [万相数字人对口型 API](https://help.aliyun.com/zh/model-studio/wan-s2v-api) | 淘汰 | 已有口型分轨，未提取独立的失败成本证据 |
| 外 | [Runway Workflow 运行指南](https://docs.dev.runwayml.com/workflows/running/) | 淘汰 | 既有版本端点固化与积分对账覆盖 |
| 外 | [Runway Veo API 成本](https://dev.runwayml.com/learn/veo-3-1-api) | 待核验 | 缺实账、废片分母与交付秒数 |
| 外 | [自动化商品片流程社区帖](https://www.reddit.com/r/n8n/comments/1sor9ik/n8n_workflow_product_photo_ai_marketing_video/) | 待核验 | 缺任务记录、退款情况和样片验收日志 |

缺口：缺跨供应商统一口径的积分、失败耗时与交付秒数；未推导废片率。

## growth

检索词

- `快手 抖音 短剧 变现 投流 ROI 退款 结算 巨量引擎 官方`
- `Shorts demonetization revenue ROI TikTok creator rewards disqualified video appeals YouTube`
- `site:developer.open-douyin.com 短剧 播放器 流量 费用 退款 分账`
- `site:support.tiktok.com creator rewards disqualified deducted rewards appeal`
- `VerSe Innovation’s Next Act Umang Bedi Outlook Business microdramas`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 中 | [抖音短剧小程序把媒资账单并入投流复盘](https://developer.open-douyin.com/docs/resource/zh-CN/developer/tools/cloud/charge/short-drama-billing) | 晋升 | [原子稿](./growth-douyin-short-drama-delivery-cost.md) |
| 中 | [抖音小程序用分账前后退款核对实收](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/business-monetization/guaranteed-payment/fund-settlement/paymentt) | 晋升 | [原子稿](./growth-douyin-split-refund-reconciliation.md) |
| 外 | [VerSe 访谈（与 types 共享）](https://www.outlookbusiness.com/corporate/verse-innovations-next-act-ai-tools-microdramas-and-a-path-to-profitability-2) | 待核验 | 受访者的单集数×集数推不出其整季数字；缺成本范围、质量、留存及订阅退款实账 |
| 中 | [抖音行业解决方案](https://partner.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/solutions/vertical/micro-drama) | 淘汰 | 推广任务接单与增长已在 11-03 分流 |
| 中 | [抖音启航活动](https://developer.open-douyin.com/forum/bulletin/post/6718afc2856c04026be5cb3e) | 淘汰 | 旧限时活动不能作为当前常态分账 |
| 中 | [短剧公司交易所问询回复](https://static.cninfo.com.cn/finalpage/2026-06-30/1225397242.PDF#page=9) | 淘汰 | 充值流水／投放成本口径与 11-27 的 ROI 分母结论重叠 |
| 外 | [YouTube Shorts 变现帮助](https://support.google.com/youtube/answer/12504220?iframe=yes) | 淘汰 | 已有合格观看、音乐许可池与无效流量扣回条目 |
| 外 | [TikTok Rewards 审核申诉二手解读](https://socialappfix.com/tiktok/creator-rewards-not-eligible/) | 待核验 | 缺当前地区官方资格／扣回原文与视频判定或申诉结果 |
| 中 | [快手小程序短剧方案](https://open.kuaishou.com/docs/new_industry_solution/vertical_industry_solution/shortplay_solution) | 待核验 | 缺当前流量主账单、解锁分账及剧集级投流 ROI |

缺口：缺可对账的海外短剧订阅留存、扣回和净回报样本。

## compliance

检索词

- `AI短视频 虚假 广告 处罚 案例 市场监管 短视频 生成`
- `AI short video deceptive endorsements synthetic testimonials FTC enforcement disclosure`
- `site:samr.gov.cn AI 短视频 数字人 典型案例 广告`
- `site:ftc.gov fake reviews ai generated testimonials rule business guidance`

| 地区 | 候选 | 状态 | 处置依据或缺失证据 |
| --- | --- | --- | --- |
| 外 | [面向美国的数字人带货先核真实使用体验](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) | 晋升 | [原子稿](./compliance-ftc-avatar-testimonial-evidence.md) |
| 中 | [重庆 AI 虚假广告监管原文](https://www.samr.gov.cn/ggjgs/sjdt/gzdt/art/2026/art_b7e3389885694f2cb66f5bd1ab6764ae.html) | 淘汰 | 11-30 虚构排队热销边界已入库 |
| 中 | [北京主持人仿冒普通食品案](https://www.samr.gov.cn/xw/df/art/2025/art_021c832229aa4e07a8cf55cd3df8fdfb.html) | 淘汰 | 已有肖像拟声授权与健康宣称门禁 |
| 中 | [上海虚拟专家切片](https://www.samr.gov.cn/zt/pgt/art/2025/art_5f68da5a2eef4ed3bd9ff9b68ace8930.html) | 淘汰 | 假专家、健康功效与既有数字人带货及健康资质边界重叠 |
| 中 | [市监总局互联网违法广告案例](https://www.samr.gov.cn/xw/zj/art/2025/art_e6588f2b63064945869a86187b361c55.html) | 淘汰 | 北京案重复；虚构传承人原理与健康品虚假人设重叠 |
| 中 | [数字人体验式宣传媒体调查](https://cbgc.scol.com.cn/news/8168715) | 待核验 | 缺直接处罚文书及可验证的具体投放样片 |
| 外 | [FTC 假评论规则新闻稿](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials) | 淘汰 | 同一规则，合并至直接解释库存数字人的 FTC 问答 |
| 外 | [FTC 背书典型性 CFR](https://www.govinfo.gov/content/pkg/CFR-2026-title16-vol1/pdf/CFR-2026-title16-vol1-chapI-subchapB.pdf#page=44) | 待核验 | 需独立核对条文适用条件及 AI 证言的具体样片，再评是否另立典型结果条目 |

缺口：国内处罚线索多与既有门禁重合，新媒体调查仍缺处罚原文。
