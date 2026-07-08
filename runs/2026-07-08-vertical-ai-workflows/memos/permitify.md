# Permitify — WATCH

> AI co-pilot for building plan review and building code compliance

**Score: 50/100** (thesis v1, confidence: medium) · YC Winter 2025 · team of 2 · [https://permitify.com](https://permitify.com)

## The call: WATCH

Permitify is a focused vertical AI workflow on pre-submittal plan and code compliance review in construction, with strong founder domain experience from a prior permit-expediting business and a clearly articulated pain around permitting delays and understaffed building departments.[E1][E2][E3] However, current traction is unproven, the product sits as a standalone pre-check rather than deeply integrated workflow infrastructure, and there is little evidence of defensibility against incumbents or other AI tools beyond initial speed-to-market.[E2][E3] On balance this fits the thesis but looks early and exposed to platform risk, making it a company to watch rather than an immediate must-meet.

## Product

Permitify offers an AI pre-submittal plan review service that checks building plan sets and related documents (owner requirements, MDAs, variances, prior comments, firm standards) against city ordinances and engineering/construction standards, then returns a prioritized report of likely city comments, missing items, conflicts, and suggested next steps.[E3] The workflow is: users upload their plans and relevant documents (no login, no subscription), Permitify reviews the set, and within 1–3 hours delivers a clear, shareable report with each finding cited to the relevant code and sheet/page so users can verify issues before submitting to the city.[E3] The current commercial model is a flat $297 fee per review with a June launch promotion that includes one free re-review after plan updates and a “full refund + lunch” guarantee if the user is dissatisfied.[E3]

## Team

Two-person founding team led by Adam Chandler, who previously co-founded and scaled a permit-expediting company with his current co-founder from $0 to $40k ARR in the first month, serving clients across six states, and encountering the same permitting problems Permitify now targets.[E2] The team has clear domain proximity in permitting and construction workflows, but there is no explicit evidence of deep technical/ML backgrounds or shipping velocity for this company beyond launching the current product.[E1][E2][E3]

## Market

Permitify is focused on the building plan review and building code compliance workflow within the construction/real estate and govtech verticals, targeting the pain of city building departments that are described as understaffed, overworked, and facing pressure from builders who lobby to reduce their authority, even though these departments are often the only profitable/self-sustaining branch of local government.[E1][E2] The website positioning, however, currently targets project teams (developers, owners, civil engineers, architects, internal teams) seeking to catch likely city comments and avoidable review cycles before submission, emphasizing schedule risk, carry costs, and consultant time lost to repeated review cycles caused by scattered requirements across ordinances, standards, owner specs, MDAs, and prior comments.[E3] The wedge is thus a pre-submittal review tool in a highly specific regulatory workflow with clear economic costs from delays, though there is no direct evidence yet of formal adoption by city governments themselves.[E1][E2][E3]

## Scorecard

| Dimension | Score | Rationale |
|---|---|---|
| Wedge specificity | 17/25 | The product is tightly focused on a specific workflow—building plan review and code compliance in construction/real estate—offering AI pre-submittal review of plan sets and associated documents against city ordinances, engineering standards, and owner/firm requirements, and returning a detailed, prioritized report of likely city comments and missing items.[E1][E2][E3] It clearly owns the intake (plan upload) and decision/reporting layer but currently appears to stop at a shareable report without integration or write-back into systems of record like permitting portals or BIM tools, so it is a strong vertical wedge but not yet full workflow infrastructure.[E3] |
| Team | 12/25 | The CEO, Adam Chandler, and his co-founder previously built and scaled a permit-expediting company to $40k ARR in the first month across six states, directly encountering the permitting and plan-review problems Permitify now addresses, which is strong evidence of domain proximity and some execution capability.[E2] However, the team is only two people with no explicit description of technical or ML expertise, and there is no concrete evidence of rapid shipping velocity or prior deep tech builds for this specific AI product, so the technical depth remains uncertain.[E1][E2][E3] |
| Why now & market pull | 11/20 | Permitify explicitly cites that city building departments are understaffed and overworked, while also being the only profitable/self-sustaining branch of local government and facing pressure from builders to reduce their power, creating a strong incentive to increase reviewer productivity and maintain throughput.[E1][E2] The website further highlights the economic pain of avoidable review cycles, including carry costs, extra consultant time, and schedule risk driven by scattered requirements across ordinances, standards, owner specs, MDAs, and prior comments, which are well-suited to AI-powered document review.[E3] There is, however, no explicit reference to recent regulatory or technological shifts beyond generic “AI” positioning, so the ‘why now’ story relies mainly on longstanding labor and cost pressures rather than a clearly articulated new inflection point.[E1][E2][E3] |
| Traction & freshness | 6/15 | Permitify has a live, productized offering with clear pricing ($297 per review), a defined workflow (upload plans, receive report in 1–3 hours), and a strong guarantee (full refund plus lunch) along with a time-bound “June Launch Bonus” including a free re-review, all of which suggests a recent launch and active go-to-market motion.[E3] However, there are no concrete claims of current customers, revenue, usage, or case studies for Permitify itself, and the only quantified traction in the evidence relates to the founders’ prior permit-expediting business rather than this product.[E2][E3] |
| Defensibility | 4/15 | The product appears to operate as an AI-powered layer over publicly available building codes and user-supplied documents, returning a report but without stated integrations into design tools, permitting portals, or other systems of record, and there is no mention of proprietary datasets, exclusive jurisdictional relationships, or unique model IP.[E3] This makes the offering look relatively easy to replicate by other AI document-review tools or by incumbents in design/BIM or permitting software, and the transactional, per-review model without embedded workflow lock-in further weakens defensibility.[E3] |

## Risks

- **FATAL:** The core functionality—AI-driven pre-submittal plan and code compliance review—could be replicated and absorbed by incumbent systems of record such as major design/CAD/BIM tools or government e-permitting platforms offering integrated AI pre-checks, which would diminish the need for a standalone service like Permitify.
- There is a go-to-market and positioning ambiguity: YC materials emphasize 10x productivity for city building plan reviewers, while the live product and pricing are oriented toward applicants (developers/owners/engineers) seeking pre-submittal checks, suggesting potential lack of clarity about the primary customer and wedge.
- Building code compliance and plan review are high-stakes, safety-critical and regulatory workflows; if the AI-driven review misses critical issues or generates unreliable findings, customers may distrust or avoid the tool, and cities might be unwilling to rely on its output without robust validation and liability frameworks.
- The current offering appears to be a transactional, per-review service with no stated integrations into design tools or permitting systems and no mention of proprietary data advantages, making the product vulnerable to commoditization by other AI tools targeting the same documents and codes.

**Open questions:**

- What is the underlying technical architecture (LLM providers, computer vision stack, automation level) and how much of the review is automated vs. human-in-the-loop for quality control?
- Who are the current paying customers (firms, geographies, project types), and what usage, retention, and revenue metrics has Permitify achieved to date?
- Has Permitify secured any formal pilots or partnerships with city building departments or permitting authorities, or is the focus intentionally on applicants only at this stage?
- How robust is the product’s performance across different jurisdictions’ building codes and ordinances, and what validation has been done to compare AI review findings against real city review outcomes?
- Does the team have strong in-house technical/ML expertise, or are they relying on external contractors/partners for the AI and computer vision components?
- What is the long-term product roadmap—do they plan to integrate into design/BIM tools or permitting portals, and will they expand from pre-submittal checks into more of the end-to-end permitting workflow?
- What are the unit economics of the $297 flat-fee review (including any human review costs) and how scalable is this pricing model as volume increases?
- How do they plan to handle legal and liability concerns if customers rely on their findings for life-safety or code compliance decisions and issues are later discovered by cities?

## What would change my mind

1. Verified evidence of material usage and revenue (e.g., multiple named firms or jurisdictions regularly paying for reviews, with retention/expansion data) and concrete ROI metrics showing reduced review cycles or faster approvals compared to baseline.
2. Demonstrated deep technical capability (e.g., a small but strong in-house ML/engineering team and published benchmarks showing high recall/precision of findings versus actual city reviewer comments across multiple jurisdictions).
3. Evidence of defensibility via integrations or partnerships—such as being embedded into major BIM/design tools or city permitting portals, or owning a growing proprietary dataset of annotated plan reviews that materially improves model performance over generic competitors.

## Data gaps

- No matching HN stories found (freshness falls back to YC launch date)
- Current customer base details, including number and type of paying customers (firms vs. cities), geographies served, and specific use cases in production.
- Quantitative traction metrics such as MRR/ARR, number of reviews processed, repeat usage rates, and pipeline of pilots or trials.
- Technical details on the AI stack, degree of automation vs. human review, error rates, and how performance compares to human-only plan review across different jurisdictions.
- Information on any existing or planned integrations with systems of record like e-permitting platforms, BIM/CAD tools, or internal city workflows.
- Details on data strategy and whether they are building a proprietary corpus of plan-review pairs and code annotations that could provide a durable advantage.
- Clarity on long-term product roadmap: whether they intend to expand from pre-submittal checks into end-to-end permitting workflows or remain a pre-check tool.
- Unit economics and cost structure of the $297 per-review model, including any human-in-the-loop costs and expected gross margins at scale.
- Regulatory, legal, and liability posture around using AI for code compliance in safety-critical contexts, including any insurance or contractual protections.

## Sources

- [E1] YC API record: Permitify — https://yc-oss.github.io/api/batches (fetched 2026-07-08T09:02:54+00:00)
- [E2] YC company page: Permitify — https://www.ycombinator.com/companies/permitify (fetched 2026-07-08T09:02:54+00:00)
- [E3] Website homepage: Permitify — https://permitify.com (fetched 2026-07-08T09:02:54+00:00)
