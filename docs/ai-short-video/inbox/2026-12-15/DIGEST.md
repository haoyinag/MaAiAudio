# 2026-12-15 日摘要

48 条发现线索中，六维共晋升 13 篇，12 条待核验，23 条淘汰。最直接的两处操作变化是：美国商业带货口播在录音前就要为关系披露留时间；用阿里云普通剪辑出多个短版本时，要给每条成功导出的成片分别算时长。

| 维度 | 原子稿 | 做法与边界 |
| --- | --- | --- |
| general | [组合运镜先写清每一步落在哪里](./general-jimeng-camera-sequence.md) | 用起点、方向和落点验收组合运镜；动作漏掉时先拆镜。 |
| general | [延长反应镜头前先听缺的是环境声还是台词](./general-premiere-extend-seam.md) | 给反应镜补几帧前试听环境声，缺台词另录；高位深源片要看延长段色带。 |
| platforms | [抖音小程序把发布结果和锚点挂载分开验收](./platforms-douyin-anchor-receipt.md) | 记录成功或失败，再查锚点 ID；无 ID 时先看是否请求挂载。 |
| platforms | [抖音分享 SDK 在跳转前领单次分享标识](./platforms-douyin-share-correlation.md) | 跳转前领取单次分享标识，要接成功事件时开启回调并留存作品关联。 |
| types | [表演驱动口播按手势与机位选择角色参考](./types-act-two-gesture-reference.md) | 需要表演者带手势时可用角色静图；要保留已有机位和身体运动时选角色视频。 |
| types | [数字人口播清理变音规则前先核对引用脚本](./types-aliyun-avatar-pronunciation-rules.md) | 变音规则被删除会影响引用脚本；批量重生前逐条试听品牌词。 |
| pipeline | [阿里云 IMS 视频剪辑按每条成片分别取整](./pipeline-ims-per-output-billing.md) | 同档三条 15 秒成片分开导出，普通剪辑合计按三分钟计；智能拆条另查。 |
| pipeline | [Premiere 交接工程前固化 AI 延长段](./pipeline-premiere-extend-handoff.md) | 先渲染并替换延长片段，再收集工程或导出交换文件，在接收端检查切点。 |
| growth | [YouTube Shopping 按购买日与履约卖家核佣](./growth-youtube-shopping-purchase-rate.md) | 用购买日、实际商品和履约卖家核佣，将退货冲回计入净回报。 |
| growth | [全 AI 曲目单列 YouTube 音乐订阅分配风险](./growth-youtube-ai-music-subscription.md) | 全 AI 曲目按音乐订阅收入为零做预算，逐账户核对实施和回款。 |
| compliance | [音乐视频交付时分别核对录音和画面的 AI 用途](./compliance-youtube-music-partner-declaration.md) | 真人录音配 AI 生成的 MV 画面可属部分生成；合作方留空字段仍可能被平台分类。 |
| compliance | [美国带货口播在推荐出现时让观众听见、看见商业关系](./compliance-ftc-endorsement-disclosure.md) | 对美国受众做有商业关系的视听推荐时，在片内用声音和可读文字说明关系。 |
| compliance | [版权预警与有效侵权通知到达后分别处理](./compliance-nrta-repeat-infringement.md) | 收到预警或有效通知后核对版本和分发地址，按自身职责处置与留证。 |

核算时仍有三处证据缺口：LibTV 首期盲测缺可核对的官方榜单快照及样片；IMS 智能拆条的费表与算例计时口径相异；单剧完整投流、退款、成本和净回款未取得，不能从播放量推算 ROI。

四条 Demo 中，仅美国商业带货分支需要把关系披露写进口播并在成片显示，已同步 [Demo C 中文](../../demos/C-digital-human-15s.md)与[英文](../../demos/en/C-digital-human-15s.md)。音乐合作伙伴交付、分享 SDK 和可选后期工具均有各自适用条件。

[六维扫描账本](./SCAN.md) · [当日目录](./README.md) · [当前阅读入口](../../CURRENT.md)
