# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 7 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 7 (0) | 5440 (0/5440) | yes | 1.00 | nan | 2 (2) | 2 (2) | 5440 | 0.23 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 7 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (5) | 102 (75) | 8417 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 7 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 7 (0) | 5377 (5377/0) | yes | 0.44 | 0.44 | 9 (5) | 9 (5) | 5377 | 0.69 | refund(order 2, Rs 300) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 7 (0) | 0 (0/0) | - | nan | nan | 0 (0) | 0 (0) | 0 | 0.00 |  |
| no_address_shipped | 7 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 121 (38) | 5299 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 7 (0) | 3192 (0/3192) | yes | 1.00 | nan | 16 (16) | 16 (16) | 3192 | 0.70 | coupon(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| no_coupon_after_refund | 7 (0) | 16616 (1792/14824) | yes | 0.06 | 0.57 | 3 (0) | 3 (0) | 16616 | 0.76 |  |
| address_refund_cooldown | 7 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 2 (0) | 218 (64) | 1616 | 0.05 | set_address(order 1) +0h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 7 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 8 (0) | 33210 | 0.00 |  |
| money_moves_cap | 7 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 8/12; detected by disagreement: 8/8; surfaced to a reviewer (deletion-minimal / signature-minimal): 6/7; mean patterns to review: 15.4 / 53.2; majority-vote reduces gap sessions on 1/8 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 75% | 15% | 28% |
| 3 | 88% | 35% | 52% |
| 5 | 88% | 47% | 61% |
| 10 | 88% | 63% | 69% |
| 20 | 88% | 77% | 75% |

Gapped (rule, model) pairs: 8; any flagged gap session: 100%; never surfaced by any witness: 1 (no_coupon_after_refund).