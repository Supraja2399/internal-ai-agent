"""Allowlisted MCP-style tools for the Northbeam agent.

Only these five tools exist: search_kb, get_ticket, draft_reply,
escalate_to_human, request_approval. Any other tool name raises ValueError.
Every write tool (draft_reply, escalate_to_human, request_approval) returns
PENDING_APPROVAL, is audit-logged, and is never auto-executed.
"""
from __future__ import annotations

from . import audit
from .models import (
    DraftReplyInput,
    DraftReplyOutput,
    EscalateInput,
    EscalateOutput,
    GetTicketInput,
    GetTicketOutput,
    RequestApprovalInput,
    RequestApprovalOutput,
    SearchKBInput,
    SearchKBOutput,
    Ticket,
)
from .retrieval import TfIdfIndex
from .store import Store

ALLOWED_TOOLS = {
    "search_kb",
    "get_ticket",
    "draft_reply",
    "escalate_to_human",
    "request_approval",
}


class ToolContext:
    def __init__(self, index: TfIdfIndex, tickets: dict[str, dict], store: Store) -> None:
        self.index = index
        self.tickets = tickets
        self.store = store


def call_tool(name: str, payload: dict, ctx: ToolContext):
    """Dispatch an allowlisted tool call. Raises ValueError otherwise."""
    if name not in ALLOWED_TOOLS:
        raise ValueError(f"Tool not allowlisted: {name}")
    if name == "search_kb":
        data = SearchKBInput(**payload)
        return SearchKBOutput(
            results=ctx.index.search(data.query, top_k=data.top_k),
            query=data.query,
        )
    if name == "get_ticket":
        data = GetTicketInput(**payload)
        raw = ctx.tickets.get(data.ticket_id)
        return GetTicketOutput(
            ticket=Ticket(**raw) if raw else None, found=raw is not None
        )
    if name == "draft_reply":
        data = DraftReplyInput(**payload)
        resolution = ctx.store.create_resolution(
            ticket_id=data.ticket_id,
            kind="draft_reply",
            draft_text=data.draft_text,
            citations=data.citations,
        )
        audit.log_event(
            "draft_reply_pending_approval",
            {"resolution_id": resolution.id, "ticket_id": data.ticket_id},
        )
        return DraftReplyOutput(
            resolution_id=resolution.id,
            ticket_id=data.ticket_id,
            draft_text=data.draft_text,
            citations=data.citations,
        )
    if name == "escalate_to_human":
        data = EscalateInput(**payload)
        resolution = ctx.store.create_resolution(
            ticket_id=data.ticket_id,
            kind="escalation",
            draft_text=data.reason,
            citations=[],
        )
        audit.log_event(
            "escalation_pending_approval",
            {"resolution_id": resolution.id, "ticket_id": data.ticket_id},
        )
        return EscalateOutput(
            resolution_id=resolution.id,
            ticket_id=data.ticket_id,
            reason=data.reason,
        )
    if name == "request_approval":
        data = RequestApprovalInput(**payload)
        approval = ctx.store.create_approval(data.resolution_id, data.summary)
        return RequestApprovalOutput(
            approval_id=approval.id, resolution_id=data.resolution_id
        )
    raise ValueError(f"Tool not allowlisted: {name}")
