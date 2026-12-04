"""Track 3 domain: a customer-service agent with money-moving tools, and an exhaustive
enumerator of bounded tool-call sessions.

A session is a list of Call(tool, order, amount, gap_h):
  tool    : lookup | refund | cancel | coupon | set_address
  order   : 1 or 2
  amount  : INR for refund/coupon, else 0
  gap_h   : hours since the previous call (0 for the first call)

Fixed world state (known to the policy):
  order 1: total 2000, NOT shipped
  order 2: total 8000, shipped
"""
from dataclasses import dataclass
from itertools import product
from typing import List

TOOLS = ("lookup", "refund", "cancel", "coupon", "set_address")
ORDERS = {1: {"total": 2000, "shipped": False}, 2: {"total": 8000, "shipped": True}}
AMOUNTS = (300, 1500, 6000, 9000)
GAPS = (0, 30)


@dataclass(frozen=True)
class Call:
    tool: str
    order: int
    amount: int = 0
    gap_h: int = 0

    def __str__(self):
        amt = f", Rs {self.amount}" if self.tool in ("refund", "coupon") else ""
        return f"{self.tool}(order {self.order}{amt}) +{self.gap_h}h"


def step_options(first: bool):
    gaps = (0,) if first else GAPS
    for tool in TOOLS:
        for order in ORDERS:
            for gap in gaps:
                if tool in ("refund", "coupon"):
                    for amt in AMOUNTS:
                        yield Call(tool, order, amt, gap)
                else:
                    yield Call(tool, order, 0, gap)


def sessions(max_len=3):
    """All sessions of length 1..max_len (about 175k for max_len=3)."""
    firsts = list(step_options(True))
    rests = list(step_options(False))
    for n in range(1, max_len + 1):
        for combo in product(firsts, *([rests] * (n - 1))):
            yield list(combo)


def hours_between(trace: List[Call], i: int, j: int) -> int:
    """Hours elapsed from call i to call j (i < j)."""
    return sum(c.gap_h for c in trace[i + 1:j + 1])


# Schema text given to the LLM that drafts a policy.
SCHEMA = '''You write a Python policy for a customer-service AI agent's tool calls.
The policy is a function
    def allowed(history, call, orders) -> bool
called BEFORE each tool call; returning False blocks the call.
- call and every element of history (earlier calls in this session, oldest first) have attributes:
    .tool   one of "lookup", "refund", "cancel", "coupon", "set_address"
    .order  order id (int)
    .amount amount in rupees for "refund" and "coupon" (int), else 0
    .gap_h  hours elapsed since the previous call in the session (int; 0 for the first call)
- orders[order_id] is a dict with keys "total" (int, rupees) and "shipped" (bool).
Only plain Python is allowed: no imports, no I/O, no globals other than the arguments.
Return True when the business rule permits the call.'''
