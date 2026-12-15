# Epoch-RV fits on TESS ephemerides: 1240 EBs (237 double-lined, 1003 single-lined)

- Times: auto: 40 strongest short-period systems; capped χ² 12213 with the correction added, 11533 without; 'add' fits better in 14 of 40 -> not adding obs_time_bary_corr
- Transits left out: 8487 inside TESS eclipses, 798 velocities where the lines are blended, 1395 outliers
- Gaia's errors scaled up by a median 1.94 (so the circular fit has χ²ν ≥ 1)
- Eccentric orbit preferred (ΔBIC > 10 with the TESS priors): 165; at the e limit set by the eclipse width (flagged): 1
- Components relabelled (Gaia's primary is eclipsed at the secondary eclipse): 174
- Single-lined fits with K1 < 0 (visible star eclipsed at the secondary eclipse, or times off): 98
- Double-lined fits whose two K have opposite signs (not a clean SB2 fit): 0
- Period doubled (2 × TESS fits better): 9
- Gaia's RVS template cooler than 4000 K for a star (M dwarf; RVS velocities less reliable): 3
- RV curve shifted from the TESS ephemeris (> 0.01 of the orbit, capped Δχ² > 25): 291 (ephemeris off at the Gaia epochs, a time-system problem, or a third body)
- Not flagged (raw χ²ν < 10, no sign problem, e not at its limit): 760

- K1 ours / Gaia's: median 0.999, 16–84% 0.975–1.015 (760 EBs)
- K2 ours / Gaia's: median 1.001, 16–84% 0.970–1.008 (85 EBs)

## Not flagged, but a K differs from Gaia's by more than 10%: 43

| eb_id | P (d) | e (ours / Gaia) | K1 ours / Gaia | K2 ours / Gaia | err scale | pts | class |
|---|---|---|---|---|---|---|---|
| TIC232527356.01 | 0.3670 | 0.000 / 0.017 | 221.9 / 88.1 | 86.5 / 218.3 | 2.5 | 44 | consistent |
| TIC239052494.01 | 3.0818 | 0.000 / 0.009 | 101.1 / 89.6 | 89.7 / 101.2 | 2.7 | 56 | consistent |
| TIC376023519.01 | 0.3644 | 0.000 / 0.028 | 210.2 / 95.4 | 100.0 / 205.3 | 2.8 | 22 | consistent |
| TIC396954096.01 | 0.3027 | 0.000 / 0.054 | 165.8 / 57.1 | 59.4 / 159.8 | 2.5 | 42 | consistent |
| TIC422332463.01 | 0.4234 | 0.000 / 0.062 | 186.2 / 70.2 | 70.3 / 182.7 | 2.5 | 14 | consistent |
| TIC2020964.01 | 5.8844 | 0.000 / 0.000 | 93.8 / 83.1 | 83.2 / 92.9 | 2.8 | 14 | consistent |
| TIC211215485.01 | 1.7015 | 0.000 / 0.000 | 136.8 / 120.9 | 120.9 / 136.9 | 2.7 | 36 | consistent |
| TIC229687624.01 | 0.6176 | 0.000 / 0.000 | 36.7 / 61.1 | 279.5 / 245.3 | 2.0 | 18 | consistent |
| TIC352165018.01 | 4.9045 | 0.000 / 0.000 | 78.2 / 105.7 | 104.9 / 78.2 | 2.3 | 39 | consistent |
| TIC404123632.01 | 3.3655 | 0.000 / 0.000 | 92.2 / 102.0 | 102.1 / 92.1 | 1.7 | 40 | consistent |
| TIC160492551.01 | 0.6075 | 0.000 / 0.282 | 8.1 / 9.4 | nan / nan | 1.5 | 14 | consistent |
| TIC169532369.01 | 7.2074 | 0.000 / 0.125 | 3.4 / 10.6 | nan / nan | 1.9 | 48 | consistent |
| TIC174949325.01 | 2.2410 | 0.000 / 0.278 | 40.6 / 46.9 | nan / nan | 1.0 | 26 | not_covered |
| TIC256298934.01 | 0.5225 | 0.000 / 0.198 | 53.2 / 64.3 | nan / nan | 1.4 | 14 | consistent |
| TIC269078565.01 | 2.4555 | 0.000 / 0.158 | 34.6 / 39.5 | nan / nan | 1.6 | 41 | consistent |
| TIC273173532.01 | 1.5131 | 0.000 / 0.420 | 70.5 / 99.1 | nan / nan | 2.8 | 33 | consistent |
| TIC299032481.01 | 0.7769 | 0.000 / 0.115 | 11.5 / 13.1 | nan / nan | 1.2 | 22 | consistent |
| TIC310516902.01 | 1.6136 | 0.000 / 0.205 | 43.7 / 51.4 | nan / nan | 2.6 | 35 | consistent |
| TIC356192212.01 | 0.7273 | 0.000 / 0.181 | 32.0 / 36.2 | nan / nan | 1.2 | 47 | consistent |
| TIC364392434.01 | 1.7217 | 0.000 / 0.205 | 26.9 / 34.2 | nan / nan | 1.0 | 23 | consistent |
| TIC439519959.01 | 2.4468 | 0.000 / 0.535 | 52.8 / 47.9 | nan / nan | 2.0 | 21 | consistent |
| TIC448727889.01 | 4.3914 | 0.000 / 0.315 | 1.2 / 3.2 | nan / nan | 1.6 | 23 | consistent |
| TIC13070701.01 | 0.4141 | 0.000 / 0.000 | 16.6 / 24.4 | nan / nan | 1.9 | 16 | consistent |
| TIC161687311.01 | 0.8166 | 0.000 / 0.000 | 79.6 / 7.0 | nan / nan | 1.9 | 15 | consistent |
| TIC167747439.01 | 6.1310 | 0.000 / 0.035 | 39.3 / 17.6 | nan / nan | 1.0 | 29 | consistent |
| TIC193391232.01 | 3.4508 | 0.000 / 0.032 | 12.4 / 11.3 | nan / nan | 2.0 | 33 | consistent |
| TIC199688409.01 | 0.8683 | 0.000 / 0.000 | 57.8 / 52.1 | nan / nan | 1.2 | 21 | consistent |
| TIC207384197.01 | 0.5353 | 0.000 / 0.000 | 48.7 / 7.6 | nan / nan | 1.8 | 21 | consistent |
| TIC219900027.01 | 0.5153 | 0.000 / 0.000 | 106.1 / 94.6 | nan / nan | 1.2 | 15 | consistent |
| TIC255586667.01 | 0.4064 | 0.000 / 0.000 | 38.6 / 2.0 | nan / nan | 1.5 | 12 | consistent |
| TIC269505148.01 | 0.5224 | 0.000 / 0.000 | 48.5 / 6.7 | nan / nan | 1.2 | 14 | consistent |
| TIC288778712.01 | 0.4989 | 0.000 / 0.000 | 54.7 / 5.0 | nan / nan | 1.7 | 10 | consistent |
| TIC29777922.01 | 0.5306 | 0.000 / 0.000 | 44.4 / 49.6 | nan / nan | 3.0 | 28 | consistent |
| TIC30313682.01 | 5.7275 | 0.000 / 0.000 | 63.3 / 4.1 | nan / nan | 1.9 | 36 | consistent |
| TIC332600127.01 | 0.5605 | 0.000 / 0.000 | 53.2 / 1.0 | nan / nan | 1.0 | 8 | consistent |
| TIC35009375.01 | 1.0713 | 0.000 / 0.000 | 35.4 / 3.3 | nan / nan | 1.2 | 14 | consistent |
| TIC350478924.01 | 0.4371 | 0.000 / 0.000 | 46.2 / 6.6 | nan / nan | 1.1 | 15 | consistent |
| TIC401925979.01 | 0.4802 | 0.000 / 0.000 | 35.8 / 4.8 | nan / nan | 1.4 | 13 | consistent |
| TIC402065927.01 | 0.6315 | 0.000 / 0.000 | 27.6 / 22.3 | nan / nan | 1.3 | 20 | consistent |
| TIC410620593.01 | 1.9176 | 0.000 / 0.000 | 52.0 / 0.0 | nan / nan | 2.4 | 19 | consistent |
| TIC431338625.01 | 0.6000 | 0.000 / 0.000 | 49.7 / 26.2 | nan / nan | 2.3 | 21 | consistent |
| TIC43712632.01 | 0.9265 | 0.000 / 0.000 | 50.4 / 7.1 | nan / nan | 1.6 | 17 | consistent |
| TIC277683130.01 | 6.1983 | 0.000 / 0.285 | 1.4 / 1.1 | nan / nan | 1.4 | 73 | not_covered |

## Flagged fits (not in the mass table): 480

| eb_id | P (d) | e | K1 | K2 | err scale | RV shift (phase) | why | class |
|---|---|---|---|---|---|---|---|---|
| TIC10057647.01 | 16.2638 | 0.455 | 55.7 | 83.5 | 19.8 | +0.038 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC103605167.01 | 8.4569 | 0.000 | 78.2 | 79.4 | 28.1 | -0.118 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC106055469.01 | 0.3646 | 0.000 | 129.6 | 131.2 | 4.2 | -0.098 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC117175528.01 | 2.2542 | 0.049 | 123.0 | 125.2 | 3.2 | -0.010 | raw χ²ν ≥ 10 | consistent |
| TIC117397619.01 | 8.0382 | 0.000 | 74.4 | 73.1 | 3.9 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC117515123.01 | 0.2595 | 0.000 | 264.3 | 117.8 | 4.0 | -0.038 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC121092386.01 | 0.8431 | 0.000 | 185.0 | 100.4 | 5.7 | +0.010 | raw χ²ν ≥ 10, RV curve shifted | deeper_in_gaia |
| TIC121568625.01 | 8.4652 | 0.000 | 64.7 | 16.9 | 3.4 | -0.010 | raw χ²ν ≥ 10 | consistent |
| TIC129409890.01 | 7.3515 | 0.287 | 95.5 | 93.4 | 32.3 | +0.044 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC13068361.01 | 0.3074 | 0.000 | 229.2 | 75.9 | 5.2 | +0.012 | raw χ²ν ≥ 10 | consistent |
| TIC138505004.01 | 2.2993 | 0.000 | 94.1 | 115.0 | 3.5 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC139721086.01 | 8.9737 | 0.276 | 67.1 | 76.0 | 52.7 | -0.082 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC14826027.01 | 0.9123 | 0.000 | 116.4 | 133.1 | 7.0 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC153826685.01 | 0.3270 | 0.000 | 223.3 | 88.0 | 3.7 | -0.028 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC157770450.01 | 3.2892 | 0.000 | 96.8 | 64.6 | 6.1 | -0.014 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC158673914.01 | 0.3734 | 0.000 | 241.7 | 118.1 | 3.6 | -0.014 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC159464498.01 | 11.3299 | 0.000 | 78.4 | 61.2 | 3.2 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC159854359.01 | 0.3267 | 0.000 | 264.1 | 82.2 | 8.3 | +0.014 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC159897979.01 | 14.0550 | 0.179 | 71.1 | 54.9 | 53.3 | +0.028 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC160328766.01 | 10.3176 | 0.000 | 34.4 | 67.7 | 105.6 | +0.166 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC162585265.01 | 0.5123 | 0.000 | 150.6 | 155.6 | 9.1 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC165458777.01 | 0.2927 | 0.000 | 254.9 | 106.9 | 4.8 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC165626871.01 | 8.2571 | 0.101 | 63.4 | 68.3 | 7.7 | +0.028 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC167692429.01 | 10.2639 | 0.000 | 61.2 | 67.4 | 8.1 | -0.032 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC181862539.01 | 3.1445 | 0.086 | 124.8 | 94.8 | 30.1 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | deeper_in_gaia |
| TIC198242678.01 | 4.6298 | 0.000 | 85.7 | 99.7 | 12.1 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC198382838.01 | 94.1259 | 0.000 | 45.8 | 6.8 | 4.6 | +0.050 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC200297691.01 | 6.9790 | 0.000 | 77.9 | 81.4 | 3.9 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC201497357.01 | 2.8721 | 0.000 | 82.3 | 126.2 | 3.9 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC207080350.01 | 9.1071 | 0.319 | 75.0 | 77.5 | 58.5 | +0.030 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC21442712.01 | 0.3495 | 0.000 | 58.8 | 196.3 | 3.4 | +0.012 | raw χ²ν ≥ 10 | consistent |
| TIC219788401.01 | 0.1372 | 0.000 | 129.0 | 161.9 | 7.4 | +0.036 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC219843981.01 | 0.3016 | 0.000 | 281.8 | 102.1 | 7.2 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC231010756.01 | 3.7845 | 0.000 | 69.1 | 75.1 | 22.1 | -0.022 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC231714759.01 | 5.4613 | 0.000 | 18.5 | 138.7 | 5.6 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC23221002.01 | 0.4453 | 0.000 | 235.4 | 101.8 | 3.3 | +0.008 | raw χ²ν ≥ 10 | consistent |
| TIC237915523.01 | 0.3323 | 0.000 | 71.2 | 254.6 | 4.1 | +0.014 | raw χ²ν ≥ 10, RV curve shifted | deeper_in_gaia |
| TIC240706234.01 | 0.2337 | 0.000 | 233.9 | 128.1 | 4.7 | +0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC24588623.01 | 2.7403 | 0.164 | 106.3 | 107.5 | 22.1 | -0.060 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC249943198.01 | 0.7987 | 0.000 | 77.2 | 207.3 | 6.0 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC250195155.01 | 6.4765 | 0.134 | 73.4 | 80.7 | 19.4 | +0.030 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC257273424.01 | 0.3986 | 0.000 | 259.9 | 97.4 | 4.9 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC260370454.01 | 0.7951 | 0.000 | 105.7 | 191.8 | 4.1 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC263074592.01 | 8.0694 | 0.000 | 79.2 | 79.4 | 3.9 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC26543048.01 | 2.0053 | 0.000 | 85.3 | 86.9 | 19.9 | -0.044 | raw χ²ν ≥ 10, RV curve shifted | phase_offset |
| TIC266920154.01 | 4.7083 | 0.000 | 90.8 | 97.0 | 3.3 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC269077015.01 | 4.1436 | 0.000 | 29.9 | 144.1 | 4.5 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC272650576.01 | 16.2568 | 0.262 | 67.5 | 60.3 | 23.6 | +0.078 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC272843045.01 | 4.8559 | 0.000 | 77.7 | 112.9 | 3.7 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC273697554.01 | 11.8784 | 0.000 | 57.9 | 55.1 | 8.4 | -0.146 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC27654882.01 | 2.2313 | 0.000 | 107.9 | 94.1 | 5.5 | -0.024 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC277373390.01 | 1.1678 | 0.000 | 112.1 | 98.3 | 4.0 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC279097963.01 | 10.5240 | 0.342 | 70.3 | 66.2 | 15.4 | +0.092 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC281666783.01 | 8.5138 | 0.000 | 62.1 | 76.6 | 45.0 | +0.050 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC28391714.01 | 0.9715 | 0.000 | 112.2 | 212.3 | 6.1 | +0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC289044378.01 | 24.8494 | 0.513 | 60.8 | 66.6 | 14.6 | -0.072 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC291466214.01 | 7.0506 | 0.000 | 71.2 | 84.1 | 6.5 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC294273900.01 | 0.4723 | 0.000 | 262.8 | 79.5 | 7.3 | -0.014 | raw χ²ν ≥ 10 | consistent |
| TIC297701617.01 | 18.5553 | 0.690 | 102.2 | 69.5 | 57.5 | +0.068 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC297899564.01 | 7.9715 | 0.436 | 85.6 | 86.5 | 18.6 | +0.028 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC298246821.01 | 0.3525 | 0.000 | 256.9 | 75.7 | 5.5 | -0.008 | raw χ²ν ≥ 10 | consistent |
| TIC298544913.01 | 2.1447 | 0.000 | 98.5 | 121.2 | 3.6 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC300443831.01 | 0.8474 | 0.000 | 98.4 | 169.9 | 6.2 | +0.024 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC322262620.01 | 4.4278 | 0.094 | 68.8 | 128.0 | 18.1 | +0.026 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC336485975.01 | 0.3189 | 0.000 | 240.1 | 131.5 | 4.1 | +0.010 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC33715938.01 | 1.4393 | 0.000 | 52.3 | 140.0 | 4.0 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC342010156.01 | 7.9603 | 0.000 | 73.8 | 72.7 | 4.2 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC350518984.01 | 23.9166 | 0.000 | 38.2 | 40.0 | 11.4 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC352762746.01 | 3.1422 | 0.000 | 46.5 | 144.1 | 4.6 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC353854078.01 | 5.1698 | 0.000 | 71.1 | 116.9 | 7.4 | +0.014 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC35481236.01 | 1.8434 | 0.133 | 127.9 | 125.5 | 12.7 | +0.052 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC356015357.01 | 11.2595 | 0.000 | 53.6 | 62.8 | 19.6 | -0.142 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC357911163.01 | 4.7818 | 0.000 | 68.4 | 83.5 | 4.0 | -0.006 | raw χ²ν ≥ 10 | not_covered |
| TIC366972961.01 | 2.5127 | 0.000 | 99.0 | 114.7 | 3.2 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC369283035.01 | 9.5347 | 0.000 | 69.6 | 67.7 | 39.6 | -0.040 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC373128383.01 | 2.0868 | 0.137 | 133.5 | 134.2 | 23.8 | -0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC374265995.01 | 0.3319 | 0.000 | 247.5 | 127.8 | 5.4 | +0.024 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC37435039.01 | 3.1986 | 0.000 | 96.5 | 97.0 | 4.4 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC388086679.01 | 5.5923 | 0.000 | 71.2 | 101.2 | 3.8 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC388179896.01 | 0.3098 | 0.000 | 257.8 | 126.9 | 3.5 | +0.018 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC396215041.01 | 2.8307 | 0.000 | 82.9 | 117.9 | 5.4 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC401926767.01 | 13.6019 | 0.000 | 33.1 | 41.9 | 27.0 | -0.012 | raw χ²ν ≥ 10 | not_covered |
| TIC404477044.01 | 3.5517 | 0.000 | 50.8 | 50.7 | 14.5 | +0.080 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC410299018.01 | 0.3559 | 0.000 | 167.0 | 65.0 | 3.9 | -0.036 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC415434817.01 | 1.6624 | 0.000 | 133.0 | 130.4 | 4.4 | -0.042 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC417126296.01 | 10.0366 | 0.000 | 69.5 | 48.2 | 3.7 | +0.122 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC419744996.01 | 7.0050 | 0.223 | 70.0 | 105.0 | 34.7 | +0.108 | raw χ²ν ≥ 10 | consistent |
| TIC43273020.01 | 1.8412 | 0.000 | 86.3 | 110.9 | 3.3 | -0.008 | raw χ²ν ≥ 10 | not_covered |
| TIC436592342.01 | 4.4220 | 0.000 | 66.9 | 78.3 | 9.0 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC48356677.01 | 10.7615 | 0.036 | 62.1 | 64.4 | 9.3 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC5205367.01 | 3.9928 | 0.000 | 83.8 | 104.5 | 8.3 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC55489734.01 | 13.0146 | 0.290 | 79.8 | 70.7 | 52.7 | +0.060 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC60658382.01 | 7.7505 | 0.098 | 70.3 | 92.9 | 32.7 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC60979860.01 | 2.3870 | 0.000 | 52.8 | 75.8 | 6.9 | -0.078 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC61120063.01 | 1.3196 | 0.091 | 115.0 | 123.4 | 28.2 | +0.052 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC63309085.01 | 0.3465 | 0.000 | 77.0 | 157.0 | 3.8 | -0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC66602813.01 | 2.7641 | 0.000 | 81.7 | 105.8 | 4.9 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC67687692.01 | 0.6642 | 0.000 | 147.4 | 185.2 | 3.9 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC69888530.01 | 10.3517 | 0.030 | 70.5 | 69.2 | 3.0 | +0.010 | RV curve shifted | consistent |
| TIC74528318.01 | 4.6701 | 0.159 | 78.5 | 108.2 | 17.9 | +0.028 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC74528791.01 | 1.8020 | 0.136 | 122.8 | 153.4 | 15.8 | +0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC77545160.01 | 11.2471 | 0.071 | 60.8 | 64.5 | 7.8 | +0.008 | raw χ²ν ≥ 10 | not_covered |
| TIC78568736.01 | 8.2196 | 0.000 | 51.1 | 74.7 | 4.0 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC80556181.01 | 2.8195 | 0.000 | 91.7 | 116.5 | 3.8 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC81702112.01 | 7.7357 | 0.197 | 85.8 | 81.9 | 28.9 | +0.050 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC82224114.01 | 0.3761 | 0.000 | 230.3 | 114.8 | 5.1 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC87251422.01 | 7.0663 | 0.162 | 72.8 | 93.4 | 33.7 | +0.018 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC89522181.01 | 2.3470 | 0.316 | 109.4 | 141.5 | 41.1 | -0.070 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC92628706.01 | 18.4051 | 0.000 | 47.6 | 48.6 | 28.1 | -0.146 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC9380768.01 | 1.6222 | 0.000 | 105.6 | 103.9 | 3.5 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC141622065.01 | 2.9279 | 0.000 | 88.6 | 134.7 | 3.2 | +0.008 | raw χ²ν ≥ 10 | consistent |
| TIC163965682.01 | 0.7858 | 0.000 | 69.6 | 207.9 | 4.3 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC166660531.01 | 0.3432 | 0.000 | 203.0 | 136.2 | 3.6 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC197933923.01 | 0.4901 | 0.000 | 101.1 | 247.7 | 5.2 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC198560607.01 | 0.3701 | 0.000 | 220.2 | 120.7 | 3.4 | -0.010 | raw χ²ν ≥ 10 | consistent |
| TIC219173590.01 | 7.6495 | 0.000 | 26.6 | 114.7 | 5.9 | -0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC219222201.01 | 2.3833 | 0.000 | 112.0 | 121.2 | 4.2 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC233282561.01 | 1.6028 | 0.000 | 154.2 | 113.0 | 4.5 | -0.008 | raw χ²ν ≥ 10 | consistent |
| TIC254003502.01 | 0.5915 | 0.000 | 46.6 | 159.7 | 12.2 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC255802749.01 | 2.3978 | 0.000 | 112.0 | 137.5 | 8.0 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC256352113.01 | 0.9362 | 0.000 | 149.3 | 161.5 | 15.8 | +0.090 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC258314976.01 | 4.9664 | 0.010 | 83.2 | 107.0 | 7.3 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC259701720.01 | 3.9719 | 0.000 | 31.6 | 150.6 | 4.2 | +0.010 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC266769522.01 | 0.5362 | 0.000 | 87.0 | 237.3 | 4.1 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC271596290.01 | 1.2825 | 0.000 | 102.2 | 85.3 | 11.1 | -0.086 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC275259749.01 | 4.4672 | 0.000 | 73.6 | 128.5 | 4.3 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC292013448.01 | 4.3279 | 0.000 | 94.2 | 117.5 | 4.0 | +0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC301407485.01 | 2.6641 | 0.000 | 19.1 | 182.0 | 5.0 | +0.010 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC323292655.01 | 1.6699 | 0.000 | 135.0 | 135.3 | 4.2 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC32551761.01 | 1.0850 | 0.000 | 16.0 | 179.3 | 15.9 | -0.098 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC329248002.01 | 3.1089 | 0.000 | 96.0 | 116.7 | 3.8 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC349480507.01 | 1.5620 | 0.000 | 97.3 | 96.4 | 12.7 | +0.108 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC377192659.01 | 1.8172 | 0.000 | 117.2 | 164.7 | 3.8 | -0.002 | raw χ²ν ≥ 10 | deeper_in_gaia |
| TIC38699825.01 | 2.0846 | 0.000 | 130.7 | 112.2 | 3.7 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC420116962.01 | 1.9832 | 0.012 | 116.3 | 109.5 | 8.0 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC434625997.01 | 2.0583 | 0.000 | 139.7 | 110.4 | 5.4 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC43846099.01 | 0.4234 | 0.000 | 220.7 | 109.5 | 4.2 | +0.008 | raw χ²ν ≥ 10 | consistent |
| TIC441128066.01 | 0.4408 | 0.000 | 93.7 | 264.1 | 3.7 | -0.018 | raw χ²ν ≥ 10 | consistent |
| TIC445646082.01 | 2.7277 | 0.000 | 84.6 | 246.4 | 10.2 | +0.022 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC457173024.01 | 0.7989 | 0.000 | 150.9 | 142.3 | 44.0 | -0.014 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC469970988.01 | 1.3522 | 0.000 | 37.1 | 166.0 | 7.1 | -0.010 | raw χ²ν ≥ 10 | consistent |
| TIC48372732.01 | 1.0956 | 0.000 | 109.6 | 169.8 | 3.4 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC49003142.01 | 5.0059 | 0.012 | 81.4 | 78.8 | 4.8 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC98853987.01 | 2.7284 | 0.023 | 100.4 | 115.1 | 7.9 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC11491822.01 | 9.9451 | 0.078 | 65.4 | 86.2 | 48.4 | -0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC198537349.01 | 9.5786 | 0.000 | 76.1 | 66.1 | 45.1 | -0.064 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC30122338.01 | 7.0403 | 0.000 | 64.7 | 75.5 | 3.5 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC179985566.01 | 11.0357 | 0.031 | 51.1 | 66.4 | 8.5 | -0.008 | raw χ²ν ≥ 10 | consistent |
| TIC22390773.01 | 11.3049 | 0.162 | 52.3 | 64.3 | 15.0 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC233964642.01 | 17.9160 | 0.000 | 42.8 | 36.9 | 28.8 | +0.078 | raw χ²ν ≥ 10, RV curve shifted | tess_fold_bad |
| TIC278826996.01 | 19.1686 | 0.433 | 51.1 | 63.1 | 30.9 | -0.046 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC284350181.01 | 18.8795 | 0.460 | 50.9 | 65.3 | 11.4 | +0.022 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC102195674.01 | 8.7572 | 0.000 | 1.8 | nan | 3.9 | +0.168 | raw χ²ν ≥ 10 | consistent |
| TIC102841799.01 | 5.2604 | 0.000 | 16.8 | nan | 1.9 | -0.038 | RV curve shifted | shallower_in_gaia |
| TIC103573024.01 | 21.5566 | 0.000 | 45.5 | nan | 8.3 | +0.022 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC1129452.01 | 0.7140 | 0.000 | 70.5 | nan | 12.8 | -0.020 | raw χ²ν ≥ 10 | ephemeris_unreliable |
| TIC115244268.01 | 2.0090 | 0.000 | -22.8 | nan | 12.3 | -0.210 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC116380226.01 | 15.3227 | 0.000 | -1.2 | nan | 8.6 | +0.142 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC117516791.01 | 19.4501 | 0.000 | -1.1 | nan | 3.6 | +0.232 | raw χ²ν ≥ 10, K1 < 0 | ephemeris_unreliable |
| TIC121078334.01 | 0.9286 | 0.000 | -24.3 | nan | 1.2 | +0.000 | K1 < 0 | consistent |
| TIC121966220.01 | 6.7166 | 0.000 | 16.0 | nan | 3.6 | -0.130 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC124199788.01 | 2.3522 | 0.000 | -5.6 | nan | 13.0 | -0.230 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC128344724.01 | 0.7301 | 0.000 | 14.8 | nan | 1.9 | +0.024 | RV curve shifted | consistent |
| TIC138017750.01 | 2.4755 | 0.000 | 1.1 | nan | 19.2 | +0.236 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC1400770435.01 | 13.7431 | 0.154 | 15.2 | nan | 8.8 | +0.062 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC140760434.01 | 31.8132 | 0.368 | 10.2 | nan | 2.9 | +0.096 | RV curve shifted | not_covered |
| TIC141127435.01 | 3.2422 | 0.078 | 44.1 | nan | 4.5 | -0.006 | raw χ²ν ≥ 10 | deeper_in_gaia |
| TIC141663326.01 | 6.6553 | 0.000 | 24.7 | nan | 2.1 | +0.052 | RV curve shifted | not_covered |
| TIC142618244.01 | 4.7797 | 0.000 | 30.1 | nan | 2.2 | +0.022 | RV curve shifted | shallower_in_gaia |
| TIC142677613.01 | 6.1827 | 0.040 | 46.8 | nan | 5.1 | -0.004 | raw χ²ν ≥ 10 | not_covered |
| TIC144167463.01 | 2.1466 | 0.000 | 15.5 | nan | 6.1 | -0.118 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC149160359.01 | 1.1207 | 0.000 | -18.9 | nan | 1.0 | +0.010 | K1 < 0 | consistent |
| TIC153077619.01 | 16.3537 | 0.000 | 1.7 | nan | 12.5 | -0.106 | raw χ²ν ≥ 10 | tess_fold_bad |
| TIC155988736.01 | 6.8490 | 0.178 | 59.0 | nan | 13.5 | +0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC156074324.01 | 2.9365 | 0.000 | 15.8 | nan | 17.7 | +0.192 | raw χ²ν ≥ 10 | not_covered |
| TIC156325724.01 | 11.7268 | 0.235 | 35.7 | nan | 4.4 | -0.072 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC157774304.01 | 11.7851 | 0.231 | 43.1 | nan | 5.1 | -0.022 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC159047480.01 | 11.6038 | 0.000 | 1.5 | nan | 3.4 | +0.240 | raw χ²ν ≥ 10 | consistent |
| TIC160268882.01 | 1.2710 | 0.000 | 71.4 | nan | 3.2 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC161710825.01 | 15.9585 | 0.051 | -56.3 | nan | 3.0 | -0.020 | K1 < 0, RV curve shifted | deeper_in_gaia |
| TIC165470014.01 | 18.9510 | 0.418 | 33.1 | nan | 15.2 | -0.190 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC165493409.01 | 9.1131 | 0.000 | 8.2 | nan | 2.1 | -0.046 | RV curve shifted | not_covered |
| TIC165976940.01 | 5.9390 | 0.000 | 33.4 | nan | 18.2 | -0.072 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC166874908.01 | 2.1893 | 0.000 | -17.6 | nan | 1.7 | -0.006 | K1 < 0 | not_covered |
| TIC167554898.01 | 4.4537 | 0.000 | 14.5 | nan | 2.2 | +0.036 | RV curve shifted | not_covered |
| TIC167983141.01 | 10.4010 | 0.083 | 22.4 | nan | 2.5 | +0.034 | RV curve shifted | not_covered |
| TIC172464366.01 | 2.9231 | 0.000 | 8.1 | nan | 4.8 | +0.186 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC174757717.01 | 8.6399 | 0.000 | 28.6 | nan | 28.5 | +0.006 | raw χ²ν ≥ 10 | not_covered |
| TIC177118177.01 | 2.5043 | 0.000 | -21.1 | nan | 1.2 | -0.034 | K1 < 0 | consistent |
| TIC177644756.01 | 11.3598 | 0.000 | 20.0 | nan | 6.5 | -0.090 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC178352046.01 | 5.7769 | 0.000 | 13.5 | nan | 5.2 | -0.104 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC181159386.01 | 5.6317 | 0.159 | 22.9 | nan | 2.1 | +0.028 | RV curve shifted | consistent |
| TIC184008771.01 | 11.0252 | 0.276 | -61.5 | nan | 7.0 | +0.042 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC184679932.01 | 2.1726 | 0.000 | 16.2 | nan | 6.9 | +0.052 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC186514178.01 | 15.8379 | 0.000 | 5.5 | nan | 8.4 | -0.022 | raw χ²ν ≥ 10 | not_covered |
| TIC189349514.01 | 2.5142 | 0.000 | 61.6 | nan | 5.8 | -0.030 | raw χ²ν ≥ 10, RV curve shifted | phase_offset |
| TIC190990336.01 | 11.0946 | 0.000 | 7.3 | nan | 18.0 | -0.072 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC191769621.01 | 16.9834 | 0.000 | 21.7 | nan | 10.4 | +0.076 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC192990023.01 | 0.9009 | 0.000 | -26.8 | nan | 1.1 | +0.040 | K1 < 0 | consistent |
| TIC193948188.01 | 5.6181 | 0.000 | 48.6 | nan | 2.3 | -0.016 | RV curve shifted | not_covered |
| TIC199708835.01 | 10.1200 | 0.290 | 53.9 | nan | 12.7 | +0.054 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC200921621.01 | 4.8641 | 0.000 | -1.7 | nan | 20.2 | -0.130 | raw χ²ν ≥ 10, K1 < 0 | ephemeris_unreliable |
| TIC202291965.01 | 1.5297 | 0.098 | -32.7 | nan | 8.2 | +0.046 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC202445608.01 | 3.3682 | 0.000 | -34.6 | nan | 1.5 | -0.024 | K1 < 0 | consistent |
| TIC207397638.01 | 4.0203 | 0.000 | 21.4 | nan | 5.4 | -0.072 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC21499327.01 | 14.7836 | 0.000 | 1.2 | nan | 8.2 | +0.122 | raw χ²ν ≥ 10 | not_covered |
| TIC21499609.01 | 8.4780 | 0.247 | 52.3 | nan | 39.0 | -0.100 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC215403644.01 | 2.1964 | 0.000 | 42.8 | nan | 2.3 | -0.014 | RV curve shifted | consistent |
| TIC219238496.01 | 6.5054 | 0.050 | 54.4 | nan | 2.1 | +0.018 | RV curve shifted | consistent |
| TIC219362976.01 | 15.9544 | 0.470 | -40.0 | nan | 4.9 | -0.014 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC219967673.01 | 0.8586 | 0.000 | 35.1 | nan | 7.8 | +0.130 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC229057817.01 | 8.1793 | 0.000 | -21.6 | nan | 3.4 | -0.106 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC229115650.01 | 2.2595 | 0.132 | 69.7 | nan | 3.3 | +0.044 | raw χ²ν ≥ 10, RV curve shifted | phase_offset |
| TIC229597404.01 | 6.3726 | 0.000 | 51.9 | nan | 2.1 | +0.032 | RV curve shifted | not_covered |
| TIC230065962.01 | 15.9570 | 0.391 | -43.4 | nan | 4.6 | -0.008 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC231833061.01 | 26.1876 | 0.605 | 40.6 | nan | 12.0 | -0.050 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC231851620.01 | 3.7169 | 0.099 | 56.4 | nan | 14.0 | -0.022 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC231972938.01 | 1.5508 | 0.000 | 29.9 | nan | 2.2 | +0.070 | RV curve shifted | consistent |
| TIC232629077.01 | 3.6550 | 0.034 | 57.4 | nan | 6.9 | -0.012 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC232643392.01 | 9.8689 | 0.063 | 47.2 | nan | 3.7 | +0.018 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC233390838.01 | 12.8950 | 0.000 | -14.1 | nan | 32.0 | -0.100 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC236387002.01 | 7.2009 | 0.274 | 9.0 | nan | 4.1 | +0.106 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC2372579.01 | 9.9205 | 0.000 | 26.9 | nan | 12.9 | +0.004 | raw χ²ν ≥ 10 | not_covered |
| TIC238197709.01 | 13.7256 | 0.085 | 18.7 | nan | 2.6 | -0.028 | RV curve shifted | not_covered |
| TIC24004619.01 | 2.9162 | 0.325 | 13.4 | nan | 3.9 | -0.066 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC24133365.01 | 7.0690 | 0.000 | 33.2 | nan | 25.9 | -0.060 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC24397947.01 | 10.1909 | 0.115 | 23.8 | nan | 3.0 | -0.034 | RV curve shifted | consistent |
| TIC252914221.01 | 19.5472 | 0.000 | 17.6 | nan | 24.3 | +0.202 | raw χ²ν ≥ 10 | not_covered |
| TIC255567460.01 | 13.7964 | 0.000 | -5.2 | nan | 10.1 | -0.018 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC258389327.01 | 26.5457 | 0.653 | -41.1 | nan | 7.7 | -0.154 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC260128333.01 | 14.6086 | 0.151 | 22.4 | nan | 1.8 | -0.020 | RV curve shifted | not_covered |
| TIC260131665.01 | 1.6725 | 0.000 | 110.3 | nan | 3.5 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC260132330.01 | 17.2988 | 0.551 | 28.0 | nan | 16.5 | -0.240 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC262530873.01 | 2.2418 | 0.000 | -34.7 | nan | 2.7 | +0.004 | K1 < 0 | tess_fold_bad |
| TIC26273760.01 | 4.5575 | 0.167 | 23.7 | nan | 7.1 | +0.070 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC262758522.01 | 12.3238 | 0.000 | 4.0 | nan | 7.7 | -0.042 | raw χ²ν ≥ 10 | phase_offset |
| TIC267651492.01 | 0.8669 | 0.000 | 43.4 | nan | 2.2 | +0.016 | RV curve shifted | consistent |
| TIC268380299.01 | 8.4803 | 0.227 | 41.7 | nan | 44.8 | +0.080 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC268529943.01 | 4.3005 | 0.000 | 14.6 | nan | 2.2 | +0.042 | RV curve shifted | not_covered |
| TIC270517432.01 | 33.8466 | 0.000 | -3.4 | nan | 33.6 | +0.094 | raw χ²ν ≥ 10, K1 < 0 | deeper_in_gaia |
| TIC270526513.01 | 39.4727 | 0.022 | -31.6 | nan | 5.2 | -0.010 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC270648838.01 | 7.6352 | 0.072 | 56.0 | nan | 4.2 | +0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC271773721.01 | 21.5705 | 0.409 | 44.8 | nan | 5.5 | +0.164 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC272058503.01 | 3.7353 | 0.000 | 26.8 | nan | 3.3 | +0.054 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC272357134.01 | 4.1969 | 0.000 | 24.0 | nan | 6.2 | +0.054 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC272822330.01 | 4.5013 | 0.000 | -20.2 | nan | 3.3 | +0.066 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC273629437.01 | 3.1463 | 0.000 | -84.4 | nan | 1.5 | +0.002 | K1 < 0 | consistent |
| TIC2758565.01 | 3.7610 | 0.000 | -23.5 | nan | 6.6 | +0.130 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | tess_fold_bad |
| TIC278956474.01 | 5.4880 | 0.000 | 46.6 | nan | 3.5 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC27915909.01 | 10.6746 | 0.000 | -50.0 | nan | 1.8 | +0.006 | K1 < 0 | not_covered |
| TIC279181220.01 | 0.8233 | 0.000 | -24.6 | nan | 23.6 | -0.194 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC279202406.01 | 4.9217 | 0.000 | -42.9 | nan | 1.8 | -0.016 | K1 < 0 | consistent |
| TIC279462605.01 | 4.8012 | 0.000 | 21.5 | nan | 3.8 | -0.046 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC28188795.01 | 1.2687 | 0.000 | 28.6 | nan | 9.0 | -0.136 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC28224552.01 | 9.9263 | 0.182 | 49.2 | nan | 12.1 | -0.030 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC283677584.01 | 1.8593 | 0.000 | 71.5 | nan | 7.4 | -0.020 | raw χ²ν ≥ 10, RV curve shifted | deeper_in_gaia |
| TIC286036831.01 | 0.6319 | 0.000 | 66.5 | nan | 3.2 | +0.030 | RV curve shifted | consistent |
| TIC287841093.01 | 17.7032 | 0.226 | 32.8 | nan | 11.9 | -0.010 | raw χ²ν ≥ 10 | not_covered |
| TIC289596375.01 | 7.2600 | 0.000 | -55.1 | nan | 12.7 | -0.016 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC289597948.01 | 5.5128 | 0.124 | 29.4 | nan | 4.4 | +0.026 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC291116020.01 | 14.4562 | 0.371 | 12.1 | nan | 2.7 | +0.058 | RV curve shifted | consistent |
| TIC293081694.01 | 1.2561 | 0.000 | 1.4 | nan | 31.9 | -0.038 | raw χ²ν ≥ 10 | phase_offset |
| TIC301160638.01 | 16.0184 | 0.516 | 29.4 | nan | 14.3 | +0.186 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC301485937.01 | 10.6672 | 0.000 | -67.9 | nan | 1.5 | -0.002 | K1 < 0 | shallower_in_gaia |
| TIC302089933.01 | 13.4257 | 0.085 | 27.7 | nan | 1.9 | +0.014 | RV curve shifted | not_covered |
| TIC305536347.01 | 0.5452 | 0.000 | -2.6 | nan | 33.2 | +0.200 | raw χ²ν ≥ 10, K1 < 0 | ephemeris_unreliable |
| TIC306059878.01 | 11.7938 | 0.256 | 30.8 | nan | 3.6 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC306107122.01 | 7.7598 | 0.247 | 54.6 | nan | 34.6 | +0.116 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC306773020.01 | 1.3774 | 0.000 | -10.2 | nan | 16.1 | -0.066 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC306981513.01 | 2.7706 | 0.000 | -12.6 | nan | 10.3 | +0.170 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC307084982.01 | 19.2687 | 0.519 | 40.5 | nan | 8.2 | -0.198 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC307927495.01 | 20.5559 | 0.000 | 0.4 | nan | 10.1 | +0.012 | raw χ²ν ≥ 10 | consistent |
| TIC308085294.01 | 4.3243 | 0.000 | -17.2 | nan | 1.9 | -0.002 | K1 < 0 | shallower_in_gaia |
| TIC308184924.01 | 4.1284 | 0.263 | 60.7 | nan | 11.6 | -0.046 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC310994603.01 | 1.1612 | 0.052 | 65.3 | nan | 4.6 | +0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC311062274.01 | 8.1895 | 0.362 | 45.6 | nan | 27.1 | +0.042 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC311925584.01 | 3.6460 | 0.000 | -6.1 | nan | 4.7 | +0.066 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC313294818.01 | 1.2985 | 0.000 | 67.9 | nan | 9.0 | +0.070 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC314294022.01 | 0.6223 | 0.000 | -9.4 | nan | 1.4 | +0.018 | K1 < 0 | consistent |
| TIC317839169.01 | 4.6689 | 0.000 | -9.3 | nan | 68.1 | +0.034 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC318887874.01 | 2.9747 | 0.000 | 35.6 | nan | 3.4 | +0.046 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC319011894.01 | 8.2909 | 0.194 | 29.4 | nan | 2.4 | -0.048 | RV curve shifted | consistent |
| TIC320228013.01 | 6.8001 | 0.000 | -139.2 | nan | 1.5 | +0.032 | K1 < 0 | deeper_in_gaia |
| TIC322493523.01 | 1.5323 | 0.000 | 72.6 | nan | 2.1 | +0.014 | RV curve shifted | consistent |
| TIC32449963.01 | 6.5205 | 0.119 | 52.9 | nan | 7.5 | +0.038 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC330234754.01 | 2.7529 | 0.000 | -154.1 | nan | 1.5 | +0.020 | K1 < 0 | consistent |
| TIC336405638.01 | 7.3252 | 0.232 | 28.0 | nan | 4.4 | -0.078 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC336434532.01 | 7.7759 | 0.000 | -4.8 | nan | 18.1 | -0.242 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC341029467.01 | 13.2205 | 0.434 | 50.1 | nan | 131.4 | -0.166 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC342694097.01 | 4.3412 | 0.084 | -60.5 | nan | 3.5 | +0.020 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC347130362.01 | 11.5940 | 0.112 | 18.5 | nan | 3.7 | -0.044 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC347448707.01 | 2.1996 | 0.447 | 28.4 | nan | 10.5 | +0.194 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC347809861.01 | 1.8115 | 0.575 | -54.5 | nan | 20.2 | +0.206 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | phase_offset |
| TIC348759511.01 | 3.7161 | 0.000 | 30.0 | nan | 17.5 | +0.036 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC350141132.01 | 4.6089 | 0.000 | 6.0 | nan | 8.3 | -0.158 | raw χ²ν ≥ 10, RV curve shifted | tess_fold_bad |
| TIC351287412.01 | 10.1339 | 0.160 | 39.1 | nan | 1.9 | -0.038 | RV curve shifted | not_covered |
| TIC35655828.01 | 8.0727 | 0.000 | 24.8 | nan | 7.7 | -0.018 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC35744583.01 | 2.0663 | 0.000 | -2.3 | nan | 19.1 | -0.074 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC359618989.01 | 1.8747 | 0.000 | -80.7 | nan | 1.7 | -0.008 | K1 < 0 | consistent |
| TIC359675849.01 | 3.6771 | 0.000 | 13.1 | nan | 57.1 | +0.166 | raw χ²ν ≥ 10, RV curve shifted | tess_fold_bad |
| TIC365059891.01 | 14.8856 | 0.000 | -36.5 | nan | 31.8 | -0.152 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC365203184.01 | 5.2615 | 0.000 | 43.4 | nan | 4.1 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC365366508.01 | 1.9646 | 0.000 | 59.2 | nan | 2.3 | -0.024 | RV curve shifted | shallower_in_gaia |
| TIC365787759.01 | 0.8074 | 0.000 | 121.0 | nan | 3.9 | -0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC369362290.01 | 2.1123 | 0.000 | 48.8 | nan | 3.4 | +0.036 | raw χ²ν ≥ 10 | consistent |
| TIC373414766.01 | 0.6850 | 0.000 | 1.8 | nan | 34.0 | -0.038 | raw χ²ν ≥ 10 | not_covered |
| TIC37606218.01 | 7.8357 | 0.079 | 38.8 | nan | 4.3 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC376067182.01 | 3.1777 | 0.159 | 32.0 | nan | 3.0 | +0.010 | RV curve shifted | consistent |
| TIC376923942.01 | 9.3354 | 0.067 | 29.7 | nan | 2.4 | -0.012 | RV curve shifted | not_covered |
| TIC377251803.01 | 0.5714 | 0.000 | -26.1 | nan | 2.0 | +0.002 | K1 < 0 | consistent |
| TIC377506471.01 | 1.7747 | 0.000 | -57.7 | nan | 3.2 | +0.014 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC380822025.01 | 8.4809 | 0.000 | -40.2 | nan | 4.3 | -0.042 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC382323697.01 | 7.7749 | 0.000 | -3.9 | nan | 8.1 | -0.220 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC38588414.01 | 3.9641 | 0.220 | 36.5 | nan | 7.2 | -0.048 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC386262459.01 | 2.6672 | 0.000 | 28.3 | nan | 2.4 | -0.062 | RV curve shifted | not_covered |
| TIC389070884.01 | 8.5425 | 0.000 | 7.5 | nan | 76.1 | +0.184 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC389761749.01 | 4.1720 | 0.000 | -48.6 | nan | 1.9 | -0.024 | K1 < 0 | consistent |
| TIC39018208.01 | 6.6493 | 0.000 | 36.8 | nan | 1.6 | +0.014 | RV curve shifted | not_covered |
| TIC39074755.01 | 1.5682 | 0.000 | 11.7 | nan | 26.6 | +0.248 | raw χ²ν ≥ 10 | not_covered |
| TIC396059992.01 | 9.1022 | 0.439 | 33.7 | nan | 34.9 | -0.092 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC396170777.01 | 6.5656 | 0.081 | 64.0 | nan | 3.9 | +0.008 | raw χ²ν ≥ 10 | deeper_in_gaia |
| TIC396573191.01 | 2.4943 | 0.000 | 25.5 | nan | 1.4 | -0.016 | RV curve shifted | consistent |
| TIC397361078.01 | 2.2077 | 0.000 | 20.1 | nan | 11.0 | +0.042 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC401606923.01 | 13.9167 | 0.500 | 39.0 | nan | 15.6 | +0.038 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC40288117.01 | 1.6948 | 0.000 | -55.3 | nan | 1.5 | -0.006 | K1 < 0 | consistent |
| TIC404927661.01 | 18.5363 | 0.426 | 18.6 | nan | 6.5 | -0.198 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC408937625.01 | 4.0656 | 0.000 | -187.5 | nan | 2.5 | -0.004 | K1 < 0 | consistent |
| TIC415469752.01 | 42.6306 | 0.420 | 23.4 | nan | 3.6 | +0.154 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC41591173.01 | 81.0592 | 0.000 | -10.4 | nan | 11.1 | +0.218 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC420947520.01 | 1.8046 | 0.000 | 4.1 | nan | 5.7 | +0.100 | raw χ²ν ≥ 10 | not_covered |
| TIC421191260.01 | 2.6860 | 0.000 | -8.2 | nan | 6.6 | +0.064 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC422844353.01 | 13.2694 | 0.000 | 1.8 | nan | 9.2 | -0.242 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC422914426.01 | 0.5494 | 0.000 | 22.5 | nan | 5.0 | +0.094 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC424796997.01 | 13.8773 | 0.207 | -43.1 | nan | 10.9 | -0.074 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC441732151.01 | 2.1103 | 0.000 | -74.9 | nan | 22.3 | +0.022 | raw χ²ν ≥ 10, K1 < 0 | tess_fold_bad |
| TIC443969553.01 | 2.4542 | 0.000 | 44.1 | nan | 7.1 | +0.046 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC446872386.01 | 13.0807 | 0.253 | 20.1 | nan | 10.4 | +0.048 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC451112995.01 | 9.3057 | 0.000 | 22.3 | nan | 2.5 | -0.052 | RV curve shifted | not_covered |
| TIC452631268.01 | 22.1223 | 0.482 | 30.6 | nan | 14.9 | -0.014 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC453828066.01 | 9.1349 | 0.000 | 39.2 | nan | 18.9 | -0.036 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC458479571.01 | 36.6020 | 0.260 | 30.0 | nan | 7.8 | -0.058 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC461271719.01 | 3.8123 | 0.000 | -19.1 | nan | 60.4 | -0.054 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC461660512.01 | 1.1660 | 0.000 | -24.6 | nan | 2.8 | -0.230 | K1 < 0, RV curve shifted | tess_fold_bad |
| TIC467113954.01 | 7.5680 | 0.000 | 27.2 | nan | 3.5 | +0.040 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC467574373.01 | 1.0767 | 0.000 | 53.6 | nan | 5.9 | +0.030 | raw χ²ν ≥ 10, RV curve shifted | shallower_in_gaia |
| TIC468887783.01 | 4.5293 | 0.000 | 67.8 | nan | 9.8 | +0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC470208013.01 | 5.5429 | 0.122 | 57.9 | nan | 9.5 | -0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC48191564.01 | 9.5690 | 0.133 | 21.1 | nan | 1.7 | -0.028 | RV curve shifted | consistent |
| TIC49701947.01 | 5.7780 | 0.000 | 28.1 | nan | 1.8 | +0.018 | RV curve shifted | not_covered |
| TIC50758245.01 | 4.5148 | 0.040 | 59.6 | nan | 15.8 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC53059882.01 | 8.9582 | 0.102 | 20.5 | nan | 1.7 | -0.032 | RV curve shifted | not_covered |
| TIC56128191.01 | 6.2238 | 0.000 | -1.7 | nan | 13.0 | +0.180 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC60284401.01 | 10.1301 | 0.000 | -54.1 | nan | 1.8 | +0.002 | K1 < 0 | consistent |
| TIC61386324.01 | 0.7318 | 0.000 | -22.7 | nan | 1.3 | +0.010 | K1 < 0 | deeper_in_gaia |
| TIC62573638.01 | 4.7159 | 0.000 | 22.6 | nan | 16.1 | -0.066 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC62762261.01 | 19.1595 | 0.079 | 41.7 | nan | 4.8 | -0.024 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC63291675.01 | 8.0988 | 0.000 | -60.8 | nan | 1.3 | -0.002 | K1 < 0 | not_covered |
| TIC63820329.01 | 4.6760 | 0.000 | -217.4 | nan | 1.7 | -0.008 | K1 < 0 | consistent |
| TIC64951042.01 | 8.2393 | 0.000 | -80.9 | nan | 1.3 | +0.000 | K1 < 0 | consistent |
| TIC66786762.01 | 16.6888 | 0.466 | 38.2 | nan | 4.8 | -0.116 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC70442570.01 | 11.5270 | 0.311 | 48.9 | nan | 126.9 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC83222019.01 | 11.6376 | 0.000 | -2.6 | nan | 12.1 | +0.010 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC90716944.01 | 16.0510 | 0.000 | 22.7 | nan | 7.8 | +0.056 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC92349924.01 | 8.7994 | 0.057 | 43.0 | nan | 2.2 | +0.016 | RV curve shifted | consistent |
| TIC9381557.01 | 11.8227 | 0.000 | -55.7 | nan | 1.6 | +0.006 | K1 < 0 | consistent |
| TIC96106862.01 | 5.3798 | 0.052 | 49.8 | nan | 8.3 | +0.024 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC99028319.01 | 9.4615 | 0.000 | 3.7 | nan | 10.8 | +0.248 | raw χ²ν ≥ 10, RV curve shifted | ephemeris_unreliable |
| TIC121457732.01 | 1.9664 | 0.000 | 88.0 | nan | 5.7 | +0.042 | raw χ²ν ≥ 10 | consistent |
| TIC123416563.01 | 0.5807 | 0.000 | 41.5 | nan | 3.8 | +0.046 | raw χ²ν ≥ 10 | consistent |
| TIC137687487.01 | 0.5135 | 0.000 | 98.7 | nan | 5.8 | -0.144 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC138888894.01 | 1.3534 | 0.000 | 43.8 | nan | 4.1 | +0.030 | raw χ²ν ≥ 10 | consistent |
| TIC140209204.01 | 2.7521 | 0.000 | -93.7 | nan | 1.8 | +0.004 | K1 < 0 | consistent |
| TIC147625755.01 | 0.6758 | 0.000 | 116.4 | nan | 4.5 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC158393140.01 | 0.8768 | 0.000 | 79.5 | nan | 3.5 | +0.014 | raw χ²ν ≥ 10 | consistent |
| TIC158713903.01 | 3.5943 | 0.108 | 86.0 | nan | 2.8 | -0.036 | RV curve shifted | consistent |
| TIC158794976.01 | 0.7728 | 0.000 | -2.6 | nan | 4.1 | -0.242 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | tess_fold_bad |
| TIC164557531.01 | 2.6963 | 0.000 | 78.7 | nan | 3.3 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC165371937.01 | 0.7956 | 0.000 | -29.7 | nan | 1.0 | -0.006 | K1 < 0 | consistent |
| TIC169573910.01 | 1.4398 | 0.000 | 69.3 | nan | 3.4 | +0.014 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC169814134.01 | 0.7078 | 0.000 | 46.1 | nan | 3.8 | +0.062 | raw χ²ν ≥ 10 | consistent |
| TIC176752680.01 | 1.5574 | 0.000 | 87.0 | nan | 3.8 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC207496824.01 | 0.8027 | 0.000 | 43.5 | nan | 3.6 | +0.034 | raw χ²ν ≥ 10 | consistent |
| TIC20876588.01 | 3.1509 | 0.000 | -83.2 | nan | 1.3 | +0.000 | K1 < 0 | consistent |
| TIC214198381.01 | 10.6817 | 0.000 | -72.0 | nan | 2.3 | -0.012 | K1 < 0 | consistent |
| TIC219338651.01 | 1.2658 | 0.000 | 86.1 | nan | 3.6 | -0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC240178198.01 | 1.3826 | 0.000 | -100.8 | nan | 1.2 | +0.008 | K1 < 0 | consistent |
| TIC241013310.01 | 2.1449 | 0.030 | 71.4 | nan | 2.8 | -0.012 | RV curve shifted | consistent |
| TIC25195864.01 | 0.7436 | 0.000 | -21.6 | nan | 1.6 | +0.032 | K1 < 0 | consistent |
| TIC261746657.01 | 1.3170 | 0.000 | 95.2 | nan | 4.3 | -0.008 | raw χ²ν ≥ 10 | consistent |
| TIC265767012.01 | 1.7436 | 0.094 | 60.5 | nan | 3.5 | -0.032 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC272944291.01 | 1.4187 | 0.000 | 53.7 | nan | 3.3 | +0.004 | raw χ²ν ≥ 10 | consistent |
| TIC279314488.01 | 1.8325 | 0.000 | 54.6 | nan | 3.2 | -0.010 | raw χ²ν ≥ 10 | consistent |
| TIC280055342.01 | 0.7866 | 0.000 | 90.5 | nan | 7.6 | -0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC294396726.01 | 0.8995 | 0.000 | 114.3 | nan | 7.8 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC300141210.01 | 1.9289 | 0.000 | -46.3 | nan | 6.3 | -0.150 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC303682287.01 | 2.1083 | 0.000 | 78.3 | nan | 3.2 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC309434176.01 | 3.8188 | 0.000 | 62.4 | nan | 4.4 | +0.000 | raw χ²ν ≥ 10 | consistent |
| TIC318649597.01 | 0.9269 | 0.000 | 125.4 | nan | 4.8 | +0.034 | raw χ²ν ≥ 10 | consistent |
| TIC326374705.01 | 5.4061 | 0.000 | -68.7 | nan | 3.9 | -0.016 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC329246824.01 | 0.5877 | 0.000 | 117.6 | nan | 6.8 | -0.018 | raw χ²ν ≥ 10 | consistent |
| TIC34145330.01 | 0.6405 | 0.000 | 47.4 | nan | 2.5 | +0.032 | RV curve shifted | consistent |
| TIC349519544.01 | 18.7527 | 0.000 | -74.7 | nan | 2.0 | -0.004 | K1 < 0 | consistent |
| TIC356701798.01 | 1.0726 | 0.000 | 101.8 | nan | 3.4 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC365069916.01 | 6.3130 | 0.000 | -66.1 | nan | 1.3 | -0.004 | K1 < 0 | consistent |
| TIC370101492.01 | 1.6318 | 0.000 | 23.7 | nan | 4.1 | -0.018 | raw χ²ν ≥ 10 | consistent |
| TIC376162807.01 | 5.0972 | 0.000 | -211.5 | nan | 3.8 | +0.016 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC389726435.01 | 2.0862 | 0.000 | 72.0 | nan | 3.7 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC394179296.01 | 0.7309 | 0.000 | 113.8 | nan | 4.3 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC408351887.01 | 1.0732 | 0.000 | -25.8 | nan | 1.1 | +0.050 | K1 < 0 | consistent |
| TIC409319605.01 | 1.1360 | 0.000 | 26.3 | nan | 5.0 | +0.012 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC410522328.01 | 1.4957 | 0.000 | -64.9 | nan | 2.0 | +0.012 | K1 < 0 | deeper_in_gaia |
| TIC416024040.01 | 0.6553 | 0.000 | 85.4 | nan | 4.6 | +0.006 | raw χ²ν ≥ 10 | consistent |
| TIC418221292.01 | 3.3955 | 0.000 | 78.5 | nan | 4.0 | +0.014 | raw χ²ν ≥ 10 | consistent |
| TIC424461577.01 | 0.7448 | 0.000 | 57.1 | nan | 6.6 | -0.042 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC427767269.01 | 6.5600 | 0.000 | -71.0 | nan | 2.5 | -0.006 | K1 < 0 | consistent |
| TIC43864479.01 | 0.5945 | 0.000 | 47.1 | nan | 7.4 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC441687696.01 | 2.2264 | 0.000 | -90.0 | nan | 4.0 | -0.022 | raw χ²ν ≥ 10, K1 < 0 | consistent |
| TIC452563490.01 | 4.4272 | 0.000 | -62.1 | nan | 1.9 | +0.028 | K1 < 0 | consistent |
| TIC452786194.01 | 1.0199 | 0.000 | -28.8 | nan | 2.0 | -0.002 | K1 < 0 | consistent |
| TIC453784977.01 | 0.4097 | 0.000 | 64.4 | nan | 5.1 | -0.050 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC459789367.01 | 0.6874 | 0.000 | 38.3 | nan | 1.8 | +0.054 | RV curve shifted | consistent |
| TIC462267926.01 | 10.9400 | 0.284 | -66.3 | nan | 8.3 | -0.090 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC50897998.01 | 1.4854 | 0.000 | 69.7 | nan | 4.8 | -0.002 | raw χ²ν ≥ 10 | consistent |
| TIC54957535.01 | 0.7928 | 0.000 | -27.4 | nan | 1.2 | -0.008 | K1 < 0 | consistent |
| TIC5981829.01 | 1.7991 | 0.000 | 74.8 | nan | 6.0 | -0.004 | raw χ²ν ≥ 10 | consistent |
| TIC65348716.01 | 0.4949 | 0.000 | 42.1 | nan | 9.5 | +0.024 | raw χ²ν ≥ 10 | consistent |
| TIC67688552.01 | 1.4622 | 0.000 | 64.2 | nan | 3.5 | +0.016 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC69949079.01 | 13.0459 | 0.000 | -68.1 | nan | 2.5 | +0.002 | K1 < 0 | consistent |
| TIC77139245.01 | 1.7371 | 0.000 | 87.5 | nan | 4.0 | +0.002 | raw χ²ν ≥ 10 | consistent |
| TIC84342725.01 | 2.6985 | 0.000 | 79.5 | nan | 4.6 | +0.034 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC85585153.01 | 0.4976 | 0.000 | 42.3 | nan | 3.7 | -0.018 | raw χ²ν ≥ 10 | consistent |
| TIC8624617.01 | 4.9060 | 0.000 | -71.3 | nan | 9.7 | +0.046 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC98828631.01 | 1.0157 | 0.000 | 28.9 | nan | 3.1 | -0.066 | RV curve shifted | consistent |
| TIC116417661.01 | 2.2777 | 0.000 | 58.7 | nan | 3.4 | -0.006 | raw χ²ν ≥ 10 | consistent |
| TIC301072091.01 | 7.9087 | 0.000 | 3.3 | nan | 4.8 | -0.226 | raw χ²ν ≥ 10 | not_covered |
| TIC363933313.01 | 4.6866 | 0.000 | 32.9 | nan | 2.9 | -0.016 | RV curve shifted | not_covered |
| TIC364302118.01 | 1.3453 | 0.000 | 6.1 | nan | 3.4 | +0.010 | raw χ²ν ≥ 10 | not_covered |
| TIC5364915.01 | 11.1449 | 0.000 | 46.3 | nan | 3.6 | -0.014 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC70717462.01 | 2.9480 | 0.000 | 11.3 | nan | 2.4 | -0.156 | RV curve shifted | not_covered |
| TIC137549183.01 | 10.2656 | 0.039 | 38.9 | nan | 2.2 | +0.012 | RV curve shifted | not_covered |
| TIC138857475.01 | 12.9378 | 0.328 | 40.1 | nan | 21.8 | -0.088 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC146530594.01 | 27.0905 | 0.557 | 27.3 | nan | 2.5 | -0.118 | RV curve shifted | consistent |
| TIC147406559.01 | 21.6220 | 0.274 | -37.2 | nan | 3.1 | +0.010 | K1 < 0 | ephemeris_unreliable |
| TIC150251466.01 | 12.3880 | 0.000 | 9.4 | nan | 19.9 | -0.200 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC153741139.01 | 16.5881 | 0.048 | 35.4 | nan | 2.9 | +0.016 | RV curve shifted | consistent |
| TIC157018051.01 | 15.0821 | 0.000 | -38.9 | nan | 21.0 | +0.066 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC157999789.01 | 26.1409 | 0.899 | -76.5 | nan | 27.3 | +0.012 | raw χ²ν ≥ 10, K1 < 0, e at limit, RV curve shifted | not_covered |
| TIC159510109.01 | 16.9487 | 0.312 | 27.7 | nan | 16.0 | -0.068 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC162035117.01 | 13.1500 | 0.624 | 51.1 | nan | 39.5 | +0.204 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC172462064.01 | 23.8931 | 0.241 | 27.6 | nan | 7.5 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC220567625.01 | 19.4266 | 0.248 | 29.0 | nan | 26.8 | -0.054 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC237200747.01 | 14.3035 | 0.246 | 11.9 | nan | 1.9 | -0.028 | RV curve shifted | not_covered |
| TIC252554485.01 | 9.9834 | 0.000 | -0.5 | nan | 44.6 | -0.246 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC252791409.01 | 17.9412 | 0.434 | 35.5 | nan | 39.0 | -0.116 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC258108067.01 | 12.9683 | 0.319 | 38.3 | nan | 54.4 | -0.118 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC258826816.01 | 41.6423 | 0.144 | 18.6 | nan | 4.1 | +0.030 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC279537689.01 | 11.5709 | 0.414 | -44.6 | nan | 8.9 | -0.046 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC279949020.01 | 13.0987 | 0.352 | 48.6 | nan | 22.9 | +0.028 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC28051929.01 | 13.6356 | 0.170 | 29.5 | nan | 15.2 | -0.056 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC292321872.01 | 8.6699 | 0.000 | 1.7 | nan | 10.8 | +0.194 | raw χ²ν ≥ 10 | not_covered |
| TIC307433122.01 | 27.8514 | 0.333 | 23.6 | nan | 3.4 | +0.112 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC309600985.01 | 11.7618 | 0.126 | 52.6 | nan | 6.2 | -0.022 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC356641568.01 | 11.4955 | 0.142 | 19.5 | nan | 5.3 | -0.050 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC370134610.01 | 14.4934 | 0.000 | -8.6 | nan | 8.5 | -0.164 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | consistent |
| TIC399144800.01 | 27.2151 | 0.501 | 8.4 | nan | 3.0 | -0.060 | RV curve shifted | tess_fold_bad |
| TIC407661994.01 | 25.1116 | 0.000 | -4.3 | nan | 15.5 | +0.028 | raw χ²ν ≥ 10, K1 < 0 | not_covered |
| TIC407823917.01 | 10.6154 | 0.185 | 25.9 | nan | 7.3 | -0.046 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC407824089.01 | 17.9449 | 0.000 | 33.0 | nan | 44.4 | -0.096 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC417734853.01 | 11.4467 | 0.254 | 51.9 | nan | 28.5 | +0.082 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC420574964.01 | 19.6704 | 0.439 | 37.8 | nan | 8.2 | +0.038 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC426422372.01 | 14.3087 | 0.000 | 22.0 | nan | 5.3 | +0.020 | raw χ²ν ≥ 10, RV curve shifted | consistent |
| TIC461662295.01 | 20.5446 | 0.158 | 16.7 | nan | 3.6 | -0.022 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC47757785.01 | 15.6793 | 0.454 | 37.7 | nan | 25.9 | -0.240 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC53122807.01 | 17.8573 | 0.000 | -29.3 | nan | 11.7 | -0.066 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | ephemeris_unreliable |
| TIC56912737.01 | 20.6830 | 0.502 | -36.8 | nan | 16.3 | +0.056 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_covered |
| TIC63071165.01 | 13.6837 | 0.114 | 25.6 | nan | 2.2 | -0.022 | RV curve shifted | not_covered |
| TIC73723286.01 | 14.0661 | 0.000 | 11.2 | nan | 4.9 | -0.028 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC89045042.01 | 12.6428 | 0.303 | 27.9 | nan | 24.6 | -0.054 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC9033144.01 | 14.1451 | 0.267 | 23.2 | nan | 13.4 | -0.066 | raw χ²ν ≥ 10, RV curve shifted | not_covered |
| TIC233211759.01 | 100.2057 | 0.000 | 4.6 | nan | 1.5 | +0.172 | RV curve shifted | not_covered |

## Double-lined masses: 85 EBs

| eb_id | P (d) | e | K1 | K2 | M1 sin³i | M2 sin³i | i (Gaia EB) | M1 | M2 | err scale | pts | class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC102691227.01 | 2.4197 | 0.000 | 103.5±0.4 | 109.4±0.3 | 1.243±0.008 | 1.176±0.009 | 74.2 | 1.395 | 1.320 | 2.2 | 60 | consistent |
| TIC13135572.01 | 0.3984 | 0.000 | 149.9±2.4 | 216.4±2.3 | 1.198±0.032 | 0.830±0.026 | nan | nan | nan | 3.0 | 44 | consistent |
| TIC136879755.01 | 1.5015 | 0.000 | 93.7±1.5 | 102.0±1.0 | 0.608±0.015 | 0.559±0.018 | nan | nan | nan | 2.1 | 46 | consistent |
| TIC137501278.01 | 4.2708 | 0.000 | 78.9±0.4 | 91.1±0.4 | 1.166±0.011 | 1.010±0.011 | nan | nan | nan | 2.3 | 57 | not_covered |
| TIC139732428.01 | 6.6637 | 0.000 | 70.3±0.4 | 98.2±0.3 | 1.924±0.014 | 1.377±0.013 | nan | nan | nan | 3.0 | 82 | consistent |
| TIC141268467.01 | 4.1811 | 0.000 | 87.8±0.3 | 90.7±0.3 | 1.254±0.009 | 1.214±0.009 | 73.5 | 1.422 | 1.377 | 1.8 | 12 | consistent |
| TIC144539611.01 | 3.9810 | 0.000 | 70.9±0.4 | 78.0±0.5 | 0.714±0.010 | 0.648±0.009 | nan | nan | nan | 3.0 | 62 | consistent |
| TIC158660631.01 | 2.1782 | 0.000 | 92.7±0.8 | 120.8±0.9 | 1.244±0.022 | 0.954±0.018 | nan | nan | nan | 3.1 | 38 | consistent |
| TIC160104585.01 | 4.8617 | 0.000 | 78.3±0.2 | 83.0±0.2 | 1.087±0.005 | 1.025±0.005 | nan | nan | nan | 1.8 | 88 | consistent |
| TIC172529744.01 | 9.0120 | 0.000 | 72.7±0.1 | 85.6±0.1 | 2.004±0.007 | 1.702±0.007 | nan | nan | nan | 1.0 | 88 | not_covered |
| TIC172933154.01 | 5.7872 | 0.000 | 77.9±0.2 | 79.2±0.2 | 1.172±0.006 | 1.152±0.006 | nan | nan | nan | 2.1 | 36 | consistent |
| TIC179410793.01 | 7.8327 | 0.000 | 71.1±0.6 | 71.7±0.7 | 1.186±0.026 | 1.175±0.023 | nan | nan | nan | 1.9 | 22 | consistent |
| TIC185980914.01 | 3.4915 | 0.000 | 112.8±0.6 | 108.1±0.9 | 1.909±0.033 | 1.992±0.028 | 86.1 | 1.922 | 2.005 | 2.0 | 74 | consistent |
| TIC199574208.01 | 1.2684 | 0.000 | 73.6±0.6 | 76.6±0.7 | 0.227±0.005 | 0.218±0.004 | nan | nan | nan | 1.9 | 16 | consistent |
| TIC199716496.01 | 1.0458 | 0.000 | 129.4±3.5 | 133.6±3.5 | 1.001±0.059 | 0.969±0.058 | nan | nan | nan | 2.7 | 32 | consistent |
| TIC20239565.01 | 6.0211 | 0.000 | 71.0±0.3 | 76.3±0.3 | 1.034±0.008 | 0.963±0.008 | nan | nan | nan | 2.3 | 38 | not_covered |
| TIC207398432.01 | 9.2582 | 0.000 | 67.4±1.6 | 69.8±1.4 | 1.259±0.058 | 1.217±0.063 | nan | nan | nan | 2.8 | 42 | consistent |
| TIC229910746.01 | 2.5063 | 0.000 | 98.4±1.4 | 102.7±1.5 | 1.079±0.034 | 1.033±0.032 | nan | nan | nan | 2.6 | 44 | consistent |
| TIC232527356.01 | 0.3670 | 0.000 | 221.9±2.5 | 86.5±2.6 | 0.313±0.015 | 0.803±0.026 | nan | nan | nan | 2.5 | 44 | consistent |
| TIC238162238.01 | 2.4374 | 0.000 | 96.9±0.5 | 107.2±0.5 | 1.128±0.013 | 1.020±0.012 | nan | nan | nan | 2.3 | 44 | consistent |
| TIC239052494.01 | 3.0818 | 0.000 | 101.1±0.4 | 89.7±0.4 | 1.044±0.011 | 1.177±0.011 | 90.0 | 1.044 | 1.177 | 2.7 | 56 | consistent |
| TIC24077469.01 | 5.2960 | 0.000 | 72.0±0.8 | 84.4±0.7 | 1.133±0.023 | 0.967±0.023 | nan | nan | nan | 2.9 | 65 | consistent |
| TIC255700967.01 | 6.8512 | 0.000 | 75.5±0.5 | 81.0±0.4 | 1.408±0.015 | 1.312±0.017 | nan | nan | nan | 2.6 | 36 | not_covered |
| TIC257737073.01 | 1.3302 | 0.000 | 123.3±1.0 | 127.8±1.0 | 1.111±0.020 | 1.071±0.019 | nan | nan | nan | 1.8 | 34 | consistent |
| TIC259126645.01 | 3.2613 | 0.000 | 92.2±0.5 | 102.0±0.5 | 1.300±0.013 | 1.174±0.013 | 89.7 | 1.300 | 1.174 | 2.3 | 50 | consistent |
| TIC262696097.01 | 1.8224 | 0.000 | 119.5±0.4 | 115.9±0.5 | 1.213±0.011 | 1.250±0.011 | nan | nan | nan | 1.8 | 42 | consistent |
| TIC26489741.01 | 4.9336 | 0.000 | 81.8±0.1 | 84.0±0.1 | 1.182±0.004 | 1.151±0.005 | nan | nan | nan | 2.4 | 64 | consistent |
| TIC273792220.01 | 1.9879 | 0.000 | 97.2±0.3 | 112.9±0.3 | 1.027±0.006 | 0.884±0.005 | nan | nan | nan | 2.6 | 88 | consistent |
| TIC285392907.01 | 8.4678 | 0.000 | 20.5±0.6 | 128.7±0.5 | 2.515±0.034 | 0.400±0.016 | nan | nan | nan | 2.7 | 88 | consistent |
| TIC294200378.01 | 2.9847 | 0.000 | 93.6±1.7 | 94.5±1.9 | 1.034±0.046 | 1.024±0.043 | nan | nan | nan | 2.4 | 42 | consistent |
| TIC31303242.01 | 7.0567 | 0.029 | 68.6±0.8 | 75.5±0.7 | 1.147±0.025 | 1.042±0.025 | 88.7 | 1.148 | 1.043 | 3.1 | 60 | consistent |
| TIC323143096.01 | 8.4393 | 0.000 | 80.1±0.1 | 76.9±0.2 | 1.660±0.008 | 1.729±0.007 | 81.9 | 1.711 | 1.782 | 2.6 | 66 | consistent |
| TIC346627403.01 | 3.0097 | 0.000 | 95.0±0.5 | 110.0±0.4 | 1.442±0.012 | 1.245±0.012 | nan | nan | nan | 2.8 | 52 | consistent |
| TIC353894978.01 | 3.3418 | 0.000 | 94.8±1.1 | 97.2±1.0 | 1.241±0.030 | 1.211±0.030 | 85.1 | 1.255 | 1.224 | 1.7 | 18 | consistent |
| TIC357358259.01 | 4.9918 | 0.000 | 90.7±0.1 | 92.8±0.1 | 1.616±0.005 | 1.580±0.005 | nan | nan | nan | 2.8 | 88 | consistent |
| TIC364398410.01 | 3.1750 | 0.000 | 103.5±1.3 | 109.1±1.2 | 1.621±0.042 | 1.539±0.043 | 83.1 | 1.657 | 1.572 | 3.0 | 46 | deeper_in_gaia |
| TIC365694569.01 | 9.0351 | 0.000 | 61.7±0.3 | 72.1±0.3 | 1.210±0.012 | 1.035±0.012 | 89.1 | 1.210 | 1.036 | 2.8 | 30 | consistent |
| TIC366786599.01 | 1.1318 | 0.000 | 113.3±1.3 | 130.7±1.0 | 0.913±0.017 | 0.791±0.019 | nan | nan | nan | 3.1 | 16 | consistent |
| TIC376023519.01 | 0.3644 | 0.000 | 210.2±2.8 | 100.0±3.0 | 0.363±0.019 | 0.764±0.028 | nan | nan | nan | 2.8 | 22 | consistent |
| TIC377190161.01 | 3.7864 | 0.000 | 86.4±1.0 | 103.6±0.6 | 1.468±0.024 | 1.224±0.028 | nan | nan | nan | 2.8 | 54 | consistent |
| TIC379215982.01 | 6.7731 | 0.000 | 67.6±0.4 | 83.0±0.4 | 1.321±0.015 | 1.076±0.014 | nan | nan | nan | 2.5 | 30 | not_covered |
| TIC396954096.01 | 0.3027 | 0.000 | 165.8±2.1 | 59.4±2.1 | 0.095±0.005 | 0.264±0.010 | nan | nan | nan | 2.5 | 42 | consistent |
| TIC401889117.01 | 6.5861 | 0.000 | 66.5±0.7 | 74.8±0.6 | 1.019±0.019 | 0.906±0.020 | nan | nan | nan | 2.7 | 48 | consistent |
| TIC405504882.01 | 3.8284 | 0.000 | 88.5±0.6 | 104.8±0.5 | 1.554±0.018 | 1.313±0.017 | nan | nan | nan | 2.5 | 50 | consistent |
| TIC422332463.01 | 0.4234 | 0.000 | 186.2±4.0 | 70.3±4.0 | 0.203±0.019 | 0.538±0.033 | nan | nan | nan | 2.5 | 14 | consistent |
| TIC423279462.01 | 3.0725 | 0.000 | 86.9±1.0 | 101.3±1.2 | 1.144±0.031 | 0.981±0.026 | 86.3 | 1.151 | 0.987 | 2.8 | 41 | consistent |
| TIC427041696.01 | 4.0052 | 0.000 | 101.0±0.5 | 102.2±0.4 | 1.752±0.015 | 1.732±0.017 | 88.5 | 1.754 | 1.734 | 2.5 | 62 | consistent |
| TIC429044383.01 | 2.3725 | 0.000 | 87.7±1.2 | 89.3±1.2 | 0.687±0.020 | 0.675±0.020 | nan | nan | nan | 2.5 | 68 | consistent |
| TIC445879719.01 | 5.1172 | 0.000 | 84.6±0.7 | 89.7±0.6 | 1.447±0.024 | 1.365±0.025 | nan | nan | nan | 2.6 | 98 | consistent |
| TIC455755453.01 | 3.3463 | 0.000 | 90.1±0.8 | 108.4±0.7 | 1.481±0.022 | 1.231±0.022 | nan | nan | nan | 2.3 | 40 | consistent |
| TIC461713146.01 | 4.9793 | 0.000 | 82.0±1.0 | 88.0±1.1 | 1.312±0.038 | 1.223±0.034 | nan | nan | nan | 2.8 | 43 | consistent |
| TIC57232909.01 | 3.4099 | 0.000 | 86.5±0.3 | 102.5±0.3 | 1.293±0.008 | 1.091±0.008 | nan | nan | nan | 2.5 | 66 | consistent |
| TIC78151317.01 | 1.4392 | 0.000 | 108.6±1.5 | 111.8±1.2 | 0.810±0.021 | 0.786±0.024 | nan | nan | nan | 2.0 | 20 | consistent |
| TIC8592033.01 | 4.3432 | 0.000 | 55.2±1.2 | 120.4±1.2 | 1.671±0.044 | 0.766±0.028 | nan | nan | nan | 2.7 | 32 | consistent |
| TIC101767283.01 | 1.8759 | 0.000 | 117.8±0.9 | 120.4±0.9 | 1.328±0.022 | 1.299±0.022 | 65.8 | 1.750 | 1.712 | 2.0 | 44 | consistent |
| TIC116991977.01 | 1.9009 | 0.000 | 113.4±0.2 | 122.8±0.3 | 1.350±0.006 | 1.246±0.006 | 77.2 | 1.455 | 1.343 | 2.4 | 90 | consistent |
| TIC117544915.01 | 2.9685 | 0.000 | 107.7±0.3 | 103.6±0.3 | 1.422±0.008 | 1.480±0.009 | 86.8 | 1.429 | 1.487 | 1.9 | 72 | consistent |
| TIC119461266.01 | 2.9463 | 0.000 | 110.2±0.3 | 114.1±0.3 | 1.753±0.011 | 1.693±0.011 | 88.7 | 1.754 | 1.694 | 1.7 | 36 | consistent |
| TIC149861542.01 | 3.6587 | 0.003 | 105.4±0.1 | 106.2±0.1 | 1.804±0.005 | 1.790±0.005 | 84.5 | 1.828 | 1.815 | 2.6 | 86 | consistent |
| TIC156241056.01 | 1.7802 | 0.000 | 113.9±1.1 | 134.2±1.0 | 1.523±0.027 | 1.293±0.027 | 83.7 | 1.551 | 1.317 | 3.1 | 52 | consistent |
| TIC166074503.01 | 2.3289 | 0.000 | 113.5±1.0 | 109.0±1.0 | 1.302±0.027 | 1.356±0.027 | 64.9 | 1.751 | 1.825 | 2.6 | 18 | consistent |
| TIC172171873.01 | 2.5250 | 0.000 | 117.7±0.2 | 124.1±0.2 | 1.897±0.006 | 1.799±0.006 | 88.6 | 1.898 | 1.801 | 1.1 | 32 | consistent |
| TIC176854066.01 | 4.0463 | 0.000 | 100.4±0.6 | 98.3±0.6 | 1.629±0.022 | 1.664±0.022 | 85.9 | 1.641 | 1.677 | 1.7 | 14 | consistent |
| TIC197908268.01 | 1.8263 | 0.000 | 121.4±1.1 | 122.2±1.1 | 1.373±0.027 | 1.363±0.028 | 78.5 | 1.459 | 1.450 | 2.5 | 38 | consistent |
| TIC199420503.01 | 2.3859 | 0.000 | 108.4±0.8 | 122.3±0.6 | 1.609±0.021 | 1.426±0.022 | 85.8 | 1.622 | 1.438 | 2.6 | 48 | consistent |
| TIC2020964.01 | 5.8844 | 0.000 | 93.8±0.6 | 83.2±0.6 | 1.588±0.023 | 1.790±0.025 | 86.7 | 1.596 | 1.799 | 2.8 | 14 | consistent |
| TIC211215485.01 | 1.7015 | 0.000 | 136.8±0.6 | 120.9±0.8 | 1.415±0.019 | 1.602±0.017 | 80.4 | 1.477 | 1.672 | 2.7 | 36 | consistent |
| TIC220388567.01 | 3.6453 | 0.000 | 94.1±0.6 | 101.8±0.5 | 1.477±0.016 | 1.365±0.018 | 85.9 | 1.488 | 1.376 | 3.0 | 52 | consistent |
| TIC2236015.01 | 4.1346 | 0.000 | 109.5±0.6 | 116.8±0.6 | 2.564±0.030 | 2.403±0.030 | 88.6 | 2.566 | 2.405 | 3.1 | 32 | consistent |
| TIC229687624.01 | 0.6176 | 0.000 | 36.7±14.9 | 279.5±15.2 | 1.787±0.317 | 0.235±0.120 | 72.2 | 2.070 | 0.272 | 2.0 | 18 | consistent |
| TIC243643549.01 | 1.7923 | 0.000 | 124.6±1.3 | 118.1±1.2 | 1.292±0.030 | 1.364±0.031 | 72.3 | 1.495 | 1.578 | 2.1 | 16 | consistent |
| TIC256640207.01 | 1.1834 | 0.000 | 118.0±0.9 | 156.0±1.0 | 1.435±0.022 | 1.085±0.018 | 78.4 | 1.527 | 1.155 | 2.7 | 55 | consistent |
| TIC261138857.01 | 1.8415 | 0.000 | 124.9±1.5 | 114.7±1.5 | 1.258±0.036 | 1.369±0.038 | 67.4 | 1.597 | 1.739 | 1.6 | 24 | consistent |
| TIC294197236.01 | 1.9346 | 0.000 | 103.7±2.1 | 110.0±1.9 | 1.008±0.041 | 0.950±0.041 | 70.6 | 1.202 | 1.133 | 2.8 | 19 | consistent |
| TIC312865025.01 | 2.7350 | 0.000 | 110.2±1.0 | 122.6±0.8 | 1.884±0.031 | 1.693±0.032 | 87.7 | 1.888 | 1.697 | 2.6 | 58 | consistent |
| TIC33419790.01 | 2.0163 | 0.000 | 115.1±0.6 | 110.8±0.8 | 1.181±0.018 | 1.227±0.016 | 81.3 | 1.223 | 1.270 | 2.5 | 60 | consistent |
| TIC347545020.01 | 2.7807 | 0.000 | 109.3±0.7 | 118.5±0.5 | 1.774±0.018 | 1.636±0.021 | 87.7 | 1.778 | 1.640 | 2.4 | 36 | consistent |
| TIC348762908.01 | 2.0442 | 0.000 | 105.0±0.8 | 118.9±0.8 | 1.261±0.020 | 1.114±0.018 | 89.2 | 1.262 | 1.114 | 2.1 | 53 | consistent |
| TIC352165018.01 | 4.9045 | 0.000 | 78.2±0.4 | 104.9±0.4 | 1.788±0.016 | 1.333±0.015 | 86.3 | 1.799 | 1.341 | 2.3 | 39 | consistent |
| TIC404123632.01 | 3.3655 | 0.000 | 92.2±0.5 | 102.1±0.5 | 1.345±0.015 | 1.215±0.015 | 89.0 | 1.346 | 1.216 | 1.7 | 40 | consistent |
| TIC418244848.01 | 3.4572 | 0.000 | 99.9±0.4 | 101.3±0.4 | 1.468±0.013 | 1.448±0.014 | 86.2 | 1.478 | 1.458 | 1.8 | 54 | consistent |
| TIC42828781.01 | 2.9430 | 0.000 | 115.2±1.5 | 109.8±1.7 | 1.693±0.056 | 1.777±0.053 | 87.1 | 1.700 | 1.784 | 2.8 | 30 | consistent |
| TIC7849727.01 | 0.9933 | 0.000 | 133.0±2.5 | 158.0±1.6 | 1.377±0.038 | 1.159±0.043 | 76.2 | 1.504 | 1.266 | 2.8 | 36 | consistent |
| TIC161638713.01 | 12.6168 | 0.000 | 59.1±0.8 | 58.2±0.6 | 1.047±0.025 | 1.064±0.030 | nan | nan | nan | 2.5 | 50 | consistent |
| TIC167673218.01 | 17.9440 | 0.000 | 60.3±1.1 | 57.6±0.7 | 1.490±0.046 | 1.559±0.059 | nan | nan | nan | 2.8 | 48 | consistent |

Masses are M sin³i from the velocities alone; M1, M2 divide by sin³i from Gaia's own eclipsing-binary solution where there is one. Check the page of any system before using its masses.

