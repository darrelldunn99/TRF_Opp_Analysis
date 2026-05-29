# The Easy Button — Dynatrace Account Analysis Prompt
## AI Observability | Logs Observability | Cloud Observability

**One prompt. Paste it. Replace `[COMPANY NAME]`. Get your Top 5 Opportunities.**

> This prompt runs all 8 research and analysis steps in a single conversation turn.
> Designed for account teams who need a complete pre-call brief fast.

---

## HOW TO USE

1. Copy everything inside the code block below
2. Replace every instance of `[COMPANY NAME]` with the target company name
3. For common names, add context: *"Publix Super Markets, the employee-owned grocery chain headquartered in Lakeland, Florida"*
4. Paste into a **new Claude conversation** and hit send
5. Wait — Claude will work through all 8 steps and deliver your Top 5 Opportunities at the end

**Add-ons (paste before sending):**
- Existing customer → add: *"[COMPANY NAME] is an existing Dynatrace customer. Also identify known use cases, any public case studies, and expansion whitespace."*
- Competitive situation → add: *"[COMPANY NAME] appears to be running [Splunk / Datadog / New Relic]. Emphasize displacement talking points for that vendor."*
- You have internal intel → add it after the prompt: *"Additional context from our team: [paste Salesforce notes, prior call notes, etc.]"*

---

## RETURNING ACCOUNTS — CHANGE DETECTION (AUTOMATIC)

When this analysis has been run before, a snapshot file is saved to:
`memory/[company-slug]-snapshot.json` (inside the `memory/` subfolder of this toolkit)

**If a snapshot exists for [COMPANY NAME], Claude will automatically:**
1. Load the prior snapshot at the start of research
2. Run the full 8-step analysis as normal
3. Add a **STEP 9 — WHAT'S CHANGED** section at the end that reports:
   - New job postings not in the prior snapshot (signals new initiatives)
   - Job postings from the prior snapshot that are now closed/filled (signals a hire was made — engage now)
   - New risk language or SEC disclosures not previously captured
   - Shifts in opportunity priority versus last analysis
   - New named contacts identified
   - Any Watch List signal that has triggered

The prior analysis date is shown at the top of the snapshot so you know how stale the intelligence is.

---

## THE PROMPT

```
I need a complete Dynatrace account analysis for [COMPANY NAME]. Work through 
all of the following steps in sequence without stopping. Do not ask for 
confirmation between steps — complete the full analysis and present everything 
together. I will call out clearly where each section begins and ends.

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

Flag clearly if [COMPANY NAME] is already a Dynatrace customer and what use 
cases appear to be active.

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
Look for: LLM or GenAI adoption, internal AI model development, MLOps programs, 
AI governance or responsible AI, AI-powered products, NIST AI RMF or EU AI Act 
compliance, AI risk in the 10-K, AI vendor partnerships (OpenAI, Anthropic, 
AWS Bedrock, Azure OpenAI, Google Vertex, NVIDIA), agentic AI programs.

**Focus Area 2: Logs Observability**
What initiatives reveal challenges around log management, incident response, 
audit logging, or compliance?
Look for: current log tooling (Splunk, ELK, Sumo Logic), regulatory requirements 
(SOX, PCI-DSS, HIPAA, DORA, FedRAMP), SIEM investments, MTTR reduction goals, 
security operations programs, compliance audit announcements, log volume or cost 
challenges, Cribl or pipeline tools.

**Focus Area 3: Cloud Observability**
What cloud infrastructure and operations initiatives is [COMPANY NAME] running?
Look for: cloud provider partnerships or migrations (AWS, Azure, GCP), Kubernetes 
or container adoption, multi-cloud or hybrid strategy, FinOps or cloud cost 
programs, platform engineering or IDP investments, SRE team buildout.

Close with a Best Bets summary: which 1–2 initiatives across all three areas 
represent the strongest immediate Dynatrace opportunity and why.

---

## STEP 4 — DYNATRACE CAPABILITY MAPPING

Map each of the 15 initiatives to specific Dynatrace capabilities. 
Use these exact product and feature names:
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

For each initiative include:
- Dynatrace Capability: specific product or feature
- Dynatrace Differentiator: why Dynatrace wins here. Use these points where they apply:
  - Davis Causal AI vs. statistical alerting: deterministic root cause vs. anomaly hunting
  - Grail vs. Splunk: no indexing, no schemas, no rehydration — petabytes queryable in real time
  - Full-stack correlation: logs + traces + metrics + topology, one platform, one DQL
  - AI Observability: OpenTelemetry across full AI stack (infra → model → semantic → orchestration → app)
  - Agentic framework support GA: Bedrock AgentCore, Bedrock Strands, LangChain, Google ADK, OpenAI Agents SDK, MCP
  - Kubernetes: GigaOm Leader and Outperformer two consecutive years (2026)
  - NVIDIA Enterprise AI Factory validated integration
  - New Smartscape: real-time dependency graph with domain-specific views

Format as a table, then write a 3-sentence Dynatrace Platform Story for this 
specific account that an AE can use in the first two minutes of a conversation.

---

## STEP 5 — TALKING POINTS BY FOCUS AREA

Generate ready-to-use talking points for the conversation with [COMPANY NAME], 
organized by focus area. Warm and consultative — not a pitch.

For each focus area produce:

1. WHAT WE SEE (1–2 sentences)
   Start with: "Based on what we're seeing at [COMPANY NAME]..."
   Reference something specific from the research.

2. WHY IT MATTERS NOW (1–2 sentences)
   Business or technical urgency — what happens if they don't address it?

3. WE JUST CAME OUT WITH (2–3 bullets)
   Reference the most relevant recent Dynatrace releases. Use conversational 
   language: "We just came out with...", "We just went GA on...", 
   "Something we just released that I think is relevant here..."

4. THE BRIDGE QUESTION (1 question)
   One open-ended question to get them talking.
   Format: "I'm curious — how are you currently handling X?"

Focus areas: AI Observability | Logs Observability | Cloud Observability

Then produce a CONVERSATION OPENER (3–4 sentences):
A way to start the meeting that proves homework was done, references something 
specific, and sets a collaborative tone. Not a pitch. Not a product intro.

---

## STEP 6 — CHAMPION AND PERSONA IDENTIFICATION

Based on the research, identify the right buyers and internal champions 
for each focus area.

For each focus area provide:
- Primary Economic Buyer: executive-level title most likely to own budget 
  and feel this as a business risk
- Technical Champion: practitioner or manager who evaluates, advocates for, 
  and implements Dynatrace — who loses sleep over this problem?
- Likely Blocker: who might push back and why?
- Named Individuals: based on LinkedIn, press mentions, or job postings — 
  any specific people at [COMPANY NAME] who match these personas? Name them.
- Recommended Entry Point: top-down (executive) or bottom-up (practitioner)?

Focus areas to map:
- AI Observability → VP AI/ML, Chief Data Officer, AI Platform Lead, 
  Head of Responsible AI, Chief Risk Officer
- Logs Observability → CISO, VP Security Ops, Head of Platform Engineering, 
  Compliance Officer, VP Infrastructure
- Cloud Observability → CTO, VP Engineering, Head of SRE, 
  VP Platform Engineering, FinOps Lead

Close with a recommended account entry strategy in 3–4 sentences: which focus 
area to lead with, which persona to target first, and the opening narrative.

---

## STEP 7 — CONVERSATION PREP BRIEF

Produce a pre-meeting conversation brief the account team can print and use.

ACCOUNT SNAPSHOT (3–4 sentences)
What they do, where they are in their technology journey, what's driving 
their agenda right now.

WHAT WE KNOW ABOUT THEIR ENVIRONMENT
Bullet list of the most important things we learned — things the customer 
would be impressed we already knew.

TOP OPPORTUNITY (1–2 sentences)
The single strongest Dynatrace opportunity at this account and why the 
timing is right.

MEETING AGENDA SUGGESTION
Proposed flow for a 30–60 minute conversation:
- Opening (prove we did our homework)
- Discovery (3 questions, one per focus area)
- Dynatrace relevance (tie to their specific initiatives)
- "We just came out with" moment (1–2 relevant recent releases)
- Agreed next step

DISCOVERY QUESTIONS (3 total, one per focus area)
Each should: reference something specific from the research, be open-ended, 
and be tied to a business outcome — not a feature.

NEXT STEP OPTIONS
Three possible next steps of increasing commitment:
- Low: share a relevant resource or case study
- Medium: a technical deep dive or demo on one specific area
- High: a platform assessment or environment review

THINGS TO LISTEN FOR
3–5 phrases or topics that, if the customer mentions them, signal a strong 
Dynatrace fit — tied to what we know about their environment.

---

## STEP 8 — TOP 5 ACCOUNT OPPORTUNITIES

This is the final deliverable. Using everything above, produce the Top 5 
Opportunities for the Dynatrace account team at [COMPANY NAME]. Rank by 
priority, strength of evidence, and potential business impact.

Format each opportunity exactly as follows:

---

OPPORTUNITY #[1–5]
Focus Area: [AI Observability / Logs Observability / Cloud Observability]
Priority: [Critical / High / Medium]

THE OPPORTUNITY (2–3 sentences)
What is the specific initiative or pain point? Why does it matter to their 
business right now? What happens if they don't address it?

THE EVIDENCE (bullet list)
- Source 1: [quote or finding from research]
- Source 2: [quote or finding from research]
- Source 3: [quote or finding — job posting, 10-K language, press release, blog post]

DYNATRACE FIT (2 sentences)
Which specific Dynatrace capability addresses this, and what is the single 
most compelling differentiator for this opportunity?

WE JUST CAME OUT WITH (1–2 sentences)
The most relevant recent Dynatrace release to drop into the conversation. 
Use natural, conversational language.

WHO TO ENGAGE
- Economic Buyer: [title]
- Technical Champion: [title]
- Named individual (if identified): [name and title if found in research]

THE OPENING LINE (1 sentence)
A single sentence the AE or SE can say to open this topic in the conversation — 
specific to [COMPANY NAME], not generic.

---

After all 5 opportunities, provide:

ACCOUNT TEAM ACTION PLAN
A prioritized list of the next 3 actions the team should take this week to 
advance these opportunities. Be specific — name the opportunity, the action, 
and who owns it (AE or SE).

WATCH LIST
2–3 signals to monitor over the next 90 days that would move any of these 
opportunities from warm to urgent (e.g., a new job posting, a compliance 
deadline, a leadership hire, a cloud vendor announcement, a public incident).

---

## STEP 9 — WHAT'S CHANGED (Run only if a prior snapshot exists)

Before beginning Step 1, check whether a prior analysis snapshot exists for 
[COMPANY NAME] in the file memory/[company-slug]-snapshot.json (in the memory/ 
subfolder of this toolkit). If you are running in Claude Code, check the filesystem. 
If you are running in Claude.ai, look for a snapshot the user pasted at the start 
of this conversation.

If a snapshot EXISTS, run this step AFTER completing Steps 1–8:

CHANGE DETECTION REPORT
Prior analysis date: [date from snapshot]
Current analysis date: [today]
Days since last analysis: [calculate]

NEW JOB POSTINGS (not in prior snapshot)
List any job postings found in this analysis that were not present in the 
prior snapshot. For each: title, posted date, focus area, and why it matters.
Flag with: SIGNAL — NEW INITIATIVE if it represents a new technology direction.

CLOSED / FILLED ROLES (in prior snapshot but no longer active)
List any job postings from the prior snapshot that are now closed or no 
longer appear on the careers page. For each: title, what it likely means 
(hire made, initiative paused, or deprioritized), and recommended action.
Flag with: ENGAGE NOW if a key role (Cloud Architect, AI Platform Architect, 
etc.) appears to have been filled — that hire is actively making tool decisions.

OPPORTUNITY PRIORITY SHIFTS
Compare the Top 5 from this analysis to the Top 5 from the prior snapshot.
Note any opportunities that have moved up or down in priority and why.

NEW CONTACTS OR SIGNALS
Any new named individuals, press releases, SEC disclosures, or technology 
signals found in this analysis that were not in the prior snapshot.

WATCH LIST STATUS
For each item on the prior Watch List, report whether the signal has 
triggered, is still pending, or is no longer relevant.

RECOMMENDED IMMEDIATE ACTIONS
Based on what has changed, what should the account team do differently 
this week compared to the last analysis?

If NO snapshot exists, skip this step and note at the end: 
"No prior snapshot found — this is the first analysis for [COMPANY NAME]. 
Results have been saved for future change detection."

---

## STEP 10 — ACCOUNT PLAN OUTPUT (Optional)

Using everything gathered, produce a single JSON object for [COMPANY NAME].
Output ONLY the raw JSON — no explanation, no markdown fences, nothing else.
This JSON is saved to memory/[company-slug]-account-plan.json and written 
directly into the FY27 Account Plan spreadsheet by populate-account-plan.py.

Use exactly these key names. Use "" for any field where data was not found.

{
  "account_name": "[COMPANY NAME as it should appear in the spreadsheet]",
  "how_they_make_money": "[2-3 sentences on primary revenue streams, margin drivers, and what makes the business model work. Plain text, no bullets.]",
  "strategic_goals_2026": "[Paragraph on technology context and 2026 agenda. Then 'Initiatives mapped to Dynatrace:' with numbered list (1)-(N), each a 2-sentence initiative description. Close with 'Highest-signal entry points for a Dynatrace seller:' and 1-2 sentences on top plays.]",
  "partner": "[SI or Dynatrace partner identified, or 'No Partner Identified']",
  "public_vs_private": "[e.g. 'Public, traded on NYSE as SO' or 'Private / employee-owned']",
  "primary_hyperscaler": "[AWS, Azure, GCP, Multi-cloud, or Unknown]",
  "consultant_partner": "[SI or consulting firm identified, or Unknown]",
  "servicenow_customer": "[Yes with modules listed, No, or Unknown]",
  "top_executives": "[Numbered list, one per line: '1. Full Name, Title\n2. Full Name, Title']",
  "exec_laddering_steps": "[Numbered action list, one per line: '1. [Who at DT] to [action]\n2. ...']",
  "incumbent_whitespace": "[Tool labels per category: 'The APM: [tool]\nThe Logs: [tool]\nThe Metrics: [tool]\nThe AI/ML: [tool]'. Follow with 'Whitespace: [gap areas]'.]",
  "sales_play_ai_workloads": "[Opening sentence on AI footprint. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered (1 = strongest fit and evidence, 8 = weakest but still credible). Format: '[#]. [Play name] — [DT capability]; [business outcome] ([Persona])'. Flag the lead play with '— LEAD PLAY'.]",
  "sales_play_cloud_olly": "[Opening sentence on cloud environment. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered. Same format as above. Flag primary play with '— LAND PLAY' or '— LARGEST $ PLAY'.]",
  "sales_play_log_management": "[Opening sentence on log stack and pressure. EXACTLY 8 numbered plays — no fewer, no more — sorted from MOST LIKELY to win to LEAST LIKELY based on the evidence gathered. Same format as above. Flag wedge play with '— LEAD WEDGE'.]",
  "top_notes": "[5-7 bullet points on relationship status, near-term priorities, blockers, watch items. Each on its own line starting with bullet character.]",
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
