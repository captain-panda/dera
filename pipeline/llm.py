"""Thin OpenAI wrapper: structured output via responses.parse(), usage logged.

The SDK already retries rate limits and 5xx with backoff; we bump max_retries and
add one retry on schema-validation failure or an incomplete/unparsed response.
LLM-facing pydantic models must stay free of Field constraints (ge, min_length, …)
— OpenAI's strict structured-output mode rejects schemas with unsupported keywords,
so range/count checks live in code (see analyze.validate_scores).
"""

import sys

from openai import OpenAI

_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI(max_retries=3)
    return _client


def generate(model: str, system: str, prompt: str, output_type,
             max_tokens: int = 16000, effort: str = "medium"):
    """One structured-output call; returns a validated instance of output_type."""
    last_error = None
    for attempt in range(2):
        try:
            response = _get_client().responses.parse(
                model=model,
                instructions=system,
                input=prompt,
                text_format=output_type,
                max_output_tokens=max_tokens,  # includes reasoning tokens
                reasoning={"effort": effort},
            )
            if response.output_parsed is None:
                raise ValueError(f"no parsed output (status={response.status})")
            usage = response.usage
            print(
                f"    [llm] {model}: {usage.input_tokens} in / {usage.output_tokens} out",
                file=sys.stderr,
            )
            return response.output_parsed
        except ValueError as e:  # incomplete response or client-side validation failure
            last_error = e
            print(f"    [llm] output failed validation, retrying: {e}", file=sys.stderr)
    raise last_error
