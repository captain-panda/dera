# Toothy AI — TAKE A MEETING

> AI for insurance verification & billing at dental clinics

**Score: 73/100** (thesis v1, confidence: medium) · YC Winter 2025 · team of 15 · [https://www.toothy.ai/](https://www.toothy.ai/)

## The call: TAKE A MEETING

This is a strong thesis fit: a technically seasoned founding team applying LLM and voice AI to fully automate a clear, painful, and narrowly vertical workflow—dental revenue cycle management—from verification through payment posting.[E1][E2] The main gaps are evidence of validated, durable traction (named paying customers, quantified performance improvements) and clearer proof of deep, hard-to-replicate integrations or data advantages, which currently limit confidence in defensibility and real-world reliability.[E1][E2]

## Product

Toothy is building HIPAA-compliant AI agents for dental practices that automate the back-office functions related to patient insurance, with its first two agents focused on automating the entire revenue cycle.[E2] The system covers a specific end-to-end workflow—insurance verification, data entry, claim creation and submission, denial correction and resubmission, and payment posting including depositing insurance checks into the bank account—while writing structured outputs back into the practice management system and interfacing with imaging software and clinical notes.[E2] It also uses voice AI to make insurance calls and can draft appeal letters, positioning itself as a full replacement or major augmentation of a dental practice’s RCM team rather than a lightweight assistant.[E1][E2]

## Team

Three cofounders are all repeat, clearly technical founders with prior ML/LLM product experience and some go-to-market execution, but there’s no explicit evidence of prior dental/RCM domain expertise or senior hires covering it.[E2] Johnny built a prior AI B2B cold email solution to $1M ARR, with a full-stack engineering and operations background and prior software engineering at Ford’s R&D lab.[E2] Matt is a second-time technical founder whose previous LLM cold email tool launched pre-ChatGPT and who previously held an ML role at a startup acquired by Nordstrom.[E2] Tejas is described only in broad terms (“Helping build the largest healthcare AI company!”) without detail on skills or experience, and the company lists a relatively large current team size of 15 for a 2024-founded, Winter 2025 batch company, which could signal ambitious hiring but also burn risk without clear revenue data.[E2]

## Market

The target market is clearly defined as dental practices dealing with insurance-related back-office work, particularly revenue cycle management (RCM).E1][E2] The company frames a large pain: 800 million hours and $13.2B per year wasted on repetitive back-office tasks in dental practices, with 90% of practices finding it extremely or very challenging to fill vacant positions and 80% facing financial concerns due to RCM challenges.[E2] They claim that their AI agents can save individual practices 160+ hours per month and increase revenue by 5–10%, and that they are already working with “dozens” of forward-thinking dental practices who want to avoid dealing with insurance, suggesting early but unquantified pull within a narrow vertical.[E1][E2]

## Scorecard

| Dimension | Score | Rationale |
|---|---|---|
| Wedge specificity | 21/25 | The wedge is a well-defined, economically painful workflow—dental revenue cycle management—covering intake through decision to write-back and payment posting: insurance verification via calls and portals, data entry of a 50+ code breakdown form into the practice management system, claim creation and submission using imaging and clinical notes, denial correction and resubmission including appeal letters, and payment posting including collecting, scanning, and depositing checks.[E1][E2] It is tightly scoped to the dental vertical and insurance/RCM tasks rather than a horizontal copilot, but the messaging also aspires to “automate all the back office functions in a dental practice,” which introduces some breadth beyond a single, highly narrow workflow and slightly weakens the wedge specificity.[E2] |
| Team | 21/25 | Two cofounders are repeat, demonstrably technical founders: Johnny previously built an AI B2B cold email solution backed by SoftBank to $1M ARR and has a full-stack engineering and operations background plus prior software engineering at Ford’s R&D lab, while Matt previously founded Salezilla, an LLM-based cold email campaign tool launched pre-ChatGPT and held an ML role at a startup acquired by Nordstrom.[E2] This is strong evidence of ability to ship AI products and find some market traction, but there is no explicit mention of prior dental, insurance, or RCM expertise or named operators on the team, and Tejas’s background is not detailed beyond a general healthcare AI ambition, so domain proximity is uncertain.[E2] |
| Why now & market pull | 15/20 | The company cites acute labor shortages and financial pressure as current drivers: dental practices waste 800 million hours and $13.2B annually on back-office tasks, 90% find it extremely or very challenging to fill vacant positions, and 80% face financial concerns due to RCM challenges.[E2] Combined with the availability of HIPAA-compliant AI agents and voice AI to automate previously manual call and data-entry workflows, and early adoption by “dozens” of practices, there is a credible why-now story, though the evidence does not show broader ecosystem shifts (e.g., regulatory deadlines or payer mandates) beyond these claimed pain points.[E1][E2] |
| Traction & freshness | 8/15 | The company is very recent (founded 2024, YC Winter 2025) and has launched publicly via YC, which suggests fresh activity.[E2] They claim they are already working with “dozens” of dental practices and that early customers have cut back-office teams by 50–75% within weeks while saving 160+ hours per month and increasing revenue 5–10%, but provide no named customers, revenue numbers, or concrete case studies, and there is no additional external signal like HN reception in the evidence, so traction is promising but not yet strongly validated.[E1][E2] |
| Defensibility | 8/15 | Defensibility rests on being embedded in the full RCM workflow—calling payers, accessing imaging software and clinical remarks, filling detailed forms with 50+ codes in the practice management system, correcting denials, and posting payments into the bank account—which can create operational lock-in and generate valuable process and billing data over time.[E2] However, the evidence does not mention proprietary datasets, exclusive integrations, or network effects, and the framing as HIPAA-compliant AI agents for back-office functions suggests an approach that other AI vendors or incumbent dental software providers could potentially replicate, so the moat appears to be workflow depth and execution speed rather than structural barriers.[E1][E2] |

## Risks

- No concrete evidence of deep, named integrations with the major dental practice management systems or clearinghouses beyond marketing language about filling forms and accessing imaging/clinical data, which may mean the product is more brittle or manual than implied and less defensible than a true system-of-record workflow product.
- The founders’ backgrounds show strong general AI and startup experience but no explicit prior dental or RCM domain expertise or mention of senior domain operators on the team, which may slow product-market fit in a complex, regulated billing workflow.
- Claims about cutting back-office teams by 50–75% and saving 160+ hours per month are not backed by quantified case studies or named customers, so the actual ROI and reliability of the agents in production workflows is unverified and may be significantly lower.
- The company aspires to automate “all the back office functions in a dental practice,” which could lead to product sprawl beyond the initial RCM wedge and dilute focus in a market where depth of integration and reliability on a single workflow are critical.
- Competitive risk from incumbent dental software or RCM outsourcing providers adding similar AI automation is plausible, as nothing in the evidence suggests proprietary data, exclusive integrations, or network effects beyond being early in the niche.

**Open questions:**

- How many of the claimed “dozens” of dental practices are live, paying customers versus pilots or trials, and what is current ARR or MRR?
- What concrete performance metrics can they show on accuracy, denial rates, days in A/R, and realized FTE reduction compared to human RCM teams over several months?
- Which specific practice management systems, imaging solutions, and payer portals are currently integrated, and to what depth (fully automated write-back vs. semi-manual workflows)?
- How much human-in-the-loop oversight is required today for verification, claims submission, and denial management, especially for complex edge cases?
- What is the pricing model (per-claim, per-provider, per-location, or percentage of collections), and how does it compare to traditional RCM outsourcing economics for dental practices?
- How are they handling payer-specific rules, ongoing policy changes, and compliance risk beyond a high-level claim of HIPAA compliance?

## What would change my mind

1. Third-party-verified case studies from multiple named dental practices showing sustained 50%+ back-office FTE reduction and 5–10% revenue uplift over 6–12 months, with clear before/after metrics on denials and days in A/R.[E2]
2. Evidence of deep, certified integrations with the leading dental practice management and imaging systems, with fully automated write-back and minimal human intervention across the RCM lifecycle.[E2]
3. Current revenue and retention data demonstrating that the claimed “dozens” of practices are paying customers with low churn and strong expansion (e.g., multi-location rollouts), indicating real market pull beyond pilots.[E2]

## Data gaps

- No matching HN stories found (freshness falls back to YC launch date)
- Detailed breakdown of customer base: number of live logos, how many are paying vs. in pilot, and total ARR/MRR are not provided.
- No named customer case studies or quantified operational metrics (error rates, denial reduction, DSO improvements) beyond marketing claims of hours saved and revenue uplifts.
- Lack of explicit information on the depth and breadth of integrations with specific practice management systems, imaging software, payer portals, and banking systems.
- Unclear level of human-in-the-loop oversight required today and how much of the workflow is truly fully automated vs. assisted.
- No information on pricing model, unit economics, and how their cost structure compares to traditional in-house or outsourced RCM for dental practices.
- No explicit description of data strategy (e.g., how they leverage accumulated claims and call data to improve models) or IP beyond being HIPAA-compliant AI agents.

## Sources

- [E1] YC API record: Toothy AI — https://yc-oss.github.io/api/batches (fetched 2026-07-08T09:01:36+00:00)
- [E2] YC company page: Toothy AI — https://www.ycombinator.com/companies/toothy-ai (fetched 2026-07-08T09:01:36+00:00)
