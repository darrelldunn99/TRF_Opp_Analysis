# Copilot Setup Guide
## Running the Dynatrace Account Analysis Engine with M365 Copilot — Local Folder Edition

This guide is for AEs who want to use **Microsoft 365 Copilot** (instead of Claude Code) and don't have access to SharePoint or Power Automate. Everything runs from a downloaded copy of the toolkit on your machine, plus Excel Online for spreadsheet population. No Python required.

---

## What You Need

- The toolkit folder downloaded to your machine (zip extracted anywhere — Desktop, Documents, OneDrive, wherever)
- An M365 license that includes **Copilot** and **Excel Online**
- A web browser

That's it. No SharePoint site, no Power Automate flows, no admin work.

---

## One-Time Setup — 5 Minutes

You install the Office Script into your copy of the Excel file once. After that, every account analysis is just three steps: run the prompt, save the JSON, paste it into the script.

### Step 1 — Upload the Excel template to OneDrive

1. Open **OneDrive** in your browser (onedrive.live.com or the OneDrive icon in M365).
2. Drag **`Dynatrace-FY27-Account-Plan-Template.xlsx`** from your toolkit folder into OneDrive (or click **Upload** → **Files**).
3. Click the file to open it in **Excel Online**.

> Why OneDrive? Office Scripts only work in Excel Online, not the desktop app. OneDrive is the simplest way to get the file into Excel Online without needing a SharePoint site.

### Step 2 — Install the Office Script

The Office Script handles row-finding, delta detection, and the What Changed column. You install it once into your Excel file and it stays there.

1. With the Excel file open in Excel Online, click the **Automate** tab in the ribbon.
2. Click **New Script**.
3. Delete all the default code in the editor.
4. Open **`office-scripts/PopulateAccountPlan.ts`** from your local toolkit folder in any text editor (Notepad works fine).
5. Copy the entire contents and paste into the Office Script editor.
6. Click **Save** and name the script **PopulateAccountPlan**.
7. Close the script editor.

The script is now stored inside your Excel file. You don't need to reinstall it on future runs.

---

## Running an Analysis — Every Account

### Step 1 — Run the prompt in M365 Copilot

1. Open **`easy-button-prompt-copilot.md`** from your local toolkit folder.
2. Copy the full prompt inside the code block.
3. Replace every instance of `[COMPANY NAME]` with your target account.
4. **Return visit only:** open the prior `memory/[company-slug]-account-plan.json` from your local folder, copy its contents, and paste it at the very top of your message before the prompt — Copilot uses it for change detection in Step 9.
5. Open **M365 Copilot** (BizChat at microsoft365.com/copilot, or Copilot in Teams). Paste your message and send.
6. Wait 5–10 minutes for Steps 1–10 to complete.

### Step 2 — Save the JSON output locally

After Step 10 outputs the JSON:

1. Copy the raw JSON from Copilot's response.
2. Open your local toolkit folder → `memory/` subfolder.
3. Create a new file named `[company-slug]-account-plan.json`
   - Examples: `disney-account-plan.json`, `southern-company-account-plan.json`
4. Paste the JSON as the file content and save.

> Saving the JSON locally isn't required to populate Excel — it's required for **change detection on your next run**. The JSON file is your snapshot of this run. On the next refresh, you'll paste this JSON back into Copilot for Step 9 to compute the delta.

### Step 3 — Populate the Excel spreadsheet

1. Open your Excel file in **Excel Online** (the one you uploaded to OneDrive).
2. Click the **Automate** tab.
3. Under **My Scripts** (or **All Scripts**), find **PopulateAccountPlan**.
4. Click **Run** — a side panel opens prompting for the `accountPlanJson` parameter.
5. **Paste the JSON content** (copied from Copilot in Step 1, or from the file you saved in Step 2) into the parameter field.
6. Click **Run**.

The script:
- Finds the row for this account (or creates a new row if it's new)
- Writes all 20 analysis columns
- Computes a delta against the prior values
- Prepends a dated entry to the What Changed column

A success message appears: *"SUCCESS: Updated row N for [account name] — delta recorded."*

---

## Returning Accounts — Monthly Refresh

The process is identical for a monthly refresh:

1. Re-run the analysis in M365 Copilot (paste the prior JSON snapshot at the top for change detection in Step 9).
2. Copy the new Step 10 JSON.
3. **Overwrite** the local `memory/[company-slug]-account-plan.json` with the new JSON.
4. Run the Office Script in Excel Online and paste the new JSON as the parameter.

The script reads the prior Excel row values, computes a delta, and prepends a new dated entry to the What Changed column. The column stacks entries with the most recent at the top — building a full history of every monthly run.

---

## Troubleshooting

**The Automate tab isn't showing in Excel**
- You're probably using the desktop app — Office Scripts only work in **Excel Online** (browser). Re-open the file from OneDrive.

**Office Script errors when running**
- Open the script in Excel Online → Automate → My Scripts → Edit. Look at the error message at the bottom of the editor.
- Confirm the sheet is named exactly `Account Overview`.
- Make sure the JSON you pasted is valid — no trailing commas, properly closed braces. Paste it into [jsonlint.com](https://jsonlint.com) to validate.

**Script runs but writes to wrong row / no row**
- The script matches on `account_name` (case-insensitive). Make sure the name in your JSON matches what's already in the spreadsheet, including spaces and punctuation.

**JSON output from Copilot has markdown fences around it**
- Some Copilot surfaces wrap code blocks in ```` ```json ```` fences. Remove them before saving — the file must start with `{` and end with `}`.

**Can't find PopulateAccountPlan in My Scripts**
- The script is stored *inside the Excel file*, not your account. If you opened a different copy of the template, install the script in that copy too. Or always run the same OneDrive copy.

---

## Two Workflows Compared

| | Claude Code | M365 Copilot |
|--|--|--|
| **Run analysis** | Easy Button prompt in Claude Code | Easy Button (Copilot edition) in M365 Copilot |
| **Save JSON** | Save to local `memory/` folder | Save to local `memory/` folder |
| **Populate Excel** | `python populate-account-plan.py` | Office Script in Excel Online (manual paste) |
| **Change detection** | Automatic (reads local filesystem) | Paste prior JSON into Copilot conversation |
| **Requires Python** | Yes | No |
| **Where Excel lives** | Local file | OneDrive + Excel Online |

Both paths write to the same Excel template and produce identical output.

---

*Dynatrace Sales Enablement | For internal use only*
