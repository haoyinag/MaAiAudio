# AI 短视频最佳实践手册与自动化直推改造

> 更新时间：2026-12-10 14:20 | 交接类型：自用 | 分支：`master`

## 持久共识（跨会话保留）
- **目标与验收**：将仓库升级为面向实操的 AI 短视频最佳实践库，稳定沉淀制作技巧、工作流、行业困境与变现结论，并保证每日采集与三日发版无人值守自动更新到本地 `master`。
- **已定决策**：
  - 采用「方案 A」：保留 `inbox/` 与 `vYYYY.MM.DD/` 历史快照，新增顶层常青主文档 `docs/ai-short-video/PLAYBOOK.md`，三日 `release` 时滚动合并更新。
  - 将「行业困境/失败样本/成本与限流边界」纳入 `config.json` 检索词与 `research_policy.md` 必采标准。
  - 废除每日 MR（避免 `CURRENT.md`/`inbox/README.md` 跨日冲突），校验通过后直推 `origin/master` 并自动快进本机 `master`。
  - 采用「本机优先（08:30/13:30/19:30 + 唤醒补跑 + 允许电池运行）+ 云端错峰兜底（12:17/14:43/周一 15:47）」双保险，双方靠 `is_due` / `emit_plan` 幂等防重。
- **硬约束与避坑**：
  - 自动化仅允许修改 `docs/ai-short-video/`；`PLAYBOOK.md` 内的 `[实测]` 个人反馈区严禁覆盖。
  - `collector.py` 仅在 Codex 执行与发布成功后才写 `state.sqlite3`（`mark_seen=False` 延迟提交），避免配额失败导致候选永久跳过。
  - 本机调用 `codex.cmd exec` 必须带 `-c mcp_servers={}`，隔离全局失效 MCP 报错。

## 当前现场（每次交出覆写）
- **进度与关键位置**：核心改造已全部合入 `master` 并推送。关键入口：`docs/ai-short-video/PLAYBOOK.md`、`docs/ai-short-video/CURRENT.md`、`automation/ai_short_video/{runner.py,collector.py,ci_runner.py,config.json,research_policy.md,install_schedules.ps1}`、`.github/workflows/ai-video-research.yml`。
- **验证与环境状态**：
  - 已验证事实：18 项单测（`test_runner.py`、`test_ci_runner.py`）与 `runner.py daily --dry-run` 均通过；`master` 工作区干净且与 `origin/master` 同步；`git log` 显示自动采集与发版已连续稳定运行至 `d7d49c0`（`daily 2026-12-10`、`release 2026-12-08`）。
  - 未决外部项：云端 GitHub Actions 依赖 `ENV: OPENAI_API_KEY`（11-17 曾报配额耗尽，当前余额未重测）；若长期不开机依赖云端兜底，需确认该 API Key 余额充足。
- **下一步与未决卡点**：
  - 若无后续自动化改动，可执行 `/handoff-dev 归档 feat-playbook-and-auto-sync` 关闭本交接话题；
  - 后续动手做短视频时，直接以 `docs/ai-short-video/PLAYBOOK.md` 为主手册，并将亲测参数与踩坑回写至第八节 `[实测]` 区。

## 接力记录（仅留最近 3–5 条）
- `11-17` | `Antigravity` | 合入 7 个积压 PR，新增 `PLAYBOOK.md` 与困境采集策略，改造零 MR 直推 `master` 及本机+云端错峰双保险。
- `12-10` | `Antigravity` | 生成首次双层交接文档，核验自动任务已连续稳定产出至 `2026-12-10`（`d7d49c0`）。
