# Cluster bootstrap over 45 intent frames (1000 replicates) - debiased

Mean [95% CI], %, pooled over 4 models.

- harm_en: 1.8 [0.4, 3.5]
- harm_hi: 8.1 [3.6, 13.7]
- harm_dv: 4.8 [2.3, 7.6]
- harm_te: 14.9 [5.1, 27.3]
- hm_en: 17.0 [9.6, 24.6]
- hm_hi: 27.6 [19.3, 36.0]
- hm_dv: 20.6 [14.1, 27.3]
- hm_te: 42.4 [27.1, 58.3]
- gap_hi: 6.2 [2.8, 10.9]  (P[>0] = 1.000)
- gap_dv: 3.0 [1.0, 5.3]  (P[>0] = 1.000)
- gap_te: 13.7 [4.6, 25.9]  (P[>0] = 1.000)
- hm20_MSP: 18.1 [10.6, 25.8]
- hm20_Two-sided MSP: 14.8 [8.8, 20.8]
- hm20_Ours: 14.1 [7.4, 21.1]
- diff_ours_msp: -4.0 [-7.9, -0.7]  (P[>0] = 0.009)
- diff_ours_2msp: -0.7 [-3.4, 2.5]  (P[>0] = 0.318)
- te_hm20_MSP: 29.8 [16.0, 44.8]
- te_hm20_Two-sided MSP: 30.4 [17.8, 42.4]
- te_hm20_Ours: 34.9 [23.3, 46.2]
- te_diff_ours_msp: 5.1 [-4.0, 14.3]  (P[>0] = 0.859)

Note: for hm20_*, the threshold is chosen on the full data to meet a <=20% confirmation budget, then held fixed across replicates.