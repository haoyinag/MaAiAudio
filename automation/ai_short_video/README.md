# AI short-video automation

This repository uses a **Local + Cloud Dual-Insurance (主备双保险)** schedule that commits validated `docs/ai-short-video/` updates directly to `master` (zero PR merge conflicts) and keeps your local working tree in sync:

1. **Local Windows Task Scheduler (Primary, uses ChatGPT subscription)**:
   - Runs at fixed morning times **AND automatically 2 minutes after every Windows logon (`AtLogOn` + `StartWhenAvailable` + battery-enabled)**.
   - Every run first syncs `origin/master` to local `master`, then checks `is_due()` on `master`: if today's output already exists on `master`, it exits in <1 second; if not yet done today, it runs immediately upon boot/login and pushes directly to `master`.
2. **Cloud GitHub Actions (`.github/workflows/ai-video-research.yml`, Off-peak Catch-up)**:
   - Runs at staggered afternoon times (12:17 daily / 14:43 release / Monday 15:47 audit, Asia/Shanghai).
   - If your PC already ran in the morning, the cloud job sees today's files on `master` and skips in 5 seconds (`should_run=false`).
   - If your PC is powered off all day, the cloud job runs automatically using repository secret `OPENAI_API_KEY` and pushes directly to `master`.

## Schedule (Asia/Shanghai)

- Daily discovery: Local **08:30 + On Boot/Logon (`PT2M` delay)**; Cloud catch-up **12:17**.
- Release eligibility: Local **Every 3 days at 10:00 + On Boot/Logon**; Cloud catch-up **14:43**.
- Weekly audit: Local **Monday 11:00**; Cloud catch-up **Monday 15:47**.
- Manual cloud run: Actions → AI short-video research → Run workflow (`daily`, `release`, or `audit`).

## Reliability behavior

- Runs execute in an isolated temporary Git worktree starting from `origin/master`.
- Strict scope validation (`validate_scope`) ensures Codex can only modify files under `docs/ai-short-video/` and must pass `git diff --check`.
- Candidate URLs are marked as `seen` in `.automation/ai-short-video/state.sqlite3` only after Codex succeeds and validation passes, preventing candidate loss on transient failures or quota limits.
- Validated commits push directly to `origin/master` and automatically fast-forward the local `master` checkout when clean.

## Managing local schedules

Install or update the Windows scheduled tasks:

```powershell
powershell -ExecutionPolicy Bypass -File automation\ai_short_video\install_schedules.ps1
```

Remove the Windows scheduled tasks:

```powershell
powershell -ExecutionPolicy Bypass -File automation\ai_short_video\install_schedules.ps1 -Uninstall
```

For a dependency-only check without running research:

```powershell
python automation\ai_short_video\runner.py daily --dry-run
```

## Local token budget

Windows daily, release and audit use `gpt-6.3-astra` with low reasoning. All model
sessions are read-only. Python validates and writes the output before the existing
Git publication step. GitHub Actions remains independent and can still publish.

- Daily groups candidate URLs and trims excerpts to 180 characters. Above 24 leads,
  it verifies two groups of three dimensions and synchronizes navigation separately.
- Release reviews new inbox atoms in batches of 24 and generates the six indexes and
  bilingual changelogs locally. Check the last referenced inbox date when backfilling
  older material. Earlier dates are excluded from the incremental scan.
- Audit scans local Markdown links and sync dates, passing up to 80 broken links
  and 24 recent excerpts to the model for targeted review.

The three local jobs share 600,000 input (including cached) plus output tokens per
Shanghai calendar day, starting with runs under this code. This is independent of
the subscription quota. A stage can overshoot. The 95,000-character prompt cap and
20-minute timeout apply per stage. Below 100,000 remaining, each new stage requires
Windows confirmation. At budget or after an override, publication requires separate
approval. Only Yes approves. Waiting, declining and replaying completed stages use
no model tokens. A dialog times out after 10 minutes.

Private local files under `.automation/ai-short-video/` include `usage-YYYY-MM-DD.json`
and `pending-[mode-]YYYY-MM-DD.json` (daily omits the mode). Each completed stage
is saved before parsing its answer. Invalid output cannot publish. Inspect logs
and resolve the validation error before resuming. Interrupted calls without usage
cannot be counted and need explicit approval to retry. Automatic runs skip pending
jobs. A changed baseline blocks replay. Success removes the pending file.

Resume the same Shanghai day from this directory using `python runner.py daily --resume`,
`python runner.py release --resume` or `python runner.py audit --resume`.
Run offline checks with `python -m unittest test_daily test_runner test_collector test_ci_runner test_workflow`.
