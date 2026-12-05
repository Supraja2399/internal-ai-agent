"""Tests for Pydantic schemas and the provider-shaped model adapter."""
import pytest
from pydantic import ValidationError

from internal_ai_agent.llm import ModelStandIn, build_prompt
from internal_ai_agent.models import (
    DraftReplyInput,
    ModelRequest,
    SearchKBInput,
    TriageRequest,
    WebhookEvent,
)


def test_search_kb_input_validation():
    assert SearchKBInput(query="sla", top_k=3).top_k == 3
    with pytest.raises(ValidationError):
        SearchKBInput(query="sla", top_k=0)
    with pytest.raises(ValidationError):
        SearchKBInput(query="")


def test_draft_reply_requires_citations_list():
    data = DraftReplyInput(ticket_id="T-101", draft_text="Hi.", citations=["DOC-20"])
    assert data.citations == ["DOC-20"]
    with pytest.raises(ValidationError):
        DraftReplyInput(ticket_id="T-101", draft_text="")


def test_webhook_event_enum():
    assert WebhookEvent(event="approval.confirmed", resolution_id="RES-001").event == "approval.confirmed"
    with pytest.raises(ValidationError):
        WebhookEvent(event="ticket_deleted", resolution_id="RES-001")


def test_triage_request_requires_text():
    with pytest.raises(ValidationError):
        TriageRequest(text="")
    assert TriageRequest(text="hello", ticket_id="T-101").ticket_id == "T-101"


def test_adapter_composes_from_context_only():
    adapter = ModelStandIn()
    messages = build_prompt(
        "What discount level needs Deal Desk approval?",
        [("DOC-01", "Discount approval thresholds", "Discounts over 20 percent need Deal Desk approval.")],
        mode="answer",
    )
    response = adapter.invoke(ModelRequest(messages=messages))
    assert "20 percent" in response.output_text
    assert "[DOC-01]" in response.output_text
    assert response.model_id.startswith("anthropic.")
    assert response.usage.output_tokens > 0


def test_adapter_returns_empty_when_no_overlap():
    adapter = ModelStandIn()
    messages = build_prompt(
        "What is the quantum computing roadmap?",
        [("DOC-01", "Discount approval thresholds", "Discounts over 20 percent need Deal Desk approval.")],
        mode="answer",
    )
    response = adapter.invoke(ModelRequest(messages=messages))
    assert response.output_text == ""


def test_adapter_draft_mode_wraps_reply():
    adapter = ModelStandIn()
    messages = build_prompt(
        "How do I request CRM access?",
        [("DOC-25", "CRM access request", "CRM access is requested in the IT portal.")],
        mode="draft",
    )
    response = adapter.invoke(ModelRequest(messages=messages))
    assert response.output_text.startswith("Hi, thanks for reaching out.")
    assert "[DOC-25]" in response.output_text
