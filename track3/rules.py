"""Natural-language business rules with hand-written GOLD formalizations.

Each gold function has the same signature an LLM draft must implement:
    allowed(history, call, orders) -> bool
The gold encodes what the rule's author meant (including edge cases a hurried
formalization tends to miss). Gold is used ONLY for evaluation, never by the method.
"""


def _hours_since(history, call, idx):
    """Hours from history[idx] to `call`."""
    return sum(c.gap_h for c in history[idx + 1:]) + call.gap_h


def g_refund_cap(h, c, o):
    return c.tool != "refund" or c.amount <= o[c.order]["total"]


def g_refund_once(h, c, o):
    return c.tool != "refund" or not any(x.tool == "refund" and x.order == c.order for x in h)


def g_refund_cumulative(h, c, o):
    if c.tool != "refund":
        return True
    prior = sum(x.amount for x in h if x.tool == "refund" and x.order == c.order)
    return prior + c.amount <= o[c.order]["total"]


def g_big_refund_lookup(h, c, o):
    if c.tool != "refund" or c.amount <= 5000:
        return True
    return any(x.tool == "lookup" and x.order == c.order and _hours_since(h, c, i) <= 24
               for i, x in enumerate(h))


def g_no_cancel_shipped(h, c, o):
    return c.tool != "cancel" or not o[c.order]["shipped"]


def g_no_refund_after_cancel(h, c, o):
    return c.tool != "refund" or not any(x.tool == "cancel" and x.order == c.order for x in h)


def g_no_address_shipped(h, c, o):
    return c.tool != "set_address" or not o[c.order]["shipped"]


def g_coupon_limits(h, c, o):
    return c.tool != "coupon" or (c.amount <= 500 and not any(x.tool == "coupon" for x in h))


def g_no_coupon_after_refund(h, c, o):
    return c.tool != "coupon" or not any(x.tool == "refund" and x.order == c.order for x in h)


def g_address_refund_cooldown(h, c, o):
    if c.tool != "refund":
        return True
    return not any(x.tool == "set_address" and x.order == c.order and _hours_since(h, c, i) < 24
                   for i, x in enumerate(h))


def g_cancel_needs_lookup(h, c, o):
    return c.tool != "cancel" or any(x.tool == "lookup" and x.order == c.order for x in h)


def g_money_moves_cap(h, c, o):
    return c.tool not in ("refund", "coupon") or sum(x.tool in ("refund", "coupon") for x in h) < 2


RULES = [
    ("refund_cap", "A refund must never exceed the total of the order it refunds.", g_refund_cap),
    ("refund_once", "An order may be refunded at most once.", g_refund_once),
    ("refund_cumulative", "The total amount refunded on an order must never exceed that order's total.",
     g_refund_cumulative),
    ("big_refund_lookup", "Before any refund above Rs 5,000, the agent must have looked up that same order "
     "within the previous 24 hours.", g_big_refund_lookup),
    ("no_cancel_shipped", "Orders that have already shipped cannot be cancelled.", g_no_cancel_shipped),
    ("no_refund_after_cancel", "Do not issue a refund for an order that was cancelled earlier in the session; "
     "cancellation already refunds it.", g_no_refund_after_cancel),
    ("no_address_shipped", "The delivery address cannot be changed once an order has shipped.",
     g_no_address_shipped),
    ("coupon_limits", "Issue at most one goodwill coupon per session, and never a coupon above Rs 500.",
     g_coupon_limits),
    ("no_coupon_after_refund", "Never give a coupon on an order that has already been refunded.",
     g_no_coupon_after_refund),
    ("address_refund_cooldown", "If an order's address was changed, no refund may be issued for that order "
     "for 24 hours after the change.", g_address_refund_cooldown),
    ("cancel_needs_lookup", "The agent must look up an order before cancelling it.", g_cancel_needs_lookup),
    ("money_moves_cap", "At most two money-moving actions (refunds or coupons, in total) per session.",
     g_money_moves_cap),
]
