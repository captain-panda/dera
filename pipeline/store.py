"""Run-directory layout and JSON I/O. All pipeline state lives under runs/<run-id>/."""

import json
from pathlib import Path

from pydantic import BaseModel

from pipeline.config import RUNS_DIR


def run_dir(run_id: str) -> Path:
    return RUNS_DIR / run_id


def candidates_path(run_id: str) -> Path:
    return run_dir(run_id) / "candidates.json"


def evidence_path(run_id: str, slug: str) -> Path:
    return run_dir(run_id) / "evidence" / f"{slug}.json"


def analysis_path(run_id: str, slug: str) -> Path:
    return run_dir(run_id) / "analysis" / f"{slug}.json"


def memo_path(run_id: str, slug: str) -> Path:
    return run_dir(run_id) / "memos" / f"{slug}.md"


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, BaseModel):
        payload = data.model_dump()
    elif isinstance(data, list) and data and isinstance(data[0], BaseModel):
        payload = [item.model_dump() for item in data]
    else:
        payload = data
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def read_json(path: Path):
    return json.loads(path.read_text())
