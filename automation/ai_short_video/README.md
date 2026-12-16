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

Windows daily, release and audit explicitly use `gpt-6.3-astra` with low reasoning.
Only local daily replaces the single prompt with two read-only Codex sessions.
GitHub Actions uses its own API configuration and original prompts.

1. The existing incremental crawler supplies candidates. Python groups canonical URLs,
   limits summaries to 180 characters and points to prior mentions. The discovery
   session scans six dimensions and returns IDs plus additional sources.
2. A separate session checks originals and returns decisions, evidence locations,
   bilingual summaries and targeted edits. Python renders the ledger, digest, atoms,
   day and inbox indexes and CURRENT pair. Publication and seen-state updates follow
   validation. Structural checks cannot establish the truth of source claims.

Each stage has a 95,000-character prompt limit and 20-minute subprocess timeout.
The runner checks cumulative input (including cached tokens) plus output against
600,000 per attempt at stage completion, reserving at least 100,000 before verification.
A running stage can overshoot. With less than 100,000 left after discovery, a
Windows dialog requests permission for verification. At or above budget, or after
a reserve override, a separate dialog requests publication to origin/master.
Only Yes authorizes the displayed step. No, unavailable desktop or 10 minutes
without confirmation pause the local daily job. No model runs while waiting.

Resume the same Shanghai day with `python runner.py daily --resume` from this
directory. Local checkpoints in `.automation/ai-short-video/pending-YYYY-MM-DD.json`
hold candidates and completed results. Keep them private. Scheduled retries skip
pending days. A changed master revision prevents replay. Successful completion
clears the checkpoint. A resumed publication consumes no model tokens. Independent
cloud catch-up is unaffected and may still publish. Inspect usage in
`.automation/ai-short-video/logs/daily-*.log`. No automatic model fallback. An existing day folder
blocks replacement even with `--force`. Inspect incomplete folders manually.

Offline checks from this directory: `python -m unittest test_daily test_runner test_collector test_ci_runner`.
