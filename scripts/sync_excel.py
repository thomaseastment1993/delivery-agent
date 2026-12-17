#!/usr/bin/env python3
"""Two-way sync between project-data/*.md and project-data-excel/*.xlsx.

  sync      Two-way. Detects which side changed since the last sync and updates the other.
            If both changed it reports a conflict (resolve with --prefer excel|markdown).
  to-md     Excel -> Markdown. Regenerates the .md and stamps it with the sync time.
  to-excel  Markdown -> Excel. Rebuilds the workbook from the .md and stamps the .md.
  status    Show what has changed since the last sync.

Each workbook holds one sheet per markdown table plus a `_Layout` sheet that records
the order of tables and the free text between them, so notes and change logs survive
the round trip. Excel is the master: `to-md` refuses to overwrite a .md that has been
edited since the last sync unless --force is given (so agent edits are never lost
silently). Likewise `to-excel` refuses if the workbook was edited since the last sync.

Run with a Python that has openpyxl, e.g. ~/.venvs/delivery-agent/bin/python
"""
import argparse
import difflib
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
MD_DIR = ROOT / "project-data"
XL_DIR = ROOT / "project-data-excel"
STATE_FILE = XL_DIR / ".sync-state.json"

# name -> markdown path relative to project-data/
FILES = {
    "project-charter": "project-charter.md",
    "risk-register": "raid/risk-register.md",
    "issue-log": "raid/issue-log.md",
    "assumptions-dependencies": "raid/assumptions-dependencies.md",
    "benefits-register": "benefits/benefits-register.md",
    "budget-tracker": "finance/budget-tracker.md",
    "context-sources": "context-sources.md",
}

START = "<!-- sync:start -->"
END = "<!-- sync:end -->"
TABLE_LINE = re.compile(r"^(\s*)\|.*\|\s*$")
SEP_LINE = re.compile(r"^\s*\|[\s:\-|]+\|\s*$")
NUMBER = re.compile(r"^-?(0|[1-9]\d*)(\.\d+)?$")
HEADING = re.compile(r"^#{1,6}\s+(.*\S)\s*$")
LAYOUT = "_Layout"
README = "README"


# ---------------------------------------------------------------- helpers
def sha(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def now_iso():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def load_state():
    return json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {}


def save_state(state):
    XL_DIR.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def strip_stamp(text):
    lines = text.split("\n")
    if START in lines and END in lines:
        a, b = lines.index(START), lines.index(END)
        if a < b:
            lines = lines[:a] + lines[b + 1:]
    return "\n".join(lines)


def split_cells(line):
    inner = line.strip()
    inner = inner[1:-1] if inner.endswith("|") else inner[1:]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", inner)]


def join_cells(cells, indent):
    out = []
    for c in cells:
        c = "" if c is None else str(c)
        c = c.replace("|", "\\|").replace("\r\n", "\n").replace("\n", "<br>")
        out.append(c)
    # empty cells render as a single space ("| |"), matching the existing files
    return indent + "|" + "|".join((" " + c + " ") if c else " " for c in out) + "|"


def set_str(cell, value):
    cell.value = value
    if isinstance(value, str):
        cell.data_type = "s"  # never let Excel treat text such as "=..." as a formula


def to_cell_value(s):
    if NUMBER.match(s):
        if "." not in s:
            return int(s)
        if str(float(s)) == s:
            return float(s)
    return s


def from_cell_value(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return "%.15g" % v
    if isinstance(v, datetime):
        return v.strftime("%Y-%m-%d") if (v.hour, v.minute, v.second) == (0, 0, 0) else v.isoformat()
    return str(v)


# ---------------------------------------------------------------- parse md
def parse_md(text):
    """Return list of blocks: {'type':'text','lines':[..]} or table dicts."""
    lines = text.split("\n")
    blocks, buf, i, n = [], [], 0, len(lines)
    heading = None
    while i < n:
        line = lines[i]
        m = TABLE_LINE.match(line)
        is_table_start = (
            m and not SEP_LINE.match(line) and i + 1 < n and SEP_LINE.match(lines[i + 1])
        )
        if is_table_start:
            if buf:
                blocks.append({"type": "text", "lines": buf})
                buf = []
            indent = m.group(1)
            header = split_cells(line)
            sep = lines[i + 1]
            rows, j = [], i + 2
            while j < n and TABLE_LINE.match(lines[j]):
                cells = split_cells(lines[j])
                if len(cells) != len(header):
                    raise ValueError(
                        f"table row has {len(cells)} cells, header has {len(header)}: {lines[j][:80]}"
                    )
                rows.append(cells)
                j += 1
            blocks.append(
                {"type": "table", "indent": indent, "header": header, "sep": sep,
                 "rows": rows, "heading": heading}
            )
            i = j
            continue
        hm = HEADING.match(line)
        if hm:
            heading = hm.group(1)
        buf.append(line)
        i += 1
    if buf:
        blocks.append({"type": "text", "lines": buf})
    return blocks


# ---------------------------------------------------------------- md -> xlsx
HEAD_FILL = PatternFill("solid", fgColor="1F3864")
HEAD_FONT = Font(bold=True, color="FFFFFF")


def sheet_title(n, heading, used):
    base = re.sub(r"[\[\]:*?/\\]", "", f"T{n} {heading or 'Table'}")[:31].rstrip()
    title, k = base, 2
    while title in used:
        suffix = f" {k}"
        title = base[: 31 - len(suffix)] + suffix
        k += 1
    used.add(title)
    return title


def build_workbook(name, md_rel, text):
    blocks = parse_md(text)
    wb = Workbook()
    readme = wb.active
    readme.title = README
    notes = [
        f"Source of truth for project-data/{md_rel}",
        "",
        "How to use",
        "1. Edit the table sheets (T1, T2, ...). You can add, edit and delete rows and columns.",
        "2. Do not rename or delete sheets and do not reorder the tables; the _Layout sheet refers to them by name.",
        "3. Free text between tables (notes, change logs, the title) lives in the _Layout sheet, column F, on rows of type 'text'.",
        "4. Save and close the file, then refresh the markdown: scripts/sync_excel.py to-md (or /sync-data).",
        "5. Avoid formulas: the refresh reads the values Excel has saved.",
        "",
        "The markdown file is stamped with the time of every refresh. Agents read the markdown.",
    ]
    for r, line in enumerate(notes, 1):
        c = readme.cell(row=r, column=1, value=line)
        if r in (1, 3):
            c.font = Font(bold=True)
    readme.column_dimensions["A"].width = 120

    layout = wb.create_sheet(LAYOUT)
    for c, h in enumerate(["seq", "type", "sheet", "indent", "separator", "text"], 1):
        cell = layout.cell(row=1, column=c)
        set_str(cell, h)
        cell.font, cell.fill = HEAD_FONT, HEAD_FILL

    used, t = set(), 0
    for seq, b in enumerate(blocks, 1):
        row = seq + 1
        layout.cell(row=row, column=1, value=seq)
        if b["type"] == "text":
            set_str(layout.cell(row=row, column=2), "text")
            set_str(layout.cell(row=row, column=6), "\n".join(b["lines"]))
            layout.cell(row=row, column=6).alignment = Alignment(wrap_text=True, vertical="top")
            continue
        t += 1
        title = sheet_title(t, b["heading"], used)
        set_str(layout.cell(row=row, column=2), "table")
        set_str(layout.cell(row=row, column=3), title)
        set_str(layout.cell(row=row, column=4), b["indent"])
        set_str(layout.cell(row=row, column=5), b["sep"])
        ws = wb.create_sheet(title)
        for c, h in enumerate(b["header"], 1):
            cell = ws.cell(row=1, column=c)
            set_str(cell, h)
            cell.font, cell.fill = HEAD_FONT, HEAD_FILL
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        for r, rowcells in enumerate(b["rows"], 2):
            for c, v in enumerate(rowcells, 1):
                cell = ws.cell(row=r, column=c)
                val = to_cell_value(v)
                if isinstance(val, str):
                    set_str(cell, val)
                else:
                    cell.value = val
                cell.alignment = Alignment(wrap_text=True, vertical="top")
        for c in range(1, len(b["header"]) + 1):
            longest = max(
                [len(b["header"][c - 1])]
                + [max((len(x) for x in str(rw[c - 1]).split("\n")), default=0) for rw in b["rows"]]
            )
            ws.column_dimensions[get_column_letter(c)].width = max(8, min(longest + 2, 60))
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(b['header']))}{len(b['rows']) + 1}"
    for col, w in zip("ABCDEF", (6, 8, 34, 8, 20, 100)):
        layout.column_dimensions[col].width = w
    layout.freeze_panes = "A2"
    return wb


# ---------------------------------------------------------------- xlsx -> md
def render_md(xlsx_path):
    wb = load_workbook(xlsx_path, data_only=True)
    if LAYOUT not in wb.sheetnames:
        raise ValueError(f"{xlsx_path.name}: missing {LAYOUT} sheet")
    out = []
    ws = wb[LAYOUT]
    for row in ws.iter_rows(min_row=2, values_only=True):
        seq, typ, sheet, indent, sep, text = (list(row) + [None] * 6)[:6]
        if seq is None and typ is None:
            continue
        if typ == "text":
            out.extend(("" if text is None else str(text)).split("\n"))
            continue
        if typ != "table":
            raise ValueError(f"{xlsx_path.name}: unknown block type {typ!r} on _Layout row")
        if sheet not in wb.sheetnames:
            raise ValueError(
                f"{xlsx_path.name}: sheet '{sheet}' not found (was it renamed or deleted?)"
            )
        tws = wb[sheet]
        rows = [[from_cell_value(v) for v in r] for r in tws.iter_rows(values_only=True)]
        header = rows[0] if rows else []
        while header and header[-1] == "":
            header.pop()
        ncols = len(header)
        if ncols == 0:
            raise ValueError(f"{xlsx_path.name}: sheet '{sheet}' has no header row")
        indent = indent or ""
        out.append(join_cells(header, indent))
        sep_line = sep or ""
        if len(split_cells(sep_line)) != ncols:
            sep_line = indent + "|" + "---|" * ncols
        out.append(sep_line)
        for r in rows[1:]:
            cells = (r + [""] * ncols)[:ncols]
            if all(c == "" for c in cells):
                continue
            out.append(join_cells(cells, indent))
    return "\n".join(out)


def stamp_lines(md_rel, xlsx_path, direction="to-md"):
    saved = datetime.fromtimestamp(xlsx_path.stat().st_mtime).astimezone().isoformat(timespec="seconds")
    return [
        START,
        f"> **Last synced with Excel:** {now_iso()} ({'Excel -> markdown' if direction == 'to-md' else 'markdown -> Excel'})",
        f"> Source: `project-data-excel/{xlsx_path.name}` (saved {saved}, sha256 {sha(xlsx_path.read_bytes())[:12]}). "
        f"Do not edit by hand; edit the workbook and refresh (`/sync-data`).",
        END,
    ]


def write_md(md_path, body, md_rel, xlsx_path, direction):
    lines = body.split("\n")
    text = "\n".join(lines[:1] + stamp_lines(md_rel, xlsx_path, direction) + lines[1:])
    md_path.parent.mkdir(parents=True, exist_ok=True)
    with open(md_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


# ---------------------------------------------------------------- commands
def selected(args):
    names = args.only or list(FILES)
    bad = [n for n in names if n not in FILES]
    if bad:
        sys.exit(f"Unknown name(s): {', '.join(bad)}. Choose from: {', '.join(FILES)}")
    return names


def cmd_to_excel(args):
    state, failed = load_state(), False
    XL_DIR.mkdir(exist_ok=True)
    for name in selected(args):
        md_path, xl_path = MD_DIR / FILES[name], XL_DIR / f"{name}.xlsx"
        st = state.get(name)
        if xl_path.exists() and not args.force:
            if st is None or sha(xl_path.read_bytes()) != st["xlsx_sha"]:
                print(f"SKIP  {name}: workbook changed since last sync (or no sync record). "
                      f"Use to-md to pull Excel changes first, or --force to overwrite the workbook.")
                failed = True
                continue
        body = strip_stamp(md_path.read_text(encoding="utf-8"))
        wb = build_workbook(name, FILES[name], body)
        if args.dry_run:
            print(f"DRY   {name}: would write {xl_path.name}")
            continue
        wb.save(xl_path)
        write_md(md_path, body, FILES[name], xl_path, "to-excel")
        state[name] = {
            "xlsx_sha": sha(xl_path.read_bytes()),
            "md_sha": sha(body),
            "last_sync": now_iso(),
            "direction": "to-excel",
        }
        print(f"OK    {name}: {md_path.relative_to(ROOT)} -> {xl_path.relative_to(ROOT)}")
    if not args.dry_run:
        save_state(state)
    return 1 if failed else 0


def cmd_to_md(args):
    state, failed = load_state(), False
    for name in selected(args):
        md_path, xl_path = MD_DIR / FILES[name], XL_DIR / f"{name}.xlsx"
        if not xl_path.exists():
            print(f"SKIP  {name}: {xl_path.name} not found (run to-excel first)")
            failed = True
            continue
        current = strip_stamp(md_path.read_text(encoding="utf-8")) if md_path.exists() else None
        st = state.get(name)
        if current is not None and not args.force:
            if st is None or sha(current) != st["md_sha"]:
                print(f"SKIP  {name}: the markdown has changed since the last sync "
                      f"(for example an agent edited it). Refreshing would lose those edits.")
                print("      Run `to-excel --force` to push the markdown into Excel, or `to-md --force` to overwrite it.")
                failed = True
                continue
        body = render_md(xl_path)
        if args.dry_run:
            diff = list(difflib.unified_diff((current or "").split("\n"), body.split("\n"),
                                             "current", "from-excel", lineterm="", n=0))
            print(f"DRY   {name}: {'no content change' if not diff else str(len(diff)) + ' diff lines'}")
            for d in diff[:40]:
                print("      " + d)
            continue
        write_md(md_path, body, FILES[name], xl_path, "to-md")
        state[name] = {
            "xlsx_sha": sha(xl_path.read_bytes()),
            "md_sha": sha(body),
            "last_sync": now_iso(),
            "direction": "to-md",
        }
        print(f"OK    {name}: {xl_path.relative_to(ROOT)} -> {md_path.relative_to(ROOT)} (stamped)")
    if not args.dry_run:
        save_state(state)
    return 1 if failed else 0


def cmd_sync(args):
    rc = 0
    for name in selected(args):
        md_path, xl_path = MD_DIR / FILES[name], XL_DIR / f"{name}.xlsx"
        st = load_state().get(name)
        if st is None or not xl_path.exists() or not md_path.exists():
            print(f"SKIP  {name}: no sync record or a file is missing. Run `to-excel` (or `to-md`) once first.")
            rc = 1
            continue
        xe = sha(xl_path.read_bytes()) != st["xlsx_sha"]
        me = sha(strip_stamp(md_path.read_text(encoding="utf-8"))) != st["md_sha"]
        one = argparse.Namespace(only=[name], force=False, dry_run=args.dry_run, prefer=None)
        if not xe and not me:
            print(f"OK    {name}: already in sync, nothing to do")
            continue
        if xe and me:
            if args.prefer == "excel":
                one.force = True
                rc |= cmd_to_md(one)
            elif args.prefer == "markdown":
                one.force = True
                rc |= cmd_to_excel(one)
            else:
                print(f"CONFLICT {name}: both the workbook and the markdown changed since the last sync. "
                      f"Re-run with --prefer excel or --prefer markdown (the other side's changes are overwritten).")
                rc = 1
        elif xe:
            print(f"      {name}: workbook changed -> updating markdown")
            rc |= cmd_to_md(one)
        else:
            print(f"      {name}: markdown changed -> updating workbook")
            rc |= cmd_to_excel(one)
    return rc


def cmd_status(args):
    state = load_state()
    print(f"{'file':26} {'excel edited':13} {'md edited':10} last sync")
    for name in selected(args):
        md_path, xl_path = MD_DIR / FILES[name], XL_DIR / f"{name}.xlsx"
        st = state.get(name)
        if not st:
            print(f"{name:26} {'-':13} {'-':10} never synced")
            continue
        xe = "yes" if not xl_path.exists() or sha(xl_path.read_bytes()) != st["xlsx_sha"] else "no"
        me = "yes" if not md_path.exists() or sha(strip_stamp(md_path.read_text(encoding='utf-8'))) != st["md_sha"] else "no"
        print(f"{name:26} {xe:13} {me:10} {st['last_sync']} ({st['direction']})")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["sync", "to-md", "to-excel", "status"])
    p.add_argument("--only", nargs="+", metavar="NAME", help=f"limit to: {', '.join(FILES)}")
    p.add_argument("--force", action="store_true", help="overwrite even if the target was edited since last sync")
    p.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    p.add_argument("--prefer", choices=["excel", "markdown"], help="with sync: winner when both sides changed")
    args = p.parse_args()
    sys.exit({"sync": cmd_sync, "to-md": cmd_to_md, "to-excel": cmd_to_excel, "status": cmd_status}[args.command](args))


if __name__ == "__main__":
    main()
