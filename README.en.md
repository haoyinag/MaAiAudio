[中文](./README.md) | **English**

# AI Short-Video & Micro-Drama Knowledge Base

> Synced-With: 2026-12-10 | Domestic / Overseas Discovery Target: **60% / 40%**

Knowledge base entry: [docs/ai-short-video](./docs/ai-short-video/README.en.md)
- **Living Best-Practice Playbook (Start Here)**: [PLAYBOOK.en.md](./docs/ai-short-video/PLAYBOOK.en.md)
- **15-Second Minimal Reproducible Demos (Quickstart)**: [demos/en/README.md](./docs/ai-short-video/demos/en/README.md)
- **Current Version & Latest Daily Pointer**: [CURRENT.en.md](./docs/ai-short-video/CURRENT.en.md)

## Automated Pipeline

Maintained via **"Public RSS / Python Discovery → Codex Verification & Synthesis → Isolated Worktree Validation → Direct Push to `master` & Local Fast-Forward"** (zero daily PR merge conflicts):

- **Daily (08:30 / 13:30 / 19:30 local + 12:17 cloud catch-up, Asia/Shanghai)**: Collects recent increments across 6 dimensions (techniques, workflows, pitfalls/cost boundaries, monetization), writes inbox atoms, updates `CURRENT.md/.en.md`, and surgically updates affected `demos/` + `demos/en/` when breaking model/policy changes occur.
- **Every 3 Days (10:00 / 15:00 local + 14:43 cloud catch-up)**: Consolidates verified inbox entries into `vYYYY.MM.DD/` (`CHANGELOG.md/.en.md`), and rolls forward `PLAYBOOK.md/.en.md` and `demos/` + `demos/en/`.
- **Weekly Audit (Monday 11:00 local + 15:47 cloud catch-up)**: Audits link health, source freshness, model lifecycle/deprecations in `demos/`, and ZH/EN navigation consistency.

Automation scripts and configuration live in `automation/ai_short_video/`. Dry-run environment check:

```powershell
python automation\ai_short_video\runner.py daily --dry-run
```

Install or remove local Windows scheduled tasks:

```powershell
powershell -ExecutionPolicy Bypass -File automation\ai_short_video\install_schedules.ps1
powershell -ExecutionPolicy Bypass -File automation\ai_short_video\install_schedules.ps1 -Uninstall
```
