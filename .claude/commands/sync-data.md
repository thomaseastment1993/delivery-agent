---
description: Two-way sync between the project-data markdown files and their Excel workbooks (stamps each sync)
argument-hint: [sync | to-md | to-excel | status] [--only name ...] [--dry-run] [--force]
---
Run the sync script with the project's Python venv: `~/.venvs/delivery-agent/bin/python scripts/sync_excel.py $ARGUMENTS` (default command: `sync`, which detects which side changed and updates the other).

- Run `--dry-run` first if the user has not said what to expect, and show the diff summary.
- A CONFLICT means both sides changed: show what changed on each side and ask which wins (`--prefer excel` or `--prefer markdown`). Never choose for the user.
- If a file is reported as SKIPPED because the markdown or the workbook changed since the last sync, do NOT add `--force`. Explain which side changed and ask the user which direction wins.
- After a refresh, report which files were refreshed and their new "Last synced with Excel" timestamp and direction.
- Never edit the `<!-- sync:start -->` block in the markdown by hand.
