"""CLI entrypoint.

    python -m pipeline run "vertical AI workflows"          # all three stages
    python -m pipeline source "vertical AI workflows"       # stage 1 only
    python -m pipeline analyze --run-id <id> [--slug s]     # stage 2, from cached evidence
    python -m pipeline memo --run-id <id>                   # stage 3, from cached analyses

Each run writes to runs/<run-id>/ and stages are independently re-runnable from
the previous stage's files on disk.
"""

import argparse
import re
import sys
from datetime import date

from pipeline import config


def make_run_id(topic: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:40]
    return f"{date.today().isoformat()}-{slug}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pipeline", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    def add_source_args(p):
        p.add_argument("topic", help='thesis-flavored topic query, e.g. "vertical AI workflows"')
        p.add_argument("--batch", default=config.DEFAULT_BATCH, help="YC batch slug (default: %(default)s)")
        p.add_argument("--limit", type=int, default=config.DEFAULT_LIMIT, help="candidates to keep after triage")
        p.add_argument("--run-id", help="override run id (default: date + topic slug)")

    add_source_args(sub.add_parser("run", help="source + analyze + memo"))
    add_source_args(sub.add_parser("source", help="stage 1: collect candidates + evidence"))

    p_analyze = sub.add_parser("analyze", help="stage 2: analyze from cached evidence")
    p_analyze.add_argument("--run-id", required=True)
    p_analyze.add_argument("--slug", help="analyze a single startup")

    p_memo = sub.add_parser("memo", help="stage 3: render memos from cached analyses")
    p_memo.add_argument("--run-id", required=True)

    args = parser.parse_args(argv)
    config.load_env()

    # Imported here so `--help` works before deps are installed.
    from pipeline import analyze, memo, source

    if args.command in ("run", "source"):
        run_id = args.run_id or make_run_id(args.topic)
        source.run(run_id=run_id, topic=args.topic, batch=args.batch, limit=args.limit)
        if args.command == "run":
            analyze.run(run_id=run_id)
            memo.run(run_id=run_id)
    elif args.command == "analyze":
        analyze.run(run_id=args.run_id, only_slug=args.slug)
    elif args.command == "memo":
        memo.run(run_id=args.run_id)
    return 0


if __name__ == "__main__":
    sys.exit(main())
