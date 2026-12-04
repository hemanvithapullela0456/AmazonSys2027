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

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 7 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 2 (1) | 22 (11) | 0 | 0.20 | lookup(order 1) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 7 (0) | 0 (0/0) | - | nan | nan | 6 (0) | 12 (0) | 0 | 0.00 |  |
| refund_cumulative | 7 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 8 (0) | 14 (0) | 468 | 0.08 |  |
| big_refund_lookup | 7 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 368 | 0.11 |  |
| no_cancel_shipped | 6 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 7 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 7 (0) | 5127 (0/5127) | yes | 1.00 | nan | 8 (1) | 12 (5) | 5127 | 0.63 | set_address(order 1) +0h |
| coupon_limits | 7 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 7 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 3 (0) | 10 (4) | 3232 | 0.24 | refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 7 (0) | 168 (0/168) | yes | 0.50 | nan | 10 (0) | 59 (8) | 5584 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 7 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 56 (34) | 0 | 0.93 | refund(order 1, Rs 300) +0h -> cancel(order 1) +0h |
| money_moves_cap | 7 (0) | 0 (0/0) | - | nan | nan | 61 (0) | 61 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 7/12; detected by disagreement: 7/7; surfaced to a reviewer (deletion-minimal / signature-minimal): 3/5; mean patterns to review: 11.5 / 26.8; majority-vote reduces gap sessions on 4/7 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 7 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| refund_once | 7 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 8 (0) | 0 | 0.00 |  |
| refund_cumulative | 7 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 8 (6) | 52 (16) | 8163 | 0.62 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 7 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 7 (0) | 1807 (1807/0) | NO | 0.00 | 0.00 | 5 (0) | 5 (0) | 1807 | 0.19 |  |
| no_refund_after_cancel | 7 (0) | 2828 (0/2828) | yes | 1.00 | nan | 8 (8) | 8 (8) | 0 | 0.42 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 7 (0) | 5127 (5127/0) | yes | 0.65 | 0.65 | 8 (8) | 8 (8) | 5127 | 0.63 | set_address(order 2) +0h -> lookup(order 1) +0h |
| coupon_limits | 7 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 18 (2) | 18 (2) | 6866 | 0.88 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 7 (0) | 10640 (0/10640) | NO | 0.00 | nan | 0 (0) | 0 (0) | 10640 | 0.00 |  |
| address_refund_cooldown | 7 (0) | 168 (0/168) | NO | 0.00 | nan | 20 (0) | 20 (0) | 168 | 0.07 |  |
| cancel_needs_lookup | 7 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| money_moves_cap | 7 (0) | 6144 (0/6144) | yes | 1.00 | nan | 96 (96) | 96 (96) | 6144 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 9/12; detected by disagreement: 5/9; surfaced to a reviewer (deletion-minimal / signature-minimal): 5/5; mean patterns to review: 14.6 / 18.2; majority-vote reduces gap sessions on 1/9 gapped rules.

## qwen3-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 7 (0) | 0 (0/0) | - | nan | nan | 0 (0) | 0 (0) | 0 | 0.00 |  |
| refund_once | 7 (0) | 15076 (0/15076) | yes | 1.00 | nan | 1 (1) | 1 (1) | 15076 | 0.35 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 7 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 6 (6) | 6 (6) | 0 | 0.88 | refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 7 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 7 (0) | 0 (0/0) | - | nan | nan | 1 (0) | 1 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 7 (0) | 7232 (0/7232) | yes | 1.00 | nan | 2 (1) | 6 (5) | 0 | 0.30 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 7 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 4 (2) | 18 (2) | 1807 | 0.16 | set_address(order 1) +0h -> set_address(order 1) +0h |
| coupon_limits | 7 (0) | 0 (0/0) | - | nan | nan | 0 (0) | 0 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 7 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| address_refund_cooldown | 7 (0) | 1120 (168/952) | yes | 0.93 | 1.00 | 13 (10) | 32 (28) | 1120 | 0.29 | set_address(order 2) +0h -> refund(order 2, Rs 300) +30h |
| cancel_needs_lookup | 7 (0) | 0 (0/0) | - | nan | nan | 14 (0) | 14 (0) | 0 | 0.00 |  |
| money_moves_cap | 7 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 6/12; detected by disagreement: 5/6; surfaced to a reviewer (deletion-minimal / signature-minimal): 5/5; mean patterns to review: 11.6 / 14.7; majority-vote reduces gap sessions on 2/6 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 60% | 12% | 23% |
| 3 | 63% | 28% | 43% |
| 5 | 63% | 39% | 52% |
| 10 | 67% | 55% | 61% |
| 20 | 70% | 69% | 70% |

Gapped (rule, model) pairs: 30; any flagged gap session: 83%; never surfaced by any witness: 8 (no_coupon_after_refund, refund_cumulative, big_refund_lookup, big_refund_lookup, no_cancel_shipped, no_coupon_after_refund, address_refund_cooldown, big_refund_lookup).