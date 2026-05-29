"""
build-guide-pdf.py
Generates: Dynatrace-Account-Analysis-Engine-Getting-Started.pdf
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak
)
from reportlab.platypus import ListFlowable, ListItem
from reportlab.lib.colors import HexColor
import os

# ── Brand colors ─────────────────────────────────────────────────────────────
NAVY    = HexColor("#1E3A5F")
TEAL    = HexColor("#0076B6")    # Dynatrace blue
LTBLUE  = HexColor("#E8F4FD")
LTYELLOW= HexColor("#FFF9E6")
LTGREEN = HexColor("#EDF7ED")
LTGRAY  = HexColor("#F5F5F5")
MIDGRAY = HexColor("#AAAAAA")
DARKGRAY= HexColor("#444444")
WHITE   = colors.white

OUT = os.path.join(os.path.dirname(__file__),
                   "Dynatrace-Account-Analysis-Engine-Getting-Started.pdf")

# ── Page layout ───────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    OUT,
    pagesize=letter,
    leftMargin=0.75*inch, rightMargin=0.75*inch,
    topMargin=0.6*inch,   bottomMargin=0.7*inch,
    title="Dynatrace Account Analysis Engine — Getting Started Guide",
    author="Dynatrace Sales Enablement",
)

W = letter[0] - 1.5*inch   # usable width

# ── Styles ────────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

cover_title = S("CoverTitle",
    fontName="Helvetica-Bold", fontSize=26, leading=32,
    textColor=WHITE, alignment=TA_LEFT, spaceAfter=6)

cover_sub = S("CoverSub",
    fontName="Helvetica", fontSize=13, leading=18,
    textColor=HexColor("#CCE4F5"), alignment=TA_LEFT, spaceAfter=0)

cover_meta = S("CoverMeta",
    fontName="Helvetica", fontSize=10, leading=14,
    textColor=HexColor("#99C8E8"), alignment=TA_LEFT)

h1 = S("H1",
    fontName="Helvetica-Bold", fontSize=16, leading=20,
    textColor=NAVY, spaceBefore=18, spaceAfter=6,
    borderPad=0)

h2 = S("H2",
    fontName="Helvetica-Bold", fontSize=12, leading=16,
    textColor=TEAL, spaceBefore=14, spaceAfter=4)

h3 = S("H3",
    fontName="Helvetica-Bold", fontSize=10, leading=14,
    textColor=NAVY, spaceBefore=8, spaceAfter=3)

body = S("Body",
    fontName="Helvetica", fontSize=10, leading=15,
    textColor=DARKGRAY, spaceAfter=4, alignment=TA_JUSTIFY)

body_left = S("BodyLeft",
    fontName="Helvetica", fontSize=10, leading=15,
    textColor=DARKGRAY, spaceAfter=4, alignment=TA_LEFT)

small = S("Small",
    fontName="Helvetica", fontSize=9, leading=13,
    textColor=DARKGRAY, spaceAfter=2)

small_bold = S("SmallBold",
    fontName="Helvetica-Bold", fontSize=9, leading=13,
    textColor=DARKGRAY, spaceAfter=2)

code = S("Code",
    fontName="Courier", fontSize=9, leading=13,
    textColor=HexColor("#1a1a2e"), backColor=LTGRAY,
    spaceAfter=2)

callout = S("Callout",
    fontName="Helvetica", fontSize=9.5, leading=14,
    textColor=HexColor("#0D3B6E"), backColor=LTBLUE,
    borderPad=6, spaceAfter=4, leftIndent=8)

tip_style = S("Tip",
    fontName="Helvetica", fontSize=9.5, leading=14,
    textColor=HexColor("#1B4A1B"), backColor=LTGREEN,
    borderPad=6, spaceAfter=4, leftIndent=8)

step_num = S("StepNum",
    fontName="Helvetica-Bold", fontSize=18, leading=22,
    textColor=TEAL, alignment=TA_CENTER)

step_title = S("StepTitle",
    fontName="Helvetica-Bold", fontSize=11, leading=15,
    textColor=NAVY)

footer_style = S("Footer",
    fontName="Helvetica", fontSize=8, leading=10,
    textColor=MIDGRAY, alignment=TA_CENTER)

# ── Helper builders ───────────────────────────────────────────────────────────

def hr(color=MIDGRAY, thickness=0.5):
    return HRFlowable(width="100%", thickness=thickness, color=color,
                      spaceAfter=4, spaceBefore=4)

def spacer(h=0.1):
    return Spacer(1, h*inch)

def bullet_list(items, style=small, bullet_color=TEAL, indent=18):
    out = []
    for item in items:
        if isinstance(item, str):
            out.append(Paragraph(f"<bullet color='#{TEAL.hexval()[2:]}'>•</bullet>&nbsp;{item}",
                style))
        else:
            out.append(item)
    return out

def numbered_list(items, style=small):
    rows = []
    for i, item in enumerate(items, 1):
        rows.append(
            Table([[Paragraph(f"<b>{i}</b>", S(f"NL{i}", fontName="Helvetica-Bold",
                        fontSize=10, leading=14, textColor=TEAL, alignment=TA_CENTER)),
                    Paragraph(item, style)]],
                colWidths=[0.3*inch, W-0.3*inch],
                style=TableStyle([
                    ("VALIGN", (0,0), (-1,-1), "TOP"),
                    ("LEFTPADDING", (0,0), (-1,-1), 0),
                    ("RIGHTPADDING", (0,0), (-1,-1), 0),
                    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
                    ("TOPPADDING", (0,0), (-1,-1), 2),
                ]))
        )
    return rows

def step_box(num, title, desc):
    inner = Table([[
        Paragraph(str(num), step_num),
        [Paragraph(title, step_title), Paragraph(desc, small)]
    ]], colWidths=[0.55*inch, W-0.55*inch],
    style=TableStyle([
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("BACKGROUND", (0,0), (0,0), LTBLUE),
        ("BACKGROUND", (1,0), (1,0), WHITE),
        ("BOX", (0,0), (-1,-1), 0.8, TEAL),
        ("LINEAFTER", (0,0), (0,0), 0.5, TEAL),
        ("LEFTPADDING", (0,0), (0,0), 4),
        ("RIGHTPADDING", (0,0), (0,0), 4),
        ("LEFTPADDING", (1,0), (1,0), 10),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    return KeepTogether([inner, spacer(0.05)])

def section_header(title, number=None):
    label = f"{number}.  {title}" if number else title
    t = Table([[Paragraph(label, S("SH", fontName="Helvetica-Bold", fontSize=13,
                    leading=17, textColor=WHITE))
               ]], colWidths=[W],
        style=TableStyle([
            ("BACKGROUND", (0,0), (-1,-1), NAVY),
            ("LEFTPADDING", (0,0), (-1,-1), 10),
            ("TOPPADDING", (0,0), (-1,-1), 7),
            ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ]))
    return KeepTogether([spacer(0.08), t, spacer(0.06)])

def path_header(letter, title, subtitle):
    t = Table([[
        Paragraph(letter, S("PL", fontName="Helvetica-Bold", fontSize=22,
                    leading=26, textColor=WHITE, alignment=TA_CENTER)),
        [Paragraph(title, S("PT", fontName="Helvetica-Bold", fontSize=13,
                    leading=17, textColor=WHITE)),
         Paragraph(subtitle, S("PS", fontName="Helvetica", fontSize=10,
                    leading=14, textColor=HexColor("#CCE4F5")))]
    ]], colWidths=[0.55*inch, W-0.55*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), TEAL),
        ("LEFTPADDING", (0,0), (0,0), 6),
        ("LEFTPADDING", (1,0), (1,0), 12),
        ("TOPPADDING", (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ]))
    return KeepTogether([spacer(0.1), t, spacer(0.06)])

def col_legend_row(color, hex_val, label, description):
    swatch = Table([[""]], colWidths=[0.18*inch], rowHeights=[0.18*inch],
        style=TableStyle([
            ("BACKGROUND", (0,0), (0,0), HexColor(hex_val)),
            ("BOX", (0,0), (0,0), 0.5, MIDGRAY),
        ]))
    return [swatch, Paragraph(f"<b>{label}</b>", small_bold),
            Paragraph(description, small)]

# ── Page template (header/footer) ────────────────────────────────────────────

def on_page(canvas, doc):
    canvas.saveState()
    # Header bar
    canvas.setFillColor(NAVY)
    canvas.rect(0, letter[1]-0.42*inch, letter[0], 0.42*inch, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 9)
    canvas.drawString(0.75*inch, letter[1]-0.26*inch,
                      "Dynatrace Account Analysis Engine")
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(HexColor("#99C8E8"))
    canvas.drawRightString(letter[0]-0.75*inch, letter[1]-0.26*inch,
                           "First-Time Setup Guide")
    # Footer
    canvas.setFillColor(MIDGRAY)
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(letter[0]/2, 0.38*inch,
        f"For internal use only  •  Dynatrace Sales Enablement  •  Page {doc.page}")
    canvas.restoreState()

def on_first_page(canvas, doc):
    # No running header on the cover
    canvas.saveState()
    canvas.setFillColor(MIDGRAY)
    canvas.setFont("Helvetica", 8)
    canvas.drawCentredString(letter[0]/2, 0.38*inch,
        "For internal use only  •  Dynatrace Sales Enablement")
    canvas.restoreState()

# ── Build content ─────────────────────────────────────────────────────────────
story = []

# ── COVER ─────────────────────────────────────────────────────────────────────
cover_bg = Table([[""]], colWidths=[letter[0]], rowHeights=[3.4*inch],
    style=TableStyle([("BACKGROUND", (0,0), (0,0), NAVY)]))

# Full-width cover table
cover_content = Table([[
    [Paragraph("Dynatrace", S("CT1", fontName="Helvetica", fontSize=22, leading=26,
                    textColor=HexColor("#99C8E8"))),
     Paragraph("Account Analysis Engine", S("CT2", fontName="Helvetica-Bold", fontSize=28,
                    leading=34, textColor=WHITE)),
     spacer(0.12),
     Paragraph("First-Time Setup Guide", S("CT3", fontName="Helvetica", fontSize=15,
                    leading=20, textColor=HexColor("#CCE4F5"))),
     spacer(0.08),
     Paragraph("For Account Executives and Sales Engineers", S("CT4",
                    fontName="Helvetica", fontSize=11, leading=15,
                    textColor=HexColor("#99C8E8"))),
    ]
]], colWidths=[letter[0]],
style=TableStyle([
    ("BACKGROUND", (0,0), (0,0), NAVY),
    ("LEFTPADDING", (0,0), (0,0), 0.75*inch),
    ("RIGHTPADDING", (0,0), (0,0), 0.75*inch),
    ("TOPPADDING", (0,0), (0,0), 0.5*inch),
    ("BOTTOMPADDING", (0,0), (0,0), 0.45*inch),
]))
story.append(cover_content)

# Cover accent stripe
accent = Table([[""]], colWidths=[letter[0]], rowHeights=[0.08*inch],
    style=TableStyle([("BACKGROUND", (0,0), (0,0), TEAL)]))
story.append(accent)
story.append(spacer(0.35))

# What is this
story.append(Paragraph("What is this?", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.06))
story.append(Paragraph(
    "The Dynatrace Account Analysis Engine turns public information about any "
    "prospect or customer into a prioritized list of Dynatrace opportunities — "
    "in one conversation with an AI assistant. It researches the company, maps "
    "their technology stack to Dynatrace capabilities, identifies the right "
    "people to engage, and outputs ready-to-use talking points and a "
    "conversation opener.",
    body))
story.append(spacer(0.06))

# What it produces
story.append(Paragraph("What it produces:", h2))
items = [
    "<b>Top 5 Opportunities</b> — ranked by priority, evidence, and business impact",
    "<b>Talking points</b> for AI Observability, Logs Observability, and Cloud Observability",
    "<b>Persona map</b> — economic buyer, technical champion, likely blocker, named individuals",
    "<b>Conversation prep brief</b> — account snapshot, discovery questions, agenda suggestion",
    "<b>Account plan JSON</b> — automatically populates the FY27 Account Plan spreadsheet",
]
for item in bullet_list(items, style=body_left):
    story.append(item)
story.append(spacer(0.1))

# Who is it for
story.append(Paragraph("Who is it for?", h2))
story.append(Paragraph(
    "Any AE or SE preparing for a first call, a QBR, or an expansion conversation. "
    "The full analysis takes <b>5–10 minutes</b> to run. No coding required.",
    body))

story.append(spacer(0.2))
story.append(hr(MIDGRAY))
story.append(spacer(0.1))

# Pick your path
story.append(Paragraph("Pick Your Path", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.08))

path_data = [
    ["", "Path A — Claude", "Path B — M365 Copilot"],
    ["Best for", "AEs who use Claude (Code or Web)", "AEs who use M365 Copilot"],
    ["Setup time", "2 minutes", "5 minutes (one-time)"],
    ["Change detection", "Automatic (Claude Code) / manual paste (Web)", "Paste prior snapshot manually"],
    ["Excel population", "Run one Python command", "Run Office Script in Excel Online"],
    ["Requires Python", "Yes (Claude Code)", "No"],
    ["Requires SharePoint", "No", "No"],
]
path_table = Table(path_data,
    colWidths=[1.4*inch, (W-1.4*inch)/2, (W-1.4*inch)/2],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 10),
        ("BACKGROUND", (0,1), (0,-1), LTGRAY),
        ("FONTNAME", (0,1), (0,-1), "Helvetica-Bold"),
        ("FONTSIZE", (0,1), (-1,-1), 9),
        ("ROWBACKGROUNDS", (1,1), (-1,-1), [WHITE, LTGRAY]),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("ALIGN", (0,0), (-1,-1), "LEFT"),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 8),
        ("RIGHTPADDING", (0,0), (-1,-1), 8),
    ]))
story.append(path_table)
story.append(spacer(0.08))
story.append(Paragraph(
    "<b>Not sure?</b> Start with Path A (Claude Code). It's faster to set up and "
    "gives you the full local experience. Switch to Path B when you're ready to "
    "share the toolkit with your team.",
    callout))

story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════════════
# PATH A — CLAUDE CODE
# ══════════════════════════════════════════════════════════════════════════════
story.append(path_header("A", "Path A — Claude",
    "For AEs who use Claude (Claude Code or Claude.ai). Works from a downloaded toolkit folder. Setup takes 2 minutes."))

# Prerequisites
story.append(Paragraph("Before You Start", h2))
for item in bullet_list([
    "Claude Code installed on your machine (download at claude.ai/download)",
    "This toolkit folder copied to your machine (rename it anything you like)",
    "Python 3.8+ installed (only needed if you want to auto-populate Excel; "
      "skip it on your first run)",
], style=body_left):
    story.append(item)
story.append(spacer(0.06))

# Steps
story.append(Paragraph("Setup Steps", h2))
story.append(spacer(0.04))

steps_a = [
    ("Open Claude Code",
     "Launch Claude Code and open the toolkit folder as your working directory. "
     "You can do this from the terminal (<font face='Courier' size='9'>claude</font>) "
     "or from the Claude Code desktop app."),
    ("Open the Easy Button prompt",
     "Open <b>easy-button-prompt.md</b> from the toolkit folder. "
     "Everything you need is inside the code block."),
    ("Replace [COMPANY NAME]",
     "Copy the prompt. Find every instance of <b>[COMPANY NAME]</b> and replace it "
     "with your target account. For common company names, add industry and city to "
     "avoid ambiguity: <i>\"Publix Super Markets, the employee-owned grocery chain "
     "headquartered in Lakeland, Florida\"</i>"),
    ("Paste and send",
     "Paste the prompt into a new Claude Code conversation and send it. "
     "<b>Do not interrupt mid-run</b> — Claude is building context across all 10 steps. "
     "The full analysis takes 5–10 minutes."),
    ("Save the JSON output",
     "After Step 10 completes, copy the raw JSON from Claude's response. "
     "Save it as <font face='Courier' size='9'>memory/[company-slug]-account-plan.json</font> "
     "in your toolkit folder. Examples: <font face='Courier' size='9'>disney-account-plan.json</font>, "
     "<font face='Courier' size='9'>publix-account-plan.json</font>"),
    ("Populate the Excel spreadsheet",
     "Open a terminal in your toolkit folder and run:"),
]

for i, (title, desc) in enumerate(steps_a, 1):
    story.append(step_box(i, title, desc))
    if i == 6:
        story.append(Table([[Paragraph("python populate-account-plan.py", code)]],
            colWidths=[W],
            style=TableStyle([
                ("BACKGROUND", (0,0), (0,0), LTGRAY),
                ("BOX", (0,0), (0,0), 0.5, MIDGRAY),
                ("LEFTPADDING", (0,0), (0,0), 10),
                ("TOPPADDING", (0,0), (0,0), 6),
                ("BOTTOMPADDING", (0,0), (0,0), 6),
            ])))
        story.append(spacer(0.05))
        story.append(Paragraph(
            "The script finds your account in the spreadsheet (or creates a new row), "
            "writes all 20 analysis columns, and updates the What Changed column. "
            "Open <b>Dynatrace-FY27-Account-Plan-Template.xlsx</b> to see the result.",
            small))
        story.append(spacer(0.06))

story.append(spacer(0.06))
story.append(Paragraph(
    "<b>That's it.</b> Your first account is in the spreadsheet. "
    "Run the same process for every new account — it takes one prompt and one command.",
    tip_style))

story.append(spacer(0.12))

# Monthly refresh
story.append(Paragraph("Monthly Refresh — How It Works", h2))
story.append(Paragraph(
    "Re-run the analysis every 60–90 days. When you save a new JSON over the "
    "existing file and run the script again, the script:",
    body))
for item in bullet_list([
    "Detects what changed by comparing the new JSON against the current Excel row values",
    "Prepends a dated entry to the <b>What Changed</b> column: "
      "<font face='Courier' size='9'>[2026-07-15 vs. 2026-06-10]</font> with a "
      "bullet list of every delta",
    "Stacks entries so the column builds a full history — most recent at the top",
    "Archives the prior JSON to <font face='Courier' size='9'>memory/archive/</font> "
      "automatically before overwriting",
], style=body_left):
    story.append(item)

story.append(spacer(0.08))
story.append(Paragraph(
    "<b>Return visit tip:</b> For change detection in Step 9, the prior snapshot is "
    "picked up automatically from your <font face='Courier' size='9'>memory/</font> folder. "
    "Just run the easy-button prompt as normal — no extra steps.",
    callout))

story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════════════
# PATH B — M365 COPILOT
# ══════════════════════════════════════════════════════════════════════════════
story.append(path_header("B", "Path B — M365 Copilot",
    "For AEs who use Copilot. Runs from a downloaded toolkit folder + OneDrive. No SharePoint, no Python."))

story.append(Paragraph("Before You Start", h2))
for item in bullet_list([
    "The toolkit folder downloaded to your machine (extract the zip anywhere)",
    "An M365 license that includes <b>Copilot</b> and <b>Excel Online</b>",
    "A web browser — that's it",
], style=body_left):
    story.append(item)
story.append(spacer(0.06))

# Part 1
story.append(section_header("One-Time Setup — Upload Excel to OneDrive", "Part 1"))
for row in numbered_list([
    "Open <b>OneDrive</b> in your browser (onedrive.live.com, or the OneDrive icon in M365).",
    "Drag <b>Dynatrace-FY27-Account-Plan-Template.xlsx</b> from your local toolkit folder into OneDrive "
      "(or click <b>Upload</b> → <b>Files</b>).",
    "Click the file to open it in <b>Excel Online</b>.",
], style=body_left):
    story.append(row)
story.append(spacer(0.04))
story.append(Paragraph(
    "<b>Why OneDrive?</b> Office Scripts only work in Excel Online, not the desktop app. "
    "OneDrive is the simplest way to get the file into Excel Online — no SharePoint site needed.",
    callout))
story.append(spacer(0.06))

# Part 2
story.append(section_header("One-Time Setup — Install the Office Script", "Part 2"))
story.append(Paragraph(
    "The Office Script handles row-finding, delta detection, and the What Changed column — "
    "all without Python. You install it once into your Excel file.",
    body))
story.append(spacer(0.04))
for row in numbered_list([
    "With the Excel file open in Excel Online, click the <b>Automate</b> tab in the ribbon.",
    "Click <b>New Script</b>.",
    "Delete all the default code in the editor.",
    "Open <font face='Courier' size='9'>office-scripts/PopulateAccountPlan.ts</font> "
      "from your local toolkit folder (Notepad works fine).",
    "Copy the entire contents and paste into the Office Script editor.",
    "Click <b>Save</b> and name the script <b>PopulateAccountPlan</b>.",
    "Close the script editor — the script is now stored inside your Excel file.",
], style=body_left):
    story.append(row)
story.append(spacer(0.06))

# Part 3
story.append(section_header("Every Account — Run the Prompt in Copilot", "Part 3"))
for row in numbered_list([
    "Open <b>easy-button-prompt-copilot.md</b> from your local toolkit folder.",
    "Copy the full prompt inside the code block.",
    "Replace every instance of <b>[COMPANY NAME]</b> with your target account.",
    "<b>Return visit only:</b> open <font face='Courier' size='9'>memory/[company-slug]-account-plan.json</font> "
      "from your local folder, copy its contents, and paste this block at the very top of your message before the prompt:<br/><br/>"
      "<font face='Courier' size='9'>PRIOR ACCOUNT PLAN SNAPSHOT FOR [COMPANY NAME] — "
      "use this for change detection in Step 9:</font><br/>"
      "<font face='Courier' size='9'>[paste the JSON here]</font>",
    "Open <b>M365 Copilot</b> (BizChat at microsoft365.com/copilot, or Copilot in Teams). "
      "Paste your message and send. Wait 5–10 minutes for Steps 1–10 to complete.",
], style=body_left):
    story.append(row)
story.append(spacer(0.06))

# Part 4
story.append(section_header("Every Account — Save JSON and Populate Excel", "Part 4"))
for row in numbered_list([
    "After Step 10 outputs the JSON: copy the raw JSON from Copilot's response.",
    "Open your local <font face='Courier' size='9'>memory/</font> folder. Create a new file named "
      "<font face='Courier' size='9'>[company-slug]-account-plan.json</font> "
      "(e.g. <font face='Courier' size='9'>disney-account-plan.json</font>). "
      "Paste the JSON and save. <i>This file is your snapshot for change detection on future runs.</i>",
    "Open your Excel file in <b>Excel Online</b> (from OneDrive). Click the <b>Automate</b> tab.",
    "Under <b>My Scripts</b> (or <b>All Scripts</b>), find <b>PopulateAccountPlan</b> and click <b>Run</b>.",
    "A side panel opens prompting for the <font face='Courier' size='9'>accountPlanJson</font> parameter. "
      "<b>Paste the JSON content</b> into the parameter field.",
    "Click <b>Run</b>. The script writes all 20 analysis columns and updates the What Changed column. "
      "A success message confirms which row was updated.",
], style=body_left):
    story.append(row)
story.append(spacer(0.06))

story.append(Paragraph(
    "<b>Monthly refresh:</b> Same steps. Overwrite the local JSON file with the new run, "
    "paste the new JSON as the script parameter. The script reads the prior Excel row values, "
    "computes a delta, and stacks the new dated entry on top of the What Changed column history.",
    tip_style))
story.append(spacer(0.06))

story.append(PageBreak())

# ══════════════════════════════════════════════════════════════════════════════
# UNDERSTANDING THE OUTPUT
# ══════════════════════════════════════════════════════════════════════════════
story.append(Paragraph("Understanding the Output", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.06))

# The 10 steps
story.append(Paragraph("What the Analysis Produces (10 Steps)", h2))
step_rows = [
    ["Step", "Output"],
    ["1. Company Research", "Raw findings from SEC/10-K, press releases, job postings, Dynatrace product releases"],
    ["2. Competitive Tool Detection", "Every monitoring/observability tool identified, with displacement opportunity"],
    ["3. Initiative Analysis", "Top 5 tech initiatives per focus area with evidence and confidence level"],
    ["4. Capability Mapping", "Dynatrace capabilities mapped to each initiative; Platform Story paragraph"],
    ["5. Talking Points", "Ready-to-use WHAT WE SEE / WHY IT MATTERS / WE JUST CAME OUT WITH / BRIDGE QUESTION"],
    ["6. Champion & Persona Map", "Economic buyer, technical champion, blocker, named individuals per focus area"],
    ["7. Conversation Prep Brief", "Account snapshot, meeting agenda, discovery questions, things to listen for"],
    ["8. Top 5 Opportunities", "Ranked opportunities with evidence, Dynatrace fit, opening lines, action plan"],
    ["9. What's Changed", "Delta vs. prior snapshot (if one was provided)"],
    ["10. Account Plan JSON", "Structured data for direct Excel population"],
]
steps_tbl = Table(step_rows,
    colWidths=[1.65*inch, W-1.65*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), NAVY),
        ("TEXTCOLOR", (0,0), (-1,0), WHITE),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,0), 9),
        ("FONTNAME", (0,1), (0,-1), "Helvetica-Bold"),
        ("FONTSIZE", (0,1), (-1,-1), 8.5),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, LTGRAY]),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
    ]))
story.append(steps_tbl)
story.append(spacer(0.1))

# The spreadsheet
story.append(Paragraph("The FY27 Account Plan Spreadsheet", h2))
story.append(Paragraph(
    "Every account analysis writes into one row of <b>Dynatrace-FY27-Account-Plan-Template.xlsx</b>. "
    "Columns are color-coded so you know exactly what comes from where:",
    body))
story.append(spacer(0.06))

legend_rows = [
    ["", "Color", "Filled by", "Columns"],
    ["Analysis columns", "", "AI analysis (automatic)", "How They Make Money, Strategic Goals, Partner, Hyperscaler, Incumbent/Whitespace, Sales Plays, Contacts, and more"],
    ["Salesforce columns", "", "You (from Salesforce)", "SFDC Account, IAT, Executive Sponsor, Process, Renewal Date"],
    ["What Changed", "", "Script / Office Script (automatic)", "Stacked history of every monthly delta, most recent at top"],
]

# Build swatch cells
analysis_swatch = Table([[""]], colWidths=[0.18*inch], rowHeights=[0.18*inch],
    style=TableStyle([("BACKGROUND",(0,0),(0,0),HexColor("#E8F4FD")),("BOX",(0,0),(0,0),0.5,MIDGRAY)]))
sf_swatch = Table([[""]], colWidths=[0.18*inch], rowHeights=[0.18*inch],
    style=TableStyle([("BACKGROUND",(0,0),(0,0),HexColor("#FFF9E6")),("BOX",(0,0),(0,0),0.5,MIDGRAY)]))
wc_swatch = Table([[""]], colWidths=[0.18*inch], rowHeights=[0.18*inch],
    style=TableStyle([("BACKGROUND",(0,0),(0,0),HexColor("#EDF7ED")),("BOX",(0,0),(0,0),0.5,MIDGRAY)]))

leg_data = [
    [Paragraph("<b>Type</b>", small_bold), Paragraph("<b>Color</b>", small_bold),
     Paragraph("<b>Filled by</b>", small_bold), Paragraph("<b>Columns</b>", small_bold)],
    [Paragraph("Analysis", small_bold), analysis_swatch,
     Paragraph("AI analysis (automatic)", small),
     Paragraph("How They Make Money, Strategic Goals, Partner, Hyperscaler, Incumbent/Whitespace, Sales Plays, Contacts, and more", small)],
    [Paragraph("Salesforce", small_bold), sf_swatch,
     Paragraph("You (from Salesforce)", small),
     Paragraph("SFDC Account, IAT, Executive Sponsor, Process, Renewal Date", small)],
    [Paragraph("What Changed", small_bold), wc_swatch,
     Paragraph("Script / Office Script (automatic)", small),
     Paragraph("Stacked delta history — most recent run at top", small)],
]
leg_tbl = Table(leg_data,
    colWidths=[1.1*inch, 0.6*inch, 1.65*inch, W-3.35*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), LTGRAY),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (1,0), (1,-1), "CENTER"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
    ]))
story.append(leg_tbl)
story.append(spacer(0.06))
story.append(Paragraph(
    "The <b>Legend</b> sheet in the spreadsheet has a column-by-column guide "
    "covering all 27 columns.",
    small))
story.append(spacer(0.12))

# ══════════════════════════════════════════════════════════════════════════════
# TIPS
# ══════════════════════════════════════════════════════════════════════════════
story.append(Paragraph("Tips for Best Results", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.06))

tips = [
    ("<b>Name the company precisely.</b>",
     "The AI searches the web for public intelligence. Add industry and city "
     "for any company where the name is ambiguous."),
    ("<b>One conversation, all 10 steps.</b>",
     "Never start a new chat mid-workflow. Each step builds on the last. "
     "Interrupting means starting over."),
    ("<b>Push back on low-confidence findings.</b>",
     "If a Confidence level comes back Low, ask: "
     "<i>\"Is there stronger evidence for this, or should we replace it with "
     "something better-supported?\"</i>"),
    ("<b>Layer in what you know.</b>",
     "Public research finds what the company publishes. Paste Salesforce notes, "
     "prior call notes, or partner intel before Step 7 (Conversation Prep) — "
     "that's where it has the most impact."),
    ("<b>Refresh every 60–90 days.</b>",
     "Job postings change, roles get filled, new SEC filings drop. "
     "The change detection in Step 9 is most valuable on a regular cadence."),
    ("<b>Use the add-ons.</b>",
     "Add these lines to the prompt before sending: <i>\"[COMPANY] is an existing "
     "Dynatrace customer\"</i> or <i>\"[COMPANY] appears to be running Splunk — "
     "emphasize displacement talking points\"</i> or paste Salesforce notes "
     "with <i>\"Additional context from our team:\"</i>"),
]

for title, desc in tips:
    t = Table([[
        Paragraph("✓", S("Check", fontName="Helvetica-Bold", fontSize=13,
                    textColor=TEAL, alignment=TA_CENTER)),
        [Paragraph(title, small_bold), Paragraph(desc, small)]
    ]], colWidths=[0.3*inch, W-0.3*inch],
    style=TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("LEFTPADDING", (1,0), (1,0), 8),
    ]))
    story.append(t)

story.append(spacer(0.12))

# ══════════════════════════════════════════════════════════════════════════════
# TROUBLESHOOTING
# ══════════════════════════════════════════════════════════════════════════════
story.append(Paragraph("Troubleshooting", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.06))

issues = [
    ("Python script not found / module error (Claude path)",
     "Run <font face='Courier' size='9'>pip install openpyxl</font> in your terminal, "
     "then try again. Make sure you're running the command from the toolkit folder."),
    ("Excel file not found (Claude path)",
     "The script looks for <font face='Courier' size='9'>Dynatrace-FY27-Account-Plan-Template.xlsx</font> "
     "in the same folder as the script. Confirm it's there and the name matches exactly."),
    ("The Automate tab isn't showing (Copilot path)",
     "You're probably using the desktop Excel app — Office Scripts only work in "
     "<b>Excel Online</b> (browser). Re-open the file from OneDrive."),
    ("Office Script errors when running (Copilot path)",
     "Open the script in Excel Online → Automate → My Scripts → Edit. "
     "Look at the error message at the bottom of the editor. "
     "Confirm the sheet is named exactly <b>Account Overview</b>."),
    ("Account row not found / wrong account",
     "The script matches on account_name (case-insensitive). Make sure the name "
     "in your JSON matches what's already in the spreadsheet. Check for extra spaces."),
    ("JSON output from Copilot has markdown fences",
     "Some Copilot surfaces wrap output in <font face='Courier' size='9'>```json</font> fences. "
     "Remove them before pasting — the JSON must start with <font face='Courier' size='9'>{</font> "
     "and end with <font face='Courier' size='9'>}</font>."),
    ("JSON not parsing correctly",
     "The JSON must be valid — no trailing commas, no unescaped special characters. "
     "Paste it into jsonlint.com to validate before using it."),
]

for problem, solution in issues:
    story.append(KeepTogether([
        Paragraph(problem, S("IssueTitle", fontName="Helvetica-Bold", fontSize=9.5,
                    leading=13, textColor=NAVY, spaceBefore=6)),
        Paragraph(solution, small),
        spacer(0.02),
    ]))

story.append(spacer(0.12))

# ══════════════════════════════════════════════════════════════════════════════
# QUICK REFERENCE
# ══════════════════════════════════════════════════════════════════════════════
story.append(PageBreak())
story.append(Paragraph("Quick Reference", h1))
story.append(hr(TEAL, 1.5))
story.append(spacer(0.06))

story.append(Paragraph("Files You Use Every Time", h2))
file_rows = [
    [Paragraph("<b>File</b>", small_bold), Paragraph("<b>What it does</b>", small_bold),
     Paragraph("<b>When</b>", small_bold)],
    [Paragraph("easy-button-prompt.md", code),
     Paragraph("The analysis prompt — Claude Code version", small),
     Paragraph("Every analysis (Claude Code)", small)],
    [Paragraph("easy-button-prompt-copilot.md", code),
     Paragraph("The analysis prompt — Copilot version", small),
     Paragraph("Every analysis (Copilot)", small)],
    [Paragraph("memory/[slug]-account-plan.json", code),
     Paragraph("JSON output from Step 10 — drives Excel population and change detection", small),
     Paragraph("Save after every run", small)],
    [Paragraph("populate-account-plan.py", code),
     Paragraph("Writes all account JSONs into the spreadsheet (Claude Code path)", small),
     Paragraph("After saving JSON (Claude Code)", small)],
    [Paragraph("Dynatrace-FY27-Account-Plan-Template.xlsx", code),
     Paragraph("The account plan spreadsheet", small),
     Paragraph("Review after populate runs", small)],
]
file_tbl = Table(file_rows,
    colWidths=[2.2*inch, 2.5*inch, W-4.7*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), LTGRAY),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, LTGRAY]),
    ]))
story.append(file_tbl)
story.append(spacer(0.1))

story.append(Paragraph("Key Commands (Claude Code)", h2))
cmd_rows = [
    [Paragraph("<b>Command</b>", small_bold), Paragraph("<b>What it does</b>", small_bold)],
    [Paragraph("python populate-account-plan.py", code),
     Paragraph("Write all account JSONs in memory/ into the Excel spreadsheet", small)],
    [Paragraph("pip install openpyxl", code),
     Paragraph("Install the only required Python dependency (one-time)", small)],
]
cmd_tbl = Table(cmd_rows, colWidths=[3.0*inch, W-3.0*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), LTGRAY),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, LTGRAY]),
    ]))
story.append(cmd_tbl)
story.append(spacer(0.1))

story.append(Paragraph("JSON File Naming Convention", h2))
name_rows = [
    [Paragraph("<b>Account</b>", small_bold), Paragraph("<b>Filename</b>", small_bold)],
    [Paragraph("Walt Disney Company", small), Paragraph("disney-account-plan.json", code)],
    [Paragraph("Publix Super Markets", small), Paragraph("publix-account-plan.json", code)],
    [Paragraph("Southern Company", small), Paragraph("southern-company-account-plan.json", code)],
    [Paragraph("Raymond James Financial", small), Paragraph("raymond-james-account-plan.json", code)],
]
name_tbl = Table(name_rows, colWidths=[2.5*inch, W-2.5*inch],
    style=TableStyle([
        ("BACKGROUND", (0,0), (-1,0), LTGRAY),
        ("GRID", (0,0), (-1,-1), 0.4, MIDGRAY),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 7),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [WHITE, LTGRAY]),
    ]))
story.append(name_tbl)
story.append(spacer(0.12))

# Folder structure
story.append(Paragraph("Folder Structure", h2))
folder_lines = [
    "YourFolderName/",
    "├── README.md                         ← Full documentation",
    "├── easy-button-prompt.md             ← Prompt: Claude Code",
    "├── easy-button-prompt-copilot.md     ← Prompt: M365 Copilot",
    "├── COPILOT-SETUP.md                  ← Copilot setup guide",
    "├── Dynatrace-FY27-Account-Plan-Template.xlsx",
    "├── populate-account-plan.py          ← Excel population script",
    "├── office-scripts/",
    "│   └── PopulateAccountPlan.ts        ← Office Script (Copilot path)",
    "├── Briefings/                        ← Finished briefing documents",
    "└── memory/",
    "    ├── [company]-account-plan.json   ← Account plan data (current)",
    "    └── archive/                      ← Prior versions (auto-archived)",
]
folder_block = Table([[Paragraph("<br/>".join(folder_lines), code)]],
    colWidths=[W],
    style=TableStyle([
        ("BACKGROUND", (0,0), (0,0), LTGRAY),
        ("BOX", (0,0), (0,0), 0.5, MIDGRAY),
        ("LEFTPADDING", (0,0), (0,0), 10),
        ("TOPPADDING", (0,0), (0,0), 8),
        ("BOTTOMPADDING", (0,0), (0,0), 8),
    ]))
story.append(folder_block)

story.append(spacer(0.3))
story.append(hr(NAVY, 1))
story.append(spacer(0.06))
story.append(Paragraph(
    "Dynatrace Sales Enablement  •  For internal use only  •  "
    "Questions? Reach out to your regional sales ops contact.",
    footer_style))

# ── Build PDF ─────────────────────────────────────────────────────────────────
doc.build(story,
    onFirstPage=on_first_page,
    onLaterPages=on_page)

print(f"PDF written: {OUT}")
