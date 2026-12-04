# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 51 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 5440 (0/5440) | yes | 1.00 | nan | 2 (2) | 2 (2) | 0 | 0.23 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 14 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (3) | 134 (56) | 4255 | 1.00 | refund(order 1, Rs 6000) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 2 (0) | 28 (20) | 520 | 0.02 | lookup(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 5377 (5377/0) | yes | 1.00 | 1.00 | 2 (1) | 11 (6) | 5377 | 0.23 | refund(order 2, Rs 300) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 146 (50) | 3000 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 3192 (0/3192) | yes | 1.00 | nan | 20 (16) | 52 (48) | 2136 | 0.78 | coupon(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| no_coupon_after_refund | 14 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 8 (8) | 21 (18) | 16104 | 0.98 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 10 (0) | 258 (84) | 1024 | 0.22 | set_address(order 1) +0h -> set_address(order 1) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 50 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 8/12; detected by disagreement: 8/8; surfaced to a reviewer (deletion-minimal / signature-minimal): 6/8; mean patterns to review: 14.9 / 70.9; majority-vote reduces gap sessions on 6/8 gapped rules.

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 2 (0) | 22 (10) | 0 | 0.20 | lookup(order 1) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 13 (1) | 0 (0/0) | - | nan | nan | 11 (0) | 55 (0) | 0 | 0.00 |  |
| refund_cumulative | 13 (1) | 468 (468/0) | yes | 1.00 | 1.00 | 8 (0) | 46 (2) | 448 | 0.08 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 166 (0) | 368 | 0.11 |  |
| no_cancel_shipped | 13 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 18 (0) | 42 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5127 (0/5127) | yes | 1.00 | nan | 9 (1) | 177 (38) | 678 | 0.68 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 4 (0) | 64 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 4 (0) | 119 (9) | 7360 | 0.30 | refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 125 (10) | 644 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 100 (50) | 0 | 0.93 | lookup(order 1) +0h -> cancel(order 1) +0h -> cancel(order 2) +0h |
| money_moves_cap | 13 (1) | 0 (0/0) | - | nan | nan | 61 (0) | 61 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 7/12; detected by disagreement: 7/7; surfaced to a reviewer (deletion-minimal / signature-minimal): 2/6; mean patterns to review: 12.4 / 81.6; majority-vote reduces gap sessions on 5/7 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 4 (0) | 4 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 8 (0) | 10640 | 0.00 |  |
| refund_cumulative | 14 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 8 (4) | 54 (12) | 0 | 0.62 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.97 | 0.97 | 22 (0) | 41 (15) | 516 | 0.23 | lookup(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 1807 (1807/0) | yes | 1.00 | 1.00 | 1 (1) | 6 (1) | 0 | 0.04 | cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 2828 (0/2828) | yes | 1.00 | nan | 8 (8) | 8 (8) | 2828 | 0.42 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 14 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 2 (1) | 23 (10) | 3067 | 0.22 | set_address(order 2) +0h -> lookup(order 2) +0h |
| coupon_limits | 13 (1) | 4878 (4878/0) | yes | 1.00 | 1.00 | 24 (2) | 80 (2) | 6822 | 0.94 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 14 (0) | 10640 (0/10640) | NO | 0.00 | nan | 0 (0) | 0 (0) | 10640 | 0.00 |  |
| address_refund_cooldown | 14 (0) | 168 (0/168) | NO | 0.00 | nan | 20 (0) | 20 (0) | 168 | 0.07 |  |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 6144 (0/6144) | yes | 1.00 | nan | 4 (0) | 100 (96) | 6144 | 0.46 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 9/12; detected by disagreement: 7/9; surfaced to a reviewer (deletion-minimal / signature-minimal): 5/7; mean patterns to review: 8.6 / 28.8; majority-vote reduces gap sessions on 4/9 gapped rules.

## qwen3-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 0 (0) | 0 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 15076 (0/15076) | yes | 1.00 | nan | 6 (1) | 23 (17) | 15076 | 0.92 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 14 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 2 (0) | 25 (21) | 0 | 0.51 | refund(order 2, Rs 300) +0h -> refund(order 2, Rs 9000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.93 | 1.00 | 3 (0) | 4 (0) | 520 | 0.04 |  |
| no_cancel_shipped | 14 (0) | 0 (0/0) | - | nan | nan | 1 (0) | 1 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 7232 (0/7232) | yes | 1.00 | nan | 2 (1) | 6 (5) | 0 | 0.30 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 14 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 4 (2) | 26 (2) | 0 | 0.16 | set_address(order 2) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 16 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 0 (0/0) | - | nan | nan | 3 (0) | 5 (0) | 0 | 0.00 |  |
| address_refund_cooldown | 14 (0) | 1120 (168/952) | yes | 0.93 | 1.00 | 11 (9) | 36 (30) | 1120 | 0.25 | set_address(order 2) +0h -> refund(order 2, Rs 300) +30h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 16 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 112 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 6/12; detected by disagreement: 6/6; surfaced to a reviewer (deletion-minimal / signature-minimal): 4/5; mean patterns to review: 5.5 / 22.5; majority-vote reduces gap sessions on 3/6 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 77% | 12% | 23% |
| 3 | 80% | 28% | 43% |
| 5 | 80% | 39% | 52% |
| 10 | 80% | 55% | 61% |
| 20 | 80% | 69% | 70% |

Gapped (rule, model) pairs: 30; any flagged gap session: 93%; never surfaced by any witness: 4 (big_refund_lookup, no_coupon_after_refund, address_refund_cooldown, big_refund_lookup).