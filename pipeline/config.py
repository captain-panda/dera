"""Central knobs. Anything a reviewer might want to tweak lives here."""

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR = REPO_ROOT / "runs"
PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"

# Models: cheap+fast for the bulk triage pass, strong for per-startup analysis.
TRIAGE_MODEL = "gpt-5-mini"
TRIAGE_EFFORT = "low"
ANALYSIS_MODEL = "gpt-5.1"
ANALYSIS_EFFORT = "medium"

HTTP_TIMEOUT = 20.0  # seconds, per fetch
WEBSITE_TEXT_LIMIT = 8000  # chars of extracted page text kept per evidence item
DEFAULT_BATCH = "winter-2025"
DEFAULT_LIMIT = 15  # candidates surviving triage

# Scoring contract — must mirror thesis.md (v1). Sum = 100.
THESIS_VERSION = "v1"
RUBRIC_MAX = {
    "wedge": 25,
    "team": 25,
    "why_now": 20,
    "traction": 15,
    "defensibility": 15,
}
MEET_THRESHOLD = 70
WATCH_THRESHOLD = 50


def load_env() -> None:
    """Load KEY=VALUE lines from .env into the environment (no dotenv dep)."""
    env_file = REPO_ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())
