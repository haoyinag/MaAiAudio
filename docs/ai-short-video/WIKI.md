# Wiki 入口说明

仓库已开启 Wiki（`has_wiki=true`）。Wiki 用于浏览入口，**权威内容在本 docs 树**。

## 约定

Wiki 首页（`Home`）默认应链到 **PLAYBOOK + CURRENT + 最新 CHANGELOG + 最新 DIGEST**，让浏览入口直接落到实战手册与摘要层：

- 当下最佳实践手册（滚动整合）：`docs/ai-short-video/PLAYBOOK.md`
- 最小真实闭环 Demo：`docs/ai-short-video/demos/README.md`
- 当前阅读指针：`docs/ai-short-video/CURRENT.md`
- 最新正式版本候选：`docs/ai-short-video/v2026.12.14/CHANGELOG.md`
- 最近已发布正式版摘要（稳定快照）：`docs/ai-short-video/v2026.11.20/CHANGELOG.md`（上一版：`docs/ai-short-video/v2026.11.14/CHANGELOG.md`；基线大版：`docs/ai-short-video/v2026.09.13/CHANGELOG.md`）
- 最新日摘要（每日最新可读）：`docs/ai-short-video/inbox/2026-12-15/DIGEST.md`
- 知识库总述：`docs/ai-short-video/README.md`

建议首页只放导航，不另写一份会漂移的正文副本。原子稿不作为 Wiki 默认入口。

## 建议首页内容（镜像草稿）

可将下面这段粘贴到 Wiki `Home`，作为镜像入口：

```markdown
# AI 短视频 / 短剧知识库

权威文档在仓库 docs，不在 Wiki 正文中维护。

- [当下全局最佳实践手册（滚动整合）· PLAYBOOK](../blob/master/docs/ai-short-video/PLAYBOOK.md) · [English](../blob/master/docs/ai-short-video/PLAYBOOK.en.md)
- [最小真实闭环 Demo（15 秒上手脚手架）· demos](../blob/master/docs/ai-short-video/demos/README.md) · [English](../blob/master/docs/ai-short-video/demos/en/README.md)
- [当前阅读指针](../blob/master/docs/ai-short-video/CURRENT.md) · [English](../blob/master/docs/ai-short-video/CURRENT.en.md)
- [最新正式版本候选 · v2026.12.14](../blob/master/docs/ai-short-video/v2026.12.14/CHANGELOG.md) · [English](../blob/master/docs/ai-short-video/v2026.12.14/CHANGELOG.en.md)
- [最近已发布正式版（稳定快照）· v2026.11.20](../blob/master/docs/ai-short-video/v2026.11.20/CHANGELOG.md)
- [上一正式版 · v2026.11.14](../blob/master/docs/ai-short-video/v2026.11.14/CHANGELOG.md)
- [基线大版摘要 · v2026.09.13](../blob/master/docs/ai-short-video/v2026.09.13/CHANGELOG.md)
- [最新日摘要（每日最新可读）· 2026-12-15](../blob/master/docs/ai-short-video/inbox/2026-12-15/DIGEST.md)
- [知识库总述](../blob/master/docs/ai-short-video/README.md) · [English](../blob/master/docs/ai-short-video/README.en.md)
- [v0 脚手架 / inbox 溯源](../blob/master/docs/ai-short-video/v0/README.md)

维度：通用技巧、平台技巧、类型技巧、制作管线、增长变现、合规与风控。
```

GitHub Wiki 的相对链接写法以仓库实际渲染为准；若 Wiki 尚未初始化或本环境写不了 Wiki，先保证本目录结构完整，再补 Wiki 首页。
