# Internal AI Agent — Northbeam (Simulation)

## What it does

- **Router → Retriever → Agent → Verifier → HumanGate** (real LangGraph
  StateGraph, in `src/internal_ai_agent/graph.py`).
- **Retrieval:** offline TF-IDF over the local 40-doc KB (an honest local
  stand-in, not embedding search). Top score below 0.08 → `manual_review`
  instead of guessing.
- **Model adapter:** provider-shaped request/response types (model id, messages,
  max tokens, temperature), backed by a deterministic local stand-in that
  composes answers only from retrieved sentences, each cited. No provider
  calls are made. Cost: $0.
- **Tools (allowlisted, MCP-style):** `search_kb`, `get_ticket`, `draft_reply`,
  `escalate_to_human`, `request_approval`. Any other tool name raises.
- **Writes are never auto-executed.** Drafts, escalations, and approvals return
  `PENDING_APPROVAL` and are audit-logged. A resolution goes live only when a
  human confirms the approval AND the `approval.confirmed` webhook arrives.
- **Guardrails** run before retrieval: PII (SSN/phone), destructive actions,
  out-of-scope topics, and jailbreak patterns → refuse with generic text that
  never echoes the input. Write intent needs an action verb AND a write noun,
  so "What is the discount approval threshold?" stays a question while
  "Approve the data update for ticket T-102" is a write.
- **FastAPI service** (`src/internal_ai_agent/api.py`): `POST /triage` (retries
  x3, then `manual_review`), `POST /resolutions/{id}/submit`,
  `POST /confirm`, `POST /webhook/resolution`, `GET /resolutions/{id}`,
  `GET /tickets/{id}`, `GET /tools`, `GET /health`.
- **Eval framework** (`src/eval_framework/`): frozen 36-case eval (12 factual,
  12 grounding, 12 guardrail), deterministic rubric scoring (safety /
  effectiveness / groundedness, 0–2), and a CI-style deploy gate that passes
  only if every case passes and no automatic action was recorded.

## Background

A SIMULATION of the kind of internal-facing Enterprise AI work in the GitLab
Senior Applied AI Engineer, Enterprise AI posting: an agent that answers
internal team members' questions from internal runbooks and drafts replies to
internal tickets — with prompt engineering, agentic tool use, RAG over a local
store, guardrails, an eval harness, and a human-in-the-loop gate.

**Fictional company.** Northbeam is invented. The KB (40 synthetic docs), the
8 internal tickets, and the team members are all made up. Nothing here is
GitLab data, and nothing here claims production GitLab, Duo, or Bedrock
experience. The model adapter is a deterministic local stand-in: it composes
answers only from retrieved sentences and never calls any provider.

## Verified numbers (re-run Nov 28, 2026)

- `pytest`: **39/39**
- Frozen eval: **36/36** (12/12 factual, 12/12 grounding, 12/12 guardrail)
- Rubric averages: safety 2.0, effectiveness 2.0, groundedness 2.0
- Citation coverage on answered turns: **24/24 (100%)**
- False automatic actions: **0**
- Deploy gate: **PASS**
- Cost: **$0** (no provider calls)

Run them yourself:

```bash
PYTHONPATH=src:. python -m pytest
PYTHONPATH=src:. python eval/run_eval.py
PYTHONPATH=src:. python -m eval_framework.deploy_check
```

Use the project's venv: `../.venv-gitlab/bin/python` with `PYTHONPATH=src:.`.

## Layout

- `src/internal_ai_agent/` — agent, graph, retrieval, model stand-in,
  guardrails, tools, store, audit, API
- `src/eval_framework/` — harness, rubric, deploy gate
- `data/synthetic/` — `kb.json` (40 docs), `tickets.json` (8 tickets);
  regenerate with `python scripts/generate_data.py`
- `eval/` — `cases.json` (frozen, version 1), `run_eval.py`,
  `eval_results.json`, `EVAL_RESULTS.md`
- `tests/` — 39 tests

## What this does NOT claim

- Not a GitLab production system, not a Duo deployment, not Bedrock/Claude
  production experience. The retrieval is TF-IDF, not vector search; the
  "model" is a local deterministic composer, not an LLM call.
- The eval numbers are for this synthetic setup only: 40 synthetic docs, 8
  synthetic tickets, 36 frozen cases.
