# Dynatrace Company Analysis — Prompt Kit
## AI Observability | Logs Observability | Cloud Observability

A repeatable research and conversation-prep workflow for account teams. Run these prompts in sequence in a single Claude conversation before any customer meeting, QBR, expansion discussion, or new logo pursuit.

---

## The Workflow at a Glance

| Step | Prompt | What It Produces |
|------|--------|-----------------|
| 1 | **Company Research + Release Notes** | Raw intelligence: 10-K, public materials, job postings, and Dynatrace's latest relevant releases |
| 2 | **Competitive Tool Detection** | Current tooling landscape and displacement opportunities |
| 3 | **Initiative Analysis** | Top 5 initiatives per focus area with evidence and business drivers |
| 4 | **Dynatrace Capability Mapping** | Each initiative mapped to a Dynatrace solution and differentiator |
| 5 | **Talking Points by Focus Area** | Ready-to-use conversation talking points, including "We just released..." hooks |
| 6 | **Champion & Persona Identification** | Right buyers and entry strategy |
| 7 | **Conversation Prep** | Meeting brief, discovery questions, and recommended next steps |
| 8 | **Top 5 Account Opportunities** | ⭐ The final deliverable — 5 prioritized, actionable opportunities for the account team |
| 9 | **Account Plan Output** | Content pre-formatted for paste into each column of the FY27 Account Plan spreadsheet |

> **Run all prompts in the same conversation.** Context compounds — each step makes the next sharper. Starting a new conversation means starting over.
> 
> **Prompt 8 is the final deliverable.** Everything before it is research. Prompt 8 is what the account team acts on.

---

## PROMPT 1 — Company Research + Release Notes

> *Replace `[COMPANY NAME]` and paste into Claude.*

---

```
I'm preparing for a conversation with [COMPANY NAME] and need to build 
a thorough picture of their technology environment and priorities. 
Please research the following in sequence. Report findings organized 
by source — do not analyze yet.

**Part A — Company Research**

Step 1: SEC / Annual Report
Search for [COMPANY NAME]'s most recent 10-K on SEC EDGAR (sec.gov). Focus on:
- Item 1 (Business): technology strategy, digital initiatives, cloud or AI programs
- Item 1A (Risk Factors): any language around cloud, AI, data, observability, 
  logging, security, compliance, reliability, or vendor/technology risk
- Item 7 (MD&A): technology investments material to business performance
- Capital expenditure tied to infrastructure, cloud, or AI

If privately held, search for: annual reports, investor presentations, 
earnings call transcripts, or executive interviews instead.

Step 2: Public-Facing Materials (last 12 months)
- Press releases: technology initiatives, cloud strategy, AI programs, 
  digital transformation, security incidents, compliance certifications
- Engineering or technology blog posts
- Conference talks (KubeCon, AWS re:Invent, Google Cloud Next, 
  MLOps World, re:Inforce)
- News articles covering technology strategy, outages, or incidents

Step 3: Job Postings
Search LinkedIn and Indeed for active roles at [COMPANY NAME] related to:
- Cloud infrastructure, Kubernetes, DevOps, SRE, Platform Engineering
- AI/ML, LLM, MLOps, AI Governance, Responsible AI, AI Platform
- Observability, monitoring, log management, SIEM, security operations
- FinOps, cloud cost optimization
- Data engineering, data platform

Quote specific job titles, required skills, and technology keywords found.

**Part B — Dynatrace Release Notes Research**

Search for Dynatrace's most recent product releases, announcements, 
and the latest Release Radar from dynatrace.com/news. Specifically find 
what is new or recently generally available (last 6 months) for:

- AI Observability: new capabilities, agentic framework support, 
  LLM monitoring features, governance features
- Logs / Log Management: new Grail capabilities, DQL updates, 
  OpenPipeline features, log analytics improvements  
- Cloud / Infrastructure Observability: Kubernetes updates, 
  multi-cloud integrations, Smartscape enhancements, 
  Cloud Operations capabilities

For each area, list what's new with a brief description so we can 
reference current releases in our conversation.
```

---

## PROMPT 2 — Competitive Tool Detection

> *Run after Prompt 1 in the same conversation.*

---

```
Based on research completed on [COMPANY NAME], identify every 
observability, monitoring, and log management tool they currently 
use or have publicly referenced. Search job postings, engineering 
blogs, press releases, LinkedIn employee skills, and conference talks.

Check for tools in each category:

Observability & APM:
Splunk, Datadog, New Relic, Dynatrace (are they already a customer?), 
AppDynamics, Elastic, Grafana, Prometheus, Instana, Honeycomb

Log Management & SIEM:
Splunk, Elastic/ELK, Sumo Logic, Cribl, Coralogix, Grafana Loki, 
Microsoft Sentinel, IBM QRadar, LogRhythm

Cloud Monitoring:
AWS CloudWatch, Azure Monitor, Google Cloud Operations, 
Datadog, New Relic, Dynatrace

AI / ML Monitoring:
Arize AI, Weights & Biases, MLflow, LangSmith, WhyLabs, 
Fiddler AI, Evidently AI, Datadog LLM Observability

For each tool found, provide:
- Tool name and category
- Where it was mentioned (source)
- Displacement opportunity: Is this a tool Dynatrace consolidates 
  or replaces, and how?

Flag clearly if [COMPANY NAME] is already a Dynatrace customer, 
and if so, what use cases they appear to have active.
```

---

## PROMPT 3 — Initiative Analysis

> *Run after Prompt 2.*

---

```
Using everything researched on [COMPANY NAME], identify their top 5 
technology initiatives for each of the three focus areas below.

For each initiative provide:
- Initiative name (short title)
- Evidence (specific source with a direct quote where possible)
- Business driver (what pressure, goal, or risk is behind this?)
- Confidence level (High / Medium / Low)

---

Focus Area 1: AI Observability
What AI and machine learning initiatives is [COMPANY NAME] actively pursuing?

Look for: LLM or GenAI adoption, internal AI model development, MLOps 
programs, AI governance or responsible AI, AI-powered products, NIST AI RMF 
or EU AI Act compliance language, AI risk in the 10-K, AI vendor partnerships 
(OpenAI, Anthropic, AWS Bedrock, Azure OpenAI, Google Vertex, NVIDIA), 
agentic AI programs.

Top 5 AI Observability Initiatives:
1.
2.
3.
4.
5.

---

Focus Area 2: Logs Observability
What initiatives reveal challenges around log management, incident response, 
audit logging, or compliance?

Look for: current log tooling (Splunk, ELK, Sumo Logic), regulatory 
requirements (SOX, PCI-DSS, HIPAA, DORA, FedRAMP), SIEM investments, 
MTTR reduction goals, security operations programs, compliance audit 
announcements, log volume or cost challenges, Cribl or pipeline tools.

Top 5 Logs Observability Initiatives:
1.
2.
3.
4.
5.

---

Focus Area 3: Cloud Observability
What cloud infrastructure and operations initiatives is [COMPANY NAME] running?

Look for: cloud provider partnerships or migrations (AWS, Azure, GCP), 
Kubernetes or container adoption, multi-cloud or hybrid strategy, FinOps 
or cloud cost programs, platform engineering or IDP investments, SRE team 
buildout, cloud migration milestones.

Top 5 Cloud Observability Initiatives:
1.
2.
3.
4.
5.

---

Close with a Best Bets summary: which 1–2 initiatives across all three 
areas represent the strongest immediate Dynatrace opportunity and why.
```

---

## PROMPT 4 — Dynatrace Capability Mapping

> *Run after Prompt 3.*

---

```
Map each of the 15 initiatives identified for [COMPANY NAME] to specific 
Dynatrace capabilities. Use precise Dynatrace product and feature names.

For each initiative provide:

Dynatrace Capability: The specific product or feature that addresses this.
Reference these by their correct names:
- Dynatrace AI Observability app (GA January 2026)
- Dynatrace Intelligence — agentic operations system (launched Perform 2026)
- Dynatrace Assist — AI-powered investigation and action (evolution of Davis CoPilot)
- Davis® AI — causal AI engine for deterministic root cause analysis
- Grail™ — unified data lakehouse (logs, metrics, traces, events, topology)
- Log Management and Analytics powered by Grail
- OpenPipeline — centralized log routing, filtering, and enrichment
- Smartscape — real-time dependency graph (new experience, GA 2026)
- Infrastructure Observability / Kubernetes monitoring
- Cloud Platform Operations (AWS GA, Azure/GCP Preview)
- Dynatrace MCP Server (remote, GA 2026)
- Application Security

Dynatrace Differentiator: Why Dynatrace wins here over what they're using.
Use these specific points where they apply:
- Davis Causal AI vs. statistical alerting: we identify root cause 
  deterministically — competitors surface anomalies and send you on a hunt
- Grail vs. Splunk: no indexing, no schemas, no rehydration — petabytes 
  queryable in real time at dramatically lower TCO
- Full-stack correlation: logs + traces + metrics + topology in one platform, 
  one query language (DQL), one data lakehouse
- AI Observability with OpenTelemetry across the full AI stack: infrastructure 
  → model → semantic → orchestration → application layers
- Agentic framework support (GA): Amazon Bedrock AgentCore, Bedrock Strands, 
  LangChain Agents, Google ADK, OpenAI Agents SDK, MCP
- Kubernetes: GigaOm Leader and Outperformer, two consecutive years (2026)
- NVIDIA Enterprise AI Factory validated integration
- New Smartscape: real-time dependency graph with domain-specific views — 
  cloud, Kubernetes, services, problem blast radius

Format as a table, then write a 3-sentence "Dynatrace Platform Story" 
for this specific account that an AE can use in the first two minutes 
of the conversation.
```

---

## PROMPT 5 — Talking Points by Focus Area

> *This is the core of your conversation prep. Run after Prompt 4.*

---

```
Generate a set of ready-to-use talking points for the conversation with 
[COMPANY NAME], organized by focus area. These are for a warm, consultative 
discussion — not a pitch. The goal is to open dialogue, show we understand 
their environment, and connect what we just released to what they care about.

For each focus area, produce:

1. WHAT WE SEE (1–2 sentences)
   An insight about their environment or initiatives based on our research. 
   Use their language and reference something specific. 
   Frame it as: "Based on what we're seeing at [COMPANY NAME]..."

2. WHY IT MATTERS NOW (1–2 sentences)
   The business or technical urgency behind this initiative — 
   what happens if they don't address it?

3. WE JUST RELEASED / WE JUST CAME OUT WITH (2–3 bullets)
   Reference the most relevant recent Dynatrace releases for this area. 
   Use conversational language: "We just came out with...", 
   "Something we just released that I think is relevant here...", 
   "We just went GA on..."

   Ground these in the actual recent releases found in the research:
   - AI Observability: AI Observability app (GA January 2026), 
     agentic framework support (Bedrock AgentCore, Bedrock Strands, 
     LangChain, Google ADK, OpenAI Agents SDK, MCP), 
     Dynatrace Intelligence (Perform 2026), A/B testing for LLMs, 
     data governance and audit trails for AI services, 
     NVIDIA Enterprise AI Factory integration
   - Logs Observability: Investigations app (central Grail investigation hub), 
     OpenPipeline log forwarding and enrichment, new Dynatrace Logs app 
     (automatic message extraction, DQL editor), Dynatrace Assist for 
     natural language log investigation
   - Cloud Observability: Cloud Platform Operations for AWS (GA), 
     Azure and GCP (Preview), new Smartscape real-time dependency graph 
     with domain views (Kubernetes, problem blast radius, service dependency, 
     AWS EC2 ecosystem), Kubernetes extended object support 
     (Ingress, NetworkPolicies, CRDs, PVCs, ConfigMaps)

4. THE BRIDGE QUESTION (1 question)
   A single open-ended question that connects what you just shared to 
   their experience. Designed to get them talking, not to close.
   Example format: "I'm curious — how are you currently handling X?"

---

Focus Area 1: AI Observability
Focus Area 2: Logs Observability  
Focus Area 3: Cloud Observability

Then produce a CONVERSATION OPENER (3–4 sentences total):
A way to start the meeting that proves you did your homework, 
references something specific from the research, and sets a collaborative 
tone. Not a pitch. Not a product intro.
```

---

## PROMPT 6 — Champion & Persona Identification

> *Run after Prompt 5.*

---

```
Based on everything researched about [COMPANY NAME], identify the right 
buyers and internal champions for each focus area.

For each focus area provide:

Primary Economic Buyer: The executive-level title most likely to own 
the budget and feel this as a business risk.

Technical Champion: The practitioner or manager who evaluates, advocates 
for, and implements Dynatrace. Who loses sleep over this problem?

Likely Blocker: Who might push back and why? 
(existing vendor lock-in, build-vs-buy preference, competing budget priorities)

Named Individuals (if found): Based on LinkedIn profiles, press mentions, 
or job postings, do any specific people at [COMPANY NAME] match these 
personas? Name them if identifiable.

Recommended Entry Point: Who do we reach first and why — top-down 
(executive) or bottom-up (practitioner)?

Focus areas to map:
- AI Observability → (VP AI/ML, Chief Data Officer, AI Platform Lead, 
  Head of Responsible AI, Chief Risk Officer)
- Logs Observability → (CISO, VP Security Ops, Head of Platform Engineering, 
  Compliance Officer, VP Infrastructure)
- Cloud Observability → (CTO, VP Engineering, Head of SRE, 
  VP Platform Engineering, FinOps Lead)

Close with a recommended account entry strategy in 3–4 sentences: 
which focus area to lead with, which persona to target first, 
and the opening narrative.
```

---

## PROMPT 7 — Conversation Prep

> *Run last. Produces your meeting brief.*

---

```
Using the full analysis for [COMPANY NAME], produce a pre-meeting 
conversation brief that the account team can use to walk into any 
customer or prospect discussion prepared and confident.

The brief should include:

ACCOUNT SNAPSHOT (3–4 sentences)
What they do, where they are in their technology journey, 
and what's driving their agenda right now.

WHAT WE KNOW ABOUT THEIR ENVIRONMENT
A short bullet list of the most important things we learned 
from the research — things the customer would be impressed 
we already knew.

TOP OPPORTUNITY (1–2 sentences)
The single strongest Dynatrace opportunity at this account 
and why the timing is right.

MEETING AGENDA SUGGESTION
A proposed flow for a 30–60 minute conversation:
- Opening (prove we did our homework)
- Discovery (3 questions, one per focus area)
- Dynatrace relevance (tie to their specific initiatives)
- "We just came out with" moment (1–2 relevant recent releases)
- Agreed next step

DISCOVERY QUESTIONS (3 total, one per focus area)
Each question should:
- Reference something specific from the research
- Be open-ended
- Be tied to a business outcome, not a feature

NEXT STEP OPTIONS
Offer three possible next steps of increasing commitment:
- Low: share a relevant resource or case study
- Medium: a technical deep dive or demo on one specific area
- High: a platform assessment or environment review

THINGS TO LISTEN FOR
3–5 phrases or topics that, if the customer mentions them, 
signal a strong Dynatrace fit. These should be tied to 
what we know about their environment.
```

---

## PROMPT 8 — Top 5 Account Opportunities

> *Run last. This is the final deliverable of the entire workflow.*

---

```
You have now completed a full analysis of [COMPANY NAME] across company 
research, competitive tool detection, initiative analysis, Dynatrace 
capability mapping, talking points, persona identification, and 
conversation prep.

Using everything gathered, produce the Top 5 Opportunities for the 
Dynatrace account team at [COMPANY NAME]. These should be the five 
most important things the team should focus on — ranked by priority, 
strength of evidence, and potential business impact for both [COMPANY NAME] 
and Dynatrace.

Format each opportunity exactly as follows:

---

OPPORTUNITY #[1–5]
Focus Area: [AI Observability / Logs Observability / Cloud Observability]
Priority: [Critical / High / Medium]

THE OPPORTUNITY (2–3 sentences)
What is the specific initiative or pain point at [COMPANY NAME]? 
Why does it matter to their business right now? 
What happens if they don't address it?

THE EVIDENCE (bullet list)
- Source 1: [quote or finding from research]
- Source 2: [quote or finding from research]
- Source 3: [quote or finding from research — job posting, 10-K language, 
  press release, blog post, etc.]

DYNATRACE FIT (2 sentences)
Which specific Dynatrace capability addresses this, and what is the 
single most compelling differentiator for this opportunity?

WE JUST CAME OUT WITH (1–2 sentences)
The most relevant recent Dynatrace release to drop into the conversation 
for this opportunity. Use natural, conversational language.

WHO TO ENGAGE
- Economic Buyer: [title]
- Technical Champion: [title]
- Named individual (if identified): [name and title if found in research]

THE OPENING LINE (1 sentence)
A single sentence the AE or SE can say to open this topic in the 
conversation — specific to [COMPANY NAME], not generic.

---

After all 5 opportunities, provide:

ACCOUNT TEAM ACTION PLAN
A prioritized list of the next 3 actions the team should take this week 
to advance these opportunities. Be specific — name the opportunity, 
the action, and who owns it (AE or SE).

WATCH LIST
2–3 signals the team should monitor over the next 90 days that would 
move any of these opportunities from warm to urgent 
(e.g., a new job posting, a compliance deadline, a leadership hire, 
a cloud vendor announcement, a public incident).
```

---

## PROMPT 9 — Account Plan Output

> *Run after Prompt 8 in the same conversation. The JSON output is saved to `memory/[company-slug]-account-plan.json` and then written directly into the FY27 Account Plan spreadsheet by running `python populate-account-plan.py`.*

---

```
You have now completed a full analysis of [COMPANY NAME]. Using everything 
gathered, produce a single JSON object. Output ONLY the raw JSON — no 
explanation, no markdown fences, nothing else. Use exactly these key names.
Use "" for any field where data was not found.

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

## Standing Talking Points — "We Just Came Out With"

Use these in any conversation regardless of the company. Updated based on Dynatrace Perform 2026 and the February 2026 Release Radar.

---

### AI Observability — What's New

> **"We just went GA on the Dynatrace AI Observability app."**
Purpose-built to observe AI workloads end-to-end — from agents and LLMs to orchestration layers and tools. Covers cost visibility (token consumption, caching impact), prompt and model tracing across multi-step flows, A/B testing across model and prompt variants, and enterprise-grade governance views including guardrail outcomes for auditability.

> **"We just expanded agentic framework support."**
We now support Amazon Bedrock AgentCore, Bedrock Strands, LangChain Agents, Google Agent Development Kit, OpenAI Agents SDK, and Model Context Protocol (MCP) — all unified via OpenTelemetry for end-to-end visibility across agents, tools, models, and dependencies.

> **"We just launched Dynatrace Intelligence."**
The industry's first agentic operations system. It fuses deterministic insights from Davis AI — grounded in causal topology via Smartscape — with agentic AI that can safely reason, decide, and act within defined guardrails. This isn't just monitoring; it's autonomous prevention, remediation, and optimization.

> **"We just released data governance and audit trails for AI services."**
Every AI input and output logged without sampling. Full audit trail queryable in real time via Grail. Built specifically for organizations that need to demonstrate AI accountability to regulators or internal governance boards.

---

### Logs Observability — What's New

> **"We just released the Investigations app."**
A central starting point for exploring analytical insights across all Grail data. Practitioners get immediate access to large DQL result analysis, query pivoting by metadata, investigation history, and cross-signal correlation across logs, metrics, events, and traces — all in one place.

> **"We just released OpenPipeline log forwarding and enrichment."**
Centralized routing of logs to external cloud storage at ingest or after processing, with consistent governance and integration. One place to filter, enrich, and govern all log data before it goes anywhere.

> **"The new Dynatrace Logs app just launched."**
Fully powered by Grail. It automatically extracts human-readable log messages from structured records — even if buried in nested fields — and surfaces them in a dedicated column. The new in-app DQL editor translates filter selections into DQL code in real time, making log investigation accessible to practitioners at every skill level.

> **"Dynatrace Assist is now available for log investigation."**
Ask a question in plain language. Get an answer grounded in Grail data and enriched with Smartscape topology. No need to write a query from scratch or know which log fields to look at.

---

### Cloud Observability — What's New

> **"We just went GA on Cloud Platform Operations for AWS."**
Fully managed cloud connections with a guided wizard — no extra infrastructure, no ActiveGate needed for CloudWatch ingest. Unified metrics, logs, and events across AWS in a single platform, enriched with topology-aware context. Shifts teams from reactive monitoring to proactive cloud operations built around three outcomes: prevention, remediation, and optimization.

> **"Azure and GCP are now in preview for the same capability."**
Organizations running multi-cloud can extend the same unified operations model to Azure and Google Cloud. One platform, one experience, one data layer (Grail) across all three.

> **"We just released a completely new Smartscape experience."**
A real-time dependency graph with domain-specific views: Kubernetes overview, service dependency graph, problem blast radius, AWS EC2 ecosystem, and infrastructure overview. It now includes fully native cloud entities with raw cloud and Kubernetes object JSON, and agentless cloud data ingest — so teams move from "watching signals" to understanding true cause-and-effect across hybrid environments.

> **"Dynatrace was just named a Leader and Outperformer in the 2026 GigaOm Radar for Kubernetes Observability — two consecutive years."**
If Kubernetes is anywhere in their environment, this is a credible data point to put on the table.

---

## Quick Reference: Dynatrace Capability Cheat Sheet

| Focus Area | Dynatrace Capability | Core Differentiator |
|------------|---------------------|---------------------|
| AI Observability | AI Observability app (GA Jan 2026) | End-to-end agent + LLM + orchestration tracing; cost visibility; A/B testing |
| AI Observability | Dynatrace Intelligence | Deterministic + agentic AI fused — autonomous prevention, remediation, optimization |
| AI Observability | Grail audit trails | Every AI input/output logged without sampling; real-time queryable |
| Logs Observability | Log Management & Analytics powered by Grail | No indexing, no schemas, no rehydration — petabyte scale, lower TCO than Splunk |
| Logs Observability | Investigations app | Central Grail investigation hub — logs, metrics, traces, events in one workflow |
| Logs Observability | OpenPipeline | Centralized log routing, enrichment, and governance at ingest |
| Logs Observability | Dynatrace Assist | Natural language log investigation grounded in Grail + Smartscape context |
| Cloud Observability | Cloud Platform Operations | AWS GA; Azure/GCP Preview — no ActiveGate, unified metrics/logs/events |
| Cloud Observability | New Smartscape | Real-time dependency graph with domain views; raw cloud/K8s object JSON |
| Cloud Observability | Infrastructure Observability | GigaOm Kubernetes Leader & Outperformer 2026 (2 consecutive years) |

---

## Tips for Consistent Results

**One conversation, all 7 prompts.** Never start a new chat mid-workflow — context is cumulative.

**Name the company precisely.** Add industry and geography context for common names: *"Publix Super Markets, the employee-owned grocery chain headquartered in Lakeland, Florida."*

**Existing customers — add this to Prompt 1:**
*"[COMPANY NAME] is an existing Dynatrace customer. Also identify their known use cases, any public case studies or references, and signals about unused platform capabilities or expansion whitespace."*

**Competitive situations — add this to Prompt 4:**
*"[COMPANY NAME] appears to be running [Splunk / Datadog / New Relic]. Emphasize displacement talking points specific to that vendor."*

**Push back on weak evidence.** If a Confidence level comes back Low, ask: *"Is there stronger evidence for this, or should we replace it with a better-supported initiative?"*

**Layer in what you know.** Public research finds what they publish. Add internal intel from Salesforce, prior call notes, or partner conversations before running Prompt 7.

---

*Dynatrace Sales Enablement | For internal use only*
*Sources: Dynatrace Release Radar (February 2026), Perform 2026 Press Release, dynatrace.com/news*
