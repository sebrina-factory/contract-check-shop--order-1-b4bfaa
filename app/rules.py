"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: calculate_refund_amount ---
@helper("Returns the valid refund amount up to the order total.")
def calculate_refund_amount(requested_cents: int, order_total_cents: int) -> int:
    if requested_cents < 0:
        return requested_cents
    return min(requested_cents, order_total_cents)


# --- stage: needs_human_approval ---
@helper("Returns true if the refund amount requires human review based on the limit.")
def needs_human_approval(refund_cents: int) -> bool:
    return refund_cents >= 25000


# --- stage: format_reply_message ---
@helper("Returns the plain and short reply message for the customer.")
def format_reply_message(refund_cents: int) -> str:
    if refund_cents < 0:
        raise ValueError("refund_cents cannot be negative")
    if refund_cents == 0:
        return "No refund was applied.\n\nSupport"
    dollars = refund_cents / 100
    return f"Your refund of ${dollars:.2f} has been processed.\n\nSupport"


# --- stage: generate_idempotency_key ---
@helper("Returns a unique idempotency key for money calls.")
def generate_idempotency_key(ticket_id: str, order_id: str) -> str:
    return f"idemp-{ticket_id}-{order_id}"
