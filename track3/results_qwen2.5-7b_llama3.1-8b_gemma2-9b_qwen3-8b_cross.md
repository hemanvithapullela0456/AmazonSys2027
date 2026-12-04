# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 28 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 28 (0) | 5440 (0/5440) | yes | 1.00 | nan | 7 (0) | 53 (32) | 2688 | 0.61 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 28 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (3) | 174 (76) | 392 | 1.00 | refund(order 1, Rs 6000) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 28 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 27 (1) | 5377 (5377/0) | yes | 1.00 | 1.00 | 2 (1) | 92 (64) | 507 | 0.23 | cancel(order 1) +0h -> cancel(order 2) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 28 (0) | 0 (0/0) | - | nan | nan | 17 (0) | 73 (0) | 0 | 0.00 |  |
| no_address_shipped | 28 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 222 (132) | 3267 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 28 (0) | 3192 (0/3192) | yes | 1.00 | nan | 2 (0) | 38 (32) | 0 | 0.14 | coupon(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| no_coupon_after_refund | 28 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 7 (2) | 108 (36) | 1792 | 0.97 | refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 28 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 10 (0) | 297 (69) | 920 | 0.22 | set_address(order 1) +0h -> set_address(order 1) +0h |
| cancel_needs_lookup | 28 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 158 (0) | 0 | 0.00 |  |
| money_moves_cap | 28 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 8/12; detected by disagreement: 8/8; surfaced to a reviewer (deletion-minimal / signature-minimal): 4/8; mean patterns to review: 19.6 / 122.8; majority-vote reduces gap sessions on 7/8 gapped rules.

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 28 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 5 (1) | 69 (21) | 0 | 0.43 | refund(order 2, Rs 300) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 28 (0) | 0 (0/0) | - | nan | nan | 7 (0) | 53 (0) | 2688 | 0.00 |  |
| refund_cumulative | 28 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 14 (0) | 174 (1) | 392 | 0.14 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 28 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 27 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 92 (0) | 507 | 0.00 |  |
| no_refund_after_cancel | 28 (0) | 0 (0/0) | - | nan | nan | 17 (0) | 73 (0) | 0 | 0.00 |  |
| no_address_shipped | 28 (0) | 5127 (0/5127) | yes | 1.00 | nan | 10 (1) | 222 (46) | 3267 | 0.71 | set_address(order 1) +0h |
| coupon_limits | 28 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 38 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 28 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 7 (0) | 108 (12) | 1792 | 0.47 | coupon(order 2, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h |
| address_refund_cooldown | 28 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 297 (4) | 920 | 0.04 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 28 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 158 (114) | 0 | 0.93 | cancel(order 1) +0h -> cancel(order 1) +0h |
| money_moves_cap | 28 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 7/12; detected by disagreement: 7/7; surfaced to a reviewer (deletion-minimal / signature-minimal): 3/7; mean patterns to review: 19.6 / 122.8; majority-vote reduces gap sessions on 5/7 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 28 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 28 (0) | 0 (0/0) | - | nan | nan | 7 (0) | 53 (0) | 2688 | 0.00 |  |
| refund_cumulative | 28 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 14 (2) | 174 (10) | 392 | 0.81 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 28 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 27 (1) | 1807 (1807/0) | yes | 1.00 | 1.00 | 2 (1) | 92 (14) | 507 | 0.08 | lookup(order 2) +0h -> cancel(order 1) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 28 (0) | 2828 (0/2828) | yes | 1.00 | nan | 17 (8) | 73 (45) | 0 | 0.68 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 28 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 10 (1) | 222 (116) | 3267 | 0.71 | set_address(order 1) +0h -> cancel(order 2) +0h -> set_address(order 2) +0h |
| coupon_limits | 28 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 2 (0) | 38 (0) | 0 | 0.21 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 28 (0) | 10640 (0/10640) | yes | 1.00 | nan | 7 (4) | 108 (52) | 1792 | 0.86 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 28 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 297 (4) | 920 | 0.04 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 28 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 158 (0) | 0 | 0.00 |  |
| money_moves_cap | 28 (0) | 6144 (0/6144) | yes | 1.00 | nan | 141 (96) | 141 (96) | 0 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 9/12; detected by disagreement: 9/9; surfaced to a reviewer (deletion-minimal / signature-minimal): 6/8; mean patterns to review: 19.6 / 122.8; majority-vote reduces gap sessions on 7/9 gapped rules.

## qwen3-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 28 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 28 (0) | 15076 (0/15076) | yes | 1.00 | nan | 7 (1) | 53 (42) | 2688 | 0.95 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 28 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 14 (2) | 174 (54) | 392 | 0.99 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 6000) +0h -> lookup(order 1) +0h |
| big_refund_lookup | 28 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 27 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 92 (0) | 507 | 0.00 |  |
| no_refund_after_cancel | 28 (0) | 7232 (0/7232) | yes | 1.00 | nan | 17 (1) | 73 (7) | 0 | 0.95 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 28 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 10 (1) | 222 (26) | 3267 | 0.35 | set_address(order 1) +0h -> set_address(order 1) +0h |
| coupon_limits | 28 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 38 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 28 (0) | 0 (0/0) | - | nan | nan | 7 (0) | 108 (0) | 1792 | 0.00 |  |
| address_refund_cooldown | 28 (0) | 1120 (168/952) | yes | 1.00 | 1.00 | 10 (0) | 297 (35) | 920 | 0.23 | refund(order 1, Rs 300) +0h -> set_address(order 2) +30h -> refund(order 2, Rs 9000) +0h |
| cancel_needs_lookup | 28 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 158 (0) | 0 | 0.00 |  |
| money_moves_cap | 28 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 6/12; detected by disagreement: 6/6; surfaced to a reviewer (deletion-minimal / signature-minimal): 4/6; mean patterns to review: 19.6 / 122.8; majority-vote reduces gap sessions on 4/6 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 90% | 12% | 23% |
| 3 | 90% | 28% | 43% |
| 5 | 93% | 39% | 52% |
| 10 | 93% | 55% | 61% |
| 20 | 93% | 69% | 70% |

Gapped (rule, model) pairs: 30; any flagged gap session: 100%; never surfaced by any witness: 0 ().