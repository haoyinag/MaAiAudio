# Premiere 交接工程前固化 AI 延长段

- 主维度 `pipeline` · 采集日期 2026-12-15（Asia/Shanghai）
- 来源与等级　[Adobe Premiere 已知问题](https://helpx.adobe.com/premiere/desktop/troubleshooting/limitations-and-known-issues/generative-extend-known-issues.html) · 平台或厂商一手文档
- 发布或更新日期　2026-04-02 更新
- 核验状态　已核验（公开原文）
- 适用范围与时效　海外 · 含 Generative Extend 的 Premiere 工程交接。以采集日所读口径为准，实际使用前复核。

## 来源明确事实

Adobe 说明 Project Manager 无法收集延长片段，XML、AAF、EDL、OMF、OTIO 等交换格式对延长片段的支持也不完整。官方给出的处理办法是在收集或导出前对每个延长片段执行 Render and Replace。

## 分析与可执行做法

先保留可编辑母工程。在交接副本标出延长镜头，逐条渲染并替换，再收集媒体或导出交换文件。接收端重开工程，用母版对照这些切点的画面和环境声。

## 已知困境与避坑边界

延长素材的时间码从零开始；原素材的人工场次、镜号等记录不会自动带过去。保留源片与对应镜号，单机预览正常无法验证异机交接。

## 与既有条目的关系

[12-11 后期分段存档](../2026-12-11/pipeline-runway-finish-checkpoints.md)处理失败续跑，本条补充交换工程时漏收延长媒体的故障。
