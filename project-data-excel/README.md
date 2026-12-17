# project-data-excel

Excel workbooks that are the master copy of the living project data. The markdown files in `project-data/` stay in sync with them (either direction) and carry a **Last synced with Excel** timestamp that agents read.

| Workbook | Generates |
|---|---|
| project-charter.xlsx | project-data/project-charter.md |
| risk-register.xlsx | project-data/raid/risk-register.md |
| issue-log.xlsx | project-data/raid/issue-log.md |
| assumptions-dependencies.xlsx | project-data/raid/assumptions-dependencies.md |
| benefits-register.xlsx | project-data/benefits/benefits-register.md |
| budget-tracker.xlsx | project-data/finance/budget-tracker.md |
| context-sources.xlsx | project-data/context-sources.md |

Dated status reports and health checks under `project-data/status/` and the files in `previous_outputs/` are outputs, not source data, and are not synced.

## Daily use
1. Edit the table sheets in Excel (add/edit/delete rows). Do not rename or delete sheets; avoid formulas. Close the file (OneDrive may hold a lock while it is open).
2. Sync: `/sync-data` or `~/.venvs/delivery-agent/bin/python scripts/sync_excel.py sync`
   - Only the workbook changed -> markdown is regenerated.
   - Only the markdown changed (e.g. an agent edited it) -> the workbook is rebuilt from it.
   - Both changed -> reported as a CONFLICT; re-run with `--prefer excel` or `--prefer markdown`.
   - Either way the markdown gets a new timestamp showing the direction.
3. Check state at any time: `... sync_excel.py status`. Explicit one-way commands: `to-md`, `to-excel`.

Free text between tables (titles, notes, change logs) lives on the `_Layout` sheet, column F, rows of type `text`.

## Safety
`sync` never overwrites the side that changed. `to-md` refuses to overwrite a markdown file that was edited after the last sync (for example by an agent) and tells you why. Choose a direction:
- keep the markdown edits: `to-excel --force` (pushes them into the workbook)
- keep the Excel version: `to-md --force`
`to-excel` likewise refuses if the workbook was edited and not yet synced. Note that `to-excel` rebuilds the workbook from the markdown, so Excel-only cosmetics (custom column widths, colours) are reset; the data is kept. `--dry-run` shows what would change.

## Setup (once per machine)
`python3 -m venv ~/.venvs/delivery-agent && ~/.venvs/delivery-agent/bin/pip install openpyxl` (kept outside OneDrive so it does not sync).
`.sync-state.json` records hashes and last-sync times; it is local state.
