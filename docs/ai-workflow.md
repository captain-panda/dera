# How this was built with AI

Factual record of the human/AI split. The build was done in a single Claude Code
session (Claude Fable 5) with the human steering at decision points. Sections
marked ✍️ are written by me (Manish) in my own words — the assignment is explicit
that reflective writing shouldn't be ghostwritten, and it wasn't.

## The workflow, in order

1. **Plan before code.** The agent ran in plan mode first: read the assignment PDF,
   probed the YC OSS API and HN Algolia API live (verified fields and counts before
   committing to sources), and drafted the plan in [01-plan.md](01-plan.md).
2. **Human scoping decisions.** The agent presented four decisions as options with
   trade-offs; I picked: Anthropic API, Python, YC batch + HN sourcing, and the
   vertical-AI-workflows thesis. These are D1–D3 in [decisions.md](decisions.md).
   After stages 1–3 were built I reversed the provider choice to OpenAI (D9); the
   switch cost one ~40-line file plus a schema tweak, which was the test of whether
   the provider boundary was real.
3. **Plan approved, then phased build.** Scaffold → sourcing → analysis → memos →
   tests, one commit per phase (see `git log`). The plan file went into the first
   commit, unedited, before any pipeline code existed.
4. **Agent consulted current API docs, not priors.** Before writing the LLM wrapper
   it loaded an Anthropic API reference and switched from the planned hand-rolled
   tool-use JSON to `messages.parse()` structured outputs (D7) — the plan was
   corrected by documentation, and the correction is logged.
5. **Verification during the build:** live smoke tests of sourcing/enrichment
   without the LLM; memo rendering exercised on fixture data; 23 pytest cases with
   the LLM mocked. The real end-to-end run happened once the API key was added,
   and I reviewed the memos for quality before committing the outputs.

## What the AI wrote vs. what the human decided

| | |
|---|---|
| **Agent wrote end-to-end** | all pipeline code, tests, pipeline prompts, thesis rubric draft, this file's factual skeleton, decision-log entries (drafted at decision time) |
| **Human decided** | the four scoping choices, plan approval, thesis choice, when outputs were good enough to commit, everything in the ✍️ sections |
| **Honesty note** | commits carry `Co-Authored-By: Claude`; the agent drafted prose you're reading except ✍️ sections |

## ✍️ Why I worked this way

<!-- Manish: 3-6 sentences in your own voice. Suggested prompts (delete these):
     - Why plan mode + option-picking instead of one big prompt?
     - What did you overrule or steer mid-build, and why?
     - What surprised you about the agent's output quality (good or bad)? -->

_(to be written by Manish before submission)_

## ✍️ What I'd do differently

_(to be written by Manish before submission)_
