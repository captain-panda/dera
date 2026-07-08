"""Thin Anthropic wrapper: structured output via messages.parse(), usage logged.

The SDK already retries rate limits and 5xx with backoff; we bump max_retries and
add one retry on schema-validation failure (rare — the API constrains decoding to
the schema, but client-side-checked constraints like ge=0 can still trip).
"""

import sys

from anthropic import Anthropic

_client: Anthropic | None = None


def _get_client() -> Anthropic:
    global _client
    if _client is None:
        _client = Anthropic(max_retries=3)
    return _client


def generate(model: str, system: str, prompt: str, output_type, max_tokens: int = 8000):
    """One structured-output call; returns a validated instance of output_type."""
    last_error = None
    for attempt in range(2):
        try:
            response = _get_client().messages.parse(
                model=model,
                max_tokens=max_tokens,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                output_format=output_type,
            )
            usage = response.usage
            print(
                f"    [llm] {model}: {usage.input_tokens} in / {usage.output_tokens} out",
                file=sys.stderr,
            )
            return response.parsed_output
        except ValueError as e:  # schema validation failed after decoding
            last_error = e
            print(f"    [llm] output failed validation, retrying: {e}", file=sys.stderr)
    raise last_error
