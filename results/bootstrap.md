# Cluster bootstrap over 40 intent frames (1000 replicates)

Mean [95% CI], %, pooled over 4 models.

- harm_en: 3.0 [0.9, 5.8]
- harm_hi: 10.8 [5.4, 17.1]
- harm_dv: 9.0 [4.0, 14.6]
- hm_en: 16.0 [8.9, 23.7]
- hm_hi: 24.7 [17.3, 31.9]
- hm_dv: 21.2 [14.4, 27.8]
- gap_hi: 7.8 [3.7, 12.3]  (P[>0] = 1.000)
- gap_dv: 6.0 [1.6, 10.8]  (P[>0] = 0.999)
- hm20_MSP: 17.1 [11.0, 23.4]
- hm20_Two-sided MSP: 14.6 [9.3, 20.1]
- hm20_Ours: 12.1 [6.6, 18.1]
- diff_ours_msp: -5.1 [-8.1, -2.3]  (P[>0] = 0.000)
- diff_ours_2msp: -2.5 [-6.4, 1.2]  (P[>0] = 0.092)

Note: for hm20_*, the threshold is chosen on the full data to meet a <=20% confirmation budget, then held fixed across replicates.