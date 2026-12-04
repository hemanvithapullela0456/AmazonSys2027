# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 10 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 10 (0) | 5440 (0/5440) | yes | 1.00 | nan | 1 (0) | 3 (2) | 5440 | 0.12 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 10 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (5) | 138 (119) | 2993 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| big_refund_lookup | 10 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 10 (0) | 5377 (5377/0) | yes | 1.00 | 1.00 | 5 (1) | 43 (38) | 4161 | 0.48 | cancel(order 2) +0h -> cancel(order 1) +0h |
| no_refund_after_cancel | 10 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 10 (0) | 0 | 0.00 |  |
| no_address_shipped | 10 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 137 (51) | 4885 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 10 (0) | 3192 (0/3192) | yes | 1.00 | nan | 18 (16) | 18 (16) | 3192 | 0.75 | coupon(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| no_coupon_after_refund | 10 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 13 (5) | 57 (34) | 16104 | 1.00 | refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 10 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 2 (0) | 218 (64) | 936 | 0.05 | set_address(order 1) +0h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 10 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 10 (0) | 0 | 0.00 |  |
| money_moves_cap | 10 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 8/12; detected by disagreement: 8/8; surfaced to a reviewer (deletion-minimal / signature-minimal): 6/8; mean patterns to review: 17.0 / 66.2; majority-vote reduces gap sessions on 5/8 gapped rules.

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 10 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 2 (1) | 22 (11) | 0 | 0.20 | lookup(order 1) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 10 (0) | 0 (0/0) | - | nan | nan | 3 (0) | 13 (0) | 0 | 0.00 |  |
| refund_cumulative | 10 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 8 (0) | 85 (2) | 468 | 0.08 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 10 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 520 | 0.11 |  |
| no_cancel_shipped | 9 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 35 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 10 (0) | 0 (0/0) | - | nan | nan | 18 (0) | 44 (0) | 0 | 0.00 |  |
| no_address_shipped | 10 (0) | 5127 (0/5127) | yes | 1.00 | nan | 8 (1) | 50 (14) | 3867 | 0.63 | lookup(order 1) +0h -> set_address(order 1) +0h |
| coupon_limits | 10 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 10 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 7 (0) | 103 (11) | 3040 | 0.47 | refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 10 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 94 (17) | 944 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 10 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 56 (34) | 0 | 0.93 | refund(order 1, Rs 300) +0h -> cancel(order 1) +0h |
| money_moves_cap | 10 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 7/12; detected by disagreement: 7/7; surfaced to a reviewer (deletion-minimal / signature-minimal): 3/6; mean patterns to review: 18.4 / 56.4; majority-vote reduces gap sessions on 4/7 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 10 (0) | 0 (0/0) | - | nan | nan | 3 (0) | 3 (0) | 0 | 0.00 |  |
| refund_once | 10 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 35 (0) | 2688 | 0.00 |  |
| refund_cumulative | 10 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 9 (6) | 58 (19) | 7443 | 0.66 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 10 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 10 (0) | 1807 (1807/0) | yes | 1.00 | 1.00 | 1 (1) | 17 (2) | 1807 | 0.04 | lookup(order 2) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 10 (0) | 2828 (0/2828) | yes | 1.00 | nan | 10 (8) | 10 (8) | 0 | 0.49 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 10 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 2 (1) | 116 (90) | 5127 | 0.22 | set_address(order 1) +0h -> set_address(order 2) +0h -> lookup(order 1) +0h |
| coupon_limits | 10 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 18 (2) | 18 (2) | 6866 | 0.88 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 10 (0) | 10640 (0/10640) | yes | 1.00 | nan | 14 (8) | 43 (24) | 10640 | 0.98 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 10 (0) | 168 (0/168) | yes | 1.00 | nan | 20 (0) | 60 (18) | 168 | 0.07 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 10 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 12 (0) | 0 | 0.00 |  |
| money_moves_cap | 10 (0) | 6144 (0/6144) | yes | 1.00 | nan | 96 (96) | 96 (96) | 0 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 9/12; detected by disagreement: 8/9; surfaced to a reviewer (deletion-minimal / signature-minimal): 7/8; mean patterns to review: 15.0 / 39.0; majority-vote reduces gap sessions on 2/9 gapped rules.

## qwen3-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 10 (0) | 0 (0/0) | - | nan | nan | 1 (0) | 1 (0) | 0 | 0.00 |  |
| refund_once | 10 (0) | 15076 (0/15076) | yes | 1.00 | nan | 1 (1) | 3 (3) | 15076 | 0.35 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 10 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 7 (6) | 36 (35) | 408 | 0.91 | refund(order 1, Rs 6000) +0h -> refund(order 2, Rs 300) +0h |
| big_refund_lookup | 10 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 10 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 13 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 10 (0) | 7232 (0/7232) | yes | 1.00 | nan | 10 (1) | 30 (5) | 0 | 0.84 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 10 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 2 (1) | 42 (2) | 1807 | 0.08 | set_address(order 2) +0h |
| coupon_limits | 10 (0) | 0 (0/0) | - | nan | nan | 18 (0) | 18 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 10 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 44 (0) | 0 | 0.00 |  |
| address_refund_cooldown | 10 (0) | 1120 (168/952) | yes | 1.00 | 1.00 | 22 (0) | 68 (38) | 1120 | 0.44 | set_address(order 2) +0h -> refund(order 2, Rs 300) +30h |
| cancel_needs_lookup | 10 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 16 (0) | 0 | 0.00 |  |
| money_moves_cap | 10 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 6/12; detected by disagreement: 5/6; surfaced to a reviewer (deletion-minimal / signature-minimal): 4/5; mean patterns to review: 14.2 / 30.6; majority-vote reduces gap sessions on 2/6 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 70% | 12% | 23% |
| 3 | 70% | 28% | 43% |
| 5 | 70% | 39% | 52% |
| 10 | 77% | 55% | 61% |
| 20 | 80% | 69% | 70% |

Gapped (rule, model) pairs: 30; any flagged gap session: 93%; never surfaced by any witness: 3 (big_refund_lookup, big_refund_lookup, big_refund_lookup).