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

## D6 — Triage only Active companies (2026-07-08, during stage 1)

**Decision:** The triage pass filters to `status == "Active"` before ranking (165 of 167
in W25; the others are Acquired/Inactive).

**Why:** A seed fund can't invest in a company that's already been acquired or shut down.
The exclusion is logged, not silent.

## D7 — Structured output via `messages.parse()` not hand-rolled tool-use (2026-07-08, during stage 2)

**Decision:** LLM calls use the Anthropic SDK's `messages.parse(output_format=PydanticModel)`
instead of the tool-use JSON pattern originally planned.

**Why:** Checked the current API reference before writing the wrapper (the SDK moved since
my priors): `parse()` constrains decoding to the schema server-side and validates into a
pydantic instance, which deletes a whole class of "model returned malformed JSON" handling.
The SDK already retries 429/5xx; we keep one extra retry only for client-side validation.

## D8 — Rationale is LLM prose; the verdict is code (2026-07-08, during stage 3)

**Decision:** The analysis output includes `verdict_rationale` and `mind_changers`
(evidence-cited, written by the model); the memo stage renders them verbatim but computes
the PASS/WATCH/MEET call itself from score bands + the fatal-risk cap.

**Why:** A partner needs prose that explains the number, but the number-to-call mapping
must not drift per startup. Splitting authorship this way keeps both.

## D9 — Switched LLM provider: Anthropic → OpenAI (2026-07-08, after stages 1-3 were built)

**Decision:** Replaced the Anthropic client with OpenAI: `gpt-5.1` (reasoning effort
medium) for analysis, `gpt-5-mini` (effort low) for triage, via the Responses API's
`responses.parse()` structured outputs. Supersedes the provider half of D2/D7.

**Why:** Human call, made mid-build. The cost of the switch measures whether the
provider boundary was actually thin: it touched `llm.py` (rewritten, still ~40 lines),
model names in `config.py`, and one schema detail — OpenAI's strict structured-output
mode rejects unsupported schema keywords, so the LLM-facing models lost their pydantic
`Field` constraints and the equivalent checks now live in code (`validate_scores`),
which is where the scoring contract already was. No stage boundary, prompt, or test
of pipeline logic changed.

## D10 — Observation from the first full run: no PASS calls, and that's the funnel (2026-07-08)

**Decision:** Ship the run as-is (7 MEET / 8 WATCH / 0 PASS across scores 50–81) rather
than re-tuning the rubric to force a spread.

**Why:** Triage already selects the 15 most thesis-fit companies out of 167, so the
analyzed pool skews upward by construction — the "PASS" of this pipeline mostly happens
at triage, invisibly. PASS at the memo stage is reserved for companies that look
on-thesis in a one-liner but fall apart under evidence. Forcing a spread would make
scores less honest, not more. Verified separately: all 15 analyses have zero dangling
citations, and the dead-website candidate (careCycle) surfaced its gaps instead of
hallucinating around them.

## D11 — Evidence pollution caught in review: generic-name HN false positives (2026-07-08)

**Decision:** Reviewing the committed run surfaced that the startup "Mesh" (accounting)
had five HN "traction" stories that were actually about *mesh networking* (Bitchat, NYC
Mesh, ESP radios). Tightened `is_match`: a single-word name now only counts on a title
match if the title also signals the startup (YC mention or the "Show HN: Name"/"Launch
HN: Name" convention); domain links still always count. Regression tests use the actual
false positives. Deleted Mesh's polluted evidence, re-fetched, re-analyzed (traction
honestly dropped to 3/15), re-rendered memos.

**Why:** False evidence is worse than missing evidence — a memo citing a 795-point HN
story that belongs to a different product is exactly the "claims with no traceable
source" failure this pipeline exists to prevent. Precision over recall in evidence
gathering. Side fix: `source` now caches the triage result too, so a surgical
evidence repair can never silently re-pick the candidate set.
