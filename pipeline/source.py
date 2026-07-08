"""Stage 1: topic query -> candidates.json + evidence/<slug>.json."""

import sys
from datetime import datetime, timezone

from pipeline import enrich, store
from pipeline.models import Candidate
from pipeline.sources import yc


def run(run_id: str, topic: str, batch: str, limit: int) -> None:
    print(f"[source] run={run_id} topic={topic!r} batch={batch} limit={limit}", file=sys.stderr)

    if store.candidates_path(run_id).exists():
        # Triage is cached like everything else: re-running source only fills in
        # missing evidence, it never re-picks the candidate set.
        candidates = load_candidates(run_id)
        print(f"[source] candidates cached ({len(candidates)}), skipping triage", file=sys.stderr)
    else:
        companies = yc.fetch_batch(batch)
        print(f"[source] fetched {len(companies)} companies from YC {batch}", file=sys.stderr)

        candidates = yc.triage(companies, topic=topic, limit=limit)
        print(f"[source] triage kept {len(candidates)}:", file=sys.stderr)
        for c in candidates:
            print(f"    {c.slug}: {c.triage_reason}", file=sys.stderr)

        store.write_json(store.candidates_path(run_id), candidates)
        store.write_json(
            store.run_dir(run_id) / "run_meta.json",
            {
                "run_id": run_id,
                "topic": topic,
                "batch": batch,
                "limit": limit,
                "sourced_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "batch_size": len(companies),
            },
        )

    for i, candidate in enumerate(candidates, 1):
        # Evidence is cached per-slug: re-running source never re-fetches what exists.
        path = store.evidence_path(run_id, candidate.slug)
        if path.exists():
            print(f"[source] ({i}/{len(candidates)}) {candidate.slug}: evidence cached, skipping", file=sys.stderr)
            continue
        print(f"[source] ({i}/{len(candidates)}) gathering evidence: {candidate.slug}", file=sys.stderr)
        bundle = enrich.build_bundle(candidate)
        store.write_json(path, bundle)

    print(f"[source] done -> {store.run_dir(run_id)}", file=sys.stderr)


def load_candidates(run_id: str) -> list[Candidate]:
    return [Candidate(**c) for c in store.read_json(store.candidates_path(run_id))]
