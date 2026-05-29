# Company Analysis Playbook
## AI Observability | Logs Observability | Cloud Observability

**Audience:** Account Executives & Sales Engineers
**Purpose:** A repeatable methodology for researching and analyzing target companies to uncover opportunities aligned to Dynatrace's three core focus areas.

---

## How to Use This Playbook

This playbook walks you through **where to look** and **what to look for** when analyzing a prospect or customer. Use it before an initial discovery call, to prep for a QBR, or to build a targeted outreach narrative. The goal is to walk into every conversation with evidence — not assumptions.

Each section covers one of our three focus areas. Work through all three for a complete picture, or jump to the section most relevant to your opportunity.

---

## Part 1: Where to Look — Research Sources

Before diving into the three focus areas, here are the primary sources you should pull from for any company analysis. Each source type surfaces different kinds of signals.

### SEC Filings (10-K / 10-Q) — Public Companies Only
The annual report (10-K) is one of the richest sources of unfiltered strategic intent. Look specifically at:
- **Item 1 – Business:** Overview of technology infrastructure, digital initiatives, and strategic priorities.
- **Item 1A – Risk Factors:** This is gold. Companies are required to disclose technology risks. Look for language around cloud complexity, data management, AI risk, security and compliance, and system reliability. If they mention it as a risk, they're actively thinking about it.
- **Item 7 – MD&A (Management Discussion & Analysis):** Where executives discuss what's driving the business. Technology investments often surface here when they're material to performance.
- **How to find it:** Search [SEC EDGAR](https://www.sec.gov/cgi-bin/browse-edgar) by company name, or go directly to the company's Investor Relations page.

### Job Postings
Job listings are a real-time window into a company's technology investments and pain points. A company hiring aggressively in a particular area is signaling where they're spending — and often struggling.
- **Where to look:** LinkedIn Jobs, Indeed, the company's own careers page, Glassdoor.
- **Tip:** Search by job title AND technology keywords (e.g., "Kubernetes," "OpenTelemetry," "Splunk," "LLM," "MLOps").

### Press Releases & News
Companies announce technology milestones, vendor partnerships, platform launches, and digital transformation programs through press releases and trade media.
- **Where to look:** The company's newsroom, Google News, PR Newswire, Business Wire, industry trade publications.
- **Tip:** Search `[Company Name] + cloud migration`, `[Company Name] + AI`, `[Company Name] + digital transformation`.

### Engineering & Technology Blogs
Many companies publish engineering blogs where their technical teams share the tools, architectures, and challenges they're working through. This is some of the most candid and technically detailed information available publicly.
- **Where to look:** Medium, Substack, the company's own tech blog (often at `engineering.[company].com` or `tech.[company].com`), Dev.to.

### LinkedIn (Company & People Pages)
- **Company page:** Look at recent posts, job listings, and "Life" tab for technology culture signals.
- **Employee profiles:** Look at what technologies employees list as skills. A cluster of employees with Kubernetes, Prometheus, or Datadog experience tells a story.
- **Executive posts:** CTOs, VPs of Engineering, and CDOs often post about strategic priorities and technology investments.

### Conference Talks & Podcasts
KubeCon, AWS re:Invent, Google Cloud Next, and similar conferences publish talk recordings. If a company's engineers are presenting there, you can learn exactly what they're building and what problems they're solving.
- **Where to look:** YouTube (conference channels), conference websites, Spotify/Apple Podcasts.

### GitHub & Open Source Contributions
If the company has a public GitHub org, you can see what tools and frameworks they're using, what open source projects they contribute to, and how their engineering team is structured.
- **Where to look:** `github.com/[company-name]`

### Analyst Reports (Gartner, Forrester, IDC)
If your company has access, analyst reports provide industry-level context on where companies in a given vertical are investing in technology. Useful for framing conversations with executives.

---

## Part 2: AI Observability Analysis

### What It Is (for context)
AI Observability is the practice of monitoring the inputs, outputs, behavior, and performance of AI models — including LLMs and agentic AI — in production. It answers the question: *"Is my AI doing what I think it's doing, and is it doing it safely?"*

### Who Has This Need
Any company that is building, deploying, or consuming AI models internally — whether custom-built ML models, fine-tuned LLMs, or third-party AI APIs integrated into their products or workflows.

---

### Where to Look for AI Observability Signals

**10-K / Annual Report**
- Risk factors mentioning AI, machine learning, model risk, or algorithmic decision-making
- Disclosures about AI-related regulatory exposure (NIST AI RMF, EU AI Act, sector-specific AI regulation)
- Capital expenditure mentions tied to AI infrastructure or data platforms

**Job Postings — Key Titles to Watch**
- ML Engineer, MLOps Engineer, AI Platform Engineer
- LLM Engineer, Prompt Engineer, AI Product Manager
- Responsible AI Lead, AI Governance Analyst
- Data Scientist with production deployment responsibilities

**Job Posting Keywords to Search**
- "model monitoring," "model drift," "LLM observability," "AI governance"
- "responsible AI," "AI risk," "AI compliance"
- "MLflow," "Weights & Biases," "Arize," "LangSmith," "OpenTelemetry for AI"

**Press Releases & News**
- Announcements of AI product launches or internal AI programs
- Partnerships with AI vendors (OpenAI, Anthropic, AWS Bedrock, Azure OpenAI, Google Vertex)
- Mentions of AI governance frameworks or compliance initiatives

**Engineering Blogs**
- Posts about LLM integration, RAG architectures, or agentic workflows
- Posts about model evaluation, A/B testing AI outputs, or safety guardrails

**LinkedIn & Conference Talks**
- Employees listing AI/ML platform skills
- Engineering talks at MLOps World, NeurIPS Industry Track, AWS re:Invent AI sessions

---

### What to Look For — AI Observability Signals

| Signal | What It Means |
|--------|--------------|
| AI models in production (not just R&D) | Active need for performance and behavior monitoring |
| Multiple AI models or vendors | Complexity requiring unified observability |
| Regulatory language around AI (NIST, EU AI Act) | Governance and audit trail requirements |
| "Responsible AI" team or role | Formal accountability structure — needs tooling to back it up |
| LLM or GenAI integration in customer-facing products | High stakes; errors are visible to end users |
| AI mentioned as a risk factor in 10-K | Leadership is aware of risk but may lack the tooling to manage it |
| No mention of model monitoring tools | Gap — they're flying blind in production |

---

### Discovery Questions to Ask (AI Observability)
- How are you monitoring the performance and behavior of your AI models once they're in production?
- When a model produces an unexpected output, how do you trace back what happened?
- How are you tracking things like model drift, latency, or token usage at scale?
- Are there any regulatory or governance requirements driving how you think about AI accountability?
- How are you thinking about the NIST AI RMF GOVERN function as you scale your internal AI programs?

---

## Part 3: Logs Observability Analysis

### What It Is (for context)
Logs Observability goes beyond traditional log management — it's about making log data actionable, searchable, and connected to the broader context of your environment (traces, metrics, events) so teams can understand what happened, why, and what to do about it.

### Who Has This Need
Any organization running complex distributed systems — especially those dealing with high log volumes, compliance requirements, or slow/painful incident investigation workflows.

---

### Where to Look for Logs Observability Signals

**10-K / Annual Report**
- Risk factors mentioning data integrity, audit logging, incident response, or regulatory compliance (SOX, HIPAA, PCI-DSS, DORA)
- References to legacy IT systems or technical debt
- Mentions of data governance or data management investments

**Job Postings — Key Titles to Watch**
- Site Reliability Engineer (SRE), Platform Engineer, DevOps Engineer
- SIEM Analyst, Security Operations (SecOps), Compliance Engineer
- Log Management Engineer, Observability Engineer

**Job Posting Keywords to Search**
- "Splunk," "Elastic," "ELK," "Datadog Logs," "Sumo Logic," "Grafana Loki"
- "log aggregation," "log pipeline," "SIEM," "audit logs"
- "incident investigation," "root cause analysis," "MTTR"
- "OpenTelemetry," "log correlation"

**Press Releases & News**
- Security incidents or breaches (they'll need better logging after the fact)
- Compliance certifications or audit announcements (SOC 2, ISO 27001, PCI-DSS)
- Mentions of legacy system modernization

**Engineering Blogs**
- Posts about on-call processes, incident retrospectives, or reducing MTTR
- Posts about migrating off Splunk or dealing with log volume and cost
- Posts about compliance and audit log management

---

### What to Look For — Logs Observability Signals

| Signal | What It Means |
|--------|--------------|
| Splunk, ELK, or legacy SIEM in job postings | Likely high cost, complexity, or scaling pain |
| High SRE/on-call headcount | Reactive ops culture — logs are being reviewed manually |
| Recent security incident (public) | Logging gaps or poor correlation were likely a factor |
| Regulated industry (finance, healthcare, retail) | Mandatory audit logging and retention requirements |
| Mentions of "reducing MTTR" or "faster incident response" | Pain with current log search and correlation tools |
| Multiple logging tools mentioned | Fragmented approach — no unified log story |
| Cloud migration or microservices expansion | Log volume and complexity are growing, old tools can't scale |

---

### Discovery Questions to Ask (Logs Observability)
- Walk me through how your team investigates an incident today — how do you use log data in that process?
- How long does it typically take to get from an alert to root cause?
- What log management tools are you currently running, and are you happy with the cost and scalability?
- How are you handling compliance and audit log requirements across your environment?
- As you've moved to microservices or cloud, how has your log volume and complexity changed?

---

## Part 4: Cloud Observability Analysis

### What It Is (for context)
Cloud Observability gives teams unified, real-time visibility into the health, performance, and cost of their cloud infrastructure — across AWS, Azure, GCP, Kubernetes, and hybrid environments. It connects infrastructure metrics to application performance and business outcomes.

### Who Has This Need
Any organization running workloads in the cloud — especially those in active migration, managing multi-cloud environments, or running Kubernetes at scale.

---

### Where to Look for Cloud Observability Signals

**10-K / Annual Report**
- Capital expenditure mentions tied to cloud infrastructure
- Strategic partnerships with AWS, Azure, or GCP named explicitly
- Risk factors mentioning cloud availability, vendor dependency, or infrastructure resilience
- Mentions of "digital transformation," "cloud-first," or "hybrid cloud" strategy

**Job Postings — Key Titles to Watch**
- Cloud Infrastructure Engineer, Cloud Architect, Cloud Operations
- Kubernetes Engineer, Platform Engineer, DevOps/SRE
- FinOps Analyst, Cloud Cost Optimization Engineer
- Solutions Architect (AWS, Azure, GCP certified)

**Job Posting Keywords to Search**
- "Kubernetes," "EKS," "AKS," "GKE," "Helm," "Istio"
- "Terraform," "Pulumi," "infrastructure as code"
- "Prometheus," "Grafana," "CloudWatch," "Azure Monitor," "Datadog"
- "multi-cloud," "hybrid cloud," "cloud migration"
- "FinOps," "cloud cost," "cloud spend optimization"

**Press Releases & News**
- Cloud provider partnership announcements (AWS Premier Partner, Azure Migration Program, etc.)
- Data center closures or cloud migration milestones
- Kubernetes or container platform launches

**Engineering Blogs**
- Posts about Kubernetes platform engineering or internal developer platforms (IDPs)
- Posts about cloud cost optimization or FinOps
- Posts about multi-cloud architecture challenges

**GitHub**
- Terraform modules, Helm charts, or Kubernetes operators in public repos signal cloud maturity and complexity

---

### What to Look For — Cloud Observability Signals

| Signal | What It Means |
|--------|--------------|
| Active cloud migration (on-prem to cloud) | Observability gap during transition — high risk period |
| Multi-cloud environment (AWS + Azure + GCP) | Fragmented visibility; need unified layer |
| Kubernetes in production | Container-level observability is complex and often underdeveloped |
| FinOps roles or cloud cost mentions | Visibility into what's running and what it costs is lacking |
| Multiple cloud monitoring tools in job postings | Tool sprawl — paying for overlap, missing correlations |
| Cloud outages mentioned in news/10-K | Resilience and availability are top of mind |
| Legacy on-prem infrastructure still running | Hybrid visibility is needed |

---

### Discovery Questions to Ask (Cloud Observability)
- What does your cloud environment look like today — are you primarily on one cloud provider, or running multi-cloud?
- How are you currently monitoring the health and performance of your Kubernetes clusters?
- When you have a performance issue that spans your application and infrastructure, how do you correlate that today?
- How many different monitoring tools are your teams using across cloud, infrastructure, and application layers?
- How are you thinking about cloud cost visibility and optimization as your environment scales?

---

## Part 5: Putting It All Together — The Pre-Call Brief

Before any prospect or customer meeting, use the following structure to document your findings. Aim for one page per company.

---

**Company:** ___________________________
**Industry:** ___________________________
**Date of Research:** ___________________
**Prepared by:** ________________________

### Company Snapshot
*2–3 sentences on the company: size, industry, and what they do.*

### Technology Environment (What We Know)
*Summary of their tech stack, cloud provider(s), and infrastructure approach based on public signals.*

### AI Observability
- **Signals found:** *(job postings, press releases, 10-K language, blog posts)*
- **Key pain/opportunity:** *(in 1–2 sentences)*
- **Recommended opening question:**

### Logs Observability
- **Signals found:**
- **Key pain/opportunity:**
- **Recommended opening question:**

### Cloud Observability
- **Signals found:**
- **Key pain/opportunity:**
- **Recommended opening question:**

### Proposed Narrative / Email Hook
*1 paragraph that ties their specific signals to a Dynatrace conversation. This is your outreach or intro framing.*

---

## Quick Reference: Research Checklist

Before your next prospect meeting, check off what you've covered:

- [ ] Reviewed 10-K or annual report (Risk Factors, MD&A, Business section)
- [ ] Searched job postings for technology and observability keywords
- [ ] Checked the company newsroom and Google News for recent tech announcements
- [ ] Reviewed engineering blog (if available)
- [ ] Scanned LinkedIn for technology skill clusters and executive posts
- [ ] Checked GitHub org (if applicable)
- [ ] Completed the Pre-Call Brief template above

---

*Dynatrace Sales Enablement | For internal use only*
