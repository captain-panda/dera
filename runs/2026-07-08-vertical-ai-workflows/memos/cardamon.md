# Cardamon — WATCH

> AI compliance co-pilot for regulated financial businesses

**Score: 68/100** (thesis v1, confidence: medium) · YC Winter 2025 · team of 2 · [https://cardamon.ai/](https://cardamon.ai/)

## The call: WATCH

Cardamon fits the vertical AI workflow thesis reasonably well by focusing on automating regulatory compliance workflows for regulated financial firms, with a credible product spanning horizon scanning, obligation mapping, gap analysis, and regulatory Q&A, and a strong founder team with direct experience of the problem at Revolut [E1][E2][E3]. The main gaps are limited verifiable traction (no named customers, no revenue) and unclear depth of workflow ownership and system-of-record integrations, which constrain wedge sharpness and defensibility despite promising early signals like several current firms helped and claimed global coverage [E2][E3]. Overall this looks like a promising regtech AI play worth monitoring rather than an obvious immediate bet at seed on the available data.

## Product

Cardamon is an AI-powered platform for regulated financial firms that ingests relevant regulations, determines applicability to each firm, and takes compliance officers from regulation to obligations to product requirements in minutes instead of weeks [E1][E2]. The product provides multiple AI “agents”: Horizon Scanning to continuously monitor and detect regulatory updates, enforcement actions, and industry news relevant to a customer’s specific products, activities and markets, with summaries, categorizations, impact assessments, urgency levels, recommended actions, audit trails and source links [E3]; Obligation Mapping to transform dense regulations into article-level obligations tailored to the business, classify what is applicable, and prioritise obligations by risk using the firm’s own risk framework [E2][E3]; Gap Analysis to ingest internal policies, procedures and controls, map them to regulatory obligations, identify coverage gaps, and generate tailored policy/control language to remediate them [E3]; and an AI Reg Search Agent to answer compliance questions by searching mapped regulations, policies, and controls, including cross-jurisdiction comparisons, with every answer grounded in underlying regulation and source-linked [E3]. Compliance officers can edit, save, and download regulatory mappings as CSVs, indicating at least basic export/write-out capabilities from the platform [E2]. They claim the system standardizes regulatory mapping with up to ~90% first-pass accuracy and reduces time from weeks–months to hours–days (up to 95% faster), with the value proposition of paying back in under a month [E3].

## Team

Two-founder team with strong fintech and compliance-adjacent experience: CEO Areg was a Product Owner at Revolut leading Diversified Assets & Engagement teams, managing 14 engineers and launching ETFs, EU stocks and bonds to millions of customers, and previously worked in management consulting and studied Mechanical Engineering at Imperial College London [E2]. CTO Dmytro was a Senior Software Engineer at Revolut, leading backend development of ETFs and EU stocks to millions of customers, and the two founders worked together for ~4 years in the same investment product team, giving them demonstrated ability to ship complex, regulated financial products together [E2]. They directly experienced the pain of compliance blocking product launches at Revolut, where products ready to launch were stuck in “compliance limbo” for weeks, which motivated them to build Cardamon [E1][E2].

## Market

Cardamon targets “regulated financial businesses” broadly, including financial firms facing complex regulations that make it painful to launch and maintain products in a compliant way [E1][E2]. The users are compliance officers and product teams at regulated firms, particularly those launching new products or entering new markets and needing to map regulations to obligations, controls, and policies efficiently [E1][E2][E3]. The platform positions itself as a global solution, claiming coverage of 60+ jurisdictions across six continents, tracking 950+ regulatory changes daily from hundreds of sources, with region-specific messaging for North America, UK, EU, Asia & Oceania, Africa, and Central & South America, and support for regulations in any language via translations [E3]. The core economic pain points are manual, inefficient regulatory mapping and scanning processes that require sifting through thousands of pages of regulation, transposing them into product requirements, controls and policies, and consuming hundreds of hours per compliance employee, often delaying product launches for weeks [E1][E2].

## Scorecard

| Dimension | Score | Rationale |
|---|---|---|
| Wedge specificity | 15/25 | The wedge is automating regulatory compliance workflows for regulated financial firms, specifically taking compliance teams from raw regulation to mapped obligations, product requirements, controls, policies, and gap analyses, with additional modules for horizon scanning and regulatory search [E1][E2][E3]. This is clearly within one vertical (regulated financial businesses) but spans several related workflows (horizon scanning, obligation mapping, gap analysis, Q&A) rather than one narrowly-defined process, and there is no evidence of deep write-back into systems of record beyond the ability to edit, save, share, and export mappings as CSVs, limiting wedge specificity and workflow ownership [E2][E3]. |
| Team | 22/25 | The founding team combines a strong technical founder (Senior Software Engineer at Revolut leading backend development for ETFs and EU stocks) with a product founder who led Diversified Assets & Engagement teams at Revolut, managing 14 engineers and launching investment products to millions of users, and they have worked together in the same product team for about four years [E2]. They personally experienced the pain of regulatory compliance slowing product launches at Revolut, which directly informed Cardamon’s problem focus [E1][E2]; this combination of fintech domain proximity, demonstrated shipping experience at scale, and product/engineering pairing merits a high but not perfect score given lack of explicit evidence on startup execution velocity to date. |
| Why now & market pull | 14/20 | Financial firms face an ongoing and complex regulatory environment where compliance teams must sift through thousands of pages of regulations, manually map them into obligations, product requirements, controls, and policies, and spend hundreds of hours per compliance employee, often delaying launches for weeks—an acute and chronic pain point [E1][E2]. Cardamon leverages AI agents to automate mapping, horizon scanning across hundreds of regulatory sources with 950+ daily changes tracked, and auditable, source-linked analyses [E3], which aligns with a broader secular shift toward AI-assisted knowledge work and increasing regulatory burdens; however, the evidence does not explicitly articulate a new regulatory shock or 2024–25-specific inflection beyond the generic AI opportunity, so the timing story is solid but not exceptional [E1][E2][E3]. |
| Traction & freshness | 8/15 | Cardamon is an active YC W25 company with a public product described on its website and a Launch YC post, indicating at least a launched product rather than a concept [E2][E3]. They state they are "already helping several firms" cut hundreds of hours from regulatory mapping work [E2] and claim to power 45M+ end users alongside coverage of 60+ jurisdictions and 950+ daily regulatory changes [E3], but there are no named customers, no revenue figures, and no independent validation, so while there are signs of early adoption, the level of concrete, verifiable traction is still limited at this stage. |
| Defensibility | 9/15 | Defensibility comes from owning structured regulatory mappings and customer-specific overlays: Cardamon ingests regulations from hundreds of sources across 60+ jurisdictions, tracks 950+ daily changes, maps obligations to each firm’s products, activities, risk methodology, and internal policies/controls, and maintains auditable, source-linked outputs [E2][E3]. This generates proprietary data exhaust (obligation mappings, gap analyses, policy/control templates) tied to each customer’s risk framework [E2][E3], which can create switching costs, but the absence of clear system-of-record integrations or exclusive data partnerships, and the fact that many features resemble an AI layer on top of regulatory texts, mean the solution could be partially replicable by incumbents or new entrants, leading to only moderate defensibility. |

## Risks

- Wedge is broad across multiple compliance workflows (horizon scanning, obligation mapping, gap analysis, search) for all regulated financial businesses rather than a single narrowly scoped workflow in a tight sub-vertical, which may dilute focus and make initial product-market fit harder to nail.
- The platform appears to stop at analysis, recommendations, and CSV export/sharing, with no explicit evidence of deep integrations or write-back into systems of record like GRC platforms, ticketing, or core banking systems, which could limit workflow lock-in and allow incumbents with system-of-record access to replicate similar AI features.
- Compliance is a high-stakes domain; relying on an AI system that claims up to ~90% accuracy in mappings and automated gap detection/remediation may face resistance from conservative compliance teams and regulators if error modes or accountability are unclear, potentially slowing adoption despite the stated auditability and source-linking features.
- Incumbent regtech and compliance software providers that already have embedded relationships, data feeds, and system-of-record position could add similar AI-assisted mapping, scanning, and search capabilities, reducing Cardamon to a feature competitor rather than a must-have workflow system.
- Go-to-market and revenue model are unspecified; while they state they are helping several firms and powering 45M+ end users, the lack of named customers or clear deployment context suggests possible early-stage GTM risk and uncertainty about repeatable enterprise sales motion.

**Open questions:**

- What specific sub-verticals within regulated financial businesses (e.g., neobanks, brokers, insurers, asset managers) are currently using Cardamon, and where is traction strongest?
- How is Cardamon priced (per seat, per entity, per volume of regulations/events) and what is the current ARR or revenue run-rate?
- What are customer retention and engagement metrics (e.g., number of active firms, seats per firm, daily/weekly active users, workflows per user)?
- How exactly is the claimed 45M+ end users metric calculated—does it refer to end-customers of client firms, and how many distinct client firms does that represent?
- What system-of-record integrations exist today (GRC tools, policy management systems, ticketing/workflow tools, core banking/ledger), and is there any ability to automatically create or update controls/policies in those systems?
- How do they validate and monitor the accuracy of AI-generated mappings and gap analyses over time, and what guardrails or human-review workflows are in place for high-risk decisions?
- Are there any regulatory approvals, audits, or external validations (e.g., Big 4 partnerships, law firms) backing the use of AI in this context?
- What is the underlying AI/ML architecture (e.g., use of large language models, retrieval systems) and how do they handle data privacy, jurisdiction-specific data residency, and model training on sensitive client data?
- How many of the claimed 60+ jurisdictions are in production use by customers versus being technically available but unused?
- Are there specific named flagship customers (banks, fintechs, insurers) willing to be public references, and what ROI metrics do they report (time saved, FTE reduction, faster time-to-launch)?

## What would change my mind

1. Evidence of 3–5 named, reputable regulated financial institutions (e.g., banks, large fintechs, insurers) using Cardamon in production with quantified ROI (time-to-launch reduction, FTE savings, or audit outcomes).
2. Demonstrated deep integrations where Cardamon not only analyzes but writes back into systems of record (GRC platforms, policy management, ticketing/issue tracking), making it the default workflow hub for compliance teams.
3. Verified revenue and retention metrics—e.g., low churn, meaningful ARR with multi-entity deployments, and expanding usage across multiple workflows (horizon scanning, mapping, gap analysis, search) within the same customers.

## Data gaps

- No matching HN stories found (freshness falls back to YC launch date)
- Current revenue, pricing model, and size of contracts or pilots are not disclosed.
- No named reference customers or case studies are provided, despite claims of helping several firms and powering 45M+ end users.
- There is no detail on user engagement and retention metrics (active users, frequency of use, depth of workflow coverage per customer).
- The nature and depth of integrations with existing compliance/GRC systems, ticketing tools, or other systems of record are unspecified.
- The underlying AI/ML stack, including use of LLMs, retrieval, fine-tuning, and data governance mechanisms, is not described.
- There is no information on regulatory stance, legal reviews, or external validation (e.g., law firm partnerships, audits) of their AI-generated outputs.
- Competitive landscape and how Cardamon differentiates from existing regtech/compliance tools are not discussed.
- Security, privacy, and data residency assurances—critical for regulated financial customers—are not covered in the evidence.

## Sources

- [E1] YC API record: Cardamon — https://yc-oss.github.io/api/batches (fetched 2026-07-08T09:02:04+00:00)
- [E2] YC company page: Cardamon — https://www.ycombinator.com/companies/cardamon (fetched 2026-07-08T09:02:04+00:00)
- [E3] Website homepage: Cardamon — https://cardamon.ai/ (fetched 2026-07-08T09:02:04+00:00)
