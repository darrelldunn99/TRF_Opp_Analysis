"""
populate-account-plan.py

Reads every *-account-plan.json in memory/, writes each account as a row in
Dynatrace-FY27-Account-Plan-Template.xlsx, and records a dated delta in the
"What Changed" column so every monthly run is tracked.

Usage:
    python populate-account-plan.py

On each run the script:
  1. Reads the new JSON from memory/
  2. Reads whatever is already in the Excel row for that account
  3. Computes a field-by-field delta (new vs. prior Excel values)
  4. Prepends a dated change summary to the "What Changed" column
     so the column accumulates the full history of every run
  5. Writes all analysis columns with the new values
  6. Archives a copy of the prior JSON to memory/archive/ before overwriting

Salesforce columns (SFDC Account, IAT, Executive Sponsor, Process,
Renewal Date) are never touched.
"""

import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ── Paths ────────────────────────────────────────────────────────────────────
BASE       = Path(__file__).parent
TEMPLATE   = BASE / "Dynatrace-FY27-Account-Plan-Template.xlsx"
MEMORY_DIR = BASE / "memory"
ARCHIVE_DIR = MEMORY_DIR / "archive"

# ── Column mapping: JSON key → Excel column index (1-based) ──────────────────
COLUMN_MAP = {
    "account_name":             1,
    # 2  SFDC Account            ← Salesforce
    # 3  IAT                     ← Salesforce
    "how_they_make_money":      4,
    "strategic_goals_2026":     5,
    "partner":                  6,
    # 7  Executive Sponsor       ← Salesforce
    "public_vs_private":        8,
    "primary_hyperscaler":      9,
    "consultant_partner":       10,
    "servicenow_customer":      11,
    "top_executives":           12,
    "exec_laddering_steps":     13,
    "incumbent_whitespace":     14,
    "sales_play_ai_workloads":  15,
    "sales_play_cloud_olly":    16,
    "sales_play_log_management":17,
    # 18 Process                 ← Salesforce
    "top_notes":                19,
    # 20 Renewal Date            ← Salesforce
    "it_contacts":              21,
    "ai_owner":                 22,
    "sre_contacts":             23,
    "devops":                   24,
    "app_owners":               25,
    "business_owners":          26,
}

WHAT_CHANGED_COL = 27
SALESFORCE_COLS  = {2, 3, 7, 18, 20}
ANALYSIS_COLS    = set(COLUMN_MAP.values())

# ── Style constants ───────────────────────────────────────────────────────────
HEADER_BG    = "1E3A5F"
HEADER_FONT  = "FFFFFF"
ANALYSIS_BG  = "E8F4FD"
SALESFORCE_BG= "FFF9E6"
CHANGES_BG   = "EDF7ED"

_thin = Side(style="thin", color="CCCCCC")
STD_BORDER = Border(left=_thin, right=_thin, top=_thin, bottom=_thin)

HEADERS = [
    "Account Name", "SFDC Account", "IAT", "How do they make money",
    "Strategic Goals for 2026", "Partner", "Executive Sponsor",
    "Public Vs Private", "Primary Hyperscaler", "Consultant / Partner",
    "ServiceNow Customer", "Top Executives: People",
    "Executive Laddering Steps", "Incumbent/Whitespace",
    "Product 1: Sales Play: AI Workloads",
    "Product 2: Sales Play: Cloud Olly",
    "Product 3: Sales Play: Log Management",
    "Process", "Top Notes", "Renewal Date",
    "IT Contacts", "AI Owner", "SRE Contacts",
    "Devops", "App Owners", "Business Owners",
    "What Changed",
]

COL_WIDTHS = {
    1:18, 2:22, 3:30, 4:35, 5:55, 6:18, 7:20, 8:16, 9:18, 10:20,
    11:22, 12:35, 13:35, 14:40, 15:50, 16:50, 17:50, 18:30, 19:40,
    20:16, 21:30, 22:25, 23:30, 24:25, 25:25, 26:25, 27:45,
}


# ── Delta computation ─────────────────────────────────────────────────────────

# Fields where we parse line-by-line and report added/removed items
_LINE_FIELDS = {
    "top_executives":    "Executives",
    "it_contacts":       "IT Contacts",
    "sre_contacts":      "SRE Contacts",
    "devops":            "DevOps Contacts",
    "app_owners":        "App Owners",
    "business_owners":   "Business Owners",
    "exec_laddering_steps": "Exec Laddering Steps",
}

# Fields where a value change is reported as old → new
_VALUE_FIELDS = {
    "primary_hyperscaler": "Hyperscaler",
    "public_vs_private":   "Public/Private",
    "partner":             "Partner",
    "servicenow_customer": "ServiceNow",
    "ai_owner":            "AI Owner",
    "consultant_partner":  "SI Partner",
}

# Fields where we just flag "Updated" if the content changed
_CONTENT_FIELDS = {
    "strategic_goals_2026":     "Strategic Goals",
    "how_they_make_money":      "Business Model",
    "incumbent_whitespace":     "Incumbent/Whitespace",
    "sales_play_ai_workloads":  "AI Workloads Play",
    "sales_play_cloud_olly":    "Cloud Olly Play",
    "sales_play_log_management":"Log Mgmt Play",
    "top_notes":                "Top Notes",
}


def _lines(text: str) -> set:
    """Split multi-line text into a set of non-empty stripped lines."""
    return {ln.strip() for ln in (text or "").split("\n") if ln.strip()}


def _truncate(items, n=2):
    lst = sorted(items)
    suffix = f" (+{len(lst) - n} more)" if len(lst) > n else ""
    return ", ".join(lst[:n]) + suffix


def compute_delta(old: dict, new: dict, run_date: str, prior_date: str) -> str:
    """
    Compare old (prior Excel values as dict) with new (incoming JSON).
    Returns a dated change-summary string to prepend to the What Changed cell.
    """
    changes = []

    for key, label in _LINE_FIELDS.items():
        old_lines = _lines(old.get(key, ""))
        new_lines = _lines(new.get(key, ""))
        added   = new_lines - old_lines
        removed = old_lines - new_lines
        if added:
            changes.append(f"{label} added: {_truncate(added)}")
        if removed:
            changes.append(f"{label} removed: {_truncate(removed)}")

    for key, label in _VALUE_FIELDS.items():
        ov = (old.get(key) or "").strip()
        nv = (new.get(key) or "").strip()
        if ov != nv and (ov or nv):
            old_disp = f'"{ov}"' if ov else "(blank)"
            new_disp = f'"{nv}"' if nv else "(blank)"
            changes.append(f"{label}: {old_disp} → {new_disp}")

    for key, label in _CONTENT_FIELDS.items():
        ov = (old.get(key) or "").strip()
        nv = (new.get(key) or "").strip()
        if ov != nv:
            changes.append(f"{label}: Updated")

    header = f"[{run_date} vs. {prior_date}]"
    if changes:
        body = "\n".join(f"• {c}" for c in changes)
    else:
        body = "• No changes detected"
    return header + "\n" + body


def first_run_entry(run_date: str) -> str:
    return f"[{run_date} — First run]"


def extract_prior_date(what_changed_text: str) -> str:
    """Pull the date out of the most recent entry header, e.g. '[2026-05-19 — First run]'."""
    m = re.search(r"\[(\d{4}-\d{2}-\d{2})", what_changed_text or "")
    return m.group(1) if m else "unknown"


# ── Excel helpers ─────────────────────────────────────────────────────────────

def _cell_style(cell, col_idx: int):
    cell.font = Font(name="Arial", size=10)
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    cell.border = STD_BORDER
    if col_idx == WHAT_CHANGED_COL:
        cell.fill = PatternFill("solid", fgColor=CHANGES_BG)
    elif col_idx in ANALYSIS_COLS:
        cell.fill = PatternFill("solid", fgColor=ANALYSIS_BG)
    elif col_idx in SALESFORCE_COLS:
        cell.fill = PatternFill("solid", fgColor=SALESFORCE_BG)


def _write_header(ws):
    for i, hdr in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=i, value=hdr)
        cell.font = Font(name="Arial", bold=True, color=HEADER_FONT, size=10)
        cell.fill = PatternFill("solid", fgColor=HEADER_BG)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = STD_BORDER
    ws.row_dimensions[1].height = 36
    for col_idx, width in COL_WIDTHS.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width


def load_or_create_wb():
    if TEMPLATE.exists():
        wb = load_workbook(str(TEMPLATE))
        ws = wb["Account Overview"]
        # Ensure What Changed column header exists
        if ws.cell(row=1, column=WHAT_CHANGED_COL).value != "What Changed":
            cell = ws.cell(row=1, column=WHAT_CHANGED_COL, value="What Changed")
            cell.font = Font(name="Arial", bold=True, color=HEADER_FONT, size=10)
            cell.fill = PatternFill("solid", fgColor=HEADER_BG)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = STD_BORDER
            ws.column_dimensions[get_column_letter(WHAT_CHANGED_COL)].width = 45
        return wb
    wb = Workbook()
    ws = wb.active
    ws.title = "Account Overview"
    _write_header(ws)
    ws.freeze_panes = "B2"
    return wb


def find_row(ws, account_name: str):
    for row in ws.iter_rows(min_row=2, max_col=1):
        v = row[0].value
        if v and v.strip().lower() == account_name.strip().lower():
            return row[0].row
    return None


def next_empty_row(ws) -> int:
    for row in ws.iter_rows(min_row=2, max_col=1):
        if not row[0].value:
            return row[0].row
    return ws.max_row + 1


def read_existing_row(ws, row_num: int) -> dict:
    """Read current cell values for all analysis columns into a dict."""
    col_to_key = {v: k for k, v in COLUMN_MAP.items()}
    data = {}
    for col_idx, key in col_to_key.items():
        cell = ws.cell(row=row_num, column=col_idx)
        data[key] = cell.value or ""
    return data


def write_row(ws, data: dict, row_num: int, what_changed: str):
    for key, col_idx in COLUMN_MAP.items():
        cell = ws.cell(row=row_num, column=col_idx, value=data.get(key, ""))
        _cell_style(cell, col_idx)

    # What Changed column
    wc_cell = ws.cell(row=row_num, column=WHAT_CHANGED_COL, value=what_changed)
    _cell_style(wc_cell, WHAT_CHANGED_COL)

    # Style untouched Salesforce columns
    for col_idx in SALESFORCE_COLS:
        cell = ws.cell(row=row_num, column=col_idx)
        if not cell.border or cell.border.left.style is None:
            _cell_style(cell, col_idx)

    ws.row_dimensions[row_num].height = 100


# ── Archive helper ────────────────────────────────────────────────────────────

def archive_json(json_path: Path, run_date: str):
    ARCHIVE_DIR.mkdir(exist_ok=True)
    stem = json_path.stem  # e.g. "publix-account-plan"
    dest = ARCHIVE_DIR / f"{stem}-{run_date}.json"
    shutil.copy2(str(json_path), str(dest))


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    plans = []
    for f in sorted(MEMORY_DIR.glob("*-account-plan.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            if data.get("account_name"):
                plans.append((f, data))
            else:
                print(f"  SKIP {f.name} — missing account_name")
        except json.JSONDecodeError as e:
            print(f"  ERROR {f.name} — {e}")

    if not plans:
        print("No *-account-plan.json files found in memory/. Nothing to do.")
        sys.exit(0)

    wb = load_or_create_wb()
    ws = wb["Account Overview"]
    today = date.today().isoformat()
    added = updated = 0

    for json_path, new_data in plans:
        account_name = new_data["account_name"]
        existing_row = find_row(ws, account_name)

        if existing_row:
            # Read prior values, compute delta, archive old JSON
            prior_data = read_existing_row(ws, existing_row)
            prior_wc   = ws.cell(row=existing_row, column=WHAT_CHANGED_COL).value or ""
            prior_date = extract_prior_date(prior_wc)

            delta_entry   = compute_delta(prior_data, new_data, today, prior_date)
            # Prepend new entry; keep full history
            new_wc = delta_entry + ("\n\n" + prior_wc if prior_wc else "")

            archive_json(json_path, today)
            write_row(ws, new_data, existing_row, new_wc)
            print(f"  UPDATED row {existing_row}: {account_name}  (delta recorded)")
            updated += 1
        else:
            new_wc = first_run_entry(today)
            new_row = next_empty_row(ws)
            write_row(ws, new_data, new_row, new_wc)
            print(f"  ADDED   row {new_row}: {account_name}  (first run)")
            added += 1

    wb.save(str(TEMPLATE))
    print(f"\nDone — {added} added, {updated} updated.")
    print(f"Saved: {TEMPLATE}")
    if (ARCHIVE_DIR).exists():
        archives = list(ARCHIVE_DIR.glob("*.json"))
        if archives:
            print(f"Archived {len(archives)} prior version(s) in memory/archive/")


if __name__ == "__main__":
    main()
