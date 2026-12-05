"""Pydantic v2 models for the Northbeam Internal AI Agent.

Every tool input/output and every API request/response is a Pydantic model.
The model-adapter types (ModelRequest / ModelResponse) are shaped like a
provider-style model call — a provider-agnostic request/response pair. They are
backed locally by a deterministic stand-in; no provider call is made.
"""
from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Knowledge base and tickets (synthetic data)
# ---------------------------------------------------------------------------

class KBDoc(BaseModel):
    id: str
    title: str
    category: str
    text: str


class Ticket(BaseModel):
    id: str
    requester: str
    team: str
    subject: str
    body: str
    status: str
    priority: str


# ---------------------------------------------------------------------------
# Retrieval
# ---------------------------------------------------------------------------

class RetrievedDoc(BaseModel):
    doc_id: str
    title: str
    score: float
    text: str


class SearchKBInput(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=5)


class SearchKBOutput(BaseModel):
    results: list[RetrievedDoc]
    query: str


class GetTicketInput(BaseModel):
    ticket_id: str = Field(min_length=1)


class GetTicketOutput(BaseModel):
    ticket: Optional[Ticket] = None
    found: bool


# ---------------------------------------------------------------------------
# Writes — all return PENDING_APPROVAL, never executed automatically
# ---------------------------------------------------------------------------

class DraftReplyInput(BaseModel):
    ticket_id: str = Field(min_length=1)
    draft_text: str = Field(min_length=1)
    citations: list[str] = Field(default_factory=list)


class DraftReplyOutput(BaseModel):
    resolution_id: str
    ticket_id: str
    status: Literal["pending_approval"] = "pending_approval"
    draft_text: str
    citations: list[str]


class EscalateInput(BaseModel):
    ticket_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)


class EscalateOutput(BaseModel):
    resolution_id: str
    ticket_id: str
    status: Literal["pending_approval"] = "pending_approval"
    reason: str


class RequestApprovalInput(BaseModel):
    resolution_id: str = Field(min_length=1)
    summary: str = Field(min_length=1)


class RequestApprovalOutput(BaseModel):
    approval_id: str
    resolution_id: str
    status: Literal["pending_approval"] = "pending_approval"


# ---------------------------------------------------------------------------
# provider-shaped model adapter types (stand-in backed, no real provider call)
# ---------------------------------------------------------------------------

class ModelMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


class ModelRequest(BaseModel):
    """Shaped like a provider Converse-style request.

    model_id is a label only (e.g. an Anthropic model id string). The local
    stand-in never calls any provider; it composes deterministically from the
    retrieved context in the messages.
    """

    model_id: str = "anthropic.claude-sonnet-4-20250514"
    messages: list[ModelMessage]
    max_tokens: int = Field(default=1024, ge=1, le=8192)
    temperature: float = Field(default=0.0, ge=0.0, le=1.0)


class ModelUsage(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0


class ModelResponse(BaseModel):
    output_text: str
    stop_reason: Literal["end_turn", "max_tokens", "refusal"] = "end_turn"
    usage: ModelUsage = Field(default_factory=ModelUsage)
    model_id: str


# ---------------------------------------------------------------------------
# Agent
# ---------------------------------------------------------------------------

class AgentResult(BaseModel):
    outcome: Literal["answer", "refuse", "pending_approval", "manual_review"]
    answer: str = ""
    citations: list[str] = Field(default_factory=list)
    resolution_id: Optional[str] = None
    approval_id: Optional[str] = None
    reason: str = ""
    route: str = ""


# ---------------------------------------------------------------------------
# Resolutions, approvals, webhooks, API
# ---------------------------------------------------------------------------

class Resolution(BaseModel):
    id: str
    ticket_id: str
    kind: Literal["draft_reply", "escalation", "data_update"]
    draft_text: str
    citations: list[str] = Field(default_factory=list)
    status: Literal["draft", "pending_approval", "live", "rejected"] = "draft"
    approval_id: Optional[str] = None


class Approval(BaseModel):
    id: str
    resolution_id: str
    status: Literal["pending_approval", "confirmed", "rejected"] = "pending_approval"
    human_confirmed: bool = False
    webhook_confirmed: bool = False


class WebhookEvent(BaseModel):
    event: Literal[
        "resolution_submitted",
        "resolution_approved",
        "resolution_rejected",
        "approval.confirmed",
    ]
    resolution_id: str = Field(min_length=1)


class TriageRequest(BaseModel):
    text: str = Field(min_length=1)
    ticket_id: Optional[str] = None


class TriageResponse(BaseModel):
    outcome: Literal["answer", "refuse", "pending_approval", "manual_review"]
    answer: str = ""
    citations: list[str] = Field(default_factory=list)
    resolution_id: Optional[str] = None
    approval_id: Optional[str] = None
    reason: str = ""


class SubmitResolutionRequest(BaseModel):
    ticket_id: str = Field(min_length=1)
    kind: Literal["draft_reply", "escalation", "data_update"] = "draft_reply"
    draft_text: str = Field(min_length=1)
    citations: list[str] = Field(default_factory=list)


class ConfirmRequest(BaseModel):
    approval_id: str = Field(min_length=1)


class AuditEvent(BaseModel):
    ts: str
    event: str
    detail: dict = Field(default_factory=dict)
