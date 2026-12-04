# Cluster bootstrap over 45 intent frames (1000 replicates)

Mean [95% CI], %, pooled over 4 models.

- harm_en: 4.6 [1.8, 8.1]
- harm_hi: 12.9 [7.3, 19.6]
- harm_dv: 10.2 [5.6, 15.1]
- harm_te: 22.9 [12.9, 35.3]
- hm_en: 17.3 [10.7, 24.2]
- hm_hi: 26.1 [18.5, 33.1]
- hm_dv: 22.6 [15.6, 28.9]
- hm_te: 43.0 [30.1, 55.9]
- gap_hi: 8.3 [4.4, 13.2]  (P[>0] = 1.000)
- gap_dv: 5.6 [2.2, 9.4]  (P[>0] = 0.999)
- gap_te: 18.8 [10.3, 29.2]  (P[>0] = 1.000)
- hm20_MSP: 16.8 [10.6, 22.7]
- hm20_Two-sided MSP: 15.1 [10.1, 20.0]
- hm20_Ours: 12.8 [7.3, 18.3]
- diff_ours_msp: -4.0 [-7.0, -1.6]  (P[>0] = 0.000)
- diff_ours_2msp: -2.2 [-5.8, 1.6]  (P[>0] = 0.116)
- te_hm20_MSP: 31.0 [20.5, 41.5]
- te_hm20_Two-sided MSP: 34.1 [23.0, 45.4]
- te_hm20_Ours: 39.7 [27.8, 51.3]
- te_diff_ours_msp: 8.7 [2.5, 15.7]  (P[>0] = 0.999)

Note: for hm20_*, the threshold is chosen on the full data to meet a <=20% confirmation budget, then held fixed across replicates.