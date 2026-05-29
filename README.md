# Dynatrace Account Analysis Engine

> A research and conversation-prep toolkit that turns public intelligence about any prospect or customer into a prioritized list of Dynatrace opportunities — in one conversation with Claude.

**Who it's for:** AEs and SEs preparing for a first call, a QBR, or an expansion conversation.

**What it produces:** A Top 5 Opportunity brief for the account team, with evidence, talking points, personas, and a ready-to-use conversation opener — specific to that company.

## Table of Contents

- [What's in This Folder](#whats-in-this-folder)
- [Setup](#setup)
- [Running Your First Analysis](#running-your-first-analysis)
- [Saving Your Results](#saving-your-results)
- [Monthly Refresh](#monthly-refresh)
- [Return Visit — Change Detection](#return-visit--change-detection)
- [Add-Ons](#add-ons--customize-the-analysis)
- [Claude Code vs M365 Copilot](#claude-code-vs-m365-copilot)
- [Tips for Best Results](#tips-for-best-results)
- [Folder Structure Reference](#folder-structure-reference)

## What's in This Folder

| File | What It Is |
|------|------------|
| `easy-button-prompt.md` | **Start here (Claude Code).** One prompt that runs the full analysis in a single conversation turn. |
| `easy-button-prompt-copilot.md` | **Start here (M365 Copilot / ChatGPT).** Same prompt, adapted for Copilot — no filesystem references. |
| `dynatrace-company-analysis-prompts.md` | The same workflow broken into 9 individual prompts, if you prefer to run it step by step. |
| `company-analysis-playbook.md` | The methodology behind the prompts — where to look, what signals mean, discovery questions. Read this once to understand what the system is doing. |
| `COPILOT-SETUP.md` | **M365 Copilot users: read this first.** Step-by-step guide to upload the toolkit to SharePoint, install the Office Script, and build the Power Automate flow. |
| `office-scripts/PopulateAccountPlan.ts` | Office Script (TypeScript) that runs inside Excel Online. Installed once; called automatically by Power Automate when a JSON is saved to SharePoint. |
| `Dynatrace-Account-Analysis-Engine.pptx` | Presentation version of the toolkit for sharing with your team or manager. |
| `Dynatrace-FY27-Account-Plan-Template.xlsx` | Blank account plan spreadsheet. Copy one row per account. Blue cells = filled by the analysis; yellow cells = filled from Salesforce. |
| `populate-account-plan.py` | Python script (Claude Code path). Reads `memory/*-account-plan.json` files and writes each account into the spreadsheet with delta detection. |
| `Briefings/` | Finished briefing documents from past analyses. Use these as examples of what the output looks like. |
| `memory/` | Account snapshots. When you run an analysis, save the output JSON here. On the next run, the system automatically detects what has changed. |

## Setup

### Claude Code (recommended)

1. **Copy this folder to your machine.** You can name it whatever you want — the system uses relative paths.
2. **Open Claude Code.** Full experience, including automatic change detection against saved snapshots and one-command Excel population.
3. **That's it.** No configuration required.

### M365 Copilot

See **[COPILOT-SETUP.md](COPILOT-SETUP.md)** for the full setup guide. Summary:

1. Download / extract this toolkit folder to your machine (Desktop, Documents, OneDrive — anywhere).
2. Upload `Dynatrace-FY27-Account-Plan-Template.xlsx` to your OneDrive and open it in Excel Online.
3. Install the Office Script from `office-scripts/PopulateAccountPlan.ts` into the Excel file (one-time, ~5 minutes).
4. Run the analysis in M365 Copilot using `easy-button-prompt-copilot.md`, save the JSON output locally, then run the Office Script in Excel Online and paste the JSON as the parameter.

No SharePoint, no Power Automate, no Python required.

## Running Your First Analysis

### The Easy Button — Claude Code

1. Open `easy-button-prompt.md`
2. Copy the full prompt inside the code block
3. Replace every instance of `[COMPANY NAME]` with your target account
   - For common names, add context: *"Publix Super Markets, the employee-owned grocery chain headquartered in Lakeland, Florida"*
4. Paste into a new Claude conversation and send
5. Claude will work through all 10 research and analysis steps and deliver your **Top 5 Opportunities** and account plan JSON at the end

> [!NOTE]
> The full analysis takes 5–10 minutes. Don't interrupt mid-run — Claude is building context across all 10 steps.

### The Easy Button — M365 Copilot

1. Open `easy-button-prompt-copilot.md` from your local toolkit folder
2. Copy the full prompt inside the code block
3. Replace every instance of `[COMPANY NAME]` with your target account
4. Paste into M365 Copilot (BizChat, Copilot in Teams, or any Copilot surface) and send
5. After Step 10 outputs the JSON: save it locally to `memory/[company-slug]-account-plan.json`, then open your Excel file in Excel Online, click Automate → My Scripts → run **PopulateAccountPlan**, and paste the JSON as the parameter

### Step-by-Step (optional)

If you prefer to review and adjust between steps, use `dynatrace-company-analysis-prompts.md`. Run all 8 prompts in the **same conversation** — context compounds across steps, and starting a new chat means starting over.

## Saving Your Results

### Save the Account Snapshot (for change detection)

At the end of the analysis, ask Claude:

> *"Please produce a JSON snapshot of this analysis in the same format as a prior account snapshot, suitable for saving to memory/[company-slug]-snapshot.json. Include: account name, HQ, analysis date, company profile, observability stack, active job postings, named contacts, top 5 opportunities, watch list, SEC risk language, and sources used."*

Save the output as a `.json` file in your `memory/` folder. Use a simple slug for the filename:

- `publix-snapshot.json`
- `hertz-snapshot.json`
- `raymond-james-snapshot.json`

### Populate the Account Plan

After completing the analysis, the account plan spreadsheet is populated automatically — no copy-paste required.

**Step 1 — Generate the JSON**

In the easy-button, include **Step 10** at the end of the prompt. In the step-by-step workflow, run **Prompt 9** after Prompt 8. Claude outputs a single JSON object for the account.

**Step 2 — Save the JSON**

Save the JSON output as `memory/[company-slug]-account-plan.json` (e.g. `memory/publix-account-plan.json`).

**Step 3 — Run the script**

```bash
python populate-account-plan.py
```

The script reads every `*-account-plan.json` file in `memory/`, finds or creates a row for each account in `Dynatrace-FY27-Account-Plan-Template.xlsx`, and writes all analysis-generated columns automatically. Run it again after any update — it overwrites the existing row in place.

**What gets filled vs. what doesn't**

**Blue cells** in the template are written by the script (all 20 analysis columns). **Yellow cells** — SFDC Account, IAT, Executive Sponsor, Process, Renewal Date — come from Salesforce and stay blank for you to fill manually. **Green cells** (the "What Changed" column) are managed automatically by the script. See the **Legend** sheet in the template for the full column-by-column guide.

### Save the Briefing

Ask Claude to produce a briefing document for any of the focus areas:

> *"Please produce a Logs Observability briefing for [COMPANY NAME] suitable for sharing with the account team. Format it for a Word document."*

Save the output to your `Briefings/` folder.

## Monthly Refresh

Run the same process every month (or whenever you want to refresh an account):

1. Re-run the analysis for the account, generate a new JSON with Step 10 / Prompt 9
2. Save it to `memory/[company-slug]-account-plan.json` (overwrite the previous file)
3. Run `python populate-account-plan.py`

On each refresh the script:

- **Detects what changed** by comparing the new JSON against what's already in the Excel row
- **Records the delta** in the "What Changed" column with a date header (e.g. `[2026-06-15 vs. 2026-05-19]`)
- **Stacks entries** so the column builds a full history — most recent change at the top
- **Archives the prior JSON** to `memory/archive/[slug]-account-plan-[date].json` before overwriting

The "What Changed" column tracks:

- New or removed contacts (IT, SRE, DevOps, App Owners, Executives)
- Shifts in hyperscaler, partner, or ServiceNow status
- Updates to any of the three Sales Play columns, Strategic Goals, Top Notes, or Incumbent/Whitespace
- If nothing changed: records "No changes detected" with the date

## Return Visit — Change Detection

When you analyze an account you've looked at before, the system will automatically detect what has changed since your last analysis: new job postings, filled roles, new SEC disclosures, and priority shifts.

### In Claude Code

The snapshot is picked up automatically if it exists in your `memory/` folder. Just run the easy-button prompt as normal.

### In Claude.ai (browser)

Before sending the easy-button prompt, paste your prior snapshot into the conversation:

> *"Here is the prior analysis snapshot for [COMPANY NAME]. Use this for change detection when you reach Step 9."*
> *(paste the contents of memory/[company-slug]-snapshot.json)*

Then paste the easy-button prompt and send both together.

## Add-Ons — Customize the Analysis

Add any of these lines to the easy-button prompt before sending:

**Existing Dynatrace customer:**

> *"[COMPANY NAME] is an existing Dynatrace customer. Also identify their known use cases, any public case studies, and expansion whitespace."*

**Competitive situation:**

> *"[COMPANY NAME] appears to be running [Splunk / Datadog / New Relic]. Emphasize displacement talking points for that vendor."*

**You have internal intel:**

> *"Additional context from our team: [paste Salesforce notes, prior call notes, partner intel, etc.]"*

## Claude Code vs M365 Copilot

| | Claude Code | M365 Copilot |
|--|--|--|
| **Prompt file** | `easy-button-prompt.md` | `easy-button-prompt-copilot.md` |
| **Setup** | Extract zip, open Claude | Extract zip, upload Excel to OneDrive, install Office Script (see `COPILOT-SETUP.md`) |
| **Change detection** | Automatic — reads local `memory/` folder | Paste prior JSON at top of Copilot conversation manually |
| **Populate Excel** | `python populate-account-plan.py` | Run Office Script in Excel Online, paste JSON as parameter |
| **Works without Python** | No | Yes |
| **Requires SharePoint** | No | No |

Both paths write to the same Excel template and produce identical output.

## Tips for Best Results

**Name the company precisely.** Claude searches the web for public intelligence. Vague company names return vague results. Add industry and city if there's any ambiguity.

**One conversation, all steps.** Never start a new chat mid-workflow. Each step builds on the last.

**Push back on weak evidence.** If a Confidence level comes back Low, ask: *"Is there stronger evidence for this initiative, or should we replace it with something better-supported?"*

**Refresh high-priority accounts every 60–90 days.** Job postings change, roles get filled, new SEC filings drop. The change detection in Step 9 is most valuable when you run it on a cadence.

**Layer in what you know.** Public research finds what the company publishes. Add internal context from Salesforce, prior call notes, or partner conversations before running Step 7 (Conversation Prep) — that's where it has the most impact.

## Folder Structure Reference

```text
YourFolderName/
├── README.md                                    ← You are here
├── easy-button-prompt.md                        ← Start here (Claude Code)
├── easy-button-prompt-copilot.md                ← Start here (M365 Copilot / ChatGPT)
├── COPILOT-SETUP.md                             ← M365 Copilot setup guide (SharePoint + Power Automate)
├── dynatrace-company-analysis-prompts.md        ← Step-by-step version (9 prompts)
├── company-analysis-playbook.md                 ← Methodology reference
├── Dynatrace-Account-Analysis-Engine.pptx       ← Presentation version
├── Dynatrace-FY27-Account-Plan-Template.xlsx    ← Account plan spreadsheet (auto-populated)
├── populate-account-plan.py                     ← Claude Code: writes memory/*-account-plan.json into the spreadsheet
├── office-scripts/
│   └── PopulateAccountPlan.ts                   ← Copilot: Office Script for Excel Online (install once)
├── Briefings/
│   ├── CompanyName_FocusArea_Briefing.docx
│   └── ...
└── memory/
    ├── account-snapshot-template.json           ← Copy this to start a new account record
    ├── publix-snapshot.json                     ← Change-detection snapshot (for Step 9)
    ├── publix-account-plan.json                 ← Account plan data (current version)
    └── archive/
        └── publix-account-plan-2026-05-19.json  ← Prior versions, auto-archived on each run
```

---

*Dynatrace Sales Enablement — For internal use only*
