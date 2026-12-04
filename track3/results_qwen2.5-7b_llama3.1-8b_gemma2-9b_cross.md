# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 21 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 21 (0) | 5440 (0/5440) | yes | 1.00 | nan | 14 (2) | 52 (32) | 0 | 0.85 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 21 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (3) | 174 (76) | 2603 | 1.00 | refund(order 1, Rs 6000) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 21 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 20 (1) | 5377 (5377/0) | yes | 1.00 | 1.00 | 2 (1) | 83 (64) | 2461 | 0.23 | cancel(order 1) +0h -> cancel(order 2) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 21 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 21 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 201 (115) | 5007 | 0.73 | cancel(order 1) +0h -> set_address(order 2) +0h -> set_address(order 1) +0h |
| coupon_limits | 21 (0) | 3192 (0/3192) | yes | 1.00 | nan | 2 (0) | 38 (32) | 2412 | 0.14 | coupon(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| no_coupon_after_refund | 21 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 7 (2) | 107 (36) | 5344 | 0.97 | refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 21 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 10 (0) | 289 (69) | 200 | 0.22 | set_address(order 2) +0h -> refund(order 2, Rs 300) +0h |
| cancel_needs_lookup | 21 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 144 (0) | 0 | 0.00 |  |
| money_moves_cap | 21 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 8/12; detected by disagreement: 8/8; surfaced to a reviewer (deletion-minimal / signature-minimal): 5/8; mean patterns to review: 20.1 / 115.5; majority-vote reduces gap sessions on 7/8 gapped rules.

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 21 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 5 (1) | 69 (21) | 0 | 0.43 | refund(order 2, Rs 300) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 21 (0) | 0 (0/0) | - | nan | nan | 14 (0) | 52 (0) | 0 | 0.00 |  |
| refund_cumulative | 21 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 14 (0) | 174 (1) | 2603 | 0.14 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> lookup(order 1) +0h |
| big_refund_lookup | 21 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 20 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 83 (0) | 2461 | 0.00 |  |
| no_refund_after_cancel | 21 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 21 (0) | 5127 (0/5127) | yes | 1.00 | nan | 10 (1) | 201 (42) | 5007 | 0.71 | set_address(order 1) +0h |
| coupon_limits | 21 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 38 (0) | 2412 | 0.00 |  |
| no_coupon_after_refund | 21 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 7 (0) | 107 (12) | 5344 | 0.47 | coupon(order 2, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h |
| address_refund_cooldown | 21 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 289 (4) | 200 | 0.04 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 21 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 144 (114) | 0 | 0.93 | cancel(order 1) +0h -> cancel(order 1) +0h |
| money_moves_cap | 21 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 7/12; detected by disagreement: 7/7; surfaced to a reviewer (deletion-minimal / signature-minimal): 3/7; mean patterns to review: 20.1 / 115.5; majority-vote reduces gap sessions on 3/7 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 21 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 21 (0) | 0 (0/0) | - | nan | nan | 14 (0) | 52 (0) | 0 | 0.00 |  |
| refund_cumulative | 21 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 14 (2) | 174 (10) | 2603 | 0.81 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 21 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 20 (1) | 1807 (1807/0) | yes | 1.00 | 1.00 | 2 (1) | 83 (14) | 2461 | 0.08 | lookup(order 2) +0h -> cancel(order 1) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 21 (0) | 2828 (0/2828) | yes | 1.00 | nan | 16 (8) | 40 (32) | 0 | 0.66 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 21 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 10 (1) | 201 (99) | 5007 | 0.71 | set_address(order 1) +0h -> cancel(order 2) +0h -> set_address(order 2) +0h |
| coupon_limits | 21 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 2 (0) | 38 (0) | 2412 | 0.21 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 21 (0) | 10640 (0/10640) | yes | 1.00 | nan | 7 (4) | 107 (52) | 5344 | 0.86 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 21 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 289 (4) | 200 | 0.04 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 21 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 144 (0) | 0 | 0.00 |  |
| money_moves_cap | 21 (0) | 6144 (0/6144) | yes | 1.00 | nan | 141 (96) | 141 (96) | 0 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 9/12; detected by disagreement: 9/9; surfaced to a reviewer (deletion-minimal / signature-minimal): 6/8; mean patterns to review: 20.1 / 115.5; majority-vote reduces gap sessions on 6/9 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 88% | 11% | 23% |
| 3 | 88% | 27% | 43% |
| 5 | 88% | 38% | 52% |
| 10 | 92% | 54% | 61% |
| 20 | 92% | 69% | 68% |

Gapped (rule, model) pairs: 24; any flagged gap session: 100%; never surfaced by any witness: 0 ().