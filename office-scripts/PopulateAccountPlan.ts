/**
 * PopulateAccountPlan.ts — Office Script for Excel Online
 *
 * Called by the Power Automate flow whenever a new *-account-plan.json
 * is saved to the SharePoint memory/ folder. Writes the account data into
 * the correct row and columns of Dynatrace-FY27-Account-Plan-Template.xlsx,
 * computes a delta vs. the prior values, and updates the What Changed column.
 *
 * HOW TO INSTALL:
 *   1. Open Dynatrace-FY27-Account-Plan-Template.xlsx in Excel Online
 *   2. Automate tab → New Script
 *   3. Delete the default code, paste this entire file
 *   4. Rename the script to "PopulateAccountPlan"
 *   5. Save — the script is now available to Power Automate
 */

// ── Column mapping (1-based, matches the 27-column template) ────────────────
const COLUMN_MAP: Record<string, number> = {
  account_name:             1,
  // 2  SFDC Account          ← Salesforce — never touched
  // 3  IAT                   ← Salesforce — never touched
  how_they_make_money:      4,
  strategic_goals_2026:     5,
  partner:                  6,
  // 7  Executive Sponsor     ← Salesforce — never touched
  public_vs_private:        8,
  primary_hyperscaler:      9,
  consultant_partner:       10,
  servicenow_customer:      11,
  top_executives:           12,
  exec_laddering_steps:     13,
  incumbent_whitespace:     14,
  sales_play_ai_workloads:  15,
  sales_play_cloud_olly:    16,
  sales_play_log_management:17,
  // 18 Process               ← Salesforce — never touched
  top_notes:                19,
  // 20 Renewal Date          ← Salesforce — never touched
  it_contacts:              21,
  ai_owner:                 22,
  sre_contacts:             23,
  devops:                   24,
  app_owners:               25,
  business_owners:          26,
};

const WHAT_CHANGED_COL = 27; // 1-based

// ── Fields used for line-by-line diff (added/removed items) ─────────────────
const LINE_DIFF_FIELDS: Record<string, string> = {
  top_executives:       "Executives",
  it_contacts:          "IT Contacts",
  sre_contacts:         "SRE Contacts",
  devops:               "DevOps Contacts",
  app_owners:           "App Owners",
  business_owners:      "Business Owners",
  exec_laddering_steps: "Exec Laddering Steps",
};

// ── Fields where we report old → new value ───────────────────────────────────
const VALUE_DIFF_FIELDS: Record<string, string> = {
  primary_hyperscaler: "Hyperscaler",
  public_vs_private:   "Public/Private",
  partner:             "Partner",
  servicenow_customer: "ServiceNow",
  ai_owner:            "AI Owner",
  consultant_partner:  "SI Partner",
};

// ── Fields where we just flag "Updated" ──────────────────────────────────────
const CONTENT_DIFF_FIELDS: Record<string, string> = {
  strategic_goals_2026:      "Strategic Goals",
  how_they_make_money:       "Business Model",
  incumbent_whitespace:      "Incumbent/Whitespace",
  sales_play_ai_workloads:   "AI Workloads Play",
  sales_play_cloud_olly:     "Cloud Olly Play",
  sales_play_log_management: "Log Mgmt Play",
  top_notes:                 "Top Notes",
};

// ── Helpers ──────────────────────────────────────────────────────────────────

function toLineSet(text: string): Set<string> {
  const s = new Set<string>();
  for (const line of text.split("\n")) {
    const t = line.trim();
    if (t) s.add(t);
  }
  return s;
}

function truncate(items: string[], n = 2): string {
  const sorted = [...items].sort();
  const extra = sorted.length > n ? ` (+${sorted.length - n} more)` : "";
  return sorted.slice(0, n).join(", ") + extra;
}

function extractPriorDate(whatChangedText: string): string {
  const m = whatChangedText.match(/\[(\d{4}-\d{2}-\d{2})/);
  return m ? m[1] : "unknown";
}

function todayISO(): string {
  return new Date().toISOString().split("T")[0];
}

function computeDelta(
  oldValues: Record<string, string>,
  newData: Record<string, string>,
  runDate: string,
  priorDate: string
): string {
  const changes: string[] = [];

  for (const [key, label] of Object.entries(LINE_DIFF_FIELDS)) {
    const oldSet = toLineSet(oldValues[key] ?? "");
    const newSet = toLineSet(newData[key] ?? "");
    const added   = [...newSet].filter(x => !oldSet.has(x));
    const removed = [...oldSet].filter(x => !newSet.has(x));
    if (added.length)   changes.push(`${label} added: ${truncate(added)}`);
    if (removed.length) changes.push(`${label} removed: ${truncate(removed)}`);
  }

  for (const [key, label] of Object.entries(VALUE_DIFF_FIELDS)) {
    const ov = (oldValues[key] ?? "").trim();
    const nv = (newData[key] ?? "").trim();
    if (ov !== nv && (ov || nv)) {
      const oldDisp = ov ? `"${ov}"` : "(blank)";
      const newDisp = nv ? `"${nv}"` : "(blank)";
      changes.push(`${label}: ${oldDisp} → ${newDisp}`);
    }
  }

  for (const [key, label] of Object.entries(CONTENT_DIFF_FIELDS)) {
    const ov = (oldValues[key] ?? "").trim();
    const nv = (newData[key] ?? "").trim();
    if (ov !== nv) changes.push(`${label}: Updated`);
  }

  const header = `[${runDate} vs. ${priorDate}]`;
  const body   = changes.length
    ? changes.map(c => `• ${c}`).join("\n")
    : "• No changes detected";
  return `${header}\n${body}`;
}

// ── Main entry point (called by Power Automate) ───────────────────────────────

function main(workbook: ExcelScript.Workbook, accountPlanJson: string): string {
  const data: Record<string, string> = JSON.parse(accountPlanJson);
  const accountName = (data["account_name"] ?? "").trim();

  if (!accountName) {
    return "ERROR: account_name is missing from the JSON.";
  }

  const sheet = workbook.getWorksheet("Account Overview");
  if (!sheet) {
    return "ERROR: Sheet 'Account Overview' not found.";
  }

  const today = todayISO();

  // ── Find existing row ──────────────────────────────────────────────────────
  const usedRange = sheet.getUsedRange();
  const rowCount  = usedRange ? usedRange.getRowCount() : 1;
  let targetRow   = -1; // 1-based

  for (let r = 2; r <= rowCount; r++) {
    const cellVal = sheet.getCell(r - 1, 0).getValue(); // getCell is 0-indexed
    if (
      typeof cellVal === "string" &&
      cellVal.trim().toLowerCase() === accountName.toLowerCase()
    ) {
      targetRow = r;
      break;
    }
  }

  const isNew = targetRow === -1;
  if (isNew) {
    targetRow = rowCount + 1;
  }

  // ── Compute delta ──────────────────────────────────────────────────────────
  let whatChanged: string;

  if (!isNew) {
    // Read prior cell values for delta comparison
    const priorValues: Record<string, string> = {};
    for (const [key, col] of Object.entries(COLUMN_MAP)) {
      const v = sheet.getCell(targetRow - 1, col - 1).getValue();
      priorValues[key] = typeof v === "string" ? v : String(v ?? "");
    }

    const priorWC    = sheet.getCell(targetRow - 1, WHAT_CHANGED_COL - 1).getValue();
    const priorWCStr = typeof priorWC === "string" ? priorWC : "";
    const priorDate  = extractPriorDate(priorWCStr);

    const deltaEntry = computeDelta(priorValues, data, today, priorDate);
    whatChanged = priorWCStr
      ? deltaEntry + "\n\n" + priorWCStr
      : deltaEntry;
  } else {
    whatChanged = `[${today} — First run]`;
  }

  // ── Write analysis columns ─────────────────────────────────────────────────
  for (const [key, col] of Object.entries(COLUMN_MAP)) {
    sheet.getCell(targetRow - 1, col - 1).setValue(data[key] ?? "");
  }

  // ── Write What Changed ─────────────────────────────────────────────────────
  sheet.getCell(targetRow - 1, WHAT_CHANGED_COL - 1).setValue(whatChanged);

  return isNew
    ? `SUCCESS: Added new row ${targetRow} for "${accountName}".`
    : `SUCCESS: Updated row ${targetRow} for "${accountName}" — delta recorded.`;
}
