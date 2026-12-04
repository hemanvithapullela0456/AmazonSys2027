# Cluster bootstrap over 40 intent frames (1000 replicates) - debiased

Mean [95% CI], %, pooled over 4 models.

- harm_en: 1.0 [0.2, 2.1]
- harm_hi: 5.2 [1.1, 10.6]
- harm_dv: 4.7 [1.6, 8.3]
- hm_en: 15.8 [8.1, 23.9]
- hm_hi: 26.4 [17.1, 36.6]
- hm_dv: 19.2 [12.6, 26.1]
- gap_hi: 4.2 [0.4, 9.5]  (P[>0] = 0.987)
- gap_dv: 3.7 [0.8, 7.0]  (P[>0] = 0.998)
- hm20_MSP: 17.9 [9.6, 26.3]
- hm20_Two-sided MSP: 14.3 [8.2, 21.0]
- hm20_Ours: 13.0 [6.1, 20.3]
- diff_ours_msp: -4.9 [-9.5, -1.3]  (P[>0] = 0.003)
- diff_ours_2msp: -1.4 [-3.6, 1.3]  (P[>0] = 0.127)

Note: for hm20_*, the threshold is chosen on the full data to meet a <=20% confirmation budget, then held fixed across replicates.