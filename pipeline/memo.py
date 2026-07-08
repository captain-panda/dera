"""Stage 3: analyses -> one-page memos + ranked summary. Pure templating, no LLM.

The Pass/Watch/Meet call is computed here, in code, from the score bands and
fatal-risk cap defined in thesis.md — the LLM never picks the verdict.
"""

import sys
from datetime import datetime, timezone

from pipeline import analyze, source, store
from pipeline.config import MEET_THRESHOLD, RUBRIC_MAX, WATCH_THRESHOLD
from pipeline.models import Analysis, EvidenceBundle

DIMENSION_LABELS = {
    "wedge": "Wedge specificity",
    "team": "Team",
    "why_now": "Why now & market pull",
    "traction": "Traction & freshness",
    "defensibility": "Defensibility",
}


def call_for(total: int, has_fatal_risk: bool) -> str:
    if total >= MEET_THRESHOLD:
        return "WATCH" if has_fatal_risk else "TAKE A MEETING"
    if total >= WATCH_THRESHOLD:
        return "WATCH"
    return "PASS"


def run(run_id: str) -> None:
    candidates = source.load_candidates(run_id)
    rows = []
    for candidate in candidates:
        analysis_file = store.analysis_path(run_id, candidate.slug)
        if not analysis_file.exists():
            print(f"[memo] {candidate.slug}: no analysis, skipping", file=sys.stderr)
            continue
        analysis = Analysis(**store.read_json(analysis_file))
        bundle = EvidenceBundle(**store.read_json(store.evidence_path(run_id, candidate.slug)))
        memo_text = render_memo(analysis, bundle, candidate)
        store.memo_path(run_id, candidate.slug).parent.mkdir(parents=True, exist_ok=True)
        store.memo_path(run_id, candidate.slug).write_text(memo_text)
        rows.append((analysis, candidate))
        print(f"[memo] {candidate.slug}: {call_for(analysis.total_score, analysis.has_fatal_risk)}"
              f" ({analysis.total_score}/100)", file=sys.stderr)

    (store.run_dir(run_id) / "summary.md").write_text(render_summary(run_id, rows))
    print(f"[memo] done -> {store.run_dir(run_id)}", file=sys.stderr)


def render_memo(analysis: Analysis, bundle: EvidenceBundle, candidate) -> str:
    call = call_for(analysis.total_score, analysis.has_fatal_risk)
    fatal_note = ""
    if analysis.has_fatal_risk and analysis.total_score >= MEET_THRESHOLD:
        fatal_note = " (capped from TAKE A MEETING: a fatal-severity risk is flagged below)"

    scores_table = "\n".join(
        f"| {DIMENSION_LABELS[s.dimension]} | {s.score}/{RUBRIC_MAX[s.dimension]} | {s.rationale} |"
        for s in analysis.scores
    )
    risks = "\n".join(
        f"- {'**FATAL:** ' if r.severity == 'fatal' else ''}{r.risk}" for r in analysis.risks
    ) or "- (none identified)"
    open_questions = "\n".join(f"- {q}" for q in analysis.open_questions) or "- (none)"
    mind_changers = "\n".join(f"{i}. {m}" for i, m in enumerate(analysis.mind_changers, 1))
    gaps = "\n".join(f"- {g}" for g in analysis.data_gaps) or "- (none)"

    used = sorted(analyze.cited_ids(_memo_citation_text(analysis)), key=lambda e: int(e[1:]))
    by_id = {item.id: item for item in bundle.items}
    sources = "\n".join(
        f"- [{eid}] {by_id[eid].title} — {by_id[eid].url} (fetched {by_id[eid].fetched_at})"
        for eid in used if eid in by_id
    ) or "- (no citations)"

    return f"""# {analysis.name} — {call}

> {candidate.one_liner}

**Score: {analysis.total_score}/100** (thesis {analysis.thesis_version}, confidence: {analysis.confidence}) · YC {candidate.batch} · team of {candidate.team_size or '?'} · [{candidate.website}]({candidate.website})

## The call: {call}{fatal_note}

{analysis.verdict_rationale}

## Product

{analysis.product}

## Team

{analysis.team}

## Market

{analysis.market}

## Scorecard

| Dimension | Score | Rationale |
|---|---|---|
{scores_table}

## Risks

{risks}

**Open questions:**

{open_questions}

## What would change my mind

{mind_changers}

## Data gaps

{gaps}

## Sources

{sources}
"""


def _memo_citation_text(analysis: Analysis) -> str:
    return " ".join(
        [analysis.team, analysis.product, analysis.market, analysis.verdict_rationale]
        + [r.risk for r in analysis.risks]
        + [s.rationale for s in analysis.scores]
    )


def render_summary(run_id: str, rows: list) -> str:
    meta = store.read_json(store.run_dir(run_id) / "run_meta.json")
    ranked = sorted(rows, key=lambda r: r[0].total_score, reverse=True)
    lines = "\n".join(
        f"| {i} | [{a.name}](memos/{a.slug}.md) | **{call_for(a.total_score, a.has_fatal_risk)}** "
        f"| {a.total_score}/100 | {a.confidence} | {c.one_liner} |"
        for i, (a, c) in enumerate(ranked, 1)
    )
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"""# Triage summary — {meta['topic']}

Run `{run_id}` · YC batch {meta['batch']} · {len(rows)} analyzed of {meta['batch_size']} in batch · generated {generated}

| # | Startup | Call | Score | Confidence | One-liner |
|---|---|---|---|---|---|
{lines}

Calls: TAKE A MEETING ≥ {MEET_THRESHOLD} with no fatal risk · WATCH {WATCH_THRESHOLD}–{MEET_THRESHOLD - 1} (or ≥ {MEET_THRESHOLD} with a fatal risk) · PASS < {WATCH_THRESHOLD}. See [thesis.md](../../thesis.md).
"""
