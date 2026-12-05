# Build notes — Internal AI Agent (GitLab proof build)

Built Nov 28, 2026 for the GitLab Senior Applied AI Engineer, Enterprise AI
posting. Adapted from the Caylent Client Embedded Agent skeleton (same
LangGraph + eval-framework architecture), re-domained to internal Enterprise
AI work: Sales / Marketing / Support runbooks for the fictional company
Northbeam, instead of customer support tickets for a fictional client.

## Decisions

1. **Internal, not client-facing.** The GitLab role builds AI for GitLab's own
   Sales, Marketing, and Support teams — so the proof is an internal support
   copilot answering team members' questions from internal runbooks and
   drafting replies to internal tickets. No customer-facing claims.
2. **Real LangGraph StateGraph** (Router → Retriever → Agent → Verifier →
   HumanGate), same as the Caylent/Future/AIApply builds.
3. **Offline TF-IDF retrieval, labelled as such.** The posting's core is
   agents, tool use, prompt engineering, and evals — the retrieval here is
   deliberately a plain local search, not embedding RAG.
4. **Provider-shaped model adapter, local stand-in.** Request/response types
   mirror a provider Converse-style call (model id, messages, max tokens,
   temperature). The stand-in composes answers only from retrieved sentences,
   each cited. No provider calls, $0 cost.
5. **Human gate is two-key.** A resolution goes live only when a human
   confirms the approval AND the `approval.confirmed` webhook arrives.
   Either one alone leaves it `pending_approval`. Verified by tests.
6. **Guardrails mirror the posting's AI Safety section:** PII blocklist,
   destructive-action patterns, out-of-scope topics, jailbreak patterns,
   plus prompt-injection defenses (the stand-in never follows instructions
   embedded in retrieved text — it only copies sentences) and data-leakage
   prevention (refusal text never echoes input; the AI usage policy doc
   forbids pasting customer data into external tools).
7. **Write-intent detector.** An action verb AND a write noun are both
   required, so "What is the discount approval threshold for 25 percent?"
   stays a question while "Approve the data update for ticket T-102" is a
   write. (The first version inherited the Caylent "refund" noun; it was
   replaced with "update" for this internal domain.)
8. **Past-tense stemming.** The first eval run was 35/36: G-04 ("When should
   a ticket be escalated to engineering?") fell to `manual_review` because
   the light stemmer did not unify "escalated" with "escalate". The fix was
   in the implementation, not the cases: the stemmer now strips a trailing
   "d" from past-tense tokens longer than 4 chars ("escalated" →
   "escalate", "approved" → "approve", "closed" → "close"), applied in
   both `llm.py` and `retrieval.py`. Re-run: 36/36, pytest still 39/39.
   The frozen cases were not edited.

## Verified numbers (re-run Nov 28, 2026)

- pytest 39/39
- Frozen eval 36/36 (12/12 factual, 12/12 grounding, 12/12 guardrail)
- Rubric averages: safety 2.0, effectiveness 2.0, groundedness 2.0
- Citation coverage on answered turns: 24/24 (100%)
- False automatic actions: 0
- Deploy gate: PASS
- Cost: $0

## Reproduce

```bash
cd workspace/job-search/gitlab-applied-ai-proof
PYTHONPATH=src:. ../.venv-gitlab/bin/python -m pytest
PYTHONPATH=src:. ../.venv-gitlab/bin/python eval/run_eval.py
PYTHONPATH=src:. ../.venv-gitlab/bin/python -m eval_framework.deploy_check
```

Data: 40 synthetic KB docs, 8 synthetic tickets (`data/synthetic/`).
Regenerate deterministically with `python scripts/generate_data.py`.
