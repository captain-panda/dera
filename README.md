# dera — AI-augmented investment triage

Turns a topic query into partner-ready investment memos: sources candidates from a
YC batch, pulls traction signals from Hacker News, runs an evidence-cited LLM
analysis against a stated thesis, and renders one-page memos ending in
**Pass / Watch / Take a meeting**.

Built for the "AI-Augmented Investment Pipeline" take-home. Committed run outputs
are in [`runs/`](runs/) — you don't need to re-run anything to read the memos.

## Quickstart

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env          # add your OPENAI_API_KEY
.venv/bin/python -m pipeline run "vertical AI workflows" --batch winter-2025 --limit 15
```

Output lands in `runs/<date>-<topic>/`:

```
candidates.json      # who survived triage, and why
evidence/<slug>.json # everything fetched, with URL + timestamp per item
analysis/<slug>.json # structured analysis, every claim cites an evidence id
memos/<slug>.md      # one page per startup, ends in a call
summary.md           # ranked table across the run
```

Stages are independently re-runnable (`source | analyze | memo` subcommands) and
cached on disk — re-analyzing never re-fetches, and deleting one analysis file and
re-running `analyze` regenerates just that startup. Tests: `.venv/bin/python -m pytest`.
A 15-company run costs roughly $1 in API usage (one gpt-5-mini triage call + one
gpt-5.1 analysis call per startup; models are knobs in [config.py](pipeline/config.py)).

## How it works

```
topic query ─▶ SOURCE ──────────────▶ ANALYZE ─────────────▶ MEMO
  YC batch API (167 companies)        1 LLM call/startup      pure templating, no LLM
  → cheap LLM triage vs topic+thesis  judged against          call = score bands +
  → evidence per candidate:           thesis.md rubric,       fatal-risk cap, in code
    YC page (founders), website,      every claim cites       footnoted sources
    HN stories (traction)             an evidence id [En]     with URLs
```

Design stances, in order of importance:

- **Traceability.** The analysis may only use fetched evidence; every claim carries
  an `[En]` citation that resolves to a URL + fetch timestamp in the memo's Sources
  section. Spot-check any sentence.
- **The LLM scores, the code decides.** [thesis.md](thesis.md) is the versioned
  scoring contract. The model produces per-dimension subscores with cited rationale;
  the PASS/WATCH/MEET mapping (≥70 meet, 50–69 watch, fatal-risk cap) lives in
  [`memo.py`](pipeline/memo.py) and is identical for every startup.
- **Robust to missing data.** Dead website, no HN presence, unfetchable page — each
  becomes a recorded `data_gap` in the analysis and memo, confidence drops, and the
  rubric treats unknown as bottom-third, never average. One startup failing never
  kills the run.
- **Replayable.** Every stage boundary is a JSON file on disk. No queue, no DB.

## Scope decisions

Two sources, deliberately: the YC batch gives a clean, homogeneous candidate pool
(name/site/one-liner/team-size come structured); HN gives an independent
freshness/traction signal. Product Hunt (auth-gated), Crunchbase (paywalled) and
Twitter (cost/noise) were rejected — trail in [docs/decisions.md](docs/decisions.md).
Founder data isn't in the YC API, so enrichment fetches each company's public YC
page, where founder names/backgrounds and launch posts live.

## How this was built

This repo doubles as its own process log:

- [docs/01-plan.md](docs/01-plan.md) — the plan written in Claude Code plan mode
  **before any code**, committed unedited in the first commit.
- [docs/decisions.md](docs/decisions.md) — append-only decision log written during
  the build (D1–D8 so far), including what was rejected and why.
- [docs/ai-workflow.md](docs/ai-workflow.md) — what was delegated to the AI vs.
  decided by the human, keyed to commits.
- `git log` — incremental commits as the stages landed, AI co-authorship declared.
- [pipeline/prompts/](pipeline/prompts/) — the pipeline's own prompts as reviewable
  files, not string literals.
