# Investment Thesis: Vertical AI Workflows (v1)

> This file is the scoring contract. The analysis stage scores every startup against
> this rubric and nothing else. If the thesis changes, bump the version — scores from
> different thesis versions are not comparable.

## Thesis

We back **seed-stage companies using LLMs to automate one specific, economically painful
workflow inside one vertical** — claims processing, compliance filings, scheduling,
billing, procurement, back-office ops. Not horizontal platforms. Not thin chat wrappers.

What we believe:

1. **The wedge is a workflow, not a model.** Companies that own a complete workflow
   (intake → decision → output → write-back into the system of record) become sticky
   infrastructure. Copilots and assistants get commoditized by the model providers.
2. **Boring beats sexy.** Back-office work has clear ROI math ("we replaced 1–2 FTEs"),
   decades-old incumbent software, and desperate buyers.
3. **Why now.** Model reliability crossed the threshold for narrow, schema-constrained
   workflows in 2024–25, while labor shortages and cost pressure opened the door.
4. **Team.** Technical founders who ship weekly, with domain proximity — prior operating
   experience in the vertical, or visible evidence of living inside users' workflows.

## Scoring rubric (0–100)

| Dimension | Max | What earns points | What loses points |
|---|---|---|---|
| **Wedge specificity** | 25 | One named workflow in one named vertical; clear before/after; owns the write-back | "Platform for X", horizontal copilots, toolkits |
| **Team** | 25 | Technical founders; domain proximity; shipping-velocity signals | Unknown team, no technical signal, agency-style breadth |
| **Why-now & market pull** | 20 | Urgency driver (regulation, labor shortage, cost); credible path to a large market from a narrow wedge | "AI is big", no reason this couldn't have existed in 2021 |
| **Traction & freshness** | 15 | Recent launch, named customers, HN reception, concrete usage/revenue claims | Stale launch, zero external validation |
| **Defensibility** | 15 | Workflow lock-in, proprietary data exhaust, system-of-record integration | Easily replicated prompt layer; obvious incumbent/model-provider squash |

Scores must be **evidence-cited**: a dimension with no supporting evidence scores in the
bottom third of its range, never the middle ("unknown" is not "average").

## Call mapping (deterministic — lives in code, not in the LLM)

| Call | Condition |
|---|---|
| **TAKE A MEETING** | total ≥ 70 and no fatal risk |
| **WATCH** | total 50–69, or ≥ 70 with a fatal risk flagged |
| **PASS** | total < 50 |

A **fatal risk** is a risk the analysis marks `severity: "fatal"` — something that, if
true, kills the company regardless of execution (e.g. the workflow is being absorbed
into the system of record itself; the model provider ships it as a feature).
