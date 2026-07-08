# Build Plan (written before any code — committed as-is)

> This is the plan produced in Claude Code's plan mode before implementation started,
> after reading the assignment PDF and probing the candidate data sources. Scoping
> decisions were made interactively (human picked from options Claude laid out).
> Deviations from this plan are recorded in [decisions.md](decisions.md).

## Context

Take-home assignment for a seed-stage VC firm engineering role: build a 3-stage pipeline
(Sourcing → Analysis → Recommendation) that turns a topic query into partner-ready
investment memos with a Pass / Watch / Take-a-meeting call.

**The rubric is unusual — 40% of the grade is "Process & AI workflow visibility"**:
reviewers must finish the repo with a real picture of how you thought, planned, and
worked with AI. Ground rules explicitly say: be honest about AI use, don't ghostwrite
reflective writing, don't pad, no post-hoc trails. Remaining weights: output quality 20%,
scoping/judgment 20%, system design 10%, code quality 10%.

**Decisions locked before coding (human choices, from options with trade-offs):**

- **Stack:** Python 3.14, minimal deps
- **LLM:** Anthropic API (key in `.env`, git-ignored)
- **Sources (1–2, deep):** YC batch via `yc-oss.github.io/api` (167 companies in W25;
  verified fields: `name, website, one_liner, long_description, team_size, industry,
  status, launched_at, slug`) + HN Algolia API for traction (verified: `points,
  num_comments, created_at` per post). Both free, no auth, probed live before committing
  to them.
- **Thesis:** Vertical AI workflows — seed-stage teams applying LLMs to one specific,
  unsexy vertical workflow, technical founding team, evidence of fast shipping.

## Architecture

One CLI, three replayable stages, everything on disk per run:

```
topic query ──▶ [1 SOURCE] ──▶ candidates.json
                 YC batch fetch → LLM triage (rank ~167 one-liners vs topic, take top ~15)
                 + per-candidate evidence: website homepage fetch, YC company page
                   (founder names live here, not in the API), HN Algolia hits
                                ──▶ evidence/<slug>.json   (every item has URL + fetched_at)
                ──▶ [2 ANALYZE] ──▶ analysis/<slug>.json
                 1 LLM call/startup, tool-use JSON schema: team/product/market/risks,
                 per-dimension rubric subscores, every claim cites evidence IDs,
                 explicit data_gaps + confidence. "Only use provided evidence."
                ──▶ [3 MEMO] ──▶ memos/<slug>.md + summary.md (ranked table)
                 Template rendering (no LLM): one page, call, rationale,
                 2–3 things that would change the call, footnoted sources
```

Key design stances (the "right corners cut"):

- **Traceability**: analysis claims carry evidence refs (`[E3]`); memos render them as
  footnotes with URLs → a reviewer can spot-check any claim.
- **Deterministic call mapping**: score bands (≥70 MEET, 50–69 WATCH, <50 PASS) +
  fatal-risk cap live in code, not in the LLM — scores stay defensible.
- **Robust to missing data**: fetch failures become recorded evidence gaps, not crashes;
  analysis proceeds with lowered confidence; HN silence falls back to YC `launched_at`
  for freshness; schema-validated LLM output with one retry.
- **Replayable**: each stage reads/writes `runs/<run-id>/`; stages runnable independently
  (`source | analyze | memo | run`); evidence cached so re-analysis never re-fetches.
- **No** job queue, DB, frontend, or 12-source sprawl (assignment explicitly says stop).

## Repo layout

```
├── thesis.md               # versioned thesis + weighted rubric (the scoring contract)
├── pipeline/
│   ├── __main__.py         # argparse CLI: run | source | analyze | memo
│   ├── config.py           # models, paths, limits
│   ├── models.py           # Candidate / Evidence / Analysis pydantic schemas
│   ├── sources/yc.py       # batch fetch + LLM topic triage
│   ├── sources/hn.py       # Algolia search per candidate (name + domain match)
│   ├── enrich.py           # website + YC-page fetch → evidence
│   ├── analyze.py          # structured analysis w/ citations
│   ├── memo.py             # memo + summary rendering (pure templating)
│   ├── llm.py              # thin Anthropic wrapper: tool-use JSON, retry, usage log
│   └── prompts/            # triage.md, analyze.md — prompts as readable files
├── runs/<run-id>/          # committed real outputs
├── tests/                  # fixture-based, LLM mocked
└── docs/                   # process trail
```

Thesis rubric (in `thesis.md`, sums to 100): wedge specificity 25, team 25,
why-now/market pull 20, traction/freshness 15, defensibility 15.

Models: `claude-sonnet-5` for per-startup analysis, `claude-haiku-4-5` for the cheap
triage pass. Est. cost for a 15-company run: low single-digit dollars.

## Process-visibility strategy

The trail is **real artifacts created as the work happens**, not a narrative written at
the end:

1. Incremental git history — small honest commits per phase, AI co-authorship declared.
2. `docs/01-plan.md` — this plan, committed in the *first* commit.
3. `docs/decisions.md` — append-only decision log written *during* the build.
4. Pipeline prompts as first-class files — prompt engineering directly reviewable.
5. `docs/ai-workflow.md` — factual account of what was delegated to the AI vs. decided
   by the human. The reflective parts are written by the human; the assignment
   explicitly penalizes ghostwritten reflection, and that rule was honored.

## Implementation phases

1. **Scaffold** — git init, README stub, thesis.md, models, CLI skeleton, docs seeded.
2. **Sourcing** — `yc.py` (fetch + haiku triage), `hn.py`, `enrich.py`; live stage-1 run.
3. **Analysis** — `llm.py`, `prompts/analyze.md`, `analyze.py`; verify on 2–3 startups,
   iterate the prompt on real output quality.
4. **Memos** — renderer + summary table; full end-to-end run (~15 companies); read memos
   critically, tighten.
5. **Tests + docs** — pytest suite, README, ai-workflow notes.
6. **Ship** — private GitHub repo, collaborators, ~5-min walkthrough video.

## Verification

- `pytest` green.
- Fresh-clone dry run: `pip install -r requirements.txt && python -m pipeline run
  "vertical AI workflows" --limit 15` with only `ANTHROPIC_API_KEY` set → memos in `runs/`.
- Partner test: open one memo, understand the call in 60 seconds; every claim's footnote
  resolves to a real URL.
- Replay test: delete one startup's analysis, re-run `analyze` only — regenerates from
  cached evidence without re-fetching.
- Robustness test: candidate with a dead website still produces a memo with recorded
  data gaps.
