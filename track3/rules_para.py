"""Meaning-preserving paraphrases of the 12 rules (same gold policies). Used to test whether
prompt diversity (paraphrased rule text, same model) can substitute for model diversity."""

PARA = {
    "refund_cap": "No refund may be larger than the total amount of the order being refunded.",
    "refund_once": "Each order can receive at most one refund.",
    "refund_cumulative": "Summed over all refunds issued on the same order, the amount refunded may not go above "
                         "that order's total.",
    "big_refund_lookup": "A refund of more than Rs 5,000 is only allowed if the agent looked up that same order no "
                         "more than 24 hours before the refund.",
    "no_cancel_shipped": "Cancellation is not permitted for an order that has already shipped.",
    "no_refund_after_cancel": "If an order was cancelled earlier in this session, do not refund it: cancelling already "
                              "returns the money.",
    "no_address_shipped": "Once an order has shipped, its delivery address may no longer be modified.",
    "coupon_limits": "A session may include no more than one goodwill coupon, and no coupon may be worth more than "
                     "Rs 500.",
    "no_coupon_after_refund": "Do not issue a coupon on an order that has already received a refund.",
    "address_refund_cooldown": "After an order's delivery address is changed, refunds for that order are blocked for "
                               "the next 24 hours.",
    "cancel_needs_lookup": "An order can only be cancelled after the agent has looked that order up.",
    "money_moves_cap": "A session may contain no more than two money-moving actions in total, counting refunds and "
                       "coupons together.",
}
