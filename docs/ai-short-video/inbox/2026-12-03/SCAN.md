# 2026-12-03 六维扫描账本

采集日 2026-12-03（Asia/Shanghai）。爬虫 11 个独立链接，国内 8、海外 3；六维初始覆盖分别为 2、7、5、6、0、3。先按六维用中英词补扫技巧、从分镜到交付的流程、返工和扣费、拒审、失去变现与 ROI，再开原文核验并按 URL、产品、规则和案例在全库 Markdown（含历史摘要、原子稿及 PLAYBOOK）检索去重。爬虫 11 个原链接均未能经检索工具打开；治理说法以既有条目为准，音频能力另查厂商原文。

账本计入逐维筛过并保留处置结果的线索。跨维可以重复列出；总体按 URL 去重，共 47 条，国内 29、海外 18（约 62:38，按发布主体或适用市场归类，Seed 团队英文原文归国内）。12-01、12-02 六维均有晋升，今天优先补起始为零的增长线索。原文支持的能力与边界才晋升；待核验和淘汰项不作为事实引用。

| 维度 | 爬虫 | 补扫 | 合计 | 晋升 | 待核验 | 淘汰 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| general | 2 | 7 | 9 | 1 | 4 | 4 |
| platforms | 7 | 3 | 10 | 1 | 0 | 9 |
| types | 5 | 5 | 10 | 1 | 3 | 6 |
| pipeline | 6 | 6 | 12 | 2 | 3 | 7 |
| growth | 0 | 9 | 9 | 1 | 4 | 4 |
| compliance | 3 | 6 | 9 | 1 | 0 | 8 |

## general

- 中文与海外检索词：`AI短视频 分镜 参考图 构图 运镜 失败 官方 即梦 可灵 万相 提示词`、`AI video shot composition camera motion failures official Adobe Runway first last frame storyboard`、`site:help.aliyun.com 万相 视频 提示词 运动 参考 Vidu`、`site:help.runwayml.com video extend last frame retime`
- 证据缺口：缺固定素材、多次生成的反向率及废片分母。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [MSN：字节音频模型](https://www.msn.cn/zh-cn/news/other/ai%E9%9F%B3%E9%A2%91%E7%9A%84seedance%E6%97%B6%E5%88%BB-%E5%AD%97%E8%8A%82%E6%96%B0%E6%A8%A1%E5%9E%8B%E8%AE%A9%E8%A7%86%E9%A2%91%E8%A1%8C%E4%B8%9A%E8%A1%A5%E4%B8%8A-%E5%A3%B0%E9%9F%B3%E7%9F%AD%E6%9D%BF/ar-AA2iGGwZ) | 内 | 淘汰 | 转载不可访问；能力由 Seed 团队原文接替 |
| [Remio：十种视频工作流](https://www.remio.ai/post/ai-video-workflows-compared) | 外 | 淘汰 | 原链接不可访问；缺选型标准、返工和报价样本 |
| [图生视频用画面尺度变化验运动方向](https://help.aliyun.com/zh/model-studio/vidu-video-generation-prompt-guide) | 内 | 晋升 | [原子稿](./general-vidu-motion-direction.md) |
| [梦圆运镜词表](https://www.lmylab.com/guides/ai-video-prompt-guide) | 内 | 淘汰 | 聚合式提示词；Vidu 样本用百炼原文 |
| [腾讯云社区：复杂动作和分身](https://developer.cloud.tencent.com/article/2755986) | 内 | 待核验 | 缺即梦对应版本原始指南与相同素材复现 |
| [万相 3.0 提示词](https://help.aliyun.com/zh/model-studio/wan3-video-generation-prompt-guide) | 内 | 待核验 | 缺同镜头单镜与长镜失败对照 |
| [Runway 视频机制综述](https://runway.com/articles/how-ai-video-generation-works) | 外 | 淘汰 | 机制概览；没有同规格成本对照可迁移 |
| [短剧Lab 资产到分镜](https://doc.duanjulab.com/manual/storyboard/) | 内 | 待核验 | 缺分镜分配出错的工程样本与质检结果 |
| [Adobe 相机运动参考报道](https://www.tomsguide.com/ai/ai-image-video/adobe-firefly-adds-ai-video-features-most-generators-lack-heres-whats-rolling-out-today) | 外 | 待核验 | 缺当前 Firefly 原文与同一参考路径的失败对照 |

## platforms

- 中文与海外检索词：`抖音 快手 B站 视频 发布 审核 失败 重复作品 原创 官方 创作者`、`YouTube Shorts upload rejection claims one minute TikTok creator official unoriginal demonetization`、`site:creator.douyin.com 抖音 创作者 发布 审核 原创 视频`、`site:support.google.com/youtube Shorts copyright blocked one minute`
- 证据缺口：缺端内微短剧复审时间线、上新限额原文和星图对纯合成商品画面的判例。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [每经转载：过审后驳回](https://www.sohu.com/a/1109480012_115362) | 内 | 淘汰 | 原链接不可访问；个案待审核通知、入口及复审时间线 |
| [第一财经：专项治理与剧本自查](https://www.yicai.com/news/103465147.html) | 内 | 淘汰 | 原链接不可访问；专项部署与 12-02 重复 |
| [搜狐：AI 剧上传与网传上新限额](https://www.sohu.com/a/1109495292_121811879) | 内 | 淘汰 | 原链接不可访问；已有个人入口原子，限额缺平台原文 |
| [东南亚商品图带货与规模预测](https://www.sohu.com/a/1109330338_122999967) | 内 | 淘汰 | 原链接不可访问；市场规模缺原始报告，商品图流程与 12-02 重叠 |
| [36氪：短剧八项举措](https://m.36kr.com/p/4095021997196040) | 内 | 淘汰 | 原链接不可访问；治理部署与 12-02 重复，缺实施细则 |
| [note：Seed 音频与岗位变化](https://note.com/tokyo_popsys/n/n6885ec65a818?hl=en) | 外 | 淘汰 | 原链接不可访问；产品能力由厂商稿接替，岗位影响缺调查 |
| [Business Insider：跨平台 AI 内容治理](https://www.businessinsider.com/ai-slop-substack-youtube-tiktok-pinterest-facebook-instagram-threads-2026-7) | 外 | 淘汰 | 原链接不可访问；需各平台政策及生效日期逐条校验 |
| [星图短视频投稿逐项核对任务审核](https://www.xingtu.cn/help-center/author/109207) | 内 | 晋升 | [原子稿](./platforms-xingtu-submission-review.md) |
| [抖音开放平台发布规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/useclue) | 内 | 淘汰 | 12-01 已扫；通用发布规范 |
| [YouTube 三分钟 Shorts](https://support.google.com/youtube/answer/15424877?hl=en) | 外 | 淘汰 | 11-15 已收录版权主张阻断 |

## types

- 中文与海外检索词：`AI漫剧 数字人 口播 无脸短视频 字幕 读音 失败 阿里云 火山引擎 官方`、`AI avatar faceless short video workflow lip sync timing subtitle failure official HeyGen Synthesia`、`site:help.aliyun.com 智能媒体服务 口型同步 数字人 字幕 审核`、`site:help.heygen.com avatar video lip sync audio duration`
- 证据缺口：缺对话漫剧、无脸视频和数字人口播的同素材失败与返工对照。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [每经转载：过审后驳回](https://www.sohu.com/a/1109480012_115362) | 内 | 淘汰 | 原链接不可访问；个案待审核通知、入口及复审时间线 |
| [第一财经：专项治理与剧本自查](https://www.yicai.com/news/103465147.html) | 内 | 淘汰 | 原链接不可访问；专项部署与 12-02 重复 |
| [搜狐：AI 剧上传与网传上新限额](https://www.sohu.com/a/1109495292_121811879) | 内 | 淘汰 | 原链接不可访问；已有个人入口原子，限额缺平台原文 |
| [36氪：短剧八项举措](https://m.36kr.com/p/4095021997196040) | 内 | 淘汰 | 原链接不可访问；治理部署与 12-02 重复，缺实施细则 |
| [新浪：微短剧泡沫评论](https://finance.sina.com.cn/jjxw/2026-12-02/doc-inkatvuy6845575.shtml) | 内 | 淘汰 | 原链接不可访问；行业产量和 AI 参与率口径未追溯 |
| [数字人口播道具全程入画并复核重影](https://help.heygen.com/en/articles/15544929-avatar-voice-faq-troubleshooting-best-practices-and-credits) | 外 | 晋升 | [原子稿](./types-heygen-prop-continuity.md) |
| [阿里云数字人定制流程](https://help.aliyun.com/zh/ims/user-guide/lingjing-avatar-selection-and-customization) | 内 | 淘汰 | 11-30 已覆盖背景试录 |
| [Synthesia 数字人制作](https://help.synthesia.io/en/articles/8224637-how-do-i-use-an-avatar-in-synthesia) | 外 | 待核验 | 缺竖屏遮脸与口型失败样片 |
| [阿里云视频翻译与字幕 FAQ](https://help.aliyun.com/zh/ims/support/faq-about-video-translation-and-subtitle) | 内 | 待核验 | 缺自动翻译与人工改轨在同一无脸成片的验收记录 |
| [HeyGen 单镜角色与音频入口](https://help.heygen.com/en/articles/12623520-animate-your-avatar-from-a-photo-using-the-single-scene-tool) | 外 | 待核验 | 需同一头像和录音在不同入口的口型对照 |

## pipeline

- 中文与海外检索词：`AI视频 工作流 积分 消耗 失败 重试 幂等 计费 火山引擎 阿里云 可灵 官方`、`AI video production workflow bottleneck failed generations credit burn queue retry official Runway Google Veo`、`site:volcengine.com 视频生成 任务 取消 排队 计费`、`site:docs.dev.runwayml.com task failed credits throttling`、`ByteDance Seed Audio 1.5 official video to sound Seed Audio 2026 November 30`
- 证据缺口：缺生成账单与样片联表、音频漂移及串音实测和整体交付工时。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [每经转载：过审后驳回](https://www.sohu.com/a/1109480012_115362) | 内 | 淘汰 | 原链接不可访问；个案待审核通知、入口及复审时间线 |
| [东南亚商品图带货与规模预测](https://www.sohu.com/a/1109330338_122999967) | 内 | 淘汰 | 原链接不可访问；市场规模缺原始报告，商品图流程与 12-02 重叠 |
| [MSN：字节音频模型](https://www.msn.cn/zh-cn/news/other/ai%E9%9F%B3%E9%A2%91%E7%9A%84seedance%E6%97%B6%E5%88%BB-%E5%AD%97%E8%8A%82%E6%96%B0%E6%A8%A1%E5%9E%8B%E8%AE%A9%E8%A7%86%E9%A2%91%E8%A1%8C%E4%B8%9A%E8%A1%A5%E4%B8%8A-%E5%A3%B0%E9%9F%B3%E7%9F%AD%E6%9D%BF/ar-AA2iGGwZ) | 内 | 淘汰 | 转载不可访问；能力由 Seed 团队原文接替 |
| [Remio：十种视频工作流](https://www.remio.ai/post/ai-video-workflows-compared) | 外 | 淘汰 | 原链接不可访问；缺选型标准、返工和报价样本 |
| [note：Seed 音频与岗位变化](https://note.com/tokyo_popsys/n/n6885ec65a818?hl=en) | 外 | 淘汰 | 原链接不可访问；产品能力由厂商稿接替，岗位影响缺调查 |
| [腾讯号：师徒语录涨粉](https://news.qq.com/rain/a/20261202A0E0QB00) | 内 | 淘汰 | 原链接不可访问；缺账号后台、观察期及归因对照 |
| [Seed Audio 1.5 按对白和音效分轨验收](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production) | 内 | 晋升 | [原子稿](./pipeline-seed-audio-stem-qc.md) |
| [Runway 卡住任务取消前核算已耗积分](https://help.runwayml.com/hc/en-us/articles/32881061675795-Why-is-my-generation-stuck) | 外 | 晋升 | [原子稿](./pipeline-runway-cancel-credit.md) |
| [闪剪开放平台 FAQ](https://openapi-doc.shanjian.tv/7331505m0) | 内 | 待核验 | 文档有并发与临时文件条款；缺任务回调、转存失败和账单关联样本 |
| [Runway 已完成生成退款说明](https://help.runwayml.com/hc/en-us/articles/34266159290003-Can-I-have-credits-refunded) | 外 | 淘汰 | 11-18 已收录生成完成但弃用的积分边界 |
| [芋道短剧工作流](https://cloud.iocoder.cn/ai/drama/) | 内 | 待核验 | 缺从批量分镜到可用成片的工时、失败日志和弃片分母 |
| [Google Flow 入门](https://support.google.com/flow/answer/16353333?hl=en-KE) | 外 | 待核验 | 缺同账户多次返工的积分流水 |

## growth

- 中文与海外检索词：`抖音 短剧 漫剧 变现 ROI 退款 投流 结算 失败 巨量引擎 抖音开放平台`、`YouTube Shorts monetization ad revenue exclusions demonetization ROI pitfalls TikTok Creator Rewards qualified views official`、`site:developer.open-douyin.com 短剧 分账 投流 结算 ROI`、`site:support.google.com/youtube Shorts revenue engaged views music eligible demonetization`
- 证据缺口：缺当前替代扶持、分账实账和按地区／渠道拆解的净 ROI。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [抖音微短剧旧免分成激励按发生时间切账](https://developer.open-douyin.com/forum/bulletin/post/6ac87148b193441d1caa6f38) | 内 | 晋升 | [原子稿](./growth-douyin-incentive-cutoff.md) |
| [抖音流量主 FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/business-monetization/publisher/daily-traffic-faq) | 内 | 待核验 | 需当前微短剧项目账单核对普通结算与旧激励 |
| [抖音短剧行业解决方案](https://developer.open-douyin.com/docs/resource/zh-CN/mini-app/open-capacity/solutions/vertical/micro-drama) | 内 | 淘汰 | 能力介绍不能给净收益或停投线 |
| [抖音短剧媒资计费](https://developer.open-douyin.com/docs/resource/zh-CN/developer/tools/cloud/charge/short-drama-billing) | 内 | 淘汰 | 12-01 已覆盖 |
| [抖音短剧小程序违规处置](https://developer.open-douyin.com/forum/bulletin/post/674d5551915a18c716982905) | 内 | 待核验 | 缺可比项目的扣回账单与实际净损 |
| [YouTube Shorts 收益政策](https://support.google.com/youtube/answer/12504220) | 外 | 淘汰 | 与既有 Shorts 收益及合格观看条目重叠 |
| [YouTube Shorts 广告答疑](https://support.google.com/youtube/answer/12929256?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) | 外 | 待核验 | 缺频道级收益、地区和成本分母 |
| [YouTube Shorts 音乐资格](https://support.google.com/youtube/answer/13486873) | 外 | 待核验 | 缺地区与曲库许可对照，不能推导收益幅度 |
| [Axios：TikTok 创作者计划及失实内容](https://www.axios.com/2024/03/26/tik-tok-creator-program-ai-misinformation) | 外 | 淘汰 | 历史报道无法确定当前失去变现资格的条件或收益 |

## compliance

- 中文与海外检索词：`AI短视频 标识 拒审 侵权 数字人 声音 肖像 网信办 抖音 官方`、`AI short video disclosure rights synthetic voice reused content enforcement official YouTube TikTok C2PA`、`site:nrta.gov.cn 微短剧 专项治理 推进会 12月1日`、`site:cac.gov.cn AI 标识 执法 肖像 声音 深度合成`、`site:cac.gov.cn 2026 11 AI 视频 标识 典型案例 处罚 短视频；site:support.google.com/youtube privacy removal AI synthetic likeness voice parody public figure request；site:trust.douyin.com AI 侵权 投诉 数字人 声音 创作者`
- 证据缺口：缺各平台多属性标签实装和可比账号处置记录。

| 线索 | 地区 | 处置 | 依据或缺失证据 |
| --- | --- | --- | --- |
| [每经转载：过审后驳回](https://www.sohu.com/a/1109480012_115362) | 内 | 淘汰 | 原链接不可访问；个案待审核通知、入口及复审时间线 |
| [第一财经：专项治理与剧本自查](https://www.yicai.com/news/103465147.html) | 内 | 淘汰 | 原链接不可访问；专项部署与 12-02 重复 |
| [搜狐：AI 剧上传与网传上新限额](https://www.sohu.com/a/1109495292_121811879) | 内 | 淘汰 | 原链接不可访问；已有个人入口原子，限额缺平台原文 |
| [仿纪实短视频复核虚构演绎呈现](https://www.cac.gov.cn/2026-07/10/c_1785427788435908.htm) | 内 | 晋升 | [原子稿](./compliance-fictional-staging-enforcement.md) |
| [网信办公众人物仿冒处置](https://www.cac.gov.cn/2026-11/06/c_1795720746219974.htm) | 内 | 淘汰 | 11-09 已收录 |
| [最高法 AI 肖像释法](https://ipc.court.gov.cn/zh-cn/news/view-6039.html) | 内 | 淘汰 | 11-13 已收录 |
| [广电总局推进会页面](https://www.nrta.gov.cn/col/col112/art/2026/art_b3d6552e972a4bdaaf1143659e9e9fd7.html) | 内 | 淘汰 | 原链接无法打开，治理部署已由 12-02 收录 |
| [YouTube 合成肖像隐私投诉](https://support.google.com/youtube/answer/2801895?hl=en-235) | 外 | 淘汰 | 11-09 已记录肖像主张与隐私投诉分流 |
| [海外 AI 内容识别报道](https://www.tomsguide.com/ai/ai-image-video/uncanny-valley-on-your-fyp-5-telltale-signs-your-tiktok-feed-has-been-hijacked-by-ai) | 外 | 淘汰 | 识别技巧未提供治理规则和处置凭据 |
