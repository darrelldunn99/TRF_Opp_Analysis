# The Easy Button — Dynatrace Account Analysis Prompt
## Copilot Edition (M365 Copilot / Bing Copilot / ChatGPT)
### AI Observability | Logs Observability | Cloud Observability

**One prompt. Paste it. Replace `[COMPANY NAME]`. Get your Top 5 Opportunities.**

> This is the Copilot-compatible version of the Easy Button.
> It works in Microsoft 365 Copilot, Bing Copilot, ChatGPT, or any AI assistant.
> The Claude Code version (easy-button-prompt.md) is identical except for the
> filesystem references in Steps 9–10, which are replaced here with paste-in instructions.

---

## HOW TO USE

1. Copy everything inside the code block below
2. Replace every instance of `[COMPANY NAME]` with the target company name
   - For common names add context: *"Publix Super Markets, the employee-owned grocery chain headquartered in Lakeland, Florida"*
3. **For a return visit** (you've analyzed this account before): paste your prior snapshot JSON at the very top of your message, above the prompt — see instructions below
4. Paste into a new Copilot / ChatGPT conversation and send
5. Wait — the AI works through all 10 steps and delivers your Top 5 Opportunities and account plan JSON at the end

**Add-ons (paste before sending):**
- Existing customer → add: *"[COMPANY NAME] is an existing Dynatrace customer. Also identify known use cases, any public case studies, and expansion whitespace."*
- Competitive situation → add: *"[COMPANY NAME] appears to be running [Splunk / Datadog / New Relic]. Emphasize displacement talking points for that vendor."*
- You have internal intel → add: *"Additional context from our team: [paste Salesforce notes, prior call notes, etc.]"*

---

## RETURNING ACCOUNTS — CHANGE DETECTION

Since Copilot cannot access your local files, paste your prior snapshot manually
before sending the prompt.

**How to do it:**

1. Open `memory/[company-slug]-account-plan.json` from your local toolkit folder
2. Copy the entire contents
3. At the very top of your message, paste this block:

```
PRIOR ACCOUNT PLAN SNAPSHOT FOR [COMPANY NAME] — use this for change detection in Step 9:
[paste the JSON here]
```

4. Then paste the main prompt below it and send both together

If no prior snapshot exists, skip this — the AI will note it as a first run.

---

## THE PROMPT

```
I need a complete Dynatrace account analysis for [COMPANY NAME]. Work through 
all of the following steps in sequence without stopping. Do not ask for 
confirmation between steps — complete the full analysis and present everything 
together.

---

## STEP 1 — COMPANY RESEARCH

Search for and report findings from the following sources. Report raw findings 
organized by source — do not analyze yet.

**SEC / Annual Report**
Search for [COMPANY NAME]'s most recent 10-K on SEC EDGAR (sec.gov). Focus on:
- Item 1 (Business): technology strategy, digital initiatives, cloud or AI programs
- Item 1A (Risk Factors): any language around cloud, AI, data, observability, 
  logging, security, compliance, reliability, or vendor/technology risk
- Item 7 (MD&A): technology investments material to business performance
- Capital expenditure tied to infrastructure, cloud, or AI

If privately held, search instead for: annual reports, investor presentations, 
earnings call transcripts, or executive interviews.

**Public-Facing Materials (last 12 months)**
- Press releases: technology initiatives, cloud strategy, AI programs, 
  digital transformation, security incidents, compliance certifications
- Engineering or technology blog posts
- Conference talks (KubeCon, AWS re:Invent, Google Cloud Next, MLOps World)
- News articles covering technology strategy, outages, or incidents

**Job Postings**
Search LinkedIn and Indeed for active roles at [COMPANY NAME] related to:
- Cloud infrastructure, Kubernetes, DevOps, SRE, Platform Engineering
- AI/ML, LLM, MLOps, AI Governance, Responsible AI, AI Platform
- Observability, monitoring, log management, SIEM, security operations
- FinOps, cloud cost optimization
- Data engineering, data platform

Quote specific job titles, required skills, and technology keywords found.

**Dynatrace Recent Releases**
Search dynatrace.com/news for the most recent Release Radar and product 
announcements. Find what is new or recently GA (last 6 months) for:
- AI Observability: AI Observability app (GA January 2026), agentic framework 
  support (Bedrock AgentCore, Bedrock Strands, LangChain, Google ADK, 
  OpenAI Agents SDK, MCP), Dynatrace Intelligence (Perform 2026), 
  A/B testing for LLMs, data governance and audit trails, 
  NVIDIA Enterprise AI Factory integration
- Logs Observability: Investigations app, OpenPipeline log forwarding and 
  enrichment, new Dynatrace Logs app, Dynatrace Assist for log investigation
- Cloud Observability: Cloud Platform Operations for AWS (GA), Azure/GCP 
  (Preview), new Smartscape real-time dependency graph with domain views, 
  Kubernetes extended object support, GigaOm Leader and Outperformer 2026

---

## STEP 2 — COMPETITIVE TOOL DETECTION

Based on the research above, identify every observability, monitoring, and 
log management tool [COMPANY NAME] currently uses or has publicly referenced.

Check for tools in each category:

Observability & APM: Splunk, Datadog, New Relic, Dynatrace (existing customer?), 
AppDynamics, Elastic, Grafana, Prometheus, Instana, Honeycomb

Log Management & SIEM: Splunk, Elastic/ELK, Sumo Logic, Cribl, Coralogix, 
Grafana Loki, Microsoft Sentinel, IBM QRadar, LogRhythm

Cloud Monitoring: AWS CloudWatch, Azure Monitor, Google Cloud Operations, 
Datadog, New Relic, Dynatrace

AI / ML Monitoring: Arize AI, Weights & Biases, MLflow, LangSmith, WhyLabs, 
Fiddler AI, Evidently AI, Datadog LLM Observability

For each tool found:
- Tool name and category
- Where it was mentioned (source)
- Displacement opportunity: Is this a tool Dynatrace consolidates or replaces?

Flag clearly if [COMPANY NAME] is already a Dynatrace customer.

---

## STEP 3 — INITIATIVE ANALYSIS

Using everything researched, identify the top 5 technology initiatives for 
each focus area. For each initiative provide:
- Initiative name (short title)
- Evidence (specific source, direct quote where possible)
- Business driver (what pressure, goal, or risk is behind this?)
- Confidence level (High / Medium / Low)

**Focus Area 1: AI Observability**
What AI and ML initiatives is [COMPANY NAME] actively pursuing?

**Focus Area 2: Logs Observability**
What initiatives reveal challenges around log management, incident response, 
audit logging, or compliance?

**Focus Area 3: Cloud Observability**
What cloud infrastructure and operations initiatives is [COMPANY NAME] running?

Close with a Best Bets summary: which 1–2 initiatives represent the strongest 
immediate Dynatrace opportunity and why.

---

## STEP 4 — DYNATRACE CAPABILITY MAPPING

Map each initiative to specific Dynatrace capabilities. Use these exact names:
- Dynatrace AI Observability app (GA January 2026)
- Dynatrace Intelligence — agentic operations system (launched Perform 2026)
- Dynatrace Assist — AI-powered investigation and action
- Davis AI — causal AI engine for deterministic root cause analysis
- Grail — unified data lakehouse (logs, metrics, traces, events, topology)
- Log Management and Analytics powered by Grail
- OpenPipeline — centralized log routing, filtering, and enrichment
- Smartscape — real-time dependency graph (new experience, GA 2026)
- Infrastructure Observability / Kubernetes monitoring
- Cloud Platform Operations (AWS GA, Azure/GCP Preview)
- Dynatrace MCP Server (remote, GA 2026)
- Application Security

Format as a table, then write a 3-sentence Dynatrace Platform Story for this 
account that an AE can use in the first two minutes of a conversation.

---

## STEP 5 — TALKING POINTS BY FOCUS AREA

Generate ready-to-use talking points for the conversation with [COMPANY NAME], 
organized by focus area. For each produce:

1. WHAT WE SEE (1–2 sentences) — start with "Based on what we're seeing at [COMPANY NAME]..."
2. WHY IT MATTERS NOW (1–2 sentences)
3. WE JUST CAME OUT WITH (2–3 bullets) — reference recent Dynatrace releases
4. THE BRIDGE QUESTION (1 question) — "I'm curious — how are you currently handling X?"

Focus areas: AI Observability | Logs Observability | Cloud Observability

Then produce a CONVERSATION OPENER (3–4 sentences) that proves homework was done.

---

## STEP 6 — CHAMPION AND PERSONA IDENTIFICATION

For each focus area provide:
- Primary Economic Buyer: executive title most likely to own budget
- Technical Champion: practitioner who evaluates and advocates
- Likely Blocker: who might push back and why
- Named Individuals: specific people identified in research
- Recommended Entry Point: top-down or bottom-up?

Close with a recommended account entry strategy in 3–4 sentences.

---

## STEP 7 — CONVERSATION PREP BRIEF

Produce a pre-meeting brief including:
- ACCOUNT SNAPSHOT (3–4 sentences)
- WHAT WE KNOW ABOUT THEIR ENVIRONMENT (bullet list)
- TOP OPPORTUNITY (1–2 sentences)
- MEETING AGENDA SUGGESTION (30–60 minute flow)
- DISCOVERY QUESTIONS (3 total, one per focus area)
- NEXT STEP OPTIONS (Low / Medium / High commitment)
- THINGS TO LISTEN FOR (3–5 phrases that signal strong DT fit)

---

## STEP 8 — TOP 5 ACCOUNT OPPORTUNITIES

Produce the Top 5 Opportunities ranked by priority, evidence, and business impact.

For each opportunity:

OPPORTUNITY #[1–5]
Focus Area: [AI Observability / Logs Observability / Cloud Observability]
Priority: [Critical / High / Medium]

THE OPPORTUNITY (2–3 sentences)
THE EVIDENCE (bullet list of 3 sources)
DYNATRACE FIT (2 sentences)
WE JUST CAME OUT WITH (1–2 sentences, conversational language)
WHO TO ENGAGE
- Economic Buyer: [title]
- Technical Champion: [title]
- Named individual (if identified): [name and title]
THE OPENING LINE (1 sentence — specific to [COMPANY NAME])

After all 5:
ACCOUNT TEAM ACTION PLAN — 3 prioritized actions this week
WATCH LIST — 2–3 signals to monitor over 90 days

---

## STEP 9 — WHAT'S CHANGED

If a prior account plan snapshot was pasted at the top of this conversation, 
run this step now. Otherwise skip it and note: "No prior snapshot provided — 
this is being treated as a first run."

CHANGE DETECTION REPORT
Prior analysis date: [date from snapshot]
Current analysis date: [today]
Days since last analysis: [calculate]

NEW JOB POSTINGS (not in prior snapshot)
CLOSED / FILLED ROLES (in prior snapshot but no longer active — flag ENGAGE NOW 
if a key role appears filled)
OPPORTUNITY PRIORITY SHIFTS
NEW CONTACTS OR SIGNALS
WATCH LIST STATUS
RECOMMENDED IMMEDIATE ACTIONS

---

## STEP 10 — ACCOUNT PLAN OUTPUT

Using everything gathered, produce a single JSON object for [COMPANY NAME].
Output ONLY the raw JSON — no explanation, no markdown fences, nothing else.

After Copilot outputs the JSON: copy it to the clipboard, then follow the
Office Script instructions in COPILOT-SETUP.md to paste it as the parameter 
to the PopulateAccountPlan script in Excel Online. The script writes all 
columns and updates the What Changed column automatically.

Use exactly these key names. Use "" for any field where data was not found.

{
  "account_name": "[COMPANY NAME as it should appear in the spreadsheet]",
  "how_they_make_money": "[2-3 sentences on primary revenue streams, margin drivers, and business model. Plain text, no bullets.]",
  "strategic_goals_2026": "[Paragraph on technology context and 2026 agenda. Then 'Initiatives mapped to Dynatrace:' with numbered list (1)-(N). Close with 'Highest-signal entry points for a Dynatrace seller:' and 1-2 sentences.]",
  "partner": "[SI or Dynatrace partner identified, or 'No Partner Identified']",
  "public_vs_private": "[e.g. 'Public, traded on NYSE as SO' or 'Private / employee-owned']",
  "primary_hyperscaler": "[AWS, Azure, GCP, Multi-cloud, or Unknown]",
  "consultant_partner": "[SI or consulting firm identified, or Unknown]",
  "servicenow_customer": "[Yes with modules listed, No, or Unknown]",
  "top_executives": "[Numbered list: '1. Full Name, Title\n2. Full Name, Title']",
  "exec_laddering_steps": "[Numbered action list: '1. [Who at DT] to [action]\n2. ...']",
  "incumbent_whitespace": "[Tool labels: 'The APM: [tool]\nThe Logs: [tool]\nThe Metrics: [tool]\nThe AI/ML: [tool]'. Follow with 'Whitespace: [gap areas]'.]",
  "sales_play_ai_workloads": "[Opening sentence on AI footprint. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered (1 = strongest fit and evidence, 8 = weakest but still credible). Format: '[#]. [Play name] — [DT capability]; [business outcome] ([Persona])'. Flag the lead play with '— LEAD PLAY'.]",
  "sales_play_cloud_olly": "[Opening sentence on cloud environment. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered. Same format as above. Flag primary play with '— LAND PLAY' or '— LARGEST $ PLAY'.]",
  "sales_play_log_management": "[Opening sentence on log stack. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered. Same format as above. Flag wedge play with '— LEAD WEDGE'.]",
  "top_notes": "[5-7 bullet points on relationship status, priorities, blockers, watch items. Each on its own line starting with bullet.]",
  "it_contacts": "[Named IT contacts: 'Full Name - Title', one per line]",
  "ai_owner": "[Named AI/ML owner: 'Full Name, Title']",
  "sre_contacts": "[Named SRE contacts: 'Full Name - Title', one per line]",
  "devops": "[Named DevOps contacts: 'Full Name - Title', one per line]",
  "app_owners": "[Named app owners: 'Full Name - Title', one per line]",
  "business_owners": "[Named business owners: 'Full Name - Title', one per line]"
}
```

---

*Dynatrace Sales Enablement | For internal use only*
