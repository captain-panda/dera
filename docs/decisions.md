# Decision log

Append-only. Each entry records a real decision at the time it was made, with the
alternatives that were rejected and why. Newest at the bottom.

---

## D1 — Sources: YC batch API + HN Algolia (2026-07-08, pre-code)

**Decision:** Source candidates from the community-maintained YC OSS API
(`yc-oss.github.io/api`) and pull traction signals from the HN Algolia API.

**Why:** Both are free, unauthenticated, and were probed live before committing —
W25 returns 167 companies with structured fields (one_liner, long_description,
team_size, industry, status, launched_at); HN returns points/comments/dates per post.
YC gives a clean, homogeneous candidate pool (name/website/description come free);
HN gives an independent freshness/traction signal on top.

**Rejected:** Product Hunt (API is auth-gated), Crunchbase (paywalled), Twitter/X
(API cost, noise), a many-source aggregator (the assignment explicitly calls a
"12-source sourcing layer where each source returns 2 garbage results" an anti-pattern).

## D2 — Stack: Python, four dependencies (2026-07-08, pre-code)

**Decision:** Python 3.14, deps = `anthropic`, `httpx`, `pydantic`, `pytest`. No
framework, no DB, no queue — stage outputs are JSON files on disk.

**Why:** Reviewers must be able to run this from a fresh clone with one pip install.
Files on disk make every stage's output diffable and committable, which the assignment
asks for. Pydantic is already in the anthropic SDK's dependency tree, so schema
validation is effectively free.

## D3 — Thesis: vertical AI workflows (2026-07-08, pre-code)

**Decision:** "Seed-stage teams applying LLMs to one specific, unsexy vertical workflow,
with technical founders and evidence of fast shipping." Rubric in [thesis.md](../thesis.md).

**Why:** Specific enough that a score is falsifiable (a horizontal dev-tools platform
should visibly score low on wedge specificity), and well-matched to the YC W25
population so the pipeline has real positives to find. Alternatives considered:
"AI agents for SMBs" (the assignment's own example — crowded, less crisp scoring
boundaries), "AI dev-tools" (would want GitHub as a source instead).

## D4 — Founder data comes from enrichment, not the API (2026-07-08, pre-code)

**Decision:** The YC OSS API has no founder names. Enrichment fetches each company's
public YC page and website homepage; founder/team signal is extracted from those where
findable, and recorded as a data gap where not.

**Why:** The assignment asks for team signal "where findable" — a recorded gap is more
honest (and more useful to a partner) than scraping LinkedIn or guessing.

## D5 — The LLM scores, the code decides (2026-07-08, pre-code)

**Decision:** The LLM produces per-dimension subscores with cited rationale; the
Pass/Watch/Meet call is a deterministic function of total score + fatal-risk flags,
implemented in code.

**Why:** Keeps calls consistent across startups and auditable — a reviewer can check the
mapping in one place. An LLM asked directly for a verdict drifts with phrasing.
