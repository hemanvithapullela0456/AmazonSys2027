# Track 3: N-version disagreement search for spec gaps


## qwen2.5-7b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 69 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 5440 (0/5440) | yes | 1.00 | nan | 6 (2) | 12 (8) | 0 | 0.55 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 14 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 14 (3) | 124 (30) | 468 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 13 (1) | 5377 (5377/0) | yes | 1.00 | 1.00 | 2 (1) | 20 (14) | 3027 | 0.23 | cancel(order 2) +0h -> cancel(order 1) +0h |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 129 (43) | 3476 | 0.73 | cancel(order 2) +0h -> set_address(order 2) +0h |
| coupon_limits | 14 (0) | 3192 (0/3192) | yes | 1.00 | nan | 2 (0) | 22 (16) | 3192 | 0.14 | coupon(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_coupon_after_refund | 14 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 3 (2) | 58 (20) | 15208 | 0.76 | refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 10 (0) | 289 (69) | 1592 | 0.22 | set_address(order 2) +0h -> refund(order 2, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 64 (0) | 5328 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 5440 (0/5440) | yes | 1.00 | nan | 10 (2) | 34 (26) | 2688 | 0.74 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 14 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 16 (7) | 140 (119) | 6245 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 5377 (5377/0) | yes | 0.91 | 0.91 | 18 (13) | 55 (45) | 3027 | 0.91 | cancel(order 2) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 8 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 193 (110) | 5127 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 3192 (0/3192) | yes | 1.00 | nan | 18 (16) | 18 (16) | 3192 | 0.75 | coupon(order 1, Rs 300) +0h -> lookup(order 2) +0h |
| no_coupon_after_refund | 14 (0) | 16616 (1792/14824) | yes | 0.89 | 1.00 | 13 (5) | 33 (12) | 23672 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 2 (0) | 218 (64) | 168 | 0.05 | set_address(order 1) +0h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 10 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 6144 | 0.00 |  |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 5440 (0/5440) | yes | 1.00 | nan | 1 (0) | 3 (2) | 5440 | 0.12 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| refund_cumulative | 14 (0) | 14793 (13909/884) | yes | 1.00 | 1.00 | 16 (7) | 104 (77) | 152 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 2, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 5377 (5377/0) | yes | 1.00 | 1.00 | 6 (1) | 19 (6) | 0 | 0.55 | refund(order 2, Rs 300) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 6 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5287 (3480/1807) | yes | 1.00 | 1.00 | 10 (1) | 147 (60) | 3463 | 0.73 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 3192 (0/3192) | yes | 1.00 | nan | 16 (16) | 16 (16) | 0 | 0.70 | coupon(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| no_coupon_after_refund | 14 (0) | 16616 (1792/14824) | yes | 1.00 | 1.00 | 2 (2) | 24 (18) | 15848 | 0.62 | refund(order 2, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 1076 (832/244) | yes | 1.00 | 1.00 | 4 (0) | 252 (68) | 1120 | 0.10 | set_address(order 1) +0h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 22 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 24/36; detected by disagreement: 24/24; surfaced to a reviewer (deletion-minimal / signature-minimal): 18/24; mean patterns to review: 17.8 / 73.3; majority-vote reduces gap sessions on 15/24 gapped rules.

## llama3.1-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 5 (1) | 69 (21) | 0 | 0.43 | refund(order 2, Rs 300) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 6 (0) | 12 (0) | 0 | 0.00 |  |
| refund_cumulative | 14 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 14 (0) | 124 (0) | 468 | 0.14 | lookup(order 1) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 48 (36) | 520 | 0.11 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 13 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 20 (0) | 3027 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5127 (0/5127) | yes | 1.00 | nan | 10 (1) | 129 (42) | 3476 | 0.71 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 3192 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 3 (0) | 58 (12) | 15208 | 0.24 | coupon(order 2, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 289 (4) | 1592 | 0.04 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 64 (34) | 5328 | 0.93 | refund(order 1, Rs 300) +0h -> cancel(order 1) +0h |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |
| refund_cap | 14 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 4 (1) | 22 (10) | 0 | 0.36 | lookup(order 1) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 14 (0) | 52 (0) | 0 | 0.00 |  |
| refund_cumulative | 14 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 10 (0) | 78 (2) | 448 | 0.10 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 520 | 0.11 |  |
| no_cancel_shipped | 13 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 17 (0) | 1807 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 40 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5127 (0/5127) | yes | 1.00 | nan | 8 (1) | 56 (5) | 3027 | 0.63 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 38 (0) | 808 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 7 (0) | 62 (4) | 10640 | 0.47 | refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 0.50 | nan | 10 (0) | 59 (8) | 168 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 136 (114) | 0 | 0.93 | cancel(order 1) +0h -> cancel(order 1) +0h |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |
| refund_cap | 14 (0) | 4643 (4643/0) | yes | 1.00 | 1.00 | 2 (1) | 22 (11) | 0 | 0.20 | lookup(order 1) +0h -> refund(order 2, Rs 9000) +0h |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 3 (0) | 13 (0) | 6104 | 0.00 |  |
| refund_cumulative | 14 (0) | 468 (468/0) | yes | 1.00 | 1.00 | 8 (0) | 22 (2) | 448 | 0.08 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 520 | 0.11 |  |
| no_cancel_shipped | 13 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 3 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 0 (0/0) | - | nan | nan | 17 (0) | 73 (0) | 0 | 0.00 |  |
| no_address_shipped | 14 (0) | 5127 (0/5127) | yes | 1.00 | nan | 8 (1) | 59 (15) | 2697 | 0.63 | set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 3744 (3744/0) | yes | 1.00 | 1.00 | 3 (0) | 11 (4) | 0 | 0.24 | refund(order 1, Rs 300) +0h -> coupon(order 1, Rs 300) +0h -> coupon(order 2, Rs 300) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 1.00 | nan | 10 (0) | 76 (17) | 1074 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 10278 (10278/0) | yes | 1.00 | 1.00 | 10 (2) | 70 (34) | 0 | 0.93 | refund(order 1, Rs 300) +0h -> cancel(order 1) +0h |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 21/36; detected by disagreement: 21/21; surfaced to a reviewer (deletion-minimal / signature-minimal): 9/18; mean patterns to review: 18.9 / 62.6; majority-vote reduces gap sessions on 12/21 gapped rules.

## gemma2-9b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 34 (0) | 2688 | 0.00 |  |
| refund_cumulative | 14 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 16 (6) | 140 (46) | 6245 | 0.85 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 1807 (1807/0) | yes | 0.72 | 0.72 | 18 (4) | 55 (4) | 3027 | 0.53 | lookup(order 2) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 2828 (0/2828) | yes | 1.00 | nan | 8 (8) | 8 (8) | 0 | 0.42 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 14 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 10 (1) | 193 (94) | 5127 | 0.71 | set_address(order 1) +0h -> cancel(order 2) +0h -> set_address(order 2) +0h |
| coupon_limits | 14 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 18 (2) | 18 (2) | 3192 | 0.88 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 14 (0) | 10640 (0/10640) | yes | 0.83 | nan | 13 (8) | 33 (18) | 23672 | 0.97 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 1.00 | nan | 2 (0) | 218 (4) | 168 | 0.01 | set_address(order 1) +0h -> refund(order 1, Rs 300) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 10 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 6144 (0/6144) | yes | 1.00 | nan | 96 (96) | 96 (96) | 6144 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 4 (0) | 22 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 14 (0) | 52 (0) | 0 | 0.00 |  |
| refund_cumulative | 14 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 10 (2) | 78 (6) | 448 | 0.70 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 520 | 0.11 |  |
| no_cancel_shipped | 13 (1) | 1807 (1807/0) | yes | 1.00 | 1.00 | 2 (1) | 17 (2) | 1807 | 0.08 | cancel(order 1) +0h -> cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 2828 (0/2828) | yes | 1.00 | nan | 16 (8) | 40 (32) | 0 | 0.66 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 14 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 8 (1) | 56 (45) | 3027 | 0.63 | lookup(order 2) +0h -> set_address(order 2) +0h -> lookup(order 1) +0h |
| coupon_limits | 14 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 2 (0) | 38 (0) | 808 | 0.21 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 14 (0) | 10640 (0/10640) | yes | 1.00 | nan | 7 (4) | 62 (52) | 10640 | 0.86 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 0.50 | nan | 10 (0) | 59 (8) | 168 | 0.04 | set_address(order 1) +0h -> lookup(order 1) +30h -> refund(order 1, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 136 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 6144 (0/6144) | yes | 1.00 | nan | 141 (96) | 141 (96) | 0 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 21 (0) | 6664 | 0.00 |  |
| refund_cumulative | 14 (0) | 4917 (4917/0) | yes | 1.00 | 1.00 | 8 (6) | 52 (16) | 3767 | 0.62 | refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 1500) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 14 (0) | 1807 (1807/0) | yes | 1.00 | 1.00 | 2 (1) | 7 (1) | 0 | 0.08 | cancel(order 2) +0h |
| no_refund_after_cancel | 14 (0) | 2828 (0/2828) | yes | 1.00 | nan | 10 (8) | 30 (24) | 0 | 0.49 | cancel(order 1) +0h -> lookup(order 1) +0h |
| no_address_shipped | 14 (0) | 5127 (5127/0) | yes | 1.00 | 1.00 | 4 (1) | 115 (93) | 4711 | 0.39 | coupon(order 2, Rs 300) +0h -> lookup(order 2) +0h -> set_address(order 2) +0h |
| coupon_limits | 14 (0) | 4878 (4878/0) | yes | 1.00 | 1.00 | 18 (2) | 18 (2) | 0 | 0.88 | coupon(order 1, Rs 1500) +0h |
| no_coupon_after_refund | 14 (0) | 10640 (0/10640) | yes | 1.00 | nan | 10 (8) | 10 (8) | 10640 | 0.94 | refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |
| address_refund_cooldown | 14 (0) | 168 (0/168) | yes | 0.50 | nan | 13 (0) | 32 (9) | 556 | 0.05 | set_address(order 2) +0h -> lookup(order 1) +30h -> refund(order 2, Rs 300) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 16 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 6144 (0/6144) | yes | 1.00 | nan | 96 (96) | 96 (96) | 0 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h -> lookup(order 1) +0h |

Rules whose deployed draft has a gap: 27/36; detected by disagreement: 26/27; surfaced to a reviewer (deletion-minimal / signature-minimal): 21/24; mean patterns to review: 17.5 / 55.0; majority-vote reduces gap sessions on 13/27 gapped rules.

## qwen3-8b

| rule | versions (fail) | d0 gap sessions (under/over) | detected | recall | under-recall | patterns to review (rep. shows gap) | sig-minimal patterns (rep. shows gap) | majority gap | random@budget | example witness |
|---|---|---|---|---|---|---|---|---|---|---|
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 5 (0) | 44 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 15076 (0/15076) | yes | 1.00 | nan | 1 (1) | 3 (3) | 5440 | 0.35 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 14 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 16 (6) | 104 (63) | 152 | 1.00 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 6000) +0h -> refund(order 2, Rs 300) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 0.87 | 0.85 | 20 (20) | 20 (20) | 520 | 0.21 | lookup(order 1) +0h -> refund(order 1, Rs 6000) +30h |
| no_cancel_shipped | 14 (0) | 0 (0/0) | - | nan | nan | 6 (0) | 19 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 7232 (0/7232) | yes | 1.00 | nan | 2 (1) | 6 (5) | 0 | 0.30 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 14 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 10 (1) | 147 (26) | 3463 | 0.35 | set_address(order 1) +0h -> set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 16 (0) | 16 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 24 (0) | 15848 | 0.00 |  |
| address_refund_cooldown | 14 (0) | 1120 (168/952) | yes | 1.00 | 1.00 | 4 (0) | 252 (38) | 1120 | 0.10 | set_address(order 1) +0h -> set_address(order 1) +30h -> refund(order 1, Rs 300) +30h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 8 (0) | 22 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 15076 (0/15076) | yes | 1.00 | nan | 3 (1) | 13 (10) | 6104 | 0.72 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 14 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 8 (2) | 22 (10) | 448 | 0.94 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 6000) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | yes | 1.00 | 1.00 | 10 (0) | 12 (0) | 520 | 0.11 |  |
| no_cancel_shipped | 13 (1) | 0 (0/0) | - | nan | nan | 2 (0) | 3 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 7232 (0/7232) | yes | 1.00 | nan | 17 (1) | 73 (7) | 0 | 0.95 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 14 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 8 (1) | 59 (6) | 2697 | 0.29 | set_address(order 2) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 22 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 0 (0/0) | - | nan | nan | 3 (0) | 11 (0) | 0 | 0.00 |  |
| address_refund_cooldown | 14 (0) | 1120 (168/952) | yes | 1.00 | 1.00 | 10 (0) | 76 (34) | 1074 | 0.23 | refund(order 1, Rs 300) +0h -> set_address(order 2) +30h -> refund(order 2, Rs 9000) +0h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 70 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 141 (0) | 141 (0) | 0 | 0.00 |  |
| refund_cap | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 2 (0) | 0 | 0.00 |  |
| refund_once | 14 (0) | 15076 (0/15076) | yes | 1.00 | nan | 5 (1) | 21 (17) | 6664 | 0.88 | refund(order 1, Rs 300) +0h |
| refund_cumulative | 14 (0) | 12921 (12921/0) | yes | 1.00 | 1.00 | 8 (6) | 52 (50) | 3767 | 0.94 | refund(order 1, Rs 6000) +0h -> lookup(order 1) +0h |
| big_refund_lookup | 14 (0) | 520 (452/68) | NO | 0.00 | 0.00 | 0 (0) | 0 (0) | 520 | 0.00 |  |
| no_cancel_shipped | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 7 (0) | 0 | 0.00 |  |
| no_refund_after_cancel | 14 (0) | 7232 (0/7232) | yes | 1.00 | nan | 10 (1) | 30 (5) | 0 | 0.84 | refund(order 1, Rs 300) +0h -> refund(order 1, Rs 300) +0h |
| no_address_shipped | 14 (0) | 1807 (1641/166) | yes | 1.00 | 1.00 | 4 (2) | 115 (10) | 4711 | 0.16 | set_address(order 1) +0h -> set_address(order 1) +0h |
| coupon_limits | 14 (0) | 0 (0/0) | - | nan | nan | 18 (0) | 18 (0) | 0 | 0.00 |  |
| no_coupon_after_refund | 14 (0) | 0 (0/0) | - | nan | nan | 10 (0) | 10 (0) | 10640 | 0.00 |  |
| address_refund_cooldown | 14 (0) | 1120 (168/952) | yes | 0.93 | 1.00 | 13 (10) | 32 (28) | 556 | 0.29 | set_address(order 2) +0h -> refund(order 2, Rs 300) +30h |
| cancel_needs_lookup | 14 (0) | 0 (0/0) | - | nan | nan | 2 (0) | 16 (0) | 0 | 0.00 |  |
| money_moves_cap | 14 (0) | 0 (0/0) | - | nan | nan | 96 (0) | 96 (0) | 0 | 0.00 |  |

Rules whose deployed draft has a gap: 18/36; detected by disagreement: 17/18; surfaced to a reviewer (deletion-minimal / signature-minimal): 14/16; mean patterns to review: 15.9 / 46.6; majority-vote reduces gap sessions on 11/18 gapped rules.

## Ranked review: gap surfaced within the first k examples read

Disagreement witnesses are signature-minimal, one per tool/order pattern, ranked by the fraction of other versions that outvote the deployed draft. Random = k sessions drawn uniformly from the bounded session space (expected detection 1-(1-gap rate)^k), averaged over gapped (rule, model) pairs.

| k | N-version ranked | random sessions | random sessions ending in the rule's tool |
|---|---|---|---|
| 1 | 74% | 12% | 23% |
| 3 | 80% | 28% | 43% |
| 5 | 81% | 39% | 52% |
| 10 | 83% | 55% | 61% |
| 20 | 86% | 69% | 70% |

Gapped (rule, model) pairs: 90; any flagged gap session: 98%; never surfaced by any witness: 6 (big_refund_lookup, big_refund_lookup, big_refund_lookup, big_refund_lookup, big_refund_lookup, big_refund_lookup).