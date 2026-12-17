# Joint search for outer orbits: TESS eclipse times + Gaia epoch astrometry + Gaia epoch RVs (tebc)

Step 20 (scripts/20_joint_search.py; model in src/ebatlas/joint_fit.py). The three data sets share one outer orbit; no Gaia orbit is needed to find one.

## Inputs

- Catalog EBs: 4584; with a DR4 source: 4560; off-target hosts left out: 487; ephemerides: refit where graded A/B (data/tebc/refit_graded.csv), catalog elsewhere
- With TESS light curves or eclipse times: 4073; with epoch astrometry: 4072; with epoch RVs: 4040
- Searched (at least 2 usable data sets): 3836; too few data sets: 237; failed: 0
- Settings: P2 from max(5 P1, 1 d) to 3000 d, oversampling 5; candidates at log10 FAP <= -3 and empirical FAP <= 0.05 (50 null data sets); light prior 'ms'; model 'auto'; sampler 32 walkers x 10000 steps (physical) / 5000 steps (Keplerian); tiers fitted: A B T

Epoch astrometry: one along-scan position per transit with the DR4 orbit catalog's cuts (level 'transit'); 408313 transits read, 291830 kept.
- fewer than 3 AF CCDs used by AGIS: 56348
- flagged multipeak: 28066
- fewer than 3 valid CCDs without ccd_proc_flags bits 4 or 6: 17250
- flagged blended: 13148
- fewer than 3 CCDs within 5 sigma of the transit median: 1318
- flagged blended and multipeak: 353
Error scale: k = 1 (gaiamock not installed) (4072 sources)

Data-set combinations searched: timing+astrometry+rv 2753; astrometry+rv 546; timing+astrometry 300; timing+rv 237
Eclipse times from: file joint/timings 3557; measured 34; file tertiary_vetting/timings 104; eclipse widths unknown 141

## Search

Significant joint peaks: 1296 EBs; 236 blocked by a flag; by tier (all unblocked, fitted: A B T):

| tier | meaning | EBs | with a Gaia outer orbit | P1 < 0.5 d | e at the grid edge |
|---|---|---|---|---|---|
| A | two or more data sets each significant alone (p < 0.05) | 401 | 263 | 63 | 58 |
| B | one data set: Gaia astrometry or Gaia RVs | 320 | 109 | 25 | 126 |
| T | one data set: TESS eclipse times | 339 | 10 | 187 | 137 |

Candidates (fitted tiers): 1060 EBs. 'Alone' is each data set's own false-alarm probability at the joint period (same number of trials); a candidate that no data set finds alone is one only the joint search could make. Tier-T rows are listed too, marked, though not fitted unless asked.

| eb_id | tier | P1 (d) | P2 (d) | e | data sets | log10 FAP | alone: timing / astrometry / RV | empirical FAP | flags | Gaia P2 (d) |
|---|---|---|---|---|---|---|---|---|---|---|
| TIC138971570.01 | A | 1.5018 | 1342.4 | 0.1 | timing+astrometry+rv | -39492.9 | -34621.7 / -4878.4 / 0.0 | 0.020 |  | 1360.9 |
| TIC231922417.01 | A | 0.6872 | 66.8 | 0.0 | timing+astrometry+rv | -25951.4 | -724.6 / -108.7 / -25123.1 | 0.020 |  | 66.8 |
| TIC394452884.01 | A | 0.3027 | 491.8 | 0.4 | timing+astrometry+rv | -20967.2 | -20740.6 / -214.8 / -15.5 | 0.020 |  | 488.3 |
| TIC294206429.01 | A | 1.0550 | 1167.6 | 0.3 | timing+astrometry+rv | -20742.0 | -20623.8 / -125.0 / 0.0 | 0.020 |  | 1186.9 |
| TIC120251815.01 | A | 1.5102 | 570.6 | 0.6 | timing+astrometry+rv | -18755.5 | -18752.8 / -11.1 / 0.0 | 0.020 |  | 1938.0 |
| TIC32000625.01 | A | 0.7018 | 756.8 | 0.4 | timing+rv | -15849.0 | -15846.8 / – / -3.7 | 0.020 |  | – |
| TIC198280388.01 | A | 0.4884 | 626.4 | 0.2 | timing+astrometry+rv | -15288.6 | -14366.3 / -927.6 / 0.0 | 0.020 |  | 632.0 |
| TIC333127661.01 | A | 7.8944 | 2092.1 | 0.1 | timing+astrometry+rv | -14977.5 | -262.8 / -14710.5 / -8.4 | 0.020 | beyond_gaia_baseline | 2024.1 |
| TIC154067797.01 | A | 0.2366 | 1592.7 | 0.5 | timing+astrometry+rv | -14341.6 | -14336.0 / -4.6 / -5.5 | 0.020 |  | – |
| TIC159723646.01 | A | 1.0731 | 1452.0 | 0.8 | timing+astrometry+rv | -13764.7 | -13702.3 / -69.3 / 0.0 | 0.020 | e_grid_edge | 1468.7 |
| TIC273872891.01 | A | 0.6607 | 946.0 | 0.4 | timing+astrometry+rv | -10898.9 | -10725.2 / -180.4 / 0.0 | 0.020 |  | 937.9 |
| TIC435715608.01 | A | 2.3892 | 1787.6 | 0.1 | timing+astrometry+rv | -10548.4 | -299.5 / -9072.8 / -1179.2 | 0.020 |  | 1801.4 |
| TIC141685465.01 | A | 7.8075 | 1303.5 | 0.2 | timing+astrometry+rv | -10034.6 | -5700.1 / -4333.8 / -5.0 | 0.020 |  | – |
| TIC31655792.01 | A | 0.4161 | 700.8 | 0.3 | timing+astrometry+rv | -9905.2 | -9793.0 / -118.4 / 0.0 | 0.020 |  | 3077.6 |
| TIC258351350.01 | A | 0.7729 | 383.9 | 0.3 | timing+astrometry+rv | -9734.5 | -9609.0 / -119.9 / -9.5 | 0.020 |  | 384.7 |
| TIC164557531.01 | A | 2.6963 | 1166.3 | 0.1 | timing+astrometry+rv | -8562.4 | -4786.7 / -3759.4 / -19.7 | 0.020 |  | 1176.2 |
| TIC167304040.01 | A | 5.8190 | 1213.6 | 0.8 | timing+astrometry+rv | -6644.9 | -6648.0 / -4.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC92776364.01 | A | 0.8463 | 1741.1 | 0.6 | timing+astrometry+rv | -6141.9 | -6089.4 / -57.8 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC424461577.01 | A | 0.7448 | 999.1 | 0.5 | timing+astrometry+rv | -5819.4 | -5751.3 / -74.4 / 0.0 | 0.020 |  | 1013.3 |
| TIC3815360.01 | A | 19.4612 | 350.2 | 0.2 | astrometry+rv | -5537.8 | – / -5498.9 / -41.4 | 0.020 |  | 349.1 |
| TIC316317026.01 | A | 3.5507 | 1616.1 | 0.1 | timing+astrometry+rv | -5261.1 | -0.0 / -5194.1 / -70.6 | 0.020 |  | 1657.6 |
| TIC286031430.01 | A | 0.3170 | 121.1 | 0.0 | timing+astrometry+rv | -4594.5 | 0.0 / -1277.1 / -3321.6 | 0.020 |  | 121.1 |
| TIC118826280.01 | A | 0.2465 | 465.5 | 0.1 | timing+astrometry+rv | -4572.8 | -4574.8 / -2.5 / -0.0 | 0.020 |  | 1831.9 |
| TIC229751802.01 | A | 0.5163 | 216.8 | 0.5 | timing+astrometry+rv | -4427.9 | -4294.9 / -113.5 / -22.0 | 0.020 |  | 217.0 |
| TIC247205466.01 | A | 1.1529 | 3000.0 | 0.3 | timing+astrometry+rv | -4427.0 | -149.9 / -4144.7 / -134.1 | 0.020 | beyond_gaia_baseline | 3609.8 |
| TIC279323859.01 | A | 1.0800 | 569.6 | 0.3 | timing+astrometry+rv | -4031.4 | -4031.1 / -6.4 / 0.0 | 0.020 |  | – |
| TIC76989773.01 | A | 3.5383 | 1202.9 | 0.2 | timing+astrometry+rv | -3990.1 | -629.7 / -3232.0 / -130.9 | 0.020 |  | 1195.0 |
| TIC438071843.01 | A | 5.2415 | 1351.8 | 0.1 | timing+astrometry+rv | -3980.4 | -64.2 / -3842.5 / -76.6 | 0.020 |  | 1348.2 |
| TIC141975903.01 | A | 0.2577 | 1723.5 | 0.5 | timing+astrometry+rv | -3896.8 | -3854.3 / -47.1 / 0.0 | 0.020 |  | – |
| TIC237130278.01 | A | 0.4130 | 517.2 | 0.3 | timing+astrometry+rv | -3715.9 | -3538.8 / -181.6 / 0.0 | 0.020 |  | 509.3 |
| TIC166773165.01 | A | 5.0315 | 2573.2 | 0.1 | timing+astrometry+rv | -3616.1 | -975.6 / -2475.8 / -167.5 | 0.020 | beyond_gaia_baseline | 2527.4 |
| TIC418720347.01 | A | 1.8039 | 2598.3 | 0.1 | timing+astrometry | -3522.0 | -3495.5 / -29.5 / – | 0.020 | beyond_gaia_baseline | – |
| TIC357979050.01 | A | 2.3466 | 2456.5 | 0.6 | timing+astrometry+rv | -3484.9 | -3482.3 / -8.9 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC237944385.01 | A | 4.4249 | 1313.2 | 0.8 | timing+astrometry+rv | -3469.5 | -2286.4 / -1187.4 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC260161144.01 | A | 2.2341 | 2154.7 | 0.7 | timing+astrometry+rv | -3379.9 | -3341.5 / -42.1 / -0.2 | 0.020 | beyond_gaia_baseline | 2051.3 |
| TIC115275539.01 | A | 1.7631 | 2634.2 | 0.2 | timing+astrometry+rv | -3329.4 | -2.6 / -2766.2 / -562.4 | 0.020 | beyond_gaia_baseline | 3480.1 |
| TIC219176881.01 | A | 0.4637 | 599.8 | 0.4 | timing+astrometry+rv | -3273.7 | -3239.0 / -39.8 / 0.0 | 0.020 |  | 4862.7 |
| TIC198076334.01 | A | 0.7826 | 609.3 | 0.1 | timing+astrometry+rv | -3217.4 | -3110.9 / -109.1 / -0.1 | 0.020 |  | – |
| TIC150361911.01 | A | 2.4939 | 591.6 | 0.6 | timing+astrometry+rv | -3190.5 | -3190.3 / -7.0 / 0.0 | 0.020 |  | 2437.6 |
| TIC377296926.01 | A | 0.4314 | 586.8 | 0.8 | timing+astrometry+rv | -3186.2 | -3186.1 / -6.2 / 0.0 | 0.020 | e_grid_edge | 2342.8 |
| TIC356150515.01 | A | 0.6121 | 1794.9 | 0.6 | timing+astrometry+rv | -3133.4 | -3107.4 / -30.9 / 0.0 | 0.020 |  | 2086.3 |
| TIC31796120.01 | A | 1.9942 | 2616.4 | 0.3 | timing+astrometry+rv | -3116.8 | -3081.9 / -40.8 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC263930790.01 | A | 1.1248 | 2017.6 | 0.5 | timing+astrometry+rv | -3034.6 | -2993.5 / -45.9 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC229910746.01 | A | 2.5063 | 1760.8 | 0.2 | timing+astrometry+rv | -3029.5 | -2247.8 / -785.7 / -0.0 | 0.020 |  | 1827.1 |
| TIC99254945.01 | A | 7.7078 | 2712.3 | 0.2 | astrometry+rv | -3019.7 | – / -3015.0 / -6.6 | 0.020 | longer_than_data;beyond_gaia_baseline | – |
| TIC55369219.01 | A | 1.9796 | 621.6 | 0.3 | timing+astrometry+rv | -2824.0 | -2169.6 / -658.1 / -0.0 | 0.020 |  | 621.8 |
| TIC353650675.01 | A | 1.2462 | 1222.2 | 0.4 | timing+astrometry+rv | -2762.4 | -2321.0 / -445.3 / 0.0 | 0.020 |  | 1214.9 |
| TIC278861826.01 | A | 1.0676 | 2081.5 | 0.5 | timing+astrometry+rv | -2760.6 | -2746.4 / -15.9 / -1.5 | 0.020 | beyond_gaia_baseline | – |
| TIC359676320.01 | A | 0.4976 | 1650.0 | 0.3 | timing+astrometry | -2540.6 | -2232.0 / -309.8 / – | 0.020 |  | 1699.4 |
| TIC49671442.01 | A | 4.2004 | 2114.2 | 0.2 | astrometry+rv | -2529.5 | – / -2457.4 / -73.7 | 0.020 | longer_than_data;beyond_gaia_baseline | 2084.3 |
| TIC342782002.01 | A | 1.0976 | 799.2 | 0.1 | astrometry+rv | -2524.8 | – / -2384.9 / -140.8 | 0.020 |  | 792.1 |
| TIC260502102.01 | A | 7.3154 | 1238.2 | 0.8 | timing+astrometry+rv | -2510.2 | -2482.1 / -34.4 / 0.0 | 0.020 | e_grid_edge | – |
| TIC373915220.01 | A | 6.4708 | 2408.8 | 0.3 | timing+astrometry+rv | -2415.9 | -2026.4 / -391.6 / -1.2 | 0.020 | beyond_gaia_baseline | – |
| TIC435863262.01 | A | 3.6574 | 905.0 | 0.3 | timing+astrometry+rv | -2388.4 | -2175.7 / -158.0 / -58.0 | 0.020 |  | 902.3 |
| TIC121945407.01 | A | 0.9057 | 45.5 | 0.0 | timing+astrometry+rv | -2312.9 | -12.1 / -1024.6 / -1277.5 | 0.020 |  | 45.5 |
| TIC12790306.01 | A | 1.1847 | 54.7 | 0.0 | timing+astrometry+rv | -2288.6 | -125.0 / -189.4 / -1976.4 | 0.020 |  | 54.7 |
| TIC229804573.01 | A | 1.4641 | 719.0 | 0.2 | timing+astrometry+rv | -2213.6 | -36.7 / -2087.8 / -90.2 | 0.020 |  | 723.6 |
| TIC300560295.01 | A | 20.5888 | 2243.3 | 0.1 | timing+astrometry+rv | -2212.0 | -256.9 / -1931.5 / -27.0 | 0.020 | beyond_gaia_baseline | 2071.4 |
| TIC252294709.01 | A | 7.8589 | 2457.6 | 0.2 | timing+astrometry+rv | -2203.7 | -0.7 / -2202.2 / -3.5 | 0.020 | beyond_gaia_baseline | 3524.5 |
| TIC268404844.01 | A | 3.1609 | 166.9 | 0.5 | timing+astrometry+rv | -2157.1 | -2141.8 / -18.2 / -1.0 | 0.020 |  | – |
| TIC469979014.01 | A | 1.1626 | 1925.5 | 0.3 | timing+astrometry+rv | -2148.3 | -1762.0 / -389.4 / -0.0 | 0.020 | beyond_gaia_baseline | 2074.9 |
| TIC128790976.01 | A | 3.5188 | 2524.3 | 0.2 | timing+astrometry+rv | -2146.8 | 0.0 / -2080.3 / -70.0 | 0.020 | beyond_gaia_baseline | 9824.8 |
| TIC242944454.01 | A | 0.4048 | 780.0 | 0.8 | timing+astrometry+rv | -2139.1 | -2136.5 / -3.4 / -1.8 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC427240420.01 | A | 1.3884 | 321.4 | 0.3 | timing+astrometry+rv | -1892.2 | -1371.0 / -519.8 / -3.0 | 0.020 |  | 322.7 |
| TIC150326668.01 | A | 2.9578 | 3000.0 | 0.3 | timing+astrometry+rv | -1815.1 | -7.9 / -1808.6 / -0.5 | 0.020 | beyond_gaia_baseline | 2928.0 |
| TIC24972851.01 | A | 4.0217 | 1383.5 | 0.3 | timing+astrometry+rv | -1808.6 | -102.5 / -1709.6 / 0.0 | 0.020 |  | 1357.2 |
| TIC396134795.01 | A | 2.5885 | 1408.6 | 0.2 | timing+astrometry+rv | -1799.1 | -0.0 / -1714.4 / -87.6 | 0.020 |  | 1424.8 |
| TIC365301387.01 | A | 0.2754 | 212.0 | 0.2 | timing+astrometry+rv | -1697.2 | -1585.6 / -6.7 / -106.7 | 0.020 | gaia_acceleration | 211.6 |
| TIC415345299.01 | A | 3.1863 | 912.4 | 0.1 | timing+astrometry+rv | -1681.6 | -0.0 / -1637.2 / -46.8 | 0.020 |  | 908.3 |
| TIC207496306.01 | A | 0.3293 | 113.3 | 0.0 | timing+astrometry+rv | -1660.1 | -1453.0 / -210.1 / 0.0 | 0.020 |  | 112.7 |
| TIC197886566.01 | A | 0.8722 | 3000.0 | 0.3 | timing+astrometry+rv | -1642.4 | -94.7 / -1501.8 / -46.4 | 0.020 | beyond_gaia_baseline | 2377.2 |
| TIC332488398.01 | A | 2.0836 | 1332.1 | 0.4 | timing+astrometry+rv | -1625.8 | -1492.8 / -116.1 / -19.2 | 0.020 |  | 1291.6 |
| TIC402918064.01 | A | 1.2812 | 746.2 | 0.2 | timing+astrometry+rv | -1617.6 | 0.0 / -1587.1 / -34.0 | 0.020 |  | 746.7 |
| TIC77557473.01 | A | 0.5816 | 1218.2 | 0.8 | timing+astrometry+rv | -1569.2 | -1444.1 / -126.5 / -0.1 | 0.020 | e_grid_edge | 2147.2 |
| TIC233574062.01 | A | 0.2995 | 349.7 | 0.2 | timing+astrometry+rv | -1563.0 | -1394.4 / -172.5 / 0.0 | 0.020 |  | – |
| TIC143022688.01 | A | 1.5662 | 2045.1 | 0.7 | timing+astrometry+rv | -1555.1 | -1554.1 / -5.7 / 0.0 | 0.039 | beyond_gaia_baseline | – |
| TIC33862174.01 | A | 1.4145 | 1727.7 | 0.1 | timing+astrometry+rv | -1541.8 | -1535.1 / -10.9 / -0.0 | 0.020 |  | – |
| TIC233193944.01 | A | 2.5056 | 2187.4 | 0.5 | timing+astrometry+rv | -1526.4 | -1505.8 / -18.1 / -5.7 | 0.020 | beyond_gaia_baseline | 3617.2 |
| TIC309434176.01 | A | 3.8188 | 1090.4 | 0.2 | timing+astrometry+rv | -1504.2 | -858.7 / -628.3 / -19.3 | 0.020 |  | 1081.1 |
| TIC320536498.01 | A | 0.4106 | 1082.5 | 0.5 | timing+astrometry | -1459.1 | -1440.2 / -20.6 / – | 0.020 |  | 1083.3 |
| TIC231010756.01 | A | 3.7845 | 2258.2 | 0.6 | timing+astrometry+rv | -1413.8 | -1357.0 / -61.9 / 0.0 | 0.020 | beyond_gaia_baseline | 2488.5 |
| TIC239022536.01 | A | 1.9311 | 627.2 | 0.3 | timing+astrometry+rv | -1404.5 | -1141.6 / -264.6 / -0.2 | 0.020 |  | 623.6 |
| TIC7849727.01 | A | 0.9933 | 245.2 | 0.4 | timing+astrometry+rv | -1400.7 | -1331.5 / -73.7 / 0.0 | 0.020 |  | 245.8 |
| TIC14207118.01 | A | 2.7047 | 2249.2 | 0.2 | timing+astrometry+rv | -1398.5 | -1.5 / -1400.8 / 0.0 | 0.020 | beyond_gaia_baseline | 2862.1 |
| TIC178938417.01 | A | 6.2653 | 2113.0 | 0.5 | timing+astrometry+rv | -1395.6 | 0.0 / -1370.6 / -28.7 | 0.020 | beyond_gaia_baseline | – |
| TIC384031569.01 | A | 20.8225 | 1462.5 | 0.4 | timing+astrometry+rv | -1373.3 | -894.3 / -484.0 / 0.0 | 0.020 |  | 1476.5 |
| TIC82580956.01 | A | 1.8943 | 1299.4 | 0.2 | timing+astrometry+rv | -1340.9 | -1277.4 / -68.3 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC219843981.01 | A | 0.3016 | 639.7 | 0.4 | timing+astrometry+rv | -1308.6 | -975.4 / -336.3 / 0.0 | 0.020 |  | 636.6 |
| TIC38699825.01 | A | 2.0846 | 1477.7 | 0.7 | timing+astrometry+rv | -1308.4 | -1215.1 / -97.8 / 0.0 | 0.020 |  | 1472.1 |
| TIC272609309.01 | A | 1.5592 | 478.2 | 0.2 | timing+astrometry+rv | -1307.5 | -422.8 / -888.3 / 0.0 | 0.020 |  | 479.5 |
| TIC219900027.01 | A | 0.5153 | 1137.8 | 0.7 | timing+astrometry+rv | -1307.3 | -1308.7 / -3.6 / 0.0 | 0.020 |  | 1976.9 |
| TIC237290473.01 | A | 0.8324 | 1368.7 | 0.2 | timing+astrometry | -1234.4 | -1040.4 / -195.0 / – | 0.020 |  | 1371.5 |
| TIC418292424.01 | A | 3.3638 | 1367.4 | 0.5 | timing+astrometry+rv | -1216.4 | -930.4 / -247.1 / -41.1 | 0.020 |  | 1347.7 |
| TIC220397947.01 | A | 3.5520 | 76.8 | 0.4 | timing+astrometry+rv | -1211.9 | -1000.3 / -216.0 / 0.0 | 0.020 |  | 76.5 |
| TIC298246821.01 | A | 0.3525 | 438.5 | 0.8 | timing+astrometry+rv | -1197.3 | -1123.8 / -77.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC470208013.01 | A | 5.5429 | 204.7 | 0.8 | timing+astrometry+rv | -1155.3 | -1127.4 / -33.0 / 0.0 | 0.020 | e_grid_edge | 2127.4 |
| TIC270507305.01 | A | 1.2283 | 1351.4 | 0.3 | timing+astrometry+rv | -1153.5 | -798.1 / -331.6 / -24.8 | 0.020 |  | 1366.5 |
| TIC159636127.01 | A | 0.8147 | 291.8 | 0.2 | timing+astrometry+rv | -1152.0 | 0.0 / -1016.7 / -137.7 | 0.020 |  | 291.9 |
| TIC71612483.01 | A | 1.2164 | 80.8 | 0.2 | timing+astrometry+rv | -1120.6 | -116.3 / -813.9 / -191.0 | 0.020 |  | 80.8 |
| TIC366972961.01 | A | 2.5127 | 1439.3 | 0.2 | timing+astrometry+rv | -1092.5 | -265.9 / -829.6 / 0.0 | 0.020 |  | 1445.5 |
| TIC423524230.01 | A | 2.5812 | 132.2 | 0.0 | timing+astrometry+rv | -1081.4 | -0.0 / -828.1 / -255.3 | 0.020 |  | 132.1 |
| TIC470124714.01 | A | 5.5192 | 775.5 | 0.1 | timing+astrometry+rv | -1076.4 | -547.0 / -531.0 / -0.5 | 0.020 |  | 774.5 |
| TIC373844472.01 | A | 1.8391 | 175.4 | 0.6 | timing+astrometry+rv | -1060.8 | -845.4 / -175.9 / -41.0 | 0.020 |  | 175.5 |
| TIC417497545.01 | A | 4.7585 | 919.3 | 0.1 | timing+astrometry+rv | -1029.5 | -59.0 / -764.9 / -207.3 | 0.020 |  | 924.5 |
| TIC154511165.01 | A | 0.8404 | 2119.5 | 0.5 | timing+astrometry+rv | -1017.2 | -769.8 / -250.4 / 0.0 | 0.020 | beyond_gaia_baseline | 3708.6 |
| TIC7851729.01 | A | 1.2526 | 1096.1 | 0.3 | timing+astrometry+rv | -1002.6 | -971.3 / -35.4 / 0.0 | 0.020 |  | – |
| TIC377251803.01 | A | 0.5714 | 1460.1 | 0.2 | timing+astrometry+rv | -995.8 | -757.4 / -240.9 / 0.0 | 0.020 |  | 1309.0 |
| TIC300972613.01 | A | 0.7761 | 1984.6 | 0.1 | timing+astrometry+rv | -994.5 | -135.5 / -820.5 / -38.5 | 0.020 | beyond_gaia_baseline | 5474.7 |
| TIC393894013.01 | A | 0.8159 | 334.2 | 0.2 | timing+astrometry+rv | -987.0 | -1.9 / -987.6 / 0.0 | 0.020 |  | 334.4 |
| TIC265613590.01 | A | 4.8180 | 795.5 | 0.2 | timing+astrometry+rv | -972.0 | -18.1 / -847.0 / -108.4 | 0.020 |  | 793.3 |
| TIC174157888.01 | A | 0.3804 | 325.3 | 0.5 | timing+astrometry+rv | -947.5 | -735.3 / -215.3 / 0.0 | 0.020 |  | – |
| TIC164784457.01 | A | 1.2504 | 107.0 | 0.1 | timing+astrometry+rv | -942.3 | -806.7 / -127.2 / -9.7 | 0.020 |  | 106.7 |
| TIC27654882.01 | A | 2.2313 | 2407.3 | 0.4 | timing+astrometry+rv | -931.0 | -725.6 / -209.2 / 0.0 | 0.020 | beyond_gaia_baseline | 2569.9 |
| TIC462785373.01 | A | 31.8438 | 1977.7 | 0.1 | astrometry+rv | -929.6 | – / -925.7 / -5.9 | 0.020 | longer_than_data;beyond_gaia_baseline | 1884.0 |
| TIC367106469.01 | A | 1.4228 | 1524.6 | 0.5 | timing+astrometry | -926.2 | -670.7 / -256.4 / – | 0.020 |  | 1596.9 |
| TIC412063998.01 | A | 0.3266 | 844.4 | 0.6 | timing+astrometry+rv | -923.3 | -926.2 / -1.7 / 0.0 | 0.020 |  | 722.3 |
| TIC139703005.01 | A | 0.3319 | 763.0 | 0.4 | timing+astrometry+rv | -908.9 | -557.7 / -353.3 / 0.0 | 0.020 |  | 762.6 |
| TIC237105551.01 | A | 95.6494 | 3000.0 | 0.3 | astrometry+rv | -903.3 | – / -887.8 / -18.0 | 0.020 | longer_than_data;beyond_gaia_baseline | 9993.9 |
| TIC436103335.01 | A | 7.7038 | 1948.0 | 0.2 | astrometry+rv | -887.0 | – / -739.4 / -148.9 | 0.020 | longer_than_data;beyond_gaia_baseline | 1985.4 |
| TIC26568753.01 | A | 5.1479 | 2006.2 | 0.3 | timing+astrometry+rv | -881.2 | 0.0 / -882.5 / -2.4 | 0.020 | beyond_gaia_baseline | 6296.9 |
| TIC409934687.01 | A | 5.8727 | 660.6 | 0.1 | timing+astrometry+rv | -857.8 | -0.0 / -831.7 / -28.4 | 0.020 |  | 662.4 |
| TIC128721058.01 | A | 5.7932 | 1296.9 | 0.3 | astrometry+rv | -853.2 | – / -846.1 / -8.2 | 0.020 |  | 1314.8 |
| TIC364186087.01 | A | 2.4524 | 1016.8 | 0.1 | timing+astrometry | -851.5 | -237.8 / -614.3 / – | 0.020 |  | 1019.2 |
| TIC59739922.01 | A | 0.5544 | 353.9 | 0.3 | timing+astrometry+rv | -821.8 | 0.0 / -692.7 / -130.8 | 0.020 |  | – |
| TIC77139245.01 | A | 1.7371 | 2541.4 | 0.3 | timing+astrometry+rv | -811.3 | 0.0 / -809.3 / -4.7 | 0.020 | beyond_gaia_baseline | 5050.8 |
| TIC24704862.01 | A | 17.2005 | 1081.2 | 0.1 | astrometry+rv | -804.5 | – / -697.5 / -108.7 | 0.020 |  | 1092.4 |
| TIC327259175.01 | A | 2.1742 | 1200.6 | 0.4 | timing+astrometry+rv | -803.1 | -457.0 / -319.8 / -27.4 | 0.020 |  | 1205.1 |
| TIC209313886.01 | A | 1.2912 | 235.0 | 0.2 | timing+astrometry+rv | -790.2 | -0.3 / -747.9 / -42.4 | 0.020 |  | 234.8 |
| TIC237069277.01 | A | 2.9004 | 620.2 | 0.8 | timing+astrometry+rv | -789.8 | -788.2 / -5.7 / -0.0 | 0.020 | e_grid_edge | 2270.4 |
| TIC417175621.01 | A | 3.3328 | 556.7 | 0.8 | timing+astrometry+rv | -784.4 | -726.4 / -61.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC178858648.01 | A | 8.9465 | 1999.9 | 0.6 | timing+astrometry+rv | -778.7 | -282.4 / -499.9 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC219423316.01 | A | 1.1967 | 1403.9 | 0.1 | timing+astrometry+rv | -769.3 | -20.3 / -751.0 / 0.0 | 0.020 |  | 1495.4 |
| TIC269762258.01 | A | 1.3246 | 431.8 | 0.2 | timing+astrometry+rv | -760.6 | -449.5 / -314.5 / 0.0 | 0.020 |  | 434.0 |
| TIC421285598.01 | A | 2.3580 | 1326.3 | 0.2 | timing+astrometry+rv | -748.2 | -715.2 / -37.2 / 0.0 | 0.020 |  | – |
| TIC206556127.01 | A | 2.2110 | 1504.6 | 0.8 | timing+astrometry+rv | -748.1 | -741.7 / -10.9 / 0.0 | 0.039 | e_grid_edge | – |
| TIC193822785.01 | A | 0.9668 | 547.2 | 0.3 | timing+astrometry+rv | -739.4 | -502.4 / -211.7 / -25.8 | 0.020 |  | 545.7 |
| TIC237234024.01 | A | 1.8958 | 172.3 | 0.2 | timing+astrometry+rv | -731.8 | -591.5 / -141.8 / -0.1 | 0.020 |  | 171.8 |
| TIC59091000.01 | A | 14.7912 | 2704.3 | 0.2 | astrometry+rv | -729.5 | – / -688.7 / -42.4 | 0.020 | longer_than_data;beyond_gaia_baseline | 2014.1 |
| TIC394179296.01 | A | 0.7309 | 654.3 | 0.1 | timing+astrometry+rv | -715.8 | -377.8 / -341.0 / 0.0 | 0.020 |  | 656.6 |
| TIC305386053.01 | A | 1.2420 | 602.3 | 0.2 | timing+astrometry+rv | -714.1 | -23.4 / -693.5 / 0.0 | 0.020 |  | 600.4 |
| TIC8673277.01 | A | 0.4212 | 456.9 | 0.3 | timing+astrometry+rv | -696.6 | -441.5 / -256.5 / 0.0 | 0.020 |  | 456.7 |
| TIC388602832.01 | A | 1.4791 | 1187.9 | 0.8 | timing+astrometry+rv | -695.8 | -685.7 / -13.4 / -0.0 | 0.020 | e_grid_edge | 2038.7 |
| TIC76698707.01 | A | 0.5279 | 144.5 | 0.3 | timing+astrometry+rv | -689.9 | -18.5 / -503.3 / -167.8 | 0.020 |  | 144.4 |
| TIC356001283.01 | A | 0.2687 | 1044.6 | 0.2 | timing+astrometry+rv | -677.3 | -155.6 / -523.3 / 0.0 | 0.020 |  | 1034.4 |
| TIC337370789.01 | A | 0.8382 | 259.4 | 0.2 | timing+astrometry+rv | -667.8 | 0.0 / -662.2 / -7.9 | 0.020 |  | 259.7 |
| TIC207174531.01 | A | 0.6251 | 2321.3 | 0.4 | timing+astrometry+rv | -615.0 | -601.2 / -17.6 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC255802749.01 | A | 2.3978 | 174.2 | 0.2 | timing+astrometry+rv | -603.7 | -314.7 / -250.8 / -39.2 | 0.020 |  | 174.4 |
| TIC85031598.01 | A | 1.1550 | 7.5 | 0.5 | astrometry+rv | -602.5 | – / -598.1 / -4.8 | 0.020 | gaia_acceleration | – |
| TIC376339249.01 | A | 6.3016 | 3000.0 | 0.5 | astrometry+rv | -586.0 | – / -580.8 / -6.2 | 0.020 | longer_than_data;beyond_gaia_baseline | 3519.3 |
| TIC122070918.01 | A | 1.0648 | 750.7 | 0.3 | timing+astrometry+rv | -573.0 | -152.1 / -423.2 / 0.0 | 0.020 |  | 753.9 |
| TIC261746657.01 | A | 1.3170 | 396.9 | 0.8 | timing+astrometry+rv | -564.2 | -502.4 / -63.3 / -0.0 | 0.020 | e_grid_edge | 396.0 |
| TIC289166536.01 | A | 0.4688 | 876.8 | 0.3 | timing+astrometry | -557.9 | -471.3 / -87.0 / – | 0.020 |  | – |
| TIC437230910.01 | A | 0.3805 | 295.0 | 0.4 | astrometry+rv | -544.6 | – / -531.0 / -13.4 | 0.020 |  | 294.2 |
| TIC67808952.01 | A | 0.3279 | 82.3 | 0.8 | timing+astrometry+rv | -541.4 | -360.9 / -183.1 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC661540044.01 | A | 0.4613 | 456.9 | 0.2 | astrometry+rv | -531.1 | – / -442.9 / -88.2 | 0.020 |  | 459.9 |
| TIC172193428.01 | A | 2.9413 | 930.6 | 0.4 | timing+astrometry+rv | -524.0 | -0.0 / -481.4 / -44.3 | 0.020 |  | 929.6 |
| TIC229082842.01 | A | 0.3762 | 979.4 | 0.0 | timing+astrometry+rv | -523.5 | -13.4 / -474.8 / -34.2 | 0.020 |  | 975.8 |
| TIC436158814.01 | A | 7.2169 | 213.2 | 0.2 | astrometry+rv | -518.2 | – / -510.7 / -8.5 | 0.020 |  | – |
| TIC387107961.01 | A | 2.7147 | 452.4 | 0.5 | timing+astrometry+rv | -517.3 | -372.4 / -147.5 / 0.0 | 0.020 |  | 443.1 |
| TIC239309691.01 | A | 0.3210 | 3000.0 | 0.2 | timing+astrometry+rv | -501.7 | -13.4 / -371.2 / -115.9 | 0.020 | beyond_gaia_baseline | 3496.6 |
| TIC337470211.01 | A | 1.3238 | 1617.2 | 0.2 | timing+astrometry+rv | -499.6 | -155.5 / -345.4 / -0.0 | 0.020 |  | 1547.4 |
| TIC196920546.01 | A | 1.5360 | 1377.9 | 0.5 | timing+astrometry+rv | -496.3 | -262.7 / -236.2 / 0.0 | 0.020 |  | 1358.8 |
| TIC93316328.01 | A | 0.5158 | 422.6 | 0.3 | timing+astrometry+rv | -493.7 | -115.9 / -379.9 / 0.0 | 0.020 |  | 423.1 |
| TIC178938437.01 | A | 0.6236 | 2071.3 | 0.4 | timing+astrometry+rv | -484.0 | -376.4 / -109.8 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC278956474.01 | A | 5.4880 | 1213.9 | 0.2 | timing+astrometry+rv | -480.9 | -30.8 / -452.4 / -0.0 | 0.020 |  | 1204.9 |
| TIC99931724.01 | A | 0.8079 | 863.4 | 0.2 | timing+astrometry+rv | -480.4 | -9.1 / -472.7 / -0.0 | 0.020 |  | 880.4 |
| TIC165310952.01 | A | 1.8053 | 2252.6 | 0.4 | timing+astrometry+rv | -466.7 | -187.7 / -281.7 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC370678161.01 | A | 7.5560 | 494.6 | 0.2 | timing+astrometry+rv | -462.5 | -76.1 / -385.6 / -2.1 | 0.020 |  | 489.5 |
| TIC431633352.01 | A | 0.5924 | 836.8 | 0.3 | timing+astrometry+rv | -453.3 | -11.0 / -444.1 / 0.0 | 0.020 |  | 843.5 |
| TIC371738956.01 | A | 0.2687 | 1394.4 | 0.7 | timing+astrometry | -452.3 | -428.9 / -23.9 / – | 0.020 |  | 1450.1 |
| TIC381011161.01 | A | 1.3125 | 1058.0 | 0.2 | timing+astrometry+rv | -443.5 | -106.1 / -339.5 / 0.0 | 0.020 |  | 1072.9 |
| TIC191926695.01 | A | 1.9348 | 1386.5 | 0.8 | timing+astrometry+rv | -434.6 | -405.2 / -32.9 / 0.0 | 0.020 | e_grid_edge | – |
| TIC219373406.01 | A | 0.8619 | 1779.1 | 0.8 | timing+astrometry+rv | -431.6 | -417.3 / -17.6 / 0.0 | 0.020 | e_grid_edge | – |
| TIC121048789.01 | A | 1.2882 | 8.9 | 0.6 | timing+astrometry+rv | -429.9 | 0.0 / -26.0 / -406.2 | 0.020 | alias_ambiguous | 2557.7 |
| TIC116417661.01 | A | 2.2777 | 351.8 | 0.3 | timing+astrometry+rv | -418.6 | -0.0 / -401.1 / -19.0 | 0.020 |  | 352.3 |
| TIC140212820.01 | A | 0.7777 | 433.6 | 0.4 | timing+astrometry+rv | -418.3 | -24.2 / -359.6 / -33.7 | 0.020 |  | 434.0 |
| TIC143848624.01 | A | 5.4326 | 1235.3 | 0.4 | timing+astrometry+rv | -408.3 | 0.0 / -408.3 / -2.8 | 0.020 |  | 1226.2 |
| TIC452575636.01 | A | 2.0396 | 782.7 | 0.7 | timing+astrometry+rv | -405.6 | -291.6 / -116.6 / 0.0 | 0.020 |  | 803.9 |
| TIC368180294.01 | A | 1.2473 | 1374.5 | 0.8 | timing+astrometry+rv | -391.9 | -344.2 / -50.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC150388753.01 | A | 1.4135 | 998.7 | 0.1 | timing+astrometry+rv | -386.6 | -0.1 / -374.3 / -12.2 | 0.020 |  | 995.4 |
| TIC417728778.01 | A | 3.4310 | 807.2 | 0.3 | timing+astrometry+rv | -383.7 | -2.2 / -384.2 / 0.0 | 0.020 |  | 806.1 |
| TIC315937374.01 | A | 0.6058 | 663.1 | 0.2 | timing+astrometry+rv | -381.3 | -61.5 / -320.8 / 0.0 | 0.020 |  | 664.7 |
| TIC55753802.01 | A | 0.4156 | 2424.0 | 0.5 | timing+astrometry+rv | -373.8 | -323.7 / -52.5 / 0.0 | 0.020 | beyond_gaia_baseline | 2319.4 |
| TIC271924412.01 | A | 4.1511 | 112.9 | 0.3 | timing+astrometry+rv | -371.0 | -127.7 / -183.7 / -60.5 | 0.020 |  | 112.9 |
| TIC264508409.01 | A | 0.9745 | 542.3 | 0.3 | timing+astrometry+rv | -367.9 | -87.8 / -238.2 / -41.5 | 0.020 |  | 547.7 |
| TIC279314488.01 | A | 1.8325 | 2220.7 | 0.1 | timing+astrometry+rv | -365.7 | -2.5 / -362.0 / -1.0 | 0.020 | beyond_gaia_baseline | – |
| TIC240911922.01 | A | 12.0988 | 383.5 | 0.7 | astrometry+rv | -362.4 | – / -359.8 / -3.7 | 0.020 |  | 2756.5 |
| TIC455463415.01 | A | 5.8531 | 1834.0 | 0.2 | timing+astrometry | -362.4 | -95.4 / -267.6 / – | 0.020 |  | – |
| TIC63192395.01 | A | 3.0651 | 183.7 | 0.3 | timing+astrometry+rv | -357.2 | -243.0 / -116.2 / -0.0 | 0.020 |  | 182.9 |
| TIC376963666.01 | A | 1.2491 | 923.3 | 0.8 | timing+astrometry+rv | -357.0 | -342.4 / -18.1 / 0.0 | 0.020 | e_grid_edge | 936.3 |
| TIC441687696.01 | A | 2.2264 | 1672.0 | 0.5 | timing+astrometry+rv | -353.8 | -119.0 / -237.4 / 0.0 | 0.020 |  | 1737.2 |
| TIC44631957.01 | A | 15.3114 | 721.3 | 0.0 | astrometry+rv | -347.1 | – / -344.4 / -3.9 | 0.020 |  | 722.1 |
| TIC307304908.01 | A | 2.8281 | 2584.3 | 0.5 | timing+astrometry+rv | -346.9 | 0.0 / -348.0 / -1.4 | 0.020 | beyond_gaia_baseline | 2417.8 |
| TIC55339898.01 | A | 0.7196 | 865.8 | 0.3 | timing+astrometry+rv | -342.8 | -0.3 / -308.7 / -33.1 | 0.020 |  | 869.3 |
| TIC99013269.01 | A | 6.5701 | 606.0 | 0.5 | timing+astrometry+rv | -341.2 | -0.5 / -303.4 / -38.3 | 0.020 |  | 603.8 |
| TIC278068108.01 | A | 1.6258 | 221.9 | 0.5 | timing+astrometry+rv | -331.9 | -325.3 / -9.8 / 0.0 | 0.020 |  | 223.8 |
| TIC390554357.01 | A | 3.6474 | 1323.4 | 0.4 | timing+astrometry+rv | -330.6 | -172.9 / -158.4 / -0.1 | 0.020 |  | 1319.2 |
| TIC333868181.01 | A | 15.6156 | 2016.6 | 0.2 | timing+astrometry+rv | -317.1 | -16.8 / -303.6 / 0.0 | 0.020 | beyond_gaia_baseline | 2563.9 |
| TIC417585921.01 | A | 4.9421 | 568.6 | 0.3 | timing+astrometry+rv | -301.5 | -49.6 / -253.6 / -0.0 | 0.020 |  | 566.0 |
| TIC220569051.01 | A | 2.7783 | 1642.5 | 0.3 | timing+astrometry+rv | -299.2 | -115.4 / -184.1 / -0.2 | 0.020 |  | 1828.4 |
| TIC275423476.01 | A | 2.9288 | 2088.4 | 0.7 | timing+astrometry+rv | -298.2 | -234.1 / -67.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC335720078.01 | A | 0.3779 | 991.1 | 0.3 | timing+astrometry+rv | -296.9 | -10.5 / -282.2 / -2.6 | 0.020 |  | 996.4 |
| TIC454058066.01 | A | 6.4590 | 994.8 | 0.3 | timing+astrometry+rv | -295.9 | -1.6 / -294.4 / -0.6 | 0.020 |  | 965.7 |
| TIC294197236.01 | A | 1.9346 | 1668.6 | 0.5 | timing+astrometry+rv | -295.8 | -6.5 / -290.9 / 0.0 | 0.020 |  | – |
| TIC190885165.01 | A | 3.3014 | 226.9 | 0.1 | timing+astrometry | -294.0 | -4.1 / -290.1 / – | 0.020 |  | 227.3 |
| TIC306272819.01 | A | 2.5460 | 937.5 | 0.4 | timing+astrometry+rv | -290.1 | -172.8 / -120.0 / 0.0 | 0.020 |  | 910.2 |
| TIC123625970.01 | A | 0.3171 | 3000.0 | 0.6 | timing+astrometry+rv | -290.0 | -165.3 / -102.5 / -20.8 | 0.020 | beyond_gaia_baseline | 1722.9 |
| TIC14091704.01 | A | 0.7650 | 1885.2 | 0.5 | timing+astrometry+rv | -279.2 | 0.0 / -277.4 / -2.5 | 0.020 |  | 3833.4 |
| TIC471013508.01 | A | 1.1626 | 2009.8 | 0.3 | timing+astrometry+rv | -278.9 | -1.7 / -277.8 / -0.0 | 0.020 | beyond_gaia_baseline | 2074.9 |
| TIC363847487.01 | A | 2.4012 | 1624.7 | 0.8 | timing+astrometry+rv | -275.6 | -123.8 / -153.9 / 0.0 | 0.020 | e_grid_edge | – |
| TIC198416591.01 | A | 0.3387 | 1077.0 | 0.8 | timing+astrometry+rv | -268.1 | -245.7 / -24.7 / 0.0 | 0.020 | e_grid_edge | 1120.5 |
| TIC80059889.01 | A | 3.0319 | 101.5 | 0.8 | timing+astrometry+rv | -261.2 | -72.9 / -188.1 / -0.5 | 0.020 | e_grid_edge | – |
| TIC320268279.01 | A | 0.4507 | 828.0 | 0.4 | timing+astrometry+rv | -261.0 | -91.1 / -169.8 / -0.0 | 0.020 |  | 824.6 |
| TIC52280468.01 | A | 1.1365 | 550.2 | 0.1 | timing+astrometry+rv | -258.4 | -4.5 / -255.6 / 0.0 | 0.020 |  | 551.6 |
| TIC331947033.01 | A | 3.0253 | 218.2 | 0.6 | timing+astrometry+rv | -254.9 | -6.1 / -234.1 / -14.8 | 0.020 |  | 218.9 |
| TIC343757299.01 | A | 5.8192 | 1628.5 | 0.4 | timing+astrometry+rv | -250.9 | -17.6 / -222.2 / -11.5 | 0.020 |  | 3013.3 |
| TIC264592553.01 | A | 4.5551 | 1294.0 | 0.6 | timing+astrometry+rv | -248.8 | -85.2 / -165.1 / -0.0 | 0.020 |  | – |
| TIC322493523.01 | A | 1.5323 | 1048.7 | 0.7 | timing+astrometry+rv | -237.4 | -180.4 / -57.4 / -0.0 | 0.020 |  | 1064.2 |
| TIC307488184.01 | A | 10.0669 | 99.2 | 0.1 | timing+astrometry+rv | -237.0 | -2.4 / -237.3 / 0.0 | 0.020 |  | – |
| TIC410359089.01 | A | 0.7523 | 2322.6 | 0.2 | timing+astrometry+rv | -234.8 | -4.7 / -225.5 / -3.2 | 0.020 | beyond_gaia_baseline | 5129.7 |
| TIC144598282.01 | A | 0.6604 | 381.7 | 0.4 | timing+astrometry+rv | -229.6 | -23.1 / -208.0 / 0.0 | 0.020 |  | 377.6 |
| TIC364964726.01 | A | 2.0601 | 104.6 | 0.2 | timing+astrometry+rv | -217.6 | 0.0 / -210.9 / -8.7 | 0.020 |  | 104.6 |
| TIC452955107.01 | A | 0.3880 | 450.2 | 0.3 | timing+astrometry+rv | -215.7 | -7.9 / -134.0 / -72.6 | 0.020 |  | 450.7 |
| TIC177118177.01 | A | 2.5043 | 1335.2 | 0.2 | timing+astrometry+rv | -215.2 | -1.7 / -214.3 / -0.0 | 0.020 |  | 1338.3 |
| TIC301072091.01 | A | 7.9087 | 2568.4 | 0.2 | timing+astrometry+rv | -215.1 | -85.4 / -131.5 / -0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC275367529.01 | A | 2.5799 | 103.8 | 0.6 | timing+astrometry+rv | -213.9 | 0.0 / -178.5 / -37.5 | 0.020 |  | 103.9 |
| TIC316918055.01 | A | 0.8085 | 34.7 | 0.1 | astrometry+rv | -205.4 | – / -202.5 / -2.7 | 0.020 |  | – |
| TIC410654298.01 | A | 20.1213 | 169.1 | 0.4 | astrometry+rv | -205.3 | – / -180.6 / -26.0 | 0.020 |  | 169.5 |
| TIC123042728.01 | A | 1.3129 | 105.9 | 0.6 | timing+astrometry+rv | -204.4 | -98.0 / -102.7 / -3.1 | 0.020 |  | 106.0 |
| TIC77320223.01 | A | 8.6063 | 207.8 | 0.2 | astrometry+rv | -203.2 | – / -199.5 / -4.5 | 0.020 |  | 209.2 |
| TIC167656297.01 | A | 2.2656 | 1388.9 | 0.3 | timing+astrometry | -202.5 | -28.2 / -174.3 / – | 0.020 |  | – |
| TIC173710176.01 | A | 1.6188 | 48.3 | 0.5 | timing+astrometry+rv | -199.3 | 0.0 / -117.1 / -83.4 | 0.020 |  | 48.3 |
| TIC219310882.01 | A | 0.7542 | 3000.0 | 0.3 | timing+astrometry+rv | -198.9 | -195.3 / -5.5 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC176983267.01 | A | 0.4181 | 1743.4 | 0.2 | timing+astrometry+rv | -197.9 | -36.1 / -162.9 / 0.0 | 0.020 |  | 4259.3 |
| TIC5981829.01 | A | 1.7991 | 1129.8 | 0.8 | timing+astrometry+rv | -196.4 | -102.6 / -95.3 / 0.0 | 0.020 | e_grid_edge | 1160.5 |
| TIC29478974.01 | A | 12.4541 | 1872.2 | 0.4 | timing+astrometry+rv | -195.5 | -0.0 / -183.2 / -13.9 | 0.020 |  | 2119.9 |
| TIC402130407.01 | A | 0.2991 | 2542.4 | 0.2 | timing+astrometry+rv | -190.9 | -19.4 / -172.0 / 0.0 | 0.020 | beyond_gaia_baseline | 3347.0 |
| TIC48476907.01 | A | 4.7107 | 768.4 | 0.7 | astrometry+rv | -188.0 | – / -185.9 / -2.5 | 0.020 |  | 776.4 |
| TIC441406061.01 | A | 3.0183 | 2056.4 | 0.2 | timing+astrometry+rv | -187.2 | -9.8 / -178.6 / -0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC167208380.01 | A | 18.3189 | 916.6 | 0.5 | timing+astrometry+rv | -185.9 | -21.2 / -161.6 / -4.5 | 0.020 |  | 903.8 |
| TIC276162169.01 | A | 2.5502 | 117.6 | 0.3 | timing+astrometry+rv | -181.8 | -141.8 / -42.7 / 0.0 | 0.020 |  | 117.3 |
| TIC313142195.01 | A | 1.4619 | 8.3 | 0.1 | timing+astrometry+rv | -180.7 | 0.0 / -1.5 / -182.3 | 0.020 | gaia_acceleration | 8.3 |
| TIC245950209.01 | A | 0.9933 | 543.8 | 0.3 | timing+astrometry+rv | -180.4 | -26.1 / -149.6 / -3.4 | 0.020 |  | 543.7 |
| TIC281341249.01 | A | 4.3830 | 958.8 | 0.8 | timing+astrometry+rv | -177.2 | -0.0 / -173.4 / -5.0 | 0.020 | e_grid_edge | 946.0 |
| TIC129913061.01 | A | 1.0964 | 60.4 | 0.6 | timing+astrometry+rv | -174.3 | -86.8 / -73.9 / -12.8 | 0.020 |  | 60.4 |
| TIC189639080.01 | A | 3.1337 | 1558.5 | 0.3 | timing+astrometry | -173.9 | -100.1 / -74.1 / – | 0.020 |  | – |
| TIC139419658.01 | A | 1.8468 | 1278.0 | 0.7 | timing+astrometry+rv | -172.2 | 0.0 / -164.6 / -8.6 | 0.020 |  | 1451.4 |
| TIC316660881.01 | A | 1.2507 | 1341.4 | 0.4 | timing+astrometry+rv | -171.8 | -97.6 / -75.0 / -0.0 | 0.020 |  | – |
| TIC396339551.01 | A | 0.2516 | 157.3 | 0.1 | astrometry+rv | -170.2 | – / -166.8 / -2.6 | 0.020 |  | 157.7 |
| TIC92350408.01 | A | 2.9574 | 1485.4 | 0.5 | timing+astrometry+rv | -169.5 | 0.0 / -162.7 / -8.4 | 0.020 |  | 1580.8 |
| TIC310519261.01 | A | 0.3188 | 97.8 | 0.4 | timing+astrometry+rv | -167.1 | -163.8 / -3.7 / -0.0 | 0.020 |  | – |
| TIC335265326.01 | A | 3.8086 | 531.0 | 0.8 | timing+astrometry+rv | -163.6 | -164.9 / -1.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC255921197.01 | A | 0.8893 | 1025.1 | 0.3 | timing+astrometry+rv | -161.4 | -12.1 / -144.2 / -3.8 | 0.020 |  | 1047.0 |
| TIC387901176.01 | A | 3.7156 | 99.5 | 0.2 | timing+astrometry+rv | -161.1 | -5.8 / -157.3 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC79403459.01 | A | 0.4353 | 1215.8 | 0.7 | timing+astrometry+rv | -157.3 | -75.8 / -82.2 / 0.0 | 0.020 |  | 1247.4 |
| TIC335499997.01 | A | 0.4328 | 52.7 | 0.5 | timing+astrometry+rv | -156.3 | -149.3 / -9.2 / 0.0 | 0.020 |  | – |
| TIC164646288.01 | A | 0.7337 | 192.7 | 0.1 | timing+astrometry+rv | -154.8 | -20.0 / -135.5 / 0.0 | 0.020 |  | 192.6 |
| TIC416264037.01 | A | 1.1600 | 700.3 | 0.2 | timing+astrometry+rv | -153.9 | -41.3 / -114.0 / 0.0 | 0.020 |  | 691.1 |
| TIC167795859.01 | A | 6.2127 | 1238.2 | 0.4 | timing+astrometry+rv | -153.8 | -76.8 / -76.8 / -0.7 | 0.020 |  | 1361.8 |
| TIC374447935.01 | A | 15.5146 | 3000.0 | 0.5 | astrometry+rv | -153.1 | – / -133.8 / -20.3 | 0.020 | longer_than_data;beyond_gaia_baseline | 5755.5 |
| TIC199661915.01 | A | 8.3999 | 1335.9 | 0.6 | timing+astrometry+rv | -152.6 | 0.0 / -148.1 / -6.8 | 0.020 |  | 1345.6 |
| TIC315120782.01 | A | 0.9338 | 1835.4 | 0.5 | timing+astrometry+rv | -150.8 | -23.8 / -126.9 / -0.0 | 0.020 |  | 2881.1 |
| TIC452563490.01 | A | 4.4272 | 595.7 | 0.3 | timing+astrometry+rv | -149.4 | -41.7 / -109.5 / 0.0 | 0.020 |  | 598.6 |
| TIC441804888.01 | A | 2.7375 | 629.7 | 0.8 | timing+astrometry+rv | -148.0 | -147.8 / -2.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC102929927.01 | A | 5.5294 | 163.0 | 0.2 | timing+astrometry+rv | -140.8 | -84.6 / -38.0 / -18.8 | 0.020 | alias_ambiguous | – |
| TIC255908136.01 | A | 3.8259 | 843.1 | 0.8 | timing+astrometry+rv | -135.9 | -43.0 / -94.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC183469904.01 | A | 3.5086 | 325.6 | 0.4 | timing+astrometry+rv | -134.0 | 0.0 / -133.4 / -2.2 | 0.020 |  | 328.7 |
| TIC147201138.01 | A | 1.8805 | 856.8 | 0.7 | timing+astrometry+rv | -133.9 | -106.3 / -29.8 / 0.0 | 0.020 |  | 844.5 |
| TIC240873079.01 | A | 0.8056 | 605.2 | 0.6 | timing+astrometry+rv | -133.6 | -24.9 / -110.1 / 0.0 | 0.020 |  | 603.5 |
| TIC270622446.01 | A | 2.4451 | 1623.0 | 0.5 | timing+astrometry+rv | -133.1 | -2.5 / -132.0 / 0.0 | 0.020 |  | – |
| TIC97402522.01 | A | 0.8007 | 2334.8 | 0.4 | timing+astrometry+rv | -128.4 | -0.0 / -84.6 / -43.7 | 0.020 | longer_than_data;beyond_gaia_baseline | 2285.7 |
| TIC39643723.01 | A | 1.3132 | 281.9 | 0.2 | timing+astrometry+rv | -124.9 | -100.0 / -27.0 / 0.0 | 0.020 |  | – |
| TIC296449358.01 | A | 0.3351 | 307.2 | 0.5 | timing+astrometry+rv | -124.3 | -4.3 / -120.4 / 0.0 | 0.020 |  | 307.4 |
| TIC24606516.01 | A | 0.4020 | 1645.3 | 0.5 | timing+astrometry+rv | -122.5 | -59.1 / -64.1 / 0.0 | 0.020 |  | 1655.3 |
| TIC198008281.01 | A | 0.1316 | 138.1 | 0.4 | astrometry+rv | -122.0 | – / -92.9 / -28.1 | 0.020 |  | 137.6 |
| TIC401889117.01 | A | 6.5861 | 2124.6 | 0.6 | timing+astrometry+rv | -121.7 | -3.1 / -120.7 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC219222201.01 | A | 2.3833 | 1879.1 | 0.5 | timing+astrometry+rv | -121.2 | -4.8 / -117.7 / 0.0 | 0.020 |  | 2584.8 |
| TIC424723563.01 | A | 0.3698 | 2260.5 | 0.8 | timing+astrometry+rv | -119.1 | -107.9 / -8.5 / -1.3 | 0.020 | e_grid_edge;beyond_gaia_baseline | 3213.3 |
| TIC350480660.01 | A | 4.4639 | 2498.8 | 0.3 | timing+astrometry+rv | -118.2 | -19.9 / -82.1 / -16.0 | 0.020 | beyond_gaia_baseline | 4069.0 |
| TIC190390679.01 | A | 6.0545 | 1957.5 | 0.6 | timing+astrometry+rv | -115.1 | 0.0 / -113.9 / -3.2 | 0.020 | beyond_gaia_baseline | 5696.9 |
| TIC41536849.01 | A | 1.9145 | 1383.2 | 0.7 | timing+astrometry+rv | -113.3 | -3.4 / -111.2 / 0.0 | 0.020 |  | 1393.4 |
| TIC13968858.01 | A | 3.4849 | 292.6 | 0.6 | timing+astrometry | -109.1 | -1.4 / -107.6 / – | 0.020 |  | 291.3 |
| TIC255744818.01 | A | 3.0473 | 1832.3 | 0.3 | timing+astrometry+rv | -107.1 | -0.7 / -104.4 / -1.4 | 0.020 |  | 1695.1 |
| TIC262434790.01 | A | 0.3144 | 1127.2 | 0.5 | timing+astrometry+rv | -107.0 | -78.1 / -30.0 / 0.0 | 0.020 |  | 1042.7 |
| TIC167692429.01 | A | 10.2639 | 329.9 | 0.5 | timing+astrometry+rv | -106.9 | -5.3 / -103.5 / 0.0 | 0.020 |  | 329.1 |
| TIC212344482.01 | A | 1.5051 | 1841.4 | 0.6 | timing+astrometry | -106.7 | -5.7 / -100.4 / – | 0.020 |  | – |
| TIC26432264.01 | A | 1.0499 | 1391.1 | 0.8 | timing+astrometry | -105.3 | -68.7 / -36.3 / – | 0.020 | e_grid_edge | 1384.6 |
| TIC390661644.01 | A | 5.0810 | 1131.0 | 0.1 | timing+astrometry+rv | -104.6 | 0.0 / -102.8 / -3.7 | 0.020 |  | – |
| TIC14617089.01 | A | 1.6689 | 485.9 | 0.7 | timing+astrometry | -99.7 | -85.1 / -14.8 / – | 0.020 |  | – |
| TIC166624433.01 | A | 2.4829 | 176.5 | 0.3 | timing+astrometry | -98.9 | -28.8 / -69.8 / – | 0.020 |  | 180.4 |
| TIC11113164.01 | A | 2.8390 | 1348.9 | 0.4 | timing+astrometry | -95.1 | -23.3 / -71.6 / – | 0.020 |  | 1423.0 |
| TIC231973885.01 | A | 2.8947 | 100.6 | 0.5 | timing+astrometry+rv | -94.9 | -9.5 / -87.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC426803687.01 | A | 1.4749 | 1058.0 | 0.6 | timing+astrometry+rv | -94.6 | -56.3 / -38.3 / -0.0 | 0.020 |  | 1131.6 |
| TIC156091346.01 | A | 2.3155 | 258.6 | 0.6 | timing+astrometry+rv | -94.0 | 0.0 / -79.6 / -15.6 | 0.020 |  | 257.3 |
| TIC85785338.01 | A | 2.2286 | 2736.5 | 0.8 | timing+astrometry+rv | -88.3 | -13.5 / -73.4 / -0.3 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC95778110.01 | A | 1.5327 | 994.9 | 0.6 | timing+astrometry+rv | -86.3 | 0.0 / -80.4 / -6.6 | 0.020 |  | 982.4 |
| TIC337094559.01 | A | 1.7807 | 1209.0 | 0.5 | timing+astrometry+rv | -85.8 | -4.5 / -80.9 / -0.0 | 0.020 |  | 1220.7 |
| TIC17468122.01 | A | 4.9338 | 131.9 | 0.7 | timing+astrometry+rv | -84.3 | 0.0 / -80.3 / -5.3 | 0.020 |  | 132.4 |
| TIC280055342.01 | A | 0.7866 | 245.1 | 0.8 | timing+astrometry+rv | -82.6 | -11.9 / -70.6 / 0.0 | 0.020 | e_grid_edge | 245.6 |
| TIC305536358.01 | A | 0.5465 | 468.5 | 0.6 | timing+astrometry+rv | -82.2 | -9.7 / -72.3 / 0.0 | 0.020 |  | 470.4 |
| TIC273571987.01 | A | 0.7515 | 658.3 | 0.4 | timing+astrometry | -79.3 | -1.8 / -76.5 / – | 0.020 |  | 656.1 |
| TIC452895993.01 | A | 3.3374 | 1568.1 | 0.4 | timing+astrometry | -77.9 | -49.0 / -29.0 / – | 0.020 |  | 1802.8 |
| TIC317507345.01 | A | 3.9402 | 2263.6 | 0.6 | timing+astrometry+rv | -75.2 | -0.0 / -60.5 / -15.0 | 0.020 | beyond_gaia_baseline | 2500.5 |
| TIC345482340.01 | A | 0.3651 | 44.4 | 0.4 | timing+astrometry+rv | -72.0 | -60.8 / -11.9 / 0.0 | 0.039 | alias_ambiguous | 2005.6 |
| TIC146039664.01 | A | 16.4953 | 849.7 | 0.8 | astrometry+rv | -68.1 | – / -65.4 / -3.3 | 0.020 | e_grid_edge | – |
| TIC170937974.01 | A | 0.8061 | 415.0 | 0.2 | timing+astrometry+rv | -68.1 | -21.7 / -46.8 / 0.0 | 0.020 |  | 409.9 |
| TIC229741985.01 | A | 0.1739 | 2275.5 | 0.2 | timing+astrometry+rv | -67.7 | -63.4 / -5.1 / 0.0 | 0.020 | beyond_gaia_baseline | 47.8 |
| TIC468754960.01 | A | 14.4983 | 914.7 | 0.3 | timing+astrometry+rv | -65.5 | -19.0 / -41.9 / -5.1 | 0.020 |  | 944.7 |
| TIC26542657.01 | A | 11.0056 | 570.8 | 0.6 | timing+astrometry+rv | -65.1 | -45.8 / -18.8 / -1.0 | 0.020 |  | – |
| TIC184246521.01 | A | 2.4703 | 100.8 | 0.6 | timing+astrometry | -60.6 | -2.9 / -57.2 / – | 0.020 | gaia_acceleration | – |
| TIC366557556.01 | A | 0.4488 | 235.0 | 0.7 | timing+astrometry | -60.3 | -20.9 / -38.2 / – | 0.020 |  | 234.9 |
| TIC338071673.01 | A | 3.3784 | 1362.9 | 0.7 | timing+astrometry+rv | -58.9 | -11.1 / -45.3 / -1.6 | 0.020 |  | 1381.5 |
| TIC155915231.01 | A | 0.8669 | 80.4 | 0.4 | timing+astrometry+rv | -58.9 | -59.5 / 0.0 / -1.4 | 0.020 |  | – |
| TIC439519959.01 | A | 2.4468 | 2051.7 | 0.4 | timing+astrometry+rv | -57.7 | -9.7 / -48.0 / -0.0 | 0.039 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC8245065.01 | A | 0.3280 | 56.1 | 0.2 | timing+astrometry+rv | -56.9 | -0.0 / -49.1 / -6.3 | 0.020 |  | – |
| TIC238742795.01 | A | 2.7988 | 858.3 | 0.3 | timing+rv | -55.4 | -33.2 / – / -21.9 | 0.020 |  | 881.6 |
| TIC359618989.01 | A | 1.8747 | 178.9 | 0.2 | timing+astrometry+rv | -53.0 | -45.7 / -8.4 / 0.0 | 0.020 |  | – |
| TIC11480287.01 | A | 2.3168 | 421.6 | 0.3 | timing+astrometry+rv | -50.9 | -18.8 / -32.7 / 0.0 | 0.020 |  | 424.0 |
| TIC175182754.01 | A | 3.8093 | 100.3 | 0.5 | timing+astrometry+rv | -48.9 | -6.0 / -44.0 / 0.0 | 0.020 |  | 1909.0 |
| TIC303441920.01 | A | 0.9176 | 491.8 | 0.7 | timing+astrometry+rv | -48.7 | -1.5 / -46.5 / 0.0 | 0.020 |  | 489.1 |
| TIC316250867.01 | A | 0.6851 | 1203.5 | 0.7 | timing+astrometry+rv | -48.4 | -27.1 / -22.1 / 0.0 | 0.020 |  | 1258.1 |
| TIC59834339.01 | A | 3.7945 | 399.3 | 0.7 | timing+astrometry+rv | -48.0 | 0.0 / -30.1 / -19.0 | 0.020 |  | 399.8 |
| TIC159803421.01 | A | 0.5522 | 1776.6 | 0.7 | timing+astrometry+rv | -47.3 | -2.5 / -35.7 / -6.4 | 0.020 |  | 1888.8 |
| TIC320228013.01 | A | 6.8001 | 1195.8 | 0.8 | timing+astrometry+rv | -46.9 | -15.3 / -33.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC178242590.01 | A | 1.3020 | 1077.2 | 0.5 | timing+astrometry+rv | -46.3 | -3.1 / -43.8 / 0.0 | 0.020 |  | 1069.2 |
| TIC36883123.01 | A | 0.3353 | 42.7 | 0.8 | timing+astrometry+rv | -46.1 | 0.0 / -30.7 / -15.5 | 0.020 | e_grid_edge | 2194.5 |
| TIC21184505.01 | A | 5.2920 | 264.5 | 0.2 | timing+astrometry+rv | -44.9 | 0.0 / -6.2 / -40.1 | 0.039 |  | – |
| TIC261136311.01 | A | 8.8713 | 3000.0 | 0.7 | timing+astrometry+rv | -44.3 | -36.4 / -9.1 / -0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC339666028.01 | A | 1.0070 | 513.8 | 0.3 | timing+astrometry+rv | -41.9 | -0.8 / -16.4 / -22.7 | 0.020 |  | – |
| TIC283939331.01 | A | 3.5208 | 100.8 | 0.4 | timing+astrometry+rv | -41.3 | -37.5 / -4.8 / 0.0 | 0.039 |  | – |
| TIC339752629.01 | A | 0.3974 | 61.9 | 0.6 | timing+rv | -40.9 | -31.8 / – / -7.8 | 0.020 | alias_ambiguous | – |
| TIC333057755.01 | A | 1.6609 | 150.6 | 0.8 | timing+astrometry+rv | -40.8 | -15.8 / -25.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC61730680.01 | A | 0.3366 | 1042.3 | 0.8 | timing+astrometry+rv | -40.7 | -37.6 / -0.0 / -2.4 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC5506314.01 | A | 8.2440 | 1221.5 | 0.8 | timing+astrometry | -40.0 | -5.2 / -34.7 / – | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC25078120.01 | A | 0.8232 | 1426.7 | 0.2 | timing+astrometry+rv | -39.6 | -7.9 / -31.3 / 0.0 | 0.020 |  | – |
| TIC373702832.01 | A | 4.0339 | 997.0 | 0.6 | timing+astrometry | -37.6 | -4.7 / -32.4 / – | 0.020 |  | 994.6 |
| TIC153166843.01 | A | 1.9316 | 1685.4 | 0.8 | timing+astrometry+rv | -36.7 | -5.3 / -29.8 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC315810194.01 | A | 0.5434 | 1480.5 | 0.8 | timing+astrometry | -36.6 | -8.8 / -26.5 / – | 0.020 | e_grid_edge | – |
| TIC330234754.01 | A | 2.7529 | 127.2 | 0.6 | timing+astrometry+rv | -35.3 | -23.4 / -12.9 / 0.0 | 0.020 | alias_ambiguous | 401.5 |
| TIC296672022.01 | A | 3.4668 | 85.8 | 0.7 | astrometry+rv | -34.8 | – / -31.5 / -3.1 | 0.020 | alias_ambiguous | 1987.3 |
| TIC248410138.01 | A | 0.8220 | 1625.5 | 0.3 | timing+astrometry+rv | -33.3 | -6.5 / -27.4 / 0.0 | 0.039 |  | 1325.8 |
| TIC220082557.01 | A | 2.2572 | 1352.0 | 0.5 | timing+astrometry | -32.9 | -14.8 / -17.5 / – | 0.020 |  | – |
| TIC139148071.01 | A | 0.7008 | 2607.3 | 0.4 | timing+astrometry+rv | -32.5 | -2.8 / -24.1 / -2.8 | 0.020 | beyond_gaia_baseline | – |
| TIC140346195.01 | A | 1.7291 | 60.7 | 0.7 | astrometry+rv | -32.1 | – / -11.7 / -20.1 | 0.020 |  | 60.9 |
| TIC424508303.01 | A | 2.0832 | 1061.3 | 0.8 | timing+astrometry+rv | -30.4 | -2.7 / -27.5 / 0.0 | 0.020 | e_grid_edge | – |
| TIC140288359.01 | A | 2.7661 | 216.6 | 0.2 | timing+astrometry+rv | -30.2 | 0.0 / -24.8 / -5.7 | 0.020 |  | – |
| TIC461662516.01 | A | 0.3733 | 21.7 | 0.5 | timing+astrometry+rv | -29.7 | -24.0 / -3.1 / -0.2 | 0.020 |  | 904.2 |
| TIC158113583.01 | A | 1.3872 | 474.8 | 0.8 | timing+astrometry+rv | -29.1 | -3.5 / -25.7 / 0.0 | 0.020 | e_grid_edge | 472.0 |
| TIC90716944.01 | A | 16.0510 | 987.5 | 0.8 | astrometry+rv | -28.4 | – / -26.3 / -2.4 | 0.020 | e_grid_edge | – |
| TIC197760286.01 | A | 0.6013 | 11.9 | 0.4 | astrometry+rv | -28.1 | – / -24.2 / -2.8 | 0.020 |  | 2306.9 |
| TIC179368346.01 | A | 0.2627 | 91.4 | 0.4 | timing+astrometry+rv | -24.7 | -8.9 / -0.0 / -13.7 | 0.020 |  | – |
| TIC147314529.01 | A | 0.9256 | 69.1 | 0.5 | timing+astrometry+rv | -24.1 | -13.7 / 0.0 / -11.0 | 0.020 |  | – |
| TIC90911675.01 | A | 3.9624 | 2528.9 | 0.7 | timing+astrometry+rv | -22.9 | -2.9 / -20.2 / 0.0 | 0.020 | beyond_gaia_baseline | 2257.4 |
| TIC180730928.01 | A | 1.1349 | 238.4 | 0.8 | timing+astrometry+rv | -22.8 | -14.0 / -8.5 / 0.0 | 0.020 | e_grid_edge | – |
| TIC377506471.01 | A | 1.7747 | 474.6 | 0.8 | timing+astrometry+rv | -22.6 | -5.2 / -17.4 / 0.0 | 0.020 | e_grid_edge | 466.2 |
| TIC140659978.01 | A | 9.4401 | 946.4 | 0.7 | timing+astrometry+rv | -20.7 | -9.7 / -11.7 / 0.0 | 0.020 |  | – |
| TIC370134610.01 | A | 14.4934 | 112.1 | 0.1 | astrometry+rv | -17.6 | – / -8.5 / -9.4 | 0.020 | alias_ambiguous | – |
| TIC664915372.01 | A | 2.9727 | 74.6 | 0.5 | astrometry+rv | -17.4 | – / -6.3 / -10.8 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC103777040.01 | A | 0.4732 | 16.4 | 0.5 | timing+astrometry+rv | -17.0 | -14.1 / -1.7 / 0.0 | 0.039 | alias_ambiguous | 1741.3 |
| TIC83939434.01 | A | 0.9210 | 29.1 | 0.8 | timing+astrometry+rv | -16.9 | -6.5 / -9.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1892.0 |
| TIC457427613.01 | A | 1.2224 | 1652.9 | 0.7 | astrometry+rv | -16.5 | – / -4.9 / -10.9 | 0.020 |  | – |
| TIC425077106.01 | A | 2.2322 | 285.8 | 0.8 | timing+astrometry | -16.4 | -9.7 / -5.9 / – | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC115046240.01 | A | 0.3458 | 815.0 | 0.8 | timing+astrometry+rv | -15.9 | -8.8 / -6.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 769.3 |
| TIC322549898.01 | A | 1.7945 | 2119.5 | 0.8 | timing+astrometry+rv | -15.6 | -2.6 / -13.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC365059891.01 | A | 14.8856 | 116.9 | 0.2 | astrometry+rv | -15.4 | – / -13.3 / -2.2 | 0.020 |  | – |
| TIC292321872.01 | A | 8.6699 | 50.4 | 0.6 | astrometry+rv | -15.4 | – / -6.9 / -8.5 | 0.020 |  | – |
| TIC99028319.01 | A | 9.4615 | 194.7 | 0.1 | astrometry+rv | -15.3 | – / -8.9 / -6.4 | 0.020 |  | – |
| TIC458490358.01 | A | 0.3807 | 35.1 | 0.4 | timing+astrometry+rv | -15.1 | -9.0 / -4.1 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC43846099.01 | A | 0.4234 | 19.9 | 0.4 | timing+astrometry+rv | -14.9 | -3.7 / -7.2 / -0.9 | 0.020 |  | – |
| TIC118271395.01 | A | 0.3998 | 30.6 | 0.5 | timing+astrometry+rv | -13.8 | -11.1 / 0.0 / -3.4 | 0.039 | alias_ambiguous | – |
| TIC431338625.01 | A | 0.6000 | 100.3 | 0.2 | timing+astrometry+rv | -13.7 | -10.7 / 0.0 / -2.5 | 0.020 | alias_ambiguous | – |
| TIC404123632.01 | A | 3.3655 | 102.7 | 0.6 | timing+astrometry+rv | -13.5 | -4.3 / 0.0 / -10.6 | 0.020 |  | – |
| TIC98828631.01 | A | 1.0157 | 20.9 | 0.3 | timing+astrometry+rv | -12.4 | -11.5 / 0.0 / -1.5 | 0.020 | alias_ambiguous | – |
| TIC21442712.01 | A | 0.3495 | 292.8 | 0.4 | timing+astrometry+rv | -12.4 | -9.8 / -1.8 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC118271404.01 | A | 0.3998 | 39.0 | 0.8 | timing+astrometry+rv | -12.1 | -6.6 / -4.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | 9.4 |
| TIC124199788.01 | A | 2.3522 | 12.6 | 0.3 | timing+astrometry+rv | -11.5 | -0.0 / -5.0 / -5.6 | 0.020 | alias_ambiguous | – |
| TIC43712632.01 | A | 0.9265 | 94.9 | 0.4 | timing+astrometry+rv | -10.3 | -6.1 / -0.2 / -1.3 | 0.039 |  | – |
| TIC142677613.01 | A | 6.1827 | 1493.4 | 0.4 | timing+astrometry+rv | -9.6 | 0.0 / -3.7 / -6.4 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC123153249.01 | A | 5.8784 | 72.5 | 0.7 | astrometry+rv | -9.6 | – / -3.2 / -6.1 | 0.020 | alias_ambiguous | – |
| TIC161563111.01 | A | 0.7178 | 15.8 | 0.7 | timing+astrometry+rv | -9.5 | -7.8 / -1.4 / 0.0 | 0.020 |  | – |
| TIC233390838.01 | A | 12.8950 | 153.9 | 0.2 | timing+astrometry+rv | -9.4 | 0.0 / -2.4 / -7.9 | 0.020 |  | – |
| TIC601366244.01 | A | 4.7184 | 59.0 | 0.8 | timing+astrometry+rv | -9.3 | -5.7 / -3.3 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC229975095.01 | A | 5.1854 | 34.9 | 0.3 | timing+astrometry+rv | -8.6 | -3.5 / 0.0 / -6.3 | 0.020 | alias_ambiguous | – |
| TIC99135781.01 | A | 3.2343 | 73.0 | 0.8 | astrometry+rv | -8.5 | – / -3.7 / -4.1 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC297701617.01 | A | 18.5553 | 325.1 | 0.7 | astrometry+rv | -7.8 | – / -5.5 / -2.3 | 0.020 | alias_ambiguous | – |
| TIC160065970.01 | A | 1.3682 | 1711.0 | 0.8 | timing+astrometry+rv | -7.7 | -3.7 / -3.8 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC311925584.01 | A | 3.6460 | 176.1 | 0.3 | timing+astrometry+rv | -7.6 | 0.0 / -5.2 / -2.4 | 0.020 | alias_ambiguous | 22.4 |
| TIC99784331.01 | A | 0.5235 | 88.0 | 0.8 | timing+astrometry+rv | -7.4 | -2.1 / -4.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC5364915.01 | A | 11.1449 | 347.1 | 0.2 | timing+astrometry+rv | -7.2 | -0.0 / -2.8 / -4.5 | 0.020 | alias_ambiguous | – |
| TIC461271719.01 | A | 3.8123 | 36.8 | 0.2 | timing+astrometry+rv | -6.6 | 0.0 / -1.5 / -4.8 | 0.020 | alias_ambiguous | – |
| TIC258826816.01 | A | 41.6423 | 390.6 | 0.8 | timing+astrometry+rv | -6.5 | -0.0 / -5.7 / -1.5 | 0.020 | e_grid_edge | – |
| TIC12723924.01 | A | 22.0002 | 226.1 | 0.7 | astrometry+rv | -6.0 | – / -3.2 / -2.9 | 0.039 |  | – |
| TIC399253092.01 | A | 8.7210 | 465.7 | 0.8 | timing+astrometry+rv | -6.0 | -3.1 / -2.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC267542728.01 | A | 39.7265 | 1204.3 | 0.7 | timing+astrometry+rv | -5.8 | -4.2 / -2.1 / -0.0 | 0.020 |  | – |
| TIC39018208.01 | A | 6.6493 | 490.6 | 0.6 | timing+astrometry+rv | -5.8 | -3.6 / -2.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC408618999.01 | A | 7.0731 | 580.0 | 0.5 | astrometry+rv | -5.5 | – / -2.7 / -2.4 | 0.020 | alias_ambiguous | 567.0 |
| TIC357358259.01 | A | 2.4959 | 19.1 | 0.6 | astrometry+rv | -5.3 | – / -1.6 / -3.0 | 0.020 | alias_ambiguous | 19.1 |
| TIC422844353.01 | A | 13.2694 | 173.0 | 0.8 | timing+astrometry+rv | -5.2 | -0.0 / -1.3 / -3.9 | 0.020 | e_grid_edge | – |
| TIC150251466.01 | A | 12.3880 | 307.8 | 0.8 | astrometry+rv | -5.1 | – / -1.4 / -3.6 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC34236395.01 | A | 0.8793 | 15.0 | 0.8 | timing+astrometry+rv | -5.0 | 0.0 / -2.5 / -2.1 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC311062274.01 | A | 8.1895 | 304.8 | 0.4 | astrometry+rv | -4.5 | – / -1.9 / -2.2 | 0.020 | alias_ambiguous | – |
| TIC349762699.01 | B | 31.3984 | 993.8 | 0.1 | timing+astrometry+rv | -5084.3 | -0.0 / -5090.9 / -0.0 | 0.020 |  | 991.0 |
| TIC268299560.01 | B | 8.7529 | 2699.4 | 0.1 | timing+astrometry+rv | -3106.7 | 0.0 / -3112.8 / -0.0 | 0.020 | beyond_gaia_baseline | 6879.3 |
| TIC376067182.01 | B | 3.1777 | 27.1 | 0.7 | timing+astrometry+rv | -2486.4 | 0.0 / -2490.3 / -0.3 | 0.020 | gaia_acceleration | – |
| TIC368319105.01 | B | 2.7746 | 762.6 | 0.1 | timing+astrometry | -2316.5 | -0.0 / -2319.0 / – | 0.020 |  | 764.3 |
| TIC260703820.01 | B | 27.0838 | 217.9 | 0.8 | astrometry+rv | -1664.4 | – / -1667.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC409319605.01 | B | 1.1360 | 2123.4 | 0.1 | timing+astrometry+rv | -1648.2 | 0.0 / -1653.1 / 0.0 | 0.039 | beyond_gaia_baseline | 2129.9 |
| TIC39011225.01 | B | 2.6286 | 2145.7 | 0.3 | timing+astrometry+rv | -1241.6 | 0.0 / -1245.5 / -0.0 | 0.020 | beyond_gaia_baseline | 2323.6 |
| TIC164552564.01 | B | 5.5890 | 2243.3 | 0.2 | timing+astrometry+rv | -1203.8 | 0.0 / -1209.7 / 0.0 | 0.020 | beyond_gaia_baseline | 16805.9 |
| TIC306763456.01 | B | 1.8330 | 1245.0 | 0.2 | timing+astrometry+rv | -1073.9 | -0.6 / -1074.1 / -0.3 | 0.020 |  | 1253.0 |
| TIC376915487.01 | B | 2.5401 | 2204.5 | 0.2 | timing+astrometry+rv | -1007.2 | 0.0 / -1012.3 / 0.0 | 0.020 | beyond_gaia_baseline | 2520.2 |
| TIC140659980.01 | B | 9.4401 | 507.4 | 0.2 | timing+astrometry+rv | -999.7 | -0.7 / -1002.4 / -0.0 | 0.020 |  | 507.8 |
| TIC32551761.01 | B | 1.0850 | 982.9 | 0.1 | astrometry+rv | -954.1 | – / -956.5 / 0.0 | 0.020 |  | 995.1 |
| TIC156215585.01 | B | 2.9597 | 18.3 | 0.6 | timing+astrometry+rv | -850.0 | 0.0 / -855.0 / -0.0 | 0.020 |  | 1900.7 |
| TIC269078565.01 | B | 2.4555 | 2324.7 | 0.3 | timing+astrometry+rv | -826.5 | 0.0 / -831.3 / 0.0 | 0.020 | beyond_gaia_baseline | 2760.5 |
| TIC279692257.01 | B | 2.6166 | 2242.6 | 0.1 | timing+astrometry+rv | -792.9 | 0.0 / -797.5 / 0.0 | 0.020 | beyond_gaia_baseline | 2439.9 |
| TIC38125059.01 | B | 4.2299 | 48.3 | 0.8 | astrometry+rv | -725.6 | – / -726.7 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC220435095.01 | B | 3.4231 | 99.6 | 0.1 | timing+astrometry+rv | -716.0 | 0.0 / -720.2 / -0.0 | 0.020 |  | 3334.1 |
| TIC33742428.01 | B | 4.9778 | 26.4 | 0.6 | timing+astrometry+rv | -691.8 | 0.0 / -696.7 / 0.0 | 0.020 |  | – |
| TIC28586609.01 | B | 3.8668 | 44.3 | 0.8 | timing+astrometry+rv | -669.9 | -0.0 / -674.3 / 0.0 | 0.020 | e_grid_edge | – |
| TIC264594193.01 | B | 2.2288 | 1446.4 | 0.1 | timing+astrometry+rv | -632.0 | 0.0 / -636.2 / 0.0 | 0.020 |  | 2082.4 |
| TIC232632890.01 | B | 1.3493 | 542.6 | 0.2 | astrometry+rv | -602.2 | – / -604.6 / 0.0 | 0.020 |  | 546.8 |
| TIC394340319.01 | B | 3.0373 | 462.4 | 0.2 | timing+astrometry+rv | -585.2 | -0.0 / -589.6 / 0.0 | 0.020 |  | 461.5 |
| TIC365570620.01 | B | 0.8583 | 521.3 | 0.2 | astrometry+rv | -584.0 | – / -586.9 / 0.0 | 0.020 |  | 518.7 |
| TIC354535363.01 | B | 1.7997 | 382.6 | 0.4 | timing+astrometry+rv | -565.1 | 0.0 / -567.8 / -0.0 | 0.020 |  | 381.5 |
| TIC44797681.01 | B | 0.4009 | 860.9 | 0.2 | timing+astrometry+rv | -521.2 | 0.0 / -525.8 / 0.0 | 0.020 |  | 852.5 |
| TIC262958558.01 | B | 3.5361 | 3000.0 | 0.1 | timing+astrometry+rv | -460.2 | 0.0 / -463.6 / -0.0 | 0.020 | beyond_gaia_baseline | 3126.0 |
| TIC157273321.01 | B | 5.5201 | 100.2 | 0.1 | timing+astrometry+rv | -448.6 | 0.0 / -453.2 / -0.0 | 0.020 | gaia_acceleration | – |
| TIC167756615.01 | B | 19.1811 | 931.8 | 0.2 | astrometry+rv | -432.0 | – / -433.9 / -0.0 | 0.020 |  | 934.7 |
| TIC328350926.01 | B | 1.6981 | 24.8 | 0.8 | timing+astrometry+rv | -422.1 | 0.0 / -426.7 / 0.0 | 0.020 | e_grid_edge | – |
| TIC272650576.01 | B | 16.2568 | 2572.1 | 0.4 | timing+astrometry+rv | -420.7 | -0.0 / -425.3 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC409056401.01 | B | 4.9973 | 2021.5 | 0.3 | timing+astrometry+rv | -420.1 | 0.0 / -425.0 / 0.0 | 0.020 | beyond_gaia_baseline | 2882.0 |
| TIC1400770435.01 | B | 13.7431 | 99.6 | 0.4 | timing+astrometry+rv | -417.8 | 0.0 / -422.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC315777423.01 | B | 4.9318 | 101.3 | 0.2 | timing+astrometry+rv | -391.7 | 0.0 / -396.6 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC455769191.01 | B | 4.5424 | 116.9 | 0.1 | timing+astrometry+rv | -377.5 | 0.0 / -378.6 / -1.2 | 0.020 |  | 116.9 |
| TIC189814368.01 | B | 2.7925 | 49.2 | 0.8 | timing+astrometry+rv | -366.3 | 0.0 / -367.2 / -1.3 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC256640561.01 | B | 1.7202 | 11.4 | 0.2 | timing+astrometry+rv | -357.8 | 0.0 / -362.4 / 0.0 | 0.020 |  | 5673.4 |
| TIC302457456.01 | B | 0.9752 | 2318.4 | 0.3 | timing+astrometry+rv | -351.9 | 0.0 / -355.9 / 0.0 | 0.020 | beyond_gaia_baseline | 7053.0 |
| TIC434437489.01 | B | 1.8520 | 710.6 | 0.1 | timing+astrometry+rv | -336.2 | -1.3 / -336.6 / 0.0 | 0.020 |  | 709.8 |
| TIC436802660.01 | B | 1.5378 | 2375.7 | 0.3 | timing+astrometry | -332.8 | -0.0 / -333.7 / – | 0.020 | beyond_gaia_baseline | – |
| TIC420448703.01 | B | 1.1734 | 1532.1 | 0.5 | astrometry+rv | -332.0 | – / -334.2 / 0.0 | 0.020 |  | 1528.0 |
| TIC38686737.01 | B | 2.2471 | 13.6 | 0.5 | timing+astrometry+rv | -312.2 | 0.0 / -316.7 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC377390037.01 | B | 1.8052 | 1649.7 | 0.6 | timing+astrometry+rv | -311.7 | 0.0 / -314.3 / -0.0 | 0.020 |  | 1727.4 |
| TIC320913313.01 | B | 5.4726 | 51.1 | 0.8 | timing+astrometry+rv | -298.5 | 0.0 / -303.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC116380226.01 | B | 15.3227 | 1223.7 | 0.2 | astrometry+rv | -297.3 | – / -299.2 / -0.0 | 0.020 |  | 1237.9 |
| TIC158979332.01 | B | 1.5322 | 18.0 | 0.4 | timing+astrometry+rv | -294.0 | 0.0 / -298.7 / 0.0 | 0.020 |  | 2394.0 |
| TIC369334982.01 | B | 6.9590 | 1829.3 | 0.2 | timing+astrometry+rv | -290.1 | -0.5 / -292.0 / -0.0 | 0.020 |  | 1906.6 |
| TIC256775514.01 | B | 0.2977 | 296.8 | 0.3 | timing+astrometry+rv | -264.8 | 0.0 / -269.5 / 0.0 | 0.020 |  | – |
| TIC468162834.01 | B | 2.6221 | 1486.5 | 0.4 | timing+astrometry | -261.7 | -0.0 / -263.2 / – | 0.020 |  | 1459.1 |
| TIC428003183.01 | B | 0.7426 | 1823.4 | 0.5 | timing+astrometry+rv | -252.9 | -1.3 / -251.8 / -0.0 | 0.020 |  | 2636.1 |
| TIC126586580.01 | B | 3.9277 | 1527.5 | 0.5 | timing+astrometry | -246.5 | -0.6 / -246.0 / – | 0.020 |  | – |
| TIC365069916.01 | B | 6.3130 | 48.3 | 0.8 | astrometry+rv | -218.5 | – / -220.9 / 0.0 | 0.020 | e_grid_edge | 2449.2 |
| TIC415469752.01 | B | 42.6306 | 1751.2 | 0.5 | astrometry+rv | -207.3 | – / -209.6 / -0.0 | 0.020 |  | – |
| TIC259373684.01 | B | 21.6868 | 816.6 | 0.8 | timing+astrometry+rv | -203.1 | -0.0 / -206.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC57232909.01 | B | 3.4099 | 100.4 | 0.8 | timing+astrometry+rv | -202.5 | -0.0 / -205.5 / 0.0 | 0.020 | e_grid_edge | 3559.8 |
| TIC259470701.01 | B | 2.5430 | 1378.5 | 0.3 | timing+astrometry+rv | -202.2 | -0.7 / -203.4 / 0.0 | 0.020 |  | 1419.2 |
| TIC456307422.01 | B | 2.6124 | 1225.8 | 0.4 | timing+astrometry | -199.6 | -0.0 / -200.3 / – | 0.020 |  | 1231.9 |
| TIC319863494.01 | B | 5.1355 | 999.2 | 0.3 | astrometry+rv | -196.4 | – / -198.3 / -0.0 | 0.020 |  | 1021.4 |
| TIC41896812.01 | B | 1.2608 | 56.0 | 0.8 | timing+astrometry+rv | -196.0 | 0.0 / -199.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC388843945.01 | B | 2.2096 | 2204.0 | 0.2 | timing+astrometry+rv | -189.1 | -0.0 / -191.7 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC376606423.01 | B | 0.8547 | 22.6 | 0.1 | timing+rv | -183.2 | 0.0 / – / -185.8 | 0.020 |  | 22.6 |
| TIC2353789.01 | B | 1.8717 | 1894.1 | 0.5 | timing+astrometry+rv | -180.9 | -0.3 / -182.0 / 0.0 | 0.020 |  | 1574.5 |
| TIC60658382.01 | B | 7.7505 | 41.1 | 0.8 | astrometry+rv | -180.0 | – / -182.2 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC36729364.01 | B | 0.3275 | 766.0 | 0.5 | timing+astrometry+rv | -179.5 | 0.0 / -181.5 / -0.0 | 0.020 |  | 767.1 |
| TIC274700641.01 | B | 1.1813 | 1034.8 | 0.3 | timing+astrometry+rv | -176.9 | 0.0 / -179.8 / -0.0 | 0.020 |  | 1043.2 |
| TIC11002748.01 | B | 0.7787 | 1252.4 | 0.2 | timing+astrometry+rv | -176.8 | -0.1 / -178.6 / 0.0 | 0.020 |  | 1265.1 |
| TIC386431674.01 | B | 17.4804 | 160.2 | 0.8 | astrometry+rv | -176.1 | – / -178.4 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC35101462.01 | B | 4.1729 | 24.6 | 0.8 | timing+astrometry+rv | -173.9 | 0.0 / -177.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC139303531.01 | B | 0.5395 | 4.0 | 0.6 | timing+astrometry+rv | -165.9 | 0.0 / -169.5 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC149583965.01 | B | 0.4628 | 936.2 | 0.4 | timing+astrometry+rv | -164.3 | 0.0 / -166.2 / -0.0 | 0.020 |  | 927.4 |
| TIC299443090.01 | B | 1.1745 | 385.5 | 0.7 | timing+astrometry+rv | -156.2 | -0.0 / -157.0 / -0.0 | 0.020 |  | 384.9 |
| TIC434479378.01 | B | 1.5663 | 192.5 | 0.3 | timing+astrometry+rv | -152.7 | -0.0 / -153.6 / -0.0 | 0.020 |  | 190.6 |
| TIC288882010.01 | B | 2.5924 | 19.7 | 0.7 | timing+astrometry+rv | -148.9 | 0.0 / -152.7 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC291145873.01 | B | 3.2394 | 24.6 | 0.8 | timing+astrometry+rv | -148.5 | 0.0 / -150.0 / -0.3 | 0.020 | e_grid_edge | 2299.2 |
| TIC399814051.01 | B | 1.1024 | 1958.0 | 0.8 | timing+astrometry+rv | -148.2 | 0.0 / -151.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | 6545.8 |
| TIC170635351.01 | B | 11.7650 | 1791.3 | 0.4 | astrometry+rv | -146.7 | – / -148.5 / -0.0 | 0.020 | longer_than_data | 1960.1 |
| TIC201293780.01 | B | 0.9378 | 101.8 | 0.8 | timing+astrometry+rv | -145.4 | -0.8 / -144.2 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC219865181.01 | B | 1.1178 | 1412.3 | 0.6 | astrometry+rv | -142.3 | – / -143.1 / -0.0 | 0.020 |  | 1410.7 |
| TIC129810365.01 | B | 0.2923 | 100.5 | 0.2 | timing+astrometry+rv | -142.3 | -0.2 / -142.7 / 0.0 | 0.020 |  | 3676.2 |
| TIC284595199.01 | B | 3.4726 | 254.3 | 0.6 | timing+astrometry+rv | -142.0 | 0.0 / -145.4 / 0.0 | 0.020 |  | 255.0 |
| TIC407147727.01 | B | 0.5995 | 101.6 | 0.8 | timing+astrometry+rv | -141.1 | 0.0 / -143.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC304458680.01 | B | 1.0388 | 549.5 | 0.3 | timing+astrometry+rv | -140.8 | 0.0 / -143.4 / -0.0 | 0.020 |  | 547.4 |
| TIC409900613.01 | B | 2.2065 | 104.2 | 0.1 | timing+astrometry | -138.7 | 0.0 / -140.5 / – | 0.020 |  | 104.0 |
| TIC122707747.01 | B | 10.1650 | 1248.0 | 0.6 | timing+astrometry+rv | -137.0 | -0.0 / -138.3 / -0.6 | 0.020 |  | 1236.8 |
| TIC200282468.01 | B | 0.8520 | 1882.5 | 0.8 | timing+astrometry+rv | -130.5 | 0.0 / -133.9 / 0.0 | 0.020 | e_grid_edge | 3909.6 |
| TIC198109209.01 | B | 0.9582 | 1610.6 | 0.4 | timing+astrometry+rv | -128.3 | -0.0 / -130.6 / 0.0 | 0.020 |  | 1804.6 |
| TIC326815804.01 | B | 1.0428 | 515.1 | 0.0 | timing+astrometry | -122.1 | 0.0 / -124.0 / – | 0.020 |  | 509.8 |
| TIC21827849.01 | B | 0.9426 | 427.6 | 0.3 | timing+astrometry | -121.7 | 0.0 / -123.8 / – | 0.020 |  | 422.8 |
| TIC26543048.01 | B | 2.0053 | 12.1 | 0.8 | timing+astrometry+rv | -120.9 | -0.4 / -121.3 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC308751185.01 | B | 1.3617 | 7.7 | 0.4 | timing+astrometry+rv | -117.6 | 0.0 / -121.5 / 0.0 | 0.020 | alias_ambiguous | 2738.8 |
| TIC178857934.01 | B | 1.4267 | 939.8 | 0.7 | timing+astrometry+rv | -116.6 | 0.0 / -120.4 / 0.0 | 0.020 |  | 939.7 |
| TIC60979860.01 | B | 2.3870 | 17.9 | 0.8 | timing+astrometry+rv | -113.9 | 0.0 / -116.2 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC193627658.01 | B | 0.7872 | 1982.4 | 0.4 | timing+astrometry+rv | -113.8 | -0.1 / -115.2 / 0.0 | 0.020 | beyond_gaia_baseline | 3110.6 |
| TIC214198381.01 | B | 10.6817 | 1434.1 | 0.1 | astrometry+rv | -113.5 | – / -115.1 / -0.0 | 0.020 |  | 1552.1 |
| TIC164677806.01 | B | 2.2236 | 1612.5 | 0.5 | astrometry+rv | -110.7 | – / -112.3 / 0.0 | 0.020 |  | 1740.7 |
| TIC293066086.01 | B | 0.4654 | 7.9 | 0.8 | timing+astrometry+rv | -109.2 | 0.0 / -112.9 / 0.0 | 0.020 | e_grid_edge | – |
| TIC25226885.01 | B | 1.6321 | 10.5 | 0.6 | timing+astrometry+rv | -107.1 | -0.0 / -107.4 / -0.0 | 0.020 |  | 2586.3 |
| TIC253781040.01 | B | 0.2887 | 621.3 | 0.3 | timing+astrometry+rv | -106.3 | 0.0 / -108.2 / -0.0 | 0.020 |  | – |
| TIC265139391.01 | B | 3.5871 | 210.1 | 0.1 | timing+astrometry+rv | -106.2 | -0.0 / -109.1 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC395459736.01 | B | 3.6081 | 520.4 | 0.8 | astrometry+rv | -105.2 | – / -107.2 / 0.0 | 0.020 | e_grid_edge | 518.7 |
| TIC23753424.01 | B | 0.3456 | 136.9 | 0.0 | timing+astrometry+rv | -97.5 | 0.0 / -99.2 / 0.0 | 0.020 |  | 136.8 |
| TIC119058688.01 | B | 1.3480 | 12.6 | 0.8 | timing+astrometry+rv | -96.2 | -0.4 / -96.4 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC1450518.01 | B | 0.3337 | 629.2 | 0.5 | timing+astrometry+rv | -94.1 | 0.0 / -97.3 / 0.0 | 0.020 |  | 629.0 |
| TIC352951628.01 | B | 0.7071 | 101.4 | 0.4 | timing+astrometry+rv | -94.0 | 0.0 / -95.7 / -0.0 | 0.020 | gaia_acceleration | – |
| TIC468887783.01 | B | 4.5293 | 39.0 | 0.8 | timing+astrometry+rv | -93.2 | 0.0 / -95.5 / -0.0 | 0.020 | e_grid_edge | – |
| TIC260003467.01 | B | 2.6044 | 99.4 | 0.2 | timing+astrometry+rv | -92.7 | 0.0 / -96.3 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC370960295.01 | B | 1.0939 | 285.3 | 0.4 | timing+astrometry+rv | -91.9 | -0.0 / -93.4 / 0.0 | 0.020 |  | 285.1 |
| TIC389525208.01 | B | 6.7518 | 41.8 | 0.8 | astrometry+rv | -90.9 | – / -90.8 / -0.5 | 0.020 | e_grid_edge | 2252.6 |
| TIC114819301.01 | B | 9.7721 | 199.5 | 0.7 | astrometry+rv | -90.8 | – / -92.7 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC206462116.01 | B | 2.9673 | 17.2 | 0.8 | timing+astrometry+rv | -89.9 | 0.0 / -92.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC34107676.01 | B | 0.3401 | 13.5 | 0.8 | timing+astrometry+rv | -88.0 | 0.0 / -90.6 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC299032481.01 | B | 0.7769 | 19.7 | 0.8 | astrometry+rv | -87.7 | – / -89.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC286566392.01 | B | 1.4467 | 346.4 | 0.7 | timing+astrometry+rv | -84.2 | 0.0 / -86.9 / 0.0 | 0.020 |  | 348.6 |
| TIC219707463.01 | B | 4.5073 | 23.6 | 0.5 | timing+astrometry+rv | -83.3 | -1.1 / -83.8 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC259671983.01 | B | 1.8737 | 1393.2 | 0.8 | timing+astrometry+rv | -82.8 | -0.8 / -81.9 / -0.0 | 0.020 | e_grid_edge | 1443.7 |
| TIC254039358.01 | B | 1.4956 | 1361.4 | 0.7 | astrometry+rv | -79.7 | – / -80.6 / -0.0 | 0.020 |  | 1356.8 |
| TIC342332827.01 | B | 4.2254 | 954.4 | 0.3 | timing+astrometry | -79.5 | -0.0 / -80.0 / – | 0.020 |  | 949.8 |
| TIC16805617.01 | B | 8.4908 | 45.2 | 0.2 | astrometry+rv | -77.5 | – / -79.4 / 0.0 | 0.020 |  | 1903.2 |
| TIC428257299.01 | B | 0.6390 | 9.0 | 0.5 | timing+astrometry+rv | -74.0 | 0.0 / -77.2 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC229808144.01 | B | 11.6100 | 100.0 | 0.8 | timing+astrometry+rv | -73.1 | -0.0 / -74.1 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC67688552.01 | B | 1.4622 | 495.2 | 0.6 | timing+astrometry+rv | -71.7 | -1.0 / -71.8 / 0.0 | 0.020 |  | 495.1 |
| TIC179034615.01 | B | 0.6622 | 1510.5 | 0.1 | timing+astrometry | -71.5 | 0.0 / -73.3 / – | 0.020 |  | – |
| TIC176752680.01 | B | 1.5574 | 1660.1 | 0.5 | timing+astrometry+rv | -69.8 | -0.0 / -72.0 / 0.0 | 0.020 |  | 2582.1 |
| TIC138650903.01 | B | 2.5274 | 19.0 | 0.8 | timing+astrometry+rv | -68.5 | 0.0 / -71.5 / 0.0 | 0.020 | e_grid_edge | – |
| TIC270622440.01 | B | 2.4451 | 20.2 | 0.4 | timing+astrometry+rv | -65.9 | 0.0 / -67.5 / -0.0 | 0.020 |  | – |
| TIC199662929.01 | B | 2.2936 | 99.3 | 0.2 | timing+astrometry+rv | -64.1 | -0.2 / -65.1 / 0.0 | 0.020 |  | – |
| TIC332079835.01 | B | 6.9564 | 1198.2 | 0.6 | astrometry+rv | -63.9 | – / -65.1 / -0.0 | 0.020 |  | – |
| TIC405387285.01 | B | 0.9879 | 7.7 | 0.7 | astrometry+rv | -63.6 | – / 0.0 / -67.3 | 0.020 |  | – |
| TIC458859193.01 | B | 1.1499 | 7.7 | 0.8 | timing+astrometry | -60.9 | 0.0 / -62.7 / – | 0.020 | e_grid_edge | – |
| TIC319606464.01 | B | 1.4965 | 297.2 | 0.4 | timing+astrometry | -60.6 | 0.0 / -62.3 / – | 0.020 |  | 298.1 |
| TIC13070701.01 | B | 0.4141 | 5.5 | 0.8 | timing+astrometry+rv | -55.9 | 0.0 / -58.3 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC265274458.01 | B | 2.9978 | 57.5 | 0.2 | timing+astrometry+rv | -55.8 | -0.0 / -55.5 / -0.2 | 0.020 |  | 57.5 |
| TIC135085261.01 | B | 4.4866 | 27.2 | 0.8 | astrometry+rv | -55.8 | – / -56.6 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC219164808.01 | B | 3.3546 | 472.9 | 0.6 | timing+astrometry+rv | -55.5 | 0.0 / -57.6 / 0.0 | 0.020 |  | 469.9 |
| TIC191965113.01 | B | 20.8290 | 205.1 | 0.8 | astrometry+rv | -54.5 | – / -56.1 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1573.6 |
| TIC441694629.01 | B | 7.3300 | 99.3 | 0.7 | timing+astrometry+rv | -51.8 | -0.0 / -54.3 / 0.0 | 0.020 |  | – |
| TIC362104293.01 | B | 28.9625 | 262.4 | 0.8 | timing+astrometry+rv | -51.7 | -0.0 / -54.2 / -0.0 | 0.020 | e_grid_edge | – |
| TIC28359831.01 | B | 0.8905 | 19.7 | 0.3 | timing+astrometry+rv | -50.4 | 0.0 / -53.1 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC280206394.01 | B | 11.2366 | 1869.8 | 0.5 | astrometry+rv | -49.7 | – / -50.0 / -0.2 | 0.020 |  | 1503.4 |
| TIC322078735.01 | B | 0.7316 | 778.3 | 0.6 | timing+astrometry+rv | -48.8 | -0.1 / -48.7 / 0.0 | 0.020 |  | 772.0 |
| TIC452786194.01 | B | 1.0199 | 989.3 | 0.8 | timing+astrometry+rv | -48.6 | 0.0 / -49.7 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1020.0 |
| TIC117234769.01 | B | 2.0577 | 11.7 | 0.5 | timing+astrometry+rv | -48.4 | 0.0 / 0.0 / -52.8 | 0.020 | alias_ambiguous | – |
| TIC427385758.01 | B | 4.9088 | 1060.3 | 0.7 | timing+astrometry+rv | -47.0 | 0.0 / -48.5 / -0.0 | 0.020 |  | – |
| TIC251858265.01 | B | 1.0574 | 8.7 | 0.8 | timing+astrometry+rv | -45.2 | 0.0 / -47.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC201747686.01 | B | 1.3454 | 26.4 | 0.8 | timing+astrometry+rv | -45.0 | 0.0 / -47.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC71847068.01 | B | 2.5873 | 361.7 | 0.1 | timing+rv | -44.5 | 0.0 / – / -46.2 | 0.020 |  | – |
| TIC177057901.01 | B | 0.6847 | 60.4 | 0.8 | timing+astrometry+rv | -42.9 | 0.0 / -45.6 / 0.0 | 0.020 | e_grid_edge | – |
| TIC146539195.01 | B | 0.2802 | 795.7 | 0.8 | astrometry+rv | -42.0 | – / -43.6 / 0.0 | 0.020 | e_grid_edge | 778.3 |
| TIC27845677.01 | B | 33.1602 | 799.7 | 0.8 | astrometry+rv | -41.7 | – / -43.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC60657338.01 | B | 0.2997 | 32.3 | 0.6 | timing+astrometry+rv | -41.7 | -0.1 / 0.0 / -41.8 | 0.020 | alias_ambiguous | – |
| TIC364186197.01 | B | 4.4247 | 99.3 | 0.2 | timing+astrometry+rv | -41.7 | 0.0 / -43.9 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC458199516.01 | B | 3.0172 | 2297.9 | 0.2 | astrometry+rv | -36.7 | – / 0.0 / -39.8 | 0.020 | longer_than_data;beyond_gaia_baseline | – |
| TIC421714420.01 | B | 38.6544 | 254.0 | 0.4 | astrometry+rv | -36.5 | – / -37.9 / -0.0 | 0.020 |  | – |
| TIC143171265.01 | B | 1.1411 | 167.9 | 0.2 | timing+astrometry+rv | -36.5 | 0.0 / -35.7 / -1.1 | 0.020 |  | 167.8 |
| TIC164674435.01 | B | 1.7418 | 2343.5 | 0.3 | timing+astrometry+rv | -35.7 | 0.0 / -34.6 / -0.7 | 0.020 | beyond_gaia_baseline | – |
| TIC14709809.01 | B | 9.3911 | 749.9 | 0.1 | astrometry+rv | -35.1 | – / -0.2 / -36.4 | 0.020 |  | – |
| TIC186337556.01 | B | 0.5256 | 16.8 | 0.8 | astrometry+rv | -34.8 | – / -35.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC139378835.01 | B | 1.0295 | 13.1 | 0.8 | timing+astrometry+rv | -34.5 | 0.0 / -35.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 6009.4 |
| TIC388431711.01 | B | 3.7538 | 156.5 | 0.4 | timing+astrometry+rv | -33.7 | 0.0 / -36.2 / 0.0 | 0.020 |  | 156.6 |
| TIC233211759.01 | B | 100.2057 | 1859.5 | 0.2 | astrometry+rv | -33.2 | – / -34.0 / -0.4 | 0.020 |  | – |
| TIC440657189.01 | B | 0.2601 | 336.2 | 0.8 | astrometry+rv | -32.9 | – / -33.8 / 0.0 | 0.020 | e_grid_edge | 332.9 |
| TIC441794509.01 | B | 14.0063 | 2587.4 | 0.4 | timing+astrometry+rv | -32.0 | -1.1 / -32.3 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC219765652.01 | B | 0.6660 | 99.0 | 0.1 | timing+astrometry+rv | -32.0 | 0.0 / -34.2 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC301160638.01 | B | 16.0184 | 82.0 | 0.8 | astrometry+rv | -31.4 | – / -31.6 / -0.2 | 0.020 | e_grid_edge | – |
| TIC273778807.01 | B | 1.1109 | 2453.9 | 0.8 | timing+astrometry+rv | -30.9 | -0.3 / -30.9 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | 2162.9 |
| TIC257648522.01 | B | 2.6949 | 25.2 | 0.8 | timing+astrometry+rv | -30.1 | 0.0 / -32.9 / 0.0 | 0.020 | e_grid_edge | – |
| TIC303909865.01 | B | 2.1267 | 3000.0 | 0.3 | timing+astrometry+rv | -29.9 | -0.0 / -27.9 / -0.8 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC392909786.01 | B | 0.2038 | 82.7 | 0.8 | timing+astrometry+rv | -29.6 | 0.0 / -29.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC291651765.01 | B | 0.8274 | 2622.6 | 0.2 | timing+astrometry+rv | -29.5 | 0.0 / -31.0 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC407584737.01 | B | 5.6506 | 1899.3 | 0.6 | timing+astrometry+rv | -28.8 | -0.0 / -30.2 / 0.0 | 0.020 | alias_ambiguous | 1562.1 |
| TIC254258206.01 | B | 8.0195 | 41.0 | 0.2 | astrometry+rv | -28.7 | – / -29.8 / -0.0 | 0.020 | alias_ambiguous | 1890.2 |
| TIC159202185.01 | B | 0.2836 | 16.0 | 0.5 | timing+astrometry+rv | -28.0 | 0.0 / -25.9 / -0.8 | 0.020 |  | – |
| TIC445921773.01 | B | 2.4303 | 13.5 | 0.8 | timing+astrometry+rv | -27.7 | 0.0 / -27.6 / -0.4 | 0.020 | e_grid_edge | – |
| TIC300161053.01 | B | 13.3068 | 99.3 | 0.2 | timing+astrometry+rv | -27.6 | -0.0 / -29.8 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC458842028.01 | B | 7.7125 | 1164.9 | 0.5 | timing+astrometry+rv | -26.4 | 0.0 / -28.9 / 0.0 | 0.020 |  | 1165.8 |
| TIC410418820.01 | B | 8.5691 | 99.5 | 0.3 | timing+astrometry+rv | -26.2 | 0.0 / -27.8 / -0.0 | 0.020 | gaia_acceleration | – |
| TIC73884611.01 | B | 1.6396 | 521.7 | 0.7 | timing+astrometry+rv | -25.6 | 0.0 / -0.0 / -27.5 | 0.020 | alias_ambiguous | – |
| TIC177417406.01 | B | 1.9578 | 25.0 | 0.4 | timing+astrometry+rv | -25.2 | 0.0 / -26.9 / -0.0 | 0.020 |  | – |
| TIC323292655.01 | B | 1.6699 | 99.9 | 0.1 | timing+astrometry+rv | -24.7 | 0.0 / -26.2 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC293689267.01 | B | 14.8408 | 100.6 | 0.5 | astrometry+rv | -24.5 | – / -25.8 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC437242640.01 | B | 8.6354 | 3000.0 | 0.3 | timing+astrometry+rv | -24.2 | 0.0 / -26.4 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC16728252.01 | B | 4.8524 | 1533.2 | 0.7 | timing+astrometry+rv | -24.0 | 0.0 / -26.2 / 0.0 | 0.020 |  | – |
| TIC144440290.01 | B | 15.0147 | 468.9 | 0.5 | astrometry+rv | -23.2 | – / -24.7 / 0.0 | 0.020 |  | – |
| TIC350618622.01 | B | 52.9785 | 891.5 | 0.8 | timing+astrometry+rv | -21.6 | -0.0 / -23.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC353871287.01 | B | 3.1756 | 1748.8 | 0.8 | timing+astrometry+rv | -21.3 | -0.4 / -19.1 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | 2424.9 |
| TIC219403686.01 | B | 0.7602 | 1111.9 | 0.4 | timing+rv | -21.2 | 0.0 / – / -21.8 | 0.020 |  | 1121.8 |
| TIC301741193.01 | B | 6.8574 | 3000.0 | 0.4 | astrometry+rv | -21.1 | – / -22.5 / 0.0 | 0.020 | longer_than_data;beyond_gaia_baseline;gaia_acceleration | – |
| TIC308015513.01 | B | 4.3257 | 44.0 | 0.8 | timing+astrometry+rv | -20.5 | 0.0 / -22.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC270219706.01 | B | 0.5132 | 4.5 | 0.8 | astrometry+rv | -19.8 | – / -21.2 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC202291965.01 | B | 1.5297 | 13.0 | 0.8 | timing+astrometry+rv | -19.3 | 0.0 / -21.6 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC1449640.01 | B | 3.5018 | 25.1 | 0.3 | timing+astrometry+rv | -19.1 | 0.0 / -20.1 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC262758522.01 | B | 12.3238 | 205.4 | 0.8 | astrometry+rv | -18.4 | – / -19.5 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC96106862.01 | B | 5.3798 | 50.0 | 0.8 | timing+astrometry+rv | -18.3 | 0.0 / -20.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC164554097.01 | B | 9.7266 | 99.9 | 0.1 | timing+astrometry+rv | -18.2 | 0.0 / -20.7 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC138171285.01 | B | 21.4976 | 384.5 | 0.8 | astrometry+rv | -17.8 | – / -18.5 / -0.0 | 0.020 | e_grid_edge | – |
| TIC196433833.01 | B | 23.8403 | 330.9 | 0.8 | astrometry+rv | -17.6 | – / -17.0 / -0.9 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC446872386.01 | B | 13.0807 | 1744.3 | 0.6 | timing+astrometry+rv | -17.5 | -0.6 / -17.9 / 0.0 | 0.020 |  | – |
| TIC34145330.01 | B | 0.6405 | 5.5 | 0.8 | timing+astrometry+rv | -17.1 | 0.0 / -19.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC286355915.01 | B | 4.0767 | 129.2 | 0.1 | timing+astrometry+rv | -17.0 | -0.0 / -18.2 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC286923464.01 | B | 6.1350 | 2564.0 | 0.3 | timing+astrometry+rv | -16.4 | -0.0 / -16.6 / -0.1 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC423387084.01 | B | 0.7408 | 4.3 | 0.2 | timing+astrometry+rv | -15.7 | -0.0 / -12.8 / -0.9 | 0.039 | alias_ambiguous | 2502.5 |
| TIC117516791.01 | B | 19.4501 | 2716.3 | 0.8 | astrometry+rv | -15.6 | – / -16.5 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline;gaia_acceleration | – |
| TIC121122016.01 | B | 13.9955 | 100.7 | 0.6 | timing+astrometry+rv | -15.6 | 0.0 / -18.1 / 0.0 | 0.020 |  | – |
| TIC367448265.01 | B | 1.8655 | 226.4 | 0.8 | timing+astrometry+rv | -14.6 | 0.0 / -14.8 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC300293197.01 | B | 13.1176 | 67.4 | 0.4 | timing+rv | -14.5 | 0.0 / – / -16.1 | 0.020 |  | – |
| TIC58018570.01 | B | 2.0297 | 10.4 | 0.3 | timing+astrometry+rv | -14.1 | 0.0 / -15.7 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC157999789.01 | B | 26.1409 | 153.9 | 0.8 | timing+astrometry+rv | -13.7 | -0.0 / -14.6 / -0.1 | 0.020 | e_grid_edge | – |
| TIC142262969.01 | B | 15.5149 | 163.2 | 0.8 | astrometry+rv | -13.4 | – / -14.3 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC142852841.01 | B | 3.4208 | 204.9 | 0.8 | timing+astrometry+rv | -13.1 | -0.0 / -13.6 / 0.0 | 0.039 | e_grid_edge | – |
| TIC451211626.01 | B | 2.4527 | 1737.2 | 0.4 | timing+astrometry | -13.1 | 0.0 / -13.9 / – | 0.020 | gaia_acceleration | – |
| TIC8669966.01 | B | 3.3943 | 1099.5 | 0.8 | timing+astrometry+rv | -12.3 | 0.0 / -13.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1138.0 |
| TIC290170195.01 | B | 0.2089 | 4.0 | 0.3 | astrometry+rv | -12.0 | – / -11.0 / -0.0 | 0.020 | alias_ambiguous | 6066.1 |
| TIC230050959.01 | B | 2.2345 | 3000.0 | 0.4 | astrometry+rv | -11.9 | – / -13.2 / 0.0 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | – |
| TIC63126950.01 | B | 30.2993 | 455.6 | 0.8 | astrometry+rv | -11.8 | – / -12.2 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC454855280.01 | B | 7.9614 | 100.0 | 0.8 | timing+astrometry+rv | -11.7 | -0.0 / -13.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC93053299.01 | B | 0.4111 | 1478.3 | 0.8 | timing+astrometry+rv | -11.7 | -0.0 / -11.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2031.6 |
| TIC396170777.01 | B | 6.5656 | 43.1 | 0.4 | timing+astrometry+rv | -11.5 | 0.0 / -13.3 / 0.0 | 0.020 |  | – |
| TIC269701147.01 | B | 8.8803 | 1818.2 | 0.3 | timing+astrometry+rv | -11.3 | -0.0 / -13.1 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC197887879.01 | B | 14.5286 | 255.6 | 0.8 | astrometry+rv | -11.2 | – / -11.8 / -0.0 | 0.020 | e_grid_edge | – |
| TIC10467747.01 | B | 0.3026 | 2.1 | 0.8 | timing+astrometry+rv | -11.0 | -0.1 / -10.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC270517432.01 | B | 33.8466 | 228.0 | 0.8 | astrometry+rv | -10.8 | – / -11.6 / -0.0 | 0.020 | e_grid_edge | – |
| TIC267195931.01 | B | 4.3702 | 78.0 | 0.3 | timing+rv | -10.2 | 0.0 / – / -11.5 | 0.039 |  | – |
| TIC136317809.01 | B | 2.7912 | 38.7 | 0.2 | timing+rv | -10.0 | 0.0 / – / -11.4 | 0.020 |  | – |
| TIC356978132.01 | B | 60.1841 | 872.5 | 0.8 | astrometry+rv | -10.0 | – / -10.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC259006174.01 | B | 1.9396 | 1350.8 | 0.5 | timing+astrometry+rv | -9.6 | 0.0 / -10.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC9033144.01 | B | 14.1451 | 105.3 | 0.7 | astrometry+rv | -9.6 | – / -10.0 / -0.0 | 0.020 |  | – |
| TIC258389327.01 | B | 26.5457 | 172.6 | 0.8 | timing+astrometry+rv | -9.4 | -0.0 / -10.3 / -0.0 | 0.020 | e_grid_edge | – |
| TIC28051929.01 | B | 13.6356 | 160.7 | 0.8 | astrometry+rv | -9.2 | – / -8.5 / -0.6 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC199688472.01 | B | 1.4412 | 1397.6 | 0.3 | timing+rv | -9.2 | 0.0 / – / -10.4 | 0.020 | alias_ambiguous | 1466.3 |
| TIC459809633.01 | B | 0.5095 | 6.7 | 0.6 | timing+astrometry | -9.0 | -0.0 / -8.0 / – | 0.020 | alias_ambiguous | – |
| TIC268766053.01 | B | 6.6197 | 1436.3 | 0.7 | timing+astrometry+rv | -8.7 | -0.0 / -10.3 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC365070128.01 | B | 7.2515 | 41.6 | 0.7 | astrometry+rv | -8.6 | – / -9.8 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC312102715.01 | B | 0.9937 | 767.4 | 0.8 | timing+astrometry | -8.6 | 0.0 / -9.7 / – | 0.020 | e_grid_edge;alias_ambiguous | 765.5 |
| TIC24935204.01 | B | 13.4448 | 2101.8 | 0.8 | astrometry+rv | -8.6 | – / -9.4 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline | – |
| TIC311183180.01 | B | 13.2498 | 147.0 | 0.4 | astrometry+rv | -8.5 | – / -7.2 / -1.2 | 0.020 | alias_ambiguous | – |
| TIC1003831.01 | B | 1.6511 | 23.8 | 0.7 | astrometry+rv | -8.5 | – / -8.9 / -0.0 | 0.020 |  | – |
| TIC122446076.01 | B | 1.5195 | 100.6 | 0.8 | timing+astrometry+rv | -8.5 | 0.0 / -10.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC394881270.01 | B | 4.8304 | 805.8 | 0.8 | timing+astrometry | -8.5 | -0.8 / -6.8 / – | 0.020 | e_grid_edge | – |
| TIC453012065.01 | B | 13.4476 | 1142.7 | 0.6 | astrometry+rv | -8.4 | – / -7.6 / -0.7 | 0.020 | alias_ambiguous | – |
| TIC162035117.01 | B | 13.1500 | 199.6 | 0.8 | astrometry+rv | -8.3 | – / -8.8 / -0.0 | 0.020 | e_grid_edge | – |
| TIC120896927.01 | B | 4.7580 | 58.7 | 0.8 | timing+astrometry+rv | -8.2 | -0.0 / -8.3 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC11286209.01 | B | 1.1909 | 9.9 | 0.8 | timing+astrometry+rv | -8.1 | -0.0 / -6.2 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC88118399.01 | B | 0.2478 | 58.5 | 0.3 | timing+astrometry+rv | -8.0 | -0.7 / -0.0 / -4.2 | 0.020 |  | 8.3 |
| TIC307433122.01 | B | 27.8514 | 238.4 | 0.6 | timing+astrometry+rv | -8.0 | -0.0 / -9.4 / -0.0 | 0.020 |  | – |
| TIC174757717.01 | B | 8.6399 | 455.7 | 0.8 | astrometry+rv | -7.9 | – / -8.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC231860752.01 | B | 1.9596 | 23.8 | 0.3 | timing+astrometry+rv | -7.8 | -0.0 / -6.8 / -0.1 | 0.020 | alias_ambiguous | – |
| TIC458479571.01 | B | 36.6020 | 224.1 | 0.8 | timing+astrometry+rv | -7.7 | -0.0 / -9.4 / -0.0 | 0.020 | e_grid_edge | – |
| TIC307084982.01 | B | 19.2687 | 741.5 | 0.8 | timing+astrometry+rv | -7.7 | 0.0 / -9.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC137136194.01 | B | 3.1307 | 367.4 | 0.2 | timing+rv | -7.7 | 0.0 / – / -8.9 | 0.039 | alias_ambiguous | – |
| TIC64366964.01 | B | 4.4594 | 1660.4 | 0.5 | timing+astrometry+rv | -7.6 | 0.0 / -8.3 / -0.0 | 0.020 |  | 1602.7 |
| TIC229864787.01 | B | 0.6510 | 4.7 | 0.3 | timing+astrometry+rv | -7.5 | 0.0 / -6.9 / 0.0 | 0.039 | alias_ambiguous | 6.5 |
| TIC342010156.01 | B | 7.9603 | 81.2 | 0.8 | astrometry+rv | -7.4 | – / -8.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC322650462.01 | B | 0.9792 | 46.3 | 0.1 | astrometry+rv | -7.4 | – / 0.0 / -8.5 | 0.020 |  | – |
| TIC303427297.01 | B | 4.2967 | 68.7 | 0.8 | timing+rv | -7.2 | 0.0 / – / -8.4 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC165976940.01 | B | 5.9390 | 42.5 | 0.8 | astrometry+rv | -7.2 | – / -5.8 / -0.8 | 0.020 | e_grid_edge | – |
| TIC407824089.01 | B | 17.9449 | 196.9 | 0.8 | timing+astrometry+rv | -6.9 | -0.0 / -6.3 / -0.3 | 0.020 | e_grid_edge | – |
| TIC176874060.01 | B | 8.7299 | 52.9 | 0.4 | timing+astrometry+rv | -6.8 | -1.2 / -0.8 / -3.6 | 0.020 | alias_ambiguous | – |
| TIC283390331.01 | B | 1.7801 | 20.0 | 0.8 | timing+astrometry+rv | -6.8 | -0.0 / -7.1 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC266845051.01 | B | 1.4697 | 9.9 | 0.8 | timing+astrometry+rv | -6.8 | -0.2 / -6.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1905.4 |
| TIC255806138.01 | B | 23.8271 | 129.3 | 0.8 | astrometry+rv | -6.8 | – / -7.6 / -0.0 | 0.020 | e_grid_edge | – |
| TIC350141132.01 | B | 4.6089 | 32.1 | 0.7 | astrometry+rv | -6.6 | – / -0.7 / -5.6 | 0.039 | alias_ambiguous | – |
| TIC27112021.01 | B | 0.4080 | 3000.0 | 0.7 | timing+rv | -6.5 | 0.0 / – / -7.8 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | – |
| TIC173077938.01 | B | 0.6485 | 11.6 | 0.8 | timing+astrometry+rv | -6.3 | -0.0 / -3.3 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | 10.6 |
| TIC248074315.01 | B | 15.7232 | 163.7 | 0.8 | astrometry+rv | -6.2 | – / -6.3 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC257691369.01 | B | 85.8516 | 1833.1 | 0.4 | astrometry+rv | -6.0 | – / -6.0 / -0.5 | 0.020 | gaia_acceleration | – |
| TIC138333980.01 | B | 17.8883 | 330.0 | 0.8 | astrometry+rv | -6.0 | – / -6.2 / -0.0 | 0.020 | e_grid_edge | – |
| TIC382067804.01 | B | 26.1313 | 933.5 | 0.7 | timing+astrometry+rv | -6.0 | -0.0 / -5.2 / -0.7 | 0.020 | alias_ambiguous | – |
| TIC193994472.01 | B | 6.3517 | 100.8 | 0.8 | timing+astrometry+rv | -5.9 | -0.9 / -4.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC4247738.01 | B | 1.3023 | 1948.7 | 0.8 | timing+astrometry | -5.9 | -0.0 / -5.2 / – | 0.020 | e_grid_edge;beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | – |
| TIC13062697.01 | B | 4.8427 | 24.8 | 0.2 | astrometry+rv | -5.9 | – / -0.1 / -5.8 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC1129452.01 | B | 0.7140 | 57.5 | 0.8 | timing+astrometry+rv | -5.8 | -0.0 / -0.0 / -4.6 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC101547609.01 | B | 21.4543 | 109.4 | 0.8 | astrometry+rv | -5.7 | – / -6.2 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC25354620.01 | B | 5.0234 | 56.5 | 0.4 | astrometry+rv | -5.6 | – / -0.0 / -6.8 | 0.020 | alias_ambiguous | – |
| TIC407661994.01 | B | 25.1116 | 392.3 | 0.4 | timing+astrometry+rv | -5.6 | -0.0 / -0.0 / -6.7 | 0.039 |  | – |
| TIC120893542.01 | B | 11.2580 | 334.3 | 0.8 | timing+astrometry+rv | -5.5 | 0.0 / -5.7 / -0.2 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC272532173.01 | B | 3.2740 | 2170.1 | 0.6 | timing+astrometry+rv | -5.5 | 0.0 / -5.1 / -0.3 | 0.020 | beyond_gaia_baseline | – |
| TIC319558164.01 | B | 8.9799 | 103.0 | 0.7 | timing+astrometry+rv | -5.4 | -0.0 / -4.9 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC89045042.01 | B | 12.6428 | 1293.7 | 0.8 | timing+astrometry+rv | -5.4 | -0.4 / -4.5 / -0.0 | 0.020 | e_grid_edge | – |
| TIC396059992.01 | B | 9.1022 | 71.9 | 0.8 | astrometry+rv | -5.4 | – / -5.8 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC425206121.01 | B | 4.6117 | 111.7 | 0.8 | astrometry+rv | -5.3 | – / -4.8 / -0.1 | 0.039 | e_grid_edge;alias_ambiguous | 359.0 |
| TIC97833468.01 | B | 2.2836 | 12.6 | 0.4 | timing+astrometry+rv | -5.2 | 0.0 / -0.0 / -6.4 | 0.020 | alias_ambiguous | – |
| TIC356641568.01 | B | 11.4955 | 1528.1 | 0.7 | astrometry+rv | -5.0 | – / -0.1 / -5.3 | 0.020 | alias_ambiguous | – |
| TIC391550834.01 | B | 3.6017 | 19.1 | 0.2 | astrometry+rv | -5.0 | – / -4.0 / -0.3 | 0.020 | alias_ambiguous | – |
| TIC57297550.01 | B | 0.3822 | 16.7 | 0.5 | timing+astrometry+rv | -4.9 | -0.2 / -1.6 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | 281.3 |
| TIC279537689.01 | B | 11.5709 | 229.3 | 0.8 | astrometry+rv | -4.9 | – / -4.4 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC271773721.01 | B | 21.5705 | 235.6 | 0.8 | astrometry+rv | -4.8 | – / -4.9 / -0.1 | 0.020 | e_grid_edge | – |
| TIC138857475.01 | B | 12.9378 | 70.4 | 0.8 | astrometry+rv | -4.7 | – / -5.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC422920321.01 | B | 30.8483 | 269.3 | 0.8 | astrometry+rv | -4.7 | – / -4.1 / -0.7 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC281948821.01 | B | 0.1121 | 1.4 | 0.2 | timing+astrometry | -4.7 | 0.0 / -5.5 / – | 0.020 |  | – |
| TIC233282561.01 | B | 1.6028 | 17.4 | 0.8 | timing+astrometry+rv | -4.6 | -1.1 / 0.0 / -3.2 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC443055162.01 | B | 8.1676 | 60.6 | 0.8 | astrometry+rv | -4.6 | – / -5.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC317839169.01 | B | 4.6689 | 72.2 | 0.4 | timing+astrometry+rv | -4.5 | -0.1 / -1.5 / -1.3 | 0.039 | alias_ambiguous | – |
| TIC461662295.01 | B | 20.5446 | 116.7 | 0.5 | astrometry+rv | -4.5 | – / -3.3 / -1.1 | 0.020 |  | – |
| TIC19271382.01 | B | 2.5883 | 34.8 | 0.8 | timing+astrometry+rv | -4.5 | -0.0 / -5.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC288507910.01 | B | 16.6955 | 1817.3 | 0.4 | timing+astrometry+rv | -4.5 | 0.0 / -4.9 / -0.1 | 0.039 | gaia_acceleration;alias_ambiguous | – |
| TIC103573024.01 | B | 21.5566 | 2290.6 | 0.8 | astrometry+rv | -4.4 | – / -4.6 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline | – |
| TIC379783522.01 | B | 2.4501 | 33.0 | 0.7 | timing+rv | -4.4 | 0.0 / – / -5.6 | 0.020 | alias_ambiguous | – |
| TIC420962954.01 | B | 0.9970 | 143.8 | 0.2 | timing+astrometry+rv | -4.3 | -0.0 / 0.0 / -5.4 | 0.039 | alias_ambiguous | – |
| TIC343667351.01 | B | 1.5422 | 14.3 | 0.8 | timing+astrometry+rv | -4.3 | 0.0 / -2.6 / -1.2 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC92594505.01 | B | 22.8700 | 689.4 | 0.8 | astrometry+rv | -4.2 | – / -1.2 / -3.1 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC165470014.01 | B | 18.9510 | 390.1 | 0.8 | astrometry+rv | -3.9 | – / -4.3 / -0.0 | 0.039 | e_grid_edge | – |
| TIC343127696.01 | B | 4.6723 | 24.9 | 0.8 | timing+astrometry | -3.9 | 0.0 / -4.7 / – | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC362043085.01 | B | 6.8616 | 55.8 | 0.7 | astrometry+rv | -3.8 | – / -3.8 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC302668828.01 | B | 5.5076 | 191.9 | 0.8 | timing+astrometry+rv | -3.8 | -0.0 / -4.4 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC286169068.01 | B | 0.4146 | 295.1 | 0.4 | timing+astrometry+rv | -3.8 | -0.7 / 0.0 / -2.4 | 0.020 | alias_ambiguous | – |
| TIC56912737.01 | B | 20.6830 | 151.8 | 0.8 | astrometry+rv | -3.7 | – / -4.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC296780789.01 | B | 13.5773 | 83.6 | 0.8 | astrometry+rv | -3.7 | – / -4.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC441422527.01 | B | 2.9363 | 16.8 | 0.7 | astrometry+rv | -3.7 | – / -1.7 / -1.1 | 0.020 | alias_ambiguous | – |
| TIC117978580.01 | B | 0.5273 | 6.1 | 0.6 | timing+astrometry+rv | -3.7 | -0.8 / 0.0 / -1.4 | 0.020 | alias_ambiguous | – |
| TIC13068361.01 | B | 0.3074 | 9.6 | 0.8 | astrometry+rv | -3.6 | – / -4.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC347448707.01 | B | 2.1996 | 16.1 | 0.2 | timing+astrometry+rv | -3.6 | 0.0 / 0.0 / -6.2 | 0.039 | alias_ambiguous | – |
| TIC157018051.01 | B | 15.0821 | 114.0 | 0.8 | astrometry+rv | -3.5 | – / -3.3 / -0.1 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC252791409.01 | B | 17.9412 | 509.1 | 0.7 | astrometry+rv | -3.4 | – / -0.3 / -3.3 | 0.020 | alias_ambiguous | – |
| TIC146344020.01 | B | 2.4918 | 16.2 | 0.8 | timing+astrometry+rv | -3.2 | -0.2 / 0.0 / -2.9 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC401926767.01 | B | 13.6019 | 69.7 | 0.8 | astrometry+rv | -3.2 | – / -2.6 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC35349987.01 | B | 42.9560 | 1596.4 | 0.8 | astrometry+rv | -3.2 | – / -4.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC186942457.01 | B | 12.7864 | 99.6 | 0.8 | astrometry+rv | -3.1 | – / -2.6 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC53059882.01 | B | 8.9582 | 63.6 | 0.8 | timing+rv | -3.1 | -0.0 / – / -3.8 | 0.020 | e_grid_edge | – |
| TIC52924466.01 | B | 37.2683 | 192.9 | 0.8 | astrometry+rv | -3.1 | – / -3.6 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC157774304.01 | B | 11.7851 | 238.2 | 0.4 | astrometry+rv | -3.1 | – / -0.0 / -3.4 | 0.020 | alias_ambiguous | – |
| TIC252914221.01 | B | 19.5472 | 3000.0 | 0.5 | astrometry+rv | -3.1 | – / -1.2 / -1.7 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | – |
| TIC434106760.01 | T | 0.2806 | 1870.0 | 0.3 | timing+astrometry+rv | -19628.2 | -19637.9 / 0.0 / -0.0 | 0.020 |  | – |
| TIC374828411.01 | T | 0.2829 | 340.0 | 0.7 | timing+astrometry+rv | -13714.1 | -13723.4 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC52368472.01 | T | 0.3260 | 347.8 | 0.4 | timing+astrometry+rv | -6115.1 | -6126.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC389728831.01 | T | 0.2609 | 309.7 | 0.4 | timing+astrometry+rv | -5610.9 | -5619.8 / 0.0 / -0.0 | 0.020 |  | – |
| TIC419994778.01 | T | 0.4307 | 373.5 | 0.8 | timing+astrometry+rv | -4486.3 | -4496.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 5.9 |
| TIC401626459.01 | T | 1.5120 | 487.1 | 0.5 | timing+astrometry+rv | -3104.1 | -3112.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC299156852.01 | T | 0.7451 | 1225.9 | 0.5 | timing+astrometry+rv | -2423.2 | -2432.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC67686556.01 | T | 0.3216 | 123.2 | 0.8 | timing+astrometry+rv | -2247.7 | -2255.0 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC124604724.01 | T | 0.1169 | 367.3 | 0.8 | timing+astrometry | -2111.5 | -2118.0 / 0.0 / – | 0.020 | e_grid_edge | – |
| TIC279481568.01 | T | 0.3165 | 1291.0 | 0.6 | timing+astrometry+rv | -2038.1 | -2047.4 / 0.0 / 0.0 | 0.020 |  | – |
| TIC167722431.01 | T | 0.5412 | 1778.7 | 0.3 | timing+astrometry+rv | -1987.6 | -1997.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC16617827.01 | T | 0.2906 | 315.4 | 0.8 | timing+astrometry+rv | -1955.7 | -1963.3 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC193538686.01 | T | 0.4050 | 158.6 | 0.4 | timing+astrometry+rv | -1953.5 | -1961.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC260162199.01 | T | 0.2681 | 430.2 | 0.3 | timing+rv | -1795.7 | -1798.4 / – / 0.0 | 0.020 |  | – |
| TIC137687487.01 | T | 0.5135 | 506.8 | 0.6 | timing+astrometry+rv | -1769.6 | -1777.3 / 0.0 / 0.0 | 0.020 |  | – |
| TIC323442776.01 | T | 1.1494 | 567.7 | 0.2 | timing+rv | -1640.5 | -1643.6 / – / 0.0 | 0.020 |  | – |
| TIC175458611.01 | T | 0.3360 | 708.4 | 0.2 | timing+astrometry+rv | -1572.8 | -1581.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC356896561.01 | T | 2.2534 | 476.1 | 0.3 | timing+rv | -1359.3 | -1362.6 / – / 0.0 | 0.020 |  | – |
| TIC198408416.01 | T | 0.3647 | 1143.5 | 0.8 | timing+astrometry+rv | -1291.0 | -1299.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC303833577.01 | T | 0.2785 | 722.7 | 0.4 | timing+astrometry+rv | -1134.4 | -1141.2 / 0.0 / -0.0 | 0.020 |  | – |
| TIC367681735.01 | T | 0.2568 | 492.4 | 0.3 | timing+astrometry+rv | -1114.2 | -1123.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC158565141.01 | T | 0.2752 | 640.8 | 0.1 | timing+astrometry+rv | -1085.8 | -1093.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC436592342.01 | T | 4.4220 | 1791.4 | 0.7 | timing+rv | -1027.9 | -1030.3 / – / -0.0 | 0.020 |  | – |
| TIC198388252.01 | T | 0.3952 | 574.6 | 0.8 | timing+astrometry+rv | -1027.7 | -1035.4 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC77209028.01 | T | 1.1385 | 201.3 | 0.6 | timing+rv | -967.8 | -970.9 / – / 0.0 | 0.039 | alias_ambiguous | – |
| TIC409469477.01 | T | 0.6805 | 3.5 | 0.8 | timing+astrometry+rv | -897.0 | -903.1 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC436660156.01 | T | 0.4150 | 2303.8 | 0.8 | timing+astrometry+rv | -891.7 | -899.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC404854539.01 | T | 0.3622 | 1873.0 | 0.4 | timing+rv | -891.5 | -894.7 / – / 0.0 | 0.020 |  | – |
| TIC388179896.01 | T | 0.3098 | 309.8 | 0.8 | timing+astrometry+rv | -672.6 | -680.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC73455146.01 | T | 0.6694 | 180.6 | 0.3 | timing+astrometry+rv | -669.5 | -677.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC289969374.01 | T | 0.2559 | 1012.5 | 0.6 | timing+astrometry+rv | -661.3 | -669.6 / 0.0 / 0.0 | 0.020 |  | – |
| TIC256298934.01 | T | 0.5225 | 1218.4 | 0.6 | timing+astrometry+rv | -627.9 | -636.4 / 0.0 / 0.0 | 0.020 |  | – |
| TIC141606986.01 | T | 0.3438 | 615.1 | 0.8 | timing+astrometry+rv | -620.2 | -628.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC224605072.01 | T | 0.6649 | 1137.3 | 0.5 | timing+astrometry+rv | -612.3 | -619.8 / 0.0 / 0.0 | 0.020 |  | – |
| TIC237915523.01 | T | 0.3323 | 2310.3 | 0.7 | timing+astrometry+rv | -606.1 | -613.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC441734144.01 | T | 0.3254 | 1137.9 | 0.8 | timing+astrometry+rv | -587.6 | -594.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC124205037.01 | T | 0.3327 | 244.3 | 0.8 | timing+astrometry+rv | -583.7 | -591.0 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC158389967.01 | T | 0.3927 | 390.8 | 0.1 | timing+astrometry+rv | -561.5 | -566.6 / -0.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC441764197.01 | T | 0.2729 | 347.3 | 0.7 | timing+astrometry | -554.3 | -559.7 / 0.0 / – | 0.020 |  | – |
| TIC219244444.01 | T | 0.3037 | 1636.6 | 0.8 | timing+astrometry | -541.2 | -545.3 / 0.0 / – | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC393978805.01 | T | 0.4218 | 122.1 | 0.2 | timing+rv | -540.3 | -543.2 / – / 0.0 | 0.020 |  | – |
| TIC166660531.01 | T | 0.3432 | 96.5 | 0.2 | timing+astrometry+rv | -539.8 | -548.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC230478637.01 | T | 0.6677 | 582.6 | 0.8 | timing+astrometry+rv | -521.5 | -529.2 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC198313291.01 | T | 0.3067 | 556.8 | 0.6 | timing+astrometry+rv | -511.7 | -517.7 / 0.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC140757590.01 | T | 0.4184 | 588.3 | 0.1 | timing+astrometry+rv | -508.2 | -516.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC159510983.01 | T | 0.3243 | 350.4 | 0.5 | timing+astrometry+rv | -506.4 | -513.7 / 0.0 / 0.0 | 0.020 |  | – |
| TIC417118871.01 | T | 0.2822 | 1184.5 | 0.3 | timing+astrometry+rv | -483.0 | -489.5 / 0.0 / 0.0 | 0.020 |  | – |
| TIC179244391.01 | T | 0.2855 | 303.6 | 0.7 | timing+astrometry+rv | -465.2 | -471.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC165458777.01 | T | 0.2927 | 600.2 | 0.5 | timing+astrometry+rv | -458.0 | -465.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC146879345.01 | T | 3.0135 | 71.3 | 0.2 | timing+rv | -451.7 | -451.2 / – / -1.1 | 0.020 |  | – |
| TIC382266319.01 | T | 0.3443 | 2007.9 | 0.7 | timing+astrometry+rv | -416.7 | -424.4 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC164782264.01 | T | 0.4440 | 1128.4 | 0.8 | timing+astrometry+rv | -403.3 | -410.3 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC280033934.01 | T | 0.2788 | 586.3 | 0.6 | timing+astrometry+rv | -392.8 | -400.9 / 0.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC167338355.01 | T | 0.2884 | 1387.0 | 0.8 | timing+rv | -386.0 | -388.0 / – / 0.0 | 0.020 | e_grid_edge | – |
| TIC310169616.01 | T | 0.4117 | 138.6 | 0.2 | timing+astrometry+rv | -385.8 | -392.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC272841995.01 | T | 0.4453 | 1399.3 | 0.5 | timing+rv | -385.5 | -386.3 / – / -0.0 | 0.020 |  | – |
| TIC294396726.01 | T | 0.8995 | 1498.7 | 0.3 | timing+astrometry+rv | -381.9 | -385.6 / -0.1 / 0.0 | 0.020 |  | – |
| TIC243352809.01 | T | 0.5125 | 2093.5 | 0.1 | timing+astrometry+rv | -380.5 | -388.0 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC167890109.01 | T | 0.3770 | 527.4 | 0.2 | timing+astrometry+rv | -362.7 | -369.6 / 0.0 / 0.0 | 0.020 |  | – |
| TIC231810776.01 | T | 0.2327 | 1410.2 | 0.2 | timing+astrometry+rv | -357.7 | -364.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC269697721.01 | T | 0.1372 | 6.9 | 0.1 | timing+astrometry+rv | -352.5 | -359.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC159854359.01 | T | 0.3267 | 670.0 | 0.6 | timing+astrometry+rv | -351.3 | -358.4 / 0.0 / 0.0 | 0.020 |  | – |
| TIC318185328.01 | T | 0.3683 | 848.1 | 0.8 | timing+rv | -341.1 | -343.6 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC329246824.01 | T | 0.5877 | 2260.0 | 0.1 | timing+astrometry+rv | -339.3 | -345.2 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC425864141.01 | T | 0.2184 | 589.6 | 0.7 | timing+astrometry | -328.5 | -333.4 / 0.0 / – | 0.020 |  | – |
| TIC138543573.01 | T | 1.1647 | 840.2 | 0.5 | timing+astrometry+rv | -327.7 | -333.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC284925600.01 | T | 1.2457 | 7.5 | 0.1 | timing+astrometry+rv | -323.7 | -330.7 / 0.0 / 0.0 | 0.020 |  | – |
| TIC386437695.01 | T | 3.5753 | 1204.8 | 0.8 | timing+astrometry+rv | -307.1 | -312.5 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC207085748.01 | T | 0.3624 | 360.4 | 0.6 | timing+astrometry+rv | -300.8 | -303.9 / -0.1 / 0.0 | 0.020 |  | – |
| TIC453784977.01 | T | 0.4097 | 241.2 | 0.5 | timing+astrometry+rv | -297.5 | -303.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC51955546.01 | T | 1.8160 | 420.7 | 0.5 | timing+rv | -294.6 | -297.3 / – / 0.0 | 0.020 |  | – |
| TIC161262226.01 | T | 0.3073 | 239.7 | 0.6 | timing+rv | -283.9 | -285.7 / – / 0.0 | 0.020 |  | – |
| TIC140661916.01 | T | 0.5220 | 1630.8 | 0.8 | timing+astrometry+rv | -283.2 | -289.8 / 0.0 / 0.0 | 0.039 | e_grid_edge | – |
| TIC192087959.01 | T | 2.4809 | 149.2 | 0.6 | timing+astrometry+rv | -274.0 | -279.6 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC277104322.01 | T | 0.2822 | 1644.3 | 0.4 | timing+astrometry+rv | -271.6 | -278.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC233904049.01 | T | 0.3113 | 1325.7 | 0.7 | timing+astrometry+rv | -264.2 | -267.8 / -0.0 / 0.0 | 0.020 |  | – |
| TIC293081694.01 | T | 1.2561 | 352.5 | 0.7 | timing+astrometry+rv | -259.9 | -262.0 / 0.0 / -0.8 | 0.020 | alias_ambiguous | – |
| TIC394006752.01 | T | 0.4549 | 574.0 | 0.8 | timing+astrometry+rv | -248.6 | -255.2 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC389916225.01 | T | 0.5509 | 1500.8 | 0.7 | timing+astrometry+rv | -248.1 | -253.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC193553960.01 | T | 0.4141 | 71.3 | 0.5 | timing+astrometry+rv | -247.4 | -254.0 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC224607716.01 | T | 0.5108 | 7.4 | 0.1 | timing+astrometry+rv | -247.2 | -250.6 / 0.0 / -0.0 | 0.020 |  | 73.6 |
| TIC312160410.01 | T | 0.3023 | 156.7 | 0.2 | timing+astrometry+rv | -245.2 | -250.8 / 0.0 / 0.0 | 0.020 |  | – |
| TIC229676244.01 | T | 0.1060 | 1.0 | 0.1 | timing+astrometry+rv | -241.7 | -248.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC387513384.01 | T | 0.2975 | 390.7 | 0.4 | timing+astrometry+rv | -228.7 | -235.5 / 0.0 / 0.0 | 0.020 |  | – |
| TIC43398254.01 | T | 0.3017 | 67.3 | 0.6 | timing+astrometry+rv | -227.4 | -232.5 / 0.0 / 0.0 | 0.020 |  | – |
| TIC219780464.01 | T | 2.0009 | 1246.2 | 0.4 | timing+rv | -220.6 | -223.2 / – / 0.0 | 0.020 |  | – |
| TIC261105201.01 | T | 0.9556 | 2507.5 | 0.1 | timing+astrometry+rv | -218.5 | -225.2 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC419635446.01 | T | 0.3908 | 137.7 | 0.8 | timing+astrometry+rv | -211.5 | -216.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC468293391.01 | T | 0.3174 | 74.7 | 0.7 | timing+astrometry+rv | -204.1 | -210.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC390021728.01 | T | 0.3020 | 156.4 | 0.8 | timing+astrometry+rv | -196.6 | -201.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC286338346.01 | T | 0.3733 | 28.8 | 0.4 | timing+astrometry+rv | -192.2 | -196.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC396953669.01 | T | 0.3328 | 2.5 | 0.8 | timing+astrometry+rv | -192.0 | -195.3 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC219967673.01 | T | 0.8586 | 1005.8 | 0.4 | timing+astrometry+rv | -190.8 | -196.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC193770329.01 | T | 0.3163 | 341.2 | 0.8 | timing+astrometry+rv | -190.8 | -197.7 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC158218818.01 | T | 0.4239 | 946.5 | 0.8 | timing+astrometry+rv | -190.0 | -196.5 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC281498280.01 | T | 0.7506 | 360.3 | 0.8 | timing+astrometry+rv | -186.5 | -191.4 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC243319567.01 | T | 0.4393 | 1157.4 | 0.8 | timing+astrometry+rv | -182.7 | -186.9 / 0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC165184400.01 | T | 0.6650 | 240.4 | 0.3 | timing+astrometry+rv | -179.3 | -186.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC355635441.01 | T | 0.3926 | 251.0 | 0.8 | timing+rv | -176.8 | -178.2 / – / 0.0 | 0.020 | e_grid_edge | – |
| TIC231809798.01 | T | 0.9057 | 1410.3 | 0.8 | timing+astrometry+rv | -174.9 | -180.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC66080183.01 | T | 0.4012 | 77.6 | 0.2 | timing+astrometry+rv | -174.1 | -177.0 / -0.0 / 0.0 | 0.020 |  | – |
| TIC387463207.01 | T | 0.3799 | 62.0 | 0.8 | timing+astrometry+rv | -169.3 | -174.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC142587827.01 | T | 0.4394 | 1060.9 | 0.3 | timing+astrometry | -164.8 | -168.9 / 0.0 / – | 0.020 |  | – |
| TIC294273900.01 | T | 0.4723 | 586.0 | 0.8 | timing+astrometry+rv | -163.6 | -169.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC30382918.01 | T | 0.5720 | 634.2 | 0.8 | timing+astrometry+rv | -163.4 | -167.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC468343249.01 | T | 0.3716 | 565.7 | 0.8 | timing+rv | -160.3 | -162.6 / – / 0.0 | 0.020 | e_grid_edge | – |
| TIC263078276.01 | T | 0.2840 | 226.0 | 0.6 | timing+astrometry+rv | -159.6 | -164.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC167694820.01 | T | 0.5222 | 205.8 | 0.7 | timing+astrometry+rv | -151.0 | -156.4 / 0.0 / 0.0 | 0.020 |  | – |
| TIC202490797.01 | T | 3.3926 | 595.1 | 0.6 | timing+astrometry+rv | -150.8 | -153.3 / -0.2 / -0.0 | 0.020 |  | 3283.1 |
| TIC137975907.01 | T | 1.7033 | 499.5 | 0.8 | timing+astrometry+rv | -138.8 | -142.2 / 0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC232634196.01 | T | 1.2511 | 570.7 | 0.4 | timing+astrometry+rv | -138.7 | -144.9 / 0.0 / 0.0 | 0.039 |  | – |
| TIC359677968.01 | T | 0.6175 | 1274.9 | 0.6 | timing+astrometry+rv | -138.4 | -144.0 / 0.0 / 0.0 | 0.020 |  | – |
| TIC180724703.01 | T | 1.1226 | 2349.1 | 0.8 | timing+astrometry+rv | -135.8 | -137.5 / -1.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC40534599.01 | T | 0.3568 | 626.9 | 0.2 | timing+rv | -134.2 | -136.6 / – / 0.0 | 0.020 | alias_ambiguous | – |
| TIC159983399.01 | T | 0.4190 | 112.9 | 0.6 | timing+astrometry+rv | -131.2 | -136.3 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC158673914.01 | T | 0.3734 | 101.4 | 0.5 | timing+astrometry+rv | -130.8 | -134.9 / 0.0 / -0.0 | 0.020 |  | – |
| TIC67707714.01 | T | 0.3171 | 125.1 | 0.7 | timing+astrometry+rv | -129.6 | -131.3 / 0.0 / -0.0 | 0.020 |  | – |
| TIC345451479.01 | T | 0.4430 | 88.5 | 0.3 | timing+astrometry+rv | -128.8 | -131.9 / 0.0 / -0.2 | 0.020 | alias_ambiguous | – |
| TIC452406965.01 | T | 0.2555 | 413.0 | 0.5 | timing+astrometry | -128.0 | -131.8 / 0.0 / – | 0.020 | alias_ambiguous | – |
| TIC388129029.01 | T | 0.2973 | 564.1 | 0.8 | timing+astrometry+rv | -128.0 | -133.7 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC418532689.01 | T | 0.3804 | 790.6 | 0.8 | timing+astrometry | -127.0 | -128.2 / -0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC243352373.01 | T | 0.3343 | 371.2 | 0.8 | timing+astrometry+rv | -126.7 | -131.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC382512330.01 | T | 0.8911 | 590.6 | 0.8 | timing+astrometry+rv | -126.1 | -129.1 / -0.1 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC116484192.01 | T | 0.2765 | 333.9 | 0.5 | timing+astrometry+rv | -123.5 | -128.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC157175641.01 | T | 0.3702 | 271.2 | 0.7 | timing+astrometry+rv | -123.0 | -128.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC308451526.01 | T | 0.7897 | 2294.9 | 0.8 | timing+astrometry+rv | -122.5 | -127.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | – |
| TIC396486931.01 | T | 1.0238 | 579.6 | 0.5 | timing+rv | -121.0 | -120.2 / – / -0.5 | 0.020 | alias_ambiguous | – |
| TIC274676647.01 | T | 0.3543 | 61.9 | 0.5 | timing+astrometry+rv | -119.7 | -125.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC239290086.01 | T | 0.3682 | 68.9 | 0.2 | timing+astrometry+rv | -119.4 | -123.3 / -0.0 / 0.0 | 0.020 |  | – |
| TIC445181450.01 | T | 5.9625 | 551.2 | 0.8 | timing+astrometry+rv | -116.8 | -120.2 / -0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC241578867.01 | T | 0.3441 | 42.7 | 0.2 | timing+astrometry+rv | -116.3 | -118.6 / 0.0 / -0.4 | 0.020 | alias_ambiguous | – |
| TIC272622914.01 | T | 1.3157 | 424.8 | 0.8 | timing+astrometry+rv | -115.7 | -118.7 / -0.0 / 0.0 | 0.039 | e_grid_edge | – |
| TIC188594653.01 | T | 0.3741 | 110.5 | 0.7 | timing+astrometry+rv | -115.6 | -120.7 / 0.0 / 0.0 | 0.039 | gaia_acceleration;alias_ambiguous | – |
| TIC160492551.01 | T | 0.6075 | 162.0 | 0.8 | timing+astrometry+rv | -113.9 | -118.2 / 0.0 / -0.0 | 0.020 | e_grid_edge | – |
| TIC394596952.01 | T | 0.2838 | 143.7 | 0.6 | timing+astrometry+rv | -113.5 | -119.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC263968694.01 | T | 1.5324 | 483.6 | 0.8 | timing+astrometry+rv | -110.0 | -116.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC18534775.01 | T | 0.3359 | 196.1 | 0.3 | timing+rv | -109.6 | -110.8 / – / 0.0 | 0.020 | alias_ambiguous | – |
| TIC116520408.01 | T | 0.2909 | 104.8 | 0.8 | timing+astrometry+rv | -108.7 | -110.3 / -0.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC219739347.01 | T | 0.7735 | 806.6 | 0.2 | timing+astrometry+rv | -108.6 | -114.6 / 0.0 / 0.0 | 0.020 |  | – |
| TIC157448336.01 | T | 0.3371 | 854.5 | 0.6 | timing+astrometry+rv | -108.1 | -109.5 / 0.0 / -0.6 | 0.020 | alias_ambiguous | – |
| TIC271799672.01 | T | 0.3283 | 1074.1 | 0.8 | timing+astrometry+rv | -107.1 | -111.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC353565609.01 | T | 0.3804 | 160.9 | 0.8 | timing+astrometry+rv | -107.0 | -113.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC47309500.01 | T | 0.3868 | 617.5 | 0.8 | timing+astrometry+rv | -106.3 | -111.1 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC243643549.01 | T | 1.7923 | 240.2 | 0.4 | timing+astrometry+rv | -105.0 | -110.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC139452314.01 | T | 0.3468 | 182.6 | 0.5 | timing+astrometry+rv | -99.1 | -101.0 / -0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC40102236.01 | T | 0.3817 | 15.1 | 0.1 | timing+astrometry+rv | -98.6 | -104.7 / 0.0 / 0.0 | 0.020 |  | – |
| TIC144194304.01 | T | 0.4835 | 447.7 | 0.8 | timing+astrometry+rv | -97.9 | -103.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC261677352.01 | T | 1.1461 | 83.4 | 0.8 | timing+astrometry | -96.0 | -100.3 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC18269802.01 | T | 0.3432 | 230.8 | 0.7 | timing+astrometry+rv | -92.6 | -94.5 / -0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC371108287.01 | T | 0.8687 | 1900.6 | 0.8 | timing+astrometry+rv | -91.8 | -97.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | – |
| TIC193728983.01 | T | 0.4550 | 93.6 | 0.7 | timing+astrometry+rv | -91.1 | -96.5 / 0.0 / 0.0 | 0.020 |  | – |
| TIC420137341.01 | T | 0.3758 | 405.8 | 0.8 | timing+rv | -84.9 | -87.0 / – / 0.0 | 0.020 | e_grid_edge | – |
| TIC142105466.01 | T | 0.4332 | 3000.0 | 0.1 | timing+astrometry+rv | -84.4 | -89.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC139468902.01 | T | 0.4547 | 354.3 | 0.7 | timing+astrometry+rv | -83.3 | -87.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC117549840.01 | T | 0.6660 | 1538.0 | 0.3 | timing+astrometry+rv | -82.6 | -87.3 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC274039489.01 | T | 0.3053 | 3.5 | 0.8 | timing+astrometry | -81.3 | -83.5 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC137152301.01 | T | 0.4920 | 678.2 | 0.8 | timing+astrometry+rv | -80.5 | -84.4 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC380127556.01 | T | 0.4511 | 594.5 | 0.2 | timing+astrometry+rv | -79.3 | -82.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC434097226.01 | T | 0.4455 | 283.9 | 0.8 | timing+astrometry+rv | -79.2 | -84.3 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC155657581.01 | T | 0.3681 | 727.6 | 0.8 | timing+astrometry+rv | -78.8 | -82.5 / 0.0 / -0.0 | 0.039 | e_grid_edge | – |
| TIC364325969.01 | T | 0.4199 | 52.7 | 0.1 | timing+astrometry+rv | -76.9 | -81.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC371066950.01 | T | 0.6313 | 86.0 | 0.3 | timing+astrometry+rv | -76.0 | -81.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC182894226.01 | T | 0.4087 | 100.5 | 0.3 | timing+rv | -74.9 | -75.2 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC120826084.01 | T | 3.3046 | 243.7 | 0.0 | timing+astrometry+rv | -74.2 | -79.5 / 0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC121213501.01 | T | 0.4738 | 1272.8 | 0.8 | timing+astrometry+rv | -73.6 | -78.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC345835653.01 | T | 0.9242 | 134.5 | 0.8 | timing+astrometry | -73.1 | -76.0 / 0.0 / – | 0.039 | e_grid_edge | – |
| TIC229461186.01 | T | 0.4027 | 1562.2 | 0.8 | timing+astrometry+rv | -69.2 | -74.2 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC142409400.01 | T | 1.3869 | 1832.8 | 0.8 | timing+astrometry+rv | -68.3 | -72.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC143234741.01 | T | 1.9180 | 3000.0 | 0.8 | timing+astrometry+rv | -67.9 | -72.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | – |
| TIC288391801.01 | T | 0.3906 | 421.2 | 0.8 | timing+astrometry+rv | -67.7 | -72.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC352954787.01 | T | 0.7386 | 320.9 | 0.8 | timing+astrometry+rv | -67.4 | -72.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC402065927.01 | T | 0.6315 | 559.3 | 0.6 | timing+astrometry+rv | -66.2 | -71.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC340782794.01 | T | 0.3799 | 1378.7 | 0.2 | timing+astrometry+rv | -65.3 | -69.8 / 0.0 / 0.0 | 0.020 |  | – |
| TIC117515123.01 | T | 0.2595 | 118.1 | 0.8 | timing+rv | -65.2 | -67.2 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC353939279.01 | T | 4.5267 | 655.8 | 0.6 | timing+astrometry+rv | -60.3 | -65.1 / 0.0 / 0.0 | 0.020 |  | – |
| TIC275575030.01 | T | 1.0459 | 1160.6 | 0.8 | timing+astrometry+rv | -60.3 | -61.9 / 0.0 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC121463130.01 | T | 0.5085 | 230.5 | 0.3 | timing+rv | -59.9 | -61.6 / – / 0.0 | 0.020 |  | – |
| TIC399788405.01 | T | 0.4304 | 238.5 | 0.5 | timing+astrometry+rv | -59.3 | -63.6 / 0.0 / 0.0 | 0.020 |  | – |
| TIC219435542.01 | T | 7.1990 | 523.7 | 0.8 | timing+astrometry+rv | -57.1 | -61.0 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC271999940.01 | T | 0.5642 | 683.9 | 0.8 | timing+astrometry+rv | -56.3 | -59.2 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC142013583.01 | T | 0.3220 | 1961.0 | 0.7 | timing+astrometry+rv | -54.8 | -59.6 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC99746674.01 | T | 0.2717 | 6.5 | 0.8 | timing+astrometry+rv | -54.6 | -57.3 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC405687343.01 | T | 0.5331 | 524.9 | 0.8 | timing+astrometry+rv | -54.5 | -58.0 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC256516208.01 | T | 3.5725 | 2189.1 | 0.1 | timing+astrometry+rv | -53.7 | -57.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC260541250.01 | T | 0.3359 | 721.0 | 0.8 | timing+astrometry+rv | -52.9 | -57.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC370101325.01 | T | 0.5091 | 2505.0 | 0.3 | timing+astrometry+rv | -51.8 | -55.4 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | – |
| TIC247145147.01 | T | 12.9593 | 255.3 | 0.8 | timing+rv | -51.6 | -53.3 / – / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC141914317.01 | T | 0.4372 | 391.1 | 0.8 | timing+astrometry+rv | -51.6 | -54.5 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC59038877.01 | T | 0.3054 | 986.3 | 0.8 | timing+astrometry+rv | -51.0 | -55.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC123311124.01 | T | 0.8716 | 518.5 | 0.7 | timing+astrometry+rv | -51.0 | -55.3 / 0.0 / 0.0 | 0.020 |  | – |
| TIC25078924.01 | T | 0.9044 | 234.9 | 0.8 | timing+astrometry+rv | -48.0 | -52.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC364392434.01 | T | 1.7217 | 1393.2 | 0.8 | timing+astrometry+rv | -47.7 | -51.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC382069435.01 | T | 5.4909 | 564.4 | 0.5 | timing+astrometry+rv | -47.7 | -51.5 / 0.0 / -0.0 | 0.020 |  | 983.6 |
| TIC421110675.01 | T | 0.3189 | 162.7 | 0.8 | timing+astrometry+rv | -47.3 | -49.7 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC166606391.01 | T | 0.7672 | 76.9 | 0.2 | timing+astrometry | -46.5 | -47.9 / -0.0 / – | 0.020 | alias_ambiguous | – |
| TIC164883253.01 | T | 0.3152 | 115.9 | 0.6 | timing+rv | -46.2 | -48.1 / – / 0.0 | 0.020 | alias_ambiguous | – |
| TIC198457457.01 | T | 0.4035 | 532.0 | 0.1 | timing+astrometry+rv | -45.4 | -50.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC158329676.01 | T | 3.0673 | 146.9 | 0.7 | timing+rv | -45.4 | -46.0 / – / -0.0 | 0.020 |  | – |
| TIC380117288.01 | T | 1.4177 | 144.2 | 0.4 | timing+astrometry+rv | -43.7 | -46.4 / 0.0 / -0.0 | 0.039 | alias_ambiguous | 98.3 |
| TIC309528896.01 | T | 1.8957 | 244.4 | 0.8 | timing+rv | -43.6 | -44.1 / – / -0.0 | 0.039 | e_grid_edge | – |
| TIC270491862.01 | T | 0.4488 | 85.9 | 0.8 | timing+astrometry+rv | -43.5 | -48.3 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC301909087.01 | T | 2.2300 | 907.7 | 0.3 | timing+astrometry+rv | -42.6 | -44.3 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC13345143.01 | T | 0.6724 | 524.0 | 0.8 | timing+astrometry+rv | -42.0 | -45.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC288778712.01 | T | 0.4989 | 242.8 | 0.8 | timing+astrometry+rv | -41.4 | -44.9 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC377055044.01 | T | 1.4957 | 222.4 | 0.7 | timing+astrometry | -41.2 | -42.1 / -0.0 / – | 0.039 | alias_ambiguous | – |
| TIC38586438.01 | T | 1.1113 | 1845.9 | 0.8 | timing+astrometry+rv | -40.8 | -45.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC356199330.01 | T | 0.3466 | 561.0 | 0.8 | timing+astrometry+rv | -40.5 | -42.8 / 0.0 / -0.1 | 0.020 | e_grid_edge | – |
| TIC240706234.01 | T | 0.2337 | 196.5 | 0.2 | timing+astrometry+rv | -40.2 | -44.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | 1.2 |
| TIC188630094.01 | T | 0.8627 | 132.2 | 0.3 | timing+astrometry+rv | -39.6 | -42.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC132448273.01 | T | 2.2527 | 105.7 | 0.8 | timing+astrometry+rv | -39.6 | -42.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC317470793.01 | T | 0.4174 | 46.9 | 0.8 | timing+astrometry+rv | -38.5 | -41.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC161287859.01 | T | 0.5662 | 2.9 | 0.2 | timing+astrometry+rv | -38.4 | -41.9 / 0.0 / 0.0 | 0.020 |  | 3291.6 |
| TIC306578324.01 | T | 1.2948 | 906.3 | 0.8 | timing+astrometry+rv | -38.2 | -41.4 / 0.0 / -0.0 | 0.020 | e_grid_edge | – |
| TIC374265995.01 | T | 0.3319 | 67.1 | 0.2 | timing+astrometry+rv | -36.5 | -39.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC423530755.01 | T | 4.6843 | 242.3 | 0.8 | timing+astrometry+rv | -35.9 | -39.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC350478924.01 | T | 0.4371 | 394.0 | 0.8 | timing+astrometry+rv | -35.8 | -39.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC233731070.01 | T | 1.1072 | 1246.2 | 0.6 | timing+astrometry+rv | -35.8 | -37.8 / -0.0 / 0.0 | 0.020 |  | – |
| TIC25195864.01 | T | 0.7436 | 6.4 | 0.3 | timing+astrometry+rv | -35.3 | -39.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC230386284.01 | T | 0.3415 | 721.2 | 0.8 | timing+rv | -33.2 | -34.5 / – / 0.0 | 0.039 | e_grid_edge | – |
| TIC140066660.01 | T | 1.6643 | 16.4 | 0.2 | timing+astrometry+rv | -33.2 | -36.3 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC207384197.01 | T | 0.5353 | 100.7 | 0.8 | timing+astrometry+rv | -33.0 | -35.5 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC204327008.01 | T | 0.3232 | 158.1 | 0.5 | timing+astrometry+rv | -32.4 | -34.5 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC199574208.01 | T | 1.2684 | 622.2 | 0.8 | timing+astrometry+rv | -32.4 | -36.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC228760807.01 | T | 0.7780 | 368.6 | 0.8 | timing+rv | -31.8 | -33.7 / – / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | 18.3 |
| TIC401309413.01 | T | 7.9125 | 66.9 | 0.6 | timing+astrometry+rv | -31.6 | -35.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC53997651.01 | T | 2.9173 | 146.7 | 0.6 | timing+astrometry+rv | -31.4 | -36.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC207496824.01 | T | 0.8027 | 942.1 | 0.7 | timing+astrometry+rv | -31.2 | -35.2 / 0.0 / 0.0 | 0.020 |  | – |
| TIC160585813.01 | T | 2.7638 | 2029.9 | 0.8 | timing+astrometry+rv | -30.5 | -35.0 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC135244338.01 | T | 0.6150 | 244.9 | 0.2 | timing+rv | -30.3 | -31.8 / – / 0.0 | 0.020 | alias_ambiguous | – |
| TIC255682622.01 | T | 0.3216 | 517.6 | 0.0 | timing+astrometry+rv | -29.6 | -33.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC22481474.01 | T | 0.4403 | 483.2 | 0.3 | timing+astrometry | -29.5 | -30.1 / -0.0 / – | 0.020 | alias_ambiguous | – |
| TIC284891601.01 | T | 0.3103 | 145.7 | 0.8 | timing+astrometry+rv | -29.4 | -33.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC75352949.01 | T | 0.4720 | 93.1 | 0.2 | timing+rv | -29.2 | -29.2 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC260708271.01 | T | 0.3588 | 1013.0 | 0.8 | timing+astrometry+rv | -28.9 | -33.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC348897766.01 | T | 0.4421 | 474.2 | 0.8 | timing+astrometry+rv | -28.2 | -32.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC164375251.01 | T | 0.5396 | 101.9 | 0.8 | timing+astrometry+rv | -27.8 | -31.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC121119758.01 | T | 2.3024 | 518.1 | 0.8 | timing+astrometry+rv | -27.4 | -27.2 / -0.0 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC85585153.01 | T | 0.4976 | 403.1 | 0.8 | timing+astrometry+rv | -27.0 | -28.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC160425283.01 | T | 0.2654 | 46.7 | 0.8 | timing+astrometry | -27.0 | -29.4 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC35744707.01 | T | 0.3465 | 37.3 | 0.8 | timing+astrometry+rv | -26.6 | -27.1 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC293954660.01 | T | 2.8137 | 431.1 | 0.8 | timing+astrometry | -26.5 | -25.7 / -0.8 / – | 0.039 | e_grid_edge | – |
| TIC396201681.01 | T | 7.0383 | 1863.1 | 0.4 | timing+rv | -26.4 | -27.3 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC349294422.01 | T | 0.3104 | 614.8 | 0.7 | timing+astrometry+rv | -26.0 | -29.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC126637765.01 | T | 0.2734 | 110.7 | 0.5 | timing+astrometry+rv | -25.7 | -28.2 / 0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC233043818.01 | T | 0.3708 | 32.9 | 0.5 | timing+astrometry+rv | -25.2 | -28.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC287174076.01 | T | 0.3247 | 192.2 | 0.1 | timing+rv | -25.0 | -23.9 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC13135572.01 | T | 0.3984 | 43.1 | 0.5 | timing+astrometry+rv | -24.1 | -26.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC193635719.01 | T | 0.4866 | 5.1 | 0.4 | timing+astrometry+rv | -24.1 | -28.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC233233639.01 | T | 0.4403 | 699.4 | 0.7 | timing+astrometry+rv | -24.0 | -28.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration | – |
| TIC270665642.01 | T | 1.5745 | 209.4 | 0.6 | timing+astrometry+rv | -23.9 | -27.4 / 0.0 / 0.0 | 0.020 |  | – |
| TIC365034219.01 | T | 0.3777 | 316.4 | 0.3 | timing+astrometry+rv | -23.5 | -23.1 / 0.0 / -0.0 | 0.020 |  | – |
| TIC308457026.01 | T | 0.6439 | 24.2 | 0.5 | timing+astrometry+rv | -23.2 | -25.6 / 0.0 / -0.0 | 0.039 | alias_ambiguous | – |
| TIC369506001.01 | T | 4.1522 | 90.4 | 0.1 | timing+astrometry+rv | -23.0 | -25.1 / -0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC278988794.01 | T | 7.5923 | 1327.0 | 0.3 | timing+astrometry | -22.4 | -24.7 / 0.0 / – | 0.020 |  | – |
| TIC136879755.01 | T | 1.5015 | 709.9 | 0.8 | timing+astrometry+rv | -22.2 | -25.1 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC164775666.01 | T | 0.3169 | 2854.6 | 0.7 | timing+astrometry+rv | -22.1 | -23.6 / -0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | – |
| TIC236327696.01 | T | 0.5889 | 153.9 | 0.4 | timing+astrometry+rv | -21.9 | -22.3 / -0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC67474119.01 | T | 0.4570 | 81.9 | 0.8 | timing+astrometry+rv | -21.8 | -22.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC198410119.01 | T | 0.2939 | 312.5 | 0.5 | timing+astrometry+rv | -21.6 | -26.2 / 0.0 / 0.0 | 0.039 |  | – |
| TIC121134517.01 | T | 0.3352 | 15.0 | 0.4 | timing+astrometry+rv | -21.6 | -22.2 / 0.0 / -0.0 | 0.039 | alias_ambiguous | – |
| TIC202134374.01 | T | 3.0420 | 131.4 | 0.5 | timing+astrometry+rv | -21.2 | -22.9 / -0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC143350469.01 | T | 0.6609 | 743.5 | 0.8 | timing+astrometry+rv | -20.3 | -23.6 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC17562290.01 | T | 0.3082 | 31.5 | 0.6 | timing+astrometry+rv | -20.0 | -21.8 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC357372327.01 | T | 0.4205 | 740.7 | 0.8 | timing+astrometry+rv | -19.9 | -23.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC32050581.01 | T | 3.1132 | 192.8 | 0.8 | timing+astrometry+rv | -19.8 | -23.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC376023519.01 | T | 0.3644 | 698.8 | 0.4 | timing+astrometry+rv | -19.2 | -21.3 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC391927558.01 | T | 0.5429 | 1213.4 | 0.8 | timing+astrometry | -18.8 | -18.3 / -0.0 / – | 0.020 | e_grid_edge | – |
| TIC120362128.01 | T | 1.6440 | 51.4 | 0.4 | timing+rv | -18.7 | -20.2 / – / 0.0 | 0.020 |  | – |
| TIC352979549.01 | T | 1.1620 | 960.6 | 0.7 | timing+astrometry+rv | -18.2 | -19.1 / 0.0 / -0.7 | 0.020 |  | – |
| TIC167692491.01 | T | 0.4209 | 2409.1 | 0.8 | timing+astrometry+rv | -17.8 | -21.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | – |
| TIC353894978.01 | T | 3.3418 | 313.6 | 0.8 | timing+astrometry+rv | -17.7 | -19.4 / -0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC66355834.01 | T | 10.3692 | 737.7 | 0.4 | timing+astrometry+rv | -17.6 | -17.7 / -0.0 / -0.7 | 0.020 | alias_ambiguous | – |
| TIC258923466.01 | T | 4.8741 | 540.3 | 0.8 | timing+astrometry+rv | -17.3 | -19.7 / -0.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | – |
| TIC382069441.01 | T | 5.4787 | 1084.8 | 0.6 | timing+astrometry+rv | -17.0 | -20.8 / 0.0 / 0.0 | 0.020 |  | – |
| TIC388196465.01 | T | 1.7430 | 311.6 | 0.2 | timing+astrometry+rv | -17.0 | -19.1 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC429021446.01 | T | 0.1943 | 4.2 | 0.7 | timing+astrometry | -16.9 | -17.1 / -0.0 / – | 0.020 | alias_ambiguous | – |
| TIC445133704.01 | T | 0.3240 | 459.4 | 0.2 | timing+astrometry+rv | -16.7 | -18.7 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC307990280.01 | T | 2.3157 | 1488.6 | 0.8 | timing+astrometry+rv | -16.2 | -19.2 / 0.0 / -0.0 | 0.020 | e_grid_edge | – |
| TIC408256672.01 | T | 0.2549 | 182.8 | 0.8 | timing+astrometry+rv | -15.6 | -13.3 / -0.0 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC47831368.01 | T | 0.3659 | 18.9 | 0.2 | timing+astrometry+rv | -14.8 | -18.3 / 0.0 / 0.0 | 0.039 | alias_ambiguous | 3.2 |
| TIC219882262.01 | T | 1.0327 | 821.2 | 0.6 | timing+astrometry+rv | -14.6 | -18.5 / 0.0 / 0.0 | 0.020 |  | 2216.9 |
| TIC47352608.01 | T | 0.4434 | 207.2 | 0.5 | timing+astrometry+rv | -14.4 | -16.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC22221233.01 | T | 1.8623 | 146.7 | 0.8 | timing+astrometry+rv | -14.4 | -16.1 / 0.0 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC456905229.01 | T | 1.6926 | 170.6 | 0.3 | timing+rv | -14.2 | -15.7 / – / 0.0 | 0.020 | alias_ambiguous | – |
| TIC231048083.01 | T | 0.3179 | 1523.6 | 0.2 | timing+astrometry+rv | -13.4 | -14.4 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC448913059.01 | T | 0.3678 | 186.4 | 0.7 | timing+astrometry+rv | -13.1 | -15.7 / 0.0 / 0.0 | 0.039 | alias_ambiguous | – |
| TIC198410480.01 | T | 1.1234 | 337.0 | 0.8 | timing+astrometry+rv | -12.9 | -16.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC3034524.01 | T | 0.3575 | 179.0 | 0.4 | timing+astrometry | -12.7 | -14.7 / 0.0 / – | 0.020 | alias_ambiguous | – |
| TIC263925187.01 | T | 0.6662 | 4.1 | 0.8 | timing+astrometry+rv | -12.0 | -12.0 / -0.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC252949892.01 | T | 0.2554 | 2.1 | 0.3 | timing+astrometry | -11.9 | -12.0 / -0.0 / – | 0.020 | alias_ambiguous | – |
| TIC359987981.01 | T | 1.0656 | 594.3 | 0.2 | timing+astrometry+rv | -11.9 | -13.9 / 0.0 / 0.0 | 0.020 |  | – |
| TIC156380098.01 | T | 0.3455 | 374.3 | 0.7 | timing+astrometry | -11.5 | -14.1 / 0.0 / – | 0.039 | alias_ambiguous | – |
| TIC141148940.01 | T | 1.7304 | 233.6 | 0.5 | timing+rv | -11.0 | -10.4 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC167005326.01 | T | 0.7204 | 401.5 | 0.4 | timing+astrometry+rv | -10.6 | -12.6 / 0.0 / -0.0 | 0.020 |  | – |
| TIC229143092.01 | T | 0.3510 | 66.8 | 0.4 | timing+astrometry+rv | -10.6 | -10.7 / 0.0 / -0.1 | 0.020 | alias_ambiguous | – |
| TIC38423705.01 | T | 0.5336 | 710.3 | 0.8 | timing+astrometry+rv | -10.6 | -11.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC381857817.01 | T | 0.7024 | 15.4 | 0.2 | timing+astrometry | -10.6 | -12.6 / 0.0 / – | 0.020 | alias_ambiguous | – |
| TIC138256675.01 | T | 0.5689 | 1263.1 | 0.8 | timing+astrometry+rv | -10.6 | -11.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC30028394.01 | T | 0.4571 | 23.5 | 0.5 | timing+astrometry+rv | -10.1 | -7.4 / -0.8 / -0.0 | 0.039 | alias_ambiguous | – |
| TIC141809359.01 | T | 12.1575 | 1302.8 | 0.8 | timing+astrometry+rv | -10.1 | -10.9 / -0.2 / -0.0 | 0.020 | e_grid_edge | – |
| TIC331201939.01 | T | 0.5545 | 82.1 | 0.7 | timing+astrometry+rv | -9.9 | -9.9 / -0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC278076037.01 | T | 1.2337 | 43.5 | 0.8 | timing+astrometry+rv | -9.4 | -9.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC1713419350.01 | T | 0.1297 | 4.1 | 0.8 | timing+astrometry | -9.2 | -11.8 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC38589392.01 | T | 0.3777 | 288.8 | 0.8 | timing+astrometry+rv | -9.0 | -11.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC290035575.01 | T | 0.9524 | 7.7 | 0.8 | timing+astrometry+rv | -8.9 | -11.0 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC193537392.01 | T | 0.1647 | 6.5 | 0.8 | timing+astrometry | -8.6 | -10.3 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC382425148.01 | T | 0.3651 | 39.3 | 0.4 | timing+astrometry+rv | -8.4 | -6.5 / 0.0 / -1.0 | 0.039 | alias_ambiguous | – |
| TIC138726174.01 | T | 3.5117 | 31.1 | 0.8 | timing+astrometry+rv | -7.7 | -6.6 / -0.8 / 0.0 | 0.020 | e_grid_edge | – |
| TIC445924091.01 | T | 0.4640 | 4.4 | 0.2 | timing+astrometry+rv | -7.5 | -7.4 / 0.0 / -0.1 | 0.020 | alias_ambiguous | – |
| TIC61120063.01 | T | 1.3196 | 886.8 | 0.0 | timing+astrometry+rv | -7.2 | -7.8 / -0.0 / 0.0 | 0.039 |  | – |
| TIC90836525.01 | T | 0.3139 | 160.6 | 0.3 | timing+astrometry | -6.6 | -8.4 / 0.0 / – | 0.020 | alias_ambiguous | – |
| TIC278826516.01 | T | 14.0837 | 2508.0 | 0.8 | timing+astrometry+rv | -6.3 | -8.9 / 0.0 / -0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | – |
| TIC61285257.01 | T | 0.2345 | 15.6 | 0.4 | timing+astrometry | -6.3 | -5.1 / -0.0 / – | 0.039 | alias_ambiguous | – |
| TIC229687624.01 | T | 0.6176 | 497.3 | 0.8 | timing+astrometry+rv | -6.2 | -8.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | – |
| TIC141622065.01 | T | 2.9279 | 36.0 | 0.8 | timing+astrometry+rv | -6.1 | -8.0 / -0.0 / 0.0 | 0.039 | e_grid_edge;gaia_acceleration;alias_ambiguous | – |
| TIC151300352.01 | T | 0.6214 | 84.4 | 0.8 | timing+astrometry+rv | -6.0 | -4.0 / -0.0 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC231833204.01 | T | 0.2090 | 578.0 | 0.8 | timing+astrometry+rv | -5.9 | -8.9 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC406336313.01 | T | 2.0316 | 91.5 | 0.8 | timing+astrometry+rv | -5.9 | -5.5 / -0.1 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC396934949.01 | T | 0.3774 | 5.0 | 0.6 | timing+astrometry+rv | -5.8 | -6.2 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC120826158.01 | T | 5.1833 | 1168.1 | 0.8 | timing+astrometry+rv | -5.7 | -7.6 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC1981434198.01 | T | 0.3062 | 68.1 | 0.6 | timing+astrometry | -5.6 | -7.4 / 0.0 / – | 0.020 |  | – |
| TIC219738202.01 | T | 0.5790 | 191.8 | 0.6 | timing+astrometry+rv | -5.6 | -8.6 / 0.0 / 0.0 | 0.039 |  | – |
| TIC9209932.01 | T | 3.5225 | 25.9 | 0.4 | timing+astrometry+rv | -5.6 | -2.4 / -0.7 / -0.4 | 0.020 | alias_ambiguous | – |
| TIC441804674.01 | T | 4.2703 | 556.4 | 0.8 | timing+astrometry+rv | -5.4 | -6.1 / -0.0 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | – |
| TIC159444225.01 | T | 0.2840 | 114.0 | 0.5 | timing+astrometry+rv | -5.4 | -6.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC329248002.01 | T | 3.1089 | 20.8 | 0.6 | timing+astrometry+rv | -5.3 | -6.7 / 0.0 / -0.0 | 0.020 |  | – |
| TIC63451547.01 | T | 0.9792 | 5.0 | 0.1 | timing+astrometry+rv | -5.2 | -5.1 / 0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC153742549.01 | T | 6.0705 | 286.8 | 0.7 | timing+astrometry+rv | -5.2 | -3.9 / -0.0 / -0.4 | 0.020 | alias_ambiguous | – |
| TIC402107145.01 | T | 0.2923 | 6.0 | 0.6 | timing+rv | -4.9 | -4.4 / – / -0.0 | 0.020 | alias_ambiguous | – |
| TIC279918206.01 | T | 1.0837 | 1998.9 | 0.2 | timing+astrometry+rv | -4.8 | -4.6 / -0.1 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | – |
| TIC415783540.01 | T | 0.4338 | 466.6 | 0.8 | timing+astrometry+rv | -4.8 | -2.2 / -1.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC161840630.01 | T | 2.1298 | 533.6 | 0.7 | timing+astrometry+rv | -4.6 | -3.4 / -0.2 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | – |
| TIC367683204.01 | T | 0.2207 | 1001.1 | 0.3 | timing+astrometry+rv | -4.5 | -5.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC93000166.01 | T | 2.8571 | 191.1 | 0.8 | timing+astrometry+rv | -4.5 | -5.1 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC233169434.01 | T | 0.1758 | 6.0 | 0.7 | timing+astrometry+rv | -4.5 | -7.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | – |
| TIC23139612.01 | T | 0.4113 | 18.6 | 0.8 | timing+astrometry+rv | -4.4 | -3.7 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC288434781.01 | T | 6.3346 | 87.5 | 0.5 | timing+astrometry+rv | -3.9 | -4.3 / -0.0 / -0.0 | 0.020 | alias_ambiguous | – |
| TIC172517058.01 | T | 2.4365 | 1124.9 | 0.8 | timing+astrometry+rv | -3.1 | -5.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | – |
| TIC233531814.01 | T | 2.7041 | 676.2 | 0.8 | timing+astrometry | -3.0 | -4.9 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | – |

Found only jointly (no data set alone reaches log10 FAP -3): 16: TIC57297550.01, TIC286169068.01, TIC415783540.01, TIC117978580.01, TIC34236395.01, TIC343667351.01, TIC357358259.01, TIC146344020.01, TIC441422527.01, TIC9209932.01, TIC317839169.01, TIC408618999.01, TIC311062274.01, TIC186942457.01, TIC401926767.01, TIC252914221.01

Significant peaks with flags (blocking ones are not fitted): e_grid_edge 424; alias_ambiguous 416; beyond_gaia_baseline 116; gaia_acceleration 189; tess_systematics 11; p1_harmonic 21; gaia_scan_alias 214; longer_than_data 18

### Gaia outer orbits (step 13) in the search

472 searched EBs have a Gaia outer orbit; for 277 one of the three best joint peaks is within 5% of Gaia's period. By step 13 class and step 16 verdict:

| class / verdict | EBs | recovered |
|---|---|---|
| outer_candidate / not vetted | 194 | 161 |
| outer_suspect / not vetted | 144 | 33 |
| outer_confirmed / undecided | 43 | 21 |
| outer_confirmed / supported | 25 | 24 |
| outer_unstable / not vetted | 24 | 10 |
| outer_confirmed / gaia_only | 17 | 17 |
| outer_candidate / gaia_only | 14 | 6 |
| outer_contradicted / not vetted | 6 | 2 |
| outer_candidate / supported | 4 | 3 |
| outer_candidate / alias | 1 | 0 |

## Full fits

Two models (`--model auto`): the physical one (one orbit, M3 and the light share) when the Gaia astrometry and a line-of-sight scale (the eclipse times, or RVs of a star step 13 identified) both reach Delta chi^2 25 at the start period, since only then do the data fix M3; otherwise a Keplerian one with free amplitudes per data set, which reports only what is measured.

| model | fits | converged (>= 20 tau, >= 400 effective samples) | Delta BIC < 10 | M3 > 5 Msun | M3 prior-dominated | i prior-dominated |
|---|---|---|---|---|---|---|
| physical | 355 | 204 | 5 | 18 | 2 | 24 |
| Keplerian | 936 | 612 | 59 | – | – | – |

By tier: A 401; B 320; T 339; G 231.

Clean orbits (`fit_quality`: converged, Delta BIC > 10, e < 0.85 and not at the eccentricity limit; physical: M3 < 5 Msun and not set by the prior; Keplerian: no more than half of a data set's Delta chi^2 from one TESS sector or tenth of the Gaia span):

| model | tier | fits | clean | clean, EB without a Gaia outer orbit | most common reasons not clean |
|---|---|---|---|---|---|
| physical | A | 266 | 146 | 25 | not_converged 109, M3>=5 16, e_at_limit 10, dBIC<=10 3 |
| physical | T | 1 | 0 | 0 | not_converged 1, dBIC<=10 1 |
| physical | G | 88 | 46 | 0 | not_converged 41, e_at_limit 3, M3>=5 2, dBIC<=10 1 |
| Keplerian | A | 135 | 81 | 19 | e_at_limit 37, one_group 29, not_converged 24, dBIC<=10 8 |
| Keplerian | B | 320 | 110 | 37 | e_at_limit 191, not_converged 139, dBIC<=10 42, one_group 29 |
| Keplerian | T | 338 | 71 | 69 | e_at_limit 190, one_group 128, not_converged 110, dBIC<=10 16 |
| Keplerian | G | 143 | 67 | 5 | e_at_limit 60, not_converged 51, one_group 24, dBIC<=10 19 |

## Fit table: physical model

355 fitted (0 failed in all). Medians with 16-84% ranges; quantities in 'prior-dominated' are the prior handed back (posterior at least half as wide as the prior), not measurements. Omega is the light centre's ascending node (0-360 deg when eclipse times or RVs fix the line of sight; 'node resolved' is the share of samples on the preferred side). 'follows third' is the share of samples in which the light centre follows the third star (beta > M3/M): no data here decide it, the prior does. Delta chi^2 per data set is the improvement over no outer orbit, in units of its fitted error scale.

| fit | tier | P2 (d) | e | i (°) | Omega (°) | node resolved | M3 (Msun) | beta | follows third | light time (s) | a0 (mas) | K12 (km/s) | ΔBIC | Δχ² timing / astrometry / RV | i_m (°) | prior-dominated | flags | ESS | converged | quality |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC294206429.01_pg | A | 1183.3 [1182.9, 1183.8] | 0.41 [0.41, 0.42] | 81 [79, 82] | 334 [333, 335] | 1.00 | 3.24 [3.00, 3.63] | 0.06 [0.05, 0.07] | 0.00 | 660 [659, 661] | 2.21 [2.16, 2.25] | 13.4 [13.4, 13.4] | 12675 | 1190605 / 2068 / 10 | – |  |  | 1061 | True | clean |
| TIC141975903.01_pg | A | 1823.5 [1820.3, 1826.8] | 0.66 [0.66, 0.67] | 25 [20, 35] | 339 [333, 343] | 1.00 | 0.97 [0.70, 1.46] | 0.19 [0.07, 0.63] | 0.32 | 325 [323, 327] | 4.39 [4.11, 4.81] | 5.2 [5.2, 5.3] | 9950 | 63207 / 573 / 2 | – |  |  | 328 | False | not_converged |
| TIC258351350.01_pg | A | 384.0 [383.9, 384.2] | 0.29 [0.29, 0.30] | 111 [109, 113] | 306 [304, 307] | 1.00 | 1.65 [1.41, 1.98] | 0.23 [0.21, 0.48] | 0.18 | 269 [268, 270] | 1.01 [0.97, 1.04] | 16.7 [16.6, 16.7] | 9042 | 94162 / 1342 / 1728 | – |  |  | 1382 | True | clean |
| TIC424461577.01_pg | A | 1008.5 [1007.6, 1009.2] | 0.46 [0.46, 0.47] | 95 [94, 96] | 349 [348, 350] | 1.00 | 1.08 [0.88, 1.29] | 0.22 [0.20, 0.24] | 0.10 | 463 [460, 466] | 0.77 [0.76, 0.79] | 11.6 [11.6, 11.7] | 8987 | 112080 / 2378 / 1 | – |  |  | 1401 | True | clean |
| TIC229751802.01_pg | A | 217.2 [217.2, 217.3] | 0.48 [0.47, 0.49] | 102 [100, 104] | 11 [10, 13] | 1.00 | 1.56 [1.17, 1.69] | 0.86 [0.06, 0.90] | 0.57 | 223 [222, 225] | 1.63 [1.60, 1.77] | 28.8 [28.4, 29.3] | 8486 | 32814 / 11335 / 1110 | – |  |  | 478 | False | not_converged |
| TIC377296926.01_gaia | G | 2600.9 [2508.8, 2680.9] | 0.42 [0.41, 0.43] | 94 [93, 95] | 356 [354, 357] | 1.00 | 0.62 [0.52, 0.74] | 0.01 [0.00, 0.03] | 0.00 | 552 [526, 582] | 1.44 [1.35, 1.52] | 5.2 [5.0, 5.4] | 7913 | 103690 / 1563 / 1 | – |  | e_grid_edge | 904 | True | clean |
| TIC219176881.01_gaia | G | 5486.5 [4792.8, 5990.8] | 0.26 [0.22, 0.29] | 158 [152, 163] | 119 [110, 129] | 1.00 | 5.20 [3.06, 8.22] | 0.99 [0.92, 1.00] | 1.00 | 1494 [1216, 1709] | 7.54 [6.15, 8.58] | 6.2 [5.7, 6.7] | 7190 | 34629 / 1505 / 4 | – |  |  | 314 | False | not_converged;M3>=5 |
| TIC198280388.01_pg | A | 627.7 [627.3, 628.0] | 0.15 [0.14, 0.16] | 83 [81, 85] | 306 [305, 308] | 1.00 | 0.59 [0.51, 0.71] | 0.01 [0.00, 0.01] | 0.00 | 216 [215, 217] | 0.85 [0.84, 0.86] | 7.7 [7.7, 7.7] | 6434 | 97902 / 2528 / 4 | – |  |  | 1257 | True | clean |
| TIC359676320.01_pg | A | 1695.7 [1693.5, 1697.7] | 0.36 [0.36, 0.36] | 107 [107, 107] | 74 [74, 74] | 1.00 | 1.08 [0.94, 1.23] | 0.09 [0.08, 0.09] | 0.01 | 754 [747, 762] | 15.54 [15.53, 15.56] | 10.7 [10.6, 10.8] | 5346 | 11300 / 1297837 / – | – |  |  | 944 | True | clean |
| TIC237130278.01_pg | A | 519.2 [518.4, 519.9] | 0.35 [0.32, 0.37] | 45 [37, 56] | 262 [254, 272] | 1.00 | 1.66 [1.34, 2.40] | 0.52 [0.23, 0.58] | 0.66 | 285 [282, 287] | 0.55 [0.47, 0.64] | 13.2 [13.0, 13.6] | 5118 | 19181 / 58 / 1 | – |  |  | 527 | False | not_converged |
| TIC394452884.01_pg | A | 494.0 [492.9, 495.2] | 0.39 [0.37, 0.40] | 78 [73, 83] | 128 [124, 131] | 1.00 | 1.33 [1.21, 1.50] | 0.79 [0.15, 0.85] | 0.76 | 380 [378, 383] | 3.27 [3.05, 3.43] | 19.2 [18.9, 19.6] | 4898 | 587608 / 295 / 84 | – |  |  | 466 | False | not_converged |
| TIC260161144.01_gaia | G | 2125.0 [2120.6, 2128.9] | 0.75 [0.74, 0.76] | 101 [100, 101] | 164 [163, 165] | 1.00 | 1.05 [0.86, 1.28] | 0.24 [0.22, 0.46] | 0.18 | 774 [768, 780] | 1.90 [1.87, 1.94] | 12.1 [11.8, 12.3] | 4759 | 164091 / 5518 / 13 | – |  | beyond_gaia_baseline | 1088 | True | clean |
| TIC260161144.01_pg | A | 2124.7 [2121.0, 2128.8] | 0.75 [0.74, 0.75] | 101 [100, 101] | 164 [163, 165] | 1.00 | 1.01 [0.85, 1.28] | 0.25 [0.22, 0.46] | 0.21 | 775 [769, 780] | 1.90 [1.87, 1.93] | 12.1 [11.8, 12.3] | 4759 | 164088 / 5474 / 13 | – |  | beyond_gaia_baseline | 1407 | True | clean |
| TIC154067797.01_pg | A | 1627.1 [1533.7, 1699.4] | 0.53 [0.46, 0.61] | 126 [112, 136] | 337 [318, 358] | 1.00 | 0.87 [0.65, 1.14] | 0.22 [0.17, 0.35] | 0.16 | 470 [445, 502] | 2.69 [2.23, 3.28] | 7.5 [6.7, 9.1] | 4373 | 147884 / 49 / 27 | – |  |  | 342 | False | not_converged |
| TIC219900027.01_gaia | G | 1936.2 [1923.2, 1949.1] | 0.61 [0.60, 0.62] | 33 [30, 35] | 358 [355, 2] | 1.00 | 0.42 [0.34, 0.52] | 0.02 [0.01, 0.04] | 0.00 | 172 [171, 175] | 1.11 [1.09, 1.14] | 2.5 [2.5, 2.6] | 4178 | 8637 / 4661 / 0 | – |  |  | 1228 | True | clean |
| TIC219900027.01_pg | A | 1473.0 [1461.0, 1478.1] | 0.58 [0.56, 0.59] | 30 [23, 37] | 110 [104, 116] | 1.00 | 0.41 [0.31, 0.59] | 0.03 [0.01, 0.08] | 0.00 | 133 [131, 134] | 0.79 [0.71, 0.86] | 2.5 [2.5, 2.6] | 4065 | 8565 / 126 / 2 | – |  |  | 409 | False | not_converged |
| TIC278861826.01_pg | A | 2458.6 [2397.0, 2614.8] | 0.61 [0.56, 0.68] | 69 [61, 80] | 325 [316, 332] | 1.00 | 1.10 [0.87, 1.41] | 0.35 [0.30, 0.39] | 0.39 | 735 [709, 780] | 0.51 [0.44, 0.60] | 9.2 [8.3, 11.3] | 3953 | 14916 / 127 / 2 | – |  | beyond_gaia_baseline | 404 | False | not_converged |
| TIC233574062.01_pg | A | 347.6 [347.2, 348.0] | 0.20 [0.18, 0.23] | 112 [110, 114] | 300 [297, 303] | 1.00 | 0.79 [0.65, 0.94] | 0.20 [0.18, 0.22] | 0.05 | 190 [188, 193] | 0.69 [0.66, 0.71] | 12.3 [12.0, 12.4] | 3904 | 6491 / 1909 / 0 | – |  |  | 1525 | True | clean |
| TIC263930790.01_pg | A | 1719.5 [1711.3, 1727.7] | 0.54 [0.53, 0.55] | 96 [94, 98] | 69 [67, 71] | 1.00 | 1.03 [0.85, 1.22] | 0.14 [0.13, 0.16] | 0.00 | 571 [562, 579] | 1.00 [0.97, 1.02] | 9.4 [9.2, 9.6] | 3504 | 41403 / 1753 / 3 | – |  | beyond_gaia_baseline | 1566 | True | clean |
| TIC159723646.01_pg | A | 1490.2 [1477.0, 1498.8] | 0.81 [0.78, 0.83] | 110 [109, 111] | 310 [308, 312] | 1.00 | 0.69 [0.56, 0.81] | 0.01 [0.00, 0.02] | 0.00 | 387 [372, 399] | 0.89 [0.85, 0.93] | 9.7 [8.9, 10.6] | 3138 | 287879 / 3710 / 0 | – |  | e_grid_edge | 1107 | True | clean |
| TIC356150515.01_pg | A | 1966.8 [1950.2, 1984.7] | 0.55 [0.53, 0.57] | 97 [93, 101] | 122 [119, 125] | 1.00 | 0.43 [0.36, 0.51] | 0.00 [0.00, 0.00] | 0.00 | 345 [339, 351] | 0.95 [0.92, 0.98] | 4.6 [4.5, 4.8] | 3043 | 39705 / 1219 / 0 | – |  |  | 1060 | True | clean |
| TIC356150515.01_gaia | G | 1965.9 [1949.5, 1986.5] | 0.55 [0.53, 0.57] | 97 [92, 101] | 122 [119, 125] | 1.00 | 0.43 [0.36, 0.51] | 0.00 [0.00, 0.00] | 0.00 | 345 [339, 351] | 0.95 [0.92, 0.98] | 4.6 [4.5, 4.8] | 3042 | 39674 / 1217 / 0 | – |  |  | 1098 | True | clean |
| TIC150361911.01_gaia | G | 2471.1 [2465.4, 2476.8] | 0.42 [0.42, 0.43] | 22 [22, 23] | 149 [148, 149] | 1.00 | 1.09 [0.98, 1.19] | 0.01 [0.00, 0.03] | 0.00 | 347 [345, 349] | 2.24 [2.23, 2.25] | 3.6 [3.6, 3.6] | 3026 | 33731 / 112078 / 1 | – |  |  | 1205 | True | clean |
| TIC31655792.01_gaia | G | 3058.9 [3021.1, 3099.9] | 0.22 [0.19, 0.26] | 72 [71, 74] | 127 [125, 128] | 1.00 | 0.45 [0.36, 0.53] | 0.07 [0.05, 0.08] | 0.00 | 469 [444, 496] | 4.25 [4.09, 4.40] | 3.5 [3.4, 3.6] | 2959 | 46921 / 9903 / 2 | – |  |  | 1402 | True | clean |
| TIC38699825.01_pg | A | 1471.0 [1469.2, 1472.7] | 0.64 [0.63, 0.65] | 127 [126, 128] | 344 [343, 345] | 1.00 | 0.73 [0.69, 0.77] | 0.01 [0.01, 0.02] | 0.00 | 237 [234, 239] | 2.46 [2.42, 2.50] | 5.7 [5.6, 5.8] | 2950 | 17432 / 10320 / 1 | – |  |  | 1625 | True | clean |
| TIC31655792.01_pg | A | 697.7 [696.4, 699.3] | 0.35 [0.33, 0.36] | 87 [76, 98] | 108 [60, 163] | 0.86 | 2.30 [2.08, 2.69] | 0.49 [0.43, 0.55] | 0.89 | 551 [548, 554] | 0.99 [0.35, 1.65] | 19.2 [18.9, 19.5] | 2811 | 46795 / 3 / 1 | – |  |  | 427 | False | not_converged |
| TIC55369219.01_pg | A | 621.5 [620.6, 622.4] | 0.32 [0.31, 0.34] | 82 [80, 85] | 209 [208, 211] | 1.00 | 0.94 [0.79, 1.13] | 0.11 [0.10, 0.12] | 0.00 | 293 [290, 296] | 1.23 [1.19, 1.27] | 10.9 [10.8, 11.0] | 2732 | 14847 / 1130 / 4 | – |  |  | 1409 | True | clean |
| TIC198076334.01_pg | A | 604.0 [602.6, 605.3] | 0.12 [0.09, 0.14] | 41 [31, 57] | 265 [240, 298] | 0.96 | 1.11 [0.74, 1.55] | 0.28 [0.14, 0.56] | 0.36 | 241 [238, 245] | 1.36 [0.65, 2.00] | 8.8 [8.7, 8.9] | 2666 | 9077 / 6 / 1 | – |  |  | 335 | False | not_converged |
| TIC279323859.01_pg | A | 567.0 [565.3, 569.2] | 0.34 [0.31, 0.37] | 109 [81, 126] | 335 [292, 14] | 0.89 | 1.48 [1.21, 1.83] | 0.36 [0.25, 0.50] | 0.45 | 345 [340, 350] | 0.18 [0.07, 0.29] | 14.8 [14.3, 15.2] | 2523 | 5427 / 6 / 3 | – | i |  | 488 | False | not_converged |
| TIC377296926.01_pg | A | 595.5 [594.3, 596.5] | 0.94 [0.93, 0.94] | 88 [61, 120] | 185 [88, 280] | 0.65 | 1.31 [1.00, 1.74] | 0.36 [0.27, 0.44] | 0.43 | 140 [137, 142] | 0.11 [0.03, 0.21] | 38.0 [34.0, 39.9] | 2519 | 5320 / 1 / 2 | – | i | e_grid_edge | 453 | False | not_converged;e_at_limit |
| TIC377251803.01_gaia | G | 1309.3 [1306.9, 1312.2] | 0.23 [0.22, 0.23] | 12 [11, 13] | 186 [185, 187] | 1.00 | 1.19 [1.03, 1.30] | 0.03 [0.01, 0.07] | 0.09 | 124 [122, 126] | 3.72 [3.71, 3.73] | 2.1 [2.1, 2.2] | 2434 | 3517 / 190920 / 2 | – |  |  | 501 | False | not_converged |
| TIC377251803.01_pg | A | 1309.5 [1307.0, 1311.8] | 0.23 [0.22, 0.23] | 12 [11, 13] | 186 [185, 187] | 1.00 | 1.15 [0.99, 1.27] | 0.03 [0.01, 0.06] | 0.01 | 124 [122, 126] | 3.72 [3.71, 3.73] | 2.1 [2.1, 2.2] | 2434 | 3516 / 194850 / 2 | – |  |  | 672 | True | clean |
| TIC373844472.01_pg | A | 175.7 [175.7, 175.8] | 0.62 [0.60, 0.64] | 94 [90, 100] | 80 [74, 84] | 1.00 | 8.68 [8.21, 9.26] | 1.00 [0.99, 1.00] | 1.00 | 430 [426, 434] | 2.13 [2.01, 2.27] | 83.4 [80.7, 86.8] | 2382 | 9986 / 157 / 162 | – |  |  | 1235 | True | M3>=5 |
| TIC229910746.01_pg | A | 1788.2 [1778.9, 1797.0] | 0.28 [0.27, 0.28] | 25 [24, 25] | 254 [252, 256] | 1.00 | 0.57 [0.55, 0.60] | 0.01 [0.01, 0.02] | 0.00 | 177 [175, 179] | 3.23 [3.20, 3.24] | 2.2 [2.2, 2.3] | 2360 | 10599 / 181558 / 1 | – |  |  | 1312 | True | clean |
| TIC207496306.01_pg | A | 113.1 [113.1, 113.2] | 0.02 [0.01, 0.05] | 102 [99, 106] | 16 [13, 20] | 1.00 | 0.72 [0.61, 0.84] | 0.03 [0.01, 0.05] | 0.00 | 84 [83, 85] | 0.55 [0.52, 0.58] | 16.2 [16.0, 16.4] | 2268 | 6679 / 349 / 3 | – |  |  | 1143 | True | clean |
| TIC365301387.01_pg | A | 212.0 [211.9, 212.1] | 0.18 [0.18, 0.19] | 91 [85, 98] | 278 [271, 285] | 1.00 | 0.79 [0.75, 0.84] | 0.38 [0.30, 0.49] | 0.49 | 170 [168, 171] | 0.29 [0.22, 0.34] | 17.9 [17.8, 18.1] | 2214 | 34586 / 42 / 859 | – |  | gaia_acceleration | 617 | False | not_converged |
| TIC237290473.01_pg | A | 1321.2 [1315.1, 1327.1] | 0.19 [0.17, 0.22] | 82 [80, 84] | 215 [213, 216] | 1.00 | 0.54 [0.45, 0.64] | 0.19 [0.17, 0.21] | 0.03 | 442 [434, 451] | 0.97 [0.94, 1.01] | 7.6 [7.4, 7.7] | 2158 | 5007 / 1106 / – | – |  |  | 1445 | True | clean |
| TIC33862174.01_pg | A | 1739.5 [1725.8, 1752.0] | 0.12 [0.08, 0.15] | 74 [69, 80] | 132 [124, 139] | 1.00 | 0.57 [0.49, 0.66] | 0.05 [0.05, 0.05] | 0.00 | 184 [180, 187] | 0.10 [0.08, 0.11] | 2.3 [2.3, 2.4] | 2136 | 7210 / 32 / 3 | – |  |  | 1157 | True | clean |
| TIC320536498.01_pg | A | 1082.0 [1080.0, 1083.6] | 0.62 [0.60, 0.64] | 123 [122, 125] | 338 [337, 339] | 1.00 | 0.64 [0.54, 0.77] | 0.01 [0.00, 0.02] | 0.00 | 224 [221, 227] | 5.06 [4.97, 5.13] | 6.9 [6.7, 7.1] | 2074 | 6984 / 15058 / – | – |  |  | 1331 | True | clean |
| TIC118826280.01_pg | A | 465.6 [465.1, 466.2] | 0.11 [0.08, 0.15] | 83 [64, 96] | 33 [18, 52] | 0.96 | 2.33 [1.79, 2.92] | 0.79 [0.64, 0.93] | 0.97 | 490 [481, 503] | 4.07 [2.47, 4.70] | 23.3 [22.9, 23.8] | 2016 | 41656 / -0 / 3 | – |  |  | 329 | False | not_converged |
| TIC118826280.01_gaia | G | 1981.2 [1971.7, 1990.1] | 0.55 [0.54, 0.56] | 93 [92, 93] | 176 [175, 176] | 1.00 | 1.32 [1.15, 1.52] | 0.67 [0.19, 0.73] | 0.69 | 878 [861, 893] | 11.13 [10.97, 11.30] | 13.0 [12.6, 13.4] | 1969 | 23965 / 11513 / 710 | – |  |  | 1440 | True | clean |
| TIC31796120.01_pg | A | 3281.7 [3137.2, 3369.7] | 0.40 [0.37, 0.44] | 93 [85, 101] | 37 [31, 42] | 1.00 | 0.39 [0.32, 0.46] | 0.05 [0.05, 0.05] | 0.00 | 315 [300, 325] | 0.81 [0.73, 0.89] | 2.4 [2.4, 2.5] | 1928 | 15683 / 295 / 2 | – |  | beyond_gaia_baseline;gaia_acceleration | 706 | True | clean |
| TIC435715608.01_pg | A | 1810.4 [1808.6, 1812.6] | 0.12 [0.12, 0.13] | 91 [91, 91] | 90 [90, 90] | 1.00 | 1.26 [1.23, 1.28] | 0.21 [0.19, 0.23] | 0.00 | 1302 [1270, 1335] | 11.66 [11.65, 11.67] | 15.9 [15.5, 16.3] | 1905 | 1348 / 2768695 / 234290 | – |  |  | 1026 | True | clean |
| TIC412063998.01_gaia | G | 827.1 [821.3, 833.5] | 0.61 [0.60, 0.62] | 125 [106, 140] | 186 [173, 195] | 1.00 | 0.89 [0.70, 1.35] | 0.21 [0.15, 0.52] | 0.24 | 266 [261, 270] | 0.96 [0.79, 1.12] | 11.1 [11.0, 11.4] | 1898 | 17092 / 47 / 1 | – |  |  | 445 | False | not_converged |
| TIC412063998.01_pg | A | 825.9 [820.5, 833.6] | 0.61 [0.60, 0.62] | 121 [107, 134] | 183 [172, 197] | 1.00 | 0.88 [0.69, 1.13] | 0.19 [0.14, 0.48] | 0.17 | 265 [261, 270] | 0.98 [0.81, 1.14] | 11.1 [10.9, 11.3] | 1898 | 17084 / 48 / 1 | – |  |  | 364 | False | not_converged |
| TIC120251815.01_gaia | G | 2133.7 [2118.2, 2150.2] | 0.17 [0.15, 0.19] | 92 [91, 93] | 85 [84, 86] | 1.00 | 1.00 [0.84, 1.19] | 0.13 [0.11, 0.14] | 0.00 | 713 [705, 722] | 1.14 [1.10, 1.18] | 7.5 [7.3, 7.7] | 1877 | 98525 / 2725 / 10 | – |  |  | 1256 | True | clean |
| TIC233193944.01_gaia | G | 4419.8 [4112.1, 4636.5] | 0.81 [0.78, 0.83] | 141 [124, 158] | 131 [118, 144] | 1.00 | 0.74 [0.51, 1.51] | 0.10 [0.04, 0.36] | 0.16 | 396 [383, 406] | 10.79 [8.36, 13.21] | 4.9 [4.6, 5.2] | 1868 | 17702 / 33 / 63 | – |  | beyond_gaia_baseline | 268 | False | not_converged |
| TIC92776364.01_pg | A | 1681.1 [1645.1, 1712.5] | 0.66 [0.60, 0.75] | 95 [89, 100] | 325 [320, 330] | 1.00 | 0.57 [0.46, 0.69] | 0.05 [0.05, 0.05] | 0.00 | 205 [202, 209] | 0.25 [0.22, 0.27] | 4.4 [4.0, 5.2] | 1853 | 53114 / 93 / 4 | – |  | gaia_acceleration | 415 | False | not_converged |
| TIC233193944.01_pg | A | 2263.4 [2215.9, 2311.2] | 0.56 [0.54, 0.58] | 92 [86, 97] | 316 [309, 322] | 1.00 | 0.70 [0.54, 0.89] | 0.05 [0.05, 0.05] | 0.00 | 284 [280, 288] | 3.36 [3.01, 3.67] | 3.9 [3.8, 4.0] | 1842 | 17903 / 31 / 7 | – |  | beyond_gaia_baseline | 763 | True | clean |
| TIC219176881.01_pg | A | 599.6 [598.5, 601.0] | 0.38 [0.35, 0.42] | 85 [56, 110] | 277 [242, 317] | 0.91 | 0.38 [0.29, 0.49] | 0.04 [0.01, 0.06] | 0.00 | 114 [110, 117] | 0.54 [0.41, 0.65] | 4.8 [4.7, 5.0] | 1797 | 2668 / 2 / 0 | – | i |  | 466 | False | not_converged |
| TIC273872891.01_pg | A | 943.9 [942.4, 945.2] | 0.34 [0.31, 0.38] | 100 [98, 101] | 92 [91, 94] | 1.00 | 1.41 [1.17, 1.66] | 0.18 [0.17, 0.20] | 0.03 | 479 [477, 482] | 0.63 [0.62, 0.65] | 12.0 [11.8, 12.2] | 1788 | 60461 / 1838 / 1 | – |  |  | 1281 | True | clean |
| TIC427240420.01_pg | A | 322.6 [322.5, 322.7] | 0.28 [0.26, 0.29] | 89 [89, 90] | 161 [161, 162] | 1.00 | 0.18 [0.16, 0.20] | 0.12 [0.11, 0.13] | 0.00 | 95 [93, 96] | 2.10 [2.08, 2.12] | 6.9 [6.8, 7.0] | 1564 | 8120 / 10441 / 28 | – |  |  | 1443 | True | clean |
| TIC164557531.01_pg | A | 1171.3 [1170.2, 1172.3] | 0.08 [0.07, 0.09] | 113 [113, 113] | 360 [359, 360] | 1.00 | 0.66 [0.56, 0.80] | 0.03 [0.02, 0.03] | 0.00 | 358 [356, 360] | 1.51 [1.50, 1.51] | 6.7 [6.7, 6.7] | 1557 | 47941 / 61094 / 104 | 24 [19, 31] |  |  | 1370 | True | clean |
| TIC242944454.01_pg | A | 752.7 [749.0, 759.4] | 0.44 [0.39, 0.49] | 90 [84, 98] | 221 [73, 255] | 0.51 | 16.62 [14.19, 18.99] | 1.00 [1.00, 1.00] | 1.00 | 1676 [1554, 1790] | 1.94 [1.60, 2.24] | 59.0 [57.5, 60.7] | 1495 | 10267 / -21 / 60 | – |  | e_grid_edge;gaia_acceleration | 380 | False | not_converged;M3>=5 |
| TIC373915220.01_pg | A | 2435.9 [2424.9, 2444.3] | 0.33 [0.32, 0.34] | 119 [118, 120] | 270 [269, 271] | 1.00 | 1.25 [1.14, 1.31] | 0.11 [0.10, 0.12] | 0.08 | 871 [864, 879] | 3.20 [3.16, 3.24] | 8.7 [8.6, 8.9] | 1483 | 23565 / 11330 / 94 | – |  | beyond_gaia_baseline | 1389 | True | clean |
| TIC270507305.01_pg | A | 1369.8 [1367.2, 1372.0] | 0.38 [0.38, 0.38] | 84 [83, 84] | 322 [322, 322] | 1.00 | 1.18 [1.15, 1.20] | 0.00 [0.00, 0.01] | 0.00 | 737 [734, 742] | 4.27 [4.26, 4.28] | 13.1 [13.0, 13.2] | 1441 | 3833 / 313578 / 457 | – |  |  | 994 | True | clean |
| TIC77557473.01_gaia | G | 2153.3 [2089.3, 2246.2] | 0.47 [0.46, 0.49] | 11 [7, 15] | 1 [353, 7] | 1.00 | 0.63 [0.44, 1.10] | 0.12 [0.04, 0.65] | 0.23 | 118 [116, 121] | 7.89 [7.74, 8.16] | 1.5 [1.5, 1.5] | 1435 | 6776 / 36263 / 19 | – |  | e_grid_edge | 360 | False | not_converged |
| TIC220397947.01_pg | A | 76.8 [76.8, 76.8] | 0.31 [0.30, 0.33] | 91 [89, 93] | 316 [311, 320] | 1.00 | 19.88 [19.79, 19.93] | 0.56 [0.56, 0.57] | 1.00 | 277 [275, 279] | 0.32 [0.30, 0.34] | 86.6 [86.0, 87.3] | 1403 | 8460 / 180 / 1 | – |  |  | 959 | True | M3>=5 |
| TIC154511165.01_gaia | G | 2882.3 [2862.0, 2916.9] | 0.48 [0.40, 0.55] | 14 [11, 22] | 37 [24, 49] | 1.00 | 1.77 [1.13, 2.64] | 0.67 [0.06, 0.75] | 0.62 | 316 [301, 336] | 1.89 [1.78, 2.01] | 3.0 [2.9, 3.1] | 1394 | 4267 / 4380 / 1 | – |  | beyond_gaia_baseline | 363 | False | not_converged |
| TIC219373406.01_pg | A | 1792.6 [1783.5, 1800.7] | 0.95 [0.94, 0.95] | 117 [108, 125] | 344 [330, 358] | 1.00 | 0.38 [0.31, 0.47] | 0.04 [0.03, 0.05] | 0.00 | 174 [170, 177] | 0.50 [0.45, 0.55] | 7.8 [6.9, 8.5] | 1373 | 3484 / 98 / 1 | – |  | e_grid_edge | 549 | False | not_converged;e_at_limit |
| TIC7849727.01_pg | A | 245.3 [245.1, 245.5] | 0.40 [0.37, 0.43] | 77 [74, 80] | 241 [237, 245] | 1.00 | 0.34 [0.32, 0.35] | 0.01 [0.00, 0.01] | 0.00 | 54 [54, 55] | 0.28 [0.26, 0.29] | 5.7 [5.5, 5.9] | 1340 | 8267 / 441 / 0 | – |  |  | 1251 | True | clean |
| TIC231922417.01_pg | A | 66.9 [66.8, 66.9] | 0.00 [0.00, 0.01] | 76 [70, 82] | 111 [108, 115] | 1.00 | 2.23 [2.08, 2.41] | 0.72 [0.70, 0.73] | 1.00 | 116 [114, 118] | 0.26 [0.25, 0.28] | 37.7 [37.1, 38.3] | 1309 | 3330 / 323 / 93103 | – |  |  | 628 | False | not_converged |
| TIC154511165.01_pg | A | 2242.7 [2186.9, 2309.2] | 0.26 [0.24, 0.28] | 48 [46, 50] | 198 [193, 202] | 1.00 | 0.68 [0.56, 0.84] | 0.02 [0.01, 0.04] | 0.00 | 389 [357, 430] | 1.20 [1.14, 1.29] | 4.0 [3.8, 4.3] | 1308 | 3249 / 11432 / 0 | – |  | beyond_gaia_baseline | 1366 | True | clean |
| TIC193822785.01_pg | A | 545.7 [545.4, 546.0] | 0.34 [0.33, 0.35] | 80 [79, 80] | 228 [228, 229] | 1.00 | 0.91 [0.87, 0.96] | 0.01 [0.00, 0.02] | 0.00 | 346 [341, 352] | 2.61 [2.60, 2.62] | 15.6 [15.4, 15.9] | 1269 | 2366 / 97371 / 899 | – |  |  | 1424 | True | clean |
| TIC418292424.01_pg | A | 1357.4 [1355.5, 1359.3] | 0.50 [0.49, 0.51] | 87 [86, 87] | 215 [215, 215] | 1.00 | 1.12 [0.94, 1.35] | 0.03 [0.03, 0.04] | 0.00 | 465 [461, 469] | 4.33 [4.31, 4.36] | 8.6 [8.5, 8.8] | 1266 | 23041 / 68102 / 3466 | 6 [3, 11] |  |  | 1464 | True | clean |
| TIC198416591.01_pg | A | 1115.1 [1107.8, 1123.2] | 0.74 [0.70, 0.79] | 132 [129, 135] | 28 [25, 32] | 1.00 | 0.24 [0.20, 0.30] | 0.01 [0.00, 0.02] | 0.00 | 90 [87, 92] | 3.04 [2.82, 3.28] | 3.3 [2.9, 3.9] | 1261 | 1377 / 1227 / 1 | – |  | e_grid_edge | 818 | True | clean |
| TIC388602832.01_gaia | G | 2104.4 [2097.9, 2111.3] | 0.87 [0.86, 0.88] | 153 [149, 159] | 279 [276, 282] | 1.00 | 1.16 [0.88, 1.60] | 0.15 [0.10, 0.58] | 0.21 | 347 [341, 355] | 5.25 [5.08, 5.47] | 7.7 [7.3, 8.0] | 1254 | 4532 / 9283 / 13 | – |  | e_grid_edge | 574 | False | not_converged;e_at_limit |
| TIC138971570.01_pg | A | 1359.1 [1356.8, 1361.2] | 0.08 [0.07, 0.10] | 109 [109, 110] | 181 [180, 181] | 1.00 | 1.24 [1.02, 1.40] | 0.11 [0.11, 0.13] | 0.03 | 623 [616, 629] | 1.17 [1.17, 1.18] | 10.0 [9.9, 10.1] | 1236 | 186275 / 41946 / 0 | – |  |  | 1073 | True | clean |
| TIC353650675.01_pg | A | 1214.1 [1213.1, 1215.2] | 0.40 [0.39, 0.40] | 132 [131, 132] | 203 [203, 204] | 1.00 | 0.50 [0.47, 0.53] | 0.04 [0.04, 0.04] | 0.00 | 273 [270, 275] | 3.61 [3.61, 3.62] | 5.4 [5.4, 5.5] | 1214 | 10958 / 297091 / 2 | – |  |  | 1587 | True | clean |
| TIC237069277.01_gaia | G | 2316.6 [2287.5, 2349.5] | 0.71 [0.70, 0.72] | 70 [70, 71] | 274 [273, 274] | 1.00 | 1.01 [0.86, 1.23] | 0.02 [0.01, 0.04] | 0.00 | 563 [533, 599] | 2.66 [2.64, 2.69] | 8.7 [8.3, 9.2] | 1211 | 8099 / 36028 / 12 | 39 [35, 43] |  | e_grid_edge | 1096 | True | clean |
| TIC237234024.01_pg | A | 172.2 [172.1, 172.3] | 0.25 [0.22, 0.28] | 92 [90, 93] | 38 [36, 39] | 1.00 | 1.00 [0.86, 1.17] | 0.33 [0.27, 0.66] | 0.48 | 174 [171, 178] | 0.36 [0.35, 0.38] | 23.5 [23.0, 24.1] | 1190 | 2986 / 1103 / 3 | – |  |  | 1447 | True | clean |
| TIC300972613.01_gaia | G | 6638.4 [6159.3, 6983.4] | 0.64 [0.62, 0.66] | 97 [97, 97] | 180 [180, 180] | 1.00 | 1.08 [0.90, 1.19] | 0.05 [0.03, 0.07] | 0.02 | 1813 [1675, 1931] | 27.26 [25.77, 28.22] | 9.1 [8.7, 9.5] | 1169 | 590 / 431912 / 523 | – |  | beyond_gaia_baseline | 489 | False | not_converged |
| TIC150361911.01_pg | A | 594.1 [591.5, 596.7] | 0.73 [0.64, 0.80] | 68 [47, 101] | 73 [25, 123] | 0.86 | 1.26 [0.95, 1.68] | 0.28 [0.10, 0.57] | 0.32 | 239 [234, 244] | 0.39 [0.15, 0.67] | 17.4 [13.8, 23.4] | 1161 | 3352 / 4 / 1 | – | i |  | 395 | False | not_converged |
| TIC164784457.01_pg | A | 106.9 [106.8, 106.9] | 0.12 [0.09, 0.15] | 80 [78, 82] | 196 [193, 198] | 1.00 | 0.98 [0.82, 1.18] | 0.07 [0.06, 0.08] | 0.00 | 94 [93, 96] | 0.19 [0.18, 0.19] | 19.5 [19.2, 19.8] | 1141 | 3867 / 739 / 51 | – |  |  | 1407 | True | clean |
| TIC77557473.01_pg | A | 1267.2 [1243.6, 1291.9] | 0.66 [0.56, 0.77] | 16 [11, 23] | 182 [160, 202] | 1.00 | 1.06 [0.59, 2.27] | 0.67 [0.04, 0.98] | 0.51 | 155 [147, 171] | 7.71 [6.39, 9.09] | 4.5 [3.8, 6.2] | 1140 | 6849 / 89 / 0 | – |  | e_grid_edge | 316 | False | not_converged |
| TIC289166536.01_pg | A | 870.6 [860.5, 879.7] | 0.34 [0.27, 0.44] | 153 [145, 158] | 24 [16, 34] | 1.00 | 1.38 [0.98, 1.93] | 0.23 [0.11, 0.63] | 0.45 | 223 [212, 235] | 1.07 [1.01, 1.15] | 6.3 [5.8, 7.1] | 1133 | 2305 / 695 / – | – |  |  | 526 | False | not_converged |
| TIC261746657.01_pg | A | 396.7 [396.5, 396.9] | 0.65 [0.63, 0.67] | 125 [124, 126] | 341 [340, 343] | 1.00 | 0.88 [0.74, 1.06] | 0.06 [0.05, 0.07] | 0.00 | 137 [135, 139] | 0.96 [0.95, 0.98] | 12.4 [11.9, 13.2] | 1122 | 5303 / 12979 / 26 | – |  | e_grid_edge | 1536 | True | clean |
| TIC383722507.01_gaia | G | 655.6 [654.4, 656.7] | 0.22 [0.19, 0.24] | 116 [115, 117] | 25 [24, 27] | 1.00 | 0.60 [0.51, 0.72] | 0.00 [0.00, 0.01] | 0.00 | 179 [176, 183] | 0.47 [0.47, 0.48] | 6.3 [6.2, 6.4] | 1115 | 5832 / 7262 / 0 | – |  |  | 1530 | True | clean |
| TIC207174531.01_pg | A | 2855.6 [2634.0, 2976.2] | 0.74 [0.64, 0.83] | 97 [84, 109] | 86 [70, 101] | 1.00 | 0.30 [0.24, 0.39] | 0.04 [0.03, 0.05] | 0.00 | 249 [224, 279] | 0.70 [0.62, 0.82] | 3.3 [2.7, 4.2] | 1112 | 2821 / 146 / 0 | – |  | beyond_gaia_baseline;gaia_acceleration | 473 | False | not_converged |
| TIC123625970.01_gaia | G | 1719.0 [1716.1, 1722.2] | 0.58 [0.57, 0.58] | 41 [41, 41] | 18 [17, 19] | 1.00 | 2.03 [1.85, 2.33] | 0.89 [0.84, 0.93] | 0.99 | 620 [605, 640] | 7.90 [7.88, 7.92] | 11.4 [11.1, 11.8] | 1072 | 811 / 191112 / 1226 | – |  | beyond_gaia_baseline | 1143 | True | clean |
| TIC120251815.01_pg | A | 570.3 [567.9, 572.3] | 0.68 [0.62, 0.73] | 92 [64, 113] | 162 [85, 245] | 0.71 | 1.40 [1.15, 1.72] | 0.39 [0.33, 0.45] | 0.50 | 288 [284, 293] | 0.06 [0.02, 0.11] | 19.5 [16.9, 22.5] | 1070 | 13330 / 1 / 1 | 51 [27, 76] | i |  | 390 | False | not_converged |
| TIC388602832.01_pg | A | 1328.7 [1299.4, 1376.5] | 0.80 [0.77, 0.83] | 134 [123, 146] | 102 [86, 122] | 1.00 | 0.62 [0.49, 0.89] | 0.06 [0.02, 0.14] | 0.01 | 245 [239, 255] | 3.20 [2.82, 3.65] | 7.0 [6.5, 7.8] | 1061 | 4551 / 106 / 2 | – |  | e_grid_edge | 388 | False | not_converged |
| TIC376963666.01_pg | A | 935.9 [935.1, 936.6] | 0.92 [0.92, 0.92] | 54 [44, 78] | 174 [164, 193] | 1.00 | 1.75 [1.38, 2.33] | 0.49 [0.26, 0.56] | 0.65 | 268 [265, 272] | 0.55 [0.46, 0.62] | 30.0 [29.4, 30.6] | 1029 | 7749 / 75 / 0 | – | i | e_grid_edge | 506 | False | not_converged;e_at_limit |
| TIC7851729.01_pg | A | 1108.2 [1101.1, 1115.0] | 0.33 [0.27, 0.39] | 90 [86, 94] | 317 [313, 321] | 1.00 | 0.80 [0.66, 0.95] | 0.16 [0.14, 0.18] | 0.00 | 406 [387, 427] | 0.47 [0.43, 0.50] | 8.5 [8.0, 9.2] | 1021 | 5721 / 222 / 2 | – |  |  | 1084 | True | clean |
| TIC60479151.01_gaia | G | 182.5 [182.5, 182.6] | 0.65 [0.65, 0.66] | 76 [76, 77] | 249 [249, 250] | 1.00 | 1.16 [1.08, 1.20] | 0.03 [0.01, 0.06] | 0.00 | 180 [173, 190] | 1.36 [1.35, 1.37] | 31.7 [30.6, 33.6] | 1007 | 34 / 27196 / 9352 | – |  | gaia_scan_alias | 1071 | True | clean |
| TIC269762258.01_pg | A | 434.1 [433.8, 434.4] | 0.38 [0.37, 0.40] | 153 [151, 155] | 214 [213, 216] | 1.00 | 0.55 [0.46, 0.66] | 0.25 [0.19, 0.69] | 0.46 | 112 [109, 114] | 2.43 [2.40, 2.46] | 6.5 [6.4, 6.7] | 1002 | 1920 / 21165 / 0 | – |  |  | 1291 | True | clean |
| TIC139703005.01_pg | A | 761.9 [761.1, 762.7] | 0.19 [0.18, 0.21] | 72 [71, 72] | 243 [243, 244] | 1.00 | 0.82 [0.69, 0.95] | 0.10 [0.09, 0.11] | 0.00 | 322 [312, 330] | 2.64 [2.63, 2.66] | 9.6 [9.3, 9.8] | 996 | 2731 / 63491 / 5 | – |  |  | 1493 | True | clean |
| TIC247205466.01_gaia | G | 3677.2 [3499.6, 3965.6] | 0.34 [0.33, 0.37] | 101 [101, 102] | 145 [144, 145] | 1.00 | 1.22 [1.10, 2.53] | 0.08 [0.01, 0.93] | 0.47 | 1572 [1353, 2151] | 14.95 [14.30, 16.01] | 10.1 [8.9, 12.7] | 991 | 708 / 349961 / 5132 | – |  | beyond_gaia_baseline | 289 | False | not_converged |
| TIC247205466.01_pg | A | 3592.9 [3484.2, 3768.9] | 0.34 [0.33, 0.35] | 101 [101, 102] | 144 [144, 145] | 1.00 | 1.18 [1.08, 1.90] | 0.04 [0.01, 0.89] | 0.23 | 1460 [1343, 1865] | 14.64 [14.19, 15.26] | 9.4 [8.9, 11.5] | 991 | 707 / 351186 / 5054 | – |  | beyond_gaia_baseline | 444 | False | not_converged |
| TIC76989773.01_pg | A | 1195.9 [1195.2, 1196.5] | 0.19 [0.18, 0.19] | 94 [94, 94] | 358 [358, 358] | 1.00 | 0.85 [0.80, 0.88] | 0.03 [0.02, 0.04] | 0.00 | 642 [628, 654] | 11.30 [11.29, 11.31] | 12.1 [11.8, 12.3] | 990 | 3072 / 1572675 / 3836 | – |  |  | 1544 | True | clean |
| TIC8673277.01_pg | A | 457.3 [456.5, 458.0] | 0.30 [0.27, 0.32] | 106 [105, 108] | 307 [306, 308] | 1.00 | 1.74 [1.48, 2.04] | 0.57 [0.53, 0.62] | 0.92 | 373 [362, 383] | 1.83 [1.79, 1.85] | 19.4 [18.8, 19.9] | 974 | 2115 / 5442 / 14 | – |  |  | 1599 | True | clean |
| TIC174157888.01_pg | A | 325.1 [324.5, 325.6] | 0.50 [0.48, 0.53] | 82 [81, 83] | 316 [315, 317] | 1.00 | 0.77 [0.63, 0.92] | 0.02 [0.01, 0.04] | 0.00 | 170 [166, 175] | 1.04 [1.01, 1.07] | 13.3 [12.8, 13.8] | 946 | 7883 / 5042 / 1 | – |  |  | 1487 | True | clean |
| TIC394179296.01_pg | A | 654.3 [653.2, 655.3] | 0.05 [0.02, 0.09] | 77 [76, 78] | 191 [190, 192] | 1.00 | 0.59 [0.48, 0.70] | 0.00 [0.00, 0.01] | 0.00 | 197 [193, 201] | 0.55 [0.54, 0.56] | 6.6 [6.5, 6.7] | 945 | 1757 / 2205 / 0 | – |  |  | 1305 | True | clean |
| TIC55753802.01_pg | A | 2190.7 [2168.3, 2214.0] | 0.62 [0.61, 0.63] | 18 [16, 21] | 189 [181, 197] | 1.00 | 0.67 [0.52, 0.84] | 0.08 [0.04, 0.12] | 0.00 | 143 [139, 147] | 3.20 [3.16, 3.25] | 2.2 [2.1, 2.3] | 934 | 1484 / 65286 / 1 | – |  | beyond_gaia_baseline | 407 | False | not_converged |
| TIC333127661.01_pg | A | 1972.9 [1957.1, 1987.8] | 0.16 [0.15, 0.17] | 104 [104, 104] | 337 [337, 338] | 1.00 | 0.69 [0.59, 0.83] | 0.02 [0.01, 0.03] | 0.00 | 520 [509, 533] | 3.48 [3.43, 3.52] | 5.8 [5.7, 6.0] | 930 | 2665 / 141667 / 47 | 44 [41, 47] |  | beyond_gaia_baseline | 1423 | True | clean |
| TIC418720347.01_pg | A | 3300.6 [3227.4, 3347.8] | 0.20 [0.16, 0.26] | 94 [92, 96] | 306 [299, 311] | 1.00 | 0.21 [0.17, 0.26] | 0.03 [0.01, 0.04] | 0.00 | 284 [278, 289] | 1.78 [1.46, 2.22] | 1.9 [1.9, 2.0] | 899 | 16248 / 159 / – | – |  | beyond_gaia_baseline | 795 | True | clean |
| TIC231010756.01_pg | A | 2286.5 [2277.6, 2294.6] | 0.59 [0.59, 0.60] | 81 [81, 81] | 105 [105, 105] | 1.00 | 0.36 [0.34, 0.39] | 0.01 [0.01, 0.01] | 0.00 | 428 [421, 435] | 17.92 [17.74, 18.12] | 5.1 [5.1, 5.2] | 885 | 20763 / 77187 / 4 | 38 [34, 42] |  | beyond_gaia_baseline | 1453 | True | clean |
| TIC231010756.01_gaia | G | 2287.9 [2278.3, 2296.0] | 0.59 [0.59, 0.60] | 81 [81, 81] | 105 [105, 105] | 1.00 | 0.37 [0.34, 0.39] | 0.01 [0.01, 0.01] | 0.00 | 427 [421, 434] | 17.94 [17.75, 18.13] | 5.1 [5.1, 5.2] | 885 | 20761 / 77201 / 4 | 39 [35, 43] |  | beyond_gaia_baseline | 1613 | True | clean |
| TIC219843981.01_pg | A | 636.5 [634.7, 644.0] | 0.72 [0.63, 0.78] | 76 [73, 80] | 83 [81, 85] | 1.00 | 1.30 [0.95, 1.47] | 0.55 [0.33, 0.64] | 0.64 | 421 [381, 442] | 1.46 [1.38, 1.53] | 23.8 [17.4, 27.9] | 874 | 6324 / 2267 / 3 | – |  |  | 435 | False | not_converged |
| TIC332488398.01_pg | A | 1359.9 [1351.5, 1368.4] | 0.51 [0.48, 0.53] | 85 [83, 87] | 181 [180, 183] | 1.00 | 0.50 [0.45, 0.55] | 0.00 [0.00, 0.01] | 0.00 | 519 [500, 539] | 10.72 [10.43, 11.01] | 9.8 [9.3, 10.4] | 873 | 24942 / 1810 / 456 | – |  |  | 1146 | True | clean |
| TIC371738956.01_pg | A | 1445.8 [1436.5, 1456.3] | 0.86 [0.81, 0.90] | 100 [99, 101] | 270 [269, 271] | 1.00 | 1.67 [1.16, 2.10] | 0.83 [0.03, 0.91] | 0.57 | 609 [567, 627] | 3.66 [3.44, 3.91] | 27.0 [22.4, 32.0] | 841 | 2015 / 12454 / – | – |  |  | 336 | False | not_converged;e_at_limit |
| TIC99013269.01_pg | A | 603.8 [603.6, 604.0] | 0.47 [0.47, 0.48] | 93 [92, 93] | 268 [268, 269] | 1.00 | 1.31 [1.30, 1.31] | 0.27 [0.27, 0.28] | 0.00 | 723 [721, 725] | 1.20 [1.19, 1.20] | 29.6 [29.5, 29.7] | 837 | 1 / 17742 / 160866 | – |  |  | 1326 | True | clean |
| TIC265613590.01_pg | A | 793.9 [793.7, 794.2] | 0.24 [0.24, 0.24] | 92 [92, 92] | 106 [106, 106] | 1.00 | 1.09 [0.93, 1.19] | 0.01 [0.00, 0.03] | 0.00 | 416 [405, 436] | 11.49 [11.48, 11.50] | 12.1 [11.7, 12.6] | 836 | 76 / 840307 / 8215 | 8 [6, 10] |  |  | 1032 | True | clean |
| TIC27654882.01_gaia | G | 2381.2 [2372.9, 2389.3] | 0.39 [0.38, 0.41] | 74 [74, 75] | 342 [342, 343] | 1.00 | 0.83 [0.78, 0.89] | 0.17 [0.16, 0.18] | 0.00 | 702 [691, 713] | 2.37 [2.35, 2.38] | 7.6 [7.5, 7.8] | 822 | 7120 / 32309 / 1 | – |  | beyond_gaia_baseline | 1459 | True | clean |
| TIC27654882.01_pg | A | 2381.4 [2373.5, 2389.0] | 0.39 [0.38, 0.41] | 74 [73, 75] | 343 [342, 343] | 1.00 | 0.83 [0.79, 0.88] | 0.17 [0.16, 0.18] | 0.00 | 703 [692, 714] | 2.37 [2.35, 2.38] | 7.6 [7.5, 7.8] | 822 | 7120 / 32304 / 1 | – |  | beyond_gaia_baseline | 1572 | True | clean |
| TIC469979014.01_pg | A | 2039.8 [2013.5, 2069.9] | 0.35 [0.31, 0.39] | 78 [77, 79] | 31 [30, 32] | 1.00 | 1.11 [0.95, 1.31] | 0.02 [0.01, 0.03] | 0.00 | 636 [624, 651] | 0.75 [0.74, 0.76] | 7.6 [7.3, 8.0] | 822 | 8253 / 4269 / 4 | – |  | beyond_gaia_baseline | 1364 | True | clean |
| TIC469979014.01_gaia | G | 2043.2 [2017.1, 2071.0] | 0.35 [0.31, 0.38] | 78 [76, 79] | 31 [30, 32] | 1.00 | 1.10 [0.94, 1.30] | 0.02 [0.01, 0.03] | 0.00 | 636 [622, 650] | 0.75 [0.74, 0.77] | 7.6 [7.3, 7.9] | 822 | 8253 / 4269 / 4 | – |  | beyond_gaia_baseline | 1266 | True | clean |
| TIC24972851.01_pg | A | 1381.5 [1379.2, 1383.7] | 0.27 [0.26, 0.28] | 51 [51, 52] | 156 [155, 156] | 1.00 | 0.98 [0.82, 1.17] | 0.09 [0.08, 0.11] | 0.00 | 394 [377, 412] | 2.43 [2.42, 2.44] | 6.6 [6.3, 6.9] | 819 | 681 / 85840 / 1 | – |  |  | 1408 | True | clean |
| TIC272609309.01_pg | A | 479.4 [479.0, 479.8] | 0.14 [0.12, 0.16] | 124 [123, 125] | 25 [23, 26] | 1.00 | 0.82 [0.68, 0.99] | 0.02 [0.02, 0.03] | 0.00 | 180 [175, 184] | 0.61 [0.60, 0.61] | 8.3 [8.1, 8.6] | 819 | 2122 / 8891 / 1 | – |  |  | 1567 | True | clean |
| TIC366972961.01_pg | A | 1445.6 [1442.6, 1448.2] | 0.21 [0.20, 0.22] | 144 [144, 145] | 273 [272, 274] | 1.00 | 0.91 [0.86, 0.96] | 0.00 [0.00, 0.01] | 0.00 | 291 [286, 296] | 1.80 [1.80, 1.81] | 4.5 [4.4, 4.6] | 818 | 1501 / 97317 / 3 | – |  |  | 1333 | True | clean |
| TIC356001283.01_pg | A | 1013.9 [1009.5, 1017.8] | 0.29 [0.26, 0.31] | 114 [112, 115] | 276 [275, 277] | 1.00 | 0.40 [0.32, 0.47] | 0.01 [0.00, 0.01] | 0.00 | 237 [230, 246] | 2.46 [2.42, 2.48] | 5.3 [5.2, 5.6] | 789 | 2354 / 8046 / 1 | – |  |  | 1484 | True | clean |
| TIC197886566.01_gaia | G | 2368.4 [2333.1, 2408.9] | 0.19 [0.18, 0.20] | 104 [103, 104] | 204 [204, 204] | 1.00 | 1.15 [1.12, 1.18] | 0.00 [0.00, 0.01] | 0.00 | 999 [986, 1014] | 9.43 [9.30, 9.56] | 9.5 [9.4, 9.6] | 783 | 369 / 128137 / 3402 | – |  | beyond_gaia_baseline | 1202 | True | clean |
| TIC197886566.01_pg | A | 2370.1 [2339.3, 2405.9] | 0.19 [0.18, 0.20] | 104 [104, 104] | 204 [204, 204] | 1.00 | 1.16 [1.13, 1.18] | 0.00 [0.00, 0.01] | 0.00 | 1000 [987, 1013] | 9.44 [9.31, 9.56] | 9.5 [9.4, 9.6] | 783 | 368 / 127056 / 3487 | – |  | beyond_gaia_baseline | 1081 | True | clean |
| TIC229804573.01_pg | A | 723.9 [723.6, 724.1] | 0.20 [0.20, 0.21] | 70 [70, 70] | 299 [298, 299] | 1.00 | 1.08 [0.95, 1.18] | 0.01 [0.00, 0.02] | 0.00 | 383 [375, 396] | 12.46 [12.42, 12.50] | 11.9 [11.6, 12.3] | 778 | 179 / 551258 / 1255 | – |  |  | 1276 | True | clean |
| TIC166773165.01_pg | A | 2280.2 [2266.4, 2293.6] | 0.06 [0.04, 0.09] | 79 [79, 80] | 23 [22, 23] | 1.00 | 0.45 [0.37, 0.56] | 0.00 [0.00, 0.00] | 0.00 | 277 [272, 284] | 2.38 [2.35, 2.41] | 2.7 [2.6, 2.7] | 766 | 4630 / 14677 / 830 | 35 [31, 39] |  | beyond_gaia_baseline | 1186 | True | clean |
| TIC140493525.01_gaia | G | 524.3 [523.3, 525.2] | 0.59 [0.55, 0.62] | 97 [94, 101] | 182 [178, 185] | 1.00 | 1.05 [0.89, 1.25] | 0.29 [0.23, 0.58] | 0.45 | 315 [303, 328] | 1.44 [1.36, 1.54] | 18.1 [17.2, 18.9] | 762 | 2347 / 442 / 1 | – |  |  | 1482 | True | clean |
| TIC123625970.01_pg | A | 2313.0 [2309.0, 2320.8] | 0.19 [0.16, 0.22] | 18 [14, 24] | 355 [342, 0] | 0.96 | 6.85 [1.18, 11.16] | 0.97 [0.01, 0.99] | 0.66 | 690 [500, 827] | 10.63 [10.39, 10.88] | 6.7 [4.9, 8.0] | 755 | 765 / 3118 / 132 | – |  | beyond_gaia_baseline | 473 | False | not_converged;M3>=5 |
| TIC298246821.01_pg | A | 468.6 [461.5, 474.2] | 0.82 [0.73, 0.87] | 89 [73, 107] | 4 [320, 45] | 0.94 | 0.23 [0.19, 0.28] | 0.05 [0.02, 0.06] | 0.00 | 71 [64, 76] | 0.79 [0.68, 0.97] | 7.2 [5.7, 9.7] | 752 | 7130 / 1 / 0 | – |  | e_grid_edge;gaia_acceleration | 350 | False | not_converged |
| TIC121048789.01_gaia | G | 2402.8 [2366.7, 2452.9] | 0.20 [0.18, 0.21] | 97 [97, 97] | 313 [313, 313] | 1.00 | 1.48 [1.07, 2.15] | 0.81 [0.01, 0.93] | 0.52 | 1248 [1032, 1447] | 19.79 [19.30, 20.30] | 11.7 [9.5, 13.8] | 708 | 32 / 31127 / 13422 | – |  | alias_ambiguous | 382 | False | not_converged |
| TIC309434176.01_pg | A | 1081.8 [1080.4, 1083.3] | 0.25 [0.24, 0.26] | 95 [95, 96] | 75 [75, 76] | 1.00 | 0.54 [0.45, 0.66] | 0.00 [0.00, 0.00] | 0.00 | 206 [204, 208] | 1.70 [1.68, 1.71] | 4.4 [4.4, 4.5] | 705 | 3636 / 16162 / 123 | 12 [7, 16] |  |  | 1398 | True | clean |
| TIC357979050.01_pg | A | 2424.5 [2150.7, 2974.9] | 0.43 [0.22, 0.54] | 94 [79, 107] | 155 [147, 163] | 1.00 | 1.42 [1.13, 1.80] | 0.41 [0.35, 0.46] | 0.49 | 978 [881, 1133] | 0.46 [0.36, 0.76] | 10.5 [8.6, 12.6] | 688 | 26761 / 67 / 0 | 14 [6, 24] |  | beyond_gaia_baseline | 319 | False | not_converged |
| TIC264508409.01_pg | A | 547.6 [547.0, 548.1] | 0.25 [0.24, 0.26] | 152 [151, 153] | 302 [300, 303] | 1.00 | 1.19 [1.18, 1.20] | 0.00 [0.00, 0.00] | 0.00 | 216 [209, 223] | 1.09 [1.09, 1.10] | 9.1 [8.8, 9.4] | 680 | 415 / 34121 / 1070 | – |  |  | 1009 | True | clean |
| TIC300972613.01_pg | A | 1785.6 [1778.6, 1792.5] | 0.20 [0.17, 0.22] | 94 [93, 95] | 1 [1, 2] | 1.00 | 0.92 [0.73, 1.10] | 0.00 [0.00, 0.00] | 0.00 | 656 [639, 672] | 10.44 [10.32, 10.55] | 8.3 [8.1, 8.5] | 677 | 415 / 7567 / 135 | – |  | beyond_gaia_baseline | 1191 | True | clean |
| TIC300560295.01_pg | A | 2226.4 [2205.8, 2246.1] | 0.12 [0.11, 0.12] | 109 [109, 109] | 94 [93, 94] | 1.00 | 1.58 [1.25, 1.74] | 0.86 [0.12, 0.91] | 0.83 | 1143 [1108, 1173] | 7.63 [7.54, 7.72] | 11.3 [11.1, 11.6] | 676 | 979 / 234822 / 127 | – |  | beyond_gaia_baseline | 664 | True | clean |
| TIC300560295.01_gaia | G | 2226.4 [2206.9, 2247.0] | 0.12 [0.11, 0.12] | 109 [109, 109] | 94 [93, 94] | 1.00 | 1.57 [1.40, 1.72] | 0.87 [0.83, 0.90] | 0.87 | 1142 [1117, 1166] | 7.63 [7.54, 7.72] | 11.3 [11.1, 11.5] | 676 | 976 / 233986 / 127 | – |  | beyond_gaia_baseline | 769 | True | clean |
| TIC12790306.01_pg | A | 54.7 [54.7, 54.7] | 0.00 [0.00, 0.01] | 75 [73, 77] | 321 [319, 323] | 1.00 | 5.13 [4.63, 5.92] | 0.03 [0.02, 0.04] | 0.00 | 86 [84, 89] | 0.41 [0.39, 0.42] | 34.5 [33.4, 35.5] | 663 | 590 / 951 / 948711 | – |  |  | 1226 | True | M3>=5 |
| TIC143022688.01_pg | A | 2083.3 [2070.9, 2147.3] | 0.84 [0.81, 0.86] | 65 [59, 71] | 273 [264, 294] | 1.00 | 0.22 [0.18, 0.27] | 0.06 [0.04, 0.10] | 0.01 | 259 [247, 328] | 6.03 [5.19, 7.17] | 5.2 [4.8, 6.2] | 662 | 13007 / 52 / 4 | – |  | beyond_gaia_baseline | 434 | False | not_converged |
| TIC331947033.01_pg | A | 218.9 [218.8, 219.0] | 0.59 [0.59, 0.60] | 93 [92, 93] | 8 [7, 8] | 0.92 | 1.07 [0.98, 1.14] | 0.02 [0.01, 0.05] | 0.00 | 194 [188, 206] | 2.50 [2.49, 2.53] | 24.1 [23.4, 25.8] | 654 | 2 / 25228 / 5516 | – |  |  | 301 | False | not_converged |
| TIC367106469.01_pg | A | 1580.9 [1574.6, 1587.1] | 0.38 [0.37, 0.40] | 126 [125, 126] | 240 [239, 241] | 1.00 | 0.33 [0.27, 0.39] | 0.00 [0.00, 0.01] | 0.00 | 204 [200, 208] | 2.68 [2.66, 2.70] | 3.2 [3.2, 3.3] | 651 | 3169 / 41019 / – | – |  |  | 1275 | True | clean |
| TIC387107961.01_pg | A | 447.3 [447.0, 447.7] | 0.54 [0.52, 0.56] | 93 [91, 96] | 5 [3, 7] | 1.00 | 1.66 [1.40, 1.86] | 0.64 [0.60, 0.69] | 0.93 | 326 [322, 330] | 0.80 [0.77, 0.82] | 22.4 [21.8, 23.2] | 645 | 6755 / 897 / 1 | – |  |  | 1492 | True | clean |
| TIC71612483.01_pg | A | 80.8 [80.8, 80.9] | 0.24 [0.23, 0.25] | 86 [85, 86] | 138 [138, 139] | 1.00 | 1.18 [1.08, 1.98] | 0.05 [0.02, 0.83] | 0.16 | 123 [114, 153] | 0.79 [0.79, 0.80] | 34.7 [32.3, 43.3] | 642 | 213 / 8925 / 4151 | – |  |  | 316 | False | not_converged |
| TIC93316328.01_pg | A | 422.7 [422.3, 423.0] | 0.32 [0.30, 0.33] | 56 [55, 57] | 162 [161, 163] | 1.00 | 0.31 [0.26, 0.38] | 0.00 [0.00, 0.01] | 0.00 | 100 [98, 103] | 1.44 [1.43, 1.45] | 5.5 [5.4, 5.7] | 640 | 534 / 41787 / 1 | – |  |  | 1424 | True | clean |
| TIC82580956.01_pg | A | 1228.6 [1221.1, 1235.3] | 0.47 [0.42, 0.51] | 96 [82, 108] | 268 [251, 292] | 1.00 | 5.04 [4.57, 5.72] | 0.47 [0.43, 0.49] | 0.86 | 979 [947, 1010] | 0.55 [0.40, 0.71] | 21.5 [21.0, 22.1] | 635 | 8041 / 16 / 0 | – |  | gaia_acceleration | 606 | False | not_converged;M3>=5 |
| TIC470208013.01_gaia | G | 2226.2 [2174.7, 2304.0] | 0.37 [0.34, 0.40] | 124 [121, 126] | 77 [74, 81] | 1.00 | 0.34 [0.28, 0.42] | 0.05 [0.05, 0.06] | 0.00 | 222 [217, 228] | 0.95 [0.93, 1.00] | 2.5 [2.4, 2.5] | 634 | 7531 / 5103 / 1 | 40 [35, 46] |  | e_grid_edge | 1153 | True | clean |
| TIC202490797.01_gaia | G | 2988.0 [2819.6, 3132.8] | 0.63 [0.61, 0.65] | 72 [71, 72] | 321 [321, 322] | 1.00 | 2.47 [1.91, 3.16] | 0.69 [0.64, 0.75] | 0.95 | 1568 [1306, 1794] | 5.98 [5.68, 6.23] | 14.9 [13.0, 16.6] | 626 | 1273 / 17400 / 8 | – |  |  | 704 | True | clean |
| TIC121945407.01_pg | A | 45.5 [45.5, 45.5] | 0.00 [0.00, 0.00] | 94 [93, 95] | 261 [261, 262] | 1.00 | 2.78 [2.14, 3.47] | 0.97 [0.92, 0.99] | 0.96 | 123 [108, 137] | 0.62 [0.62, 0.63] | 59.1 [51.6, 65.8] | 617 | 69 / 6810 / 815720 | – |  |  | 742 | True | clean |
| TIC327259175.01_pg | A | 1204.8 [1203.5, 1206.2] | 0.38 [0.37, 0.38] | 58 [58, 59] | 220 [220, 221] | 1.00 | 4.22 [3.66, 5.01] | 0.86 [0.80, 0.92] | 1.00 | 970 [949, 992] | 6.79 [6.77, 6.81] | 19.9 [19.5, 20.4] | 615 | 2231 / 195892 / 425 | – |  |  | 1299 | True | clean |
| TIC239022536.01_pg | A | 622.8 [622.5, 623.0] | 0.34 [0.34, 0.35] | 68 [68, 69] | 199 [199, 200] | 1.00 | 1.20 [1.13, 1.23] | 0.07 [0.06, 0.07] | 0.00 | 408 [402, 413] | 4.98 [4.96, 5.01] | 16.0 [15.7, 16.3] | 598 | 6438 / 83040 / 6 | – |  |  | 1399 | True | clean |
| TIC470124714.01_pg | A | 761.9 [759.5, 764.1] | 0.14 [0.09, 0.19] | 89 [88, 90] | 154 [153, 156] | 1.00 | 0.91 [0.78, 1.07] | 0.31 [0.27, 0.41] | 0.35 | 386 [373, 401] | 0.80 [0.79, 0.82] | 11.2 [10.8, 11.8] | 597 | 2712 / 2564 / 16 | – |  |  | 1467 | True | clean |
| TIC294197236.01_pg | A | 1694.4 [1684.1, 1707.2] | 0.53 [0.52, 0.54] | 123 [122, 124] | 98 [97, 99] | 1.00 | 0.68 [0.61, 0.77] | 0.03 [0.01, 0.05] | 0.00 | 342 [316, 381] | 1.87 [1.85, 1.88] | 5.7 [5.2, 6.3] | 596 | 43 / 50847 / 2 | – |  |  | 996 | True | clean |
| TIC291145873.01_gaia | G | 2364.3 [2341.4, 2390.4] | 0.41 [0.40, 0.42] | 47 [46, 49] | 121 [119, 122] | 1.00 | 1.13 [0.91, 1.45] | 0.02 [0.01, 0.07] | 0.00 | 441 [403, 529] | 6.88 [6.72, 7.06] | 4.6 [4.2, 5.6] | 591 | 52 / 92388 / 55 | 63 [58, 68] |  | e_grid_edge | 698 | True | clean |
| TIC122070918.01_pg | A | 752.9 [750.4, 755.3] | 0.27 [0.24, 0.30] | 104 [104, 105] | 164 [163, 164] | 1.00 | 0.68 [0.56, 0.81] | 0.01 [0.00, 0.01] | 0.00 | 246 [241, 253] | 0.68 [0.67, 0.69] | 7.6 [7.4, 7.8] | 585 | 716 / 8450 / 3 | – |  |  | 1342 | True | clean |
| TIC364186087.01_pg | A | 1029.3 [1025.3, 1033.6] | 0.06 [0.02, 0.09] | 94 [93, 96] | 351 [350, 353] | 1.00 | 0.38 [0.32, 0.45] | 0.03 [0.03, 0.05] | 0.00 | 304 [294, 314] | 1.07 [1.05, 1.08] | 6.5 [6.2, 6.7] | 583 | 1106 / 3638 / – | – |  |  | 1506 | True | clean |
| TIC165310952.01_pg | A | 2034.2 [1992.9, 2079.4] | 0.41 [0.37, 0.45] | 45 [41, 48] | 167 [165, 170] | 1.00 | 1.93 [1.59, 2.27] | 0.19 [0.16, 0.22] | 0.10 | 591 [563, 615] | 1.27 [1.23, 1.31] | 7.5 [6.8, 8.0] | 576 | 920 / 5005 / 1 | – |  | beyond_gaia_baseline;gaia_acceleration | 1253 | True | clean |
| TIC76698707.01_pg | A | 144.4 [144.4, 144.5] | 0.26 [0.25, 0.27] | 86 [86, 87] | 208 [207, 209] | 1.00 | 1.14 [1.06, 1.19] | 0.01 [0.00, 0.03] | 0.00 | 172 [168, 178] | 1.11 [1.10, 1.12] | 27.0 [26.4, 28.0] | 572 | 98 / 12303 / 11676 | – |  |  | 1184 | True | clean |
| TIC123042728.01_pg | A | 106.0 [106.0, 106.0] | 0.56 [0.53, 0.58] | 77 [76, 79] | 206 [204, 208] | 1.00 | 17.02 [14.83, 18.77] | 0.53 [0.52, 0.53] | 1.00 | 270 [261, 279] | 0.81 [0.78, 0.83] | 80.7 [76.6, 84.4] | 564 | 1090 / 2091 / 11 | – |  |  | 1169 | True | M3>=5 |
| TIC178938437.01_pg | A | 1981.8 [1954.4, 2018.2] | 0.92 [0.91, 0.94] | 111 [83, 143] | 106 [101, 114] | 1.00 | 0.89 [0.70, 1.40] | 0.11 [0.08, 0.24] | 0.09 | 224 [194, 271] | 2.45 [2.22, 2.67] | 14.6 [13.4, 16.2] | 547 | 2541 / 393 / 0 | – | i | beyond_gaia_baseline | 368 | False | not_converged;e_at_limit |
| TIC438071843.01_pg | A | 1346.0 [1342.5, 1349.5] | 0.07 [0.07, 0.08] | 95 [95, 95] | 303 [303, 304] | 1.00 | 1.11 [1.02, 1.19] | 0.02 [0.01, 0.03] | 0.00 | 676 [655, 700] | 2.65 [2.64, 2.66] | 11.0 [10.6, 11.4] | 537 | 317 / 85093 / 380 | – |  |  | 1474 | True | clean |
| TIC320268279.01_pg | A | 828.9 [827.2, 830.5] | 0.47 [0.45, 0.49] | 115 [114, 116] | 106 [105, 107] | 1.00 | 0.77 [0.63, 0.95] | 0.01 [0.00, 0.03] | 0.00 | 270 [259, 289] | 0.71 [0.70, 0.72] | 8.1 [7.7, 8.7] | 528 | 444 / 8907 / 0 | – |  |  | 1408 | True | clean |
| TIC140212820.01_pg | A | 433.9 [433.7, 434.2] | 0.38 [0.37, 0.40] | 97 [96, 97] | 76 [76, 77] | 1.00 | 2.03 [1.95, 2.15] | 0.94 [0.92, 0.95] | 1.00 | 426 [416, 438] | 0.80 [0.79, 0.80] | 25.0 [24.5, 25.9] | 516 | 115 / 13993 / 469 | – |  |  | 1227 | True | clean |
| TIC424723563.01_pg | A | 2247.1 [2202.8, 2294.5] | 0.63 [0.58, 0.69] | 131 [123, 139] | 84 [75, 91] | 1.00 | 0.25 [0.21, 0.31] | 0.01 [0.00, 0.01] | 0.00 | 176 [154, 205] | 1.09 [1.00, 1.17] | 2.2 [2.0, 2.5] | 507 | 537 / 239 / 102 | – |  | e_grid_edge;beyond_gaia_baseline | 973 | True | clean |
| TIC150326668.01_pg | A | 3583.0 [3254.3, 3808.8] | 0.37 [0.34, 0.40] | 93 [92, 93] | 241 [240, 241] | 1.00 | 0.67 [0.54, 0.80] | 0.01 [0.00, 0.04] | 0.00 | 783 [701, 859] | 2.59 [2.36, 2.76] | 5.1 [4.9, 5.5] | 507 | 23 / 56914 / 17 | – |  | beyond_gaia_baseline | 822 | True | clean |
| TIC255802749.01_pg | A | 173.8 [173.7, 173.9] | 0.23 [0.22, 0.25] | 83 [81, 85] | 285 [284, 287] | 1.00 | 1.01 [0.93, 1.08] | 0.03 [0.02, 0.03] | 0.00 | 103 [100, 106] | 0.41 [0.40, 0.42] | 13.4 [13.0, 13.8] | 506 | 2945 / 1365 / 152 | – |  |  | 1566 | True | clean |
| TIC337470211.01_pg | A | 1562.9 [1557.1, 1569.1] | 0.25 [0.24, 0.26] | 130 [129, 130] | 157 [157, 158] | 1.00 | 0.53 [0.44, 0.63] | 0.13 [0.10, 0.74] | 0.24 | 462 [427, 492] | 7.79 [7.74, 7.84] | 6.7 [6.1, 7.1] | 501 | 718 / 76699 / 8 | 40 [33, 47] |  |  | 1271 | True | clean |
| TIC141685465.01_pg | A | 1202.8 [1195.4, 1210.8] | 0.73 [0.69, 0.78] | 70 [55, 99] | 122 [81, 154] | 0.92 | 1.47 [1.22, 1.92] | 0.46 [0.38, 0.54] | 0.60 | 456 [444, 468] | 0.51 [0.21, 0.84] | 17.6 [15.2, 20.8] | 498 | 1840 / 9 / 0 | – | i |  | 386 | False | not_converged |
| TIC52280468.01_pg | A | 551.5 [551.1, 552.0] | 0.13 [0.12, 0.14] | 174 [171, 176] | 195 [179, 209] | 1.00 | 0.39 [0.22, 0.66] | 0.19 [0.06, 0.56] | 0.20 | 26 [19, 34] | 3.06 [3.04, 3.07] | 1.0 [0.7, 1.4] | 498 | 32 / 57427 / 1 | – |  |  | 334 | False | not_converged |
| TIC41536849.01_pg | A | 1392.7 [1390.7, 1394.7] | 0.71 [0.70, 0.72] | 87 [86, 87] | 330 [329, 330] | 1.00 | 0.25 [0.19, 0.35] | 0.05 [0.02, 0.10] | 0.00 | 270 [227, 333] | 3.50 [3.45, 3.54] | 6.4 [5.3, 7.8] | 492 | 11 / 32782 / 0 | – |  |  | 635 | False | not_converged |
| TIC275423476.01_pg | A | 2529.3 [2333.1, 2668.4] | 0.66 [0.55, 0.77] | 87 [78, 93] | 227 [222, 233] | 1.00 | 1.47 [1.20, 1.82] | 0.19 [0.17, 0.61] | 0.30 | 874 [801, 931] | 0.74 [0.68, 0.82] | 11.8 [10.3, 15.4] | 491 | 1349 / 1033 / 2 | – |  | beyond_gaia_baseline | 626 | False | not_converged |
| TIC67808952.01_pg | A | 81.8 [81.7, 82.0] | 0.33 [0.27, 0.39] | 95 [89, 100] | 46 [29, 71] | 0.95 | 19.46 [18.49, 19.86] | 1.00 [1.00, 1.00] | 1.00 | 422 [408, 432] | 0.38 [0.37, 0.41] | 123.5 [120.4, 127.4] | 491 | 1577 / 4 / 1 | – |  | e_grid_edge;gaia_acceleration | 353 | False | not_converged;M3>=5 |
| TIC193867475.01_gaia | G | 180.3 [180.2, 180.4] | 0.61 [0.60, 0.63] | 98 [97, 99] | 29 [28, 30] | 1.00 | 2.50 [2.08, 3.03] | 0.94 [0.88, 0.98] | 1.00 | 277 [255, 301] | 0.69 [0.67, 0.70] | 44.5 [40.9, 48.2] | 489 | 124 / 8966 / 2820 | – |  | gaia_scan_alias | 1200 | True | clean |
| TIC350480660.01_gaia | G | 3617.5 [3456.9, 3886.8] | 0.43 [0.42, 0.45] | 90 [90, 90] | 122 [122, 123] | 1.00 | 0.72 [0.55, 1.15] | 0.05 [0.01, 0.15] | 0.11 | 738 [622, 1110] | 3.83 [3.60, 4.21] | 5.4 [4.7, 7.6] | 480 | 102 / 25998 / 93 | – |  | beyond_gaia_baseline | 477 | False | not_converged |
| TIC350480660.01_pg | A | 3213.0 [3161.3, 3239.2] | 0.41 [0.40, 0.42] | 90 [90, 90] | 123 [122, 123] | 1.00 | 0.52 [0.44, 0.64] | 0.01 [0.00, 0.02] | 0.00 | 552 [530, 584] | 3.28 [3.20, 3.34] | 4.5 [4.3, 4.7] | 475 | 96 / 25910 / 91 | – |  | beyond_gaia_baseline | 1023 | True | clean |
| TIC196920546.01_pg | A | 1396.7 [1380.8, 1416.4] | 0.50 [0.48, 0.51] | 59 [58, 59] | 293 [292, 294] | 1.00 | 0.38 [0.31, 0.48] | 0.06 [0.05, 0.08] | 0.00 | 241 [224, 265] | 1.05 [1.04, 1.08] | 4.4 [4.2, 4.9] | 474 | 1075 / 18024 / 0 | – |  |  | 1253 | True | clean |
| TIC424723563.01_gaia | G | 2521.4 [2500.9, 2565.0] | 0.88 [0.86, 0.90] | 131 [120, 140] | 236 [227, 247] | 0.96 | 0.32 [0.25, 0.42] | 0.04 [0.02, 0.06] | 0.00 | 126 [112, 147] | 1.10 [0.93, 1.24] | 4.5 [3.5, 5.2] | 470 | 539 / 54 / 49 | – |  | e_grid_edge;beyond_gaia_baseline | 584 | False | not_converged;e_at_limit |
| TIC384031569.01_pg | A | 1528.5 [1515.3, 1539.0] | 0.38 [0.37, 0.40] | 90 [89, 90] | 148 [148, 149] | 1.00 | 1.58 [1.33, 1.95] | 0.53 [0.21, 0.58] | 0.54 | 806 [791, 824] | 1.52 [1.50, 1.54] | 12.5 [12.3, 12.8] | 465 | 3742 / 18113 / 1 | – |  |  | 1237 | True | clean |
| TIC381011161.01_pg | A | 1067.4 [1061.2, 1073.2] | 0.18 [0.14, 0.22] | 44 [41, 47] | 188 [183, 191] | 1.00 | 0.68 [0.57, 0.79] | 0.11 [0.08, 0.13] | 0.00 | 223 [210, 235] | 0.32 [0.31, 0.33] | 4.7 [4.5, 5.0] | 461 | 506 / 2288 / 4 | – |  |  | 1357 | True | clean |
| TIC435863262.01_pg | A | 904.8 [903.7, 906.2] | 0.34 [0.33, 0.35] | 86 [85, 86] | 197 [196, 197] | 1.00 | 1.57 [1.34, 1.79] | 0.79 [0.74, 0.85] | 0.94 | 614 [600, 627] | 1.88 [1.87, 1.89] | 16.6 [16.2, 17.0] | 455 | 10704 / 43143 / 2622 | – |  |  | 1661 | True | clean |
| TIC431633352.01_pg | A | 838.7 [836.7, 840.8] | 0.31 [0.29, 0.33] | 81 [80, 81] | 73 [72, 74] | 1.00 | 1.09 [0.96, 1.18] | 0.01 [0.00, 0.02] | 0.00 | 481 [468, 495] | 0.95 [0.94, 0.97] | 13.5 [13.1, 13.9] | 453 | 50 / 8356 / 0 | – |  |  | 1139 | True | clean |
| TIC441687696.01_pg | A | 1721.0 [1699.2, 1745.8] | 0.50 [0.47, 0.53] | 60 [58, 61] | 140 [139, 142] | 1.00 | 0.28 [0.23, 0.34] | 0.00 [0.00, 0.01] | 0.00 | 183 [175, 192] | 0.54 [0.52, 0.55] | 2.8 [2.6, 3.0] | 444 | 519 / 5580 / 0 | – |  |  | 1231 | True | clean |
| TIC237944385.01_pg | A | 1227.9 [1221.5, 1233.9] | 0.35 [0.31, 0.39] | 72 [65, 82] | 6 [355, 16] | 1.00 | 1.65 [1.42, 2.04] | 0.45 [0.36, 0.51] | 0.61 | 676 [653, 704] | 1.04 [0.89, 1.22] | 13.6 [13.3, 14.0] | 436 | 6234 / 52 / 0 | – |  | e_grid_edge;gaia_acceleration | 897 | True | clean |
| TIC79403459.01_pg | A | 1216.1 [1208.8, 1225.1] | 0.57 [0.53, 0.61] | 46 [44, 48] | 244 [241, 246] | 1.00 | 0.51 [0.42, 0.61] | 0.01 [0.00, 0.02] | 0.00 | 211 [201, 223] | 12.82 [12.54, 13.10] | 5.6 [5.3, 6.0] | 434 | 394 / 4224 / 1 | – |  |  | 1209 | True | clean |
| TIC333868181.01_gaia | G | 2657.8 [2632.0, 2686.4] | 0.27 [0.26, 0.28] | 72 [72, 72] | 287 [287, 288] | 1.00 | 0.49 [0.38, 0.61] | 0.13 [0.09, 0.16] | 0.01 | 555 [471, 626] | 3.44 [3.38, 3.50] | 4.8 [4.1, 5.5] | 424 | 87 / 36678 / 0 | 26 [19, 33] |  | beyond_gaia_baseline | 706 | True | clean |
| TIC343757299.01_gaia | G | 2779.2 [2746.7, 2812.1] | 0.66 [0.64, 0.68] | 122 [120, 124] | 317 [316, 319] | 1.00 | 0.28 [0.23, 0.34] | 0.00 [0.00, 0.00] | 0.00 | 149 [140, 157] | 1.30 [1.27, 1.33] | 1.7 [1.6, 1.8] | 414 | 34 / 4627 / 287 | 72 [67, 78] |  |  | 1272 | True | clean |
| TIC275537496.01_gaia | G | 534.7 [521.4, 540.3] | 0.13 [0.04, 0.34] | 46 [40, 53] | 153 [135, 200] | 0.95 | 0.36 [0.29, 0.46] | 0.04 [0.03, 0.05] | 0.00 | 70 [59, 82] | 0.20 [0.17, 0.22] | 3.0 [2.7, 3.7] | 413 | 566 / 223 / 1 | – |  |  | 602 | False | not_converged |
| TIC306272819.01_pg | A | 973.6 [968.9, 978.0] | 0.56 [0.44, 0.66] | 84 [81, 87] | 281 [277, 284] | 1.00 | 0.53 [0.42, 0.66] | 0.04 [0.02, 0.06] | 0.00 | 235 [222, 252] | 0.79 [0.71, 0.86] | 7.4 [6.4, 9.3] | 412 | 2016 / 86 / 4 | – |  |  | 399 | False | not_converged |
| TIC99931724.01_pg | A | 886.7 [882.8, 890.7] | 0.11 [0.07, 0.16] | 51 [49, 53] | 40 [34, 217] | 0.53 | 1.15 [1.10, 1.19] | 0.01 [0.00, 0.01] | 0.00 | 444 [412, 473] | 0.57 [0.56, 0.59] | 11.0 [10.2, 11.7] | 411 | 0 / 3652 / 1 | – |  |  | 289 | False | not_converged |
| TIC368180294.01_pg | A | 1359.4 [1340.1, 1379.2] | 0.88 [0.83, 0.92] | 98 [96, 100] | 291 [288, 294] | 1.00 | 2.26 [1.81, 2.87] | 0.08 [0.04, 0.13] | 0.00 | 559 [501, 645] | 1.33 [1.15, 1.64] | 18.8 [15.7, 24.2] | 409 | 1821 / 1099 / 0 | – |  | e_grid_edge;gaia_acceleration | 726 | True | e_at_limit |
| TIC126763885.01_gaia | G | 3737.7 [3325.0, 4407.2] | 0.45 [0.41, 0.50] | 72 [71, 74] | 156 [153, 158] | 1.00 | 0.78 [0.65, 0.95] | 0.06 [0.03, 0.08] | 0.00 | 863 [761, 1007] | 3.00 [2.43, 3.99] | 6.1 [5.7, 6.6] | 398 | 290 / 15855 / 26 | – |  | gaia_scan_alias;e_grid_edge | 782 | True | clean |
| TIC316660881.01_pg | A | 1359.8 [1348.4, 1371.0] | 0.48 [0.42, 0.53] | 140 [136, 145] | 162 [156, 168] | 1.00 | 1.97 [1.50, 2.45] | 0.46 [0.26, 0.52] | 0.58 | 498 [455, 543] | 0.20 [0.19, 0.22] | 9.1 [8.3, 9.9] | 397 | 502 / 807 / 7 | – |  |  | 1115 | True | clean |
| TIC167795859.01_pg | A | 1272.3 [1264.6, 1278.7] | 0.26 [0.23, 0.31] | 62 [60, 64] | 88 [85, 90] | 1.00 | 0.54 [0.45, 0.65] | 0.01 [0.00, 0.02] | 0.00 | 313 [302, 326] | 0.84 [0.83, 0.86] | 5.7 [5.4, 5.9] | 397 | 312 / 1918 / 17 | – |  |  | 1404 | True | clean |
| TIC167795859.01_gaia | G | 1272.5 [1263.8, 1278.6] | 0.27 [0.22, 0.31] | 62 [60, 65] | 87 [85, 90] | 1.00 | 0.54 [0.44, 0.64] | 0.01 [0.00, 0.01] | 0.00 | 313 [303, 324] | 0.85 [0.83, 0.86] | 5.7 [5.5, 5.9] | 397 | 312 / 1924 / 17 | – |  |  | 1349 | True | clean |
| TIC421285598.01_pg | A | 1320.0 [1251.3, 1341.0] | 0.27 [0.05, 0.76] | 103 [91, 119] | 198 [183, 214] | 1.00 | 1.47 [1.28, 2.21] | 0.46 [0.39, 0.53] | 0.59 | 736 [444, 868] | 0.27 [0.23, 0.30] | 14.0 [12.7, 17.8] | 397 | 3767 / 90 / 0 | – |  |  | 384 | False | not_converged |
| TIC278956474.01_pg | A | 1215.8 [1209.1, 1223.4] | 0.23 [0.22, 0.25] | 90 [89, 90] | 61 [61, 62] | 1.00 | 1.19 [1.06, 1.75] | 0.06 [0.01, 0.89] | 0.38 | 722 [659, 837] | 1.34 [1.32, 1.35] | 13.4 [12.3, 15.6] | 385 | 145 / 15864 / 4 | – |  |  | 389 | False | not_converged |
| TIC333868181.01_pg | A | 2262.0 [2173.8, 2425.7] | 0.22 [0.20, 0.24] | 70 [69, 71] | 107 [288, 108] | 0.77 | 0.22 [0.18, 0.27] | 0.01 [0.00, 0.02] | 0.00 | 244 [219, 276] | 2.78 [2.62, 3.03] | 2.4 [2.3, 2.6] | 379 | 10 / 34583 / 0 | 24 [17, 30] |  | beyond_gaia_baseline | 322 | False | not_converged |
| TIC24606516.01_pg | A | 1652.3 [1643.3, 1661.5] | 0.48 [0.47, 0.50] | 94 [94, 95] | 293 [293, 294] | 1.00 | 1.94 [1.69, 2.21] | 0.89 [0.85, 0.94] | 0.99 | 960 [925, 1007] | 2.75 [2.72, 2.78] | 16.3 [15.7, 17.0] | 376 | 290 / 18658 / 0 | – |  |  | 1401 | True | clean |
| TIC315937374.01_pg | A | 665.2 [662.7, 667.7] | 0.22 [0.19, 0.26] | 100 [99, 100] | 109 [108, 110] | 1.00 | 1.21 [1.01, 1.46] | 0.04 [0.02, 0.05] | 0.00 | 308 [288, 329] | 1.18 [1.16, 1.20] | 10.5 [9.8, 11.1] | 376 | 300 / 6809 / 5 | – |  |  | 1599 | True | clean |
| TIC167208380.01_pg | A | 909.3 [907.2, 911.2] | 0.53 [0.52, 0.55] | 116 [115, 116] | 152 [151, 153] | 1.00 | 2.74 [1.83, 3.70] | 0.70 [0.63, 0.73] | 0.86 | 650 [518, 716] | 0.98 [0.97, 0.99] | 20.6 [16.3, 22.7] | 374 | 33 / 20664 / 83 | 27 [21, 34] |  |  | 639 | False | not_converged |
| TIC322493523.01_pg | A | 1062.9 [1058.4, 1067.3] | 0.71 [0.68, 0.73] | 97 [96, 98] | 25 [24, 26] | 1.00 | 0.60 [0.50, 0.73] | 0.05 [0.04, 0.07] | 0.00 | 250 [235, 268] | 0.88 [0.86, 0.89] | 9.2 [8.3, 10.2] | 373 | 878 / 7504 / 5 | – |  |  | 1444 | True | clean |
| TIC276162169.01_pg | A | 117.7 [117.7, 117.8] | 0.34 [0.28, 0.39] | 91 [88, 94] | 260 [256, 263] | 1.00 | 3.80 [3.32, 4.42] | 0.61 [0.57, 0.65] | 0.99 | 216 [209, 223] | 0.09 [0.08, 0.10] | 43.0 [41.3, 44.6] | 371 | 999 / 276 / 0 | – |  |  | 1380 | True | clean |
| TIC126602778.01_gaia | G | 338.3 [337.4, 339.2] | 0.25 [0.18, 0.32] | 71 [64, 79] | 298 [289, 307] | 1.00 | 2.42 [1.92, 3.04] | 0.50 [0.35, 0.54] | 0.83 | 331 [306, 358] | 0.24 [0.22, 0.26] | 22.4 [20.5, 24.4] | 369 | 599 / 187 / 6 | – |  |  | 1140 | True | clean |
| TIC164776925.01_gaia | G | 2827.7 [2359.8, 3141.9] | 0.63 [0.52, 0.70] | 85 [81, 88] | 347 [341, 354] | 1.00 | 1.39 [1.06, 1.77] | 0.52 [0.27, 0.60] | 0.60 | 1036 [851, 1200] | 2.57 [2.30, 2.87] | 12.4 [10.8, 14.1] | 362 | 730 / 311 / 3 | – |  | alias_ambiguous | 421 | False | not_converged |
| TIC63192395.01_pg | A | 183.2 [182.9, 183.5] | 0.32 [0.24, 0.40] | 83 [81, 86] | 56 [54, 58] | 1.00 | 1.18 [0.96, 1.50] | 0.24 [0.20, 0.53] | 0.29 | 162 [150, 176] | 0.31 [0.30, 0.33] | 21.4 [19.2, 24.2] | 357 | 1055 / 859 / 5 | – |  |  | 1448 | True | clean |
| TIC278068108.01_pg | A | 225.0 [223.6, 226.3] | 0.22 [0.07, 0.33] | 69 [53, 78] | 77 [59, 95] | 0.96 | 1.34 [0.73, 1.90] | 0.06 [0.03, 0.09] | 0.12 | 123 [87, 135] | 0.10 [0.07, 0.11] | 12.2 [9.4, 14.0] | 356 | 1655 / 78 / 4 | – |  |  | 299 | False | not_converged |
| TIC237069277.01_pg | A | 615.7 [613.2, 620.3] | 0.84 [0.82, 0.84] | 91 [68, 111] | 101 [0, 208] | 0.61 | 2.16 [1.73, 2.77] | 0.46 [0.35, 0.55] | 0.71 | 269 [259, 279] | 0.33 [0.10, 0.62] | 31.0 [28.1, 33.0] | 352 | 941 / 3 / 1 | – | i | e_grid_edge | 566 | False | not_converged |
| TIC305386053.01_pg | A | 600.2 [599.1, 601.3] | 0.20 [0.16, 0.23] | 83 [83, 84] | 323 [322, 324] | 1.00 | 0.42 [0.35, 0.51] | 0.01 [0.00, 0.02] | 0.00 | 152 [146, 163] | 0.43 [0.43, 0.44] | 5.7 [5.5, 6.1] | 350 | 117 / 5669 / 1 | – |  |  | 1341 | True | clean |
| TIC178858648.01_pg | A | 2556.1 [2491.4, 2587.8] | 0.70 [0.66, 0.74] | 87 [84, 90] | 63 [60, 67] | 1.00 | 0.53 [0.49, 0.60] | 0.01 [0.00, 0.03] | 0.00 | 399 [365, 433] | 2.03 [1.82, 2.22] | 5.3 [4.7, 6.0] | 343 | 86 / 3381 / 2 | – |  | beyond_gaia_baseline;gaia_acceleration | 978 | True | clean |
| TIC211412634.01_gaia | G | 2050.4 [1895.0, 2385.4] | 0.44 [0.36, 0.54] | 106 [101, 112] | 145 [140, 148] | 1.00 | 0.61 [0.48, 0.81] | 0.03 [0.01, 0.06] | 0.00 | 380 [353, 505] | 5.24 [4.72, 6.77] | 5.2 [4.7, 6.0] | 343 | 610 / 11832 / 1 | – |  |  | 472 | False | not_converged |
| TIC271924412.01_pg | A | 112.8 [112.6, 112.9] | 0.15 [0.08, 0.21] | 84 [81, 88] | 141 [325, 145] | 0.70 | 1.18 [1.13, 1.20] | 0.01 [0.00, 0.03] | 0.00 | 150 [145, 157] | 0.22 [0.21, 0.22] | 29.5 [28.2, 31.0] | 340 | 1 / 910 / 307 | – |  |  | 284 | False | not_converged |
| TIC310519261.01_pg | A | 97.8 [97.6, 98.0] | 0.35 [0.26, 0.44] | 84 [48, 120] | 29 [263, 144] | 0.54 | 0.25 [0.20, 0.35] | 0.03 [0.01, 0.05] | 0.00 | 27 [26, 28] | 0.09 [0.07, 0.12] | 6.9 [6.4, 7.4] | 334 | 866 / 1 / 2 | – | i |  | 487 | False | not_converged |
| TIC264592553.01_pg | A | 1308.4 [1286.7, 1330.8] | 0.55 [0.52, 0.57] | 152 [149, 157] | 321 [314, 327] | 1.00 | 10.45 [8.86, 12.28] | 0.09 [0.06, 0.71] | 0.31 | 538 [505, 589] | 4.60 [4.50, 4.70] | 10.8 [10.0, 11.9] | 331 | 415 / 5408 / 8 | – |  |  | 352 | False | not_converged;M3>=5 |
| TIC390554357.01_pg | A | 1325.0 [1317.2, 1334.4] | 0.35 [0.33, 0.37] | 50 [49, 51] | 226 [225, 227] | 1.00 | 1.17 [0.93, 1.44] | 0.02 [0.01, 0.04] | 0.00 | 324 [305, 356] | 2.05 [2.03, 2.07] | 6.0 [5.7, 6.5] | 329 | 834 / 16204 / 10 | – |  |  | 1303 | True | clean |
| TIC402130407.01_gaia | G | 4125.1 [3905.2, 4289.7] | 0.38 [0.36, 0.40] | 20 [18, 22] | 211 [202, 219] | 1.00 | 1.46 [1.18, 1.68] | 0.66 [0.37, 0.79] | 0.78 | 627 [571, 685] | 4.78 [4.51, 4.97] | 3.6 [3.4, 3.9] | 326 | 289 / 25072 / 0 | – |  | beyond_gaia_baseline | 658 | True | clean |
| TIC338071673.01_pg | A | 1394.8 [1391.0, 1399.1] | 0.69 [0.66, 0.71] | 111 [110, 112] | 45 [44, 46] | 1.00 | 0.52 [0.43, 0.62] | 0.00 [0.00, 0.01] | 0.00 | 242 [235, 250] | 1.30 [1.27, 1.33] | 6.2 [5.9, 6.6] | 326 | 66 / 9252 / 130 | – |  |  | 1419 | True | clean |
| TIC278296621.01_gaia | G | 3693.4 [3487.2, 3972.9] | 0.32 [0.28, 0.35] | 45 [42, 47] | 187 [183, 192] | 1.00 | 0.88 [0.74, 1.07] | 0.01 [0.00, 0.03] | 0.00 | 547 [497, 598] | 4.99 [4.58, 5.48] | 3.5 [3.2, 3.8] | 320 | 85 / 22831 / 25 | – |  | gaia_scan_alias | 733 | True | clean |
| TIC219310882.01_pg | A | 3416.4 [3342.6, 3501.0] | 0.37 [0.27, 0.52] | 98 [92, 114] | 87 [68, 99] | 1.00 | 1.08 [0.91, 1.37] | 0.12 [0.04, 0.74] | 0.30 | 1181 [1098, 1303] | 2.71 [2.12, 3.23] | 8.4 [7.8, 9.7] | 319 | 931 / 57 / 6 | – |  | beyond_gaia_baseline | 541 | False | not_converged |
| TIC452575636.01_pg | A | 803.5 [801.8, 805.4] | 0.65 [0.62, 0.68] | 87 [86, 87] | 128 [128, 128] | 1.00 | 1.05 [0.79, 2.06] | 0.05 [0.01, 0.68] | 0.28 | 326 [275, 600] | 2.58 [2.51, 2.67] | 12.9 [10.8, 23.3] | 315 | 13 / 19377 / 2 | – |  |  | 331 | False | not_converged |
| TIC370678161.01_pg | A | 490.8 [489.3, 492.5] | 0.19 [0.14, 0.26] | 92 [90, 94] | 8 [6, 10] | 1.00 | 1.59 [1.32, 2.36] | 0.61 [0.43, 0.71] | 0.83 | 451 [389, 502] | 1.18 [1.16, 1.21] | 20.7 [17.8, 23.0] | 310 | 41 / 1970 / 29 | 12 [7, 19] |  |  | 865 | True | clean |
| TIC38215399.01_gaia | G | 868.6 [866.4, 871.1] | 0.61 [0.59, 0.63] | 28 [25, 30] | 124 [120, 128] | 1.00 | 0.69 [0.57, 0.80] | 0.00 [0.00, 0.01] | 0.00 | 111 [99, 122] | 3.66 [3.59, 3.73] | 3.6 [3.2, 4.0] | 308 | 21 / 32567 / 13 | – |  |  | 1262 | True | clean |
| TIC366557556.01_pg | A | 234.8 [234.8, 234.9] | 0.70 [0.69, 0.71] | 24 [23, 25] | 325 [322, 328] | 1.00 | 1.32 [1.02, 1.62] | 0.05 [0.02, 0.08] | 0.00 | 51 [46, 55] | 2.56 [2.54, 2.58] | 8.9 [8.1, 9.7] | 308 | 125 / 58263 / – | – |  |  | 1022 | True | clean |
| TIC343757299.01_pg | A | 1676.6 [1665.6, 1690.5] | 0.36 [0.33, 0.39] | 119 [117, 120] | 327 [325, 328] | 1.00 | 0.28 [0.23, 0.35] | 0.00 [0.00, 0.00] | 0.00 | 121 [116, 126] | 0.96 [0.93, 0.98] | 1.7 [1.7, 1.8] | 308 | -3 / 2722 / 118 | 67 [61, 73] |  |  | 1491 | True | clean |
| TIC417497545.01_pg | A | 925.1 [920.6, 929.5] | 0.14 [0.10, 0.17] | 106 [105, 107] | 289 [287, 290] | 1.00 | 1.18 [1.15, 1.20] | 0.01 [0.00, 0.01] | 0.00 | 696 [676, 714] | 0.69 [0.69, 0.70] | 16.6 [16.1, 17.0] | 307 | 287 / 5231 / 22 | – |  |  | 1111 | True | clean |
| TIC402130407.01_pg | A | 3148.5 [2642.3, 3278.3] | 0.31 [0.28, 0.33] | 28 [20, 37] | 235 [216, 246] | 1.00 | 0.64 [0.36, 1.06] | 0.12 [0.03, 0.58] | 0.21 | 384 [278, 436] | 3.71 [3.17, 3.89] | 2.8 [2.5, 3.1] | 307 | 289 / 11978 / 0 | – |  | beyond_gaia_baseline | 389 | False | not_converged |
| TIC14091704.01_pg | A | 2440.3 [2424.3, 2448.4] | 0.68 [0.66, 0.71] | 10 [9, 11] | 181 [179, 184] | 1.00 | 1.03 [0.87, 1.20] | 0.02 [0.00, 0.05] | 0.02 | 110 [93, 129] | 9.01 [8.86, 9.16] | 1.8 [1.5, 2.2] | 305 | -9 / 5206 / 449 | – |  |  | 881 | True | clean |
| TIC167656297.01_pg | A | 1353.2 [1345.9, 1360.2] | 0.32 [0.28, 0.35] | 82 [80, 83] | 142 [141, 143] | 1.00 | 0.49 [0.40, 0.60] | 0.03 [0.01, 0.05] | 0.00 | 359 [336, 390] | 0.90 [0.88, 0.92] | 6.2 [5.8, 6.8] | 304 | 153 / 2759 / – | – |  |  | 1360 | True | clean |
| TIC239309691.01_gaia | G | 3529.2 [3452.7, 3626.4] | 0.28 [0.26, 0.30] | 73 [72, 73] | 137 [136, 138] | 1.00 | 1.18 [1.13, 1.20] | 0.02 [0.00, 0.04] | 0.00 | 1772 [1695, 1842] | 2.57 [2.46, 2.66] | 11.4 [11.1, 11.8] | 303 | 61 / 10735 / 950 | – |  | beyond_gaia_baseline | 1091 | True | clean |
| TIC229082842.01_pg | A | 967.6 [965.0, 969.9] | 0.10 [0.06, 0.13] | 98 [97, 99] | 241 [241, 242] | 1.00 | 1.09 [0.95, 1.20] | 0.02 [0.00, 0.04] | 0.00 | 506 [489, 539] | 0.97 [0.95, 0.98] | 11.5 [11.1, 12.2] | 299 | 73 / 3867 / 182 | – |  |  | 1130 | True | clean |
| TIC219222201.01_gaia | G | 2473.8 [2428.6, 2524.6] | 0.58 [0.57, 0.59] | 115 [114, 116] | 111 [110, 111] | 1.00 | 0.74 [0.66, 0.85] | 0.02 [0.01, 0.04] | 0.00 | 467 [433, 533] | 3.52 [3.47, 3.58] | 5.1 [4.8, 5.8] | 298 | 38 / 38086 / 0 | – |  |  | 989 | True | clean |
| TIC219222201.01_pg | A | 2419.6 [2394.0, 2435.4] | 0.58 [0.57, 0.58] | 115 [114, 115] | 111 [111, 112] | 1.00 | 0.71 [0.65, 0.79] | 0.01 [0.00, 0.03] | 0.00 | 446 [420, 486] | 3.46 [3.42, 3.50] | 5.0 [4.7, 5.4] | 298 | 37 / 38044 / 0 | – |  |  | 1074 | True | clean |
| TIC5981829.01_pg | A | 1168.9 [1164.2, 1173.5] | 0.60 [0.58, 0.63] | 99 [98, 100] | 235 [235, 236] | 1.00 | 0.80 [0.64, 1.02] | 0.03 [0.01, 0.06] | 0.00 | 350 [321, 394] | 2.97 [2.93, 3.02] | 9.8 [9.0, 10.8] | 294 | 438 / 36375 / 26 | 25 [12, 53] |  | e_grid_edge | 1114 | True | clean |
| TIC220569051.01_pg | A | 1722.6 [1692.9, 1741.6] | 0.36 [0.28, 0.43] | 107 [105, 110] | 216 [212, 219] | 1.00 | 1.07 [0.77, 1.45] | 0.29 [0.25, 0.41] | 0.31 | 645 [559, 758] | 0.35 [0.33, 0.37] | 8.9 [7.8, 10.6] | 294 | 309 / 1096 / 0 | – |  |  | 1281 | True | clean |
| TIC191926695.01_pg | A | 1324.7 [1309.7, 1338.5] | 0.52 [0.36, 0.66] | 84 [75, 95] | 115 [107, 125] | 1.00 | 2.29 [1.79, 3.03] | 0.48 [0.33, 0.52] | 0.74 | 769 [644, 913] | 1.00 [0.81, 1.22] | 16.1 [14.1, 19.9] | 292 | 1896 / 46 / 0 | – |  | e_grid_edge | 752 | True | clean |
| TIC417585921.01_pg | A | 568.0 [566.5, 569.3] | 0.29 [0.25, 0.34] | 106 [105, 108] | 230 [228, 231] | 1.00 | 1.24 [1.06, 1.34] | 0.07 [0.04, 0.11] | 0.07 | 339 [312, 366] | 0.36 [0.35, 0.36] | 14.1 [13.0, 15.3] | 292 | 235 / 2311 / 1 | – |  |  | 1143 | True | clean |
| TIC262434790.01_pg | A | 1123.9 [1113.5, 1135.2] | 0.46 [0.40, 0.52] | 24 [17, 31] | 52 [44, 59] | 1.00 | 1.14 [0.81, 1.74] | 0.13 [0.03, 0.75] | 0.39 | 237 [216, 258] | 2.07 [1.96, 2.18] | 5.2 [4.7, 5.9] | 291 | 395 / 639 / 0 | – |  |  | 657 | True | clean |
| TIC426803687.01_gaia | G | 1129.8 [1112.4, 1143.9] | 0.81 [0.77, 0.84] | 157 [150, 162] | 141 [126, 156] | 1.00 | 1.04 [0.83, 1.42] | 0.03 [0.01, 0.09] | 0.02 | 130 [95, 201] | 0.39 [0.37, 0.42] | 5.0 [4.1, 7.6] | 291 | 291 / 1657 / 2 | – |  |  | 370 | False | not_converged |
| TIC426803687.01_pg | A | 1133.7 [1115.0, 1144.4] | 0.81 [0.77, 0.84] | 158 [152, 162] | 139 [119, 153] | 1.00 | 1.05 [0.85, 1.38] | 0.03 [0.01, 0.07] | 0.00 | 122 [89, 182] | 0.38 [0.37, 0.42] | 4.9 [3.9, 7.1] | 291 | 290 / 1666 / 3 | – |  |  | 462 | False | not_converged |
| TIC262434790.01_gaia | G | 1119.0 [1099.1, 1132.5] | 0.46 [0.32, 0.54] | 26 [19, 39] | 59 [48, 79] | 1.00 | 0.97 [0.71, 1.51] | 0.07 [0.03, 0.71] | 0.27 | 240 [205, 269] | 2.09 [1.99, 2.46] | 5.3 [4.3, 6.4] | 291 | 398 / 602 / 0 | – |  |  | 386 | False | not_converged |
| TIC239309691.01_pg | A | 3035.1 [3004.5, 3065.3] | 0.23 [0.22, 0.25] | 71 [71, 72] | 317 [316, 318] | 1.00 | 1.13 [1.04, 1.19] | 0.02 [0.00, 0.04] | 0.00 | 1365 [1314, 1426] | 1.97 [1.93, 2.04] | 10.1 [9.8, 10.5] | 288 | 45 / 11722 / 743 | – |  | beyond_gaia_baseline | 1138 | True | clean |
| TIC220569051.01_gaia | G | 1596.3 [1554.8, 1652.6] | 0.57 [0.34, 0.91] | 102 [94, 106] | 224 [220, 233] | 1.00 | 0.52 [0.38, 0.70] | 0.06 [0.05, 0.13] | 0.00 | 256 [198, 409] | 0.37 [0.33, 0.68] | 5.4 [2.9, 12.9] | 286 | 309 / 967 / 0 | 52 [46, 58] |  |  | 389 | False | not_converged |
| TIC129913061.01_pg | A | 60.4 [60.4, 60.4] | 0.46 [0.44, 0.48] | 79 [78, 81] | 260 [259, 261] | 1.00 | 13.27 [1.27, 15.69] | 0.99 [0.21, 1.00] | 0.83 | 261 [120, 278] | 0.69 [0.67, 0.70] | 117.4 [52.6, 126.1] | 282 | 398 / 3092 / 6995 | – |  |  | 661 | True | M3>=5 |
| TIC206556127.01_pg | A | 1502.5 [1467.2, 1540.4] | 0.86 [0.78, 0.90] | 99 [91, 109] | 257 [247, 269] | 1.00 | 1.15 [0.92, 1.39] | 0.55 [0.48, 0.62] | 0.50 | 702 [672, 733] | 2.22 [1.61, 2.87] | 24.3 [19.1, 30.5] | 278 | 3031 / 30 / 0 | – |  | e_grid_edge | 469 | False | not_converged;e_at_limit |
| TIC26432264.01_pg | A | 1382.6 [1372.5, 1392.3] | 0.68 [0.62, 0.74] | 91 [89, 93] | 351 [348, 353] | 1.00 | 2.12 [1.40, 2.61] | 0.09 [0.05, 0.12] | 0.07 | 498 [425, 582] | 3.27 [3.12, 3.45] | 14.8 [13.2, 16.6] | 277 | 437 / 3336 / – | – |  | e_grid_edge | 601 | False | not_converged |
| TIC455463415.01_pg | A | 2288.3 [2233.0, 2338.4] | 0.24 [0.19, 0.29] | 47 [45, 50] | 284 [280, 290] | 1.00 | 18.93 [17.43, 19.68] | 0.54 [0.53, 0.56] | 0.99 | 1931 [1836, 2029] | 1.20 [1.14, 1.26] | 19.2 [18.2, 20.0] | 276 | 440 / 1539 / – | – |  |  | 1104 | True | M3>=5 |
| TIC144598282.01_pg | A | 379.5 [378.3, 380.3] | 0.23 [0.20, 0.29] | 91 [91, 92] | 150 [331, 327] | 0.54 | 0.18 [0.16, 0.21] | 0.00 [0.00, 0.01] | 0.00 | 75 [74, 79] | 1.04 [1.02, 1.07] | 4.5 [4.3, 4.7] | 266 | -0 / 6540 / 0 | – |  |  | 295 | False | not_converged |
| TIC315120782.01_gaia | G | 3600.7 [3428.7, 3706.9] | 0.84 [0.80, 0.87] | 140 [137, 144] | 192 [185, 201] | 1.00 | 0.37 [0.27, 0.49] | 0.27 [0.20, 0.46] | 0.28 | 439 [372, 498] | 4.12 [3.89, 4.41] | 5.8 [5.1, 6.6] | 262 | 125 / 8318 / 2 | – |  |  | 583 | False | not_converged |
| TIC189639080.01_pg | A | 2018.3 [2008.3, 2023.9] | 0.27 [0.15, 0.39] | 82 [77, 87] | 50 [47, 55] | 1.00 | 0.37 [0.30, 0.43] | 0.25 [0.22, 0.46] | 0.23 | 525 [496, 556] | 1.77 [1.68, 1.86] | 6.0 [5.6, 6.6] | 260 | 391 / 422 / – | – |  |  | 1046 | True | clean |
| TIC229741985.01_pg | A | 2052.8 [1976.1, 2124.2] | 0.23 [0.15, 0.33] | 82 [73, 92] | 241 [231, 250] | 1.00 | 0.16 [0.13, 0.20] | 0.05 [0.04, 0.05] | 0.01 | 115 [102, 130] | 0.12 [0.10, 0.14] | 1.3 [1.2, 1.4] | 260 | 312 / 50 / 0 | – |  | beyond_gaia_baseline | 1159 | True | clean |
| TIC296449358.01_pg | A | 307.6 [307.5, 307.7] | 0.49 [0.48, 0.50] | 149 [148, 150] | 90 [89, 92] | 1.00 | 0.62 [0.47, 0.82] | 0.09 [0.05, 0.13] | 0.00 | 63 [53, 75] | 3.55 [3.53, 3.56] | 5.8 [4.9, 6.9] | 259 | 38 / 112183 / 0 | – |  |  | 578 | False | not_converged |
| TIC369218857.01_gaia | G | 2103.3 [1990.6, 2237.5] | 0.20 [0.16, 0.24] | 130 [128, 132] | 144 [142, 147] | 1.00 | 1.17 [0.93, 1.47] | 0.18 [0.12, 0.69] | 0.37 | 695 [619, 785] | 2.83 [2.72, 2.97] | 7.4 [6.5, 8.6] | 253 | 125 / 42862 / 0 | – |  | alias_ambiguous | 578 | False | not_converged |
| TIC147201138.01_pg | A | 836.2 [827.5, 849.1] | 0.78 [0.48, 0.88] | 96 [93, 99] | 97 [93, 101] | 1.00 | 1.74 [1.02, 2.65] | 0.56 [0.08, 0.69] | 0.52 | 349 [297, 394] | 0.59 [0.50, 0.72] | 23.6 [10.3, 37.9] | 251 | 522 / 585 / 1 | – |  |  | 405 | False | not_converged |
| TIC115046240.01_pg | A | 771.3 [770.2, 772.3] | 0.42 [0.40, 0.43] | 169 [166, 171] | 234 [221, 250] | 1.00 | 1.97 [1.43, 2.64] | 0.68 [0.62, 0.73] | 0.89 | 112 [84, 140] | 2.26 [2.24, 2.28] | 3.8 [2.8, 4.8] | 247 | 38 / 26276 / 0 | – |  | e_grid_edge;alias_ambiguous | 649 | True | clean |
| TIC363847487.01_pg | A | 1946.2 [1859.1, 2040.9] | 0.91 [0.87, 0.93] | 54 [40, 67] | 94 [83, 106] | 0.96 | 1.10 [0.70, 1.68] | 0.20 [0.04, 0.50] | 0.24 | 529 [408, 683] | 4.05 [3.09, 6.00] | 14.3 [11.0, 20.5] | 245 | 478 / 749 / 11 | – |  | e_grid_edge | 381 | False | not_converged;e_at_limit |
| TIC115046240.01_gaia | G | 770.1 [769.1, 771.2] | 0.43 [0.42, 0.45] | 166 [163, 169] | 330 [317, 338] | 0.99 | 0.77 [0.64, 0.94] | 0.03 [0.01, 0.05] | 0.00 | 74 [58, 88] | 2.28 [2.26, 2.30] | 2.3 [1.8, 2.8] | 240 | 8 / 45420 / 0 | – |  | e_grid_edge;alias_ambiguous | 300 | False | not_converged |
| TIC277565268.01_gaia | G | 3386.6 [2874.5, 4092.2] | 0.65 [0.61, 0.70] | 103 [99, 108] | 261 [260, 263] | 1.00 | 1.86 [1.48, 2.42] | 0.29 [0.21, 0.53] | 0.46 | 1227 [1016, 1523] | 1.70 [1.44, 2.15] | 11.5 [10.1, 13.0] | 236 | 205 / 4405 / 1 | – |  | gaia_scan_alias | 753 | True | clean |
| TIC305536358.01_pg | A | 470.7 [469.8, 471.6] | 0.62 [0.59, 0.65] | 48 [46, 50] | 276 [274, 279] | 1.00 | 1.39 [1.19, 1.50] | 0.76 [0.59, 0.85] | 0.63 | 371 [335, 401] | 2.66 [2.57, 2.75] | 23.1 [20.5, 24.7] | 235 | 56 / 5559 / 8 | – |  |  | 963 | True | clean |
| TIC161287859.01_gaia | G | 3123.6 [2880.2, 3389.2] | 0.13 [0.08, 0.20] | 167 [162, 170] | 186 [160, 207] | 0.99 | 3.71 [2.47, 5.42] | 0.96 [0.88, 0.99] | 0.97 | 517 [399, 708] | 3.28 [3.04, 3.54] | 3.7 [2.9, 4.9] | 233 | 84 / 7070 / 0 | – |  |  | 376 | False | not_converged |
| TIC14617089.01_pg | A | 484.8 [479.9, 490.0] | 0.56 [0.36, 0.71] | 136 [128, 146] | 87 [72, 103] | 1.00 | 1.41 [1.06, 1.83] | 0.05 [0.02, 0.09] | 0.01 | 120 [110, 133] | 0.13 [0.11, 0.15] | 7.7 [6.5, 10.4] | 232 | 409 / 122 / – | – |  |  | 551 | False | not_converged |
| TIC272539879.01_gaia | G | 581.1 [574.2, 586.0] | 0.71 [0.57, 0.78] | 151 [142, 158] | 47 [35, 58] | 1.00 | 4.45 [3.16, 6.53] | 0.83 [0.72, 0.95] | 0.92 | 318 [287, 368] | 0.24 [0.21, 0.26] | 17.8 [13.8, 23.4] | 231 | 344 / 250 / 1 | – |  |  | 558 | False | not_converged |
| TIC382069435.01_gaia | G | 984.8 [982.7, 987.2] | 0.32 [0.31, 0.34] | 91 [91, 92] | 52 [51, 52] | 1.00 | 0.73 [0.50, 1.07] | 0.13 [0.05, 0.66] | 0.22 | 421 [319, 558] | 1.94 [1.92, 1.95] | 10.4 [7.9, 13.7] | 230 | 22 / 33379 / 1 | 11 [6, 17] |  |  | 502 | False | not_converged |
| TIC190885165.01_pg | A | 227.0 [226.5, 227.5] | 0.10 [0.04, 0.17] | 94 [93, 96] | 294 [116, 112] | 0.58 | 0.13 [0.09, 0.17] | 0.05 [0.01, 0.09] | 0.00 | 54 [41, 67] | 0.89 [0.86, 0.91] | 5.2 [4.0, 6.5] | 228 | 0 / 1659 / – | – |  |  | 302 | False | not_converged |
| TIC268404844.01_pg | A | 166.3 [165.9, 166.7] | 0.36 [0.25, 0.47] | 90 [75, 103] | 96 [352, 184] | 0.67 | 3.59 [2.94, 4.42] | 0.51 [0.44, 0.57] | 0.90 | 236 [225, 247] | 0.30 [0.13, 0.49] | 35.6 [32.4, 40.3] | 225 | 571 / 2 / 0 | – |  |  | 598 | False | not_converged |
| TIC416264037.01_pg | A | 705.1 [701.7, 708.4] | 0.29 [0.20, 0.39] | 101 [96, 106] | 203 [200, 207] | 1.00 | 1.05 [0.88, 1.17] | 0.01 [0.00, 0.01] | 0.00 | 314 [293, 342] | 0.26 [0.24, 0.27] | 10.6 [9.6, 11.8] | 225 | 194 / 477 / 4 | – |  |  | 1108 | True | clean |
| TIC274509791.01_gaia | G | 388.9 [388.1, 389.5] | 0.59 [0.56, 0.63] | 36 [33, 40] | 32 [29, 36] | 1.00 | 1.05 [0.85, 1.35] | 0.03 [0.01, 0.06] | 0.00 | 89 [81, 98] | 1.82 [1.77, 1.88] | 7.6 [6.8, 8.6] | 220 | 116 / 9974 / 1 | – |  |  | 1171 | True | clean |
| TIC315120782.01_pg | A | 2377.0 [2361.8, 2383.7] | 0.60 [0.56, 0.65] | 138 [135, 142] | 148 [143, 158] | 1.00 | 0.64 [0.26, 1.29] | 0.46 [0.20, 0.66] | 0.37 | 484 [270, 715] | 2.85 [2.77, 2.93] | 6.8 [3.8, 10.1] | 218 | 125 / 2477 / 9 | – |  |  | 313 | False | not_converged |
| TIC255921197.01_pg | A | 1043.7 [1040.1, 1047.7] | 0.36 [0.34, 0.38] | 87 [86, 87] | 98 [98, 99] | 1.00 | 1.18 [0.91, 1.45] | 0.19 [0.14, 0.51] | 0.18 | 516 [438, 585] | 1.51 [1.49, 1.53] | 11.6 [9.8, 13.2] | 217 | 65 / 11679 / 36 | – |  |  | 1004 | True | clean |
| TIC178242590.01_pg | A | 1068.4 [1065.7, 1071.4] | 0.51 [0.48, 0.54] | 143 [142, 145] | 307 [301, 123] | 0.67 | 0.45 [0.38, 0.52] | 0.01 [0.00, 0.02] | 0.00 | 124 [114, 136] | 1.08 [1.06, 1.10] | 3.4 [3.2, 3.7] | 215 | 1 / 10166 / 0 | – |  |  | 303 | False | not_converged |
| TIC441804888.01_pg | A | 625.2 [615.3, 630.0] | 0.76 [0.47, 0.83] | 84 [74, 97] | 206 [178, 225] | 0.99 | 0.21 [0.16, 0.27] | 0.05 [0.04, 0.05] | 0.00 | 59 [55, 63] | 0.10 [0.07, 0.13] | 4.1 [2.6, 5.3] | 212 | 331 / -1 / 4 | – |  | e_grid_edge;gaia_acceleration | 389 | False | not_converged |
| TIC452563490.01_pg | A | 598.4 [596.2, 600.5] | 0.19 [0.11, 0.28] | 86 [84, 87] | 158 [157, 160] | 1.00 | 2.58 [1.95, 3.40] | 0.68 [0.61, 0.73] | 0.92 | 560 [485, 634] | 0.36 [0.34, 0.38] | 21.2 [18.5, 24.3] | 210 | 215 / 622 / 0 | 39 [31, 49] |  |  | 1005 | True | clean |
| TIC40244907.01_gaia | G | 1386.5 [1346.3, 1446.9] | 0.67 [0.57, 0.74] | 44 [39, 48] | 233 [226, 241] | 1.00 | 0.67 [0.52, 0.92] | 0.03 [0.01, 0.06] | 0.00 | 190 [165, 220] | 0.39 [0.35, 0.43] | 4.3 [3.5, 5.5] | 207 | 101 / 993 / 1 | – |  |  | 855 | True | clean |
| TIC337094559.01_pg | A | 1219.0 [1216.2, 1222.0] | 0.52 [0.50, 0.54] | 105 [105, 106] | 180 [179, 181] | 1.00 | 0.54 [0.45, 0.65] | 0.01 [0.00, 0.02] | 0.00 | 239 [230, 254] | 1.32 [1.29, 1.35] | 5.5 [5.2, 5.8] | 206 | 29 / 6148 / 25 | – |  |  | 1467 | True | clean |
| TIC115105140.01_gaia | G | 3737.0 [3364.1, 4271.7] | 0.67 [0.63, 0.72] | 48 [38, 54] | 195 [182, 207] | 1.00 | 0.90 [0.67, 1.14] | 0.06 [0.02, 0.13] | 0.06 | 625 [447, 785] | 18.71 [16.31, 21.66] | 5.6 [4.7, 6.8] | 196 | 268 / 393 / 0 | – |  | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 654 | True | clean |
| TIC301072091.01_pg | A | 2730.2 [2593.3, 2856.4] | 0.33 [0.28, 0.39] | 145 [138, 150] | 333 [324, 342] | 1.00 | 4.24 [3.23, 5.66] | 0.67 [0.61, 0.73] | 0.93 | 1022 [851, 1216] | 2.30 [2.17, 2.45] | 8.8 [7.7, 10.3] | 196 | -0 / 636 / 7 | – |  | beyond_gaia_baseline | 693 | True | clean |
| TIC176983267.01_gaia | G | 3319.6 [3286.4, 3388.6] | 0.18 [0.15, 0.22] | 149 [141, 157] | 143 [136, 151] | 1.00 | 0.33 [0.25, 0.45] | 0.03 [0.01, 0.07] | 0.00 | 215 [176, 249] | 0.63 [0.60, 0.69] | 1.4 [1.2, 1.7] | 193 | 170 / 1905 / 1 | – |  |  | 555 | False | not_converged |
| TIC330234754.01_gaia | G | 403.3 [402.6, 404.1] | 0.79 [0.76, 0.81] | 72 [66, 79] | 331 [326, 337] | 1.00 | 6.41 [5.06, 7.86] | 0.66 [0.61, 0.71] | 0.99 | 360 [335, 390] | 0.20 [0.18, 0.22] | 49.7 [44.7, 54.7] | 193 | 421 / 161 / 4 | – |  | alias_ambiguous | 1267 | True | M3>=5 |
| TIC167692429.01_pg | A | 329.1 [328.1, 329.9] | 0.54 [0.51, 0.57] | 86 [85, 88] | 216 [215, 217] | 0.97 | 0.87 [0.73, 1.10] | 0.03 [0.01, 0.09] | 0.00 | 145 [127, 173] | 0.49 [0.48, 0.50] | 13.4 [11.9, 16.5] | 191 | 3 / 3174 / 1 | – |  |  | 297 | False | not_converged |
| TIC345482340.01_pg | A | 44.4 [44.3, 44.4] | 0.37 [0.27, 0.48] | 27 [17, 55] | 144 [125, 163] | 1.00 | 2.15 [0.97, 4.56] | 0.90 [0.05, 0.99] | 0.72 | 48 [44, 52] | 0.33 [0.26, 0.38] | 26.2 [23.2, 29.4] | 189 | 334 / 30 / 0 | – |  | alias_ambiguous | 377 | False | not_converged |
| TIC245950209.01_pg | A | 541.7 [540.4, 542.8] | 0.26 [0.21, 0.30] | 104 [103, 106] | 229 [228, 230] | 1.00 | 1.10 [0.92, 1.35] | 0.06 [0.04, 0.09] | 0.00 | 294 [269, 319] | 2.86 [2.79, 2.93] | 12.6 [11.5, 13.7] | 185 | 130 / 7910 / 30 | – |  |  | 1493 | True | clean |
| TIC452955107.01_pg | A | 449.8 [449.1, 450.6] | 0.23 [0.21, 0.25] | 132 [132, 133] | 70 [69, 71] | 1.00 | 8.02 [5.69, 11.04] | 0.99 [0.96, 1.00] | 1.00 | 635 [548, 742] | 2.95 [2.91, 2.98] | 32.4 [28.0, 37.8] | 184 | 47 / 31728 / 631 | – |  |  | 756 | True | M3>=5 |
| TIC176983267.01_pg | A | 2010.5 [1894.9, 2146.3] | 0.19 [0.07, 0.30] | 159 [155, 164] | 312 [291, 341] | 1.00 | 0.20 [0.16, 0.28] | 0.01 [0.00, 0.04] | 0.00 | 69 [63, 74] | 0.32 [0.30, 0.35] | 0.8 [0.7, 0.8] | 183 | 186 / 488 / 0 | – |  |  | 841 | True | clean |
| TIC164646288.01_pg | A | 192.3 [192.0, 192.6] | 0.08 [0.02, 0.16] | 95 [92, 99] | 42 [37, 47] | 1.00 | 0.58 [0.46, 0.72] | 0.05 [0.03, 0.07] | 0.00 | 84 [75, 92] | 0.22 [0.21, 0.24] | 9.6 [8.6, 10.5] | 180 | 105 / 745 / 4 | – |  |  | 1352 | True | clean |
| TIC121420805.01_gaia | G | 452.4 [451.5, 453.4] | 0.51 [0.39, 0.61] | 98 [95, 101] | 262 [260, 265] | 1.00 | 3.71 [2.82, 4.92] | 0.64 [0.61, 0.67] | 0.99 | 467 [429, 500] | 0.46 [0.43, 0.48] | 30.3 [26.0, 35.7] | 178 | 158 / 605 / 3 | 20 [14, 25] |  |  | 1052 | True | clean |
| TIC11113164.01_gaia | G | 1451.0 [1433.4, 1471.5] | 0.50 [0.37, 0.62] | 61 [55, 66] | 84 [78, 89] | 1.00 | 1.43 [1.13, 1.89] | 0.02 [0.01, 0.05] | 0.00 | 363 [321, 407] | 0.19 [0.18, 0.21] | 6.8 [5.6, 8.3] | 174 | 117 / 440 / – | – |  |  | 1156 | True | clean |
| TIC11113164.01_pg | A | 1451.7 [1431.6, 1473.8] | 0.51 [0.38, 0.62] | 61 [55, 66] | 83 [77, 89] | 1.00 | 1.45 [1.12, 1.80] | 0.02 [0.01, 0.04] | 0.00 | 359 [323, 413] | 0.19 [0.18, 0.21] | 6.7 [5.6, 8.3] | 174 | 117 / 440 / – | – |  |  | 1142 | True | clean |
| TIC65348716.01_gaia | G | 2751.1 [2540.4, 3105.4] | 0.78 [0.74, 0.82] | 88 [87, 89] | 64 [63, 66] | 1.00 | 0.83 [0.60, 1.15] | 0.08 [0.03, 0.13] | 0.02 | 493 [368, 625] | 2.74 [2.51, 3.13] | 9.2 [7.4, 11.6] | 172 | 65 / 2959 / 8 | – |  | e_grid_edge;beyond_gaia_baseline | 760 | True | clean |
| TIC292013448.01_gaia | G | 1601.9 [1576.6, 1631.3] | 0.71 [0.65, 0.75] | 96 [95, 97] | 294 [293, 296] | 1.00 | 1.11 [0.86, 1.50] | 0.06 [0.02, 0.11] | 0.01 | 403 [341, 497] | 2.44 [2.28, 2.61] | 9.3 [7.3, 12.8] | 169 | 140 / 3062 / 2 | – |  | gaia_scan_alias | 849 | True | clean |
| TIC441406061.01_pg | A | 2275.2 [2191.9, 2569.8] | 0.69 [0.34, 0.92] | 77 [71, 80] | 224 [222, 226] | 1.00 | 0.47 [0.35, 0.60] | 0.01 [0.00, 0.03] | 0.00 | 262 [177, 309] | 0.94 [0.78, 1.16] | 5.5 [3.3, 9.6] | 165 | 55 / 1392 / 14 | – |  | beyond_gaia_baseline | 349 | False | not_converged |
| TIC39643723.01_pg | A | 281.3 [279.7, 283.0] | 0.17 [0.04, 0.32] | 97 [91, 104] | 17 [10, 24] | 1.00 | 1.24 [0.95, 1.55] | 0.36 [0.30, 0.41] | 0.45 | 221 [201, 249] | 0.14 [0.12, 0.15] | 17.6 [16.0, 20.1] | 163 | 489 / 165 / 0 | – |  |  | 1020 | True | clean |
| TIC26542657.01_pg | A | 576.1 [575.3, 577.0] | 0.48 [0.42, 0.54] | 88 [81, 96] | 163 [151, 174] | 1.00 | 13.02 [11.20, 14.79] | 1.00 [1.00, 1.00] | 1.00 | 1249 [1173, 1322] | 1.63 [1.54, 1.71] | 61.1 [57.6, 64.8] | 160 | 519 / 131 / 156 | – |  |  | 897 | True | M3>=5 |
| TIC280055342.01_pg | A | 244.7 [244.4, 245.1] | 0.66 [0.62, 0.72] | 114 [111, 117] | 15 [14, 18] | 1.00 | 1.14 [0.82, 1.59] | 0.19 [0.11, 0.62] | 0.34 | 181 [142, 218] | 1.09 [1.03, 1.17] | 22.8 [16.7, 29.2] | 157 | 57 / 6555 / 0 | 36 [25, 46] |  | e_grid_edge | 646 | True | clean |
| TIC219423316.01_pg | A | 1472.8 [1453.9, 1492.2] | 0.29 [0.26, 0.32] | 130 [128, 131] | 222 [221, 224] | 1.00 | 2.53 [1.91, 3.54] | 0.62 [0.59, 0.65] | 0.98 | 792 [717, 898] | 3.59 [3.51, 3.69] | 12.4 [11.2, 13.9] | 155 | 57 / 17804 / 4 | – |  |  | 1121 | True | clean |
| TIC219423316.01_gaia | G | 1476.3 [1456.6, 1492.5] | 0.29 [0.26, 0.32] | 130 [129, 131] | 222 [221, 224] | 1.00 | 2.66 [2.00, 3.60] | 0.62 [0.58, 0.64] | 0.97 | 808 [720, 895] | 3.59 [3.51, 3.69] | 12.6 [11.3, 14.0] | 154 | 57 / 17355 / 4 | – |  |  | 975 | True | clean |
| TIC335720078.01_pg | A | 992.0 [985.6, 998.4] | 0.29 [0.23, 0.34] | 157 [153, 162] | 187 [176, 194] | 1.00 | 0.83 [0.58, 1.31] | 0.11 [0.04, 0.21] | 0.10 | 141 [116, 171] | 1.34 [1.31, 1.38] | 3.3 [2.7, 4.0] | 147 | 63 / 5265 / 16 | – |  |  | 616 | False | not_converged |
| TIC175182754.01_gaia | G | 2207.2 [2041.2, 2371.7] | 0.61 [0.47, 0.78] | 106 [99, 116] | 2 [358, 7] | 1.00 | 0.44 [0.33, 0.64] | 0.01 [0.00, 0.03] | 0.00 | 136 [116, 181] | 0.53 [0.44, 0.66] | 2.1 [1.6, 3.2] | 145 | 54 / 455 / 2 | – |  |  | 642 | True | clean |
| TIC261136311.01_pg | A | 3079.1 [2878.4, 3482.3] | 0.60 [0.43, 0.76] | 43 [22, 63] | 264 [244, 279] | 1.00 | 0.02 [0.01, 0.03] | 0.03 [0.02, 0.04] | 0.90 | 15 [13, 16] | 0.15 [0.11, 0.27] | 0.1 [0.1, 0.2] | 143 | 197 / 77 / 5 | – |  | beyond_gaia_baseline;gaia_acceleration | 421 | False | not_converged |
| TIC170937974.01_pg | A | 412.8 [411.3, 414.4] | 0.21 [0.12, 0.30] | 134 [130, 139] | 210 [204, 217] | 1.00 | 0.36 [0.29, 0.46] | 0.03 [0.01, 0.05] | 0.00 | 71 [63, 83] | 0.18 [0.17, 0.19] | 3.9 [3.4, 4.5] | 143 | 116 / 471 / 2 | – |  |  | 1211 | True | clean |
| TIC166624433.01_pg | A | 174.4 [174.1, 175.0] | 0.59 [0.46, 0.67] | 77 [73, 82] | 332 [327, 336] | 1.00 | 4.11 [3.27, 5.08] | 0.66 [0.61, 0.90] | 1.00 | 292 [261, 332] | 1.92 [1.52, 2.51] | 47.1 [40.3, 55.6] | 143 | 387 / 87 / – | 17 [10, 25] |  |  | 456 | False | not_converged |
| TIC320228013.01_pg | A | 1202.3 [1190.1, 1213.2] | 0.79 [0.74, 0.82] | 112 [109, 114] | 180 [175, 185] | 1.00 | 2.53 [1.88, 3.79] | 0.96 [0.75, 0.99] | 0.99 | 986 [844, 1201] | 0.33 [0.31, 0.36] | 30.1 [25.1, 36.8] | 143 | 86 / 820 / 2 | – |  | e_grid_edge | 574 | False | not_converged |
| TIC410359089.01_gaia | G | 4838.4 [4763.2, 4887.6] | 0.42 [0.40, 0.44] | 125 [124, 126] | 329 [326, 144] | 0.72 | 0.65 [0.57, 0.78] | 0.00 [0.00, 0.01] | 0.00 | 610 [565, 656] | 12.04 [11.35, 12.94] | 3.1 [2.9, 3.3] | 140 | 1 / 44781 / 58 | – |  | beyond_gaia_baseline | 279 | False | not_converged |
| TIC410359089.01_pg | A | 2844.6 [2719.5, 2960.5] | 0.26 [0.25, 0.28] | 135 [133, 137] | 327 [324, 330] | 1.00 | 0.53 [0.39, 0.72] | 0.02 [0.01, 0.06] | 0.00 | 306 [264, 398] | 6.08 [5.62, 6.58] | 2.5 [2.2, 3.1] | 139 | 4 / 39856 / 51 | – |  | beyond_gaia_baseline | 312 | False | not_converged |
| TIC258837989.01_gaia | G | 381.6 [380.3, 382.9] | 0.41 [0.35, 0.46] | 109 [105, 113] | 82 [80, 83] | 1.00 | 3.47 [2.71, 4.45] | 0.63 [0.56, 0.68] | 0.89 | 424 [362, 474] | 1.21 [1.13, 1.31] | 26.9 [22.9, 30.3] | 136 | 50 / 2488 / 37 | 20 [13, 28] |  |  | 1207 | True | clean |
| TIC316250867.01_pg | A | 1242.9 [1220.2, 1266.3] | 0.69 [0.58, 0.79] | 62 [53, 70] | 33 [28, 36] | 1.00 | 2.29 [1.73, 3.02] | 0.57 [0.24, 0.66] | 0.81 | 720 [591, 859] | 0.80 [0.70, 0.95] | 17.5 [12.9, 24.7] | 134 | 140 / 967 / 0 | – |  |  | 736 | True | clean |
| TIC256640561.01_gaia | G | 5613.9 [4803.7, 6696.7] | 0.51 [0.46, 0.56] | 107 [104, 110] | 177 [174, 179] | 1.00 | 2.70 [1.99, 3.58] | 0.71 [0.64, 0.79] | 0.95 | 2186 [1863, 2577] | 7.81 [6.43, 9.91] | 11.4 [10.1, 12.8] | 132 | 57 / 6950 / 1 | – |  |  | 549 | False | not_converged |
| TIC240873079.01_pg | A | 591.1 [585.8, 596.6] | 0.60 [0.50, 0.68] | 75 [72, 77] | 284 [281, 286] | 1.00 | 0.71 [0.58, 0.91] | 0.01 [0.00, 0.02] | 0.00 | 208 [189, 234] | 0.81 [0.73, 0.90] | 9.8 [8.2, 11.9] | 131 | 127 / 1380 / 1 | – |  |  | 953 | True | clean |
| TIC85785338.01_pg | A | 2965.0 [2784.5, 3280.9] | 0.93 [0.89, 0.94] | 165 [161, 170] | 44 [40, 49] | 1.00 | 0.27 [0.21, 0.40] | 0.02 [0.00, 0.05] | 0.00 | 35 [31, 38] | 1.62 [1.37, 1.98] | 1.6 [1.1, 2.0] | 130 | 108 / 328 / 14 | – |  | e_grid_edge;beyond_gaia_baseline | 631 | False | not_converged;e_at_limit |
| TIC71298511.01_gaia | G | 1070.1 [1062.2, 1077.0] | 0.77 [0.57, 0.87] | 89 [85, 92] | 54 [50, 58] | 1.00 | 0.38 [0.28, 0.49] | 0.02 [0.01, 0.03] | 0.00 | 143 [116, 168] | 0.29 [0.24, 0.37] | 4.9 [3.0, 7.3] | 128 | 117 / 152 / 5 | – |  | e_grid_edge;alias_ambiguous | 624 | False | not_converged |
| TIC408552008.01_gaia | G | 366.4 [364.9, 368.3] | 0.32 [0.10, 0.60] | 98 [91, 102] | 246 [230, 258] | 1.00 | 0.23 [0.16, 0.34] | 0.26 [0.24, 0.37] | 0.15 | 136 [115, 165] | 1.13 [0.94, 1.42] | 8.8 [7.5, 11.8] | 123 | 80 / 971 / 0 | – |  | gaia_scan_alias | 393 | False | not_converged |
| TIC330234754.01_pg | A | 127.1 [126.9, 127.4] | 0.60 [0.55, 0.64] | 46 [37, 55] | 167 [155, 180] | 1.00 | 5.15 [3.99, 7.04] | 0.68 [0.60, 0.75] | 0.90 | 141 [131, 152] | 0.12 [0.10, 0.13] | 38.1 [33.7, 41.6] | 121 | 269 / 52 / 0 | – |  | alias_ambiguous | 718 | True | M3>=5 |
| TIC11480287.01_pg | A | 419.7 [416.9, 422.4] | 0.27 [0.11, 0.45] | 24 [15, 32] | 76 [51, 101] | 1.00 | 1.22 [0.91, 1.95] | 0.05 [0.01, 0.13] | 0.09 | 85 [73, 105] | 0.14 [0.12, 0.15] | 4.9 [4.1, 5.8] | 116 | 89 / 269 / 1 | – |  |  | 552 | False | not_converged |
| TIC468754960.01_pg | A | 918.6 [906.2, 935.8] | 0.11 [0.03, 0.23] | 118 [115, 122] | 291 [284, 297] | 0.97 | 0.10 [0.04, 0.15] | 0.04 [0.02, 0.05] | 0.20 | 51 [21, 67] | 0.08 [0.07, 0.09] | 1.2 [0.5, 1.6] | 113 | 20 / 258 / 30 | 30 [23, 38] |  |  | 306 | False | not_converged |
| TIC359618989.01_pg | A | 177.8 [175.8, 179.2] | 0.20 [0.07, 0.35] | 100 [30, 133] | 243 [189, 281] | 0.88 | 2.88 [1.95, 6.10] | 0.09 [0.04, 0.81] | 0.24 | 144 [125, 162] | 0.20 [0.12, 0.38] | 18.3 [16.1, 21.0] | 111 | 231 / 17 / 0 | – | i |  | 373 | False | not_converged |
| TIC470208013.01_pg | A | 204.8 [203.7, 206.0] | 0.40 [0.24, 0.53] | 79 [53, 113] | 198 [89, 296] | 0.63 | 1.19 [0.91, 1.56] | 0.36 [0.29, 0.45] | 0.42 | 158 [149, 166] | 0.10 [0.03, 0.22] | 18.9 [16.9, 21.9] | 110 | 381 / 3 / 0 | – | i | e_grid_edge | 564 | False | not_converged |
| TIC335499997.01_pg | A | 52.6 [52.6, 52.7] | 0.40 [0.31, 0.47] | 93 [85, 99] | 170 [156, 187] | 1.00 | 19.24 [18.21, 19.78] | 1.00 [1.00, 1.00] | 0.97 | 300 [288, 310] | 0.74 [0.69, 0.82] | 146.3 [139.4, 152.7] | 110 | 236 / 23 / 0 | – |  |  | 611 | False | not_converged;M3>=5 |
| TIC260502102.01_pg | A | 1605.5 [1598.2, 1608.7] | 0.77 [0.63, 0.83] | 91 [87, 95] | 327 [323, 331] | 1.00 | 0.15 [0.10, 0.21] | 0.04 [0.03, 0.05] | 0.00 | 123 [102, 151] | 0.77 [0.63, 0.92] | 2.8 [2.1, 3.8] | 105 | 25 / 333 / 8 | – |  | e_grid_edge | 608 | False | not_converged |
| TIC345482340.01_gaia | G | 2014.9 [1887.2, 2136.7] | 0.56 [0.40, 0.71] | 46 [26, 55] | 98 [83, 160] | 0.89 | 1.37 [0.59, 1.56] | 0.56 [0.07, 0.67] | 0.56 | 738 [201, 846] | 1.50 [1.29, 1.71] | 10.5 [2.9, 13.2] | 104 | 100 / 347 / 1 | – |  | alias_ambiguous | 296 | False | not_converged |
| TIC153166843.01_pg | A | 1780.7 [1726.2, 1829.0] | 0.87 [0.78, 0.92] | 54 [33, 71] | 240 [217, 257] | 1.00 | 0.06 [0.04, 0.08] | 0.03 [0.01, 0.04] | 0.45 | 26 [21, 31] | 0.20 [0.18, 0.23] | 0.9 [0.6, 1.4] | 103 | 39 / 184 / 9 | – |  | e_grid_edge;gaia_acceleration | 455 | False | not_converged;e_at_limit |
| TIC373702832.01_pg | A | 1003.4 [985.9, 1020.2] | 0.53 [0.44, 0.62] | 36 [27, 44] | 314 [295, 331] | 1.00 | 1.51 [1.00, 2.39] | 0.14 [0.07, 0.50] | 0.18 | 249 [200, 299] | 0.16 [0.15, 0.18] | 7.2 [5.6, 8.8] | 102 | 34 / 294 / – | – |  |  | 751 | True | clean |
| TIC461662516.01_gaia | G | 918.2 [904.4, 934.0] | 0.39 [0.27, 0.49] | 23 [13, 33] | 237 [217, 256] | 1.00 | 0.42 [0.31, 0.79] | 0.06 [0.02, 0.19] | 0.09 | 92 [75, 110] | 2.20 [2.04, 2.40] | 2.4 [2.1, 2.9] | 100 | -26 / 19840 / 2 | – |  |  | 544 | False | not_converged |
| TIC356896550.01_gaia | G | 2372.6 [2331.9, 2448.9] | 0.69 [0.66, 0.73] | 98 [96, 100] | 282 [280, 284] | 0.96 | 0.37 [0.27, 0.53] | 0.04 [0.01, 0.11] | 0.01 | 347 [284, 472] | 1.04 [0.99, 1.09] | 4.6 [3.9, 6.3] | 99 | 9 / 2387 / 0 | – |  | e_grid_edge | 306 | False | not_converged |
| TIC167304040.01_pg | A | 1200.4 [1167.3, 1246.5] | 0.41 [0.24, 0.53] | 89 [81, 95] | 245 [230, 255] | 1.00 | 0.35 [0.25, 0.49] | 0.05 [0.05, 0.05] | 0.00 | 121 [107, 137] | 0.11 [0.08, 0.14] | 2.6 [2.2, 3.1] | 99 | 667 / -47 / 1 | – |  | e_grid_edge;gaia_acceleration | 857 | True | clean |
| TIC356820646.01_gaia | G | 1050.8 [1028.1, 1070.9] | 0.58 [0.44, 0.71] | 149 [139, 158] | 324 [305, 342] | 1.00 | 0.10 [0.07, 0.15] | 0.02 [0.00, 0.03] | 0.02 | 29 [26, 33] | 0.11 [0.10, 0.13] | 0.8 [0.6, 1.0] | 96 | 105 / 152 / 0 | 60 [50, 70] |  |  | 899 | True | clean |
| TIC417175621.01_pg | A | 545.1 [526.8, 554.6] | 0.44 [0.28, 0.63] | 67 [56, 80] | 82 [63, 121] | 0.85 | 2.24 [1.76, 2.93] | 0.47 [0.28, 0.54] | 0.64 | 393 [363, 423] | 1.37 [0.86, 1.83] | 18.8 [16.7, 22.9] | 96 | 3891 / 26 / 1 | 28 [15, 44] |  | e_grid_edge;alias_ambiguous | 382 | False | not_converged |
| TIC439519959.01_pg | A | 2337.2 [2242.9, 2485.0] | 0.31 [0.15, 0.47] | 122 [109, 143] | 289 [280, 306] | 1.00 | 0.45 [0.34, 0.64] | 0.01 [0.00, 0.02] | 0.00 | 174 [129, 224] | 0.26 [0.23, 0.31] | 1.8 [1.3, 2.2] | 94 | 52 / 322 / 3 | – |  | beyond_gaia_baseline;gaia_acceleration | 584 | False | not_converged |
| TIC212344482.01_pg | A | 2084.5 [1878.2, 2302.2] | 0.63 [0.43, 0.78] | 116 [76, 143] | 193 [177, 214] | 0.99 | 0.53 [0.34, 0.92] | 0.05 [0.01, 0.13] | 0.04 | 302 [245, 401] | 2.51 [2.27, 2.84] | 5.0 [3.3, 7.2] | 87 | 41 / 1453 / – | – | i |  | 378 | False | not_converged |
| TIC255908136.01_pg | A | 848.0 [821.8, 868.2] | 0.82 [0.78, 0.85] | 98 [89, 108] | 48 [38, 57] | 1.00 | 0.20 [0.15, 0.25] | 0.04 [0.02, 0.05] | 0.00 | 87 [77, 107] | 0.30 [0.25, 0.36] | 4.7 [4.1, 5.4] | 86 | 213 / 51 / 7 | – |  | e_grid_edge;gaia_acceleration | 480 | False | not_converged |
| TIC175182754.01_pg | A | 100.1 [99.9, 100.5] | 0.33 [0.12, 0.48] | 143 [132, 154] | 35 [10, 66] | 0.98 | 4.06 [1.90, 7.06] | 0.22 [0.05, 0.57] | 0.36 | 92 [50, 138] | 0.26 [0.21, 0.31] | 21.7 [11.8, 33.2] | 86 | 0 / 78 / 6 | – |  |  | 378 | False | not_converged |
| TIC461662516.01_pg | A | 21.6 [21.6, 21.6] | 0.55 [0.43, 0.64] | 39 [13, 111] | 117 [75, 173] | 0.87 | 0.61 [0.34, 2.27] | 0.08 [0.02, 0.95] | 0.35 | 14 [12, 15] | 0.26 [0.15, 0.52] | 18.7 [15.3, 22.2] | 86 | 166 / 10 / 6 | – | i |  | 330 | False | not_converged |
| TIC231973885.01_pg | A | 100.7 [100.6, 100.9] | 0.46 [0.33, 0.54] | 149 [140, 156] | 318 [302, 334] | 1.00 | 3.66 [2.58, 5.81] | 0.91 [0.77, 0.99] | 1.00 | 111 [92, 128] | 0.22 [0.19, 0.24] | 29.1 [23.7, 35.9] | 85 | -0 / 119 / 0 | – |  | gaia_acceleration | 340 | False | not_converged |
| TIC315810194.01_pg | A | 1548.8 [1499.9, 1587.4] | 0.65 [0.48, 0.80] | 96 [93, 99] | 256 [253, 259] | 1.00 | 1.09 [0.76, 1.62] | 0.26 [0.19, 0.50] | 0.29 | 670 [578, 781] | 1.00 [0.82, 1.38] | 12.5 [10.4, 16.8] | 83 | 67 / 213 / – | – |  | e_grid_edge | 662 | True | clean |
| TIC220082557.01_pg | A | 1407.0 [1378.6, 1425.7] | 0.65 [0.47, 0.81] | 81 [75, 88] | 171 [166, 177] | 1.00 | 3.37 [2.28, 4.67] | 0.57 [0.21, 0.64] | 0.77 | 1011 [804, 1181] | 0.17 [0.15, 0.22] | 21.0 [16.6, 26.4] | 83 | 78 / 166 / – | – |  |  | 662 | True | clean |
| TIC159803421.01_pg | A | 1783.8 [1747.6, 1822.4] | 0.71 [0.64, 0.84] | 37 [17, 93] | 27 [6, 50] | 0.98 | 0.10 [0.04, 0.20] | 0.02 [0.00, 0.04] | 0.15 | 42 [29, 54] | 3.02 [1.17, 5.63] | 0.9 [0.6, 1.4] | 82 | 26 / 22 / 2421 | – | i |  | 361 | False | not_converged |
| TIC159803421.01_gaia | G | 1789.4 [1744.7, 1835.6] | 0.72 [0.62, 0.88] | 142 [56, 160] | 37 [18, 57] | 0.99 | 0.12 [0.06, 0.23] | 0.01 [0.00, 0.04] | 0.13 | 46 [32, 58] | 4.23 [2.06, 6.98] | 1.0 [0.6, 2.0] | 81 | 26 / 21 / 2216 | – | i |  | 339 | False | not_converged |
| TIC158113583.01_pg | A | 469.8 [467.5, 471.9] | 0.61 [0.52, 0.71] | 87 [84, 91] | 307 [303, 311] | 1.00 | 0.15 [0.12, 0.19] | 0.01 [0.00, 0.01] | 0.00 | 47 [42, 54] | 0.14 [0.13, 0.16] | 2.8 [2.4, 3.6] | 78 | 36 / 236 / 8 | – |  | e_grid_edge | 1165 | True | clean |
| TIC308751185.01_gaia | G | 3261.5 [3061.6, 3433.1] | 0.61 [0.57, 0.69] | 44 [38, 51] | 49 [40, 56] | 1.00 | 3.83 [2.22, 8.75] | 0.96 [0.74, 1.00] | 0.95 | 1702 [1208, 2493] | 2.21 [2.06, 2.48] | 15.6 [10.1, 22.4] | 74 | 31 / 4275 / 3 | – |  | alias_ambiguous | 388 | False | not_converged |
| TIC158272742.01_gaia | G | 2915.5 [2367.9, 3454.3] | 0.70 [0.63, 0.77] | 132 [126, 140] | 268 [257, 281] | 0.93 | 0.51 [0.32, 1.91] | 0.06 [0.02, 0.43] | 0.18 | 326 [180, 914] | 0.71 [0.61, 0.85] | 3.8 [2.3, 10.2] | 73 | 24 / 654 / 0 | – |  | e_grid_edge;alias_ambiguous | 299 | False | not_converged |
| TIC220318793.01_gaia | G | 122.0 [121.8, 122.3] | 0.49 [0.39, 0.57] | 82 [79, 84] | 239 [235, 244] | 1.00 | 1.31 [0.99, 1.47] | 0.64 [0.44, 0.79] | 0.59 | 163 [134, 182] | 0.37 [0.34, 0.41] | 37.6 [31.3, 42.2] | 73 | 35 / 290 / 0 | – |  | gaia_scan_alias | 1003 | True | clean |
| TIC180730928.01_pg | A | 238.0 [236.8, 239.1] | 0.74 [0.58, 0.82] | 137 [127, 150] | 9 [336, 40] | 0.99 | 2.07 [1.38, 3.09] | 0.12 [0.06, 0.24] | 0.11 | 120 [100, 144] | 0.20 [0.16, 0.24] | 16.8 [12.8, 22.0] | 70 | 80 / 98 / 4 | – |  | e_grid_edge | 594 | False | not_converged |
| TIC140659978.01_pg | A | 952.1 [940.6, 965.3] | 0.45 [0.27, 0.59] | 95 [88, 101] | 122 [116, 130] | 1.00 | 0.09 [0.07, 0.13] | 0.05 [0.04, 0.05] | 0.10 | 52 [44, 59] | 0.08 [0.07, 0.09] | 1.5 [1.2, 1.8] | 67 | 53 / 105 / 1 | 13 [6, 21] |  |  | 1276 | True | clean |
| TIC302771290.01_gaia | G | 358.9 [355.1, 379.6] | 0.17 [0.06, 0.37] | 134 [126, 149] | 166 [146, 192] | 0.98 | 0.20 [0.10, 0.27] | 0.03 [0.02, 0.05] | 0.12 | 30 [14, 40] | 0.62 [0.54, 0.72] | 1.9 [0.9, 2.6] | 66 | 32 / 138 / 1 | – |  | gaia_scan_alias | 332 | False | not_converged |
| TIC452895993.01_gaia | G | 1595.8 [1522.3, 1686.1] | 0.29 [0.08, 0.63] | 72 [65, 81] | 314 [307, 321] | 1.00 | 1.49 [1.19, 1.95] | 0.41 [0.31, 0.49] | 0.53 | 743 [665, 858] | 0.52 [0.43, 0.69] | 11.3 [9.8, 14.2] | 64 | 201 / 228 / – | – |  |  | 489 | False | not_converged |
| TIC452895993.01_pg | A | 1595.6 [1528.7, 1674.9] | 0.36 [0.08, 0.87] | 68 [59, 77] | 310 [299, 319] | 0.99 | 1.16 [0.20, 1.64] | 0.29 [0.04, 0.47] | 0.30 | 667 [145, 789] | 0.52 [0.45, 0.69] | 9.7 [2.6, 12.7] | 64 | 188 / 247 / – | 35 [26, 48] |  |  | 309 | False | not_converged |
| TIC377506471.01_pg | A | 467.9 [464.9, 470.3] | 0.69 [0.57, 0.78] | 70 [65, 75] | 354 [349, 358] | 1.00 | 2.42 [1.79, 3.08] | 0.04 [0.01, 0.06] | 0.00 | 199 [162, 247] | 0.37 [0.32, 0.43] | 13.0 [9.6, 18.2] | 62 | 42 / 195 / 0 | – |  | e_grid_edge | 1259 | True | clean |
| TIC333057755.01_pg | A | 154.4 [153.6, 155.1] | 0.36 [0.20, 0.53] | 31 [26, 39] | 11 [346, 30] | 0.98 | 10.52 [7.42, 14.82] | 0.97 [0.92, 0.99] | 0.98 | 227 [195, 257] | 1.63 [1.43, 1.88] | 36.0 [30.0, 42.6] | 55 | 86 / 54 / 8 | – |  | e_grid_edge;alias_ambiguous | 656 | True | M3>=5 |
| TIC283939331.01_pg | A | 100.3 [100.1, 100.5] | 0.29 [0.11, 0.45] | 98 [91, 106] | 287 [276, 296] | 1.00 | 1.52 [1.39, 1.92] | 0.76 [0.58, 0.88] | 0.91 | 170 [154, 188] | 0.20 [0.17, 0.24] | 40.1 [35.6, 44.4] | 55 | 121 / 39 / 4 | – |  |  | 477 | False | not_converged |
| TIC197735761.01_gaia | G | 1870.5 [1754.9, 2028.3] | 0.65 [0.29, 0.84] | 100 [90, 111] | 252 [245, 257] | 1.00 | 0.16 [0.12, 0.23] | 0.02 [0.01, 0.04] | 0.00 | 112 [91, 138] | 0.21 [0.18, 0.26] | 2.0 [1.3, 3.6] | 52 | 52 / 251 / 2 | – |  | alias_ambiguous | 515 | False | not_converged |
| TIC248410138.01_gaia | G | 1287.8 [1199.1, 1384.6] | 0.25 [0.12, 0.42] | 88 [86, 90] | 47 [43, 50] | 1.00 | 0.24 [0.19, 0.31] | 0.03 [0.01, 0.04] | 0.00 | 143 [119, 167] | 0.44 [0.39, 0.49] | 2.6 [2.2, 3.2] | 46 | 42 / 243 / 0 | – |  |  | 1067 | True | clean |
| TIC248410138.01_pg | A | 1333.1 [1278.2, 1424.1] | 0.25 [0.11, 0.40] | 89 [87, 91] | 47 [44, 50] | 1.00 | 0.23 [0.18, 0.30] | 0.02 [0.01, 0.04] | 0.00 | 141 [121, 169] | 0.45 [0.40, 0.50] | 2.5 [2.1, 2.9] | 46 | 42 / 243 / 0 | – |  |  | 1076 | True | clean |
| TIC139148071.01_pg | A | 3059.7 [2738.2, 3294.2] | 0.19 [0.06, 0.41] | 122 [106, 144] | 178 [167, 193] | 0.99 | 0.15 [0.10, 0.21] | 0.02 [0.01, 0.04] | 0.00 | 124 [92, 165] | 0.61 [0.46, 0.84] | 1.0 [0.7, 1.4] | 46 | 28 / 143 / 30 | – |  | beyond_gaia_baseline | 675 | True | clean |
| TIC80059889.01_pg | A | 101.7 [101.5, 102.0] | 0.54 [0.46, 0.59] | 116 [103, 132] | 332 [309, 351] | 0.91 | 0.96 [0.52, 1.80] | 0.11 [0.02, 0.57] | 0.26 | 64 [39, 111] | 0.39 [0.35, 0.43] | 18.6 [10.8, 32.1] | 41 | 10 / 149 / 4 | – |  | e_grid_edge | 310 | False | not_converged |
| TIC25078120.01_pg | A | 1522.7 [1458.8, 1582.1] | 0.15 [0.05, 0.30] | 166 [161, 170] | 322 [301, 340] | 1.00 | 0.82 [0.58, 1.28] | 0.04 [0.01, 0.13] | 0.10 | 118 [100, 139] | 1.02 [0.95, 1.09] | 1.7 [1.4, 2.1] | 40 | 50 / 186 / 7 | – |  |  | 735 | True | clean |
| TIC387901176.01_pg | A | 99.9 [99.7, 100.2] | 0.15 [0.05, 0.30] | 36 [21, 44] | 304 [291, 330] | 0.92 | 0.74 [0.54, 1.15] | 0.05 [0.01, 0.14] | 0.07 | 46 [27, 62] | 0.44 [0.37, 0.50] | 10.2 [6.2, 13.8] | 37 | 4 / 172 / 0 | – |  | gaia_acceleration | 311 | False | not_converged |
| TIC458490358.01_pg | A | 35.1 [35.1, 35.1] | 0.51 [0.33, 0.67] | 33 [21, 46] | 173 [145, 197] | 0.99 | 0.75 [0.53, 1.33] | 0.05 [0.01, 0.21] | 0.14 | 21 [18, 24] | 0.15 [0.12, 0.19] | 15.8 [13.0, 20.0] | 35 | 71 / 32 / 0 | – |  | alias_ambiguous | 582 | False | not_converged |
| TIC29778064.01_gaia | G | 1898.5 [1731.0, 2458.8] | 0.88 [0.60, 0.94] | 78 [67, 88] | 229 [211, 247] | 1.00 | 0.04 [0.02, 0.09] | 0.03 [0.01, 0.04] | 0.47 | 35 [21, 49] | 0.13 [0.09, 0.17] | 1.0 [0.4, 2.1] | 33 | 75 / 26 / 3 | – |  |  | 314 | False | not_converged;e_at_limit |
| TIC118271404.01_pg | A | 39.0 [39.0, 39.1] | 0.49 [0.25, 0.68] | 52 [41, 63] | 120 [86, 141] | 0.89 | 1.11 [0.81, 1.48] | 0.40 [0.28, 0.48] | 0.46 | 47 [39, 54] | 0.18 [0.15, 0.23] | 31.1 [24.8, 40.4] | 33 | 53 / 51 / 4 | – |  | e_grid_edge;gaia_acceleration;alias_ambiguous | 541 | False | not_converged |
| TIC83939434.01_pg | A | 29.1 [29.1, 29.1] | 0.44 [0.22, 0.55] | 106 [96, 116] | 159 [152, 166] | 1.00 | 1.72 [1.30, 2.26] | 0.57 [0.29, 0.62] | 0.78 | 59 [51, 66] | 0.25 [0.21, 0.29] | 50.6 [42.4, 58.9] | 33 | 52 / 180 / 1 | – |  | e_grid_edge;alias_ambiguous | 993 | True | clean |
| TIC103777040.01_pg | A | 16.4 [16.3, 16.5] | 0.38 [0.13, 0.54] | 104 [29, 159] | 136 [15, 252] | 0.54 | 0.01 [0.00, 0.04] | 0.03 [0.01, 0.05] | 0.86 | 0 [0, 1] | 0.03 [0.01, 0.06] | 0.2 [0.1, 1.0] | 32 | 0 / 1 / 8 | – | i;M3 | alias_ambiguous | 344 | False | not_converged;M3_prior |
| TIC425077106.01_pg | A | 281.3 [276.6, 284.4] | 0.63 [0.41, 0.75] | 90 [76, 104] | 280 [266, 294] | 1.00 | 1.21 [0.87, 1.63] | 0.36 [0.27, 0.45] | 0.41 | 180 [153, 209] | 0.19 [0.14, 0.25] | 21.7 [16.4, 28.8] | 31 | 60 / 32 / – | – |  | e_grid_edge;gaia_acceleration;alias_ambiguous | 600 | False | not_converged |
| TIC161563111.01_pg | A | 15.8 [15.8, 15.8] | 0.42 [0.29, 0.48] | 96 [50, 138] | 136 [23, 264] | 0.52 | 0.27 [0.19, 0.47] | 0.02 [0.01, 0.05] | 0.01 | 5 [4, 5] | 0.02 [0.01, 0.04] | 7.5 [6.4, 8.7] | 28 | 92 / 1 / 5 | – | i |  | 424 | False | not_converged |
| TIC160065970.01_pg | A | 1978.2 [1673.8, 2185.8] | 0.46 [0.21, 0.72] | 47 [19, 81] | 8 [314, 142] | 0.66 | 0.04 [0.01, 0.08] | 0.03 [0.01, 0.04] | 0.52 | 20 [5, 77] | 0.16 [0.13, 0.21] | 0.3 [0.1, 0.9] | 27 | -0 / 43 / 1 | – | i | e_grid_edge;alias_ambiguous | 297 | False | not_converged |
| TIC102929927.01_pg | A | 161.8 [161.0, 162.9] | 0.41 [0.21, 0.52] | 79 [62, 95] | 325 [303, 340] | 0.99 | 3.04 [2.33, 3.98] | 0.94 [0.86, 0.99] | 0.99 | 258 [235, 283] | 2.35 [2.03, 2.79] | 41.3 [35.0, 48.4] | 27 | 128 / 9 / 0 | 43 [33, 64] | i | alias_ambiguous | 678 | True | clean |
| TIC21442712.01_pg | A | 296.8 [291.5, 301.8] | 0.33 [0.11, 0.61] | 133 [113, 150] | 4 [304, 58] | 0.95 | 0.41 [0.30, 0.76] | 0.41 [0.34, 0.56] | 0.47 | 128 [105, 154] | 0.06 [0.05, 0.08] | 10.3 [8.4, 13.8] | 25 | 62 / 43 / 2 | – |  | alias_ambiguous | 432 | False | not_converged |
| TIC256640207.01_gaia | G | 1265.2 [1154.9, 1442.8] | 0.38 [0.12, 0.69] | 43 [25, 57] | 147 [84, 217] | 0.94 | 0.03 [0.02, 0.05] | 0.01 [0.01, 0.02] | 0.50 | 12 [9, 15] | 0.05 [0.04, 0.06] | 0.2 [0.2, 0.3] | 17 | 38 / 36 / 3 | – |  |  | 401 | False | not_converged |
| TIC601366244.01_pg | A | 58.7 [58.3, 59.4] | 0.16 [0.05, 0.30] | 91 [73, 109] | 86 [57, 248] | 0.60 | 0.04 [0.01, 0.18] | 0.03 [0.01, 0.04] | 0.54 | 3 [0, 14] | 0.10 [0.05, 0.12] | 1.2 [0.2, 5.3] | 9 | 21 / 33 / 5 | – | i;M3 | e_grid_edge;alias_ambiguous | 349 | False | not_converged;dBIC<=10;M3_prior |
| TIC5506314.01_pg | A | 1339.6 [1155.7, 1480.5] | 0.49 [0.15, 0.76] | 74 [61, 91] | 88 [281, 246] | 0.60 | 0.41 [0.26, 0.68] | 0.04 [0.01, 0.05] | 0.02 | 180 [116, 281] | 0.50 [0.38, 0.79] | 3.5 [2.4, 7.3] | 7 | 1 / 319 / – | – | i | e_grid_edge;gaia_acceleration;alias_ambiguous | 301 | False | not_converged;dBIC<=10 |
| TIC83939434.01_gaia | G | 2135.4 [1814.8, 2378.6] | 0.39 [0.11, 0.82] | 87 [65, 124] | 273 [123, 316] | 0.51 | 0.03 [0.01, 0.08] | 0.02 [0.01, 0.04] | 0.64 | 21 [8, 52] | 0.32 [0.25, 0.45] | 0.3 [0.1, 0.9] | 4 | 0 / 124 / 0 | – | i | e_grid_edge;alias_ambiguous | 305 | False | not_converged;dBIC<=10 |
| TIC43846099.01_pg | A | 20.0 [19.7, 20.1] | 0.37 [0.17, 0.55] | 76 [15, 116] | 49 [309, 144] | 0.65 | 0.17 [0.11, 0.64] | 0.03 [0.01, 0.05] | 0.11 | 6 [4, 7] | 0.07 [0.03, 0.20] | 7.1 [5.3, 9.9] | 0 | 27 / 11 / 8 | – | i |  | 355 | False | not_converged;dBIC<=10 |
| TIC415783540.01_pg | T | 467.8 [452.3, 478.6] | 0.46 [0.13, 0.83] | 104 [97, 121] | 333 [317, 344] | 0.86 | 0.37 [0.25, 0.90] | 0.06 [0.02, 0.23] | 0.07 | 119 [86, 203] | 0.66 [0.54, 0.80] | 7.2 [4.9, 16.0] | -6 | 24 / 33 / 9 | – |  | e_grid_edge;alias_ambiguous | 333 | False | not_converged;dBIC<=10 |

Against Gaia's own outer orbit (where step 13 has one):

| fit | Gaia solution | P2 Gaia / joint (d) | e Gaia / joint | i Gaia / joint (°) | node mod 180 Gaia / joint (°) |
|---|---|---|---|---|---|
| TIC118826280.01_pg | OrbitalAlternative | 1831.9 / 465.6 | 0.56 / 0.11 | 93 / 83 | 177 / 33 |
| TIC229741985.01_pg | Orbital | 47.8 / 2052.8 | 0.20 / 0.23 | 118 / 82 | 89 / 61 |
| TIC371738956.01_pg | Orbital | 1450.1 / 1445.8 | 0.92 / 0.86 | 100 / 100 | 92 / 90 |
| TIC356001283.01_pg | OrbitalAlternative | 1034.4 / 1013.9 | 0.26 / 0.29 | 115 / 114 | 93 / 96 |
| TIC365301387.01_pg | SB1 | 211.6 / 212.0 | 0.04 / 0.18 | nan / 91 | nan / 98 |
| TIC402130407.01_pg | VIMO | 3347.0 / 3148.5 | 0.29 / 0.31 | 30 / 28 | 87 / 55 |
| TIC219843981.01_pg | Orbital | 636.6 / 636.5 | 0.40 / 0.72 | 75 / 76 | 81 / 83 |
| TIC394452884.01_pg | SB1 | 488.3 / 494.0 | 0.30 / 0.39 | nan / 78 | nan / 128 |
| TIC262434790.01_pg | Orbital | 1042.7 / 1123.9 | 0.12 / 0.46 | 25 / 24 | 139 / 52 |
| TIC123625970.01_pg | AstroSpectroSB1 | 1722.9 / 2313.0 | 0.57 / 0.19 | 41 / 18 | 199 / 176 |
| TIC239309691.01_pg | OrbitalPoorlyConstrained | 3496.6 / 3035.1 | 0.28 / 0.23 | 72 / 71 | 137 / 137 |
| TIC412063998.01_pg | Orbital | 722.3 / 825.9 | 0.34 / 0.61 | 107 / 121 | 13 / 3 |
| TIC207496306.01_pg | Orbital | 112.7 / 113.1 | 0.04 / 0.02 | 99 / 102 | 9 / 16 |
| TIC139703005.01_pg | Orbital | 762.6 / 761.9 | 0.19 / 0.19 | 72 / 72 | 63 / 63 |
| TIC296449358.01_pg | Orbital | 307.4 / 307.6 | 0.48 / 0.49 | 148 / 149 | 89 / 90 |
| TIC198416591.01_pg | Orbital | 1120.5 / 1115.1 | 0.51 / 0.74 | 128 / 132 | 46 / 28 |
| TIC115046240.01_pg | Orbital | 769.3 / 771.3 | 0.43 / 0.42 | 160 / 169 | 163 / 54 |
| TIC345482340.01_pg | Orbital | 2005.6 / 44.4 | 0.23 / 0.37 | 46 / 27 | 5 / 144 |
| TIC461662516.01_pg | Orbital | 904.2 / 21.6 | 0.47 / 0.55 | 48 / 39 | 7 / 114 |
| TIC229082842.01_pg | AstroSpectroSB1 | 975.8 / 967.6 | 0.02 / 0.10 | 99 / 98 | 61 / 61 |
| TIC424723563.01_pg | VIMO | 3213.3 / 2247.1 | 0.80 / 0.63 | 112 / 131 | 85 / 84 |
| TIC335720078.01_pg | Orbital | 996.4 / 992.0 | 0.34 / 0.29 | 158 / 157 | 16 / 7 |
| TIC452955107.01_pg | AstroSpectroSB1 | 450.7 / 449.8 | 0.28 / 0.23 | 132 / 132 | 69 / 70 |
| TIC118271404.01_pg | SB2 | 9.4 / 39.0 | 0.11 / 0.49 | nan / 52 | nan / 125 |
| TIC24606516.01_pg | Orbital | 1655.3 / 1652.3 | 0.48 / 0.48 | 95 / 94 | 113 / 113 |
| TIC320536498.01_pg | Orbital | 1083.3 / 1082.0 | 0.68 / 0.62 | 123 / 123 | 161 / 158 |
| TIC55753802.01_pg | Orbital | 2319.4 / 2190.7 | 0.64 / 0.62 | 22 / 18 | 2 / 9 |
| TIC31655792.01_pg | OrbitalAlternative | 3077.6 / 697.7 | 0.54 / 0.35 | 77 / 87 | 133 / 111 |
| TIC237130278.01_pg | Orbital | 509.3 / 519.2 | 0.17 / 0.35 | 76 / 45 | 121 / 82 |
| TIC8673277.01_pg | OrbitalAlternative | 456.7 / 457.3 | 0.28 / 0.30 | 106 / 106 | 127 / 127 |
| TIC176983267.01_pg | OrbitalPoorlyConstrained | 4259.3 / 2010.5 | 0.31 / 0.19 | 143 / 159 | 144 / 132 |
| TIC79403459.01_pg | OrbitalAlternative | 1247.4 / 1216.1 | 0.58 / 0.57 | 41 / 46 | 62 / 64 |
| TIC377296926.01_pg | Orbital | 2342.8 / 595.5 | 0.45 / 0.94 | 94 / 88 | 175 / 177 |
| TIC320268279.01_pg | Orbital | 824.6 / 828.9 | 0.44 / 0.47 | 115 / 115 | 106 / 106 |
| TIC366557556.01_pg | Orbital | 234.9 / 234.8 | 0.69 / 0.70 | 26 / 24 | 142 / 145 |
| TIC103777040.01_pg | Orbital | 1741.3 / 16.4 | 0.73 / 0.38 | 120 / 104 | 138 / 150 |
| TIC219176881.01_pg | OrbitalPoorlyConstrained | 4862.7 / 599.6 | 0.35 / 0.38 | 126 / 85 | 60 / 97 |
| TIC198280388.01_pg | Orbital | 632.0 / 627.7 | 0.08 / 0.15 | 83 / 83 | 125 / 126 |
| TIC359676320.01_pg | OrbitalAlternative | 1699.4 / 1695.7 | 0.36 / 0.36 | 107 / 107 | 74 / 74 |
| TIC93316328.01_pg | Orbital | 423.1 / 422.7 | 0.33 / 0.32 | 58 / 56 | 163 / 162 |
| TIC219900027.01_pg | Orbital | 1976.9 / 1473.0 | 0.51 / 0.58 | 37 / 30 | 10 / 110 |
| TIC229751802.01_pg | Orbital | 217.0 / 217.2 | 0.53 / 0.48 | 100 / 102 | 12 / 11 |
| TIC76698707.01_pg | AstroSpectroSB1 | 144.4 / 144.4 | 0.26 / 0.26 | 87 / 86 | 27 / 28 |
| TIC305536358.01_pg | Orbital | 470.4 / 470.7 | 0.66 / 0.62 | 48 / 48 | 91 / 96 |
| TIC159803421.01_pg | AstroSpectroSB1 | 1888.8 / 1783.8 | 0.70 / 0.71 | 91 / 37 | 47 / 27 |
| TIC77557473.01_pg | OrbitalAlternative | 2147.2 / 1267.2 | 0.50 / 0.66 | 28 / 16 | 134 / 2 |
| TIC377251803.01_pg | Orbital | 1309.0 / 1309.5 | 0.23 / 0.23 | 13 / 12 | 9 / 6 |
| TIC431633352.01_pg | Orbital | 843.5 / 838.7 | 0.29 / 0.31 | 80 / 81 | 73 / 73 |
| TIC315937374.01_pg | Orbital | 664.7 / 665.2 | 0.24 / 0.22 | 99 / 100 | 108 / 109 |
| TIC356150515.01_pg | Orbital | 2086.3 / 1966.8 | 0.35 / 0.55 | 101 / 97 | 130 / 122 |
| TIC144598282.01_pg | Orbital | 377.6 / 379.5 | 0.22 / 0.23 | 92 / 91 | 151 / 150 |
| TIC273872891.01_pg | Orbital | 937.9 / 943.9 | 0.22 / 0.34 | 98 / 100 | 89 / 92 |
| TIC316250867.01_pg | Orbital | 1258.1 / 1242.9 | 0.68 / 0.69 | 70 / 62 | 33 / 33 |
| TIC231922417.01_pg | AstroSpectroSB1 | 66.8 / 66.9 | 0.00 / 0.00 | 84 / 76 | 294 / 111 |
| TIC394179296.01_pg | Orbital | 656.6 / 654.3 | 0.07 / 0.05 | 76 / 77 | 12 / 11 |
| TIC164646288.01_pg | Orbital | 192.6 / 192.3 | 0.14 / 0.08 | 90 / 95 | 34 / 42 |
| TIC410359089.01_pg | OrbitalPoorlyConstrained | 5129.7 / 2844.6 | 0.43 / 0.26 | 124 / 135 | 149 / 147 |
| TIC14091704.01_pg | AstroSpectroSB1 | 3833.4 / 2440.3 | 0.73 / 0.68 | 24 / 10 | 3 / 1 |
| TIC300972613.01_pg | AstroSpectroSB1 | 5474.7 / 1785.6 | 0.60 / 0.20 | 97 / 94 | 360 / 1 |
| TIC424461577.01_pg | VIMO | 1013.3 / 1008.5 | 0.42 / 0.46 | 96 / 95 | 169 / 169 |
| TIC140212820.01_pg | AstroSpectroSB1 | 434.0 / 433.9 | 0.37 / 0.38 | 97 / 97 | 256 / 76 |
| TIC280055342.01_pg | Orbital | 245.6 / 244.7 | 0.53 / 0.66 | 113 / 114 | 15 / 15 |
| TIC258351350.01_pg | Orbital | 384.7 / 384.0 | 0.25 / 0.29 | 112 / 111 | 125 / 126 |
| TIC99931724.01_pg | Orbital | 880.4 / 886.7 | 0.10 / 0.11 | 54 / 51 | 35 / 36 |
| TIC240873079.01_pg | Orbital | 603.5 / 591.1 | 0.58 / 0.60 | 76 / 75 | 105 / 104 |
| TIC170937974.01_pg | Orbital | 409.9 / 412.8 | 0.35 / 0.21 | 130 / 134 | 27 / 30 |
| TIC248410138.01_pg | Orbital | 1325.8 / 1333.1 | 0.16 / 0.25 | 89 / 89 | 51 / 47 |
| TIC237290473.01_pg | Orbital | 1371.5 / 1321.2 | 0.50 / 0.19 | 84 / 82 | 35 / 35 |
| TIC154511165.01_pg | Orbital | 3708.6 / 2242.7 | 0.00 / 0.26 | 37 / 48 | 9 / 18 |
| TIC197886566.01_pg | AstroSpectroSB1 | 2377.2 / 2370.1 | 0.19 / 0.19 | 104 / 104 | 24 / 24 |
| TIC255921197.01_pg | Orbital | 1047.0 / 1043.7 | 0.38 / 0.36 | 87 / 87 | 98 / 98 |
| TIC121945407.01_pg | Orbital | 45.5 / 45.5 | 0.03 / 0.00 | 94 / 94 | 82 / 81 |
| TIC83939434.01_pg | Orbital | 1892.0 / 29.1 | 0.35 / 0.44 | 64 / 106 | 102 / 159 |
| TIC315120782.01_pg | VIMO | 2881.1 / 2377.0 | 0.80 / 0.60 | 144 / 138 | 175 / 148 |
| TIC264508409.01_pg | AstroSpectroSB1 | 547.7 / 547.6 | 0.25 / 0.25 | 155 / 152 | 119 / 122 |
| TIC193822785.01_pg | AstroSpectroSB1 | 545.7 / 545.7 | 0.33 / 0.34 | 80 / 80 | 48 / 48 |
| TIC245950209.01_pg | Orbital | 543.7 / 541.7 | 0.28 / 0.26 | 104 / 104 | 48 / 49 |
| TIC7849727.01_pg | Orbital | 245.8 / 245.3 | 0.18 / 0.40 | 77 / 77 | 55 / 61 |
| TIC26432264.01_pg | Orbital | 1384.6 / 1382.6 | 0.72 / 0.68 | 89 / 91 | 174 / 171 |
| TIC122070918.01_pg | Orbital | 753.9 / 752.9 | 0.29 / 0.27 | 104 / 104 | 162 / 164 |
| TIC159723646.01_pg | Orbital | 1468.7 / 1490.2 | 0.79 / 0.81 | 111 / 110 | 129 / 130 |
| TIC294206429.01_pg | Orbital | 1186.9 / 1183.3 | 0.42 / 0.41 | 82 / 81 | 151 / 154 |
| TIC129913061.01_pg | AstroSpectroSB1 | 60.4 / 60.4 | 0.50 / 0.46 | 78 / 79 | 81 / 80 |
| TIC52280468.01_pg | Orbital | 551.6 / 551.5 | 0.12 / 0.13 | 171 / 174 | 105 / 15 |
| TIC247205466.01_pg | AstroSpectroSB1 | 3609.8 / 3592.9 | 0.35 / 0.34 | 101 / 101 | 325 / 144 |
| TIC416264037.01_pg | Orbital | 691.1 / 705.1 | 0.11 / 0.29 | 96 / 101 | 22 / 23 |
| TIC469979014.01_pg | Orbital | 2074.9 / 2039.8 | 0.33 / 0.35 | 78 / 78 | 30 / 31 |
| TIC12790306.01_pg | Orbital | 54.7 / 54.7 | 0.04 / 0.00 | 77 / 75 | 141 / 141 |
| TIC71612483.01_pg | AstroSpectroSB1 | 80.8 / 80.8 | 0.23 / 0.24 | 85 / 86 | 319 / 138 |
| TIC219423316.01_pg | Orbital | 1495.4 / 1472.8 | 0.28 / 0.29 | 130 / 130 | 41 / 42 |
| TIC270507305.01_pg | AstroSpectroSB1 | 1366.5 / 1369.8 | 0.38 / 0.38 | 84 / 84 | 142 / 142 |
| TIC305386053.01_pg | Orbital | 600.4 / 600.2 | 0.22 / 0.20 | 84 / 83 | 142 / 143 |
| TIC353650675.01_pg | Orbital | 1214.9 / 1214.1 | 0.40 / 0.40 | 132 / 132 | 23 / 23 |
| TIC376963666.01_pg | OrbitalPoorlyConstrained | 936.3 / 935.9 | 0.93 / 0.92 | 91 / 54 | 16 / 174 |
| TIC164784457.01_pg | Orbital | 106.7 / 106.9 | 0.21 / 0.12 | 80 / 80 | 17 / 16 |
| TIC178242590.01_pg | Orbital | 1069.2 / 1068.4 | 0.48 / 0.51 | 141 / 143 | 128 / 127 |
| TIC381011161.01_pg | Orbital | 1072.9 / 1067.4 | 0.18 / 0.18 | 46 / 44 | 3 / 8 |
| TIC123042728.01_pg | Orbital | 106.0 / 106.0 | 0.57 / 0.56 | 76 / 77 | 25 / 26 |
| TIC337470211.01_pg | OrbitalAlternative | 1547.4 / 1562.9 | 0.23 / 0.25 | 129 / 130 | 158 / 157 |
| TIC261746657.01_pg | Orbital | 396.0 / 396.7 | 0.63 / 0.65 | 128 / 125 | 169 / 161 |
| TIC269762258.01_pg | Orbital | 434.0 / 434.1 | 0.43 / 0.38 | 154 / 153 | 39 / 34 |
| TIC158113583.01_pg | OrbitalPoorlyConstrained | 472.0 / 469.8 | 0.61 / 0.61 | 86 / 87 | 129 / 127 |
| TIC427240420.01_pg | Orbital | 322.7 / 322.6 | 0.28 / 0.28 | 89 / 89 | 161 / 161 |
| TIC367106469.01_pg | Orbital | 1596.9 / 1580.9 | 0.40 / 0.38 | 126 / 126 | 60 / 60 |
| TIC229804573.01_pg | Orbital | 723.6 / 723.9 | 0.21 / 0.20 | 70 / 70 | 118 / 119 |
| TIC426803687.01_pg | Orbital | 1131.6 / 1133.7 | 0.83 / 0.81 | 147 / 158 | 6 / 139 |
| TIC388602832.01_pg | Orbital | 2038.7 / 1328.7 | 0.83 / 0.80 | 152 / 134 | 128 / 102 |
| TIC138971570.01_pg | Orbital | 1360.9 / 1359.1 | 0.08 / 0.08 | 109 / 109 | 1 / 1 |
| TIC120251815.01_pg | Orbital | 1938.0 / 570.3 | 0.18 / 0.68 | 93 / 92 | 84 / 147 |
| TIC322493523.01_pg | Orbital | 1064.2 / 1062.9 | 0.70 / 0.71 | 95 / 97 | 25 / 25 |
| TIC196920546.01_pg | Orbital | 1358.8 / 1396.7 | 0.47 / 0.50 | 58 / 59 | 110 / 113 |
| TIC272609309.01_pg | Orbital | 479.5 / 479.4 | 0.13 / 0.14 | 124 / 124 | 24 / 25 |
| TIC278068108.01_pg | Orbital | 223.8 / 225.0 | 0.73 / 0.22 | 67 / 69 | 66 / 76 |
| TIC377506471.01_pg | RVS | 466.2 / 467.9 | 0.59 / 0.69 | 73 / 70 | nan / 174 |
| TIC337094559.01_pg | Orbital | 1220.7 / 1219.0 | 0.55 / 0.52 | 105 / 105 | 0 / 180 |
| TIC5981829.01_pg | Orbital | 1160.5 / 1168.9 | 0.63 / 0.60 | 100 / 99 | 55 / 55 |
| TIC373844472.01_pg | AstroSpectroSB1 | 175.5 / 175.7 | 0.51 / 0.62 | 95 / 94 | 267 / 80 |
| TIC147201138.01_pg | Orbital | 844.5 / 836.2 | 0.78 / 0.78 | 90 / 96 | 93 / 97 |
| TIC41536849.01_pg | Orbital | 1393.4 / 1392.7 | 0.70 / 0.71 | 87 / 87 | 150 / 150 |
| TIC237234024.01_pg | Orbital | 171.8 / 172.2 | 0.27 / 0.25 | 92 / 92 | 38 / 38 |
| TIC239022536.01_pg | OrbitalAlternative | 623.6 / 622.8 | 0.34 / 0.34 | 69 / 68 | 20 / 19 |
| TIC55369219.01_pg | Orbital | 621.8 / 621.5 | 0.27 / 0.32 | 82 / 82 | 33 / 29 |
| TIC452575636.01_pg | Orbital | 803.9 / 803.5 | 0.67 / 0.65 | 87 / 87 | 128 / 128 |
| TIC332488398.01_pg | AstroSpectroSB1 | 1291.6 / 1359.9 | 0.68 / 0.51 | 88 / 85 | 2 / 1 |
| TIC327259175.01_pg | Orbital | 1205.1 / 1204.8 | 0.38 / 0.38 | 58 / 58 | 40 / 40 |
| TIC38699825.01_pg | Orbital | 1472.1 / 1471.0 | 0.60 / 0.64 | 126 / 127 | 166 / 164 |
| TIC441687696.01_pg | Orbital | 1737.2 / 1721.0 | 0.52 / 0.50 | 62 / 60 | 139 / 140 |
| TIC27654882.01_pg | Orbital | 2569.9 / 2381.4 | 0.44 / 0.39 | 74 / 74 | 162 / 163 |
| TIC260161144.01_pg | Orbital | 2051.3 / 2124.7 | 0.67 / 0.75 | 101 / 101 | 165 / 164 |
| TIC11480287.01_pg | Orbital | 424.0 / 419.7 | 0.49 / 0.27 | 33 / 24 | 80 / 76 |
| TIC219222201.01_pg | Orbital | 2584.8 / 2419.6 | 0.60 / 0.58 | 115 / 115 | 110 / 111 |
| TIC435715608.01_pg | RVS | 1801.4 / 1810.4 | 0.12 / 0.12 | 91 / 91 | nan / 90 |
| TIC255802749.01_pg | Orbital | 174.4 / 173.8 | 0.17 / 0.23 | 84 / 83 | 108 / 105 |
| TIC364186087.01_pg | Orbital | 1019.2 / 1029.3 | 0.16 / 0.06 | 95 / 94 | 173 / 171 |
| TIC166624433.01_pg | Orbital | 180.4 / 174.4 | 0.06 / 0.59 | 83 / 77 | 147 / 152 |
| TIC150361911.01_pg | Orbital | 2437.6 / 594.1 | 0.41 / 0.73 | 24 / 68 | 147 / 73 |
| TIC366972961.01_pg | Orbital | 1445.5 / 1445.6 | 0.21 / 0.21 | 143 / 144 | 93 / 93 |
| TIC233193944.01_pg | Orbital | 3617.2 / 2263.4 | 0.74 / 0.56 | 94 / 92 | 133 / 136 |
| TIC229910746.01_pg | Orbital | 1827.1 / 1788.2 | 0.30 / 0.28 | 26 / 25 | 72 / 74 |
| TIC306272819.01_pg | Orbital | 910.2 / 973.6 | 0.47 / 0.56 | 87 / 84 | 98 / 101 |
| TIC276162169.01_pg | Orbital | 117.3 / 117.7 | 0.33 / 0.34 | 90 / 91 | 82 / 80 |
| TIC164557531.01_pg | Orbital | 1176.2 / 1171.3 | 0.09 / 0.08 | 113 / 113 | 179 / 180 |
| TIC387107961.01_pg | Orbital | 443.1 / 447.3 | 0.30 / 0.54 | 88 / 93 | 1 / 5 |
| TIC330234754.01_pg | Orbital | 401.5 / 127.1 | 0.50 / 0.60 | 75 / 46 | 149 / 167 |
| TIC220569051.01_pg | Orbital | 1828.4 / 1722.6 | 0.28 / 0.36 | 108 / 107 | 36 / 36 |
| TIC11113164.01_pg | Orbital | 1423.0 / 1451.7 | 0.43 / 0.51 | 70 / 61 | 90 / 83 |
| TIC237069277.01_pg | Orbital | 2270.4 / 615.7 | 0.72 / 0.84 | 71 / 91 | 94 / 87 |
| TIC150326668.01_pg | Orbital | 2928.0 / 3583.0 | 0.31 / 0.37 | 92 / 93 | 61 / 61 |
| TIC331947033.01_pg | AstroSpectroSB1 | 218.9 / 218.9 | 0.60 / 0.59 | 93 / 93 | 8 / 8 |
| TIC63192395.01_pg | Orbital | 182.9 / 183.2 | 0.23 / 0.32 | 86 / 83 | 56 / 56 |
| TIC190885165.01_pg | OrbitalAlternative | 227.3 / 227.0 | 0.10 / 0.10 | 94 / 94 | 114 / 113 |
| TIC452895993.01_pg | OrbitalPoorlyConstrained | 1802.8 / 1595.6 | 0.26 / 0.36 | 75 / 68 | 134 / 130 |
| TIC418292424.01_pg | Orbital | 1347.7 / 1357.4 | 0.50 / 0.50 | 87 / 87 | 35 / 35 |
| TIC338071673.01_pg | Orbital | 1381.5 / 1394.8 | 0.69 / 0.69 | 110 / 111 | 44 / 45 |
| TIC76989773.01_pg | AstroSpectroSB1 | 1195.0 / 1195.9 | 0.19 / 0.19 | 94 / 94 | 178 / 178 |
| TIC220397947.01_pg | Orbital | 76.5 / 76.8 | 0.15 / 0.31 | 98 / 91 | 131 / 136 |
| TIC390554357.01_pg | Orbital | 1319.2 / 1325.0 | 0.33 / 0.35 | 50 / 50 | 47 / 46 |
| TIC435863262.01_pg | AstroSpectroSB1 | 902.3 / 904.8 | 0.34 / 0.34 | 86 / 86 | 17 / 17 |
| TIC175182754.01_pg | Orbital | 1909.0 / 100.1 | 0.53 / 0.33 | 100 / 143 | 179 / 35 |
| TIC231010756.01_pg | Orbital | 2488.5 / 2286.5 | 0.61 / 0.59 | 81 / 81 | 105 / 105 |
| TIC309434176.01_pg | Orbital | 1081.1 / 1081.8 | 0.20 / 0.25 | 95 / 95 | 76 / 75 |
| TIC373702832.01_pg | Orbital | 994.6 / 1003.4 | 0.60 / 0.53 | 46 / 36 | 104 / 134 |
| TIC24972851.01_pg | Orbital | 1357.2 / 1381.5 | 0.26 / 0.27 | 51 / 51 | 156 / 156 |
| TIC271924412.01_pg | AstroSpectroSB1 | 112.9 / 112.8 | 0.25 / 0.15 | 84 / 84 | 323 / 141 |
| TIC452563490.01_pg | Orbital | 598.6 / 598.4 | 0.32 / 0.19 | 84 / 86 | 157 / 158 |
| TIC350480660.01_pg | OrbitalAlternative | 4069.0 / 3213.0 | 0.46 / 0.41 | 90 / 90 | 122 / 123 |
| TIC417497545.01_pg | AstroSpectroSB1 | 924.5 / 925.1 | 0.15 / 0.14 | 108 / 106 | 109 / 109 |
| TIC265613590.01_pg | Orbital | 793.3 / 793.9 | 0.25 / 0.24 | 92 / 92 | 106 / 106 |
| TIC417585921.01_pg | Orbital | 566.0 / 568.0 | 0.24 / 0.29 | 102 / 106 | 51 / 50 |
| TIC166773165.01_pg | Orbital | 2527.4 / 2280.2 | 0.05 / 0.06 | 80 / 79 | 23 / 23 |
| TIC438071843.01_pg | AstroSpectroSB1 | 1348.2 / 1346.0 | 0.08 / 0.07 | 95 / 95 | 123 / 123 |
| TIC278956474.01_pg | Orbital | 1204.9 / 1215.8 | 0.22 / 0.23 | 89 / 90 | 61 / 61 |
| TIC470208013.01_pg | Orbital | 2127.4 / 204.8 | 0.41 / 0.40 | 119 / 79 | 76 / 67 |
| TIC470124714.01_pg | Orbital | 774.5 / 761.9 | 0.14 / 0.14 | 88 / 89 | 155 / 154 |
| TIC343757299.01_pg | Orbital | 3013.3 / 1676.6 | 0.66 / 0.36 | 119 / 119 | 136 / 147 |
| TIC167795859.01_pg | Orbital | 1361.8 / 1272.3 | 0.25 / 0.26 | 65 / 62 | 91 / 88 |
| TIC99013269.01_pg | AstroSpectroSB1 | 603.8 / 603.8 | 0.47 / 0.47 | 93 / 93 | 268 / 88 |
| TIC370678161.01_pg | OrbitalAlternative | 489.5 / 490.8 | 0.28 / 0.19 | 94 / 92 | 6 / 8 |
| TIC333127661.01_pg | Orbital | 2024.1 / 1972.9 | 0.13 / 0.16 | 104 / 104 | 158 / 157 |
| TIC167692429.01_pg | Orbital | 329.1 / 329.1 | 0.59 / 0.54 | 88 / 86 | 36 / 36 |
| TIC468754960.01_pg | Orbital | 944.7 / 918.6 | 0.30 / 0.11 | 114 / 118 | 116 / 111 |
| TIC333868181.01_pg | Orbital | 2563.9 / 2262.0 | 0.25 / 0.22 | 72 / 70 | 107 / 107 |
| TIC167208380.01_pg | Orbital | 903.8 / 909.3 | 0.52 / 0.53 | 116 / 116 | 150 / 152 |
| TIC384031569.01_pg | Orbital | 1476.5 / 1528.5 | 0.35 / 0.38 | 89 / 90 | 148 / 148 |
| TIC300560295.01_pg | Orbital | 2071.4 / 2226.4 | 0.10 / 0.12 | 110 / 109 | 93 / 94 |
| TIC118826280.01_gaia | OrbitalAlternative | 1831.9 / 1981.2 | 0.56 / 0.55 | 93 / 93 | 177 / 176 |
| TIC402130407.01_gaia | VIMO | 3347.0 / 4125.1 | 0.29 / 0.38 | 30 / 20 | 87 / 31 |
| TIC262434790.01_gaia | Orbital | 1042.7 / 1119.0 | 0.12 / 0.46 | 25 / 26 | 139 / 59 |
| TIC140493525.01_gaia | Orbital | 525.6 / 524.3 | 0.20 / 0.59 | 97 / 97 | 3 / 2 |
| TIC123625970.01_gaia | AstroSpectroSB1 | 1722.9 / 1719.0 | 0.57 / 0.58 | 41 / 41 | 199 / 18 |
| TIC239309691.01_gaia | OrbitalPoorlyConstrained | 3496.6 / 3529.2 | 0.28 / 0.28 | 72 / 73 | 137 / 137 |
| TIC412063998.01_gaia | Orbital | 722.3 / 827.1 | 0.34 / 0.61 | 107 / 125 | 13 / 6 |
| TIC369218857.01_gaia | Orbital | 2039.8 / 2103.3 | 0.19 / 0.20 | 127 / 130 | 145 / 144 |
| TIC164776925.01_gaia | VIMO | 2775.2 / 2827.7 | 0.54 / 0.63 | 86 / 85 | 168 / 167 |
| TIC115046240.01_gaia | Orbital | 769.3 / 770.1 | 0.43 / 0.43 | 160 / 166 | 163 / 150 |
| TIC345482340.01_gaia | Orbital | 2005.6 / 2014.9 | 0.23 / 0.56 | 46 / 46 | 5 / 93 |
| TIC461662516.01_gaia | Orbital | 904.2 / 918.2 | 0.47 / 0.39 | 48 / 23 | 7 / 57 |
| TIC424723563.01_gaia | VIMO | 3213.3 / 2521.4 | 0.80 / 0.88 | 112 / 131 | 85 / 55 |
| TIC115105140.01_gaia | OrbitalAlternative | 3569.2 / 3737.0 | 0.69 / 0.67 | 42 / 48 | 14 / 15 |
| TIC31655792.01_gaia | OrbitalAlternative | 3077.6 / 3058.9 | 0.54 / 0.22 | 77 / 72 | 133 / 127 |
| TIC176983267.01_gaia | OrbitalPoorlyConstrained | 4259.3 / 3319.6 | 0.31 / 0.18 | 143 / 149 | 144 / 143 |
| TIC377296926.01_gaia | Orbital | 2342.8 / 2600.9 | 0.45 / 0.42 | 94 / 94 | 175 / 176 |
| TIC219176881.01_gaia | OrbitalPoorlyConstrained | 4862.7 / 5486.5 | 0.35 / 0.26 | 126 / 158 | 60 / 119 |
| TIC65348716.01_gaia | VIMO | 2819.7 / 2751.1 | 0.80 / 0.78 | 88 / 88 | 66 / 64 |
| TIC29778064.01_gaia | OrbitalPoorlyConstrained | 2190.8 / 1898.5 | 0.84 / 0.88 | 78 / 78 | 42 / 49 |
| TIC408552008.01_gaia | OrbitalAlternative | 367.9 / 366.4 | 0.29 / 0.32 | 95 / 98 | 48 / 66 |
| TIC383722507.01_gaia | Orbital | 655.8 / 655.6 | 0.30 / 0.22 | 114 / 116 | 27 / 25 |
| TIC159803421.01_gaia | AstroSpectroSB1 | 1888.8 / 1789.4 | 0.70 / 0.72 | 91 / 142 | 47 / 37 |
| TIC219900027.01_gaia | Orbital | 1976.9 / 1936.2 | 0.51 / 0.61 | 37 / 33 | 10 / 178 |
| TIC161287859.01_gaia | RVS | 3291.6 / 3123.6 | 0.12 / 0.13 | 164 / 167 | nan / 6 |
| TIC77557473.01_gaia | OrbitalAlternative | 2147.2 / 2153.3 | 0.50 / 0.47 | 28 / 11 | 134 / 1 |
| TIC377251803.01_gaia | Orbital | 1309.0 / 1309.3 | 0.23 / 0.23 | 13 / 12 | 9 / 6 |
| TIC197735761.01_gaia | Orbital | 1680.9 / 1870.5 | 0.55 / 0.65 | 108 / 100 | 53 / 72 |
| TIC356150515.01_gaia | Orbital | 2086.3 / 1965.9 | 0.35 / 0.55 | 101 / 97 | 130 / 122 |
| TIC126602778.01_gaia | RVS | 348.6 / 338.3 | 0.33 / 0.25 | 74 / 71 | nan / 118 |
| TIC410359089.01_gaia | OrbitalPoorlyConstrained | 5129.7 / 4838.4 | 0.43 / 0.42 | 124 / 125 | 149 / 149 |
| TIC211412634.01_gaia | Orbital | 2039.0 / 2050.4 | 0.46 / 0.44 | 101 / 106 | 144 / 145 |
| TIC300972613.01_gaia | AstroSpectroSB1 | 5474.7 / 6638.4 | 0.60 / 0.64 | 97 / 97 | 360 / 180 |
| TIC248410138.01_gaia | Orbital | 1325.8 / 1287.8 | 0.16 / 0.25 | 89 / 88 | 51 / 47 |
| TIC154511165.01_gaia | Orbital | 3708.6 / 2882.3 | 0.00 / 0.48 | 37 / 14 | 9 / 37 |
| TIC60479151.01_gaia | SB1 | 182.5 / 182.5 | 0.65 / 0.65 | nan / 76 | nan / 69 |
| TIC356820646.01_gaia | Orbital | 1019.8 / 1050.8 | 0.39 / 0.58 | 128 / 149 | 11 / 144 |
| TIC275537496.01_gaia | Orbital | 558.3 / 534.7 | 0.42 / 0.13 | 52 / 46 | 113 / 151 |
| TIC197886566.01_gaia | AstroSpectroSB1 | 2377.2 / 2368.4 | 0.19 / 0.19 | 104 / 104 | 24 / 24 |
| TIC258837989.01_gaia | Orbital | 384.2 / 381.6 | 0.33 / 0.41 | 117 / 109 | 82 / 82 |
| TIC83939434.01_gaia | Orbital | 1892.0 / 2135.4 | 0.35 / 0.39 | 64 / 87 | 102 / 127 |
| TIC315120782.01_gaia | VIMO | 2881.1 / 3600.7 | 0.80 / 0.84 | 144 / 140 | 175 / 12 |
| TIC277565268.01_gaia | OrbitalPoorlyConstrained | 3516.3 / 3386.6 | 0.67 / 0.65 | 104 / 103 | 79 / 81 |
| TIC247205466.01_gaia | AstroSpectroSB1 | 3609.8 / 3677.2 | 0.35 / 0.34 | 101 / 101 | 325 / 145 |
| TIC469979014.01_gaia | Orbital | 2074.9 / 2043.2 | 0.33 / 0.35 | 78 / 78 | 30 / 31 |
| TIC256640207.01_gaia | Orbital | 1197.1 / 1265.2 | 0.54 / 0.38 | 34 / 43 | 5 / 65 |
| TIC302771290.01_gaia | Orbital | 355.7 / 358.9 | 0.11 / 0.17 | 142 / 134 | 178 / 165 |
| TIC219423316.01_gaia | Orbital | 1495.4 / 1476.3 | 0.28 / 0.29 | 130 / 130 | 41 / 42 |
| TIC274509791.01_gaia | Orbital | 388.6 / 388.9 | 0.61 / 0.59 | 41 / 36 | 30 / 32 |
| TIC121048789.01_gaia | AstroSpectroSB1 | 2557.7 / 2402.8 | 0.17 / 0.20 | 97 / 97 | 133 / 133 |
| TIC308751185.01_gaia | Orbital | 2738.8 / 3261.5 | 0.51 / 0.61 | 39 / 44 | 50 / 49 |
| TIC158272742.01_gaia | Orbital | 2917.2 / 2915.5 | 0.65 / 0.70 | 133 / 132 | 71 / 86 |
| TIC426803687.01_gaia | Orbital | 1131.6 / 1129.8 | 0.83 / 0.81 | 147 / 157 | 6 / 141 |
| TIC120251815.01_gaia | Orbital | 1938.0 / 2133.7 | 0.18 / 0.17 | 93 / 92 | 84 / 85 |
| TIC388602832.01_gaia | Orbital | 2038.7 / 2104.4 | 0.83 / 0.87 | 152 / 153 | 128 / 99 |
| TIC256640561.01_gaia | OrbitalPoorlyConstrained | 5673.4 / 5613.9 | 0.55 / 0.51 | 108 / 107 | 180 / 177 |
| TIC121420805.01_gaia | Orbital | 448.4 / 452.4 | 0.08 / 0.51 | 96 / 98 | 80 / 82 |
| TIC193867475.01_gaia | AstroSpectroSB1 | 180.3 / 180.3 | 0.61 / 0.61 | 99 / 98 | 210 / 29 |
| TIC356896550.01_gaia | Orbital | 2206.5 / 2372.6 | 0.67 / 0.69 | 97 / 98 | 101 / 102 |
| TIC272539879.01_gaia | Orbital | 579.1 / 581.1 | 0.38 / 0.71 | 133 / 151 | 18 / 47 |
| TIC71298511.01_gaia | Orbital | 1002.1 / 1070.1 | 0.28 / 0.77 | 90 / 89 | 53 / 54 |
| TIC27654882.01_gaia | Orbital | 2569.9 / 2381.2 | 0.44 / 0.39 | 74 / 74 | 162 / 162 |
| TIC219222201.01_gaia | Orbital | 2584.8 / 2473.8 | 0.60 / 0.58 | 115 / 115 | 110 / 111 |
| TIC38215399.01_gaia | Orbital | 873.2 / 868.6 | 0.62 / 0.61 | 31 / 28 | 133 / 124 |
| TIC260161144.01_gaia | Orbital | 2051.3 / 2125.0 | 0.67 / 0.75 | 101 / 101 | 165 / 164 |
| TIC278296621.01_gaia | OrbitalPoorlyConstrained | 4358.9 / 3693.4 | 0.35 / 0.32 | 53 / 45 | 8 / 7 |
| TIC150361911.01_gaia | Orbital | 2437.6 / 2471.1 | 0.41 / 0.42 | 24 / 22 | 147 / 149 |
| TIC233193944.01_gaia | Orbital | 3617.2 / 4419.8 | 0.74 / 0.81 | 94 / 141 | 133 / 131 |
| TIC330234754.01_gaia | Orbital | 401.5 / 403.3 | 0.50 / 0.79 | 75 / 72 | 149 / 151 |
| TIC220318793.01_gaia | Orbital | 121.9 / 122.0 | 0.52 / 0.49 | 81 / 82 | 59 / 59 |
| TIC220569051.01_gaia | Orbital | 1828.4 / 1596.3 | 0.28 / 0.57 | 108 / 102 | 36 / 44 |
| TIC11113164.01_gaia | Orbital | 1423.0 / 1451.0 | 0.43 / 0.50 | 70 / 61 | 90 / 84 |
| TIC237069277.01_gaia | Orbital | 2270.4 / 2316.6 | 0.72 / 0.71 | 71 / 70 | 94 / 94 |
| TIC452895993.01_gaia | OrbitalPoorlyConstrained | 1802.8 / 1595.8 | 0.26 / 0.29 | 75 / 72 | 134 / 134 |
| TIC291145873.01_gaia | Orbital | 2299.2 / 2364.3 | 0.43 / 0.41 | 48 / 47 | 120 / 121 |
| TIC40244907.01_gaia | Orbital | 1363.0 / 1386.5 | 0.66 / 0.67 | 42 / 44 | 52 / 53 |
| TIC202490797.01_gaia | Orbital | 3283.1 / 2988.0 | 0.65 / 0.63 | 72 / 72 | 140 / 141 |
| TIC231010756.01_gaia | Orbital | 2488.5 / 2287.9 | 0.61 / 0.59 | 81 / 81 | 105 / 105 |
| TIC175182754.01_gaia | Orbital | 1909.0 / 2207.2 | 0.53 / 0.61 | 100 / 106 | 179 / 2 |
| TIC292013448.01_gaia | Orbital | 1576.0 / 1601.9 | 0.75 / 0.71 | 96 / 96 | 116 / 114 |
| TIC126763885.01_gaia | OrbitalAlternative | 4072.1 / 3737.7 | 0.38 / 0.45 | 71 / 72 | 156 / 156 |
| TIC350480660.01_gaia | OrbitalAlternative | 4069.0 / 3617.5 | 0.46 / 0.43 | 90 / 90 | 122 / 122 |
| TIC470208013.01_gaia | Orbital | 2127.4 / 2226.2 | 0.41 / 0.37 | 119 / 124 | 76 / 77 |
| TIC382069435.01_gaia | Orbital | 983.6 / 984.8 | 0.29 / 0.32 | 92 / 91 | 51 / 52 |
| TIC343757299.01_gaia | Orbital | 3013.3 / 2779.2 | 0.66 / 0.66 | 119 / 122 | 136 / 137 |
| TIC167795859.01_gaia | Orbital | 1361.8 / 1272.5 | 0.25 / 0.27 | 65 / 62 | 91 / 87 |
| TIC333868181.01_gaia | Orbital | 2563.9 / 2657.8 | 0.25 / 0.27 | 72 / 72 | 107 / 107 |
| TIC300560295.01_gaia | Orbital | 2071.4 / 2226.4 | 0.10 / 0.12 | 110 / 109 | 93 / 94 |

## Fit table: Keplerian model (what one data set measures)

Only a data set with the signal (Delta chi^2 >= 25 in the fit) gives quantities: astrometry a0, i, node (mod 180) and M3 if the companion is dark (a luminous one is heavier); eclipse times the light-time amplitude and the minimum M3 (sin i = 1); RVs K and the minimum M3. M3 assumes the EB mass prior's median. Delta BIC counts the data sets with the signal (their points and amplitudes). 'one group' is the largest share of a data set's Delta chi^2 from one TESS sector or one tenth of the Gaia time span.

| fit | tier | P2 (d) | e | a0 (mas) | i (°) | node mod 180 (°) | M3 dark (Msun) | light time (s) | M3 min (Msun) | K (km/s) | ΔBIC | Δχ² timing / astrometry / RV | one group | flags | ESS | converged | quality |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC32000625.01_pg | A | 757.2 [755.3, 758.9] | 0.35 [0.32, 0.38] | – | – | – | – | 356 [350, 363] | 0.78 | 15.0 [13.6, 16.4] | 8751 | 93829 / – / 180 | 0.50 |  | 1957 | True | one_group |
| TIC231810776.01_pg | T | 1401.1 [1397.6, 1404.4] | 0.16 [0.15, 0.17] | – | – | – | – | 39 [39, 40] | 0.04 | – | 5113 | 15003 / 8 / 1 | 0.28 |  | 2093 | True | clean |
| TIC167722431.01_pg | T | 1791.2 [1776.2, 1805.6] | 0.31 [0.30, 0.33] | – | – | – | – | 71 [70, 72] | 0.10 | – | 4860 | 10294 / 1 / 1 | 0.16 |  | 1824 | True | clean |
| TIC198408416.01_pg | T | 1147.3 [1145.4, 1149.4] | 0.77 [0.76, 0.78] | – | – | – | – | 81 [80, 81] | 0.12 | – | 4552 | 15672 / 1 / 1 | 0.54 | e_grid_edge | 2111 | True | one_group |
| TIC260162199.01_pg | T | 430.2 [429.8, 430.4] | 0.30 [0.28, 0.32] | – | – | – | – | 34 [33, 34] | 0.07 | – | 4467 | 8839 / – / 1 | 0.34 |  | 2026 | True | clean |
| TIC124604724.01_pg | T | 366.4 [366.2, 366.6] | 0.91 [0.90, 0.93] | – | – | – | – | 120 [117, 122] | 0.67 | – | 3574 | 14163 / 2 / – | 0.53 | e_grid_edge | 2286 | True | e_at_limit;one_group |
| TIC279481568.01_pg | T | 1338.7 [1329.1, 1345.9] | 0.84 [0.79, 0.87] | – | – | – | – | 110 [108, 111] | 0.17 | – | 3518 | 10574 / 6 / 2 | 0.56 |  | 2010 | True | one_group |
| TIC52368472.01_pg | T | 339.7 [339.6, 339.9] | 0.95 [0.93, 0.95] | – | – | – | – | 5405 [5365, 5443] | 1000.00 | – | 3420 | 48607 / 1 / 2 | 0.45 |  | 946 | True | e_at_limit |
| TIC141606986.01_pg | T | 614.5 [614.0, 615.1] | 0.82 [0.79, 0.84] | – | – | – | – | 19 [19, 19] | 0.07 | – | 2749 | 4787 / 2 / 2 | 0.37 | e_grid_edge | 2080 | True | clean |
| TIC441734144.01_pg | T | 1241.8 [1238.0, 1245.0] | 0.95 [0.94, 0.95] | – | – | – | – | 48 [48, 49] | 0.14 | – | 2649 | 4718 / 4 / 1 | 0.45 | e_grid_edge | 1934 | True | e_at_limit |
| TIC256298934.01_pg | T | 1195.3 [1190.2, 1200.4] | 0.66 [0.64, 0.68] | – | – | – | – | 49 [48, 50] | 0.10 | – | 2408 | 5817 / 1 / 4 | 0.38 |  | 1918 | True | clean |
| TIC434106760.01_pg | T | 1818.7 [1766.2, 1885.1] | 0.42 [0.35, 0.50] | – | – | – | – | 279 [264, 301] | 0.30 | – | 2398 | 96874 / 7 / 10 | 0.46 |  | 1076 | True | clean |
| TIC404854539.01_pg | T | 1792.5 [1746.9, 1941.4] | 0.43 [0.39, 0.46] | – | – | – | – | 141 [135, 157] | 0.18 | – | 2340 | 5067 / – / 0 | 0.39 |  | 594 | False | not_converged |
| TIC388179896.01_pg | T | 310.5 [310.4, 310.7] | 0.77 [0.75, 0.79] | – | – | – | – | 53 [52, 54] | 0.29 | – | 2252 | 4944 / 2 / 3 | 0.91 | e_grid_edge | 2121 | True | one_group |
| TIC367681735.01_pg | T | 492.2 [489.9, 494.3] | 0.25 [0.23, 0.27] | – | – | – | – | 344 [340, 348] | 0.93 | – | 2156 | 6183 / 1 / 2 | 0.35 |  | 2252 | True | clean |
| TIC179244391.01_pg | T | 303.1 [302.9, 303.4] | 0.74 [0.69, 0.80] | – | – | – | – | 15 [15, 16] | 0.07 | – | 2155 | 3383 / 5 / 2 | 0.37 |  | 2096 | True | clean |
| TIC389728831.01_pg | T | 309.4 [309.1, 309.8] | 0.42 [0.40, 0.45] | – | – | – | – | 82 [82, 83] | 0.26 | – | 2146 | 39378 / 2 / 20 | 0.36 |  | 2285 | True | clean |
| TIC140757590.01_pg | T | 588.8 [587.4, 590.0] | 0.14 [0.11, 0.17] | – | – | – | – | 21 [21, 22] | 0.05 | – | 2058 | 2696 / 2 / 0 | 0.15 |  | 2119 | True | clean |
| TIC167338355.01_pg | T | 1359.4 [1348.2, 1373.0] | 0.93 [0.91, 0.95] | – | – | – | – | 51 [49, 53] | 0.13 | – | 2039 | 3088 / – / 4 | 0.26 | e_grid_edge | 1740 | True | e_at_limit |
| TIC441764197.01_pg | T | 354.0 [353.4, 354.6] | 0.90 [0.87, 0.93] | – | – | – | – | 18 [17, 18] | 0.07 | – | 1944 | 3429 / 10 / – | 0.36 |  | 2146 | True | e_at_limit |
| TIC356896561.01_pg | T | 475.9 [475.1, 476.6] | 0.30 [0.28, 0.33] | – | – | – | – | 51 [51, 52] | 0.15 | – | 1927 | 8150 / – / 1 | 0.06 |  | 2137 | True | clean |
| TIC198388252.01_pg | T | 575.7 [574.6, 576.5] | 0.89 [0.85, 0.93] | – | – | – | – | 74 [73, 76] | 0.43 | – | 1893 | 3220 / 3 / 1 | 0.31 | e_grid_edge | 1635 | True | e_at_limit |
| TIC224605072.01_pg | T | 1157.8 [1148.4, 1167.4] | 0.45 [0.42, 0.49] | – | – | – | – | 110 [108, 112] | 0.21 | – | 1698 | 3588 / 3 / 3 | 0.57 |  | 2176 | True | one_group |
| TIC303833577.01_pg | T | 751.2 [745.9, 755.7] | 0.57 [0.52, 0.63] | – | – | – | – | 89 [88, 90] | 0.18 | – | 1691 | 6176 / 1 / 3 | 0.38 |  | 2087 | True | clean |
| TIC178938417.01_pg | A | 2743.9 [2739.5, 2746.1] | 0.62 [0.62, 0.62] | 26.50 [26.44, 26.56] | 53 [53, 53] | 62 [62, 63] | 0.64 [0.63, 0.64] | – | 0.45 | 5.4 [5.3, 5.6] | 1676 | 2 / 788586 / 2248 | 0.32 | beyond_gaia_baseline | 1639 | True | clean |
| TIC16617827.01_pg | T | 314.6 [314.4, 314.9] | 0.94 [0.93, 0.95] | – | – | – | – | 57 [57, 58] | 0.35 | – | 1671 | 29558 / 9 / 5 | 0.56 | e_grid_edge | 1641 | True | e_at_limit;one_group |
| TIC382266319.01_pg | T | 2562.5 [2506.8, 2599.1] | 0.36 [0.33, 0.40] | – | – | – | – | 118 [113, 123] | 0.11 | – | 1663 | 2490 / 2 / 2 | 0.35 | beyond_gaia_baseline | 1721 | True | clean |
| TIC374828411.01_pg | T | 355.8 [352.7, 359.0] | 0.93 [0.89, 0.94] | – | – | – | – | 5573 [5364, 5652] | 1000.00 | – | 1558 | 2619930 / 3 / 9 | 0.51 | alias_ambiguous | 709 | True | e_at_limit;one_group |
| TIC436660156.01_pg | T | 2787.0 [2249.1, 2940.7] | 0.92 [0.84, 0.94] | – | – | – | – | 237 [166, 293] | 0.51 | – | 1553 | 4238 / 2 / 2 | 0.25 | e_grid_edge;beyond_gaia_baseline | 513 | False | not_converged;e_at_limit |
| TIC159510983.01_pg | T | 348.9 [347.3, 350.4] | 0.49 [0.45, 0.54] | – | – | – | – | 35 [34, 36] | 0.11 | – | 1552 | 2919 / 2 / 6 | 0.58 |  | 2235 | True | one_group |
| TIC280033934.01_pg | T | 587.5 [586.6, 588.6] | 0.81 [0.74, 0.87] | – | – | – | – | 65 [61, 68] | 0.20 | – | 1543 | 2052 / 0 / 1 | 0.47 | gaia_acceleration | 2233 | True | clean |
| TIC237915523.01_pg | T | 1786.5 [1779.0, 1801.1] | 0.95 [0.94, 0.95] | – | – | – | – | 57 [55, 59] | 0.05 | – | 1541 | 3622 / 1 / 5 | 0.28 | beyond_gaia_baseline | 566 | False | not_converged;e_at_limit |
| TIC115275539.01_pg | A | 3312.1 [3227.5, 3385.1] | 0.31 [0.30, 0.32] | 6.20 [6.05, 6.34] | 61 [61, 62] | 148 [148, 148] | 1.95 [1.92, 1.98] | – | 1.79 | 12.5 [12.4, 12.5] | 1535 | 18 / 145227 / 49086 | 0.28 | beyond_gaia_baseline | 1768 | True | clean |
| TIC115275539.01_gaia | G | 3411.4 [3278.1, 3566.8] | 0.32 [0.30, 0.34] | 6.38 [6.15, 6.67] | 62 [61, 62] | 148 [148, 149] | 1.97 [1.93, 2.03] | – | 1.81 | 12.5 [12.4, 12.6] | 1535 | 18 / 145210 / 49101 | 0.28 | beyond_gaia_baseline | 774 | True | clean |
| TIC198313291.01_pg | T | 573.5 [571.8, 575.0] | 0.67 [0.65, 0.69] | – | – | – | – | 67 [65, 69] | 0.16 | – | 1492 | 3850 / 1 / 1 | 0.39 | gaia_acceleration | 1958 | True | clean |
| TIC219244444.01_pg | T | 1597.8 [1498.4, 1675.5] | 0.87 [0.59, 0.93] | – | – | – | – | 14 [12, 16] | 0.02 | – | 1461 | 3032 / 7 / – | 0.41 | e_grid_edge;gaia_acceleration | 775 | True | e_at_limit |
| TIC269697721.01_pg | T | 6.9 [6.9, 6.9] | 0.06 [0.02, 0.12] | – | – | – | – | 402 [392, 413] | 1000.00 | – | 1444 | 1688 / 1 / 6 | 0.05 |  | 1887 | True | clean |
| TIC165458777.01_pg | T | 601.6 [601.0, 602.2] | 0.57 [0.56, 0.59] | – | – | – | – | 368 [357, 378] | 0.99 | – | 1403 | 6340 / 2 / 1 | 0.74 |  | 2193 | True | one_group |
| TIC289969374.01_pg | T | 1012.7 [1005.7, 1019.7] | 0.60 [0.57, 0.64] | – | – | – | – | 77 [75, 79] | 0.11 | – | 1354 | 4685 / 1 / 5 | 0.54 |  | 1971 | True | one_group |
| TIC299156852.01_pg | T | 1269.8 [1204.4, 1370.3] | 0.53 [0.50, 0.56] | – | – | – | – | 153 [143, 171] | 0.32 | – | 1291 | 16052 / 4 / 2 | 0.47 |  | 412 | False | not_converged |
| TIC140661916.01_pg | T | 1925.0 [1894.6, 1968.5] | 0.95 [0.94, 0.95] | – | – | – | – | 108 [104, 111] | 0.19 | – | 1286 | 1641 / 2 / 24 | 0.15 | e_grid_edge | 561 | False | not_converged;e_at_limit |
| TIC158565141.01_pg | T | 636.3 [630.1, 640.7] | 0.11 [0.07, 0.20] | – | – | – | – | 155 [148, 163] | 0.32 | – | 1284 | 5156 / 7 / 3 | 0.58 |  | 1049 | True | one_group |
| TIC329246824.01_pg | T | 2848.6 [2676.0, 2913.1] | 0.15 [0.11, 0.19] | – | – | – | – | 181 [163, 201] | 0.17 | – | 1255 | 1610 / 4 / 5 | 0.11 | beyond_gaia_baseline | 1679 | True | clean |
| TIC167890109.01_pg | T | 526.5 [524.4, 528.8] | 0.16 [0.10, 0.20] | – | – | – | – | 18 [18, 19] | 0.05 | – | 1234 | 1745 / 5 / 1 | 0.50 |  | 2090 | True | one_group |
| TIC425864141.01_pg | T | 582.6 [580.6, 584.8] | 0.72 [0.68, 0.75] | – | – | – | – | 204 [192, 219] | 0.41 | – | 1210 | 2109 / 4 / – | 0.56 |  | 2130 | True | one_group |
| TIC389916225.01_pg | T | 1426.3 [1420.8, 1432.5] | 0.81 [0.79, 0.84] | – | – | – | – | 20 [20, 21] | 0.05 | – | 1199 | 1523 / 8 / 0 | 0.14 |  | 2107 | True | clean |
| TIC137687487.01_pg | T | 506.3 [500.2, 511.0] | 0.60 [0.49, 0.68] | – | – | – | – | 61 [60, 63] | 0.20 | – | 1166 | 9168 / 7 / 0 | 0.28 |  | 1627 | True | clean |
| TIC277104322.01_pg | T | 1666.0 [1632.7, 1700.7] | 0.41 [0.35, 0.44] | – | – | – | – | 305 [292, 322] | 0.37 | – | 1120 | 1344 / 4 / 1 | 0.19 |  | 1637 | True | clean |
| TIC193538686.01_pg | T | 159.0 [158.8, 159.2] | 0.42 [0.40, 0.45] | – | – | – | – | 330 [325, 335] | 3.72 | – | 1113 | 4557 / 3 / 2 | 0.63 |  | 2119 | True | one_group |
| TIC294396726.01_pg | T | 1534.5 [1493.1, 1735.2] | 0.20 [0.08, 0.41] | – | – | – | – | 60 [58, 64] | 0.08 | – | 1104 | 1794 / 20 / 3 | 0.21 |  | 614 | False | not_converged |
| TIC158389967.01_pg | T | 391.6 [389.4, 394.3] | 0.06 [0.02, 0.12] | – | – | – | – | 58 [56, 59] | 0.17 | – | 1039 | 2633 / 14 / 3 | 0.77 | gaia_acceleration | 1600 | True | one_group |
| TIC390021728.01_pg | T | 156.2 [156.2, 156.4] | 0.86 [0.82, 0.90] | – | – | – | – | 43 [41, 44] | 0.50 | – | 1034 | 1309 / 5 / 2 | 0.30 | e_grid_edge | 2132 | True | e_at_limit |
| TIC394006752.01_pg | T | 571.7 [571.3, 572.3] | 0.77 [0.74, 0.80] | – | – | – | – | 192 [184, 201] | 0.63 | – | 1031 | 2033 / 2 / 2 | 0.51 | e_grid_edge | 1990 | True | one_group |
| TIC229676244.01_pg | T | 1.0 [1.0, 1.0] | 0.06 [0.02, 0.12] | – | – | – | – | 348 [333, 360] | 1000.00 | – | 1020 | 1166 / 1 / 0 | 0.05 |  | 1093 | True | clean |
| TIC243352809.01_pg | T | 2598.6 [2361.3, 2691.9] | 0.15 [0.10, 0.26] | – | – | – | – | 125 [102, 148] | 0.14 | – | 1005 | 1767 / 2 / 1 | 0.44 | beyond_gaia_baseline | 585 | False | not_converged |
| TIC73455146.01_pg | T | 180.6 [180.4, 180.8] | 0.28 [0.24, 0.32] | – | – | – | – | 142 [138, 146] | 1.07 | – | 987 | 3530 / 4 / 3 | 0.49 |  | 1957 | True | clean |
| TIC224607716.01_pg | T | 7.4 [7.4, 7.4] | 0.06 [0.02, 0.11] | – | – | – | – | 106 [103, 109] | 31.13 | – | 977 | 1172 / 9 / 11 | 0.06 |  | 1809 | True | clean |
| TIC281498280.01_pg | T | 359.3 [358.8, 360.0] | 0.83 [0.80, 0.85] | – | – | – | – | 97 [94, 100] | 0.35 | – | 969 | 2445 / 4 / 4 | 0.36 | e_grid_edge | 2159 | True | e_at_limit |
| TIC172193428.01_pg | A | 929.0 [928.4, 929.4] | 0.40 [0.40, 0.40] | 5.33 [5.32, 5.34] | 100 [99, 100] | 166 [166, 166] | 1.38 [1.37, 1.38] | – | 1.54 | 16.0 [15.5, 16.4] | 963 | 6 / 451299 / 1341 | 0.46 |  | 2183 | True | clean |
| TIC49671442.01_pg | A | 2089.8 [2074.8, 2108.8] | 0.20 [0.20, 0.21] | 5.90 [5.87, 5.94] | 66 [66, 66] | 129 [129, 130] | 0.45 [0.45, 0.45] | – | 0.40 | 3.7 [3.6, 3.8] | 956 | – / 553626 / 770 | 0.34 | longer_than_data;beyond_gaia_baseline | 2303 | True | clean |
| TIC233904049.01_pg | T | 1128.2 [1125.9, 1134.9] | 0.94 [0.93, 0.95] | – | – | – | – | 18 [18, 20] | 0.05 | – | 951 | 1688 / 13 / 4 | 0.56 |  | 787 | True | e_at_limit;one_group |
| TIC159854359.01_pg | T | 706.3 [705.7, 707.1] | 0.94 [0.93, 0.95] | – | – | – | – | 72 [71, 73] | 0.14 | – | 939 | 2877 / 2 / 1 | 0.48 |  | 2032 | True | e_at_limit |
| TIC240706234.01_pg | T | 203.3 [203.0, 203.5] | 0.44 [0.41, 0.46] | – | – | – | – | 31 [29, 33] | 0.12 | – | 907 | 3149 / 3 / 1 | 0.55 | alias_ambiguous | 940 | True | one_group |
| TIC128721058.01_pg | A | 1315.2 [1310.6, 1318.8] | 0.33 [0.33, 0.34] | 2.54 [2.52, 2.56] | 158 [157, 159] | 110 [107, 114] | 0.51 [0.50, 0.51] | – | 0.18 | 1.8 [1.6, 2.0] | 907 | – / 63496 / 64 | 0.46 |  | 2129 | True | clean |
| TIC323442776.01_pg | T | 570.0 [568.7, 571.2] | 0.14 [0.11, 0.18] | – | – | – | – | 346 [331, 360] | 1.10 | – | 904 | 31936 / – / 2 | 0.44 |  | 2024 | True | clean |
| TIC164782264.01_pg | T | 1111.1 [1090.3, 1137.1] | 0.93 [0.90, 0.95] | – | – | – | – | 38 [36, 39] | 0.18 | – | 899 | 2312 / 2 / 8 | 0.39 | e_grid_edge | 449 | False | not_converged;e_at_limit |
| TIC415345299.01_pg | A | 908.9 [908.5, 909.2] | 0.09 [0.08, 0.09] | 5.30 [5.30, 5.31] | 53 [53, 53] | 6 [6, 6] | 0.32 [0.32, 0.32] | – | 0.28 | 5.3 [5.0, 5.6] | 892 | 7 / 928373 / 327 | 0.28 |  | 2353 | True | clean |
| TIC263078276.01_pg | T | 221.7 [219.8, 223.9] | 0.89 [0.75, 0.94] | – | – | – | – | 37 [35, 39] | 0.34 | – | 889 | 2333 / 3 / 5 | 0.40 | alias_ambiguous | 659 | True | e_at_limit |
| TIC142587827.01_pg | T | 1086.9 [1011.3, 1212.3] | 0.30 [0.11, 0.55] | – | – | – | – | 15 [13, 17] | 0.03 | – | 887 | 1689 / 4 / – | 0.61 |  | 1017 | True | one_group |
| TIC419994778.01_pg | T | 360.3 [351.9, 370.5] | 0.92 [0.86, 0.94] | – | – | – | – | 2663 [2366, 2875] | 1000.00 | – | 886 | 27586 / 5 / 7 | 0.53 | e_grid_edge;alias_ambiguous | 397 | False | not_converged;e_at_limit;one_group |
| TIC124205037.01_pg | T | 244.7 [244.4, 245.0] | 0.90 [0.86, 0.93] | – | – | – | – | 144 [139, 152] | 1.38 | – | 882 | 4649 / 4 / 5 | 0.97 | e_grid_edge | 1759 | True | e_at_limit;one_group |
| TIC48476907.01_pg | A | 776.2 [775.8, 776.6] | 0.71 [0.70, 0.72] | 2.39 [2.37, 2.42] | 167 [166, 170] | 51 [39, 64] | 0.74 [0.73, 0.74] | – | 0.12 | 2.2 [2.0, 2.6] | 876 | – / 177832 / 55 | 0.44 |  | 2080 | True | clean |
| TIC175458611.01_pg | T | 721.5 [714.7, 728.1] | 0.90 [0.32, 0.94] | – | – | – | – | 256 [215, 275] | 1.60 | – | 868 | 7261 / 8 / 3 | 0.55 |  | 664 | True | e_at_limit;one_group |
| TIC161262226.01_pg | T | 239.8 [239.7, 239.9] | 0.62 [0.60, 0.65] | – | – | – | – | 129 [125, 133] | 0.89 | – | 865 | 4223 / – / 1 | 0.49 |  | 2041 | True | clean |
| TIC316317026.01_pg | A | 1648.1 [1645.1, 1651.1] | 0.11 [0.11, 0.11] | 9.76 [9.75, 9.78] | 45 [45, 45] | 38 [38, 38] | 0.73 [0.73, 0.74] | – | 0.48 | 4.4 [4.2, 4.7] | 814 | 7 / 616864 / 328 | 0.28 |  | 2236 | True | clean |
| TIC393978805.01_pg | T | 122.0 [122.0, 122.1] | 0.27 [0.21, 0.32] | – | – | – | – | 142 [138, 145] | 1.31 | – | 813 | 3043 / – / 0 | 0.76 |  | 2397 | True | one_group |
| TIC272841995.01_pg | T | 1544.6 [1408.7, 1702.0] | 0.58 [0.50, 0.89] | – | – | – | – | 60 [54, 87] | 0.09 | – | 812 | 1966 / – / 3 | 0.45 |  | 809 | True | clean |
| TIC128790976.01_gaia | G | 9269.5 [8491.5, 10186.6] | 0.68 [0.67, 0.70] | 66.42 [62.40, 70.94] | 60 [59, 60] | 41 [41, 42] | 1.41 [1.41, 1.42] | – | 1.14 | 7.0 [6.8, 7.1] | 803 | 4 / 2353370 / 2171 | 0.31 | beyond_gaia_baseline | 596 | False | not_converged |
| TIC452406965.01_pg | T | 414.5 [408.4, 420.6] | 0.52 [0.45, 0.57] | – | – | – | – | 40 [39, 42] | 0.10 | – | 769 | 1461 / 5 / – | 0.56 | alias_ambiguous | 1448 | True | one_group |
| TIC417118871.01_pg | T | 1204.6 [1191.2, 1225.3] | 0.45 [0.21, 0.60] | – | – | – | – | 456 [398, 502] | 0.77 | – | 765 | 3230 / 5 / 1 | 0.53 |  | 1185 | True | one_group |
| TIC308451526.01_pg | T | 2847.6 [2703.6, 2944.9] | 0.94 [0.93, 0.95] | – | – | – | – | 64 [61, 68] | 0.06 | – | 754 | 1005 / 6 / 5 | 0.17 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 829 | True | e_at_limit |
| TIC166660531.01_pg | T | 96.5 [96.4, 96.5] | 0.20 [0.14, 0.25] | – | – | – | – | 38 [37, 39] | 0.29 | – | 752 | 4708 / 1 / 0 | 0.41 |  | 2113 | True | clean |
| TIC318185328.01_pg | T | 963.1 [954.1, 970.0] | 0.82 [0.77, 0.87] | – | – | – | – | 64 [61, 67] | 0.16 | – | 750 | 2372 / – / 0 | 0.44 | e_grid_edge;alias_ambiguous | 1905 | True | clean |
| TIC401626459.01_pg | T | 487.7 [485.7, 489.2] | 0.92 [0.87, 0.95] | – | – | – | – | 8623 [7997, 9425] | 1000.00 | 531.4 [268.8, 868.8] | 736 | 17603 / 4 / 36 | 0.37 | alias_ambiguous | 494 | False | not_converged;e_at_limit |
| TIC14091704.01_gaia | G | 3871.1 [3806.6, 3949.6] | 0.74 [0.73, 0.74] | 11.93 [11.82, 12.05] | 24 [23, 25] | 5 [4, 6] | 0.91 [0.90, 0.91] | – | 0.30 | 3.4 [3.2, 3.6] | 725 | 3 / 734903 / 363 | 0.48 |  | 1760 | True | clean |
| TIC453152562.01_gaia | G | 1914.5 [1872.5, 1958.1] | 0.50 [0.48, 0.51] | 3.96 [3.90, 4.03] | 134 [133, 135] | 140 [138, 141] | 0.09 [0.08, 0.09] | – | – | – | 720 | – / 18255 / – | 0.18 | nan | 2173 | True | clean |
| TIC388129029.01_pg | T | 595.4 [592.2, 599.0] | 0.94 [0.93, 0.95] | – | – | – | – | 106 [101, 112] | 0.50 | – | 718 | 813 / 5 / 1 | 0.35 | e_grid_edge;alias_ambiguous | 1221 | True | e_at_limit |
| TIC237105551.01_gaia | G | 10002.6 [8635.7, 11720.7] | 0.70 [0.67, 0.73] | 14.93 [13.42, 16.73] | 45 [44, 46] | 72 [71, 73] | 0.79 [0.79, 0.80] | – | 0.47 | 3.6 [3.3, 3.9] | 705 | – / 306762 / 157 | 0.50 | longer_than_data;beyond_gaia_baseline | 1254 | True | one_group |
| TIC243319567.01_pg | T | 1164.6 [1161.0, 1168.6] | 0.95 [0.94, 0.95] | – | – | – | – | 22 [21, 22] | 0.04 | – | 702 | 1052 / 4 / 8 | 0.68 | e_grid_edge;gaia_acceleration | 1749 | True | e_at_limit;one_group |
| TIC342782002.01_pg | A | 791.8 [790.5, 793.3] | 0.08 [0.07, 0.10] | 1.66 [1.65, 1.68] | 72 [72, 73] | 81 [81, 82] | 0.82 [0.81, 0.83] | – | 0.69 | 6.8 [6.6, 7.1] | 701 | – / 21112 / 888 | 0.38 |  | 2329 | True | clean |
| TIC401928563.01_gaia | G | 2596.8 [2592.6, 2598.9] | 0.95 [0.95, 0.95] | 1.41 [1.18, 1.67] | 88 [74, 106] | 106 [94, 115] | 0.38 [0.32, 0.44] | 50877797 [50046941, 51719882] | 1000.00 | – | 695 | 3821 / 59 / 8 | 0.84 | e_grid_edge;alias_ambiguous | 1432 | True | e_at_limit;one_group |
| TIC294273900.01_pg | T | 579.8 [575.1, 585.8] | 0.90 [0.82, 0.94] | – | – | – | – | 40 [39, 43] | 0.20 | – | 687 | 790 / 5 / 1 | 0.08 | e_grid_edge | 1213 | True | e_at_limit |
| TIC376915487.01_pg | B | 2541.7 [2499.6, 2576.8] | 0.29 [0.28, 0.30] | 8.25 [8.10, 8.38] | 165 [163, 166] | 98 [94, 104] | 0.35 [0.35, 0.36] | – | – | – | 680 | 0 / 608337 / 3 | 0.24 | beyond_gaia_baseline | 1995 | True | clean |
| TIC376915487.01_gaia | G | 2539.6 [2503.4, 2583.4] | 0.29 [0.29, 0.30] | 8.24 [8.11, 8.38] | 165 [163, 166] | 98 [93, 103] | 0.35 [0.35, 0.36] | – | – | – | 680 | 0 / 608335 / 3 | 0.24 | beyond_gaia_baseline | 1936 | True | clean |
| TIC281341249.01_pg | A | 944.6 [942.9, 946.9] | 0.85 [0.83, 0.87] | 2.48 [2.40, 2.61] | 92 [92, 93] | 154 [153, 155] | 2.67 [2.56, 2.84] | – | 2.22 | 23.2 [21.9, 24.8] | 673 | 5 / 11324 / 443 | 0.65 | e_grid_edge | 2096 | True | e_at_limit;one_group |
| TIC55339898.01_pg | A | 869.3 [868.9, 869.6] | 0.33 [0.33, 0.34] | 7.30 [7.28, 7.31] | 89 [89, 89] | 108 [108, 108] | 1.05 [1.04, 1.05] | – | 1.22 | 13.5 [13.4, 13.7] | 673 | 15 / 362129 / 8974 | 0.30 |  | 2009 | True | clean |
| TIC468343249.01_pg | T | 565.4 [564.1, 567.2] | 0.94 [0.92, 0.95] | – | – | – | – | 62 [59, 64] | 0.17 | – | 671 | 1186 / – / 6 | 0.35 | e_grid_edge | 1439 | True | e_at_limit |
| TIC77209028.01_pg | T | 202.9 [202.6, 203.3] | 0.91 [0.82, 0.94] | – | – | – | – | 3545 [3170, 3820] | 1000.00 | – | 670 | 6363 / – / 1 | 0.24 | alias_ambiguous | 723 | True | e_at_limit |
| TIC468293391.01_pg | T | 74.7 [74.7, 74.7] | 0.84 [0.70, 0.92] | – | – | – | – | 20 [18, 21] | 0.19 | – | 664 | 1105 / 5 / 4 | 0.51 |  | 1764 | True | one_group |
| TIC193770329.01_pg | T | 340.6 [339.2, 342.3] | 0.92 [0.82, 0.94] | – | – | – | – | 256 [227, 284] | 1.58 | – | 656 | 961 / 2 / 2 | 0.22 | e_grid_edge;alias_ambiguous | 533 | False | not_converged;e_at_limit |
| TIC26568753.01_gaia | G | 6294.6 [5418.0, 7381.6] | 0.76 [0.73, 0.79] | 5.36 [4.84, 5.95] | 45 [44, 46] | 159 [157, 161] | 1.17 [1.15, 1.20] | – | 1.26 | 11.4 [9.1, 13.4] | 649 | 0 / 54281 / 32 | 0.30 | beyond_gaia_baseline | 1010 | True | clean |
| TIC167694820.01_pg | T | 204.4 [204.3, 204.6] | 0.89 [0.81, 0.94] | – | – | – | – | 26 [25, 27] | 0.20 | – | 646 | 900 / 7 / 7 | 0.31 |  | 1139 | True | e_at_limit |
| TIC237105551.01_pg | A | 3867.6 [3818.4, 3892.7] | 0.45 [0.44, 0.45] | 7.37 [7.29, 7.42] | 51 [51, 52] | 76 [76, 77] | 0.73 [0.72, 0.73] | – | 0.38 | 3.2 [3.0, 3.5] | 645 | – / 146127 / 158 | 0.50 | longer_than_data;beyond_gaia_baseline | 1829 | True | clean |
| TIC219780464.01_pg | T | 1477.5 [1246.9, 1600.2] | 0.52 [0.43, 0.71] | – | – | – | – | 439 [366, 558] | 0.64 | – | 644 | 1147 / – / 4 | 0.12 |  | 333 | False | not_converged |
| TIC261105201.01_pg | T | 3117.0 [2877.4, 3218.0] | 0.08 [0.03, 0.15] | – | – | – | – | 231 [203, 258] | 0.20 | – | 643 | 1050 / 2 / 1 | 0.34 | beyond_gaia_baseline | 1562 | True | clean |
| TIC67686556.01_pg | T | 124.4 [122.5, 126.3] | 0.93 [0.88, 0.94] | – | – | – | – | 500 [467, 703] | 50.76 | – | 641 | 12415 / 2 / 3 | 0.51 | e_grid_edge;alias_ambiguous | 385 | False | not_converged;e_at_limit;one_group |
| TIC419635446.01_pg | T | 137.9 [137.8, 138.0] | 0.94 [0.93, 0.95] | – | – | – | – | 111 [108, 114] | 3.43 | – | 636 | 1358 / 4 / 6 | 0.84 | e_grid_edge | 1271 | True | e_at_limit;one_group |
| TIC199661915.01_pg | A | 1349.0 [1346.4, 1351.7] | 0.63 [0.63, 0.64] | 39.33 [39.16, 39.48] | 107 [107, 107] | 73 [72, 73] | 0.97 [0.97, 0.97] | – | 0.94 | 10.6 [10.5, 10.8] | 635 | 0 / 508240 / 5911 | 0.61 |  | 2300 | True | one_group |
| TIC143848624.01_pg | A | 1226.1 [1225.5, 1226.8] | 0.40 [0.40, 0.41] | 4.24 [4.23, 4.26] | 149 [148, 149] | 7 [7, 8] | 0.74 [0.74, 0.75] | – | 0.32 | 3.4 [2.8, 4.1] | 632 | 1 / 274460 / 34 | 0.56 |  | 2435 | True | one_group |
| TIC421110675.01_pg | T | 163.2 [163.1, 163.3] | 0.95 [0.95, 0.95] | – | – | – | – | 60 [58, 62] | 1.24 | 995.1 [705.4, 1236.7] | 628 | 1636 / 5 / 44 | 0.76 | e_grid_edge;alias_ambiguous | 891 | True | e_at_limit;one_group |
| TIC24704862.01_pg | A | 1090.7 [1088.6, 1092.5] | 0.10 [0.09, 0.11] | 5.47 [5.44, 5.50] | 90 [90, 90] | 9 [9, 9] | 0.36 [0.36, 0.36] | – | 0.50 | 5.8 [5.6, 6.0] | 624 | – / 47506 / 1097 | 0.28 |  | 2072 | True | clean |
| TIC312160410.01_pg | T | 156.9 [156.3, 157.6] | 0.24 [0.16, 0.35] | – | – | – | – | 88 [84, 93] | 0.39 | – | 622 | 1211 / 11 / 1 | 0.40 |  | 1986 | True | clean |
| TIC387463207.01_pg | T | 61.9 [61.9, 62.0] | 0.80 [0.74, 0.89] | – | – | – | – | 34 [32, 35] | 0.44 | – | 621 | 1675 / 1 / 7 | 0.57 | e_grid_edge | 1529 | True | one_group |
| TIC420448703.01_pg | B | 1528.6 [1525.9, 1531.3] | 0.53 [0.52, 0.53] | 2.63 [2.61, 2.65] | 135 [135, 136] | 10 [9, 11] | 0.09 [0.09, 0.09] | – | – | – | 613 | – / 46163 / 1 | 0.19 |  | 2043 | True | clean |
| TIC207085748.01_pg | T | 359.9 [359.4, 360.6] | 0.89 [0.76, 0.94] | – | – | – | – | 614 [516, 723] | 4.17 | – | 609 | 1477 / 21 / 17 | 0.79 |  | 614 | False | not_converged;e_at_limit;one_group |
| TIC286031430.01_pg | A | 121.1 [121.1, 121.1] | 0.02 [0.01, 0.02] | 2.95 [2.91, 2.98] | 83 [82, 83] | 10 [9, 11] | 1.38 [1.36, 1.40] | – | 1.40 | 31.0 [31.0, 31.0] | 608 | 1 / 7534 / 683751 | 0.23 |  | 2174 | True | clean |
| TIC357719182.01_gaia | G | 4980.8 [4453.4, 5284.8] | 0.27 [0.22, 0.29] | 10.27 [8.90, 11.07] | 140 [139, 142] | 148 [146, 150] | 0.83 [0.78, 0.87] | – | – | – | 607 | 0 / 157598 / 1 | 0.26 | gaia_scan_alias | 1003 | True | clean |
| TIC39011225.01_gaia | G | 2322.7 [2297.2, 2347.2] | 0.39 [0.38, 0.40] | 11.83 [11.72, 11.92] | 68 [67, 68] | 46 [46, 47] | 1.89 [1.87, 1.90] | – | – | – | 607 | 2 / 346932 / 20 | 0.28 | beyond_gaia_baseline | 2105 | True | clean |
| TIC39011225.01_pg | B | 2320.7 [2296.8, 2347.5] | 0.39 [0.38, 0.40] | 11.82 [11.72, 11.92] | 68 [67, 68] | 47 [46, 47] | 1.89 [1.87, 1.90] | – | – | – | 607 | 2 / 346930 / 20 | 0.28 | beyond_gaia_baseline | 2338 | True | clean |
| TIC310169616.01_pg | T | 138.7 [138.6, 138.9] | 0.22 [0.17, 0.27] | – | – | – | – | 39 [38, 40] | 0.25 | – | 606 | 2033 / 1 / 4 | 0.54 |  | 1944 | True | one_group |
| TIC159636127.01_pg | A | 292.1 [292.0, 292.2] | 0.24 [0.22, 0.25] | 2.24 [2.23, 2.26] | 101 [101, 101] | 143 [143, 144] | 0.49 [0.49, 0.50] | – | 0.47 | 8.0 [7.9, 8.2] | 606 | 4 / 31083 / 6221 | 0.37 |  | 2025 | True | clean |
| TIC128790976.01_pg | A | 3264.3 [3236.8, 3278.0] | 0.36 [0.35, 0.37] | 31.53 [31.32, 31.68] | 66 [65, 67] | 41 [41, 42] | 1.31 [1.30, 1.33] | – | 0.80 | 5.8 [5.6, 5.9] | 604 | 4 / 112559 / 1934 | 0.31 | beyond_gaia_baseline | 1592 | True | clean |
| TIC158218818.01_pg | T | 918.4 [897.9, 938.3] | 0.94 [0.93, 0.95] | – | – | – | – | 38 [37, 39] | 0.08 | – | 600 | 1097 / 1 / 2 | 0.49 | e_grid_edge | 479 | False | not_converged;e_at_limit |
| TIC27112021.01_pg | B | 3889.5 [3873.0, 3897.4] | 0.95 [0.94, 0.95] | – | – | – | – | 92310790 [90904587, 93728115] | 1000.00 | 53.7 [41.2, 77.7] | 600 | 6106 / – / 31 | 0.64 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 1419 | True | e_at_limit;one_group |
| TIC426541180.01_gaia | G | 365.6 [365.4, 365.8] | 0.30 [0.29, 0.31] | 1.56 [1.51, 1.60] | 94 [93, 95] | 75 [73, 77] | 0.63 [0.60, 0.67] | – | 0.61 | 10.6 [10.1, 11.1] | 595 | 3 / 33893 / 517 | 0.39 | gaia_scan_alias | 2223 | True | clean |
| TIC252294709.01_pg | A | 3144.0 [3058.8, 3183.1] | 0.31 [0.30, 0.32] | 10.61 [10.40, 10.74] | 85 [85, 85] | 143 [143, 143] | 1.29 [1.28, 1.29] | – | 1.37 | 8.3 [6.9, 9.7] | 595 | 12 / 371493 / 34 | 0.32 | beyond_gaia_baseline | 1655 | True | clean |
| TIC252294709.01_gaia | G | 3739.6 [3412.1, 4143.2] | 0.38 [0.35, 0.42] | 12.20 [11.34, 13.24] | 85 [84, 85] | 143 [143, 143] | 1.33 [1.30, 1.35] | – | 1.49 | 8.6 [7.2, 10.1] | 595 | 12 / 368740 / 34 | 0.32 | beyond_gaia_baseline | 1140 | True | clean |
| TIC230478637.01_pg | T | 574.1 [572.3, 576.4] | 0.88 [0.84, 0.92] | – | – | – | – | 39 [38, 40] | 0.23 | – | 592 | 3625 / 2 / 1 | 0.21 | e_grid_edge | 1755 | True | e_at_limit |
| TIC453784977.01_pg | T | 242.0 [241.4, 242.6] | 0.43 [0.36, 0.51] | – | – | – | – | 169 [150, 188] | 1.00 | – | 591 | 2214 / 9 / 0 | 0.91 | alias_ambiguous | 2116 | True | one_group |
| TIC231809798.01_pg | T | 1428.8 [1405.8, 1455.4] | 0.90 [0.80, 0.94] | – | – | – | – | 27 [25, 29] | 0.02 | – | 590 | 906 / 3 / 1 | 0.13 | e_grid_edge | 1011 | True | e_at_limit |
| TIC274676647.01_pg | T | 62.2 [62.2, 62.2] | 0.94 [0.91, 0.95] | – | – | – | – | 17 [17, 18] | 0.33 | – | 589 | 1306 / 1 / 4 | 0.50 | alias_ambiguous | 1702 | True | e_at_limit |
| TIC193553960.01_pg | T | 71.3 [71.2, 71.4] | 0.45 [0.40, 0.50] | – | – | – | – | 30 [29, 30] | 0.33 | – | 581 | 2004 / 0 / 5 | 0.55 | gaia_acceleration;alias_ambiguous | 2055 | True | one_group |
| TIC138543573.01_pg | T | 845.9 [836.3, 855.7] | 0.92 [0.87, 0.95] | – | – | – | – | 779 [684, 866] | 6.45 | – | 577 | 2375 / 6 / 1 | 0.57 |  | 1373 | True | e_at_limit;one_group |
| TIC26568753.01_pg | A | 2595.7 [2576.2, 2604.7] | 0.46 [0.45, 0.48] | 2.97 [2.94, 3.00] | 51 [50, 51] | 172 [171, 173] | 1.19 [1.17, 1.22] | – | 1.11 | 10.2 [8.1, 11.9] | 577 | 0 / 27665 / 29 | 0.32 | beyond_gaia_baseline | 1506 | True | clean |
| TIC160492551.01_pg | T | 162.2 [162.0, 162.4] | 0.92 [0.88, 0.94] | – | – | – | – | 231 [222, 241] | 6.42 | – | 574 | 904 / 3 / 5 | 0.26 | e_grid_edge | 1572 | True | e_at_limit |
| TIC240911922.01_gaia | G | 2389.7 [2236.0, 2644.4] | 0.49 [0.46, 0.51] | 7.30 [6.25, 8.86] | 60 [59, 62] | 72 [68, 75] | 1.06 [0.92, 1.29] | – | 1.14 | 9.6 [8.9, 10.6] | 572 | – / 36083 / 635 | 0.45 |  | 1955 | True | clean |
| TIC114500611.01_gaia | G | 3361.8 [3351.3, 3367.0] | 0.95 [0.94, 0.95] | 4.28 [3.86, 4.73] | 107 [101, 116] | 164 [158, 169] | 1.31 [1.14, 1.53] | 66805330 [65534615, 68025144] | 1000.00 | – | 572 | 5167 / 238 / 1 | 0.89 | alias_ambiguous | 1154 | True | e_at_limit;one_group |
| TIC43398254.01_pg | T | 67.3 [67.3, 67.3] | 0.59 [0.56, 0.62] | – | – | – | – | 50 [48, 53] | 0.68 | – | 571 | 3070 / 9 / 2 | 0.84 |  | 2101 | True | one_group |
| TIC387513384.01_pg | T | 391.7 [389.4, 394.3] | 0.32 [0.24, 0.40] | – | – | – | – | 121 [108, 136] | 0.38 | – | 567 | 1166 / 4 / 2 | 0.69 |  | 1817 | True | one_group |
| TIC36883123.01_gaia | G | 2831.1 [2808.0, 2847.4] | 0.35 [0.35, 0.35] | 7.49 [7.15, 7.74] | 39 [34, 44] | 63 [52, 71] | 0.72 [0.68, 0.75] | 82846438 [80119667, 85361690] | 1000.00 | 4.1 [3.8, 4.4] | 562 | 3027 / 840 / 179 | 1.00 | e_grid_edge | 326 | False | not_converged;one_group |
| TIC410654298.01_pg | A | 169.5 [169.5, 169.5] | 0.40 [0.39, 0.40] | 4.59 [4.57, 4.60] | 150 [149, 150] | 122 [121, 123] | 0.45 [0.45, 0.45] | – | 0.20 | 6.0 [5.9, 6.0] | 558 | – / 180179 / 9531 | 0.19 |  | 2224 | True | clean |
| TIC359677968.01_pg | T | 1271.3 [1261.6, 1284.6] | 0.92 [0.75, 0.94] | – | – | – | – | 46 [41, 48] | 0.07 | – | 556 | 734 / 1 / 3 | 0.23 |  | 1154 | True | e_at_limit |
| TIC317507345.01_pg | A | 2577.0 [2500.2, 2661.6] | 0.70 [0.69, 0.71] | 3.50 [3.42, 3.59] | 91 [90, 91] | 5 [5, 5] | 0.55 [0.54, 0.55] | – | 0.56 | 5.4 [5.2, 5.7] | 554 | 4 / 52212 / 630 | 0.33 | beyond_gaia_baseline | 1749 | True | clean |
| TIC317507345.01_gaia | G | 2591.2 [2510.9, 2663.5] | 0.70 [0.69, 0.71] | 3.51 [3.43, 3.61] | 91 [90, 91] | 5 [5, 5] | 0.55 [0.54, 0.55] | – | 0.56 | 5.4 [5.2, 5.6] | 554 | 4 / 52207 / 630 | 0.33 | beyond_gaia_baseline | 2180 | True | clean |
| TIC219865181.01_pg | B | 1411.4 [1407.5, 1415.1] | 0.70 [0.69, 0.70] | 2.55 [2.53, 2.57] | 149 [149, 150] | 73 [71, 75] | 0.34 [0.34, 0.34] | – | – | – | 552 | – / 163282 / 9 | 0.27 |  | 2435 | True | clean |
| TIC59739922.01_pg | A | 353.4 [353.3, 353.6] | 0.30 [0.30, 0.30] | 3.44 [3.32, 3.57] | 89 [87, 91] | 11 [3, 17] | 1.20 [1.16, 1.26] | – | 1.12 | 17.3 [17.3, 17.4] | 545 | 5 / 6579 / 209478 | 0.48 |  | 2056 | True | clean |
| TIC44631957.01_pg | A | 722.4 [722.2, 722.7] | 0.06 [0.05, 0.06] | 3.94 [3.93, 3.94] | 8 [7, 9] | 176 [168, 4] | 0.46 [0.46, 0.46] | – | 0.05 | 0.8 [0.7, 1.0] | 537 | – / 683158 / 27 | 0.53 |  | 2250 | True | one_group |
| TIC198037741.01_gaia | G | 562.9 [561.1, 565.0] | 0.62 [0.49, 0.73] | 2.87 [2.45, 3.58] | 59 [53, 63] | 8 [5, 11] | 1.14 [0.93, 1.51] | 95 [89, 100] | 0.30 | – | 537 | 674 / 1764 / 21 | 0.44 |  | 2020 | True | clean |
| TIC173710176.01_pg | A | 48.3 [48.3, 48.3] | 0.46 [0.44, 0.47] | 0.50 [0.48, 0.52] | 109 [107, 110] | 155 [154, 157] | 1.26 [1.20, 1.32] | – | 1.12 | 20.7 [20.2, 21.2] | 537 | 5 / 845 / 3836 | 0.28 |  | 2140 | True | clean |
| TIC436103335.01_pg | A | 1923.3 [1889.7, 1959.7] | 0.21 [0.20, 0.21] | 5.67 [5.56, 5.76] | 57 [56, 58] | 98 [97, 99] | 3.95 [3.80, 4.11] | – | 3.69 | 16.3 [16.2, 16.5] | 537 | – / 22035 / 25269 | 0.20 | longer_than_data;beyond_gaia_baseline | 2020 | True | clean |
| TIC374447935.01_gaia | G | 4791.8 [4527.4, 5223.9] | 0.58 [0.57, 0.60] | 15.87 [15.07, 17.16] | 71 [71, 71] | 134 [134, 135] | 0.83 [0.81, 0.85] | – | 0.83 | 6.7 [6.5, 6.8] | 532 | – / 80576 / 2784 | 0.39 | longer_than_data;beyond_gaia_baseline | 1644 | True | clean |
| TIC275367529.01_pg | A | 103.9 [103.8, 103.9] | 0.61 [0.59, 0.63] | 1.03 [1.01, 1.05] | 113 [112, 114] | 128 [127, 128] | 0.46 [0.46, 0.47] | – | 0.42 | 15.5 [15.0, 16.1] | 529 | 1 / 13765 / 2665 | 0.28 |  | 2013 | True | clean |
| TIC374447935.01_pg | A | 3840.3 [3745.8, 3885.5] | 0.53 [0.52, 0.54] | 12.99 [12.69, 13.18] | 71 [70, 71] | 135 [135, 136] | 0.77 [0.76, 0.78] | – | 0.77 | 6.5 [6.4, 6.7] | 529 | – / 78361 / 2608 | 0.39 | longer_than_data;beyond_gaia_baseline | 1688 | True | clean |
| TIC157175641.01_pg | T | 268.7 [268.4, 269.0] | 0.93 [0.90, 0.94] | – | – | – | – | 79 [76, 82] | 0.50 | – | 529 | 1107 / 2 / 5 | 0.44 | alias_ambiguous | 1501 | True | e_at_limit |
| TIC376339249.01_gaia | G | 4345.1 [4006.0, 4501.6] | 0.58 [0.55, 0.60] | 16.60 [13.87, 18.75] | 94 [93, 94] | 35 [35, 36] | 0.56 [0.48, 0.64] | – | 0.49 | 4.6 [4.2, 4.9] | 527 | – / 45515 / 400 | 0.41 | longer_than_data;beyond_gaia_baseline | 1676 | True | clean |
| TIC376339249.01_pg | A | 3746.5 [3583.3, 3859.9] | 0.55 [0.53, 0.56] | 12.19 [11.01, 13.29] | 94 [94, 94] | 35 [34, 35] | 0.44 [0.40, 0.48] | – | 0.44 | 4.2 [3.9, 4.5] | 526 | – / 45687 / 360 | 0.40 | longer_than_data;beyond_gaia_baseline | 1514 | True | clean |
| TIC271799672.01_pg | T | 1102.8 [1097.3, 1109.8] | 0.95 [0.94, 0.95] | – | – | – | – | 53 [51, 57] | 0.17 | – | 524 | 606 / 2 / 15 | 0.29 | e_grid_edge | 1187 | True | e_at_limit |
| TIC402918064.01_pg | A | 746.7 [745.6, 748.1] | 0.18 [0.17, 0.19] | 2.14 [2.12, 2.15] | 135 [135, 136] | 118 [116, 119] | 0.32 [0.31, 0.32] | – | 0.22 | 3.5 [3.3, 3.8] | 522 | 0 / 26942 / 281 | 0.23 |  | 2301 | True | clean |
| TIC468162834.01_pg | B | 1457.4 [1455.4, 1459.4] | 0.46 [0.45, 0.47] | 8.78 [8.74, 8.81] | 108 [108, 108] | 55 [54, 55] | 0.13 [0.13, 0.13] | – | – | – | 522 | 3 / 118693 / – | 0.19 |  | 2248 | True | clean |
| TIC99254945.01_pg | A | 3332.6 [3120.4, 3467.5] | 0.26 [0.23, 0.28] | 7.38 [7.01, 7.68] | 86 [86, 87] | 170 [169, 170] | 0.27 [0.27, 0.28] | – | 0.28 | 3.1 [2.5, 3.5] | 519 | – / 118437 / 38 | 0.24 | longer_than_data;beyond_gaia_baseline | 1772 | True | clean |
| TIC437230910.01_pg | A | 294.1 [293.8, 294.4] | 0.38 [0.35, 0.40] | 1.29 [1.27, 1.30] | 100 [99, 100] | 100 [100, 101] | 0.22 [0.21, 0.22] | – | 0.55 | 11.3 [10.5, 12.1] | 507 | – / 11292 / 227 | 0.63 |  | 2131 | True | one_group |
| TIC178857934.01_pg | B | 940.9 [939.8, 941.9] | 0.84 [0.80, 0.90] | 2.49 [2.38, 2.71] | 96 [96, 97] | 44 [43, 45] | 0.58 [0.55, 0.63] | – | – | – | 503 | 3 / 42118 / 0 | 0.25 |  | 1659 | True | clean |
| TIC32551761.01_pg | B | 996.3 [995.0, 997.9] | 0.15 [0.15, 0.16] | 3.24 [3.23, 3.25] | 49 [48, 50] | 143 [143, 144] | 0.66 [0.65, 0.66] | – | – | – | 501 | – / 102944 / 3 | 0.28 |  | 2131 | True | clean |
| TIC243352373.01_pg | T | 367.4 [366.5, 368.4] | 0.94 [0.92, 0.95] | – | – | – | – | 40 [38, 42] | 0.23 | – | 499 | 633 / 11 / 3 | 0.47 | e_grid_edge | 1443 | True | e_at_limit |
| TIC355635441.01_pg | T | 251.0 [250.7, 251.3] | 0.91 [0.88, 0.94] | – | – | – | – | 126 [121, 131] | 0.66 | – | 498 | 1009 / – / 9 | 0.62 | e_grid_edge | 1635 | True | e_at_limit;one_group |
| TIC232634196.01_pg | T | 571.9 [566.8, 576.8] | 0.36 [0.29, 0.44] | – | – | – | – | 131 [125, 138] | 0.39 | – | 498 | 641 / 3 / 1 | 0.19 |  | 2108 | True | clean |
| TIC418532689.01_pg | T | 784.8 [779.6, 791.9] | 0.89 [0.82, 0.93] | – | – | – | – | 209 [173, 315] | 0.49 | – | 495 | 686 / 16 / – | 0.40 | e_grid_edge;alias_ambiguous | 1495 | True | e_at_limit |
| TIC193728983.01_pg | T | 93.6 [93.5, 93.7] | 0.68 [0.64, 0.73] | – | – | – | – | 17 [16, 18] | 0.19 | – | 488 | 948 / 10 / 1 | 0.56 |  | 2068 | True | one_group |
| TIC302457456.01_gaia | G | 9050.3 [8832.2, 9136.8] | 0.94 [0.93, 0.95] | 1664.31 [1136.18, 2270.63] | 92 [92, 93] | 45 [37, 55] | 1000.00 [1000.00, 1000.00] | 186483541 [181609052, 189168022] | 1000.00 | – | 483 | 5847846 / 659 / 2 | 1.00 | beyond_gaia_baseline | 364 | False | not_converged;e_at_limit;one_group |
| TIC345170707.01_gaia | G | 1703.0 [1698.4, 1707.5] | 0.67 [0.65, 0.68] | 1.03 [1.02, 1.04] | 86 [85, 86] | 62 [62, 63] | 0.23 [0.22, 0.23] | – | – | – | 482 | 2 / 37028 / 5 | 0.31 | gaia_scan_alias;e_grid_edge | 2157 | True | clean |
| TIC349762699.01_pg | B | 990.3 [989.0, 991.7] | 0.07 [0.06, 0.08] | 1.44 [1.43, 1.45] | 63 [63, 63] | 179 [179, 179] | 0.82 [0.82, 0.83] | – | – | – | 478 | 1 / 52463 / 3 | 0.17 |  | 2155 | True | clean |
| TIC661540044.01_pg | A | 459.9 [459.6, 460.2] | 0.24 [0.23, 0.24] | 7.21 [7.18, 7.25] | 48 [48, 49] | 1 [0, 2] | 1.42 [1.40, 1.43] | – | 1.42 | 17.7 [17.5, 17.9] | 472 | – / 82916 / 11007 | 0.33 |  | 2224 | True | clean |
| TIC417728778.01_pg | A | 808.0 [806.6, 809.5] | 0.34 [0.32, 0.36] | 0.95 [0.94, 0.96] | 33 [31, 34] | 85 [81, 89] | 0.99 [0.98, 1.00] | – | – | – | 470 | 17 / 9450 / 0 | 0.19 |  | 1909 | True | clean |
| TIC159983399.01_pg | T | 112.9 [112.8, 112.9] | 0.63 [0.57, 0.70] | – | – | – | – | 59 [57, 62] | 0.48 | – | 462 | 1167 / 4 / 0 | 0.75 | alias_ambiguous | 2157 | True | one_group |
| TIC354535363.01_pg | B | 381.4 [381.1, 381.7] | 0.34 [0.33, 0.36] | 1.98 [1.96, 2.00] | 136 [135, 137] | 123 [121, 124] | 0.73 [0.72, 0.74] | – | – | – | 457 | 4 / 32703 / 15 | 0.18 |  | 1968 | True | clean |
| TIC98337456.01_gaia | G | 375.9 [375.0, 376.8] | 0.38 [0.33, 0.41] | 2.17 [2.14, 2.22] | 89 [88, 90] | 40 [37, 44] | 0.40 [0.39, 0.41] | – | 0.34 | 7.1 [6.6, 7.5] | 455 | – / 8647 / 225 | 0.28 | gaia_scan_alias | 2090 | True | clean |
| TIC156091346.01_pg | A | 257.3 [257.2, 257.4] | 0.55 [0.55, 0.56] | 0.43 [0.42, 0.44] | 93 [91, 95] | 110 [108, 111] | 1.02 [0.98, 1.06] | – | 1.04 | 25.7 [25.6, 25.9] | 452 | 1 / 1935 / 41354 | 0.23 |  | 2139 | True | clean |
| TIC44797681.01_pg | B | 853.7 [851.9, 855.4] | 0.18 [0.16, 0.20] | 1.07 [1.06, 1.08] | 110 [109, 111] | 31 [30, 31] | 0.68 [0.67, 0.69] | – | – | – | 449 | 3 / 17491 / 1 | 0.21 |  | 2248 | True | clean |
| TIC382512330.01_pg | T | 586.8 [578.5, 593.3] | 0.92 [0.86, 0.94] | – | – | – | – | 199 [186, 211] | 1.50 | – | 449 | 571 / 4 / 0 | 0.14 | e_grid_edge;gaia_acceleration | 715 | True | e_at_limit |
| TIC293081694.01_pg | T | 352.8 [351.1, 353.9] | 0.93 [0.90, 0.94] | – | – | – | – | 10516 [9615, 11482] | 1000.00 | – | 447 | 1570 / 10 / 4 | 0.28 | alias_ambiguous | 1704 | True | e_at_limit |
| TIC18534775.01_pg | T | 194.9 [193.2, 196.5] | 0.24 [0.15, 0.40] | – | – | – | – | 47 [40, 52] | 0.22 | – | 446 | 978 / – / 5 | 0.80 | alias_ambiguous | 560 | False | not_converged;one_group |
| TIC139419658.01_pg | A | 1441.6 [1422.3, 1462.7] | 0.81 [0.78, 0.83] | 1.89 [1.79, 2.03] | 54 [52, 56] | 113 [111, 115] | 0.69 [0.64, 0.75] | – | 2.32 | 28.4 [26.3, 31.1] | 446 | 4 / 12173 / 12038 | 0.33 |  | 1809 | True | clean |
| TIC139419658.01_gaia | G | 1442.3 [1424.7, 1465.4] | 0.81 [0.78, 0.84] | 1.91 [1.79, 2.07] | 54 [52, 57] | 113 [111, 115] | 0.70 [0.65, 0.76] | – | 2.31 | 28.5 [26.5, 31.7] | 446 | 4 / 12173 / 12035 | 0.33 |  | 2181 | True | clean |
| TIC95778110.01_pg | A | 982.7 [981.1, 984.3] | 0.73 [0.70, 0.76] | 3.34 [3.26, 3.40] | 103 [102, 104] | 8 [8, 9] | 0.35 [0.34, 0.36] | – | 0.47 | 9.1 [8.3, 10.5] | 445 | 3 / 15190 / 573 | 0.30 |  | 2328 | True | clean |
| TIC284925600.01_pg | T | 7.5 [7.5, 7.5] | 0.04 [0.01, 0.10] | – | – | – | – | 219 [214, 225] | 204.91 | – | 438 | 1674 / 2 / 2 | 0.23 |  | 1909 | True | clean |
| TIC288391801.01_pg | T | 421.1 [420.1, 421.7] | 0.94 [0.93, 0.95] | – | – | – | – | 21 [20, 22] | 0.09 | – | 435 | 529 / 2 / 1 | 0.43 | e_grid_edge;gaia_acceleration | 1498 | True | e_at_limit |
| TIC337370789.01_pg | A | 259.7 [259.5, 259.9] | 0.19 [0.17, 0.20] | 0.79 [0.78, 0.80] | 147 [146, 148] | 105 [102, 108] | 0.51 [0.51, 0.52] | – | 0.30 | 5.9 [5.1, 6.5] | 434 | 1 / 19189 / 91 | 0.37 |  | 2088 | True | clean |
| TIC30382918.01_pg | T | 636.9 [634.0, 639.6] | 0.93 [0.86, 0.94] | – | – | – | – | 445 [363, 548] | 1.48 | – | 432 | 854 / 22 / 2 | 0.41 | e_grid_edge | 591 | False | not_converged;e_at_limit |
| TIC268299560.01_gaia | G | 8037.7 [6956.7, 8713.1] | 0.54 [0.49, 0.56] | 2.79 [2.47, 3.02] | 42 [39, 45] | 128 [124, 132] | 0.81 [0.78, 0.85] | – | – | – | 431 | 1 / 19879 / 3 | 0.24 | beyond_gaia_baseline | 1536 | True | clean |
| TIC454058066.01_pg | A | 967.6 [965.4, 970.0] | 0.23 [0.22, 0.25] | 1.53 [1.51, 1.55] | 44 [42, 45] | 6 [5, 8] | 1.95 [1.90, 1.99] | – | – | – | 431 | 1 / 19821 / 17 | 0.26 |  | 2249 | True | clean |
| TIC116484192.01_pg | T | 329.6 [326.7, 332.5] | 0.44 [0.41, 0.48] | – | – | – | – | 102 [93, 112] | 0.36 | – | 431 | 877 / 2 / 4 | 0.51 |  | 559 | False | not_converged;one_group |
| TIC268299560.01_pg | B | 3381.2 [3169.1, 3476.4] | 0.22 [0.18, 0.24] | 1.33 [1.26, 1.38] | 50 [47, 51] | 137 [135, 139] | 0.67 [0.66, 0.69] | – | – | – | 431 | 1 / 19675 / 3 | 0.24 | beyond_gaia_baseline | 1842 | True | clean |
| TIC395459736.01_pg | B | 518.8 [518.1, 519.4] | 0.86 [0.82, 0.92] | 2.51 [2.33, 2.99] | 119 [117, 120] | 1 [175, 4] | 0.10 [0.09, 0.12] | – | – | – | 426 | – / 8611 / 0 | 0.24 | e_grid_edge | 1730 | True | e_at_limit |
| TIC420137341.01_pg | T | 403.3 [400.7, 406.2] | 0.89 [0.82, 0.94] | – | – | – | – | 88 [83, 93] | 0.48 | – | 425 | 491 / – / 1 | 0.13 | e_grid_edge | 1119 | True | e_at_limit |
| TIC197760286.01_gaia | G | 2262.6 [2193.2, 2341.2] | 0.90 [0.89, 0.90] | 7.81 [7.67, 7.97] | 109 [109, 110] | 26 [26, 27] | 0.95 [0.92, 0.98] | – | 0.87 | 15.5 [14.8, 16.2] | 422 | – / 30691 / 5145 | 0.56 |  | 1910 | True | e_at_limit;one_group |
| TIC377390037.01_pg | B | 1718.8 [1697.0, 1737.0] | 0.86 [0.80, 0.90] | 3.68 [3.46, 3.87] | 115 [112, 120] | 8 [5, 9] | 0.33 [0.31, 0.35] | – | – | – | 418 | 3 / 27621 / 2 | 0.41 |  | 2134 | True | e_at_limit |
| TIC150388753.01_pg | A | 995.4 [994.4, 996.6] | 0.08 [0.07, 0.08] | 4.18 [4.17, 4.20] | 125 [125, 126] | 90 [90, 91] | 0.90 [0.90, 0.91] | – | 0.59 | 4.6 [4.0, 5.1] | 417 | 13 / 117405 / 77 | 0.37 |  | 2158 | True | clean |
| TIC158979332.01_gaia | G | 2957.4 [2758.1, 3077.6] | 0.49 [0.48, 0.51] | 10.32 [9.12, 11.09] | 56 [54, 59] | 107 [104, 111] | 0.57 [0.52, 0.62] | – | – | – | 416 | 0 / 64276 / 0 | 0.40 |  | 1689 | True | clean |
| TIC188594653.01_pg | T | 110.5 [110.4, 110.6] | 0.81 [0.74, 0.91] | – | – | – | – | 74 [67, 83] | 0.79 | – | 415 | 1100 / 7 / 1 | 0.61 | gaia_acceleration;alias_ambiguous | 1815 | True | one_group |
| TIC142148228.01_gaia | G | 1856.9 [1839.6, 1874.0] | 0.51 [0.50, 0.51] | 11.15 [11.05, 11.25] | 76 [76, 76] | 80 [80, 80] | 1.40 [1.39, 1.41] | – | 1.93 | 14.7 [13.2, 16.4] | 414 | 22 / 318008 / 87 | 0.32 |  | 2140 | True | clean |
| TIC219739347.01_pg | T | 795.9 [768.2, 838.3] | 0.66 [0.22, 0.93] | – | – | – | – | 36 [28, 50] | 0.05 | – | 412 | 541 / 2 / 1 | 0.16 |  | 772 | True | clean |
| TIC396134795.01_pg | A | 1425.1 [1421.1, 1429.1] | 0.16 [0.15, 0.17] | 2.85 [2.84, 2.87] | 108 [107, 108] | 137 [137, 138] | 0.94 [0.92, 0.94] | – | 0.94 | 8.0 [7.7, 8.3] | 411 | 5 / 55753 / 723 | 0.52 |  | 1923 | True | one_group |
| TIC353565609.01_pg | T | 162.5 [161.8, 162.8] | 0.54 [0.46, 0.91] | – | – | – | – | 41 [38, 49] | 0.28 | – | 404 | 645 / 4 / 1 | 0.41 | e_grid_edge | 427 | False | not_converged |
| TIC263968694.01_pg | T | 476.1 [475.0, 477.9] | 0.94 [0.93, 0.95] | – | – | – | – | 1453 [1398, 1521] | 242.52 | – | 403 | 779 / 0 / 0 | 0.66 | e_grid_edge | 1657 | True | e_at_limit;one_group |
| TIC241578867.01_pg | T | 42.7 [42.6, 42.7] | 0.20 [0.14, 0.27] | – | – | – | – | 28 [27, 28] | 0.37 | – | 403 | 1113 / 3 / 17 | 0.80 | alias_ambiguous | 1829 | True | one_group |
| TIC139378835.01_gaia | G | 6024.0 [5526.5, 6749.9] | 0.82 [0.81, 0.83] | 14.35 [13.21, 15.76] | 46 [45, 48] | 93 [92, 94] | 1.52 [1.46, 1.57] | – | 0.94 | 9.1 [8.2, 10.0] | 401 | 3 / 136795 / 106 | 0.57 | e_grid_edge;alias_ambiguous | 560 | False | not_converged;e_at_limit;one_group |
| TIC77139245.01_gaia | G | 6239.7 [5807.5, 6462.2] | 0.59 [0.56, 0.60] | 10.11 [9.41, 10.71] | 49 [47, 50] | 91 [88, 94] | 0.40 [0.38, 0.42] | – | 0.40 | 3.1 [2.5, 3.8] | 400 | 2 / 31760 / 27 | 0.43 | beyond_gaia_baseline | 1644 | True | clean |
| TIC367683204.01_pg | T | 1172.9 [1077.2, 1250.6] | 0.93 [0.86, 0.94] | – | – | – | – | 2096 [640, 5468] | 29.36 | – | 399 | 1612 / 4 / 3 | 0.54 | alias_ambiguous | 467 | False | not_converged;e_at_limit;one_group |
| TIC284595199.01_pg | B | 254.9 [254.8, 255.0] | 0.61 [0.59, 0.63] | 1.19 [1.17, 1.21] | 81 [80, 81] | 151 [151, 152] | 0.38 [0.38, 0.39] | – | – | – | 398 | 2 / 13843 / 2 | 0.17 |  | 2081 | True | clean |
| TIC67707714.01_pg | T | 125.5 [125.3, 125.6] | 0.79 [0.73, 0.85] | – | – | – | – | 21 [21, 22] | 0.14 | – | 397 | 1294 / 18 / 7 | 0.45 |  | 1231 | True | clean |
| TIC209313886.01_pg | A | 234.9 [234.7, 235.0] | 0.21 [0.20, 0.22] | 2.03 [2.01, 2.05] | 86 [85, 86] | 46 [45, 46] | 1.10 [1.08, 1.11] | – | 1.07 | 18.2 [18.0, 18.5] | 397 | 13 / 15670 / 11699 | 0.38 |  | 2377 | True | clean |
| TIC155657581.01_pg | T | 730.2 [723.2, 738.3] | 0.91 [0.84, 0.94] | – | – | – | – | 5 [5, 6] | 0.01 | 4417.6 [1941.1, 7125.4] | 397 | 451 / 4 / 1649 | 0.64 | e_grid_edge | 976 | True | e_at_limit;one_group |
| TIC462785373.01_pg | A | 1899.2 [1795.3, 2026.0] | 0.14 [0.13, 0.15] | 2.65 [2.42, 2.93] | 88 [88, 88] | 42 [42, 42] | 1.86 [1.75, 2.00] | – | 2.09 | 10.0 [8.2, 11.7] | 397 | – / 18806 / 34 | 0.28 | longer_than_data;beyond_gaia_baseline | 1439 | True | clean |
| TIC66080183.01_pg | T | 77.6 [77.6, 77.6] | 0.19 [0.12, 0.26] | – | – | – | – | 23 [22, 24] | 0.20 | – | 397 | 890 / 12 / 12 | 0.80 |  | 2151 | True | one_group |
| TIC423524230.01_pg | A | 132.3 [132.2, 132.4] | 0.03 [0.01, 0.06] | 0.65 [0.64, 0.66] | 99 [97, 101] | 171 [170, 173] | 0.65 [0.63, 0.66] | – | 0.59 | 12.4 [12.0, 12.8] | 394 | 7 / 4331 / 1301 | 0.50 |  | 1830 | True | clean |
| TIC158673914.01_pg | T | 101.4 [101.4, 101.4] | 0.56 [0.49, 0.63] | – | – | – | – | 35 [33, 36] | 0.29 | – | 393 | 726 / 4 / 7 | 0.79 |  | 2233 | True | one_group |
| TIC285339013.01_gaia | G | 2200.3 [2070.0, 2379.7] | 0.55 [0.52, 0.57] | 7.48 [7.17, 7.84] | 142 [139, 144] | 108 [103, 112] | 1.05 [1.01, 1.08] | – | 1.23 | 11.2 [10.9, 11.6] | 390 | 7 / 9324 / 1551 | 0.36 |  | 735 | True | clean |
| TIC3815360.01_pg | A | 348.9 [348.5, 349.1] | 0.13 [0.12, 0.14] | 3.59 [3.56, 3.62] | 88 [87, 88] | 119 [118, 119] | 1.41 [1.40, 1.43] | – | 1.56 | 20.7 [20.4, 21.0] | 389 | – / 57560 / 6457 | 0.41 |  | 1938 | True | clean |
| TIC57232909.01_gaia | G | 4424.4 [4186.9, 4565.6] | 0.57 [0.55, 0.58] | 3.58 [3.36, 3.79] | 29 [26, 32] | 47 [40, 53] | 0.16 [0.16, 0.17] | – | – | – | 389 | 8 / 19122 / 7 | 0.38 | e_grid_edge | 1483 | True | clean |
| TIC286338346.01_pg | T | 28.8 [28.8, 28.8] | 0.45 [0.35, 0.54] | – | – | – | – | 32 [31, 34] | 0.69 | – | 388 | 1108 / 7 / 6 | 0.88 | alias_ambiguous | 2021 | True | one_group |
| TIC259671983.01_pg | B | 1434.9 [1415.0, 1461.0] | 0.85 [0.83, 0.88] | 1.50 [1.40, 1.63] | 125 [122, 127] | 101 [100, 103] | 1.39 [1.28, 1.52] | – | – | – | 387 | 15 / 12761 / 2 | 0.33 | e_grid_edge | 1998 | True | e_at_limit |
| TIC137975907.01_pg | T | 492.6 [489.3, 496.1] | 0.94 [0.91, 0.95] | – | – | – | – | 241 [231, 250] | 0.98 | – | 387 | 1019 / 2 / 5 | 0.37 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1473 | True | e_at_limit |
| TIC47309500.01_pg | T | 621.8 [620.3, 623.0] | 0.94 [0.92, 0.95] | – | – | – | – | 64 [61, 68] | 0.39 | – | 387 | 682 / 4 / 20 | 0.96 | e_grid_edge;alias_ambiguous | 1768 | True | e_at_limit;one_group |
| TIC436592342.01_pg | T | 1792.5 [1784.5, 1797.9] | 0.68 [0.64, 0.72] | – | – | – | – | 255 [250, 261] | 0.28 | – | 386 | 8514 / – / 9 | 0.29 |  | 2064 | True | clean |
| TIC396486931.01_pg | T | 577.4 [574.5, 580.0] | 0.54 [0.49, 0.59] | – | – | – | – | 333 [313, 353] | 1.14 | 15.4 [13.9, 16.9] | 385 | 600 / – / 256 | 0.39 | alias_ambiguous | 1888 | True | clean |
| TIC239290086.01_pg | T | 68.9 [68.8, 68.9] | 0.18 [0.09, 0.25] | – | – | – | – | 19 [18, 20] | 0.20 | – | 384 | 597 / 11 / 1 | 0.36 |  | 1578 | True | clean |
| TIC59038877.01_pg | T | 988.2 [964.3, 1013.9] | 0.93 [0.86, 0.94] | – | – | – | – | 188 [144, 213] | 0.36 | – | 382 | 695 / 0 / 3 | 0.94 | e_grid_edge;alias_ambiguous | 439 | False | not_converged;e_at_limit;one_group |
| TIC40102236.01_pg | T | 15.1 [15.1, 15.2] | 0.09 [0.03, 0.20] | – | – | – | – | 478 [457, 501] | 532.23 | – | 381 | 500 / 1 / 0 | 0.14 |  | 1954 | True | clean |
| TIC126586580.01_pg | B | 1938.3 [1875.6, 1972.1] | 0.51 [0.47, 0.54] | 1.59 [1.53, 1.64] | 88 [87, 89] | 65 [63, 66] | 0.62 [0.59, 0.64] | – | – | – | 374 | 13 / 2591 / – | 0.23 |  | 1869 | True | clean |
| TIC77139245.01_pg | A | 3251.1 [3175.1, 3287.3] | 0.39 [0.37, 0.41] | 5.21 [4.95, 5.46] | 41 [39, 42] | 93 [89, 97] | 0.31 [0.30, 0.33] | – | 0.36 | 3.0 [2.4, 3.6] | 373 | 2 / 21088 / 27 | 0.42 | beyond_gaia_baseline | 1873 | True | clean |
| TIC409934687.01_pg | A | 660.9 [659.0, 663.3] | 0.08 [0.05, 0.11] | 0.57 [0.56, 0.58] | 105 [104, 106] | 117 [116, 118] | 0.15 [0.14, 0.15] | – | 0.14 | 2.0 [1.8, 2.2] | 373 | 7 / 4720 / 146 | 0.32 |  | 2043 | True | clean |
| TIC306763456.01_pg | B | 1253.0 [1245.2, 1260.9] | 0.18 [0.15, 0.22] | 0.66 [0.65, 0.67] | 54 [52, 55] | 64 [62, 66] | 1.68 [1.63, 1.72] | – | – | – | 372 | 15 / 8417 / 15 | 0.32 |  | 2161 | True | clean |
| TIC140659980.01_pg | B | 508.0 [507.5, 508.6] | 0.16 [0.15, 0.18] | 2.42 [2.40, 2.45] | 147 [146, 148] | 138 [136, 140] | 0.54 [0.53, 0.54] | – | – | – | 371 | 12 / 25501 / 4 | 0.21 |  | 1920 | True | clean |
| TIC428003183.01_gaia | G | 2993.3 [2710.4, 3273.5] | 0.76 [0.73, 0.79] | 2.32 [2.13, 2.50] | 66 [66, 67] | 120 [117, 121] | 0.67 [0.65, 0.70] | – | – | – | 371 | 21 / 9918 / 4 | 0.33 |  | 1855 | True | clean |
| TIC428003183.01_pg | B | 2323.5 [2256.2, 2358.7] | 0.67 [0.65, 0.70] | 1.88 [1.83, 1.94] | 67 [66, 67] | 114 [113, 115] | 0.65 [0.63, 0.67] | – | – | – | 371 | 20 / 9905 / 5 | 0.33 |  | 1763 | True | clean |
| TIC14207118.01_gaia | G | 3364.8 [3256.0, 3552.6] | 0.42 [0.40, 0.44] | 5.22 [5.01, 5.49] | 21 [19, 24] | 170 [164, 175] | 0.61 [0.60, 0.62] | – | – | – | 371 | 18 / 86921 / 0 | 0.35 | beyond_gaia_baseline | 1984 | True | clean |
| TIC229461186.01_pg | T | 1446.3 [1311.9, 1532.5] | 0.94 [0.93, 0.95] | – | – | – | – | 28 [27, 30] | 0.11 | – | 371 | 460 / 5 / 4 | 0.43 | e_grid_edge | 619 | False | not_converged;e_at_limit |
| TIC142105466.01_pg | T | 3785.4 [3617.4, 3871.2] | 0.25 [0.16, 0.33] | – | – | – | – | 418 [349, 512] | 0.32 | – | 371 | 432 / 2 / 2 | 0.09 | beyond_gaia_baseline | 1724 | True | clean |
| TIC157448336.01_pg | T | 908.2 [842.3, 984.9] | 0.90 [0.61, 0.94] | – | – | – | – | 144 [91, 281] | 0.22 | – | 369 | 531 / 9 / 10 | 0.41 | alias_ambiguous | 342 | False | not_converged;e_at_limit |
| TIC14207118.01_pg | A | 2896.3 [2848.0, 2915.6] | 0.35 [0.34, 0.36] | 4.45 [4.39, 4.51] | 13 [10, 15] | 143 [127, 159] | 0.57 [0.57, 0.58] | – | – | – | 368 | 18 / 82816 / 0 | 0.35 | beyond_gaia_baseline | 1764 | True | clean |
| TIC164552564.01_gaia | G | 18912.8 [15411.2, 21192.0] | 0.84 [0.82, 0.86] | 5.79 [5.04, 6.27] | 94 [93, 95] | 156 [156, 157] | 0.67 [0.66, 0.69] | – | – | – | 368 | 0 / 12807 / 1 | 0.25 | beyond_gaia_baseline | 1266 | True | e_at_limit |
| TIC18269802.01_pg | T | 232.2 [231.6, 232.9] | 0.94 [0.92, 0.95] | – | – | – | – | 32 [30, 34] | 0.15 | – | 363 | 771 / 19 / 2 | 0.78 | alias_ambiguous | 1893 | True | e_at_limit;one_group |
| TIC409319605.01_pg | B | 2316.9 [2182.5, 2479.8] | 0.16 [0.11, 0.20] | 3.54 [3.29, 3.88] | 42 [40, 45] | 15 [13, 17] | 0.08 [0.08, 0.09] | – | – | – | 361 | 4 / 47116 / 3 | 0.20 | beyond_gaia_baseline | 1115 | True | clean |
| TIC164552564.01_pg | B | 2862.2 [2766.4, 2904.4] | 0.36 [0.34, 0.39] | 1.64 [1.60, 1.67] | 92 [91, 93] | 157 [156, 157] | 0.67 [0.66, 0.68] | – | – | – | 360 | 0 / 11631 / 1 | 0.25 | beyond_gaia_baseline | 1640 | True | clean |
| TIC415469752.01_pg | B | 1829.4 [1740.6, 1931.1] | 0.55 [0.52, 0.59] | 3.90 [3.75, 4.09] | 108 [107, 109] | 100 [99, 101] | 0.11 [0.11, 0.12] | – | – | – | 360 | – / 5647 / 2 | 0.28 |  | 2151 | True | clean |
| TIC29478974.01_pg | A | 2051.2 [1996.0, 2100.3] | 0.45 [0.44, 0.47] | 6.47 [6.33, 6.59] | 67 [66, 67] | 65 [64, 65] | 0.70 [0.70, 0.71] | – | 0.86 | 9.7 [8.9, 10.6] | 358 | 6 / 57409 / 193 | 0.51 |  | 2031 | True | one_group |
| TIC29478974.01_gaia | G | 2043.5 [1993.7, 2105.0] | 0.45 [0.44, 0.47] | 6.46 [6.33, 6.59] | 67 [66, 67] | 65 [64, 65] | 0.70 [0.70, 0.71] | – | 0.85 | 9.7 [9.0, 10.7] | 358 | 6 / 57409 / 193 | 0.51 |  | 2065 | True | one_group |
| TIC28449295.01_gaia | G | 3178.4 [3026.5, 3249.3] | 0.92 [0.82, 0.94] | 22.83 [13.20, 30.08] | 78 [71, 81] | 168 [160, 174] | 176.28 [39.26, 390.38] | – | – | – | 356 | 0 / 18709 / 4 | 0.30 | gaia_scan_alias;e_grid_edge | 830 | True | e_at_limit |
| TIC190390679.01_gaia | G | 4481.5 [4411.6, 4872.7] | 0.80 [0.79, 0.82] | 4.54 [4.47, 4.72] | 30 [27, 32] | 33 [27, 38] | 0.57 [0.56, 0.58] | 54120640 [38894150, 63255295] | 1000.00 | 5.0 [4.2, 5.8] | 348 | 61 / 18548 / 39 | 0.41 | beyond_gaia_baseline | 619 | False | not_converged |
| TIC116520408.01_pg | T | 104.7 [104.6, 104.8] | 0.91 [0.84, 0.94] | – | – | – | – | 20 [17, 23] | 0.25 | – | 348 | 648 / 19 / 1 | 0.57 | e_grid_edge;alias_ambiguous | 362 | False | not_converged;e_at_limit;one_group |
| TIC434097226.01_pg | T | 283.9 [283.8, 284.1] | 0.92 [0.88, 0.94] | – | – | – | – | 55 [53, 58] | 0.57 | – | 347 | 695 / 5 / 2 | 0.26 | e_grid_edge | 1752 | True | e_at_limit |
| TIC117515123.01_pg | T | 117.7 [117.6, 117.8] | 0.78 [0.73, 0.84] | – | – | – | – | 61 [57, 64] | 0.59 | – | 346 | 472 / – / 0 | 0.65 | e_grid_edge;alias_ambiguous | 2112 | True | one_group |
| TIC368319105.01_pg | B | 766.7 [765.6, 768.0] | 0.11 [0.09, 0.13] | 1.04 [1.03, 1.05] | 148 [147, 149] | 28 [26, 31] | 0.83 [0.82, 0.84] | – | – | – | 344 | 5 / 28925 / – | 0.22 |  | 2181 | True | clean |
| TIC179368346.01_pg | A | 93.1 [92.9, 93.3] | 0.91 [0.84, 0.94] | – | – | – | – | 23 [21, 26] | 0.35 | 5062.5 [2646.3, 8064.6] | 344 | 673 / 8 / 1972 | 0.72 |  | 652 | True | e_at_limit;one_group |
| TIC272650576.01_pg | B | 3280.1 [3191.5, 3326.3] | 0.54 [0.51, 0.56] | 1.97 [1.92, 2.01] | 109 [108, 110] | 37 [36, 38] | 0.29 [0.29, 0.30] | – | – | – | 343 | 2 / 10835 / 3 | 0.26 | beyond_gaia_baseline | 1611 | True | clean |
| TIC92350408.01_pg | A | 1549.4 [1526.4, 1584.2] | 0.53 [0.51, 0.55] | 2.43 [2.38, 2.50] | 95 [94, 95] | 113 [112, 113] | 0.53 [0.52, 0.54] | – | 2.13 | 18.8 [17.3, 20.0] | 341 | 2 / 27239 / 217 | 0.32 |  | 2253 | True | clean |
| TIC92350408.01_gaia | G | 1554.7 [1525.9, 1589.1] | 0.53 [0.51, 0.55] | 2.44 [2.38, 2.52] | 95 [94, 95] | 113 [113, 113] | 0.53 [0.52, 0.54] | – | 2.13 | 18.8 [17.4, 20.2] | 341 | 2 / 27239 / 217 | 0.32 |  | 2341 | True | clean |
| TIC176752680.01_gaia | G | 3270.4 [2832.1, 3338.4] | 0.67 [0.64, 0.68] | 3.79 [3.34, 3.89] | 31 [28, 33] | 69 [63, 74] | 0.51 [0.49, 0.52] | – | – | – | 339 | 18 / 22482 / 1 | 0.25 |  | 506 | False | not_converged |
| TIC31134762.01_gaia | G | 125.3 [125.3, 125.4] | 0.29 [0.26, 0.33] | 1.28 [1.26, 1.30] | 87 [86, 88] | 62 [61, 63] | 0.66 [0.66, 0.67] | – | 0.83 | 17.3 [16.0, 18.5] | 338 | – / 9605 / 191 | 0.34 | gaia_scan_alias | 2223 | True | clean |
| TIC1190662.01_gaia | G | 590.8 [589.5, 592.1] | 0.63 [0.60, 0.67] | 1.99 [1.92, 2.05] | 34 [32, 36] | 172 [167, 177] | 0.23 [0.22, 0.24] | – | – | – | 337 | – / 8136 / – | 0.22 | nan | 2299 | True | clean |
| TIC393894013.01_pg | A | 334.2 [333.9, 334.4] | 0.18 [0.16, 0.20] | 0.96 [0.95, 0.97] | 98 [98, 99] | 126 [125, 126] | 0.57 [0.56, 0.58] | – | – | – | 336 | 24 / 13958 / 3 | 0.20 |  | 2144 | True | clean |
| TIC232632890.01_pg | B | 547.4 [546.2, 548.4] | 0.24 [0.21, 0.26] | 1.21 [1.19, 1.22] | 88 [88, 89] | 178 [178, 179] | 0.79 [0.77, 0.80] | – | – | – | 336 | – / 7610 / 1 | 0.22 |  | 2255 | True | clean |
| TIC264594193.01_pg | B | 1805.3 [1731.5, 1858.8] | 0.25 [0.22, 0.27] | 4.26 [4.06, 4.42] | 83 [83, 83] | 106 [105, 106] | 1.50 [1.46, 1.54] | – | – | – | 335 | 8 / 14492 / 2 | 0.26 |  | 1747 | True | clean |
| TIC264594193.01_gaia | G | 2008.5 [1824.0, 2589.9] | 0.30 [0.25, 0.39] | 4.84 [4.32, 6.51] | 84 [83, 84] | 106 [105, 106] | 1.61 [1.52, 1.88] | – | – | – | 333 | 6 / 14197 / 2 | 0.26 |  | 348 | False | not_converged |
| TIC272622914.01_pg | T | 430.3 [425.2, 439.9] | 0.83 [0.79, 0.88] | – | – | – | – | 224 [212, 241] | 2.40 | – | 332 | 741 / 20 / 1 | 0.32 | e_grid_edge | 815 | True | clean |
| TIC176752680.01_pg | B | 2144.0 [2122.0, 2155.0] | 0.55 [0.54, 0.56] | 2.62 [2.59, 2.66] | 21 [17, 23] | 116 [108, 125] | 0.46 [0.45, 0.47] | – | – | – | 332 | 2 / 19857 / 0 | 0.25 |  | 1734 | True | clean |
| TIC164775666.01_pg | T | 2646.1 [2622.2, 2690.1] | 0.95 [0.94, 0.95] | – | – | – | – | 305 [266, 387] | 0.27 | – | 331 | 734 / 12 / 1 | 0.90 | beyond_gaia_baseline;alias_ambiguous | 880 | True | e_at_limit;one_group |
| TIC408256672.01_pg | T | 182.8 [182.8, 182.9] | 0.86 [0.72, 0.94] | – | – | – | – | 114 [19, 135] | 0.74 | – | 330 | 571 / 10 / 8 | 0.61 | e_grid_edge;alias_ambiguous | 457 | False | not_converged;e_at_limit;one_group |
| TIC116380226.01_pg | B | 1236.8 [1232.4, 1241.0] | 0.22 [0.20, 0.23] | 0.77 [0.76, 0.78] | 113 [112, 114] | 78 [77, 79] | 0.16 [0.15, 0.16] | – | – | – | 327 | – / 8214 / 2 | 0.24 |  | 2063 | True | clean |
| TIC17468122.01_pg | A | 132.2 [132.1, 132.3] | 0.68 [0.65, 0.70] | 0.38 [0.36, 0.39] | 29 [22, 33] | 104 [90, 117] | 0.19 [0.18, 0.20] | – | 0.10 | 3.4 [3.2, 3.6] | 325 | 2 / 1638 / 535 | 0.37 |  | 2054 | True | clean |
| TIC271999940.01_pg | T | 725.9 [723.4, 728.3] | 0.94 [0.92, 0.95] | – | – | – | – | 30 [28, 31] | 0.18 | – | 323 | 402 / 5 / 1 | 0.58 | e_grid_edge;alias_ambiguous | 1703 | True | e_at_limit;one_group |
| TIC116417661.01_pg | A | 351.8 [351.4, 352.2] | 0.32 [0.30, 0.35] | 1.00 [0.98, 1.01] | 91 [91, 92] | 10 [9, 11] | 0.30 [0.30, 0.31] | – | 0.26 | 4.7 [4.2, 5.2] | 323 | 5 / 10039 / 86 | 0.23 |  | 2165 | True | clean |
| TIC156215585.01_gaia | G | 2467.2 [2460.7, 2470.0] | 0.94 [0.93, 0.95] | 5.22 [4.68, 5.79] | 88 [85, 91] | 54 [48, 60] | 1.01 [0.88, 1.14] | 32391209 [24544273, 40202492] | 1000.00 | – | 320 | 42 / 7738 / 10 | 0.68 |  | 1528 | True | e_at_limit;one_group |
| TIC364325969.01_pg | T | 52.7 [52.6, 52.7] | 0.08 [0.02, 0.18] | – | – | – | – | 27 [26, 29] | 0.35 | – | 320 | 393 / 7 / 0 | 0.55 | alias_ambiguous | 1938 | True | one_group |
| TIC394340319.01_pg | B | 462.1 [461.3, 462.8] | 0.18 [0.16, 0.21] | 0.74 [0.73, 0.75] | 80 [79, 81] | 21 [20, 22] | 0.49 [0.48, 0.50] | – | – | – | 320 | 4 / 6150 / 1 | 0.16 |  | 2190 | True | clean |
| TIC165184400.01_pg | T | 239.7 [237.7, 243.6] | 0.91 [0.59, 0.94] | – | – | – | – | 16995 [12835, 19173] | 1000.00 | 28.6 [9.4, 58.2] | 319 | 842 / 0 / 30 | 0.82 |  | 483 | False | not_converged;e_at_limit;one_group |
| TIC345451479.01_pg | T | 88.5 [88.3, 88.6] | 0.28 [0.20, 0.38] | – | – | – | – | 27 [26, 28] | 0.22 | – | 318 | 662 / 2 / 11 | 0.88 | alias_ambiguous | 2067 | True | one_group |
| TIC396339551.01_pg | A | 157.7 [157.6, 157.7] | 0.06 [0.04, 0.08] | 2.74 [2.71, 2.76] | 98 [97, 98] | 44 [43, 44] | 0.58 [0.57, 0.59] | – | – | – | 316 | – / 27710 / 21 | 0.17 |  | 2061 | True | clean |
| TIC219967673.01_pg | T | 1065.9 [902.9, 1081.1] | 0.92 [0.81, 0.94] | – | – | – | – | 3947 [2573, 5462] | 546.15 | – | 316 | 964 / 17 / 0 | 0.54 | alias_ambiguous | 323 | False | not_converged;e_at_limit;one_group |
| TIC51955546.01_pg | T | 419.0 [415.5, 425.1] | 0.75 [0.28, 0.92] | – | – | – | – | 88 [71, 104] | 0.59 | – | 313 | 1462 / – / 2 | 0.37 |  | 1097 | True | clean |
| TIC306723230.01_gaia | G | 3164.8 [3005.5, 3249.1] | 0.53 [0.50, 0.55] | 2.22 [2.09, 2.31] | 84 [83, 85] | 165 [165, 166] | 0.51 [0.49, 0.53] | – | 0.51 | 4.6 [3.7, 5.5] | 313 | 0 / 5340 / 27 | 0.50 | gaia_scan_alias | 1560 | True | one_group |
| TIC256775514.01_pg | B | 296.8 [296.3, 297.2] | 0.33 [0.31, 0.35] | 0.52 [0.52, 0.53] | 160 [156, 165] | 149 [130, 164] | 0.35 [0.35, 0.36] | – | – | – | 311 | 0 / 8010 / 1 | 0.32 |  | 2302 | True | clean |
| TIC40534599.01_pg | T | 613.7 [601.9, 635.5] | 0.12 [0.03, 0.34] | – | – | – | – | 155 [133, 175] | 0.38 | – | 303 | 664 / – / 1 | 0.40 | alias_ambiguous | 1119 | True | clean |
| TIC59091000.01_pg | A | 3095.5 [2757.7, 3388.6] | 0.28 [0.22, 0.31] | 4.99 [4.53, 5.39] | 32 [28, 35] | 5 [179, 13] | 1.93 [1.86, 1.99] | – | 1.48 | 5.9 [5.3, 6.3] | 302 | – / 26248 / 161 | 0.31 | longer_than_data;beyond_gaia_baseline | 1439 | True | clean |
| TIC59091000.01_gaia | G | 2517.1 [2394.6, 2588.1] | 0.18 [0.15, 0.20] | 4.18 [3.98, 4.27] | 36 [33, 39] | 180 [175, 5] | 1.83 [1.80, 1.87] | – | 1.30 | 5.5 [5.0, 5.9] | 302 | – / 25984 / 161 | 0.31 | longer_than_data;beyond_gaia_baseline | 1671 | True | clean |
| TIC260541250.01_pg | T | 725.8 [722.3, 729.1] | 0.93 [0.89, 0.94] | – | – | – | – | 85 [79, 91] | 0.36 | – | 300 | 354 / 5 / 0 | 0.14 | e_grid_edge | 1548 | True | e_at_limit |
| TIC1450518.01_pg | B | 629.3 [628.6, 630.0] | 0.51 [0.50, 0.53] | 1.45 [1.44, 1.47] | 81 [81, 82] | 1 [1, 2] | 0.14 [0.13, 0.14] | – | – | – | 299 | 1 / 18427 / 3 | 0.26 |  | 2417 | True | clean |
| TIC139452314.01_pg | T | 183.4 [182.2, 184.5] | 0.52 [0.47, 0.57] | – | – | – | – | 189 [133, 263] | 1.33 | – | 298 | 1483 / 20 / 3 | 0.51 | alias_ambiguous | 1328 | True | one_group |
| TIC380127556.01_pg | T | 587.0 [575.8, 596.4] | 0.21 [0.07, 0.72] | – | – | – | – | 282 [147, 318] | 0.84 | – | 295 | 401 / 13 / 1 | 0.43 |  | 502 | False | not_converged |
| TIC2353789.01_gaia | G | 1941.5 [1790.1, 2018.5] | 0.48 [0.43, 0.53] | 0.45 [0.41, 0.47] | 99 [97, 101] | 178 [177, 180] | 0.21 [0.20, 0.22] | – | – | – | 295 | 13 / 1549 / 5 | 0.27 |  | 898 | True | clean |
| TIC2353789.01_pg | B | 2174.8 [1959.6, 2372.8] | 0.52 [0.46, 0.56] | 0.50 [0.45, 0.55] | 98 [97, 100] | 177 [176, 179] | 0.22 [0.21, 0.23] | – | – | – | 293 | 14 / 1529 / 6 | 0.27 |  | 678 | True | clean |
| TIC93053299.01_gaia | G | 2157.0 [2080.2, 2242.4] | 0.63 [0.60, 0.66] | 2.00 [1.96, 2.04] | 99 [98, 100] | 101 [100, 101] | 0.66 [0.65, 0.67] | – | – | – | 293 | 8 / 16960 / 9 | 0.26 | e_grid_edge;alias_ambiguous | 1684 | True | clean |
| TIC402065927.01_pg | T | 535.8 [534.0, 537.4] | 0.69 [0.65, 0.73] | – | – | – | – | 142 [133, 150] | 0.65 | – | 293 | 520 / 1 / 1 | 0.91 | gaia_acceleration;alias_ambiguous | 2138 | True | one_group |
| TIC129810365.01_gaia | G | 4586.1 [4273.5, 4717.1] | 0.58 [0.52, 0.77] | 31.21 [22.28, 73.87] | 119 [105, 125] | 117 [113, 121] | 0.84 [0.56, 3.15] | – | – | – | 292 | 15 / 33902 / 0 | 0.28 |  | 1196 | True | clean |
| TIC290170195.01_gaia | G | 6930.8 [6068.2, 7562.5] | 0.93 [0.92, 0.94] | 23.43 [21.21, 25.13] | 79 [78, 80] | 61 [61, 62] | 1.45 [1.42, 1.48] | – | 1.55 | 18.5 [15.2, 23.4] | 292 | – / 28604 / 94 | 0.70 | alias_ambiguous | 927 | True | e_at_limit;one_group |
| TIC394596952.01_pg | T | 142.7 [142.5, 143.3] | 0.91 [0.81, 0.94] | – | – | – | – | 477 [423, 528] | 34.75 | – | 288 | 686 / 6 / 2 | 0.67 | alias_ambiguous | 612 | False | not_converged;e_at_limit;one_group |
| TIC180724703.01_pg | T | 2952.7 [2820.0, 3025.8] | 0.93 [0.88, 0.95] | – | – | – | – | 614 [553, 742] | 1.63 | – | 287 | 646 / 22 / 1 | 0.46 | e_grid_edge;beyond_gaia_baseline | 569 | False | not_converged;e_at_limit |
| TIC121213501.01_pg | T | 1437.1 [1320.8, 1575.8] | 0.93 [0.87, 0.95] | – | – | – | – | 92 [65, 136] | 0.29 | – | 286 | 389 / 5 / 1 | 0.25 | e_grid_edge;alias_ambiguous | 386 | False | not_converged;e_at_limit |
| TIC93053299.01_pg | B | 1910.5 [1894.6, 1918.9] | 0.53 [0.51, 0.56] | 1.90 [1.87, 1.92] | 99 [98, 100] | 101 [101, 102] | 0.68 [0.66, 0.69] | – | – | – | 281 | 7 / 13510 / 8 | 0.26 | e_grid_edge;alias_ambiguous | 1579 | True | clean |
| TIC307304908.01_pg | A | 2981.4 [2747.8, 3196.6] | 0.55 [0.50, 0.58] | 1.47 [1.39, 1.54] | 67 [66, 69] | 60 [58, 61] | 2.00 [1.93, 2.07] | – | 6.00 | 20.6 [17.5, 24.3] | 280 | 1 / 4944 / 50 | 0.46 | beyond_gaia_baseline | 1724 | True | clean |
| TIC307304908.01_gaia | G | 2887.0 [2698.6, 3051.0] | 0.54 [0.50, 0.57] | 1.44 [1.37, 1.49] | 67 [66, 69] | 59 [58, 61] | 2.00 [1.93, 2.06] | – | 5.87 | 20.3 [17.4, 23.4] | 280 | 1 / 4944 / 50 | 0.46 | beyond_gaia_baseline | 1900 | True | clean |
| TIC436158814.01_pg | A | 213.5 [213.2, 213.8] | 0.21 [0.17, 0.24] | 1.48 [1.46, 1.50] | 92 [90, 93] | 155 [154, 156] | 0.28 [0.28, 0.29] | – | 1.69 | 33.9 [28.2, 40.0] | 279 | – / 5111 / 45 | 0.46 |  | 2042 | True | clean |
| TIC261677352.01_pg | T | 82.9 [82.8, 83.2] | 0.87 [0.79, 0.93] | – | – | – | – | 1221 [1163, 1269] | 1000.00 | – | 278 | 666 / 1 / – | 0.50 | e_grid_edge;alias_ambiguous | 934 | True | e_at_limit |
| TIC269078565.01_pg | B | 2854.0 [2659.7, 2970.5] | 0.38 [0.33, 0.41] | 1.24 [1.18, 1.28] | 98 [96, 100] | 168 [167, 169] | 0.95 [0.93, 0.97] | – | – | – | 277 | 4 / 12067 / 0 | 0.23 | beyond_gaia_baseline | 1173 | True | clean |
| TIC269078565.01_gaia | G | 3431.7 [3112.6, 3565.1] | 0.46 [0.41, 0.49] | 1.41 [1.32, 1.45] | 99 [97, 100] | 168 [167, 169] | 0.95 [0.93, 0.97] | – | – | – | 276 | 2 / 12022 / 0 | 0.23 | beyond_gaia_baseline | 600 | False | not_converged |
| TIC142013583.01_pg | T | 1977.4 [1963.3, 1988.1] | 0.84 [0.76, 0.89] | – | – | – | – | 96 [90, 102] | 0.18 | – | 275 | 327 / 12 / 1 | 0.08 | beyond_gaia_baseline | 1618 | True | clean |
| TIC192087959.01_pg | T | 150.9 [150.6, 151.2] | 0.93 [0.90, 0.95] | – | – | – | – | 7379 [7088, 7648] | 1000.00 | – | 274 | 2951 / 6 / 10 | 0.39 | alias_ambiguous | 1493 | True | e_at_limit |
| TIC418295363.01_gaia | G | 177.7 [177.5, 178.0] | 0.23 [0.18, 0.27] | 0.59 [0.57, 0.61] | 29 [23, 34] | 21 [7, 37] | 0.51 [0.49, 0.53] | – | 0.35 | 3.6 [3.3, 3.9] | 273 | 1 / 1390 / 116 | 0.25 | gaia_scan_alias | 2175 | True | clean |
| TIC103777040.01_gaia | G | 1719.0 [1697.2, 1746.2] | 0.74 [0.71, 0.77] | 3.76 [3.72, 3.81] | 120 [118, 121] | 139 [138, 141] | 0.39 [0.39, 0.39] | – | 0.41 | 5.4 [4.1, 7.7] | 273 | 3 / 77056 / 26 | 0.43 | alias_ambiguous | 2198 | True | clean |
| TIC286566392.01_pg | B | 349.3 [348.3, 350.4] | 0.75 [0.67, 0.85] | 0.35 [0.31, 0.43] | 102 [100, 105] | 29 [27, 33] | 0.83 [0.73, 1.03] | – | – | – | 272 | 1 / 1112 / 3 | 0.23 |  | 2133 | True | clean |
| TIC67688552.01_pg | B | 495.5 [494.2, 496.8] | 0.60 [0.56, 0.63] | 1.07 [1.05, 1.11] | 160 [156, 166] | 125 [108, 144] | 0.27 [0.26, 0.27] | 492 [394, 638] | 2.57 | – | 272 | 26 / 7629 / 1 | 0.55 |  | 2139 | True | one_group |
| TIC25078924.01_pg | T | 234.5 [234.1, 234.9] | 0.90 [0.84, 0.94] | – | – | – | – | 298 [280, 320] | 5.53 | – | 272 | 334 / 5 / 1 | 0.08 | e_grid_edge | 1274 | True | e_at_limit |
| TIC190390679.01_pg | A | 2516.7 [2471.4, 2536.1] | 0.64 [0.62, 0.66] | 3.30 [3.25, 3.36] | 46 [44, 47] | 43 [40, 45] | 0.60 [0.59, 0.62] | – | 0.44 | 5.0 [4.2, 5.7] | 270 | 1 / 7011 / 43 | 0.28 | beyond_gaia_baseline | 1594 | True | clean |
| TIC35744707.01_pg | T | 37.4 [37.3, 37.5] | 0.93 [0.90, 0.94] | – | – | – | – | 20 [19, 21] | 0.56 | – | 269 | 1185 / 23 / 3 | 0.99 | e_grid_edge;alias_ambiguous | 644 | True | e_at_limit;one_group |
| TIC149583965.01_pg | B | 923.4 [920.3, 926.7] | 0.51 [0.48, 0.53] | 3.28 [3.24, 3.36] | 15 [10, 19] | 70 [15, 103] | 0.70 [0.69, 0.72] | – | – | – | 269 | 3 / 49021 / 7 | 0.27 |  | 2253 | True | clean |
| TIC122707747.01_pg | B | 1245.9 [1235.9, 1254.0] | 0.57 [0.53, 0.62] | 0.76 [0.73, 0.79] | 107 [105, 108] | 175 [173, 176] | 0.55 [0.53, 0.57] | – | 0.60 | 4.3 [3.4, 5.1] | 268 | 2 / 2289 / 28 | 0.40 |  | 2340 | True | clean |
| TIC137152301.01_pg | T | 713.3 [678.2, 741.0] | 0.93 [0.88, 0.95] | – | – | – | – | 165 [146, 188] | 0.42 | – | 268 | 441 / 8 / 5 | 0.58 | e_grid_edge | 369 | False | not_converged;e_at_limit;one_group |
| TIC440657189.01_pg | B | 333.0 [332.7, 333.4] | 0.80 [0.79, 0.82] | 1.76 [1.71, 1.83] | 50 [49, 51] | 81 [80, 83] | 0.33 [0.32, 0.35] | – | – | – | 266 | – / 11990 / 7 | 0.43 | e_grid_edge | 2264 | True | clean |
| TIC167756615.01_pg | B | 923.4 [918.7, 928.2] | 0.23 [0.19, 0.26] | 0.60 [0.59, 0.61] | 78 [77, 79] | 170 [169, 171] | 0.20 [0.19, 0.20] | – | – | – | 264 | – / 4006 / 3 | 0.29 |  | 2310 | True | clean |
| TIC399788405.01_pg | T | 238.9 [238.4, 239.5] | 0.91 [0.73, 0.94] | – | – | – | – | 10 [9, 11] | 0.07 | – | 261 | 323 / 2 / 5 | 0.26 |  | 1174 | True | e_at_limit |
| TIC456307422.01_pg | B | 1234.8 [1228.8, 1241.0] | 0.43 [0.39, 0.46] | 0.83 [0.81, 0.84] | 78 [77, 79] | 146 [145, 148] | 0.46 [0.45, 0.47] | – | – | – | 257 | 8 / 5395 / – | 0.33 |  | 2213 | True | clean |
| TIC365570620.01_pg | B | 517.2 [515.6, 518.9] | 0.14 [0.10, 0.17] | 0.86 [0.85, 0.88] | 78 [78, 79] | 97 [96, 97] | 0.63 [0.62, 0.65] | – | – | – | 256 | – / 4319 / 0 | 0.18 |  | 2147 | True | clean |
| TIC229585356.01_gaia | G | 2444.9 [2356.6, 2479.4] | 0.90 [0.60, 0.94] | 11.22 [3.78, 18.01] | 114 [105, 127] | 31 [166, 45] | 0.67 [0.19, 1.24] | – | – | – | 256 | 3 / 7596 / 5 | 0.32 | e_grid_edge | 780 | True | e_at_limit |
| TIC97402522.01_pg | A | 2639.4 [2411.3, 2904.0] | 0.43 [0.40, 0.46] | 2.32 [2.05, 2.66] | 90 [89, 90] | 118 [117, 119] | 0.58 [0.52, 0.68] | – | 1.06 | 9.5 [9.0, 10.2] | 254 | 8 / 584 / 1408 | 0.54 | longer_than_data;beyond_gaia_baseline | 1511 | True | one_group |
| TIC13135572.01_pg | T | 43.0 [43.0, 43.1] | 0.60 [0.36, 0.87] | – | – | – | – | 12 [12, 14] | 0.18 | – | 252 | 603 / 6 / 3 | 0.63 | alias_ambiguous | 1446 | True | one_group |
| TIC455769191.01_pg | B | 117.0 [116.9, 117.1] | 0.13 [0.08, 0.16] | 0.63 [0.61, 0.64] | 85 [84, 86] | 73 [72, 75] | 0.69 [0.67, 0.71] | – | – | – | 252 | 3 / 2591 / 13 | 0.20 |  | 1997 | True | clean |
| TIC270622446.01_pg | A | 2090.1 [2059.8, 2104.8] | 0.66 [0.61, 0.71] | 4.03 [3.81, 4.25] | 38 [35, 41] | 11 [7, 17] | 1.26 [1.19, 1.35] | – | – | – | 251 | 19 / 4381 / 4 | 0.24 |  | 1635 | True | clean |
| TIC428534573.01_gaia | G | 2125.5 [2080.2, 2168.7] | 0.33 [0.31, 0.34] | 4.19 [4.08, 4.30] | 35 [34, 37] | 96 [95, 98] | 0.36 [0.36, 0.37] | – | – | – | 250 | 3 / 47638 / 1 | 0.21 | e_grid_edge;alias_ambiguous | 2222 | True | clean |
| TIC340782794.01_pg | T | 1385.3 [1376.3, 1394.3] | 0.27 [0.19, 0.34] | – | – | – | – | 448 [415, 480] | 0.71 | – | 248 | 431 / 5 / 3 | 0.50 |  | 2025 | True | clean |
| TIC436802660.01_pg | B | 2791.1 [2640.7, 2983.4] | 0.40 [0.37, 0.44] | 1.59 [1.52, 1.69] | 112 [110, 114] | 61 [59, 62] | 3.06 [2.95, 3.19] | – | – | – | 238 | 10 / 4349 / – | 0.25 | beyond_gaia_baseline | 1814 | True | clean |
| TIC121134517.01_pg | T | 15.0 [15.0, 15.0] | 0.54 [0.44, 0.72] | – | – | – | – | 21 [19, 24] | 0.83 | – | 237 | 476 / 6 / 12 | 1.00 | alias_ambiguous | 1675 | True | one_group |
| TIC243643549.01_pg | T | 239.7 [238.6, 240.6] | 0.51 [0.41, 0.66] | – | – | – | – | 197 [186, 210] | 1.47 | – | 237 | 771 / 3 / 2 | 0.36 | alias_ambiguous | 1180 | True | clean |
| TIC144194304.01_pg | T | 459.5 [453.5, 463.6] | 0.93 [0.87, 0.94] | – | – | – | – | 31 [28, 34] | 0.25 | – | 236 | 492 / 9 / 7 | 0.54 | e_grid_edge;alias_ambiguous | 640 | False | not_converged;e_at_limit;one_group |
| TIC121463130.01_pg | T | 230.9 [228.8, 233.1] | 0.26 [0.10, 0.49] | – | – | – | – | 95 [88, 102] | 0.52 | – | 235 | 305 / – / 1 | 0.16 |  | 1344 | True | clean |
| TIC229975095.01_pg | A | 34.9 [34.8, 35.0] | 0.90 [0.47, 0.94] | – | – | – | – | 76 [59, 91] | 3.38 | 334.1 [37.8, 874.0] | 234 | 25 / 2 / 41571171138657 | 0.46 | alias_ambiguous | 337 | False | not_converged;e_at_limit |
| TIC38586438.01_pg | T | 1862.1 [1826.8, 1899.1] | 0.92 [0.86, 0.94] | – | – | – | – | 13 [12, 14] | 0.01 | – | 232 | 291 / 3 / 0 | 0.22 | e_grid_edge | 1441 | True | e_at_limit |
| TIC139468902.01_pg | T | 352.5 [350.1, 355.8] | 0.85 [0.74, 0.94] | – | – | – | – | 2951 [2121, 3592] | 391.21 | – | 230 | 459 / 11 / 16 | 0.65 | alias_ambiguous | 804 | True | e_at_limit;one_group |
| TIC319863494.01_pg | B | 1010.0 [999.9, 1020.6] | 0.27 [0.21, 0.33] | 0.59 [0.57, 0.61] | 101 [99, 102] | 56 [54, 57] | 0.31 [0.30, 0.32] | – | – | – | 230 | – / 1337 / 2 | 0.20 |  | 2169 | True | clean |
| TIC141914317.01_pg | T | 389.2 [388.4, 390.3] | 0.94 [0.91, 0.95] | – | – | – | – | 7 [7, 8] | 0.06 | – | 229 | 287 / 8 / 4 | 0.49 | e_grid_edge | 759 | True | e_at_limit |
| TIC371108287.01_pg | T | 2211.8 [1850.2, 2429.8] | 0.92 [0.84, 0.94] | – | – | – | – | 1282 [882, 2035] | 2.51 | – | 228 | 449 / 1 / 0 | 0.31 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 385 | False | not_converged;e_at_limit |
| TIC405687343.01_pg | T | 496.3 [492.8, 499.4] | 0.92 [0.86, 0.94] | – | – | – | – | 1082 [1011, 1218] | 11.21 | – | 227 | 399 / 4 / 3 | 0.46 | e_grid_edge;alias_ambiguous | 1083 | True | e_at_limit |
| TIC146879345.01_pg | T | 71.2 [71.2, 71.3] | 0.18 [0.12, 0.23] | – | – | – | – | 68 [66, 69] | 0.80 | – | 225 | 2919 / – / 8 | 0.33 |  | 2032 | True | clean |
| TIC117549840.01_pg | T | 1520.2 [1310.9, 1750.1] | 0.92 [0.77, 0.94] | – | – | – | – | 39 [24, 62] | 0.05 | – | 225 | 417 / 0 / 7 | 0.42 | alias_ambiguous | 393 | False | not_converged;e_at_limit |
| TIC279692257.01_pg | B | 2482.0 [2217.3, 2767.6] | 0.14 [0.09, 0.19] | 1.88 [1.61, 2.15] | 63 [61, 64] | 103 [100, 105] | 0.77 [0.71, 0.84] | – | – | – | 221 | 2 / 5979 / 4 | 0.20 | beyond_gaia_baseline | 1918 | True | clean |
| TIC220435095.01_gaia | G | 4168.3 [3912.5, 4287.6] | 0.92 [0.86, 0.94] | 27.11 [19.38, 35.83] | 91 [91, 92] | 34 [30, 38] | 102.37 [39.01, 218.25] | – | – | – | 220 | 18 / 3741 / 13 | 0.36 |  | 1218 | True | e_at_limit |
| TIC259470701.01_pg | B | 1406.9 [1390.1, 1424.4] | 0.38 [0.34, 0.42] | 0.50 [0.49, 0.51] | 25 [19, 29] | 93 [81, 101] | 0.17 [0.16, 0.17] | – | – | – | 220 | 15 / 5408 / 1 | 0.24 |  | 2110 | True | clean |
| TIC279692257.01_gaia | G | 2539.8 [2222.1, 2936.8] | 0.15 [0.10, 0.22] | 1.93 [1.64, 2.27] | 63 [61, 65] | 102 [101, 104] | 0.78 [0.72, 0.86] | – | – | – | 220 | 2 / 5811 / 4 | 0.20 | beyond_gaia_baseline | 1595 | True | clean |
| TIC164883253.01_pg | T | 116.5 [116.3, 116.8] | 0.84 [0.72, 0.92] | – | – | – | – | 57 [53, 61] | 0.60 | – | 218 | 291 / – / 0 | 0.38 | alias_ambiguous | 1561 | True | clean |
| TIC197933923.01_gaia | G | 706.4 [705.5, 707.1] | 0.66 [0.65, 0.69] | 3.17 [3.12, 3.23] | 106 [105, 106] | 103 [102, 103] | 0.59 [0.58, 0.60] | 94 [82, 105] | 0.28 | – | 217 | 60 / 19861 / 4 | 0.36 | alias_ambiguous | 2104 | True | clean |
| TIC352954787.01_pg | T | 308.3 [304.8, 310.9] | 0.84 [0.78, 0.89] | – | – | – | – | 1682 [1591, 1768] | 311.88 | – | 216 | 750 / 8 / 1 | 0.75 | e_grid_edge;alias_ambiguous | 780 | True | one_group |
| TIC335265326.01_pg | A | 530.3 [523.9, 535.5] | 0.92 [0.85, 0.94] | – | – | – | – | 532 [452, 610] | 18.33 | – | 216 | 698 / 8 / 3 | 0.42 | e_grid_edge;gaia_acceleration;alias_ambiguous | 477 | False | not_converged;e_at_limit |
| TIC304458680.01_pg | B | 546.0 [544.7, 547.7] | 0.25 [0.22, 0.28] | 1.06 [1.05, 1.08] | 101 [100, 102] | 61 [60, 62] | 0.86 [0.84, 0.88] | – | – | – | 214 | 4 / 5611 / 5 | 0.27 |  | 2149 | True | clean |
| TIC317470793.01_pg | T | 46.9 [46.9, 46.9] | 0.93 [0.90, 0.95] | – | – | – | – | 21 [19, 22] | 0.89 | – | 214 | 319 / 7 / 1 | 0.36 | e_grid_edge | 1844 | True | e_at_limit |
| TIC254039358.01_pg | B | 1360.7 [1347.4, 1374.0] | 0.89 [0.86, 0.93] | 1.99 [1.80, 2.28] | 104 [101, 107] | 57 [54, 61] | 0.24 [0.21, 0.27] | – | 0.61 | 12.8 [11.3, 21.8] | 212 | – / 803 / 1286 | 0.80 |  | 2102 | True | e_at_limit;one_group |
| TIC409056401.01_pg | B | 2361.9 [2142.2, 2548.8] | 0.36 [0.33, 0.39] | 3.84 [3.45, 4.19] | 83 [82, 83] | 111 [110, 113] | 0.06 [0.05, 0.06] | – | – | – | 211 | 0 / 8790 / 0 | 0.26 | beyond_gaia_baseline | 829 | True | clean |
| TIC409056401.01_gaia | G | 3617.7 [3455.5, 3708.3] | 0.48 [0.46, 0.50] | 6.14 [5.75, 6.47] | 84 [83, 84] | 112 [111, 114] | 0.07 [0.07, 0.07] | – | – | – | 211 | 0 / 8769 / 0 | 0.26 | beyond_gaia_baseline | 1436 | True | clean |
| TIC364392434.01_pg | T | 1420.6 [1402.7, 1436.8] | 0.90 [0.77, 0.94] | – | – | – | – | 136 [126, 153] | 0.27 | – | 210 | 296 / 3 / 6 | 0.84 | e_grid_edge | 973 | True | e_at_limit;one_group |
| TIC356199330.01_pg | T | 564.7 [563.1, 566.3] | 0.93 [0.91, 0.95] | – | – | – | – | 72 [67, 77] | 0.35 | – | 209 | 258 / 0 / 15 | 0.24 | e_grid_edge | 1438 | True | e_at_limit |
| TIC364964726.01_pg | A | 104.6 [104.5, 104.7] | 0.22 [0.16, 0.28] | 0.27 [0.26, 0.28] | 61 [58, 63] | 24 [21, 27] | 0.13 [0.12, 0.13] | – | 0.38 | 12.4 [11.0, 13.7] | 209 | 1 / 1085 / 99 | 0.27 |  | 1736 | True | clean |
| TIC270491862.01_pg | T | 85.9 [85.8, 86.0] | 0.93 [0.91, 0.95] | – | – | – | – | 22 [20, 23] | 0.30 | – | 208 | 276 / 2 / 2 | 0.33 | e_grid_edge | 1192 | True | e_at_limit |
| TIC164677806.01_pg | B | 1896.3 [1750.1, 2036.2] | 0.52 [0.48, 0.55] | 0.70 [0.64, 0.76] | 94 [93, 95] | 122 [121, 123] | 0.38 [0.36, 0.40] | – | – | – | 208 | – / 2985 / 0 | 0.18 |  | 1667 | True | clean |
| TIC164677806.01_gaia | G | 2000.6 [1774.7, 2175.7] | 0.53 [0.49, 0.56] | 0.74 [0.65, 0.81] | 94 [93, 95] | 122 [121, 123] | 0.39 [0.36, 0.41] | – | – | – | 207 | – / 2967 / 0 | 0.18 |  | 1425 | True | clean |
| TIC313142195.01_pg | A | 8.3 [8.3, 8.3] | 0.05 [0.03, 0.06] | – | – | – | – | – | 0.79 | 40.2 [39.7, 40.7] | 207 | 2 / 21 / 9684 | 0.29 | gaia_acceleration | 2083 | True | clean |
| TIC370960295.01_pg | B | 285.0 [284.7, 285.4] | 0.47 [0.44, 0.50] | 1.46 [1.42, 1.50] | 52 [50, 55] | 135 [133, 137] | 0.82 [0.79, 0.84] | – | – | – | 206 | 14 / 7946 / 1 | 0.34 |  | 2491 | True | clean |
| TIC371066950.01_pg | T | 85.9 [85.7, 86.0] | 0.32 [0.21, 0.43] | – | – | – | – | 96 [91, 101] | 2.29 | – | 205 | 413 / 1 / 4 | 0.63 |  | 1676 | True | one_group |
| TIC306578324.01_pg | T | 900.6 [894.3, 910.8] | 0.93 [0.90, 0.95] | – | – | – | – | 111 [104, 117] | 0.76 | – | 204 | 260 / 2 / 8 | 0.21 | e_grid_edge | 1106 | True | e_at_limit |
| TIC401889117.01_pg | A | 2128.3 [2113.7, 2136.8] | 0.95 [0.94, 0.95] | 1.09 [0.85, 1.49] | 87 [76, 97] | 24 [16, 34] | 0.08 [0.06, 0.12] | – | 4.65 | 67.7 [62.4, 73.7] | 203 | 24 / 648 / 281 | 0.98 | beyond_gaia_baseline;gaia_acceleration | 882 | True | e_at_limit;one_group |
| TIC253781040.01_pg | B | 621.1 [620.3, 621.9] | 0.34 [0.33, 0.35] | 1.14 [1.13, 1.16] | 164 [161, 167] | 50 [40, 59] | 0.59 [0.59, 0.60] | – | – | – | 203 | 0 / 48115 / 9 | 0.28 |  | 2025 | True | clean |
| TIC370101325.01_pg | T | 3157.3 [3004.8, 3229.5] | 0.25 [0.07, 0.88] | – | – | – | – | 69 [55, 97] | 0.06 | – | 202 | 251 / 5 / 3 | 0.12 | beyond_gaia_baseline | 577 | False | not_converged |
| TIC183469904.01_pg | A | 326.6 [325.7, 327.4] | 0.44 [0.40, 0.48] | 0.38 [0.36, 0.39] | 62 [60, 64] | 146 [144, 149] | 1.33 [1.28, 1.38] | – | 1.12 | 11.3 [9.0, 13.1] | 200 | 2 / 2179 / 28 | 0.29 |  | 2160 | True | clean |
| TIC11002748.01_pg | B | 1264.8 [1256.9, 1272.5] | 0.20 [0.18, 0.22] | 0.88 [0.87, 0.89] | 98 [97, 99] | 19 [18, 19] | 0.88 [0.86, 0.89] | – | – | – | 198 | 12 / 9673 / 1 | 0.18 |  | 1970 | True | clean |
| TIC434479378.01_pg | B | 190.0 [189.6, 190.6] | 0.41 [0.20, 0.63] | 1.79 [1.39, 2.34] | 68 [66, 71] | 38 [35, 42] | 0.56 [0.42, 0.77] | – | – | – | 198 | 4 / 4048 / 2 | 0.39 |  | 1085 | True | clean |
| TIC279314488.01_pg | A | 2754.6 [2534.8, 2850.7] | 0.12 [0.10, 0.15] | 2.44 [1.99, 2.79] | 103 [102, 104] | 160 [158, 162] | 0.59 [0.49, 0.69] | – | – | – | 197 | 23 / 2738 / 16 | 0.21 | beyond_gaia_baseline | 1613 | True | clean |
| TIC230386284.01_pg | T | 730.5 [718.9, 739.9] | 0.91 [0.84, 0.94] | – | – | – | – | 3 [3, 4] | 0.01 | – | 197 | 245 / – / 0 | 0.14 | e_grid_edge | 1782 | True | e_at_limit |
| TIC77320223.01_pg | A | 208.6 [208.0, 209.1] | 0.13 [0.06, 0.20] | 0.44 [0.42, 0.46] | 84 [82, 86] | 3 [1, 7] | 0.53 [0.51, 0.56] | – | 0.73 | 12.5 [10.0, 14.4] | 195 | – / 1063 / 36 | 0.34 |  | 1762 | True | clean |
| TIC123311124.01_pg | T | 512.0 [505.0, 517.2] | 0.89 [0.73, 0.94] | – | – | – | – | 53 [46, 78] | 0.22 | – | 195 | 326 / 3 / 6 | 0.46 |  | 698 | True | e_at_limit |
| TIC299443090.01_pg | B | 386.9 [386.3, 387.5] | 0.88 [0.79, 0.93] | 3.20 [2.46, 4.34] | 48 [39, 57] | 101 [93, 114] | 1.55 [1.06, 2.43] | – | 1000.00 | 3317.6 [1579.7, 6575.2] | 194 | 9 / 5168 / 2996 | 0.36 |  | 1349 | True | e_at_limit |
| TIC434437489.01_pg | B | 708.5 [705.6, 711.9] | 0.06 [0.02, 0.12] | 0.50 [0.48, 0.51] | 74 [73, 75] | 114 [112, 115] | 0.51 [0.49, 0.53] | – | – | – | 194 | 18 / 1804 / 4 | 0.20 |  | 1619 | True | clean |
| TIC67474119.01_pg | T | 83.1 [82.7, 83.2] | 0.92 [0.84, 0.94] | – | – | – | – | 11 [10, 12] | 0.30 | – | 194 | 367 / 6 / 2 | 0.71 | e_grid_edge;alias_ambiguous | 882 | True | e_at_limit;one_group |
| TIC17562290.01_pg | T | 31.4 [31.4, 31.5] | 0.49 [0.37, 0.68] | – | – | – | – | 8 [8, 9] | 0.13 | – | 193 | 342 / 11 / 6 | 0.54 | alias_ambiguous | 1143 | True | one_group |
| TIC199574208.01_pg | T | 617.8 [614.9, 621.6] | 0.90 [0.81, 0.94] | – | – | – | – | 2 [2, 2] | 0.00 | – | 193 | 260 / 1 / 1 | 0.18 | e_grid_edge | 1643 | True | e_at_limit |
| TIC302457456.01_pg | B | 2844.5 [2654.2, 2974.4] | 0.44 [0.38, 0.48] | 2.43 [2.32, 2.51] | 96 [94, 98] | 157 [156, 158] | 0.40 [0.39, 0.41] | – | – | – | 192 | 1 / 11896 / 7 | 0.21 | beyond_gaia_baseline | 1675 | True | clean |
| TIC309528896.01_pg | T | 245.6 [244.8, 246.9] | 0.94 [0.92, 0.95] | – | – | – | – | 103 [97, 108] | 1.90 | – | 190 | 414 / – / 6 | 0.57 | e_grid_edge | 593 | False | not_converged;e_at_limit;one_group |
| TIC353939279.01_pg | T | 655.4 [630.6, 672.5] | 0.89 [0.78, 0.94] | – | – | – | – | 1132 [1074, 1198] | 41.91 | 25.7 [12.7, 85.3] | 190 | 381 / 4 / 59 | 0.76 |  | 1169 | True | e_at_limit;one_group |
| TIC353871287.01_gaia | G | 2407.8 [2323.9, 2474.6] | 0.62 [0.59, 0.66] | 5.55 [5.31, 5.81] | 63 [62, 65] | 162 [161, 164] | 0.60 [0.58, 0.63] | – | – | – | 189 | 23 / 35814 / 18 | 0.39 | e_grid_edge;alias_ambiguous | 1760 | True | clean |
| TIC273778807.01_pg | B | 2481.7 [2292.9, 2654.6] | 0.85 [0.80, 0.92] | 0.96 [0.87, 1.19] | 35 [29, 43] | 98 [78, 121] | 0.47 [0.43, 0.61] | – | – | – | 188 | 14 / 5640 / 1 | 0.25 | e_grid_edge;beyond_gaia_baseline | 1751 | True | e_at_limit |
| TIC353871287.01_pg | B | 2237.9 [2195.3, 2264.2] | 0.61 [0.57, 0.64] | 5.24 [5.04, 5.42] | 65 [64, 67] | 163 [162, 165] | 0.60 [0.58, 0.63] | – | – | – | 188 | 21 / 34573 / 18 | 0.39 | e_grid_edge;alias_ambiguous | 1634 | True | clean |
| TIC471013508.01_pg | A | 2101.8 [1950.0, 2400.8] | 0.36 [0.28, 0.46] | 0.77 [0.73, 0.83] | 78 [76, 79] | 31 [30, 32] | 1.23 [1.20, 1.27] | – | – | – | 187 | 23 / 3650 / 7 | 0.25 | beyond_gaia_baseline | 1050 | True | clean |
| TIC160425283.01_pg | T | 46.7 [46.7, 46.7] | 0.94 [0.92, 0.95] | – | – | – | – | 91 [83, 97] | 6.39 | – | 187 | 238 / 3 / – | 0.49 | e_grid_edge;alias_ambiguous | 1648 | True | e_at_limit |
| TIC163965682.01_gaia | G | 873.2 [867.5, 878.5] | 0.70 [0.65, 0.76] | 0.81 [0.77, 0.87] | 28 [22, 33] | 132 [112, 154] | 0.15 [0.14, 0.16] | – | – | – | 187 | 10 / 1503 / 6 | 0.29 |  | 2072 | True | clean |
| TIC198457457.01_pg | T | 537.6 [530.2, 546.2] | 0.26 [0.07, 0.90] | – | – | – | – | 10 [10, 13] | 0.03 | – | 186 | 233 / 3 / 18 | 0.13 | gaia_acceleration | 759 | True | clean |
| TIC283677584.01_gaia | G | 4247.6 [4170.9, 4953.9] | 0.52 [0.50, 0.54] | 12.85 [10.81, 16.21] | 49 [45, 54] | 18 [15, 21] | 0.60 [0.50, 0.76] | – | – | – | 185 | 11 / 12706 / 2 | 0.25 |  | 463 | False | not_converged |
| TIC369334982.01_pg | B | 2143.0 [1885.6, 2312.1] | 0.25 [0.18, 0.31] | 1.91 [1.64, 2.15] | 101 [100, 102] | 70 [68, 72] | 0.05 [0.05, 0.05] | – | – | – | 185 | 11 / 1617 / 3 | 0.22 |  | 1668 | True | clean |
| TIC198008281.01_pg | A | 138.2 [138.0, 138.3] | 0.37 [0.32, 0.42] | 0.63 [0.61, 0.65] | 126 [124, 129] | 73 [70, 76] | 0.36 [0.35, 0.38] | – | 0.27 | 5.9 [5.5, 6.3] | 184 | – / 1798 / 280 | 0.30 |  | 2176 | True | clean |
| TIC275575030.01_pg | T | 1161.1 [1117.9, 1365.4] | 0.92 [0.87, 0.94] | – | – | – | – | 105 [85, 130] | 0.20 | – | 183 | 335 / 7 / 13 | 0.62 | e_grid_edge;alias_ambiguous | 343 | False | not_converged;e_at_limit;one_group |
| TIC193627658.01_pg | B | 2475.1 [2340.5, 2548.9] | 0.54 [0.50, 0.58] | 1.25 [1.21, 1.29] | 105 [103, 107] | 105 [103, 106] | 0.38 [0.37, 0.39] | – | – | – | 180 | 13 / 3866 / 1 | 0.28 | beyond_gaia_baseline | 1435 | True | clean |
| TIC143234741.01_pg | T | 3641.3 [3343.0, 3817.8] | 0.93 [0.90, 0.94] | – | – | – | – | 427 [378, 503] | 0.76 | – | 180 | 383 / 2 / 4 | 0.48 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 577 | False | not_converged;e_at_limit |
| TIC25226885.01_gaia | G | 3139.1 [2531.5, 3320.7] | 0.37 [0.31, 0.41] | 2.86 [2.28, 3.10] | 94 [93, 94] | 42 [42, 43] | 0.74 [0.67, 0.81] | – | – | – | 179 | 7 / 4107 / 19 | 0.28 |  | 575 | False | not_converged |
| TIC23753424.01_pg | B | 136.9 [136.8, 137.1] | 0.03 [0.01, 0.07] | 0.49 [0.47, 0.50] | 29 [23, 34] | 145 [133, 157] | 0.18 [0.17, 0.18] | – | – | – | 179 | 5 / 2049 / 3 | 0.27 |  | 1898 | True | clean |
| TIC193627658.01_gaia | G | 3680.1 [3277.3, 3939.8] | 0.69 [0.65, 0.72] | 1.59 [1.48, 1.67] | 106 [104, 109] | 106 [105, 108] | 0.37 [0.36, 0.38] | – | – | – | 179 | 12 / 3750 / 1 | 0.28 | beyond_gaia_baseline | 1147 | True | clean |
| TIC350478924.01_pg | T | 394.4 [393.3, 395.9] | 0.92 [0.84, 0.94] | – | – | – | – | 9 [8, 10] | 0.05 | – | 178 | 228 / 3 / 5 | 0.51 | e_grid_edge | 825 | True | e_at_limit;one_group |
| TIC273778807.01_gaia | G | 2455.8 [2299.4, 2636.8] | 0.85 [0.80, 0.92] | 0.96 [0.86, 1.17] | 35 [28, 43] | 98 [80, 121] | 0.47 [0.43, 0.61] | – | – | – | 177 | 13 / 4311 / 1 | 0.25 | e_grid_edge;beyond_gaia_baseline | 1618 | True | e_at_limit |
| TIC382069435.01_pg | T | 562.8 [558.0, 567.6] | 0.54 [0.39, 0.75] | – | – | – | – | 772 [721, 827] | 3.29 | 114.8 [70.2, 197.6] | 176 | 253 / 8 / 39 | 0.91 |  | 1815 | True | one_group |
| TIC284364590.01_gaia | G | 2877.3 [2748.7, 2927.7] | 0.91 [0.64, 0.94] | 5.70 [1.76, 9.53] | 70 [56, 79] | 126 [82, 173] | 2.02 [0.47, 4.63] | – | – | – | 175 | 14 / 3420 / 7 | 0.28 |  | 580 | False | not_converged;e_at_limit |
| TIC376067182.01_pg | B | 27.1 [27.1, 27.2] | 0.88 [0.70, 0.94] | 2.31 [1.76, 2.99] | 95 [91, 100] | 39 [32, 46] | 36.77 [18.41, 78.24] | – | – | – | 173 | 2 / 386 / 12 | 0.33 | gaia_acceleration | 708 | True | e_at_limit |
| TIC182894226.01_pg | T | 100.6 [100.5, 100.7] | 0.83 [0.49, 0.93] | – | – | – | – | 139 [95, 162] | 1.58 | – | 171 | 356 / – / 15 | 0.59 | alias_ambiguous | 751 | True | one_group |
| TIC207384197.01_pg | T | 100.8 [100.7, 100.9] | 0.93 [0.88, 0.94] | – | – | – | – | 20 [18, 21] | 0.23 | – | 171 | 274 / 2 / 5 | 0.47 | e_grid_edge;alias_ambiguous | 1291 | True | e_at_limit |
| TIC288778712.01_pg | T | 242.1 [241.6, 242.6] | 0.93 [0.90, 0.95] | – | – | – | – | 29 [26, 31] | 0.20 | – | 171 | 260 / 1 / 2 | 0.56 | e_grid_edge;alias_ambiguous | 1242 | True | e_at_limit;one_group |
| TIC386437695.01_pg | T | 1252.4 [1182.4, 1301.0] | 0.93 [0.86, 0.94] | – | – | – | – | 1470 [796, 1869] | 7.96 | – | 171 | 1870 / 11 / 5 | 0.45 | e_grid_edge;alias_ambiguous | 434 | False | not_converged;e_at_limit |
| TIC255744818.01_pg | A | 1811.5 [1747.8, 1910.3] | 0.34 [0.31, 0.37] | 1.27 [1.23, 1.33] | 76 [75, 77] | 87 [86, 88] | 0.50 [0.49, 0.51] | – | – | – | 169 | 14 / 5422 / 14 | 0.29 |  | 1000 | True | clean |
| TIC255744818.01_gaia | G | 1816.2 [1746.3, 1913.8] | 0.34 [0.31, 0.37] | 1.28 [1.24, 1.33] | 76 [75, 77] | 87 [85, 88] | 0.50 [0.49, 0.51] | – | – | – | 169 | 14 / 5421 / 14 | 0.29 |  | 1006 | True | clean |
| TIC219882262.01_gaia | G | 2747.2 [2572.5, 2846.0] | 0.93 [0.89, 0.95] | 3.74 [2.55, 4.81] | 82 [77, 85] | 160 [150, 169] | 0.51 [0.34, 0.67] | – | – | – | 167 | 25 / 1183 / 5 | 0.26 |  | 1279 | True | e_at_limit |
| TIC332079835.01_pg | B | 1178.1 [1163.5, 1196.2] | 0.59 [0.51, 0.66] | 0.75 [0.70, 0.83] | 42 [36, 47] | 176 [169, 5] | 1.15 [1.05, 1.29] | – | – | – | 165 | – / 1112 / 2 | 0.31 |  | 2214 | True | clean |
| TIC377055044.01_pg | T | 222.7 [221.8, 223.7] | 0.72 [0.55, 0.89] | – | – | – | – | 29 [26, 32] | 0.12 | – | 164 | 220 / 15 / – | 0.19 | alias_ambiguous | 1640 | True | clean |
| TIC284891601.01_pg | T | 145.5 [145.3, 145.7] | 0.92 [0.86, 0.94] | – | – | – | – | 105 [97, 113] | 2.71 | – | 164 | 211 / 8 / 1 | 0.12 | e_grid_edge | 1328 | True | e_at_limit |
| TIC21827849.01_pg | B | 424.4 [421.4, 427.1] | 0.20 [0.09, 0.30] | 0.55 [0.53, 0.58] | 99 [97, 101] | 90 [88, 93] | 1.34 [1.25, 1.45] | – | – | – | 163 | 1 / 780 / – | 0.30 |  | 1887 | True | clean |
| TIC365069916.01_gaia | G | 3078.2 [2913.6, 3158.1] | 0.92 [0.86, 0.94] | 17.88 [10.83, 24.71] | 93 [92, 95] | 159 [152, 165] | 22.25 [7.09, 52.74] | – | – | – | 162 | – / 1698 / 1 | 0.37 | e_grid_edge | 625 | False | not_converged;e_at_limit |
| TIC59834339.01_pg | A | 396.1 [390.0, 400.8] | 0.88 [0.68, 0.93] | 2.08 [1.29, 2.84] | 75 [69, 80] | 128 [124, 133] | 1.43 [0.75, 2.25] | – | 0.45 | 17.3 [8.9, 30.8] | 162 | 4 / 427 / 274 | 0.54 |  | 543 | False | not_converged;e_at_limit;one_group |
| TIC207496824.01_pg | T | 952.3 [947.1, 957.9] | 0.91 [0.72, 0.94] | – | – | – | – | 30 [27, 45] | 0.14 | – | 160 | 221 / 3 / 2 | 0.33 |  | 479 | False | not_converged;e_at_limit |
| TIC155915231.01_pg | A | 80.4 [80.3, 80.5] | 0.42 [0.33, 0.53] | – | – | – | – | 63 [60, 67] | 0.78 | – | 158 | 347 / 7 / 25 | 0.34 |  | 1844 | True | clean |
| TIC262958558.01_pg | B | 3757.5 [3526.3, 3866.5] | 0.22 [0.14, 0.93] | 2.43 [1.96, 85.68] | 121 [93, 125] | 26 [19, 41] | 0.48 [0.39, 441.81] | – | – | – | 156 | 0 / 1355 / 12 | 0.25 | beyond_gaia_baseline | 396 | False | not_converged |
| TIC389525208.01_gaia | G | 2813.5 [2627.4, 2902.3] | 0.40 [0.26, 0.93] | 3.89 [2.51, 46.54] | 119 [95, 131] | 139 [132, 149] | 0.73 [0.45, 87.17] | – | 0.62 | 5.1 [3.6, 94.1] | 155 | – / 680 / 69 | 0.38 | e_grid_edge | 447 | False | not_converged |
| TIC348897766.01_pg | T | 469.5 [466.1, 475.8] | 0.93 [0.89, 0.95] | – | – | – | – | 10 [9, 11] | 0.08 | – | 154 | 200 / 1 / 0 | 0.14 | e_grid_edge | 492 | False | not_converged;e_at_limit |
| TIC170635351.01_pg | B | 2104.1 [1905.3, 2264.7] | 0.51 [0.44, 0.57] | 1.07 [0.97, 1.15] | 58 [55, 60] | 125 [122, 130] | 0.30 [0.28, 0.31] | – | – | – | 153 | – / 2043 / 0 | 0.22 | longer_than_data | 1693 | True | clean |
| TIC273571987.01_pg | A | 657.2 [652.8, 662.3] | 0.47 [0.40, 0.55] | 1.26 [1.20, 1.33] | 96 [93, 98] | 164 [162, 167] | 0.22 [0.21, 0.23] | – | – | – | 153 | 23 / 637 / – | 0.24 |  | 2085 | True | clean |
| TIC170635351.01_gaia | G | 2190.6 [1956.9, 2417.0] | 0.53 [0.46, 0.59] | 1.11 [1.00, 1.21] | 59 [55, 61] | 126 [122, 130] | 0.30 [0.29, 0.32] | – | – | – | 152 | – / 2010 / 0 | 0.22 | longer_than_data | 1834 | True | clean |
| TIC167086201.01_gaia | G | 4563.1 [4438.8, 4648.7] | 0.88 [0.73, 0.94] | 72.98 [33.28, 125.43] | 95 [93, 99] | 38 [36, 40] | 58.95 [7.20, 269.36] | – | – | – | 152 | 6 / 5223 / 3 | 0.43 | e_grid_edge | 1144 | True | e_at_limit |
| TIC233731070.01_pg | T | 1266.0 [1231.7, 1308.5] | 0.81 [0.59, 0.93] | – | – | – | – | 501 [460, 548] | 1.06 | – | 152 | 199 / 13 / 3 | 0.14 |  | 1436 | True | clean |
| TIC219164808.01_pg | B | 469.8 [468.7, 471.2] | 0.91 [0.80, 0.94] | 0.85 [0.60, 1.02] | 45 [29, 52] | 51 [33, 62] | 0.75 [0.50, 0.93] | – | – | – | 151 | 4 / 909 / 1 | 0.27 |  | 1602 | True | e_at_limit |
| TIC142409400.01_pg | T | 2283.2 [2025.7, 2360.4] | 0.93 [0.86, 0.95] | – | – | – | – | 130 [73, 240] | 0.10 | – | 151 | 346 / 3 / 1 | 0.80 | e_grid_edge;alias_ambiguous | 336 | False | not_converged;e_at_limit;one_group |
| TIC260708271.01_pg | T | 947.5 [940.2, 960.0] | 0.94 [0.90, 0.95] | – | – | – | – | 33 [30, 35] | 0.08 | – | 150 | 196 / 1 / 1 | 0.22 | e_grid_edge;alias_ambiguous | 1013 | True | e_at_limit |
| TIC13345143.01_pg | T | 524.7 [497.8, 543.9] | 0.93 [0.88, 0.95] | – | – | – | – | 59 [51, 73] | 0.26 | – | 150 | 260 / 4 / 15 | 0.47 | e_grid_edge;alias_ambiguous | 377 | False | not_converged;e_at_limit |
| TIC88118399.01_pg | B | 57.7 [57.5, 58.4] | 0.82 [0.65, 0.93] | – | – | – | – | – | 208.54 | 585.2 [230.3, 2227.4] | 149 | 17 / 21 / 1412807931 | 0.28 |  | 345 | False | not_converged |
| TIC25195864.01_pg | T | 6.4 [6.4, 6.4] | 0.22 [0.08, 0.41] | – | – | – | – | 16 [15, 17] | 1.24 | – | 149 | 198 / 7 / 1 | 0.32 |  | 1990 | True | clean |
| TIC326815804.01_pg | B | 512.9 [510.0, 516.0] | 0.07 [0.02, 0.14] | 0.26 [0.25, 0.27] | 81 [79, 83] | 113 [111, 115] | 4.31 [4.07, 4.55] | – | – | – | 148 | 2 / 665 / – | 0.14 |  | 1739 | True | clean |
| TIC179034615.01_pg | B | 1651.2 [1516.1, 1830.9] | 0.22 [0.08, 0.42] | 0.29 [0.27, 0.31] | 88 [82, 94] | 87 [81, 92] | 8.82 [7.25, 11.14] | – | – | – | 143 | 1 / 354 / – | 0.34 |  | 1396 | True | clean |
| TIC36729364.01_pg | B | 760.8 [749.3, 773.7] | 0.53 [0.45, 0.61] | 0.89 [0.87, 0.94] | 86 [85, 87] | 33 [32, 34] | 0.34 [0.32, 0.36] | – | – | – | 142 | 3 / 4892 / 7 | 0.40 |  | 973 | True | clean |
| TIC409900613.01_pg | B | 104.1 [104.0, 104.3] | 0.12 [0.04, 0.22] | 0.78 [0.75, 0.82] | 100 [98, 102] | 125 [123, 127] | 0.10 [0.09, 0.10] | – | – | – | 142 | 2 / 738 / – | 0.17 |  | 1969 | True | clean |
| TIC274700641.01_pg | B | 1030.3 [1016.8, 1043.6] | 0.28 [0.18, 0.37] | 0.77 [0.72, 0.83] | 96 [93, 99] | 51 [49, 54] | 0.78 [0.71, 0.87] | – | – | – | 142 | 1 / 1546 / 5 | 0.24 |  | 2074 | True | clean |
| TIC164375251.01_pg | T | 101.8 [101.8, 101.9] | 0.93 [0.88, 0.95] | – | – | – | – | 14 [13, 15] | 0.16 | – | 141 | 218 / 5 / 19 | 0.54 | e_grid_edge;alias_ambiguous | 1316 | True | e_at_limit;one_group |
| TIC399814051.01_pg | B | 2496.5 [2395.1, 2530.3] | 0.94 [0.91, 0.95] | 1.70 [1.49, 1.88] | 38 [30, 45] | 6 [158, 27] | 0.89 [0.75, 1.01] | – | – | – | 140 | 7 / 2252 / 1 | 0.28 | e_grid_edge;beyond_gaia_baseline | 704 | True | e_at_limit |
| TIC228760807.01_gaia | G | 18.3 [18.3, 18.3] | 0.03 [0.01, 0.05] | – | – | – | – | – | 0.13 | 7.1 [6.9, 7.3] | 139 | 6 / – / 2047 | 0.28 | e_grid_edge;alias_ambiguous | 2021 | True | clean |
| TIC296672022.01_gaia | G | 2521.5 [2420.9, 2564.3] | 0.92 [0.86, 0.94] | 4.21 [2.66, 5.35] | 86 [84, 87] | 3 [175, 11] | 0.87 [0.50, 1.19] | – | – | – | 138 | – / 401 / 23 | 0.47 | alias_ambiguous | 1031 | True | e_at_limit |
| TIC200282468.01_pg | B | 1868.2 [1632.0, 2234.7] | 0.93 [0.91, 0.95] | 4.84 [3.97, 5.93] | 61 [54, 66] | 1 [172, 19] | 0.39 [0.31, 0.47] | – | 28.74 | 136.0 [94.3, 221.6] | 138 | 0 / 2189 / 149 | 0.73 | e_grid_edge | 462 | False | not_converged;e_at_limit;one_group |
| TIC140288359.01_pg | A | 216.5 [216.0, 217.0] | 0.27 [0.19, 0.35] | 1.39 [1.31, 1.50] | 120 [116, 124] | 177 [172, 4] | 0.70 [0.65, 0.77] | – | 0.56 | 7.0 [6.4, 7.7] | 138 | 2 / 1073 / 166 | 0.37 |  | 2175 | True | clean |
| TIC214198381.01_pg | B | 1441.5 [1408.9, 1483.4] | 0.19 [0.09, 0.27] | 0.63 [0.62, 0.65] | 95 [94, 97] | 27 [26, 28] | 0.53 [0.51, 0.56] | – | – | – | 138 | – / 2468 / 2 | 0.32 |  | 1998 | True | clean |
| TIC214198381.01_gaia | G | 1446.3 [1412.5, 1486.0] | 0.20 [0.09, 0.28] | 0.63 [0.62, 0.65] | 96 [94, 97] | 27 [26, 28] | 0.53 [0.51, 0.56] | – | – | – | 138 | – / 2468 / 2 | 0.32 |  | 1978 | True | clean |
| TIC67686223.01_gaia | G | 929.1 [926.0, 932.2] | 0.14 [0.12, 0.17] | 1.32 [1.30, 1.35] | 19 [15, 23] | 11 [171, 29] | 0.39 [0.38, 0.40] | – | – | – | 137 | 10 / 11854 / 1 | 0.22 | alias_ambiguous | 1654 | True | clean |
| TIC160585813.01_pg | T | 2569.2 [2465.3, 2618.7] | 0.93 [0.89, 0.95] | – | – | – | – | 70 [64, 76] | 0.17 | – | 136 | 192 / 1 / 1 | 0.21 | e_grid_edge;beyond_gaia_baseline | 1068 | True | e_at_limit |
| TIC146539195.01_pg | B | 855.4 [801.0, 864.7] | 0.95 [0.91, 0.95] | 1.62 [1.29, 1.85] | 78 [71, 83] | 114 [106, 123] | 0.03 [0.03, 0.04] | – | 7.20 | 127.2 [35.4, 144.8] | 136 | – / 177 / 150 | 0.97 | e_grid_edge | 485 | False | not_converged;e_at_limit;one_group |
| TIC388843945.01_pg | B | 2718.9 [2473.4, 2832.4] | 0.28 [0.21, 0.36] | 10.04 [8.47, 11.88] | 88 [86, 91] | 158 [157, 161] | 0.71 [0.61, 0.86] | – | – | – | 135 | 8 / 1053 / 1 | 0.31 | beyond_gaia_baseline | 1183 | True | clean |
| TIC61730680.01_pg | A | 1072.9 [1033.2, 1176.0] | 0.92 [0.86, 0.94] | – | – | – | – | 449 [312, 734] | 2.58 | – | 135 | 189 / 14 / 22 | 0.59 | e_grid_edge;alias_ambiguous | 461 | False | not_converged;e_at_limit;one_group |
| TIC380117288.01_pg | T | 144.6 [144.1, 145.0] | 0.87 [0.56, 0.94] | – | – | – | – | 144 [116, 200] | 1.36 | – | 134 | 225 / 7 / 9 | 0.55 | alias_ambiguous | 684 | True | e_at_limit;one_group |
| TIC349294422.01_pg | T | 555.8 [494.3, 587.8] | 0.89 [0.73, 0.94] | – | – | – | – | 65 [48, 78] | 0.17 | 951.5 [289.9, 2580.1] | 134 | 173 / 5 / 37 | 0.59 | alias_ambiguous | 353 | False | not_converged;e_at_limit;one_group |
| TIC424508303.01_pg | A | 1063.5 [1054.5, 1078.4] | 0.91 [0.85, 0.94] | 3.96 [3.06, 4.73] | 88 [86, 90] | 30 [26, 33] | 2.35 [1.71, 2.94] | – | – | – | 132 | 24 / 529 / 2 | 0.25 | e_grid_edge | 1623 | True | e_at_limit |
| TIC441732151.01_gaia | G | 516.9 [515.4, 518.7] | 0.12 [0.05, 0.18] | 0.80 [0.78, 0.83] | 49 [47, 52] | 144 [140, 146] | 0.19 [0.18, 0.20] | – | – | – | 131 | 2 / 1641 / 4 | 0.19 |  | 1913 | True | clean |
| TIC452786194.01_pg | B | 1008.1 [986.0, 1028.6] | 0.76 [0.69, 0.91] | 1.77 [1.59, 2.67] | 137 [125, 142] | 64 [45, 79] | 0.66 [0.58, 1.09] | – | – | – | 130 | 3 / 3188 / 12 | 0.25 | e_grid_edge;alias_ambiguous | 1041 | True | clean |
| TIC120826084.01_pg | T | 243.1 [241.7, 244.9] | 0.84 [0.14, 0.93] | – | – | – | – | 11686 [7844, 14867] | 1000.00 | – | 130 | 437 / 1 / 2 | 0.37 | alias_ambiguous | 554 | False | not_converged |
| TIC374265995.01_pg | T | 67.1 [67.0, 67.2] | 0.19 [0.06, 0.36] | – | – | – | – | 17 [15, 18] | 0.17 | – | 129 | 198 / 8 / 5 | 0.48 | alias_ambiguous | 1575 | True | clean |
| TIC219699532.01_gaia | G | 899.2 [893.6, 904.7] | 0.67 [0.62, 0.73] | 2.11 [2.04, 2.19] | 46 [39, 51] | 36 [31, 41] | 0.40 [0.38, 0.41] | – | – | – | 129 | 11 / 5086 / – | 0.25 | alias_ambiguous | 2110 | True | clean |
| TIC279254042.01_gaia | G | 126.6 [126.4, 126.7] | 0.11 [0.03, 0.21] | 0.29 [0.27, 0.30] | 129 [124, 134] | 45 [40, 51] | 0.13 [0.13, 0.14] | – | – | – | 128 | 2 / 978 / 1 | 0.30 |  | 1885 | True | clean |
| TIC202490797.01_pg | T | 585.8 [579.7, 592.4] | 0.86 [0.62, 0.94] | – | – | – | – | 573 [527, 626] | 6.93 | – | 128 | 248 / 2 / 10 | 0.37 |  | 1161 | True | e_at_limit |
| TIC256516208.01_pg | T | 2636.1 [2486.7, 2776.0] | 0.93 [0.87, 0.95] | – | – | – | – | 67599 [50592, 80585] | 1000.00 | – | 127 | 256 / 6 / 2 | 0.15 | beyond_gaia_baseline | 791 | True | e_at_limit |
| TIC13968858.01_pg | A | 291.9 [290.7, 293.1] | 0.83 [0.62, 0.93] | 0.50 [0.39, 0.64] | 86 [84, 88] | 152 [149, 155] | 4.10 [2.77, 6.35] | – | – | – | 127 | 19 / 744 / – | 0.21 |  | 1363 | True | clean |
| TIC140346195.01_pg | A | 60.6 [60.6, 60.7] | 0.75 [0.68, 0.86] | 0.35 [0.32, 0.40] | 70 [57, 79] | 118 [109, 130] | 0.45 [0.40, 0.52] | – | 2.00 | 57.3 [50.4, 94.2] | 127 | – / 182 / 2436 | 0.49 |  | 1365 | True | clean |
| TIC233043818.01_pg | T | 32.9 [32.9, 32.9] | 0.53 [0.40, 0.65] | – | – | – | – | 10 [10, 11] | 0.19 | – | 126 | 228 / 5 / 3 | 0.55 | alias_ambiguous | 1940 | True | one_group |
| TIC339752629.01_pg | A | 61.8 [61.6, 62.0] | 0.66 [0.23, 0.92] | – | – | – | – | 111 [91, 142] | 2.13 | 6.7 [4.1, 127.2] | 125 | 166 / – / 95 | 0.56 | alias_ambiguous | 492 | False | not_converged;one_group |
| TIC188630094.01_pg | T | 132.3 [131.9, 132.8] | 0.30 [0.12, 0.49] | – | – | – | – | 76 [70, 83] | 0.70 | – | 125 | 193 / 11 / 7 | 0.31 |  | 1837 | True | clean |
| TIC169573910.01_gaia | G | 338.3 [337.0, 339.8] | 0.61 [0.55, 0.66] | 0.81 [0.77, 0.87] | 133 [130, 138] | 108 [101, 116] | 1.17 [1.10, 1.24] | – | 0.78 | 8.6 [7.2, 10.3] | 125 | 12 / 801 / 41 | 0.39 |  | 1764 | True | clean |
| TIC423387084.01_gaia | G | 3155.2 [2991.2, 3222.7] | 0.93 [0.89, 0.95] | 57.90 [38.09, 73.71] | 85 [83, 86] | 114 [108, 120] | 565.07 [185.74, 1000.00] | – | – | – | 124 | 6 / 8126 / 1 | 0.22 | alias_ambiguous | 586 | False | not_converged;e_at_limit |
| TIC301909087.01_pg | T | 1071.5 [1005.0, 1106.5] | 0.91 [0.79, 0.94] | – | – | – | – | 67046 [58605, 69610] | 1000.00 | 1029.8 [228.4, 2039.6] | 123 | 6745 / 3 / 31 | 0.71 | alias_ambiguous | 380 | False | not_converged;e_at_limit;one_group |
| TIC301063488.01_gaia | G | 73.3 [73.2, 73.3] | 0.19 [0.14, 0.23] | – | – | – | – | – | 2.07 | 36.6 [35.1, 38.1] | 122 | – / – / 668 | 0.26 | nan | 2080 | True | clean |
| TIC303441920.01_pg | A | 489.8 [487.3, 492.3] | 0.86 [0.78, 0.92] | 1.00 [0.81, 1.35] | 139 [127, 147] | 49 [18, 64] | 1.63 [1.28, 2.37] | – | – | – | 121 | 20 / 1625 / 5 | 0.20 |  | 2175 | True | e_at_limit |
| TIC23139612.01_pg | T | 18.7 [18.6, 18.8] | 0.64 [0.47, 0.84] | – | – | – | – | 9 [9, 10] | 0.23 | – | 120 | 297 / 15 / 1 | 1.00 | e_grid_edge;alias_ambiguous | 1337 | True | one_group |
| TIC177118177.01_pg | A | 1363.9 [1332.0, 1414.3] | 0.15 [0.07, 0.22] | 0.64 [0.61, 0.66] | 81 [79, 84] | 8 [6, 10] | 0.71 [0.68, 0.75] | – | – | – | 120 | 20 / 1295 / 6 | 0.25 |  | 1827 | True | clean |
| TIC238742795.01_pg | A | 870.8 [863.8, 876.9] | 0.36 [0.30, 0.40] | – | – | – | – | 488 [326, 648] | 1.95 | 17.9 [17.1, 18.9] | 119 | 138 / – / 661 | 0.50 |  | 2002 | True | clean |
| TIC22481474.01_pg | T | 482.8 [480.8, 484.5] | 0.89 [0.64, 0.94] | 18.21 [9.40, 31.42] | 95 [91, 100] | 158 [155, 161] | 6.81 [1.81, 33.43] | 234 [188, 286] | 0.60 | – | 119 | 149 / 68 / – | 0.62 | alias_ambiguous | 523 | False | not_converged;e_at_limit;one_group |
| TIC390661644.01_pg | A | 1129.7 [1109.0, 1149.7] | 0.08 [0.02, 0.16] | 0.94 [0.89, 0.97] | 125 [121, 128] | 106 [102, 112] | 1.71 [1.55, 1.90] | – | – | – | 119 | 0 / 708 / 25 | 0.46 |  | 1908 | True | clean |
| TIC90911675.01_gaia | G | 2367.6 [1975.3, 2785.6] | 0.76 [0.67, 0.90] | 0.52 [0.42, 0.62] | 48 [38, 55] | 66 [54, 89] | 0.36 [0.32, 0.44] | – | – | – | 118 | 21 / 636 / 3 | 0.32 | beyond_gaia_baseline | 974 | True | clean |
| TIC280206394.01_pg | B | 1772.1 [1549.6, 2245.5] | 0.61 [0.45, 0.89] | 0.24 [0.19, 0.29] | 92 [88, 97] | 42 [39, 46] | 0.02 [0.02, 0.02] | – | – | – | 118 | – / 320 / 15 | 0.28 |  | 516 | False | not_converged |
| TIC280206394.01_gaia | G | 1589.6 [1538.2, 1767.3] | 0.78 [0.52, 0.93] | 0.21 [0.18, 0.27] | 92 [88, 97] | 41 [38, 44] | 0.02 [0.01, 0.02] | – | – | – | 118 | – / 320 / 14 | 0.28 |  | 863 | True | clean |
| TIC90911675.01_pg | A | 2697.7 [2164.2, 3060.9] | 0.72 [0.64, 0.83] | 0.56 [0.46, 0.66] | 51 [44, 57] | 61 [51, 71] | 0.37 [0.32, 0.43] | – | – | – | 118 | 19 / 632 / 3 | 0.32 | beyond_gaia_baseline | 1070 | True | clean |
| TIC376606423.01_pg | B | 22.6 [22.6, 22.6] | 0.12 [0.10, 0.14] | – | – | – | – | – | 0.59 | 24.4 [23.9, 24.8] | 117 | 0 / – / 4715 | 0.31 |  | 2170 | True | clean |
| TIC161287859.01_pg | T | 2.9 [2.9, 2.9] | 0.27 [0.10, 0.68] | – | – | – | – | 131 [120, 141] | 339.88 | – | 115 | 198 / 14 / 0 | 0.22 |  | 1082 | True | clean |
| TIC198109209.01_gaia | G | 2292.8 [2237.2, 2330.5] | 0.83 [0.73, 0.92] | 1.22 [0.99, 1.68] | 93 [91, 95] | 76 [73, 78] | 0.41 [0.33, 0.60] | – | – | – | 115 | 7 / 1256 / 1 | 0.22 |  | 923 | True | clean |
| TIC198109209.01_pg | B | 1880.6 [1737.2, 2028.6] | 0.81 [0.65, 0.91] | 1.06 [0.81, 1.56] | 93 [91, 95] | 75 [72, 78] | 0.41 [0.31, 0.63] | – | – | – | 114 | 8 / 1235 / 1 | 0.22 |  | 1455 | True | clean |
| TIC153834085.01_gaia | G | 39.7 [39.7, 39.7] | 0.73 [0.72, 0.74] | 0.08 [0.07, 0.09] | 94 [87, 100] | 38 [30, 48] | 0.07 [0.06, 0.08] | – | 0.87 | 44.0 [43.1, 44.9] | 112 | 1 / 32 / 2677 | 0.34 |  | 2463 | True | clean |
| TIC233233639.01_pg | T | 694.2 [682.7, 709.0] | 0.88 [0.70, 0.94] | – | – | – | – | 22 [20, 25] | 0.08 | – | 111 | 155 / 2 / 2 | 0.19 | gaia_acceleration | 1283 | True | e_at_limit |
| TIC357372327.01_pg | T | 749.2 [739.5, 756.7] | 0.94 [0.91, 0.95] | – | – | – | – | 29 [24, 139] | 0.15 | – | 110 | 173 / 4 / 6 | 0.72 | e_grid_edge;alias_ambiguous | 334 | False | not_converged;e_at_limit;one_group |
| TIC270622440.01_pg | B | 20.2 [20.2, 20.2] | 0.61 [0.20, 0.91] | 0.26 [0.21, 0.46] | 38 [27, 50] | 77 [24, 119] | 1.73 [1.34, 3.42] | – | – | – | 110 | 1 / 385 / 7 | 0.30 |  | 1319 | True | clean |
| TIC204327008.01_pg | T | 160.2 [158.2, 161.3] | 0.59 [0.42, 0.79] | – | – | – | – | 71 [52, 85] | 0.47 | – | 109 | 188 / 6 / 8 | 0.46 | alias_ambiguous | 519 | False | not_converged |
| TIC319606464.01_pg | B | 298.0 [296.8, 298.9] | 0.52 [0.37, 0.65] | 0.51 [0.45, 0.58] | 96 [94, 98] | 112 [109, 114] | 1.02 [0.87, 1.24] | – | – | – | 109 | 1 / 419 / – | 0.23 |  | 2182 | True | clean |
| TIC352979549.01_pg | T | 984.2 [958.8, 1109.0] | 0.92 [0.82, 0.94] | – | – | – | – | 4 [3, 6] | 0.02 | 46.6 [23.6, 112.5] | 109 | 143 / 2 / 30 | 0.53 |  | 473 | False | not_converged;e_at_limit;one_group |
| TIC255682622.01_pg | T | 518.1 [513.4, 548.2] | 0.01 [0.00, 0.15] | – | – | – | – | 32303 [24459, 38919] | 1000.00 | – | 107 | 168 / 4 / 4 | 0.49 | alias_ambiguous | 481 | False | not_converged |
| TIC427385758.01_pg | B | 1064.8 [1045.2, 1084.3] | 0.92 [0.83, 0.94] | 1.00 [0.76, 1.33] | 92 [87, 96] | 33 [30, 37] | 2.51 [1.79, 3.71] | – | – | – | 106 | 3 / 549 / 4 | 0.52 |  | 976 | True | e_at_limit;one_group |
| TIC126637765.01_pg | T | 110.7 [110.5, 110.9] | 0.92 [0.81, 0.94] | – | – | – | – | 236 [175, 294] | 4.48 | – | 105 | 152 / 7 / 2 | 0.78 | alias_ambiguous | 478 | False | not_converged;e_at_limit;one_group |
| TIC121119758.01_pg | T | 517.0 [510.8, 519.7] | 0.92 [0.83, 0.94] | – | – | – | – | 729 [588, 852] | 27.45 | 71.7 [28.1, 120.7] | 105 | 220 / 18 / 32 | 0.47 | e_grid_edge;alias_ambiguous | 784 | True | e_at_limit |
| TIC135244338.01_pg | T | 244.3 [243.3, 245.3] | 0.23 [0.06, 0.78] | – | – | – | – | 236 [195, 368] | 1.64 | – | 105 | 158 / – / 1 | 0.59 | alias_ambiguous | 1130 | True | one_group |
| TIC166606391.01_pg | T | 76.9 [76.8, 77.1] | 0.38 [0.09, 0.82] | – | – | – | – | 285 [258, 325] | 7.14 | – | 105 | 235 / 13 / – | 0.39 | alias_ambiguous | 1614 | True | clean |
| TIC158329676.01_pg | T | 146.6 [146.4, 146.9] | 0.69 [0.54, 0.80] | – | – | – | – | 55 [51, 63] | 0.49 | – | 105 | 260 / – / 15 | 0.70 |  | 1471 | True | one_group |
| TIC16805617.01_gaia | G | 2399.7 [2305.5, 2455.9] | 0.92 [0.82, 0.94] | 1.73 [0.94, 2.60] | 86 [79, 91] | 53 [41, 69] | 0.02 [0.01, 0.03] | – | – | – | 104 | – / 512 / 11 | 0.26 |  | 889 | True | e_at_limit |
| TIC265274458.01_pg | B | 57.5 [57.4, 57.6] | 0.15 [0.04, 0.29] | 0.13 [0.12, 0.14] | 88 [85, 91] | 105 [102, 108] | 0.98 [0.90, 1.07] | – | – | – | 103 | 6 / 296 / 10 | 0.26 |  | 1645 | True | clean |
| TIC322078735.01_pg | B | 768.5 [762.5, 778.0] | 0.70 [0.54, 0.88] | 0.68 [0.60, 0.99] | 34 [24, 47] | 163 [111, 13] | 13.47 [11.27, 19.52] | – | – | – | 103 | 14 / 364 / 0 | 0.16 |  | 1756 | True | clean |
| TIC85585153.01_pg | T | 421.2 [406.6, 432.4] | 0.93 [0.87, 0.94] | – | – | – | – | 65 [18, 90] | 0.36 | – | 103 | 163 / 18 / 3 | 0.92 | e_grid_edge;alias_ambiguous | 317 | False | not_converged;e_at_limit;one_group |
| TIC312102715.01_pg | B | 762.1 [744.2, 777.3] | 0.81 [0.61, 0.92] | 0.45 [0.34, 0.71] | 139 [125, 152] | 98 [69, 137] | 0.34 [0.25, 0.56] | – | – | – | 103 | 2 / 618 / – | 0.24 | e_grid_edge;alias_ambiguous | 1626 | True | clean |
| TIC328350926.01_pg | B | 24.8 [24.8, 24.8] | 0.93 [0.88, 0.94] | 3.00 [2.72, 3.36] | 79 [74, 84] | 62 [58, 66] | 6.84 [5.52, 8.85] | – | – | – | 102 | 0 / 387 / 3 | 0.32 | e_grid_edge | 1258 | True | e_at_limit |
| TIC301160638.01_pg | B | 82.5 [82.0, 82.6] | 0.92 [0.83, 0.94] | 0.12 [0.10, 0.14] | 90 [77, 102] | 110 [102, 119] | 0.09 [0.07, 0.11] | – | – | – | 102 | – / 201 / 13 | 0.38 | e_grid_edge | 739 | True | e_at_limit |
| TIC165618747.01_gaia | G | 634.2 [630.8, 636.7] | 0.87 [0.74, 0.93] | 0.70 [0.61, 0.79] | 45 [36, 52] | 174 [165, 16] | 0.86 [0.73, 1.01] | – | – | – | 102 | 5 / 702 / 9 | 0.32 | e_grid_edge | 1634 | True | e_at_limit |
| TIC191965113.01_gaia | G | 1958.4 [1786.2, 2026.3] | 0.90 [0.71, 0.94] | 0.65 [0.29, 1.15] | 100 [95, 106] | 70 [57, 80] | 0.30 [0.13, 0.54] | – | – | – | 101 | – / 414 / 0 | 0.35 | e_grid_edge;alias_ambiguous | 837 | True | e_at_limit |
| TIC156215585.01_pg | B | 18.3 [18.3, 18.3] | 0.88 [0.70, 0.94] | 1.53 [1.23, 1.92] | 89 [84, 95] | 52 [46, 58] | 44.01 [25.17, 81.68] | – | – | – | 99 | 0 / 327 / 1 | 0.35 |  | 955 | True | e_at_limit |
| TIC16728252.01_pg | B | 1551.6 [1538.9, 1560.5] | 0.93 [0.89, 0.95] | 1.67 [1.31, 1.92] | 64 [58, 67] | 115 [108, 120] | 5.27 [3.73, 6.55] | – | – | – | 99 | 1 / 386 / 0 | 0.24 |  | 1382 | True | e_at_limit |
| TIC57232909.01_pg | B | 100.2 [99.8, 100.6] | 0.92 [0.80, 0.94] | 3.10 [2.07, 3.86] | 71 [63, 75] | 153 [144, 161] | 2.62 [1.46, 3.69] | – | – | – | 99 | 8 / 301 / 0 | 0.43 | e_grid_edge | 648 | True | e_at_limit |
| TIC193635719.01_pg | T | 5.1 [5.1, 5.1] | 0.42 [0.21, 0.77] | – | – | – | – | 13 [12, 15] | 1.15 | – | 99 | 150 / 3 / 3 | 0.53 | alias_ambiguous | 1625 | True | one_group |
| TIC228760807.01_pg | T | 371.8 [368.7, 378.1] | 0.88 [0.70, 0.93] | – | – | – | – | 780 [402, 1194] | 9.07 | – | 98 | 175 / – / 0 | 0.93 | e_grid_edge;alias_ambiguous | 460 | False | not_converged;e_at_limit;one_group |
| TIC136879755.01_pg | T | 718.9 [710.5, 726.1] | 0.93 [0.88, 0.94] | – | – | – | – | 40 [31, 48] | 0.06 | 159.6 [98.7, 270.6] | 98 | 138 / 7 / 48 | 0.66 | e_grid_edge;alias_ambiguous | 1114 | True | e_at_limit;one_group |
| TIC57963765.01_gaia | G | 789.4 [783.9, 796.1] | 0.85 [0.23, 0.94] | 1.14 [0.66, 1.43] | 83 [80, 85] | 49 [47, 52] | 0.50 [0.27, 0.65] | – | – | – | 98 | 6 / 897 / 0 | 0.38 | p1_harmonic;e_grid_edge;alias_ambiguous | 675 | True | clean |
| TIC199688472.01_pg | B | 1450.1 [1423.9, 1478.8] | 0.32 [0.27, 0.36] | – | – | – | – | – | 0.60 | 6.6 [6.3, 6.9] | 95 | 1 / – / 879 | 0.46 | alias_ambiguous | 2028 | True | clean |
| TIC308457026.01_pg | T | 24.2 [24.2, 24.2] | 0.64 [0.41, 0.91] | – | – | – | – | 8 [7, 9] | 0.21 | – | 94 | 136 / 4 / 22 | 0.23 | alias_ambiguous | 1006 | True | clean |
| TIC270665642.01_pg | T | 209.1 [208.2, 210.1] | 0.68 [0.57, 0.83] | – | – | – | – | 86 [78, 97] | 0.92 | – | 94 | 156 / 9 / 4 | 0.37 |  | 1678 | True | clean |
| TIC327121759.01_gaia | G | 2369.4 [2295.8, 2403.7] | 0.93 [0.88, 0.95] | 2.10 [1.36, 2.90] | 99 [96, 104] | 6 [177, 22] | 1.17 [0.68, 1.79] | – | – | – | 93 | 3 / 292 / 2 | 0.26 | gaia_scan_alias | 780 | True | e_at_limit |
| TIC198410119.01_pg | T | 311.9 [310.2, 313.4] | 0.46 [0.16, 0.75] | – | – | – | – | 43 [39, 47] | 0.15 | – | 93 | 136 / 2 / 0 | 0.20 |  | 1712 | True | clean |
| TIC445181450.01_pg | T | 558.1 [550.6, 565.8] | 0.91 [0.79, 0.94] | – | – | – | – | 2623 [1858, 3567] | 98.51 | 73.0 [36.4, 187.9] | 92 | 492 / 8 / 49 | 0.61 | e_grid_edge;gaia_acceleration;alias_ambiguous | 832 | True | e_at_limit;one_group |
| TIC258923466.01_pg | T | 543.5 [537.1, 549.9] | 0.93 [0.90, 0.95] | – | – | – | – | 84 [77, 92] | 0.60 | – | 90 | 140 / 5 / 1 | 0.12 | e_grid_edge;gaia_acceleration | 788 | True | e_at_limit |
| TIC365034219.01_pg | T | 319.8 [315.0, 325.3] | 0.44 [0.19, 0.62] | – | – | – | – | 118 [102, 135] | 0.51 | – | 90 | 131 / 10 / 10 | 0.62 |  | 907 | True | one_group |
| TIC342332827.01_pg | B | 960.2 [947.4, 973.8] | 0.26 [0.13, 0.43] | 0.33 [0.30, 0.36] | 103 [99, 107] | 111 [108, 115] | 1.26 [1.12, 1.43] | – | – | – | 89 | 7 / 487 / – | 0.38 |  | 1586 | True | clean |
| TIC353894978.01_pg | T | 311.8 [310.3, 313.5] | 0.91 [0.78, 0.94] | – | – | – | – | 14 [13, 15] | 0.13 | – | 88 | 133 / 12 / 0 | 0.13 | e_grid_edge | 996 | True | e_at_limit |
| TIC160697480.01_gaia | G | 352.2 [345.9, 360.9] | 0.73 [0.24, 0.92] | 0.69 [0.51, 1.15] | 73 [66, 79] | 163 [132, 48] | 0.89 [0.62, 1.77] | – | – | – | 88 | – / 1271 / – | 0.70 | nan | 423 | False | not_converged;one_group |
| TIC32050581.01_pg | T | 192.9 [192.4, 193.4] | 0.92 [0.84, 0.94] | – | – | – | – | 173 [155, 189] | 1.16 | – | 88 | 134 / 14 / 5 | 0.21 | e_grid_edge | 921 | True | e_at_limit |
| TIC425206121.01_pg | B | 110.8 [107.4, 116.3] | 0.91 [0.72, 0.94] | – | – | – | – | – | 1.35 | 54.8 [10.9, 273.5] | 87 | – / 22 / 592642 | 0.51 | e_grid_edge;alias_ambiguous | 326 | False | not_converged;e_at_limit;one_group |
| TIC118271404.01_gaia | G | 9.4 [9.4, 9.4] | 0.14 [0.10, 0.19] | – | – | – | – | – | 0.96 | 51.0 [50.1, 53.6] | 87 | 3 / 17 / 17068 | 0.40 | e_grid_edge;gaia_acceleration;alias_ambiguous | 732 | True | clean |
| TIC140066660.01_pg | T | 16.4 [16.4, 16.4] | 0.48 [0.18, 0.85] | – | – | – | – | 5112 [4631, 5651] | 1000.00 | – | 87 | 151 / 8 / 9 | 0.34 | gaia_acceleration;alias_ambiguous | 1619 | True | clean |
| TIC143171265.01_pg | B | 167.5 [166.7, 168.6] | 0.31 [0.15, 0.47] | 0.21 [0.19, 0.24] | 90 [87, 93] | 5 [2, 8] | 0.14 [0.13, 0.16] | – | 0.10 | 2.1 [1.8, 2.6] | 86 | 0 / 227 / 109 | 0.32 |  | 1588 | True | clean |
| TIC254258206.01_pg | B | 41.0 [40.9, 41.0] | 0.91 [0.76, 0.94] | 1.65 [1.11, 2.42] | 101 [89, 132] | 147 [139, 162] | 190.91 [54.81, 557.09] | – | – | – | 86 | – / 684 / 1 | 0.41 | alias_ambiguous | 591 | False | not_converged;e_at_limit |
| TIC2236015.01_gaia | G | 2358.5 [2289.5, 2392.1] | 0.93 [0.86, 0.95] | 7.44 [4.55, 9.83] | 86 [83, 88] | 150 [140, 162] | 1.00 [0.58, 1.35] | – | – | – | 86 | 2 / 403 / 1 | 0.33 | gaia_scan_alias;e_grid_edge | 862 | True | e_at_limit |
| TIC423530755.01_pg | T | 243.4 [241.4, 244.8] | 0.93 [0.86, 0.95] | – | – | – | – | 207 [164, 268] | 2.31 | – | 86 | 324 / 8 / 1 | 0.59 | e_grid_edge;alias_ambiguous | 420 | False | not_converged;e_at_limit;one_group |
| TIC279224984.01_gaia | G | 2819.9 [2791.8, 2837.3] | 0.94 [0.92, 0.95] | 1.03 [0.81, 1.27] | 123 [114, 134] | 55 [34, 70] | 0.67 [0.51, 0.87] | 47376305 [43931530, 50773359] | 1000.00 | – | 85 | 257 / 51 / 1 | 1.00 |  | 1354 | True | e_at_limit;one_group |
| TIC254258206.01_gaia | G | 2377.8 [2245.4, 2439.0] | 0.92 [0.87, 0.94] | 11.51 [6.86, 17.06] | 81 [71, 92] | 171 [114, 34] | 10.43 [4.11, 26.22] | – | – | – | 85 | – / 647 / 1 | 0.41 | alias_ambiguous | 535 | False | not_converged;e_at_limit |
| TIC53997651.01_pg | T | 147.0 [146.7, 147.3] | 0.92 [0.81, 0.94] | – | – | – | – | 207 [147, 244] | 3.10 | – | 83 | 184 / 1 / 1 | 0.72 | alias_ambiguous | 360 | False | not_converged;e_at_limit;one_group |
| TIC132448273.01_pg | T | 105.5 [105.1, 105.9] | 0.92 [0.83, 0.94] | – | – | – | – | 2448 [2224, 2700] | 1000.00 | – | 80 | 214 / 20 / 7 | 0.37 | e_grid_edge;alias_ambiguous | 533 | False | not_converged;e_at_limit |
| TIC143350469.01_pg | T | 770.8 [632.1, 814.3] | 0.92 [0.84, 0.94] | – | – | – | – | 41 [29, 60] | 0.12 | – | 80 | 124 / 10 / 0 | 0.36 | e_grid_edge;alias_ambiguous | 400 | False | not_converged;e_at_limit |
| TIC380117288.01_gaia | G | 98.5 [98.3, 98.7] | 0.92 [0.87, 0.94] | – | – | – | – | 93 [84, 102] | 1.07 | – | 79 | 131 / 5 / 11 | 0.54 | alias_ambiguous | 517 | False | not_converged;e_at_limit;one_group |
| TIC147314529.01_pg | A | 69.1 [69.0, 69.2] | 0.58 [0.46, 0.88] | – | – | – | – | 129 [113, 146] | 3.76 | 16.9 [13.8, 63.4] | 79 | 84 / 5 / 78 | 0.50 |  | 862 | True | clean |
| TIC219435542.01_pg | T | 523.5 [518.1, 531.2] | 0.93 [0.86, 0.94] | – | – | – | – | 22 [19, 24] | 0.07 | – | 79 | 188 / 3 / 0 | 0.27 | e_grid_edge;alias_ambiguous | 660 | True | e_at_limit |
| TIC139303531.01_pg | B | 4.0 [4.0, 4.0] | 0.79 [0.58, 0.92] | 0.85 [0.72, 1.14] | 94 [91, 96] | 143 [138, 150] | 21.72 [14.39, 47.69] | – | – | – | 79 | 4 / 213 / 2 | 0.29 | alias_ambiguous | 1441 | True | clean |
| TIC316582319.01_gaia | G | 1176.7 [1141.4, 1219.9] | 0.41 [0.29, 0.59] | 0.30 [0.27, 0.34] | 35 [24, 46] | 139 [86, 1] | 0.26 [0.23, 0.30] | – | – | – | 79 | 3 / 457 / 5 | 0.23 | alias_ambiguous | 1293 | True | clean |
| TIC293954660.01_pg | T | 429.6 [425.8, 435.2] | 0.93 [0.86, 0.94] | – | – | – | – | 24 [18, 30] | 0.11 | – | 78 | 137 / 20 / – | 0.45 | e_grid_edge | 541 | False | not_converged;e_at_limit |
| TIC391927558.01_pg | T | 1203.5 [1196.7, 1210.3] | 0.92 [0.85, 0.94] | – | – | – | – | 34 [28, 39] | 0.07 | – | 78 | 120 / 21 / – | 0.13 | e_grid_edge | 1700 | True | e_at_limit |
| TIC287174076.01_pg | T | 192.3 [191.5, 193.4] | 0.13 [0.04, 0.30] | – | – | – | – | 102 [76, 127] | 0.52 | – | 76 | 125 / – / 2 | 0.61 | alias_ambiguous | 1322 | True | one_group |
| TIC1400770435.01_pg | B | 99.5 [99.3, 99.8] | 0.38 [0.25, 0.53] | 1.93 [1.71, 2.20] | 38 [31, 45] | 163 [151, 178] | 1.22 [1.04, 1.47] | – | – | – | 75 | 1 / 200 / 3 | 0.27 | gaia_acceleration;alias_ambiguous | 1554 | True | clean |
| TIC376023519.01_pg | T | 712.2 [700.5, 758.9] | 0.87 [0.34, 0.94] | – | – | – | – | 74 [58, 139] | 0.14 | – | 75 | 115 / 5 / 17 | 0.34 | alias_ambiguous | 484 | False | not_converged;e_at_limit |
| TIC388431711.01_pg | B | 156.2 [155.6, 156.8] | 0.60 [0.33, 0.91] | 0.19 [0.15, 0.35] | 59 [47, 71] | 95 [85, 103] | 0.94 [0.71, 1.96] | – | – | – | 75 | 0 / 198 / 3 | 0.19 |  | 1451 | True | clean |
| TIC219882262.01_pg | T | 819.5 [801.9, 834.4] | 0.86 [0.58, 0.94] | – | – | – | – | 308 [252, 367] | 0.91 | – | 74 | 115 / 2 / 1 | 0.16 |  | 789 | True | e_at_limit |
| TIC268766053.01_pg | B | 1838.7 [1797.7, 1858.9] | 0.93 [0.86, 0.95] | 0.37 [0.30, 0.43] | 95 [91, 100] | 4 [175, 13] | 0.03 [0.03, 0.04] | – | – | – | 73 | 3 / 212 / 0 | 0.38 | gaia_acceleration;alias_ambiguous | 1292 | True | e_at_limit |
| TIC445921773.01_pg | B | 13.5 [13.4, 13.5] | 0.92 [0.84, 0.94] | 0.56 [0.40, 0.69] | 84 [80, 87] | 110 [105, 117] | 1.20 [0.77, 1.62] | – | – | – | 73 | 1 / 191 / 18 | 0.26 | e_grid_edge | 457 | False | not_converged;e_at_limit |
| TIC401309413.01_pg | T | 66.9 [66.8, 66.9] | 0.78 [0.60, 0.92] | – | – | – | – | 3316 [3023, 3647] | 1000.00 | – | 72 | 305 / 3 / 5 | 0.45 | alias_ambiguous | 1571 | True | clean |
| TIC458842028.01_pg | B | 1178.6 [1149.1, 1332.3] | 0.80 [0.45, 0.93] | 0.13 [0.11, 0.17] | 87 [80, 93] | 25 [19, 30] | 0.04 [0.03, 0.05] | – | – | – | 72 | 1 / 167 / 1 | 0.35 |  | 444 | False | not_converged |
| TIC236327696.01_pg | T | 153.3 [152.5, 153.9] | 0.23 [0.08, 0.38] | – | – | – | – | 172 [135, 222] | 1.55 | – | 72 | 121 / 19 / 6 | 0.44 | alias_ambiguous | 1341 | True | clean |
| TIC233211759.01_pg | B | 2052.5 [1607.3, 2346.1] | 0.22 [0.06, 0.76] | 0.91 [0.81, 1.07] | 54 [39, 63] | 75 [63, 90] | 0.01 [0.01, 0.01] | – | – | – | 72 | – / 199 / 4 | 0.16 |  | 662 | True | clean |
| TIC28586609.01_pg | B | 44.2 [44.1, 44.3] | 0.92 [0.81, 0.94] | 1.23 [1.01, 1.53] | 81 [74, 87] | 109 [104, 115] | 14.49 [9.17, 24.84] | – | – | – | 72 | 5 / 222 / 2 | 0.36 | e_grid_edge | 550 | False | not_converged;e_at_limit |
| TIC455790537.01_gaia | G | 615.4 [606.5, 623.3] | 0.30 [0.12, 0.50] | 0.21 [0.20, 0.24] | 90 [87, 93] | 147 [143, 150] | 0.53 [0.48, 0.59] | – | – | – | 71 | 23 / 203 / 1 | 0.25 | e_grid_edge;alias_ambiguous | 1825 | True | clean |
| TIC407584737.01_pg | B | 2414.3 [2319.0, 2453.9] | 0.93 [0.88, 0.94] | 71.52 [48.52, 94.34] | 90 [87, 92] | 59 [43, 75] | 7.49 [3.61, 13.91] | – | – | – | 71 | 7 / 388 / 1 | 0.30 | alias_ambiguous | 927 | True | e_at_limit |
| TIC34107676.01_pg | B | 13.5 [13.5, 13.5] | 0.93 [0.88, 0.94] | 0.88 [0.78, 1.12] | 81 [76, 86] | 10 [6, 17] | 149.07 [102.42, 277.80] | – | – | – | 70 | 5 / 355 / 2 | 0.37 | e_grid_edge;gaia_acceleration | 534 | False | not_converged;e_at_limit |
| TIC8669966.01_pg | B | 1138.5 [1086.0, 1207.4] | 0.92 [0.86, 0.94] | 1.49 [1.04, 1.84] | 67 [56, 74] | 87 [65, 103] | 0.25 [0.18, 0.31] | – | – | – | 70 | 0 / 273 / 7 | 0.25 | e_grid_edge;alias_ambiguous | 482 | False | not_converged;e_at_limit |
| TIC75352949.01_pg | T | 93.3 [93.1, 93.8] | 0.43 [0.20, 0.83] | – | – | – | – | 172 [115, 222] | 2.18 | – | 70 | 137 / – / 16 | 0.85 | alias_ambiguous | 941 | True | one_group |
| TIC291651765.01_pg | B | 3280.6 [3043.2, 3377.2] | 0.92 [0.87, 0.94] | 1.66 [0.78, 3.32] | 93 [84, 101] | 50 [26, 75] | 0.06 [0.03, 0.12] | – | – | – | 70 | 4 / 157 / 6 | 0.30 | beyond_gaia_baseline;gaia_acceleration | 343 | False | not_converged;e_at_limit |
| TIC419994778.01_gaia | G | 5.9 [5.9, 5.9] | 0.05 [0.02, 0.10] | – | – | – | – | – | 0.55 | 33.6 [32.6, 34.6] | 70 | 0 / 1 / 1696 | 0.45 | e_grid_edge;alias_ambiguous | 1853 | True | clean |
| TIC206462116.01_pg | B | 17.2 [17.2, 17.3] | 0.93 [0.88, 0.94] | 1.89 [1.42, 2.57] | 85 [75, 96] | 132 [128, 137] | 144.09 [62.17, 371.06] | – | – | – | 70 | 3 / 322 / 24 | 0.31 | e_grid_edge;alias_ambiguous | 324 | False | not_converged;e_at_limit |
| TIC157273321.01_pg | B | 100.2 [100.0, 100.5] | 0.12 [0.03, 0.25] | 2.72 [2.47, 2.95] | 61 [55, 66] | 56 [49, 63] | 6.69 [5.76, 7.73] | – | – | – | 69 | 0 / 200 / 4 | 0.36 | gaia_acceleration | 1812 | True | clean |
| TIC167692491.01_pg | T | 3018.5 [2878.9, 3100.0] | 0.93 [0.89, 0.95] | – | – | – | – | 29 [22, 37] | 0.05 | – | 69 | 112 / 2 / 4 | 0.09 | e_grid_edge;beyond_gaia_baseline | 994 | True | e_at_limit |
| TIC38589392.01_pg | T | 288.3 [285.1, 292.6] | 0.94 [0.91, 0.95] | – | – | – | – | 29 [25, 102] | 0.34 | – | 68 | 133 / 15 / 1 | 0.69 | e_grid_edge;alias_ambiguous | 609 | False | not_converged;e_at_limit;one_group |
| TIC445133704.01_pg | T | 504.0 [471.2, 515.7] | 0.39 [0.28, 0.62] | – | – | – | – | 470 [307, 679] | 2.08 | – | 68 | 107 / 6 / 10 | 0.51 | alias_ambiguous | 365 | False | not_converged;one_group |
| TIC399814051.01_gaia | G | 8281.1 [7955.5, 8455.0] | 0.93 [0.90, 0.95] | 807.23 [554.62, 1069.06] | 88 [87, 89] | 177 [163, 19] | 1000.00 [1000.00, 1000.00] | – | – | – | 68 | 7 / 298 / 1 | 0.29 | e_grid_edge;beyond_gaia_baseline | 504 | False | not_converged;e_at_limit |
| TIC240911922.01_pg | A | 377.0 [370.9, 386.8] | 0.88 [0.79, 0.94] | 2.75 [2.05, 3.70] | 104 [96, 115] | 150 [136, 166] | 2.18 [1.49, 3.61] | – | 0.30 | 10.3 [7.3, 15.9] | 67 | – / 115 / 42 | 0.57 |  | 446 | False | not_converged;e_at_limit;one_group |
| TIC407584737.01_gaia | G | 1976.3 [1743.0, 2020.4] | 0.63 [0.11, 0.94] | 5.84 [3.92, 37.12] | 91 [85, 101] | 53 [45, 75] | 0.26 [0.18, 2.67] | – | – | – | 66 | 10 / 330 / 1 | 0.31 | alias_ambiguous | 406 | False | not_converged |
| TIC278076037.01_pg | T | 43.4 [43.4, 43.4] | 0.94 [0.92, 0.95] | – | – | – | – | 160 [137, 180] | 30.05 | 68.8 [57.3, 89.1] | 66 | 78 / 18 / 75 | 0.80 | e_grid_edge;alias_ambiguous | 544 | False | not_converged;e_at_limit;one_group |
| TIC260003467.01_pg | B | 99.5 [99.2, 99.8] | 0.16 [0.06, 0.30] | 0.52 [0.46, 0.61] | 143 [136, 151] | 8 [169, 31] | 0.74 [0.63, 0.89] | – | – | – | 66 | 1 / 176 / 1 | 0.33 | gaia_acceleration | 1735 | True | clean |
| TIC60657338.01_pg | B | 32.4 [32.3, 32.4] | 0.92 [0.84, 0.94] | 0.17 [0.12, 0.21] | 106 [102, 114] | 90 [80, 100] | 0.21 [0.14, 0.27] | – | 566.84 | 1396.8 [582.4, 2368.0] | 66 | 14 / 98 / 423 | 0.41 | alias_ambiguous | 605 | False | not_converged;e_at_limit |
| TIC278988794.01_pg | T | 1347.2 [1305.6, 1389.4] | 0.76 [0.17, 0.93] | – | – | – | – | 547 [402, 759] | 0.99 | – | 66 | 118 / 4 / – | 0.23 |  | 782 | True | clean |
| TIC458199516.01_pg | B | 2428.5 [2046.7, 2829.7] | 0.21 [0.07, 0.33] | – | – | – | – | – | 0.22 | 3.6 [3.3, 3.9] | 65 | – / 3 / 195 | 0.28 | longer_than_data;beyond_gaia_baseline | 1386 | True | clean |
| TIC200282468.01_gaia | G | 4845.6 [4533.1, 5009.2] | 0.93 [0.88, 0.95] | 197.07 [100.64, 308.59] | 87 [85, 89] | 95 [81, 110] | 398.61 [52.37, 1000.00] | – | – | – | 65 | 8 / 371 / 2 | 0.36 | e_grid_edge | 368 | False | not_converged;e_at_limit |
| TIC197760286.01_pg | A | 11.9 [11.9, 11.9] | 0.37 [0.18, 0.59] | 2.00 [1.80, 2.27] | 131 [122, 142] | 170 [150, 9] | 64.95 [46.33, 100.37] | – | – | – | 65 | – / 219 / 5 | 0.55 |  | 1329 | True | one_group |
| TIC308751185.01_pg | B | 7.7 [7.7, 7.7] | 0.92 [0.76, 0.94] | 2.69 [2.17, 3.42] | 97 [91, 102] | 62 [57, 66] | 1000.00 [1000.00, 1000.00] | – | – | – | 64 | 1 / 308 / 0 | 0.37 | alias_ambiguous | 466 | False | not_converged;e_at_limit |
| TIC320913313.01_pg | B | 51.0 [51.0, 51.1] | 0.93 [0.88, 0.95] | 2.00 [1.57, 2.33] | 91 [90, 93] | 57 [54, 60] | 33.85 [17.99, 50.33] | – | – | – | 63 | 1 / 146 / 0 | 0.24 | e_grid_edge;gaia_acceleration | 874 | True | e_at_limit |
| TIC21184505.01_pg | A | 264.5 [263.5, 265.6] | 0.18 [0.09, 0.31] | 0.15 [0.13, 0.18] | 92 [81, 101] | 78 [70, 84] | 0.04 [0.03, 0.04] | – | 16.49 | 79.7 [71.2, 90.0] | 63 | 1 / 53 / 346 | 0.23 |  | 1392 | True | clean |
| TIC58018570.01_pg | B | 10.4 [10.3, 10.4] | 0.94 [0.91, 0.95] | 8.85 [5.89, 10.92] | 87 [83, 91] | 101 [91, 110] | 634.78 [216.50, 1000.00] | – | 0.02 | 4.4 [3.4, 5.9] | 63 | 2 / 73 / 131 | 0.86 | alias_ambiguous | 498 | False | not_converged;e_at_limit;one_group |
| TIC307990280.01_pg | T | 1795.4 [1619.7, 1890.7] | 0.93 [0.87, 0.95] | – | – | – | – | 1383 [1201, 1711] | 8.78 | – | 63 | 103 / 2 / 6 | 0.50 | e_grid_edge | 521 | False | not_converged;e_at_limit;one_group |
| TIC425206121.01_gaia | G | 381.3 [368.9, 394.5] | 0.91 [0.81, 0.94] | 2.99 [1.75, 5.86] | 86 [68, 99] | 136 [87, 164] | 2.70 [1.34, 5.95] | – | 6.21 | 86.5 [19.5, 304.7] | 62 | – / 25 / 25341 | 0.58 | e_grid_edge;alias_ambiguous | 332 | False | not_converged;e_at_limit;one_group |
| TIC219765652.01_pg | B | 99.0 [98.8, 99.4] | 0.09 [0.03, 0.19] | 0.37 [0.31, 0.42] | 29 [21, 38] | 74 [32, 127] | 0.21 [0.18, 0.25] | – | – | – | 62 | 4 / 201 / 1 | 0.28 | gaia_acceleration | 1918 | True | clean |
| TIC177417406.01_pg | B | 25.0 [25.0, 25.0] | 0.60 [0.36, 0.89] | 4.27 [3.59, 6.97] | 116 [107, 126] | 50 [42, 58] | 1000.00 [1000.00, 1000.00] | – | – | – | 62 | 0 / 144 / 10 | 0.30 |  | 1593 | True | clean |
| TIC311183180.01_pg | B | 147.5 [146.5, 147.9] | 0.90 [0.71, 0.94] | 7.25 [4.46, 10.78] | 92 [90, 94] | 29 [28, 31] | 1.67 [0.84, 3.31] | – | – | – | 62 | – / 549 / 5 | 0.38 | alias_ambiguous | 455 | False | not_converged;e_at_limit |
| TIC115771549.01_gaia | G | 50.8 [50.7, 50.8] | 0.73 [0.47, 0.91] | – | – | – | – | – | 1.13 | 43.2 [26.1, 113.3] | 62 | – / – / 426 | 0.34 | nan | 1206 | True | clean |
| TIC429021446.01_pg | T | 4.2 [4.2, 4.2] | 0.84 [0.65, 0.93] | – | – | – | – | 67 [58, 76] | 44.02 | – | 61 | 100 / 23 / – | 0.41 | alias_ambiguous | 1023 | True | clean |
| TIC73884611.01_pg | B | 521.4 [516.3, 525.7] | 0.88 [0.72, 0.94] | – | – | – | – | – | 0.02 | 1.2 [0.7, 2.3] | 61 | 3 / 11 / 135 | 0.62 | alias_ambiguous | 790 | True | e_at_limit;one_group |
| TIC219403686.01_pg | B | 1130.9 [1103.6, 1165.9] | 0.35 [0.27, 0.42] | – | – | – | – | – | 0.43 | 5.4 [4.9, 5.8] | 60 | 5 / – / 269 | 0.30 |  | 2215 | True | clean |
| TIC120362128.01_pg | T | 51.3 [51.3, 51.4] | 0.42 [0.18, 0.64] | – | – | – | – | 815 [734, 894] | 267.49 | – | 60 | 116 / – / 0 | 0.20 |  | 1721 | True | clean |
| TIC144440290.01_pg | B | 469.3 [455.8, 476.9] | 0.79 [0.42, 0.93] | 0.54 [0.39, 0.83] | 94 [88, 100] | 62 [55, 70] | 0.06 [0.04, 0.09] | – | – | – | 60 | – / 143 / 1 | 0.24 |  | 562 | False | not_converged |
| TIC47352608.01_pg | T | 193.8 [193.0, 194.8] | 0.92 [0.84, 0.94] | – | – | – | – | 91 [79, 102] | 0.53 | – | 60 | 98 / 5 / 8 | 0.60 | alias_ambiguous | 635 | False | not_converged;e_at_limit;one_group |
| TIC213046690.01_gaia | G | 4.6 [4.6, 4.6] | 0.13 [0.04, 0.21] | – | – | – | – | – | 0.50 | 38.0 [34.7, 42.1] | 59 | 1 / – / 418 | 0.25 | alias_ambiguous | 1540 | True | clean |
| TIC315777423.01_pg | B | 101.3 [100.9, 101.6] | 0.43 [0.12, 0.92] | 0.48 [0.39, 1.03] | 43 [29, 61] | 120 [97, 160] | 5.08 [3.68, 21.33] | – | – | – | 59 | 1 / 158 / 3 | 0.33 | gaia_acceleration | 928 | True | clean |
| TIC437242640.01_pg | B | 3716.0 [3459.6, 3860.8] | 0.93 [0.88, 0.95] | 11.14 [7.25, 14.81] | 93 [92, 94] | 35 [26, 44] | 0.55 [0.35, 0.78] | – | – | – | 59 | 2 / 160 / 3 | 0.31 | beyond_gaia_baseline;gaia_acceleration | 458 | False | not_converged;e_at_limit |
| TIC71847068.01_pg | B | 363.1 [361.2, 364.5] | 0.12 [0.04, 0.18] | – | – | – | – | – | 227.88 | 182.4 [168.6, 198.7] | 59 | 2 / – / 288 | 0.19 |  | 1767 | True | clean |
| TIC382069441.01_pg | T | 1078.0 [1040.3, 1095.5] | 0.88 [0.55, 0.94] | – | – | – | – | 22570 [19838, 25723] | 1000.00 | – | 59 | 113 / 5 / 0 | 0.20 |  | 520 | False | not_converged;e_at_limit |
| TIC164674435.01_pg | B | 2955.7 [2822.7, 3017.1] | 0.93 [0.88, 0.95] | 246.02 [149.36, 337.39] | 87 [85, 88] | 125 [118, 132] | 295.41 [76.80, 765.51] | – | – | – | 59 | 4 / 212 / 13 | 0.22 | beyond_gaia_baseline | 512 | False | not_converged;e_at_limit |
| TIC198410480.01_pg | T | 337.2 [335.7, 339.1] | 0.93 [0.89, 0.95] | – | – | – | – | 297 [267, 327] | 7.08 | – | 58 | 96 / 7 / 0 | 0.59 | e_grid_edge;alias_ambiguous | 1282 | True | e_at_limit;one_group |
| TIC36883123.01_pg | A | 42.9 [42.8, 42.9] | 0.94 [0.92, 0.95] | 6.22 [4.88, 7.41] | 86 [82, 88] | 95 [89, 101] | 343.43 [128.68, 697.02] | 12 [10, 13] | 0.17 | – | 57 | 64 / 68 / 11 | 1.00 | e_grid_edge | 1349 | True | e_at_limit;one_group |
| TIC54018297.01_gaia | G | 2286.4 [2157.3, 2343.2] | 0.92 [0.77, 0.94] | 1.01 [0.63, 2.02] | 96 [90, 106] | 20 [8, 30] | 0.18 [0.12, 0.37] | – | – | – | 57 | 4 / 221 / 6 | 0.43 | gaia_scan_alias;e_grid_edge | 499 | False | not_converged;e_at_limit |
| TIC448913059.01_pg | T | 186.0 [185.3, 186.7] | 0.88 [0.73, 0.94] | – | – | – | – | 143 [126, 162] | 1.63 | – | 57 | 95 / 10 / 1 | 0.75 | alias_ambiguous | 647 | True | e_at_limit;one_group |
| TIC90716944.01_pg | A | 1119.5 [1042.9, 1173.8] | 0.92 [0.84, 0.94] | 0.47 [0.34, 0.56] | 93 [90, 96] | 133 [129, 138] | 0.02 [0.01, 0.02] | – | – | – | 56 | – / 172 / 15 | 0.22 | e_grid_edge | 698 | True | e_at_limit |
| TIC38423705.01_pg | T | 699.6 [689.9, 708.8] | 0.92 [0.87, 0.94] | – | – | – | – | 44 [38, 50] | 0.18 | – | 56 | 97 / 4 / 11 | 0.18 | e_grid_edge | 651 | True | e_at_limit |
| TIC22221233.01_pg | T | 149.3 [146.2, 149.9] | 0.93 [0.90, 0.95] | – | – | – | – | 4627 [4158, 5074] | 1000.00 | – | 55 | 162 / 3 / 12 | 0.41 | e_grid_edge;alias_ambiguous | 352 | False | not_converged;e_at_limit |
| TIC38686737.01_pg | B | 13.6 [13.6, 13.6] | 0.90 [0.66, 0.94] | 0.50 [0.42, 0.58] | 104 [96, 114] | 23 [14, 31] | 51.49 [30.94, 76.85] | – | – | – | 55 | 3 / 145 / 6 | 0.27 | gaia_acceleration | 1006 | True | e_at_limit |
| TIC339666028.01_pg | A | 531.8 [513.8, 541.1] | 0.87 [0.53, 0.94] | 0.20 [0.13, 0.28] | 59 [44, 71] | 92 [72, 127] | 0.20 [0.13, 0.29] | – | 15.31 | 129.2 [28.7, 406.7] | 55 | 18 / 76 / 235 | 0.62 |  | 676 | True | e_at_limit;one_group |
| TIC135085261.01_pg | B | 27.2 [27.1, 27.2] | 0.92 [0.85, 0.94] | 2.06 [1.76, 2.47] | 67 [56, 76] | 110 [93, 123] | 5.98 [4.33, 8.91] | – | – | – | 54 | – / 163 / 7 | 0.51 | e_grid_edge;gaia_acceleration | 1180 | True | e_at_limit;one_group |
| TIC316918055.01_pg | A | 34.7 [34.7, 34.7] | 0.91 [0.80, 0.94] | 12.33 [8.77, 15.01] | 95 [93, 98] | 27 [24, 30] | 1000.00 [1000.00, 1000.00] | – | – | – | 54 | – / 193 / 5 | 0.25 |  | 917 | True | e_at_limit |
| TIC352951628.01_pg | B | 101.7 [100.8, 102.0] | 0.87 [0.42, 0.94] | 0.64 [0.41, 0.90] | 45 [32, 57] | 38 [6, 86] | 0.95 [0.57, 1.49] | – | – | – | 54 | 1 / 245 / 2 | 0.25 | gaia_acceleration | 946 | True | e_at_limit |
| TIC441794509.01_pg | B | 3261.3 [3106.3, 3335.2] | 0.93 [0.88, 0.94] | 1.90 [1.03, 3.10] | 97 [79, 111] | 39 [177, 88] | 0.83 [0.40, 1.58] | – | – | – | 54 | 17 / 137 / 1 | 0.21 | beyond_gaia_baseline;gaia_acceleration | 555 | False | not_converged;e_at_limit |
| TIC47831368.01_pg | T | 18.9 [18.9, 18.9] | 0.43 [0.12, 0.87] | – | – | – | – | 39 [34, 43] | 1.41 | – | 54 | 91 / 7 / 0 | 0.52 | alias_ambiguous | 1154 | True | one_group |
| TIC158979332.01_pg | B | 18.0 [18.0, 18.0] | 0.89 [0.60, 0.94] | 7.60 [5.75, 10.48] | 102 [97, 107] | 105 [98, 113] | 888.95 [378.25, 1000.00] | – | – | – | 53 | 1 / 136 / 0 | 0.43 |  | 602 | False | not_converged;e_at_limit |
| TIC220435095.01_pg | B | 99.4 [99.1, 99.8] | 0.08 [0.02, 0.17] | 0.55 [0.49, 0.62] | 150 [142, 159] | 45 [17, 71] | 3.31 [2.67, 4.04] | – | – | – | 53 | 0 / 148 / 3 | 0.37 |  | 1878 | True | clean |
| TIC60979860.01_pg | B | 17.9 [17.8, 17.9] | 0.93 [0.88, 0.94] | 1.12 [0.96, 1.42] | 107 [99, 118] | 116 [107, 122] | 2.56 [2.03, 3.70] | – | – | – | 53 | 2 / 159 / 7 | 0.28 | e_grid_edge;gaia_acceleration;alias_ambiguous | 361 | False | not_converged;e_at_limit |
| TIC165976940.01_pg | B | 42.5 [42.4, 42.5] | 0.91 [0.86, 0.94] | 0.27 [0.22, 0.33] | 98 [95, 102] | 137 [132, 143] | 0.10 [0.08, 0.12] | – | – | – | 53 | – / 120 / 17 | 0.87 | e_grid_edge | 1429 | True | e_at_limit;one_group |
| TIC457427613.01_pg | A | 1666.4 [1607.5, 1776.7] | 0.67 [0.57, 0.80] | 0.12 [0.10, 0.15] | 85 [74, 95] | 15 [5, 23] | 0.11 [0.09, 0.15] | – | 0.09 | 2.5 [2.2, 3.3] | 53 | – / 40 / 117 | 0.41 |  | 1799 | True | clean |
| TIC177057901.01_pg | B | 60.4 [60.3, 60.5] | 0.92 [0.82, 0.94] | 1.20 [0.81, 1.61] | 93 [90, 97] | 70 [62, 77] | 9.70 [5.17, 16.57] | – | – | – | 53 | 1 / 140 / 1 | 0.34 | e_grid_edge | 731 | True | e_at_limit |
| TIC369506001.01_pg | T | 90.6 [90.2, 90.8] | 0.31 [0.09, 0.91] | – | – | – | – | 2240 [1959, 2611] | 1000.00 | – | 53 | 113 / 12 / 8 | 0.45 | alias_ambiguous | 881 | True | clean |
| TIC117978580.01_pg | B | 6.1 [6.1, 6.1] | 0.77 [0.15, 0.93] | – | – | – | – | 5 [4, 5] | 0.42 | 29.9 [21.4, 78.8] | 52 | 69 / 9 / 44 | 1.00 | alias_ambiguous | 678 | True | one_group |
| TIC138171285.01_pg | B | 381.1 [377.3, 384.8] | 0.91 [0.75, 0.94] | 0.20 [0.16, 0.28] | 68 [50, 86] | 106 [67, 126] | 0.21 [0.16, 0.29] | – | 0.34 | 14.0 [6.1, 24.4] | 52 | – / 92 / 32 | 0.64 | e_grid_edge | 404 | False | not_converged;e_at_limit;one_group |
| TIC303909865.01_pg | B | 3757.4 [3572.4, 3857.5] | 0.93 [0.89, 0.95] | 2.59 [1.35, 4.50] | 84 [75, 95] | 38 [161, 94] | 0.10 [0.05, 0.18] | – | – | – | 52 | 9 / 132 / 13 | 0.22 | beyond_gaia_baseline;gaia_acceleration | 476 | False | not_converged;e_at_limit |
| TIC365069916.01_pg | B | 48.1 [48.0, 48.3] | 0.91 [0.80, 0.94] | 1.22 [0.88, 1.71] | 98 [92, 107] | 172 [166, 179] | 25.09 [11.46, 65.16] | – | – | – | 51 | – / 149 / 0 | 0.42 | e_grid_edge | 497 | False | not_converged;e_at_limit |
| TIC196433833.01_pg | B | 332.9 [330.0, 336.9] | 0.92 [0.79, 0.94] | 0.51 [0.36, 0.70] | 98 [92, 105] | 95 [87, 102] | 0.18 [0.12, 0.25] | – | – | – | 51 | – / 118 / 21 | 0.32 | e_grid_edge;alias_ambiguous | 734 | True | e_at_limit |
| TIC176937887.01_gaia | G | 178.7 [178.2, 179.5] | 0.28 [0.21, 0.86] | – | – | – | – | – | 0.62 | 13.2 [11.4, 291.0] | 51 | 7 / – / 604 | 0.29 | alias_ambiguous | 618 | False | not_converged |
| TIC231048083.01_pg | T | 1343.7 [1239.7, 1535.4] | 0.92 [0.72, 0.94] | – | – | – | – | 3178 [2306, 4688] | 90.97 | – | 50 | 87 / 3 / 13 | 0.45 | alias_ambiguous | 344 | False | not_converged;e_at_limit |
| TIC365059891.01_pg | A | 117.7 [116.7, 118.8] | 0.82 [0.15, 0.91] | 0.20 [0.16, 0.29] | 94 [87, 100] | 149 [137, 159] | 0.12 [0.09, 0.17] | – | 0.70 | 25.7 [18.2, 36.0] | 49 | – / 74 / 50 | 0.62 |  | 413 | False | not_converged;one_group |
| TIC258389327.01_pg | B | 172.1 [171.1, 173.1] | 0.93 [0.89, 0.95] | 0.19 [0.15, 0.22] | 88 [81, 92] | 76 [70, 83] | 0.31 [0.24, 0.37] | – | – | – | 49 | 3 / 127 / 4 | 0.23 | e_grid_edge | 757 | True | e_at_limit |
| TIC291145873.01_pg | B | 24.6 [24.6, 24.6] | 0.93 [0.88, 0.95] | 7.35 [5.60, 8.81] | 92 [88, 96] | 139 [133, 145] | 365.02 [166.23, 590.83] | – | – | – | 49 | 1 / 116 / 5 | 0.39 | e_grid_edge | 499 | False | not_converged;e_at_limit |
| TIC308015513.01_pg | B | 44.0 [44.0, 44.1] | 0.93 [0.87, 0.94] | 0.28 [0.21, 0.35] | 98 [93, 105] | 152 [146, 159] | 0.31 [0.23, 0.41] | – | – | – | 49 | 2 / 117 / 2 | 0.30 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1148 | True | e_at_limit |
| TIC1713419350.01_pg | T | 4.1 [4.1, 4.1] | 0.91 [0.77, 0.94] | – | – | – | – | 18 [16, 21] | 6.28 | – | 49 | 86 / 2 / – | 0.29 | e_grid_edge;alias_ambiguous | 627 | False | not_converged;e_at_limit |
| TIC186337556.01_pg | B | 16.8 [16.8, 16.8] | 0.92 [0.80, 0.94] | 0.52 [0.35, 0.70] | 89 [85, 95] | 73 [65, 80] | 1.05 [0.67, 1.54] | – | – | – | 48 | – / 107 / 2 | 0.46 | e_grid_edge;gaia_acceleration | 631 | False | not_converged;e_at_limit |
| TIC118271395.01_pg | A | 30.6 [30.5, 30.6] | 0.83 [0.48, 0.93] | – | – | – | – | 125 [109, 144] | 11.43 | 589.9 [221.1, 3363.8] | 48 | 66 / 3 / 62 | 0.51 | alias_ambiguous | 553 | False | not_converged;one_group |
| TIC85031598.01_pg | A | 7.5 [7.5, 7.5] | 0.48 [0.19, 0.76] | 1.21 [1.02, 1.57] | 97 [93, 102] | 44 [40, 48] | 4.91 [3.52, 8.73] | – | – | – | 48 | – / 107 / 11 | 0.35 | gaia_acceleration | 889 | True | clean |
| TIC38125059.01_pg | B | 48.3 [48.1, 48.3] | 0.91 [0.78, 0.94] | 3.67 [2.50, 4.67] | 85 [72, 90] | 152 [140, 160] | 1.48 [0.89, 2.11] | – | – | – | 48 | – / 111 / 8 | 0.32 | e_grid_edge;gaia_acceleration | 491 | False | not_converged;e_at_limit |
| TIC396201681.01_pg | T | 2152.9 [1826.0, 2342.1] | 0.85 [0.46, 0.93] | – | – | – | – | 394 [300, 501] | 0.82 | – | 48 | 129 / – / 5 | 0.39 | alias_ambiguous | 681 | True | e_at_limit |
| TIC3034524.01_pg | T | 178.6 [175.2, 179.8] | 0.79 [0.32, 0.93] | – | – | – | – | 108 [88, 140] | 0.88 | – | 48 | 85 / 4 / – | 0.42 | alias_ambiguous | 544 | False | not_converged |
| TIC26543048.01_pg | B | 12.1 [12.1, 12.1] | 0.93 [0.86, 0.95] | 3.23 [2.31, 3.88] | 93 [88, 97] | 2 [178, 7] | 648.08 [235.38, 1000.00] | – | – | – | 48 | 12 / 167 / 17 | 0.56 | e_grid_edge;gaia_acceleration | 765 | True | e_at_limit;one_group |
| TIC404123632.01_pg | A | 102.6 [102.5, 102.8] | 0.92 [0.81, 0.94] | – | – | – | – | 10 [8, 12] | 0.14 | 884.7 [290.6, 1324.7] | 47 | 37 / 10 / 124 | 0.45 |  | 1219 | True | e_at_limit |
| TIC247145147.01_pg | T | 255.1 [240.3, 258.1] | 0.88 [0.63, 0.94] | – | – | – | – | 352 [302, 414] | 9.57 | – | 47 | 276 / – / 1 | 0.29 | e_grid_edge;alias_ambiguous | 428 | False | not_converged;e_at_limit |
| TIC251858265.01_pg | B | 8.7 [8.7, 8.7] | 0.92 [0.87, 0.94] | 0.98 [0.77, 1.38] | 102 [97, 108] | 104 [97, 111] | 7.45 [4.65, 16.40] | – | – | – | 47 | 8 / 121 / 0 | 0.38 | e_grid_edge;gaia_acceleration | 421 | False | not_converged;e_at_limit |
| TIC41896812.01_pg | B | 56.2 [56.2, 56.3] | 0.94 [0.91, 0.95] | 0.93 [0.77, 1.08] | 87 [82, 90] | 81 [72, 89] | 4.55 [3.21, 6.09] | – | – | – | 47 | 4 / 113 / 9 | 0.27 | e_grid_edge;gaia_acceleration | 1233 | True | e_at_limit |
| TIC468997317.01_gaia | G | 131.7 [128.4, 132.8] | 0.93 [0.87, 0.95] | – | – | – | – | – | 1000.00 | 20653.3 [9147.2, 31575.2] | 47 | 0 / 11 / 3810 | 0.52 | gaia_scan_alias | 440 | False | not_converged;e_at_limit;one_group |
| TIC35101462.01_pg | B | 24.6 [24.6, 24.6] | 0.93 [0.88, 0.94] | 2.49 [2.00, 3.14] | 71 [63, 77] | 7 [178, 16] | 50.11 [26.80, 99.55] | – | – | – | 47 | 1 / 129 / 1 | 0.32 | e_grid_edge;gaia_acceleration;alias_ambiguous | 746 | True | e_at_limit |
| TIC138256675.01_pg | T | 1030.0 [987.4, 1069.7] | 0.93 [0.88, 0.95] | – | – | – | – | 28 [22, 52] | 0.13 | – | 47 | 88 / 19 / 5 | 0.96 | e_grid_edge;alias_ambiguous | 601 | False | not_converged;e_at_limit;one_group |
| TIC359987981.01_pg | T | 646.7 [623.4, 695.7] | 0.91 [0.80, 0.94] | – | – | – | – | 137 [90, 370] | 0.71 | – | 46 | 83 / 9 / 21 | 0.50 |  | 349 | False | not_converged;e_at_limit;one_group |
| TIC388196465.01_pg | T | 324.8 [314.8, 330.4] | 0.69 [0.20, 0.94] | – | – | – | – | 97 [75, 127] | 0.75 | – | 45 | 94 / 2 / 10 | 0.54 | alias_ambiguous | 617 | False | not_converged;one_group |
| TIC138857475.01_pg | B | 70.3 [70.1, 70.4] | 0.93 [0.90, 0.94] | 0.13 [0.11, 0.15] | 84 [69, 101] | 33 [18, 45] | 0.16 [0.14, 0.19] | – | 0.25 | 18.0 [14.1, 26.5] | 45 | – / 66 / 58 | 0.62 | e_grid_edge;alias_ambiguous | 866 | True | e_at_limit;one_group |
| TIC468887783.01_pg | B | 39.0 [38.9, 39.0] | 0.93 [0.88, 0.95] | 1.93 [1.41, 2.32] | 88 [86, 91] | 107 [102, 113] | 17.20 [8.34, 26.61] | – | – | – | 45 | 3 / 118 / 7 | 0.31 | e_grid_edge | 839 | True | e_at_limit |
| TIC99135781.01_pg | A | 73.2 [73.0, 73.4] | 0.91 [0.76, 0.94] | 0.21 [0.16, 0.27] | 104 [95, 114] | 97 [88, 107] | 0.14 [0.11, 0.18] | – | 80.45 | 511.5 [144.5, 912.7] | 45 | – / 41 / 197 | 0.48 | e_grid_edge;alias_ambiguous | 899 | True | e_at_limit |
| TIC307488184.01_pg | A | 99.1 [98.9, 99.4] | 0.10 [0.03, 0.20] | 1.02 [0.89, 1.16] | 141 [135, 149] | 51 [39, 68] | 0.73 [0.61, 0.85] | – | – | – | 44 | 10 / 112 / 1 | 0.31 |  | 1771 | True | clean |
| TIC141148940.01_pg | T | 228.4 [227.4, 233.4] | 0.90 [0.77, 0.94] | – | – | – | – | 316 [185, 485] | 3.87 | 76.7 [36.9, 164.8] | 44 | 58 / – / 52 | 0.74 | alias_ambiguous | 524 | False | not_converged;e_at_limit;one_group |
| TIC156380098.01_pg | T | 378.9 [372.8, 386.3] | 0.89 [0.66, 0.94] | – | – | – | – | 538 [427, 646] | 9.64 | – | 44 | 80 / 6 / – | 0.43 | alias_ambiguous | 524 | False | not_converged;e_at_limit |
| TIC301741193.01_pg | B | 3732.0 [3527.9, 3860.3] | 0.92 [0.87, 0.94] | 4.07 [2.22, 6.54] | 87 [83, 91] | 1 [151, 29] | 0.25 [0.13, 0.43] | – | – | – | 44 | – / 124 / 0 | 0.34 | longer_than_data;beyond_gaia_baseline;gaia_acceleration | 454 | False | not_converged;e_at_limit |
| TIC114819301.01_pg | B | 198.2 [194.9, 200.7] | 0.90 [0.78, 0.94] | 3.37 [2.36, 4.63] | 92 [87, 96] | 49 [43, 55] | 0.87 [0.52, 1.44] | – | – | – | 44 | – / 117 / 8 | 0.35 | gaia_acceleration | 533 | False | not_converged;e_at_limit |
| TIC446872386.01_pg | B | 1924.6 [1673.3, 2124.1] | 0.77 [0.45, 0.93] | 0.19 [0.15, 0.26] | 88 [85, 91] | 179 [174, 5] | 0.01 [0.01, 0.02] | – | – | – | 44 | 10 / 97 / 10 | 0.35 |  | 970 | True | clean |
| TIC167005326.01_pg | T | 397.2 [394.6, 399.9] | 0.89 [0.65, 0.94] | – | – | – | – | 86 [75, 98] | 0.64 | 562.2 [174.8, 2044.5] | 44 | 64 / 4 / 101 | 0.86 |  | 515 | False | not_converged;e_at_limit;one_group |
| TIC252949892.01_pg | T | 2.1 [2.1, 2.1] | 0.79 [0.24, 0.93] | – | – | – | – | 39 [34, 46] | 38.83 | – | 44 | 80 / 8 / – | 0.62 | alias_ambiguous | 623 | False | not_converged;one_group |
| TIC142262969.01_pg | B | 161.7 [161.1, 162.4] | 0.91 [0.79, 0.94] | 0.15 [0.11, 0.22] | 96 [89, 105] | 95 [82, 109] | 0.23 [0.16, 0.34] | – | 21.70 | 237.1 [96.5, 443.8] | 43 | – / 54 / 125 | 0.41 | e_grid_edge;gaia_acceleration;alias_ambiguous | 666 | True | e_at_limit |
| TIC199662929.01_pg | B | 100.2 [99.4, 100.5] | 0.82 [0.16, 0.94] | 0.59 [0.41, 0.93] | 57 [42, 70] | 13 [178, 25] | 2.22 [1.32, 5.01] | – | – | – | 43 | 17 / 112 / 1 | 0.28 |  | 724 | True | clean |
| TIC157999789.01_pg | B | 154.0 [153.2, 156.0] | 0.92 [0.83, 0.94] | 0.45 [0.33, 0.60] | 100 [95, 109] | 69 [62, 78] | 0.19 [0.14, 0.26] | – | – | – | 43 | 3 / 105 / 2 | 0.47 | e_grid_edge | 547 | False | not_converged;e_at_limit |
| TIC456905229.01_pg | T | 170.2 [168.5, 171.7] | 0.41 [0.09, 0.91] | – | – | – | – | 43 [36, 52] | 0.29 | – | 43 | 82 / – / 22 | 0.40 | alias_ambiguous | 702 | True | clean |
| TIC189814368.01_pg | B | 49.3 [49.2, 49.4] | 0.93 [0.88, 0.95] | 1.37 [1.00, 2.14] | 91 [82, 98] | 37 [27, 44] | 1.52 [1.01, 3.07] | – | – | – | 43 | 3 / 120 / 5 | 0.36 | e_grid_edge;gaia_acceleration | 784 | True | e_at_limit |
| TIC293066086.01_pg | B | 7.9 [7.9, 7.9] | 0.92 [0.81, 0.94] | 19.65 [13.18, 24.41] | 91 [87, 94] | 15 [10, 20] | 1000.00 [360.41, 1000.00] | – | – | – | 42 | 0 / 110 / 1 | 0.34 | e_grid_edge | 566 | False | not_converged;e_at_limit |
| TIC290035575.01_pg | T | 7.7 [7.7, 7.7] | 0.93 [0.88, 0.94] | – | – | – | – | 7 [6, 8] | 0.46 | – | 41 | 77 / 8 / 3 | 0.18 | e_grid_edge | 1475 | True | e_at_limit |
| TIC121122016.01_pg | B | 99.4 [99.3, 100.3] | 0.94 [0.90, 0.95] | 1.21 [0.78, 1.42] | 77 [73, 81] | 14 [179, 21] | 66.51 [25.76, 104.12] | – | – | – | 41 | 4 / 101 / 1 | 0.20 |  | 420 | False | not_converged;e_at_limit |
| TIC441694629.01_pg | B | 99.3 [99.0, 99.5] | 0.86 [0.61, 0.94] | 0.34 [0.24, 0.50] | 53 [41, 65] | 32 [15, 67] | 0.07 [0.05, 0.10] | – | – | – | 41 | 4 / 98 / 2 | 0.33 |  | 893 | True | e_at_limit |
| TIC428257299.01_pg | B | 9.0 [9.0, 9.0] | 0.93 [0.84, 0.94] | 0.59 [0.48, 0.72] | 101 [95, 107] | 103 [96, 111] | 58.43 [32.68, 102.44] | – | – | – | 41 | 1 / 135 / 4 | 0.43 | gaia_acceleration | 476 | False | not_converged;e_at_limit |
| TIC664915372.01_pg | A | 74.6 [74.4, 74.9] | 0.69 [0.35, 0.93] | 0.22 [0.17, 0.32] | 99 [94, 113] | 68 [59, 80] | 0.02 [0.01, 0.03] | – | 666.08 | 580.9 [367.3, 4399.3] | 41 | – / 60 / 54 | 0.57 | gaia_acceleration;alias_ambiguous | 792 | True | one_group |
| TIC151300352.01_pg | T | 84.6 [84.4, 84.8] | 0.92 [0.84, 0.94] | – | – | – | – | 255 [211, 310] | 15.91 | 83.6 [49.3, 163.2] | 40 | 35 / 16 / 240 | 0.68 | e_grid_edge;alias_ambiguous | 837 | True | e_at_limit;one_group |
| TIC331201939.01_pg | T | 82.2 [81.9, 82.4] | 0.92 [0.84, 0.94] | – | – | – | – | 10 [9, 12] | 0.23 | – | 40 | 76 / 16 / 5 | 0.39 | alias_ambiguous | 675 | True | e_at_limit |
| TIC299032481.01_pg | B | 19.7 [19.7, 19.7] | 0.89 [0.69, 0.94] | 0.52 [0.40, 0.72] | 95 [85, 102] | 55 [45, 63] | 33.27 [16.89, 80.87] | – | – | – | 40 | – / 110 / 5 | 0.31 | e_grid_edge;gaia_acceleration | 595 | False | not_converged;e_at_limit |
| TIC197887879.01_pg | B | 257.7 [254.8, 259.8] | 0.92 [0.86, 0.94] | 0.31 [0.23, 0.39] | 74 [68, 79] | 113 [104, 121] | 0.21 [0.15, 0.27] | – | 0.87 | 34.1 [21.9, 61.6] | 39 | – / 78 / 27 | 0.86 | e_grid_edge | 679 | True | e_at_limit;one_group |
| TIC286923464.01_pg | B | 3226.7 [3042.4, 3309.5] | 0.93 [0.88, 0.95] | 5.14 [2.95, 7.54] | 88 [85, 90] | 151 [133, 171] | 0.18 [0.10, 0.27] | – | – | – | 39 | 4 / 95 / 4 | 0.36 | beyond_gaia_baseline;gaia_acceleration | 426 | False | not_converged;e_at_limit |
| TIC303427297.01_pg | B | 69.0 [68.9, 69.2] | 0.88 [0.74, 0.94] | – | – | – | – | – | 0.45 | 33.1 [14.2, 69.1] | 39 | 0 / – / 222 | 0.31 | e_grid_edge;alias_ambiguous | 824 | True | e_at_limit |
| TIC28359831.01_pg | B | 19.7 [19.7, 19.7] | 0.92 [0.82, 0.94] | 0.64 [0.50, 0.90] | 113 [103, 130] | 142 [127, 155] | 26.83 [14.86, 70.68] | – | – | – | 38 | 5 / 109 / 0 | 0.26 | gaia_acceleration | 903 | True | e_at_limit |
| TIC33742428.01_pg | B | 26.4 [26.3, 26.4] | 0.91 [0.80, 0.94] | 2.97 [2.13, 4.08] | 58 [44, 69] | 129 [85, 154] | 16.86 [7.14, 39.10] | – | – | – | 38 | 1 / 89 / 6 | 0.35 |  | 394 | False | not_converged;e_at_limit |
| TIC25226885.01_pg | B | 10.5 [10.5, 10.5] | 0.79 [0.42, 0.93] | 1.30 [0.93, 2.21] | 79 [75, 83] | 61 [55, 68] | 377.14 [145.04, 1000.00] | – | – | – | 38 | 8 / 111 / 5 | 0.24 |  | 953 | True | clean |
| TIC265139391.01_pg | B | 210.6 [209.7, 211.5] | 0.92 [0.78, 0.94] | 0.89 [0.65, 1.22] | 113 [102, 125] | 138 [117, 148] | 0.52 [0.36, 0.76] | – | – | – | 38 | 4 / 101 / 1 | 0.24 | gaia_acceleration | 376 | False | not_converged;e_at_limit |
| TIC290170195.01_pg | B | 4.0 [4.0, 4.0] | 0.88 [0.34, 0.94] | 5.90 [3.61, 8.78] | 70 [61, 77] | 87 [73, 106] | 1000.00 [1000.00, 1000.00] | – | 0.21 | 28.9 [9.8, 135.0] | 38 | – / 55 / 55 | 0.75 | alias_ambiguous | 366 | False | not_converged;e_at_limit;one_group |
| TIC34145330.01_pg | B | 5.5 [5.5, 5.5] | 0.92 [0.86, 0.94] | 0.45 [0.37, 0.55] | 124 [114, 137] | 40 [14, 60] | 12.48 [7.98, 19.17] | – | – | – | 38 | 0 / 107 / 1 | 0.37 | e_grid_edge;gaia_acceleration;alias_ambiguous | 882 | True | e_at_limit |
| TIC159202185.01_pg | B | 16.0 [16.0, 16.0] | 0.90 [0.56, 0.94] | 3.27 [2.53, 4.38] | 84 [78, 90] | 107 [100, 114] | 2.69 [1.60, 5.17] | – | 0.09 | 20.1 [7.3, 54.6] | 38 | 5 / 77 / 41 | 0.45 |  | 625 | False | not_converged;e_at_limit |
| TIC99028319.01_pg | A | 195.4 [194.4, 196.6] | 0.10 [0.02, 0.20] | 0.43 [0.37, 0.50] | 86 [80, 91] | 122 [116, 129] | 0.02 [0.02, 0.02] | – | 0.85 | 23.1 [19.7, 26.8] | 38 | – / 53 / 50 | 0.34 |  | 1906 | True | clean |
| TIC364186197.01_pg | B | 99.6 [99.2, 100.3] | 0.22 [0.07, 0.54] | 0.21 [0.17, 0.26] | 36 [26, 46] | 126 [94, 168] | 0.13 [0.10, 0.16] | – | – | – | 37 | 3 / 94 / 5 | 0.37 | gaia_acceleration | 1042 | True | clean |
| TIC370134610.01_pg | A | 112.0 [111.6, 112.4] | 0.11 [0.03, 0.26] | 0.09 [0.08, 0.10] | 87 [79, 96] | 96 [88, 104] | 0.13 [0.11, 0.15] | – | 1.25 | 27.1 [22.9, 31.9] | 37 | – / 72 / 26 | 0.36 | alias_ambiguous | 1892 | True | clean |
| TIC259006174.01_pg | B | 1266.6 [1225.8, 1382.9] | 0.92 [0.65, 0.94] | 0.11 [0.06, 0.14] | 123 [113, 136] | 69 [38, 88] | 0.00 [0.00, 0.01] | – | – | – | 37 | 2 / 94 / 6 | 0.24 | gaia_acceleration;alias_ambiguous | 877 | True | e_at_limit |
| TIC201747686.01_pg | B | 26.4 [26.4, 26.5] | 0.92 [0.81, 0.94] | 0.96 [0.67, 1.33] | 88 [83, 95] | 14 [4, 23] | 3.34 [1.87, 6.10] | – | – | – | 37 | 5 / 99 / 1 | 0.42 | e_grid_edge | 450 | False | not_converged;e_at_limit |
| TIC170735592.01_gaia | G | 122.9 [122.5, 123.3] | 0.31 [0.11, 0.83] | 0.11 [0.10, 0.15] | 79 [71, 86] | 1 [174, 10] | 1.51 [1.27, 2.20] | – | – | – | 36 | 3 / 101 / 3 | 0.24 | gaia_scan_alias;alias_ambiguous | 1602 | True | clean |
| TIC1449640.01_pg | B | 25.1 [25.0, 25.1] | 0.33 [0.15, 0.55] | 0.12 [0.11, 0.13] | 94 [87, 100] | 80 [73, 87] | 1.08 [0.95, 1.24] | – | – | – | 36 | 2 / 88 / 10 | 0.19 | alias_ambiguous | 1547 | True | clean |
| TIC219707463.01_pg | B | 23.4 [23.4, 23.5] | 0.91 [0.80, 0.94] | – | – | – | – | 21 [16, 24] | 1.36 | – | 36 | 87 / 11 / 2 | 0.30 | gaia_acceleration;alias_ambiguous | 471 | False | not_converged;e_at_limit |
| TIC16805617.01_pg | B | 45.2 [45.1, 45.3] | 0.67 [0.16, 0.92] | 0.28 [0.23, 0.45] | 93 [88, 101] | 60 [51, 68] | 0.04 [0.03, 0.06] | – | – | – | 36 | – / 99 / 1 | 0.28 |  | 677 | True | clean |
| TIC266845051.01_gaia | G | 2406.4 [2291.6, 2454.6] | 0.93 [0.88, 0.94] | 1.80 [0.88, 3.06] | 89 [79, 97] | 35 [11, 60] | 0.36 [0.17, 0.63] | – | – | – | 35 | 1 / 96 / 1 | 0.35 | e_grid_edge;alias_ambiguous | 628 | False | not_converged;e_at_limit |
| TIC458479571.01_pg | B | 225.2 [223.5, 225.9] | 0.92 [0.82, 0.94] | 0.18 [0.12, 0.24] | 99 [90, 110] | 44 [33, 58] | 0.08 [0.05, 0.11] | – | – | – | 34 | 0 / 88 / 8 | 0.31 | e_grid_edge | 513 | False | not_converged;e_at_limit |
| TIC177631209.01_gaia | G | 59.9 [59.9, 59.9] | 0.93 [0.89, 0.95] | – | – | – | – | 90 [73, 109] | 6.86 | 1569.5 [887.5, 2189.6] | 34 | 38 / 11 / 57 | 0.65 | alias_ambiguous | 1336 | True | e_at_limit;one_group |
| TIC142852841.01_pg | B | 205.2 [204.7, 205.8] | 0.92 [0.87, 0.94] | 0.27 [0.19, 0.35] | 80 [71, 85] | 11 [1, 23] | 0.11 [0.08, 0.15] | – | – | – | 34 | 7 / 87 / 8 | 0.30 | e_grid_edge | 933 | True | e_at_limit |
| TIC293689267.01_pg | B | 100.5 [100.0, 100.9] | 0.80 [0.38, 0.93] | 0.30 [0.22, 0.44] | 133 [122, 144] | 59 [20, 122] | 0.03 [0.02, 0.04] | – | – | – | 33 | – / 88 / 4 | 0.33 | gaia_acceleration;alias_ambiguous | 1067 | True | clean |
| TIC117516791.01_pg | B | 3368.6 [3139.9, 3492.2] | 0.92 [0.85, 0.94] | 2.26 [0.91, 4.70] | 92 [86, 101] | 117 [81, 154] | 0.88 [0.32, 2.32] | – | – | – | 33 | – / 83 / 5 | 0.46 | longer_than_data;e_grid_edge;beyond_gaia_baseline;gaia_acceleration | 416 | False | not_converged;e_at_limit |
| TIC307084982.01_pg | B | 739.6 [719.6, 776.2] | 0.92 [0.83, 0.94] | 0.31 [0.22, 0.42] | 88 [78, 94] | 154 [145, 162] | 0.09 [0.06, 0.12] | – | – | – | 33 | 1 / 85 / 0 | 0.37 | e_grid_edge;alias_ambiguous | 551 | False | not_converged;e_at_limit |
| TIC292321872.01_pg | A | 50.3 [50.2, 50.4] | 0.65 [0.15, 0.92] | 0.11 [0.08, 0.17] | 96 [88, 109] | 149 [128, 171] | 0.36 [0.27, 0.62] | – | 0.94 | 30.2 [21.2, 207.9] | 33 | – / 36 / 63 | 0.54 |  | 529 | False | not_converged;one_group |
| TIC405387285.01_pg | B | 7.7 [7.7, 7.7] | 0.84 [0.69, 0.93] | – | – | – | – | – | 0.42 | 43.8 [29.8, 94.2] | 33 | – / 5 / 90 | 0.41 |  | 1118 | True | clean |
| TIC202134374.01_pg | T | 130.9 [129.4, 131.6] | 0.68 [0.30, 0.93] | – | – | – | – | 4048 [3281, 7514] | 1000.00 | – | 33 | 151 / 15 / 2 | 0.47 | alias_ambiguous | 467 | False | not_converged |
| TIC256640561.01_pg | B | 11.4 [11.4, 11.4] | 0.42 [0.10, 0.93] | 3.64 [2.99, 6.23] | 81 [73, 86] | 22 [14, 30] | 1000.00 [1000.00, 1000.00] | – | – | – | 33 | 1 / 106 / 0 | 0.34 |  | 741 | True | clean |
| TIC270517432.01_pg | B | 228.9 [227.9, 229.8] | 0.92 [0.86, 0.94] | 0.24 [0.18, 0.30] | 105 [100, 113] | 56 [49, 65] | 0.62 [0.44, 0.83] | – | – | – | 33 | – / 85 / 17 | 0.25 | e_grid_edge | 1381 | True | e_at_limit |
| TIC260703820.01_pg | B | 194.7 [193.5, 220.5] | 0.92 [0.86, 0.94] | 2.18 [1.60, 3.17] | 103 [76, 124] | 67 [49, 88] | 1.04 [0.67, 1.74] | – | – | – | 32 | – / 80 / 16 | 0.29 | e_grid_edge;gaia_acceleration | 408 | False | not_converged;e_at_limit |
| TIC288882010.01_pg | B | 19.7 [19.7, 19.7] | 0.90 [0.78, 0.94] | 0.90 [0.62, 1.17] | 99 [94, 104] | 72 [64, 80] | 17.39 [7.49, 35.40] | – | – | – | 32 | 2 / 85 / 2 | 0.24 | gaia_acceleration | 534 | False | not_converged;e_at_limit |
| TIC229143092.01_pg | T | 66.8 [66.7, 66.9] | 0.63 [0.35, 0.91] | – | – | – | – | 55 [47, 63] | 0.77 | 239.7 [142.5, 1194.2] | 32 | 58 / 5 / 38 | 0.41 | alias_ambiguous | 1133 | True | clean |
| TIC389525208.01_pg | B | 41.8 [41.8, 41.9] | 0.91 [0.76, 0.94] | 3.07 [2.16, 4.25] | 85 [79, 89] | 71 [65, 78] | 117.25 [43.35, 302.33] | – | – | – | 32 | – / 87 / 6 | 0.39 | e_grid_edge | 1011 | True | e_at_limit |
| TIC11286209.01_pg | B | 9.8 [9.8, 9.9] | 0.92 [0.86, 0.94] | 0.66 [0.49, 0.89] | 88 [83, 91] | 42 [33, 48] | 49.13 [26.86, 93.67] | – | 14.03 | 393.0 [140.4, 2061.2] | 32 | 9 / 36 / 90 | 0.58 | e_grid_edge;alias_ambiguous | 367 | False | not_converged;e_at_limit;one_group |
| TIC407147727.01_pg | B | 101.7 [101.4, 102.0] | 0.88 [0.65, 0.94] | 0.47 [0.34, 0.64] | 121 [112, 132] | 6 [167, 26] | 0.17 [0.12, 0.24] | – | – | – | 32 | 3 / 83 / 6 | 0.36 | e_grid_edge;gaia_acceleration | 878 | True | e_at_limit |
| TIC193537392.01_pg | T | 6.5 [6.5, 6.5] | 0.87 [0.47, 0.93] | – | – | – | – | 37 [31, 43] | 4.67 | – | 32 | 69 / 8 / – | 0.30 | e_grid_edge;alias_ambiguous | 872 | True | e_at_limit |
| TIC99784331.01_pg | A | 88.2 [88.0, 88.5] | 0.92 [0.85, 0.94] | 0.75 [0.53, 1.00] | 93 [83, 105] | 158 [145, 172] | 0.64 [0.44, 0.91] | 23 [18, 29] | 0.27 | – | 32 | 46 / 43 / 2 | 1.00 | e_grid_edge;alias_ambiguous | 773 | True | e_at_limit;one_group |
| TIC119327278.01_gaia | G | 7.4 [7.4, 7.4] | 0.29 [0.17, 0.42] | – | – | – | – | – | 0.17 | 8.2 [7.3, 9.3] | 32 | 2 / 4 / 111 | 0.25 | gaia_scan_alias | 1406 | True | clean |
| TIC451211626.01_pg | B | 2129.5 [1902.9, 2234.0] | 0.90 [0.53, 0.94] | 0.87 [0.39, 2.17] | 97 [87, 111] | 98 [71, 112] | 0.10 [0.04, 0.25] | – | – | – | 31 | 1 / 85 / – | 0.30 | gaia_acceleration | 512 | False | not_converged;e_at_limit |
| TIC399253092.01_pg | A | 463.4 [456.9, 474.9] | 0.92 [0.88, 0.94] | 0.24 [0.18, 0.32] | 83 [76, 89] | 164 [155, 174] | 0.16 [0.12, 0.21] | 24 [15, 40] | 0.14 | – | 31 | 26 / 64 / 1 | 0.44 | e_grid_edge;alias_ambiguous | 504 | False | not_converged;e_at_limit |
| TIC381857817.01_pg | T | 15.4 [15.4, 15.4] | 0.38 [0.12, 0.83] | – | – | – | – | 50 [43, 56] | 1.79 | – | 31 | 65 / 6 / – | 0.31 | alias_ambiguous | 1469 | True | clean |
| TIC423387084.01_pg | B | 4.3 [4.3, 4.3] | 0.92 [0.82, 0.94] | 4.30 [3.10, 6.68] | 70 [54, 82] | 100 [87, 111] | 1000.00 [1000.00, 1000.00] | – | – | – | 31 | 11 / 108 / 7 | 0.24 | alias_ambiguous | 382 | False | not_converged;e_at_limit |
| TIC300293197.01_pg | B | 67.5 [67.3, 67.8] | 0.25 [0.09, 0.42] | – | – | – | – | – | 0.24 | 8.1 [7.0, 9.5] | 31 | 2 / – / 110 | 0.20 |  | 1169 | True | clean |
| TIC164554097.01_pg | B | 100.0 [99.6, 101.3] | 0.19 [0.04, 0.89] | 0.09 [0.08, 0.13] | 42 [32, 62] | 174 [154, 14] | 0.22 [0.19, 0.33] | – | – | – | 31 | 2 / 79 / 0 | 0.31 | gaia_acceleration | 559 | False | not_converged |
| TIC138333980.01_pg | B | 326.5 [324.5, 328.9] | 0.92 [0.86, 0.94] | 0.66 [0.54, 0.81] | 80 [74, 84] | 94 [89, 100] | 0.08 [0.06, 0.10] | – | – | – | 31 | – / 89 / 20 | 0.42 | e_grid_edge | 1229 | True | e_at_limit |
| TIC257648522.01_pg | B | 25.2 [25.1, 25.2] | 0.92 [0.85, 0.94] | 3.35 [2.45, 4.54] | 97 [90, 103] | 10 [4, 15] | 28.29 [12.30, 63.77] | – | – | – | 31 | 3 / 80 / 0 | 0.36 | e_grid_edge | 438 | False | not_converged;e_at_limit |
| TIC371839073.01_gaia | G | 126.9 [125.9, 127.2] | 0.90 [0.67, 0.94] | – | – | – | – | 107 [90, 122] | 2.10 | – | 30 | 78 / 10 / 2 | 0.39 | e_grid_edge | 580 | False | not_converged;e_at_limit |
| TIC392909786.01_pg | B | 82.7 [82.6, 82.8] | 0.93 [0.87, 0.95] | 1.45 [1.16, 1.74] | 108 [102, 113] | 121 [116, 127] | 0.45 [0.35, 0.56] | – | – | – | 30 | 4 / 95 / 13 | 0.26 | e_grid_edge;alias_ambiguous | 796 | True | e_at_limit |
| TIC229687624.01_pg | T | 500.6 [494.9, 505.8] | 0.92 [0.85, 0.94] | – | – | – | – | 7 [6, 8] | 0.03 | – | 30 | 70 / 6 / 2 | 0.15 | e_grid_edge | 697 | True | e_at_limit |
| TIC66355834.01_pg | T | 732.4 [716.9, 746.0] | 0.91 [0.71, 0.94] | – | – | – | – | 77 [58, 93] | 0.17 | – | 30 | 90 / 8 / 20 | 0.32 | alias_ambiguous | 830 | True | e_at_limit |
| TIC296672022.01_pg | A | 85.8 [85.7, 85.9] | 0.91 [0.80, 0.94] | 0.24 [0.17, 0.32] | 57 [43, 66] | 1 [154, 37] | 0.42 [0.28, 0.58] | – | 0.23 | 16.6 [5.8, 28.8] | 29 | – / 52 / 40 | 0.40 | alias_ambiguous | 865 | True | e_at_limit |
| TIC396170777.01_pg | B | 42.9 [42.8, 43.1] | 0.92 [0.79, 0.94] | 0.27 [0.19, 0.38] | 106 [97, 120] | 22 [7, 35] | 0.88 [0.58, 1.37] | – | – | – | 29 | 1 / 80 / 6 | 0.30 |  | 399 | False | not_converged;e_at_limit |
| TIC347448707.01_pg | B | 16.1 [16.0, 16.1] | 0.92 [0.83, 0.94] | – | – | – | – | – | 0.57 | 69.4 [29.1, 138.3] | 29 | 13 / 1 / 290 | 0.41 | alias_ambiguous | 369 | False | not_converged;e_at_limit |
| TIC1003831.01_pg | B | 23.8 [23.8, 23.8] | 0.90 [0.74, 0.94] | 0.24 [0.16, 0.30] | 98 [93, 105] | 133 [126, 142] | 0.50 [0.32, 0.66] | – | – | – | 29 | – / 77 / 11 | 0.32 |  | 1195 | True | e_at_limit |
| TIC141809359.01_pg | T | 1301.9 [1200.8, 1332.2] | 0.91 [0.77, 0.94] | – | – | – | – | 209 [175, 249] | 0.29 | – | 29 | 63 / 11 / 13 | 0.19 | e_grid_edge | 376 | False | not_converged;e_at_limit |
| TIC410418820.01_pg | B | 99.4 [99.1, 99.8] | 0.31 [0.14, 0.54] | 0.21 [0.18, 0.24] | 133 [124, 142] | 97 [87, 110] | 0.18 [0.15, 0.21] | – | 1.09 | 16.4 [11.2, 22.0] | 29 | 0 / 57 / 28 | 0.48 | gaia_acceleration | 1837 | True | clean |
| TIC286355915.01_pg | B | 130.0 [129.1, 130.5] | 0.91 [0.61, 0.94] | 0.21 [0.15, 0.40] | 95 [90, 102] | 40 [32, 46] | 0.28 [0.20, 0.58] | – | – | – | 29 | 17 / 86 / 2 | 0.36 | alias_ambiguous | 432 | False | not_converged;e_at_limit |
| TIC119058688.01_pg | B | 12.6 [12.6, 12.6] | 0.91 [0.74, 0.94] | 3.16 [2.30, 4.12] | 91 [78, 98] | 19 [4, 30] | 21.67 [9.89, 44.16] | – | – | – | 29 | 19 / 81 / 5 | 0.46 | e_grid_edge;alias_ambiguous | 399 | False | not_converged;e_at_limit |
| TIC201293780.01_pg | B | 101.4 [101.2, 101.6] | 0.91 [0.80, 0.94] | 0.79 [0.58, 1.00] | 129 [117, 142] | 164 [126, 20] | 0.54 [0.38, 0.72] | 142 [112, 171] | 2.06 | – | 29 | 30 / 75 / 1 | 0.47 | e_grid_edge;gaia_acceleration | 768 | True | e_at_limit |
| TIC25354620.01_pg | B | 56.3 [56.3, 56.6] | 0.75 [0.34, 0.93] | – | – | – | – | – | 2.86 | 83.0 [43.7, 522.5] | 28 | – / 8 / 80 | 0.56 | alias_ambiguous | 704 | True | one_group |
| TIC139378835.01_pg | B | 13.1 [13.1, 13.1] | 0.92 [0.86, 0.94] | 7.96 [5.79, 9.99] | 101 [96, 107] | 155 [144, 166] | 1000.00 [1000.00, 1000.00] | – | – | – | 28 | 7 / 79 / 14 | 0.39 | e_grid_edge;alias_ambiguous | 606 | False | not_converged;e_at_limit |
| TIC231833204.01_pg | T | 610.5 [574.9, 628.8] | 0.92 [0.87, 0.94] | – | – | – | – | 909 [605, 1379] | 9.85 | – | 28 | 64 / 3 / 2 | 0.29 | e_grid_edge;alias_ambiguous | 421 | False | not_converged;e_at_limit |
| TIC97833468.01_pg | B | 12.6 [12.5, 12.6] | 0.92 [0.86, 0.94] | – | – | – | – | – | 108.99 | 1083.5 [415.0, 2568.4] | 28 | 3 / 11 / 245 | 0.42 | alias_ambiguous | 321 | False | not_converged;e_at_limit |
| TIC191965113.01_pg | B | 205.1 [200.2, 207.2] | 0.87 [0.50, 0.94] | 0.31 [0.19, 0.46] | 73 [62, 82] | 83 [73, 97] | 0.71 [0.42, 1.15] | – | – | – | 28 | – / 77 / 3 | 0.42 | e_grid_edge;alias_ambiguous | 409 | False | not_converged;e_at_limit |
| TIC459809633.01_pg | B | 6.7 [6.6, 6.7] | 0.89 [0.65, 0.94] | 2.43 [1.53, 3.39] | 83 [77, 87] | 75 [64, 80] | 3.15 [1.23, 7.10] | – | – | – | 27 | 14 / 88 / – | 0.20 | alias_ambiguous | 558 | False | not_converged;e_at_limit |
| TIC184246521.01_pg | A | 100.7 [100.4, 100.9] | 0.66 [0.35, 0.90] | 0.31 [0.24, 0.52] | 59 [43, 71] | 71 [54, 87] | 2.40 [1.68, 5.31] | – | – | – | 27 | 22 / 74 / – | 0.45 | gaia_acceleration | 1161 | True | clean |
| TIC343667351.01_pg | B | 14.3 [14.3, 14.3] | 0.91 [0.82, 0.94] | 0.68 [0.48, 0.91] | 93 [85, 102] | 57 [43, 69] | 243.00 [91.59, 641.62] | – | 1.39 | 90.9 [36.9, 203.3] | 27 | 0 / 39 / 56 | 0.41 | e_grid_edge;alias_ambiguous | 570 | False | not_converged;e_at_limit |
| TIC307433122.01_pg | B | 237.7 [235.7, 239.4] | 0.91 [0.80, 0.94] | 0.44 [0.29, 0.62] | 100 [93, 107] | 45 [35, 54] | 0.06 [0.04, 0.08] | – | – | – | 27 | 3 / 73 / 3 | 0.22 |  | 495 | False | not_converged;e_at_limit |
| TIC382425148.01_pg | T | 39.4 [39.3, 39.4] | 0.91 [0.78, 0.94] | 0.08 [0.05, 0.11] | 115 [99, 131] | 102 [55, 164] | 0.23 [0.15, 0.34] | 22 [18, 27] | 0.54 | 1583.9 [477.7, 3444.6] | 27 | 43 / 26 / 66 | 0.41 | alias_ambiguous | 579 | False | not_converged;e_at_limit |
| TIC150251466.01_pg | A | 312.4 [305.2, 322.0] | 0.88 [0.70, 0.94] | 0.16 [0.10, 0.23] | 77 [65, 86] | 96 [86, 117] | 0.11 [0.07, 0.15] | – | 0.81 | 21.1 [7.6, 504.6] | 26 | – / 30 / 146 | 0.46 | e_grid_edge;alias_ambiguous | 402 | False | not_converged;e_at_limit |
| TIC52924466.01_pg | B | 182.3 [180.9, 190.4] | 0.90 [0.74, 0.94] | 0.52 [0.33, 0.87] | 82 [75, 91] | 69 [63, 77] | 0.08 [0.05, 0.14] | – | – | – | 26 | – / 75 / 1 | 0.41 | e_grid_edge;alias_ambiguous | 408 | False | not_converged;e_at_limit |
| TIC322549898.01_pg | A | 2666.0 [2543.7, 2731.2] | 0.93 [0.88, 0.94] | 2.75 [1.33, 4.60] | 83 [71, 97] | 160 [106, 26] | 0.21 [0.10, 0.37] | – | – | – | 26 | 24 / 73 / 1 | 0.26 | e_grid_edge;beyond_gaia_baseline | 548 | False | not_converged;e_at_limit |
| TIC9033144.01_pg | B | 105.5 [105.1, 107.0] | 0.84 [0.64, 0.93] | 0.14 [0.10, 0.24] | 92 [86, 101] | 34 [23, 42] | 0.08 [0.06, 0.14] | – | – | – | 26 | – / 71 / 9 | 0.44 |  | 523 | False | not_converged |
| TIC230050959.01_pg | B | 3750.5 [3520.0, 3853.9] | 0.93 [0.86, 0.94] | 45.59 [24.19, 70.49] | 95 [93, 99] | 82 [60, 106] | 393.42 [61.26, 1000.00] | – | – | – | 25 | – / 72 / 1 | 0.23 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 507 | False | not_converged;e_at_limit |
| TIC279537689.01_pg | B | 233.5 [228.8, 235.7] | 0.92 [0.86, 0.94] | – | – | – | – | – | 1.01 | 41.5 [24.4, 79.7] | 25 | – / 24 / 70 | 0.52 | e_grid_edge;alias_ambiguous | 604 | False | not_converged;e_at_limit;one_group |
| TIC367448265.01_pg | B | 227.6 [225.7, 229.5] | 0.91 [0.79, 0.94] | 0.81 [0.54, 1.02] | 106 [99, 118] | 134 [127, 139] | 1.04 [0.67, 1.40] | – | – | – | 25 | 4 / 75 / 23 | 0.27 | e_grid_edge;alias_ambiguous | 440 | False | not_converged;e_at_limit |
| TIC421714420.01_pg | B | 254.1 [253.1, 257.1] | 0.86 [0.40, 0.94] | 7.98 [5.63, 12.31] | 91 [86, 102] | 72 [68, 82] | 100.91 [30.05, 409.81] | – | – | – | 25 | – / 81 / 0 | 0.40 |  | 443 | False | not_converged;e_at_limit |
| TIC138650903.01_pg | B | 19.1 [19.0, 19.1] | 0.92 [0.83, 0.94] | 5.39 [3.84, 6.56] | 84 [80, 88] | 1 [173, 8] | 66.05 [27.84, 119.17] | – | – | – | 25 | 1 / 71 / 3 | 0.44 | e_grid_edge | 1077 | True | e_at_limit |
| TIC123153249.01_pg | A | 72.5 [72.3, 72.7] | 0.90 [0.51, 0.94] | 0.91 [0.48, 1.37] | 92 [80, 98] | 102 [95, 111] | 0.47 [0.22, 0.77] | – | – | – | 25 | – / 77 / 13 | 0.28 | alias_ambiguous | 450 | False | not_converged;e_at_limit |
| TIC8245065.01_pg | A | 55.9 [55.8, 56.2] | 0.92 [0.82, 0.94] | 1.88 [1.30, 2.58] | 108 [99, 119] | 105 [88, 118] | 7.57 [3.69, 15.65] | 7 [5, 9] | 0.16 | – | 24 | 30 / 59 / 1 | 0.95 |  | 402 | False | not_converged;e_at_limit;one_group |
| TIC229808144.01_pg | B | 99.8 [99.6, 100.1] | 0.91 [0.73, 0.94] | 0.45 [0.30, 0.63] | 115 [107, 128] | 100 [87, 114] | 0.98 [0.60, 1.54] | – | – | – | 24 | 4 / 69 / 6 | 0.28 | e_grid_edge;gaia_acceleration | 842 | True | e_at_limit |
| TIC233169434.01_pg | T | 6.0 [6.0, 6.0] | 0.93 [0.86, 0.94] | – | – | – | – | 76 [66, 87] | 162.02 | – | 24 | 61 / 2 / 1 | 0.18 | alias_ambiguous | 586 | False | not_converged;e_at_limit |
| TIC441804674.01_pg | T | 583.6 [566.4, 598.7] | 0.93 [0.87, 0.94] | – | – | – | – | 9431 [7613, 11322] | 1000.00 | – | 24 | 62 / 8 / 7 | 0.50 | e_grid_edge;alias_ambiguous | 398 | False | not_converged;e_at_limit |
| TIC60658382.01_pg | B | 41.2 [41.0, 41.3] | 0.92 [0.85, 0.94] | 1.64 [1.24, 2.18] | 93 [89, 101] | 121 [112, 128] | 1.87 [1.31, 2.74] | – | – | – | 24 | – / 68 / 1 | 0.28 | e_grid_edge;gaia_acceleration | 421 | False | not_converged;e_at_limit |
| TIC96106862.01_pg | B | 49.9 [49.8, 50.0] | 0.92 [0.81, 0.94] | 0.31 [0.22, 0.41] | 113 [104, 126] | 14 [172, 32] | 0.43 [0.29, 0.60] | – | – | – | 23 | 1 / 68 / 0 | 0.39 | e_grid_edge;gaia_acceleration | 343 | False | not_converged;e_at_limit |
| TIC252791409.01_pg | B | 507.9 [496.0, 537.5] | 0.83 [0.66, 0.93] | – | – | – | – | – | 0.72 | 17.4 [10.1, 46.6] | 23 | – / 7 / 62 | 0.38 | alias_ambiguous | 401 | False | not_converged |
| TIC269701147.01_pg | B | 2310.1 [2216.2, 2352.7] | 0.93 [0.86, 0.95] | 1.36 [0.69, 1.93] | 91 [90, 93] | 25 [12, 35] | 0.03 [0.02, 0.04] | – | – | – | 23 | 3 / 67 / 1 | 0.34 | gaia_acceleration | 575 | False | not_converged;e_at_limit |
| TIC267195931.01_pg | B | 78.1 [77.8, 78.4] | 0.19 [0.07, 0.39] | – | – | – | – | – | 0.35 | 9.3 [8.1, 10.7] | 23 | 1 / – / 90 | 0.24 |  | 1676 | True | clean |
| TIC258826816.01_pg | A | 389.7 [387.2, 392.0] | 0.93 [0.90, 0.95] | 0.33 [0.26, 0.39] | 73 [66, 77] | 75 [65, 84] | 0.07 [0.06, 0.09] | – | – | – | 23 | 1 / 67 / 23 | 0.31 | e_grid_edge | 1076 | True | e_at_limit |
| TIC124199788.01_pg | A | 12.6 [12.6, 12.6] | 0.44 [0.14, 0.89] | 0.18 [0.15, 0.27] | 83 [71, 94] | 51 [41, 61] | 0.04 [0.03, 0.06] | – | 0.35 | 34.6 [26.5, 117.3] | 23 | 4 / 36 / 46 | 0.38 | alias_ambiguous | 784 | True | clean |
| TIC30028394.01_pg | T | 23.5 [23.4, 23.5] | 0.85 [0.26, 0.94] | 0.24 [0.16, 0.36] | 102 [91, 117] | 108 [95, 131] | 2.29 [1.27, 4.73] | 19 [16, 23] | 0.63 | – | 23 | 45 / 30 / 10 | 1.00 | alias_ambiguous | 570 | False | not_converged;one_group |
| TIC350141132.01_pg | B | 32.0 [31.9, 32.0] | 0.66 [0.32, 0.87] | – | – | – | – | – | 0.34 | 18.7 [15.1, 29.7] | 23 | – / 14 / 62 | 0.47 | alias_ambiguous | 812 | True | clean |
| TIC431338625.01_pg | A | 100.6 [100.2, 101.1] | 0.89 [0.31, 0.94] | – | – | – | – | 19 [15, 23] | 0.20 | – | 23 | 55 / 20 / 19 | 0.45 | alias_ambiguous | 783 | True | e_at_limit |
| TIC365070128.01_pg | B | 41.5 [41.4, 41.6] | 0.87 [0.61, 0.94] | 0.45 [0.32, 0.68] | 70 [59, 77] | 94 [84, 105] | 0.83 [0.54, 1.44] | – | – | – | 23 | – / 69 / 0 | 0.32 | alias_ambiguous | 835 | True | e_at_limit |
| TIC90836525.01_pg | T | 160.6 [159.8, 161.2] | 0.39 [0.17, 0.84] | – | – | – | – | 213 [169, 265] | 2.02 | – | 23 | 55 / 6 / – | 0.78 | alias_ambiguous | 940 | True | one_group |
| TIC98828631.01_pg | A | 20.9 [20.9, 20.9] | 0.34 [0.12, 0.59] | – | – | – | – | 41 [36, 47] | 1.36 | – | 23 | 62 / 3 / 15 | 0.68 | alias_ambiguous | 1237 | True | one_group |
| TIC323292655.01_pg | B | 100.2 [99.6, 100.7] | 0.30 [0.08, 0.88] | 0.37 [0.32, 0.59] | 115 [108, 124] | 103 [96, 111] | 0.21 [0.18, 0.34] | – | – | – | 22 | 3 / 66 / 10 | 0.32 | gaia_acceleration;alias_ambiguous | 1053 | True | clean |
| TIC14826027.01_gaia | G | 5.4 [5.4, 5.4] | 0.93 [0.88, 0.94] | – | – | – | – | – | 1.99 | 257.6 [148.7, 448.0] | 22 | 2 / 5 / 78 | 0.43 | e_grid_edge;alias_ambiguous | 433 | False | not_converged;e_at_limit |
| TIC57297550.01_gaia | G | 272.1 [264.9, 285.9] | 0.90 [0.41, 0.94] | – | – | – | – | – | 37.24 | 234.8 [24.4, 608.5] | 22 | 3 / 1 / 115 | 0.60 | gaia_acceleration;alias_ambiguous | 363 | False | not_converged;e_at_limit;one_group |
| TIC162035117.01_pg | B | 200.5 [198.9, 201.7] | 0.88 [0.72, 0.94] | 0.27 [0.20, 0.38] | 71 [56, 81] | 161 [148, 174] | 0.08 [0.06, 0.11] | – | – | – | 22 | – / 64 / 6 | 0.30 | e_grid_edge | 702 | True | e_at_limit |
| TIC356641568.01_pg | B | 1752.9 [1496.8, 1942.1] | 0.90 [0.75, 0.94] | – | – | – | – | – | 0.18 | 6.7 [2.9, 16.4] | 22 | – / 13 / 56 | 0.31 | alias_ambiguous | 370 | False | not_converged;e_at_limit |
| TIC302668828.01_pg | B | 189.2 [187.3, 191.2] | 0.93 [0.88, 0.94] | 0.67 [0.49, 1.04] | 93 [84, 103] | 150 [139, 164] | 0.20 [0.15, 0.33] | – | – | – | 21 | 5 / 64 / 2 | 0.35 | e_grid_edge;alias_ambiguous | 374 | False | not_converged;e_at_limit |
| TIC270219706.01_pg | B | 4.5 [4.5, 4.5] | 0.91 [0.81, 0.94] | 0.32 [0.26, 0.40] | 97 [90, 108] | 110 [104, 118] | 29.42 [16.24, 54.49] | – | – | – | 21 | – / 64 / 3 | 0.38 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1033 | True | e_at_limit |
| TIC142677613.01_pg | A | 1749.4 [1536.4, 1883.9] | 0.87 [0.51, 0.94] | 0.11 [0.09, 0.15] | 74 [58, 94] | 104 [83, 121] | 0.01 [0.01, 0.02] | – | 0.33 | 5.3 [1.5, 13.9] | 21 | 1 / 37 / 40 | 0.41 | gaia_acceleration;alias_ambiguous | 725 | True | e_at_limit |
| TIC61120063.01_pg | T | 886.0 [884.6, 889.6] | 0.00 [0.00, 0.04] | – | – | – | – | 8995678 [7789996, 10410135] | 1000.00 | – | 21 | 55 / 13 / 1 | 1.00 |  | 430 | False | not_converged;one_group |
| TIC343127696.01_pg | B | 24.9 [24.9, 25.0] | 0.89 [0.71, 0.94] | 0.38 [0.27, 0.56] | 95 [80, 108] | 38 [16, 60] | 800.33 [286.19, 1000.00] | – | – | – | 21 | 1 / 64 / – | 0.29 | e_grid_edge;alias_ambiguous | 419 | False | not_converged;e_at_limit |
| TIC300161053.01_pg | B | 99.3 [98.9, 99.7] | 0.17 [0.05, 0.45] | 0.14 [0.12, 0.17] | 137 [127, 146] | 148 [132, 168] | 0.31 [0.26, 0.39] | – | – | – | 21 | 4 / 62 / 1 | 0.30 | gaia_acceleration;alias_ambiguous | 1529 | True | clean |
| TIC297701617.01_pg | A | 326.1 [322.7, 330.1] | 0.90 [0.74, 0.94] | 0.24 [0.17, 0.34] | 92 [80, 100] | 114 [103, 125] | 0.06 [0.05, 0.09] | – | 11.10 | 132.8 [55.0, 283.5] | 20 | – / 41 / 32 | 0.65 | alias_ambiguous | 469 | False | not_converged;e_at_limit;one_group |
| TIC229741985.01_gaia | G | 47.9 [47.7, 48.0] | 0.91 [0.77, 0.94] | 0.18 [0.14, 0.25] | 108 [92, 125] | 89 [66, 107] | 0.43 [0.32, 0.61] | – | – | – | 20 | 2 / 61 / 2 | 0.33 | beyond_gaia_baseline | 542 | False | not_converged;e_at_limit |
| TIC173077938.01_pg | B | 11.6 [11.6, 11.6] | 0.93 [0.89, 0.94] | 1.93 [1.56, 2.40] | 64 [47, 78] | 100 [73, 133] | 64.32 [35.44, 114.79] | – | – | – | 20 | 6 / 62 / 24 | 0.46 | e_grid_edge;alias_ambiguous | 809 | True | e_at_limit |
| TIC146344020.01_pg | B | 16.2 [16.1, 16.2] | 0.90 [0.74, 0.94] | – | – | – | – | – | 1.89 | 149.4 [76.7, 480.0] | 20 | 2 / 7 / 52 | 0.37 | e_grid_edge;alias_ambiguous | 429 | False | not_converged;e_at_limit |
| TIC28051929.01_pg | B | 160.6 [156.3, 166.1] | 0.89 [0.74, 0.94] | 0.16 [0.10, 0.23] | 73 [53, 101] | 138 [90, 175] | 0.04 [0.03, 0.06] | – | 0.40 | 20.3 [4.7, 60.7] | 19 | – / 25 / 53 | 0.56 | e_grid_edge;alias_ambiguous | 367 | False | not_converged;e_at_limit;one_group |
| TIC391550834.01_pg | B | 19.1 [19.0, 19.1] | 0.88 [0.66, 0.94] | 0.17 [0.10, 0.23] | 88 [81, 98] | 124 [113, 136] | 20.29 [6.43, 48.43] | – | 0.06 | 7.5 [1.4, 25.0] | 19 | – / 42 / 36 | 0.58 | alias_ambiguous | 459 | False | not_converged;e_at_limit;one_group |
| TIC174757717.01_pg | B | 426.5 [380.5, 448.5] | 0.84 [0.53, 0.93] | 0.21 [0.12, 0.40] | 107 [100, 120] | 132 [85, 150] | 0.06 [0.04, 0.12] | – | – | – | 19 | – / 60 / 12 | 0.47 | e_grid_edge;alias_ambiguous | 402 | False | not_converged |
| TIC12723924.01_pg | A | 225.6 [219.7, 226.9] | 0.87 [0.65, 0.94] | – | – | – | – | – | 7.97 | 119.2 [25.5, 433.8] | 19 | – / 17 / 62 | 0.43 |  | 528 | False | not_converged;e_at_limit |
| TIC266845051.01_pg | B | 9.9 [9.9, 9.9] | 0.92 [0.83, 0.94] | 0.40 [0.30, 0.54] | 92 [88, 96] | 30 [23, 37] | 4.50 [3.12, 7.04] | – | – | – | 19 | 22 / 56 / 1 | 0.35 | e_grid_edge;alias_ambiguous | 462 | False | not_converged;e_at_limit |
| TIC13068361.01_pg | B | 9.6 [9.6, 9.6] | 0.75 [0.22, 0.93] | 0.11 [0.08, 0.16] | 83 [67, 97] | 135 [120, 156] | 0.19 [0.14, 0.30] | – | – | – | 19 | – / 56 / 1 | 0.47 | e_grid_edge;alias_ambiguous | 828 | True | clean |
| TIC441422527.01_pg | B | 16.9 [16.8, 16.9] | 0.91 [0.78, 0.94] | 0.14 [0.09, 0.20] | 70 [54, 86] | 142 [115, 167] | 0.24 [0.16, 0.36] | – | 0.23 | 28.5 [11.4, 63.4] | 19 | – / 26 / 45 | 0.58 | alias_ambiguous | 406 | False | not_converged;e_at_limit;one_group |
| TIC458859193.01_pg | B | 7.7 [7.7, 7.7] | 0.89 [0.72, 0.94] | 0.44 [0.33, 0.60] | 110 [100, 123] | 27 [9, 42] | 1000.00 [1000.00, 1000.00] | – | – | – | 18 | 0 / 59 / – | 0.41 | e_grid_edge | 375 | False | not_converged;e_at_limit |
| TIC138726174.01_pg | T | 31.1 [31.1, 31.1] | 0.92 [0.82, 0.94] | – | – | – | – | 3929 [3308, 4560] | 1000.00 | – | 18 | 48 / 17 / 13 | 0.30 | e_grid_edge | 892 | True | e_at_limit |
| TIC10467747.01_pg | B | 2.1 [2.1, 2.1] | 0.92 [0.85, 0.94] | 1.27 [0.93, 1.77] | 78 [69, 85] | 54 [35, 76] | 74.13 [29.98, 192.05] | – | – | – | 18 | 21 / 56 / 6 | 0.51 | e_grid_edge;alias_ambiguous | 721 | True | e_at_limit;one_group |
| TIC5364915.01_pg | A | 371.0 [367.6, 374.1] | 0.91 [0.58, 0.94] | 8.80 [5.13, 12.81] | 66 [54, 72] | 90 [78, 103] | 10.50 [3.46, 18.52] | – | – | – | 18 | 0 / 58 / 18 | 0.32 | alias_ambiguous | 541 | False | not_converged;e_at_limit |
| TIC129810365.01_pg | B | 101.0 [100.2, 101.6] | 0.85 [0.27, 0.94] | 4.23 [3.00, 6.64] | 112 [101, 125] | 139 [123, 156] | 1.76 [1.04, 3.74] | – | – | – | 18 | 17 / 55 / 4 | 0.35 |  | 715 | True | e_at_limit |
| TIC136317809.01_pg | B | 38.6 [38.4, 38.7] | 0.25 [0.09, 0.84] | – | – | – | – | – | 0.53 | 18.8 [15.3, 61.0] | 17 | 2 / – / 53 | 0.30 |  | 767 | True | clean |
| TIC390632932.01_gaia | G | 2.0 [2.0, 2.0] | 0.92 [0.84, 0.94] | – | – | – | – | – | 222.63 | 2573.8 [580.2, 6741.9] | 17 | 0 / 11 / 77 | 0.57 | alias_ambiguous | 327 | False | not_converged;e_at_limit;one_group |
| TIC386431674.01_pg | B | 160.2 [158.7, 161.3] | 0.91 [0.78, 0.94] | 1.92 [1.29, 2.67] | 92 [87, 101] | 127 [120, 134] | 5.53 [2.78, 11.50] | – | – | – | 17 | – / 56 / 0 | 0.41 | e_grid_edge;gaia_acceleration | 550 | False | not_converged;e_at_limit |
| TIC224607716.01_gaia | G | 73.8 [73.7, 73.9] | 0.93 [0.86, 0.95] | 0.66 [0.47, 0.81] | 57 [42, 67] | 162 [102, 22] | 2.05 [1.35, 2.74] | 21 [15, 26] | 0.52 | – | 17 | 29 / 111 / 4 | 0.25 |  | 364 | False | not_converged;e_at_limit |
| TIC13070701.01_pg | B | 5.5 [5.5, 5.5] | 0.91 [0.75, 0.94] | 0.60 [0.36, 0.83] | 78 [68, 86] | 127 [106, 141] | 95.56 [22.66, 237.62] | – | 0.33 | 44.0 [22.7, 151.0] | 17 | 1 / 33 / 32 | 0.49 | e_grid_edge;gaia_acceleration | 358 | False | not_converged;e_at_limit |
| TIC357358259.01_pg | A | 19.1 [19.1, 19.1] | 0.71 [0.51, 0.90] | – | – | – | – | – | 3.00 | 101.2 [72.7, 187.9] | 17 | – / 21 / 48 | 0.47 | alias_ambiguous | 1035 | True | clean |
| TIC53059882.01_pg | B | 63.6 [63.4, 63.7] | 0.46 [0.11, 0.89] | – | – | – | – | – | 0.13 | 3.8 [2.7, 25.1] | 17 | 1 / – / 49 | 0.38 | e_grid_edge | 621 | False | not_converged |
| TIC278826516.01_pg | T | 3154.1 [3040.8, 3233.9] | 0.93 [0.89, 0.95] | – | – | – | – | 34 [29, 40] | 0.04 | – | 16 | 46 / 3 / 2 | 0.20 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 677 | True | e_at_limit |
| TIC43712632.01_pg | A | 94.7 [94.6, 94.9] | 0.93 [0.87, 0.94] | – | – | – | – | 50 [41, 58] | 0.72 | – | 16 | 45 / 15 / 22 | 0.55 |  | 732 | True | e_at_limit;one_group |
| TIC141622065.01_pg | T | 36.0 [35.9, 36.0] | 0.91 [0.75, 0.94] | – | – | – | – | 20 [16, 24] | 0.74 | – | 16 | 50 / 10 / 2 | 0.10 | e_grid_edge;gaia_acceleration;alias_ambiguous | 454 | False | not_converged;e_at_limit |
| TIC407824089.01_pg | B | 196.0 [192.0, 197.4] | 0.91 [0.77, 0.94] | 0.31 [0.22, 0.44] | 79 [62, 107] | 66 [51, 84] | 0.09 [0.06, 0.12] | – | – | – | 16 | 13 / 54 / 2 | 0.31 | e_grid_edge | 419 | False | not_converged;e_at_limit |
| TIC153742549.01_pg | T | 279.3 [276.5, 288.7] | 0.92 [0.85, 0.94] | – | – | – | – | 59 [44, 83] | 0.50 | 135.6 [46.0, 250.3] | 16 | 27 / 5 / 30 | 0.59 | alias_ambiguous | 411 | False | not_converged;e_at_limit;one_group |
| TIC122446076.01_pg | B | 100.6 [100.0, 101.3] | 0.91 [0.72, 0.94] | 0.11 [0.08, 0.15] | 57 [43, 71] | 84 [50, 132] | 0.22 [0.15, 0.30] | – | – | – | 16 | 0 / 54 / 3 | 0.24 | e_grid_edge;gaia_acceleration;alias_ambiguous | 445 | False | not_converged;e_at_limit |
| TIC295804815.01_gaia | G | 9.3 [9.3, 9.3] | 0.83 [0.59, 0.92] | – | – | – | – | 5683 [4623, 6886] | 1000.00 | – | 15 | 44 / – / – | 0.29 | nan | 1041 | True | clean |
| TIC219738202.01_pg | T | 191.8 [190.7, 193.0] | 0.89 [0.57, 0.94] | – | – | – | – | 7 [6, 8] | 0.07 | – | 15 | 54 / 3 / 1 | 0.17 |  | 577 | False | not_converged;e_at_limit |
| TIC1129452.01_pg | B | 57.6 [57.3, 57.8] | 0.91 [0.79, 0.94] | – | – | – | – | – | 15.91 | 305.0 [72.2, 634.1] | 14 | 10 / 10 / 59 | 0.41 | e_grid_edge;alias_ambiguous | 412 | False | not_converged;e_at_limit |
| TIC165470014.01_pg | B | 385.5 [369.0, 392.9] | 0.91 [0.82, 0.94] | 0.44 [0.35, 0.69] | 102 [88, 117] | 94 [74, 112] | 0.09 [0.07, 0.14] | – | 0.49 | 20.4 [10.4, 46.3] | 14 | – / 34 / 31 | 0.40 | e_grid_edge | 381 | False | not_converged;e_at_limit |
| TIC394881270.01_pg | B | 798.6 [776.9, 820.7] | 0.91 [0.78, 0.94] | 0.29 [0.19, 0.38] | 88 [84, 93] | 98 [85, 110] | 1.46 [0.90, 2.02] | – | – | – | 14 | 13 / 51 / – | 0.28 | e_grid_edge | 637 | False | not_converged;e_at_limit |
| TIC407661994.01_pg | B | 377.7 [374.2, 383.0] | 0.89 [0.49, 0.94] | – | – | – | – | – | 5.87 | 98.5 [27.2, 255.2] | 14 | 5 / 14 / 44 | 0.22 |  | 621 | False | not_converged;e_at_limit |
| TIC342010156.01_pg | B | 80.8 [80.3, 81.3] | 0.88 [0.64, 0.94] | 0.33 [0.23, 0.48] | 71 [56, 89] | 92 [65, 123] | 0.31 [0.20, 0.46] | – | – | – | 14 | – / 51 / 0 | 0.22 | e_grid_edge;alias_ambiguous | 493 | False | not_converged;e_at_limit |
| TIC288434781.01_pg | T | 87.2 [86.9, 87.5] | 0.91 [0.72, 0.94] | – | – | – | – | 11 [8, 13] | 0.11 | – | 13 | 44 / 9 / 2 | 0.70 | alias_ambiguous | 461 | False | not_converged;e_at_limit;one_group |
| TIC281948821.01_pg | B | 1.4 [1.4, 1.4] | 0.74 [0.25, 0.92] | 0.19 [0.14, 0.29] | 125 [108, 141] | 159 [111, 25] | 1000.00 [903.80, 1000.00] | – | – | – | 13 | 1 / 51 / – | 0.30 |  | 526 | False | not_converged |
| TIC24935204.01_pg | B | 2638.3 [2487.5, 2707.1] | 0.92 [0.87, 0.94] | 1.34 [0.56, 2.56] | 91 [84, 104] | 21 [166, 59] | 0.16 [0.07, 0.33] | – | – | – | 13 | – / 51 / 1 | 0.32 | longer_than_data;e_grid_edge;beyond_gaia_baseline | 436 | False | not_converged;e_at_limit |
| TIC120826158.01_pg | T | 1175.5 [1144.9, 1240.8] | 0.92 [0.86, 0.94] | – | – | – | – | 11773 [5836, 17639] | 1000.00 | – | 13 | 45 / 9 / 9 | 0.39 | e_grid_edge;alias_ambiguous | 632 | False | not_converged;e_at_limit |
| TIC14709809.01_pg | B | 766.8 [753.7, 782.0] | 0.06 [0.02, 0.16] | – | – | – | – | – | 9.17 | 40.8 [36.3, 46.7] | 13 | – / 24 / 49 | 0.41 |  | 742 | True | clean |
| TIC120893542.01_pg | B | 333.1 [330.0, 341.8] | 0.92 [0.85, 0.94] | 0.19 [0.13, 0.25] | 102 [97, 114] | 177 [164, 8] | 0.85 [0.53, 1.24] | – | – | – | 13 | 4 / 48 / 4 | 0.43 | e_grid_edge;gaia_acceleration;alias_ambiguous | 412 | False | not_converged;e_at_limit |
| TIC173077938.01_gaia | G | 10.6 [10.6, 10.7] | 0.92 [0.82, 0.94] | – | – | – | – | – | 6.22 | 329.5 [95.9, 913.3] | 13 | 6 / 3 / 47 | 0.61 | e_grid_edge;alias_ambiguous | 394 | False | not_converged;e_at_limit;one_group |
| TIC101547609.01_pg | B | 109.1 [108.6, 110.0] | 0.91 [0.82, 0.94] | 0.39 [0.27, 0.54] | 84 [71, 94] | 75 [67, 83] | 0.43 [0.27, 0.64] | – | – | – | 13 | – / 50 / 8 | 0.20 | e_grid_edge;alias_ambiguous | 480 | False | not_converged;e_at_limit |
| TIC92594505.01_pg | B | 678.7 [668.9, 687.4] | 0.91 [0.82, 0.94] | – | – | – | – | – | 464.46 | 456.8 [167.6, 794.7] | 13 | – / 18 / 44 | 0.46 | e_grid_edge;gaia_acceleration;alias_ambiguous | 615 | False | not_converged;e_at_limit |
| TIC311925584.01_gaia | G | 22.4 [22.4, 22.5] | 0.90 [0.57, 0.94] | 0.22 [0.16, 0.29] | 81 [72, 91] | 176 [166, 6] | 0.13 [0.09, 0.19] | – | – | – | 13 | 1 / 49 / 17 | 0.33 | alias_ambiguous | 740 | True | e_at_limit |
| TIC322650462.01_pg | B | 46.3 [46.2, 46.3] | 0.13 [0.03, 0.30] | – | – | – | – | – | 0.01 | 0.7 [0.6, 0.8] | 12 | – / 8 / 40 | 0.24 |  | 1835 | True | clean |
| TIC402107145.01_pg | T | 6.0 [6.0, 6.1] | 0.84 [0.44, 0.93] | – | – | – | – | – | 2.48 | 225.3 [27.2, 703.1] | 12 | 11 / – / 49 | 0.36 | alias_ambiguous | 422 | False | not_converged |
| TIC283390331.01_pg | B | 20.0 [20.0, 20.0] | 0.92 [0.85, 0.94] | 0.16 [0.11, 0.21] | 103 [92, 116] | 105 [92, 115] | 0.78 [0.52, 1.14] | – | – | – | 12 | 15 / 48 / 2 | 0.34 | e_grid_edge;alias_ambiguous | 671 | True | e_at_limit |
| TIC120896927.01_pg | B | 58.6 [58.4, 58.7] | 0.92 [0.68, 0.94] | 0.12 [0.09, 0.16] | 87 [77, 97] | 69 [52, 82] | 0.02 [0.02, 0.03] | – | 0.04 | 4.2 [0.8, 8.5] | 12 | 4 / 36 / 30 | 0.47 | e_grid_edge;gaia_acceleration;alias_ambiguous | 453 | False | not_converged;e_at_limit |
| TIC406336313.01_pg | T | 91.6 [91.3, 91.9] | 0.92 [0.82, 0.94] | – | – | – | – | 1692 [1346, 2006] | 1000.00 | – | 12 | 40 / 19 / 2 | 0.27 | e_grid_edge;alias_ambiguous | 467 | False | not_converged;e_at_limit |
| TIC311925584.01_pg | A | 176.3 [174.9, 177.3] | 0.41 [0.16, 0.87] | 0.15 [0.12, 0.21] | 92 [82, 102] | 176 [165, 7] | 0.02 [0.02, 0.03] | – | 0.57 | 19.6 [15.4, 36.1] | 12 | 0 / 35 / 25 | 0.34 | alias_ambiguous | 1123 | True | clean |
| TIC159444225.01_pg | T | 113.7 [112.9, 114.3] | 0.89 [0.59, 0.94] | – | – | – | – | 15 [13, 18] | 0.13 | – | 12 | 50 / 8 / 11 | 0.30 | alias_ambiguous | 458 | False | not_converged;e_at_limit |
| TIC34236395.01_pg | A | 15.0 [15.0, 15.0] | 0.92 [0.79, 0.94] | 0.18 [0.09, 0.25] | 91 [82, 98] | 111 [100, 120] | 0.70 [0.31, 1.09] | – | 47.38 | 751.8 [236.2, 1773.0] | 12 | 0 / 29 / 29 | 0.53 | e_grid_edge;alias_ambiguous | 446 | False | not_converged;e_at_limit;one_group |
| TIC445924091.01_pg | T | 4.4 [4.4, 4.4] | 0.48 [0.11, 0.93] | – | – | – | – | 11 [9, 13] | 1.00 | – | 12 | 45 / 3 / 20 | 0.40 | alias_ambiguous | 674 | True | clean |
| TIC117234769.01_pg | B | 11.6 [11.6, 11.8] | 0.91 [0.80, 0.94] | – | – | – | – | – | 0.08 | 14.3 [3.7, 38.4] | 11 | 2 / 16 / 43 | 0.71 | alias_ambiguous | 337 | False | not_converged;e_at_limit;one_group |
| TIC362043085.01_pg | B | 55.7 [55.4, 55.9] | 0.87 [0.55, 0.94] | – | – | – | – | – | 0.06 | 3.9 [1.7, 14.7] | 11 | – / 25 / 43 | 0.55 | gaia_acceleration;alias_ambiguous | 452 | False | not_converged;e_at_limit;one_group |
| TIC157774304.01_pg | B | 237.6 [233.7, 240.5] | 0.85 [0.39, 0.93] | – | – | – | – | – | 0.69 | 20.7 [9.3, 84.8] | 11 | – / 8 / 38 | 0.46 | alias_ambiguous | 458 | False | not_converged;e_at_limit |
| TIC231860752.01_pg | B | 23.8 [23.7, 23.8] | 0.92 [0.81, 0.94] | 0.33 [0.24, 0.45] | 94 [87, 102] | 63 [54, 73] | 3.19 [2.17, 4.98] | – | – | – | 11 | 8 / 45 / 15 | 0.39 | alias_ambiguous | 388 | False | not_converged;e_at_limit |
| TIC229864787.01_gaia | G | 6.6 [6.5, 6.6] | 0.92 [0.88, 0.95] | 1.19 [0.82, 2.31] | 87 [69, 94] | 137 [124, 148] | 10.59 [4.82, 59.09] | – | – | – | 11 | 22 / 46 / 4 | 0.38 | alias_ambiguous | 393 | False | not_converged;e_at_limit |
| TIC193994472.01_pg | B | 100.4 [99.0, 101.0] | 0.91 [0.76, 0.94] | – | – | – | – | 59 [46, 84] | 0.78 | – | 11 | 38 / 23 / 1 | 0.44 | e_grid_edge;gaia_acceleration;alias_ambiguous | 385 | False | not_converged;e_at_limit |
| TIC255806138.01_pg | B | 129.1 [127.0, 129.9] | 0.86 [0.48, 0.93] | 0.41 [0.28, 0.61] | 98 [90, 107] | 173 [163, 4] | 0.22 [0.15, 0.34] | – | – | – | 11 | – / 46 / 5 | 0.25 | e_grid_edge | 434 | False | not_converged;e_at_limit |
| TIC453012065.01_pg | B | 1086.1 [970.3, 1215.7] | 0.65 [0.20, 0.93] | 2.03 [1.39, 4.52] | 92 [86, 96] | 143 [139, 148] | 0.45 [0.28, 1.27] | – | – | – | 11 | – / 40 / 10 | 0.41 | alias_ambiguous | 668 | True | clean |
| TIC61285257.01_pg | T | 15.6 [15.6, 15.6] | 0.80 [0.28, 0.93] | – | – | – | – | 33 [27, 40] | 1.63 | – | 11 | 42 / 19 / – | 0.37 | alias_ambiguous | 834 | True | clean |
| TIC233390838.01_pg | A | 153.8 [152.9, 154.8] | 0.22 [0.07, 0.47] | – | – | – | – | – | 1.99 | 31.2 [25.8, 37.5] | 10 | 3 / 23 / 36 | 0.31 |  | 1246 | True | clean |
| TIC64366964.01_pg | B | 1582.9 [1498.3, 2112.4] | 0.91 [0.81, 0.94] | 0.14 [0.11, 0.20] | 98 [90, 109] | 101 [91, 110] | 0.14 [0.11, 0.20] | – | – | – | 10 | 1 / 45 / 18 | 0.27 |  | 387 | False | not_converged;dBIC<=10;e_at_limit |
| TIC1981434198.01_pg | T | 68.1 [67.9, 68.3] | 0.77 [0.37, 0.92] | – | – | – | – | 19 [16, 22] | 0.25 | – | 10 | 50 / 5 / – | 0.36 |  | 579 | False | not_converged;dBIC<=10 |
| TIC329248002.01_pg | T | 20.8 [20.7, 20.8] | 0.88 [0.58, 0.94] | – | – | – | – | 21 [17, 25] | 0.87 | – | 10 | 43 / 4 / 6 | 0.09 |  | 571 | False | not_converged;dBIC<=10;e_at_limit |
| TIC233205987.01_gaia | G | 41.0 [40.9, 41.2] | 0.92 [0.83, 0.94] | – | – | – | – | – | 0.20 | 17.8 [5.1, 38.9] | 10 | 2 / 0 / 36 | 0.49 | e_grid_edge | 405 | False | not_converged;dBIC<=10;e_at_limit |
| TIC202291965.01_pg | B | 13.0 [12.9, 13.0] | 0.91 [0.79, 0.94] | 0.47 [0.33, 0.63] | 85 [72, 98] | 83 [67, 98] | 1.24 [0.81, 1.84] | – | – | – | 10 | 5 / 40 / 5 | 0.35 | e_grid_edge;gaia_acceleration;alias_ambiguous | 422 | False | not_converged;dBIC<=10;e_at_limit |
| TIC64608449.01_gaia | G | 24.8 [24.7, 24.8] | 0.90 [0.55, 0.94] | – | – | – | – | 867 [699, 1033] | 1000.00 | – | 9 | 36 / 2 / 11 | 0.40 | tess_systematics;alias_ambiguous | 427 | False | not_converged;dBIC<=10;e_at_limit |
| TIC14948284.01_gaia | G | 54.6 [54.5, 54.8] | 0.92 [0.87, 0.95] | – | – | – | – | 3917 [3060, 4942] | 1000.00 | – | 9 | 34 / 11 / 10 | 0.79 | alias_ambiguous | 493 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC172517058.01_pg | T | 1286.0 [1055.4, 1367.3] | 0.92 [0.83, 0.94] | – | – | – | – | 21 [13, 33] | 0.02 | – | 9 | 37 / 4 / 1 | 0.38 | e_grid_edge;alias_ambiguous | 337 | False | not_converged;dBIC<=10;e_at_limit |
| TIC229864787.01_pg | B | 4.7 [4.7, 4.7] | 0.89 [0.28, 0.94] | 1.55 [1.01, 2.26] | 78 [70, 83] | 143 [136, 151] | 33.87 [11.66, 99.08] | – | – | – | 9 | 6 / 43 / 5 | 0.41 | alias_ambiguous | 485 | False | not_converged;dBIC<=10;e_at_limit |
| TIC379783522.01_pg | B | 33.0 [32.9, 33.0] | 0.65 [0.33, 0.90] | – | – | – | – | – | 0.01 | 0.5 [0.4, 1.7] | 9 | 0 / – / 35 | 0.24 | alias_ambiguous | 728 | True | dBIC<=10 |
| TIC244207973.01_gaia | G | 2024.9 [1781.2, 2228.1] | 0.88 [0.71, 0.94] | – | – | – | – | – | 30.91 | 106.5 [35.7, 276.2] | 9 | 1 / – / 34 | 0.69 | tess_systematics;e_grid_edge;alias_ambiguous | 458 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC56912737.01_pg | B | 153.1 [151.8, 153.8] | 0.92 [0.86, 0.94] | 0.24 [0.19, 0.30] | 114 [99, 127] | 133 [106, 149] | 0.14 [0.11, 0.18] | – | – | – | 9 | – / 44 / 9 | 0.37 | e_grid_edge;alias_ambiguous | 491 | False | not_converged;dBIC<=10;e_at_limit |
| TIC311062274.01_pg | A | 304.6 [299.1, 342.6] | 0.48 [0.36, 0.92] | 0.09 [0.06, 0.54] | 91 [74, 106] | 58 [39, 79] | 0.03 [0.02, 0.16] | – | – | – | 9 | – / 42 / 3 | 0.20 | alias_ambiguous | 429 | False | not_converged;dBIC<=10 |
| TIC137136194.01_pg | B | 365.7 [360.4, 371.7] | 0.15 [0.06, 0.32] | – | – | – | – | – | 0.23 | 4.0 [3.4, 4.7] | 9 | 1 / – / 34 | 0.35 | alias_ambiguous | 1599 | True | dBIC<=10 |
| TIC396059992.01_pg | B | 72.1 [71.8, 72.3] | 0.88 [0.63, 0.94] | 0.16 [0.12, 0.23] | 88 [81, 93] | 165 [158, 173] | 0.13 [0.10, 0.19] | – | – | – | 9 | – / 42 / 12 | 0.28 | e_grid_edge;alias_ambiguous | 628 | False | not_converged;dBIC<=10;e_at_limit |
| TIC93000166.01_pg | T | 191.5 [187.4, 192.8] | 0.92 [0.84, 0.94] | – | – | – | – | 1968 [1597, 2353] | 1000.00 | – | 8 | 35 / 6 / 18 | 0.32 | e_grid_edge;alias_ambiguous | 440 | False | not_converged;dBIC<=10;e_at_limit |
| TIC263925187.01_pg | T | 4.1 [4.1, 4.1] | 0.92 [0.82, 0.94] | – | – | – | – | – | 1.37 | 249.4 [87.8, 733.6] | 8 | 21 / 17 / 33 | 0.56 | e_grid_edge;alias_ambiguous | 410 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC454855280.01_pg | B | 100.6 [100.1, 101.1] | 0.92 [0.81, 0.94] | – | – | – | – | 21 [10, 37] | 0.44 | – | 8 | 33 / 12 / 1 | 0.82 | e_grid_edge;gaia_acceleration;alias_ambiguous | 376 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC186942457.01_pg | B | 99.4 [98.7, 100.1] | 0.92 [0.83, 0.94] | – | – | – | – | – | 1.55 | 63.0 [27.7, 125.6] | 8 | – / 21 / 32 | 0.59 | e_grid_edge;alias_ambiguous | 804 | True | dBIC<=10;e_at_limit;one_group |
| TIC271773721.01_pg | B | 239.3 [235.5, 243.6] | 0.78 [0.24, 0.93] | – | – | – | – | – | 0.68 | 17.6 [6.2, 56.8] | 8 | – / 19 / 32 | 0.39 | e_grid_edge | 533 | False | not_converged;dBIC<=10 |
| TIC47831368.01_gaia | G | 3.2 [3.2, 3.2] | 0.92 [0.82, 0.94] | – | – | – | – | – | 0.72 | 133.9 [36.0, 269.1] | 7 | 1 / 21 / 30 | 0.52 | alias_ambiguous | 327 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC382067804.01_pg | B | 933.9 [878.5, 984.8] | 0.91 [0.72, 0.94] | 0.12 [0.09, 0.16] | 103 [92, 118] | 0 [164, 15] | 0.05 [0.03, 0.06] | – | – | – | 7 | 1 / 41 / 10 | 0.35 | alias_ambiguous | 396 | False | not_converged;dBIC<=10;e_at_limit |
| TIC193580427.01_gaia | G | 2061.2 [2008.4, 2087.2] | 0.91 [0.85, 0.94] | – | – | – | – | 2448 [1839, 3097] | 11.67 | – | 7 | 38 / 14 / 3 | 0.65 | e_grid_edge;alias_ambiguous | 1156 | True | dBIC<=10;e_at_limit;one_group |
| TIC319558164.01_pg | B | 103.1 [102.7, 103.8] | 0.91 [0.71, 0.94] | 0.11 [0.08, 0.15] | 100 [90, 109] | 171 [159, 4] | 0.04 [0.03, 0.06] | – | – | – | 7 | 10 / 41 / 10 | 0.17 | alias_ambiguous | 375 | False | not_converged;dBIC<=10;e_at_limit |
| TIC233531814.01_pg | T | 820.0 [698.0, 857.1] | 0.89 [0.64, 0.94] | – | – | – | – | 28 [22, 36] | 0.05 | – | 7 | 39 / 7 / – | 0.11 | e_grid_edge;alias_ambiguous | 441 | False | not_converged;dBIC<=10;e_at_limit |
| TIC461271719.01_pg | A | 36.7 [36.7, 36.8] | 0.91 [0.77, 0.94] | – | – | – | – | – | 9.87 | 276.8 [80.4, 794.4] | 7 | 5 / 20 / 29 | 0.30 | alias_ambiguous | 400 | False | not_converged;dBIC<=10;e_at_limit |
| TIC146039664.01_pg | A | 872.1 [854.3, 925.4] | 0.92 [0.84, 0.94] | 1.46 [1.13, 1.89] | 81 [69, 92] | 95 [85, 108] | 0.31 [0.23, 0.41] | – | – | – | 6 | – / 42 / 24 | 0.42 | e_grid_edge | 411 | False | not_converged;dBIC<=10;e_at_limit |
| TIC408618999.01_pg | A | 576.8 [559.9, 590.2] | 0.58 [0.33, 0.91] | 0.14 [0.11, 0.19] | 89 [77, 102] | 22 [10, 36] | 0.01 [0.01, 0.02] | – | 0.02 | 0.5 [0.4, 2.1] | 6 | – / 27 / 28 | 0.40 | alias_ambiguous | 748 | True | dBIC<=10 |
| TIC267542728.01_pg | A | 1232.6 [1165.5, 1323.6] | 0.89 [0.70, 0.94] | – | – | – | – | 4083 [3313, 5067] | 121.54 | – | 6 | 29 / 23 / 5 | 0.34 |  | 623 | False | not_converged;dBIC<=10;e_at_limit |
| TIC420962954.01_pg | B | 143.3 [141.5, 145.6] | 0.90 [0.18, 0.94] | – | – | – | – | – | 1000.00 | 1096.2 [184.5, 3458.5] | 5 | 6 / 4 / 27 | 0.23 | alias_ambiguous | 457 | False | not_converged;dBIC<=10;e_at_limit |
| TIC63126950.01_pg | B | 453.3 [440.7, 463.3] | 0.89 [0.73, 0.94] | 0.30 [0.22, 0.42] | 117 [105, 133] | 69 [34, 108] | 0.19 [0.14, 0.28] | – | – | – | 5 | – / 38 / 4 | 0.43 | e_grid_edge;gaia_acceleration | 371 | False | not_converged;dBIC<=10;e_at_limit |
| TIC296780789.01_pg | B | 83.9 [83.6, 84.2] | 0.90 [0.81, 0.94] | 0.25 [0.19, 0.32] | 78 [67, 87] | 51 [35, 65] | 0.05 [0.04, 0.07] | – | – | – | 5 | – / 39 / 1 | 0.29 | e_grid_edge;alias_ambiguous | 353 | False | not_converged;dBIC<=10;e_at_limit |
| TIC157018051.01_pg | B | 114.4 [114.0, 115.0] | 0.89 [0.75, 0.94] | 0.21 [0.15, 0.31] | 89 [81, 95] | 72 [62, 81] | 0.09 [0.06, 0.14] | – | – | – | 5 | – / 36 / 16 | 0.38 | e_grid_edge;alias_ambiguous | 511 | False | not_converged;dBIC<=10;e_at_limit |
| TIC272532173.01_pg | B | 2708.9 [2558.7, 2791.2] | 0.92 [0.77, 0.94] | 0.40 [0.09, 1.11] | 88 [75, 98] | 81 [47, 117] | 1.84 [0.39, 6.28] | – | – | – | 5 | 0 / 39 / 5 | 0.32 | beyond_gaia_baseline | 456 | False | not_converged;dBIC<=10;e_at_limit |
| TIC121048789.01_pg | A | 8.9 [8.9, 8.9] | 0.92 [0.84, 0.94] | – | – | – | – | – | 0.33 | 54.1 [18.9, 91.7] | 5 | 4 / 18 / 28 | 0.38 | alias_ambiguous | 361 | False | not_converged;dBIC<=10;e_at_limit |
| TIC39018208.01_pg | A | 494.6 [482.0, 504.0] | 0.88 [0.52, 0.94] | 0.05 [0.04, 0.08] | 72 [56, 84] | 109 [91, 136] | 0.03 [0.02, 0.04] | 37 [27, 49] | 0.14 | – | 5 | 25 / 27 / 5 | 0.51 | alias_ambiguous | 427 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC422844353.01_pg | A | 173.1 [172.1, 174.4] | 0.93 [0.89, 0.95] | 0.27 [0.19, 0.34] | 102 [93, 113] | 105 [91, 124] | 0.22 [0.16, 0.29] | – | – | – | 5 | 4 / 36 / 19 | 0.44 | e_grid_edge | 795 | True | dBIC<=10;e_at_limit |
| TIC248074315.01_pg | B | 163.4 [162.2, 164.4] | 0.90 [0.78, 0.94] | 0.23 [0.16, 0.31] | 87 [71, 100] | 38 [24, 54] | 0.37 [0.25, 0.51] | – | – | – | 5 | – / 37 / 8 | 0.38 | e_grid_edge;gaia_acceleration | 689 | True | dBIC<=10;e_at_limit |
| TIC27845677.01_pg | B | 800.8 [773.2, 822.0] | 0.91 [0.80, 0.94] | 0.26 [0.17, 0.37] | 101 [92, 112] | 107 [95, 120] | 0.34 [0.23, 0.51] | – | – | – | 5 | – / 39 / 0 | 0.38 | e_grid_edge;gaia_acceleration | 897 | True | dBIC<=10;e_at_limit |
| TIC4247738.01_pg | B | 2411.3 [2210.8, 2500.6] | 0.91 [0.80, 0.94] | 2.15 [0.78, 4.70] | 98 [89, 110] | 138 [97, 6] | 0.15 [0.05, 0.36] | – | – | – | 4 | 9 / 38 / – | 0.25 | e_grid_edge;beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | 491 | False | not_converged;dBIC<=10;e_at_limit |
| TIC161840630.01_pg | T | 540.3 [529.1, 550.4] | 0.92 [0.80, 0.94] | – | – | – | – | 6030 [4373, 8004] | 1000.00 | – | 4 | 31 / 16 / 6 | 0.40 | gaia_acceleration;alias_ambiguous | 468 | False | not_converged;dBIC<=10;e_at_limit |
| TIC19271382.01_pg | B | 34.7 [34.6, 34.8] | 0.92 [0.84, 0.94] | 0.42 [0.26, 0.57] | 89 [84, 95] | 25 [18, 31] | 7.49 [3.18, 13.87] | – | – | – | 3 | 17 / 35 / 0 | 0.33 | e_grid_edge;alias_ambiguous | 426 | False | not_converged;dBIC<=10;e_at_limit |
| TIC279918206.01_pg | T | 2547.8 [2459.9, 2584.9] | 0.92 [0.86, 0.94] | – | – | – | – | 69 [53, 86] | 0.12 | – | 3 | 35 / 20 / 1 | 0.30 | beyond_gaia_baseline;gaia_acceleration | 564 | False | not_converged;dBIC<=10;e_at_limit |
| TIC443055162.01_pg | B | 60.7 [60.5, 61.2] | 0.89 [0.65, 0.94] | 0.14 [0.10, 0.19] | 104 [82, 124] | 161 [142, 2] | 0.04 [0.03, 0.05] | – | – | – | 3 | – / 35 / 4 | 0.31 | e_grid_edge;gaia_acceleration;alias_ambiguous | 505 | False | not_converged;dBIC<=10;e_at_limit |
| TIC35349987.01_pg | B | 1806.6 [1641.5, 1984.8] | 0.93 [0.87, 0.94] | 0.36 [0.25, 0.45] | 88 [82, 94] | 64 [55, 71] | 0.01 [0.01, 0.01] | – | – | – | 3 | – / 36 / 17 | 0.32 | e_grid_edge;alias_ambiguous | 712 | True | dBIC<=10;e_at_limit |
| TIC288507910.01_pg | B | 2300.1 [2209.0, 2346.3] | 0.92 [0.86, 0.94] | 0.78 [0.25, 1.28] | 95 [92, 103] | 111 [84, 134] | 0.23 [0.07, 0.38] | – | – | – | 3 | 1 / 35 / 1 | 0.44 | gaia_acceleration;alias_ambiguous | 464 | False | not_converged;dBIC<=10;e_at_limit |
| TIC106055469.01_gaia | G | 31.6 [31.4, 31.7] | 0.89 [0.69, 0.93] | 0.08 [0.05, 0.11] | 110 [99, 124] | 101 [77, 121] | 0.16 [0.10, 0.24] | – | – | – | 2 | – / 34 / 8 | 0.26 | alias_ambiguous | 389 | False | not_converged;dBIC<=10;e_at_limit |
| TIC422920321.01_pg | B | 270.4 [265.4, 276.0] | 0.91 [0.80, 0.94] | 0.12 [0.08, 0.16] | 93 [86, 99] | 117 [106, 127] | 0.05 [0.03, 0.06] | – | – | – | 2 | – / 31 / 22 | 0.33 | e_grid_edge;gaia_acceleration;alias_ambiguous | 879 | True | dBIC<=10;e_at_limit |
| TIC274039489.01_pg | T | 3.5 [3.5, 3.5] | 0.89 [0.70, 0.94] | – | – | – | – | 59 [46, 72] | 76.41 | – | 1 | 27 / 11 / – | 0.39 | e_grid_edge;alias_ambiguous | 395 | False | not_converged;dBIC<=10;e_at_limit |
| TIC257691369.01_pg | B | 2296.4 [2025.5, 2359.9] | 0.89 [0.56, 0.94] | 0.30 [0.07, 0.74] | 103 [96, 122] | 87 [48, 149] | 0.01 [0.00, 0.04] | – | – | – | 1 | – / 32 / 3 | 0.30 | gaia_acceleration | 558 | False | not_converged;dBIC<=10;e_at_limit |
| TIC356978132.01_pg | B | 861.8 [839.5, 883.3] | 0.92 [0.84, 0.94] | 0.55 [0.40, 0.74] | 83 [68, 95] | 13 [178, 29] | 0.11 [0.08, 0.15] | – | – | – | 1 | – / 33 / 2 | 0.39 | e_grid_edge;gaia_acceleration;alias_ambiguous | 713 | True | dBIC<=10;e_at_limit |
| TIC262758522.01_pg | B | 205.0 [202.5, 207.2] | 0.88 [0.64, 0.94] | 0.35 [0.24, 0.53] | 107 [98, 119] | 95 [85, 105] | 0.65 [0.43, 1.12] | – | – | – | -0 | – / 31 / 12 | 0.40 | e_grid_edge;gaia_acceleration;alias_ambiguous | 505 | False | not_converged;dBIC<=10;e_at_limit |
| TIC89045042.01_pg | B | 1275.7 [1148.0, 1590.4] | 0.93 [0.88, 0.94] | 0.18 [0.13, 0.24] | 83 [78, 88] | 171 [162, 1] | 0.02 [0.01, 0.03] | – | – | – | -1 | 11 / 34 / 20 | 0.24 | e_grid_edge | 407 | False | not_converged;dBIC<=10;e_at_limit |
| TIC401926767.01_pg | B | 70.1 [69.7, 70.5] | 0.87 [0.50, 0.94] | 0.11 [0.07, 0.16] | 100 [86, 112] | 64 [50, 83] | 0.04 [0.03, 0.06] | – | – | – | -1 | – / 26 / 15 | 0.45 | e_grid_edge;alias_ambiguous | 489 | False | not_converged;dBIC<=10;e_at_limit |
| TIC63451547.01_pg | T | 5.0 [5.0, 5.0] | 0.67 [0.15, 0.93] | – | – | – | – | 77 [64, 93] | 31.34 | – | -1 | 30 / 10 / 9 | 0.25 | alias_ambiguous | 851 | True | dBIC<=10 |
| TIC103573024.01_pg | B | 2873.5 [2750.8, 2954.6] | 0.92 [0.86, 0.94] | 1.02 [0.53, 1.93] | 95 [85, 102] | 34 [156, 90] | 0.16 [0.08, 0.31] | – | – | – | -2 | – / 27 / 2 | 0.31 | longer_than_data;e_grid_edge;beyond_gaia_baseline | 691 | True | dBIC<=10;e_at_limit |
| TIC461662295.01_pg | B | 116.3 [115.5, 116.8] | 0.86 [0.48, 0.94] | 0.09 [0.06, 0.15] | 91 [83, 98] | 61 [49, 72] | 0.03 [0.02, 0.05] | – | – | – | -2 | – / 28 / 18 | 0.35 |  | 526 | False | not_converged;dBIC<=10;e_at_limit |
| TIC350618622.01_pg | B | 896.5 [871.6, 932.5] | 0.92 [0.87, 0.94] | 0.26 [0.19, 0.36] | 96 [80, 114] | 23 [3, 43] | 0.03 [0.02, 0.04] | – | – | – | -3 | 2 / 26 / 5 | 0.52 | e_grid_edge;gaia_acceleration | 453 | False | not_converged;dBIC<=10;e_at_limit;one_group |
| TIC373693175.01_gaia | G | 13.4 [13.4, 13.5] | 0.91 [0.83, 0.94] | 0.07 [0.05, 0.09] | 88 [78, 96] | 46 [37, 59] | 0.29 [0.19, 0.41] | – | – | – | -4 | 1 / 29 / 8 | 0.31 | e_grid_edge;alias_ambiguous | 436 | False | not_converged;dBIC<=10;e_at_limit |
| TIC99746674.01_pg | T | 6.5 [6.5, 6.5] | 0.92 [0.83, 0.94] | – | – | – | – | – | – | – | nan | 12 / 12 / 15 | nan | e_grid_edge;alias_ambiguous | 394 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC396953669.01_pg | T | 2.5 [2.4, 2.5] | 0.92 [0.72, 0.94] | – | – | – | – | – | – | – | nan | 16 / 8 / 19 | nan | e_grid_edge;alias_ambiguous | 333 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC396934949.01_pg | T | 5.0 [5.0, 5.0] | 0.92 [0.82, 0.94] | – | – | – | – | – | – | – | nan | 11 / 7 / 20 | nan | alias_ambiguous | 410 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC57297550.01_pg | B | 16.7 [16.7, 16.7] | 0.90 [0.68, 0.94] | – | – | – | – | – | – | – | nan | 18 / 24 / 7 | nan | gaia_acceleration;alias_ambiguous | 401 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC286169068.01_pg | B | 326.8 [288.1, 331.4] | 0.91 [0.67, 0.94] | – | – | – | – | – | – | – | nan | 24 / 24 / 0 | nan | alias_ambiguous | 374 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC409469477.01_pg | T | 3.5 [3.5, 3.5] | 0.93 [0.86, 0.94] | – | – | – | – | – | – | – | nan | 13 / 11 / 11 | nan | e_grid_edge;alias_ambiguous | 455 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC345835653.01_pg | T | 130.3 [127.3, 133.1] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | nan | 7 / 10 / – | nan | e_grid_edge | 421 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC233282561.01_pg | B | 17.4 [17.4, 17.5] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | nan | 22 / 11 / 22 | nan | e_grid_edge;alias_ambiguous | 584 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC9209932.01_pg | T | 25.9 [25.8, 26.0] | 0.90 [0.54, 0.94] | – | – | – | – | – | – | – | nan | 24 / 22 / 8 | nan | alias_ambiguous | 376 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC317839169.01_pg | B | 72.2 [71.8, 72.6] | 0.70 [0.24, 0.93] | – | – | – | – | – | – | – | nan | 13 / 16 / 16 | nan | alias_ambiguous | 457 | False | not_converged;dBIC<=10;no_signal |
| TIC13062697.01_pg | B | 24.8 [24.8, 24.9] | 0.83 [0.22, 0.93] | – | – | – | – | – | – | – | nan | – / 18 / 13 | nan | gaia_acceleration;alias_ambiguous | 607 | False | not_converged;dBIC<=10;no_signal |
| TIC176874060.01_pg | B | 53.0 [52.6, 53.1] | 0.92 [0.76, 0.94] | – | – | – | – | – | – | – | nan | 21 / 20 / 24 | nan | alias_ambiguous | 345 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC252914221.01_pg | B | 3771.1 [3576.0, 3861.4] | 0.92 [0.87, 0.94] | – | – | – | – | – | – | – | nan | – / 13 / 14 | nan | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 547 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC259373684.01_pg | B | 865.9 [844.6, 879.0] | 0.92 [0.86, 0.94] | – | – | – | – | – | – | – | nan | 3 / 25 / 7 | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 935 | True | dBIC<=10;e_at_limit;no_signal |
| TIC362104293.01_pg | B | 261.5 [256.7, 264.9] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | nan | 2 / 24 / 7 | nan | e_grid_edge | 446 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC95525590.01_gaia | G | 2.6 [2.6, 2.6] | 0.91 [0.81, 0.94] | – | – | – | – | – | – | – | nan | 7 / 18 / 15 | nan | alias_ambiguous | 380 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC240706234.01_gaia | G | 1.2 [1.2, 1.2] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | nan | 1 / 18 / 9 | nan | alias_ambiguous | 305 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC88118399.01_gaia | G | 8.2 [8.2, 8.3] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | nan | 9 / 12 / 9 | nan |  | 352 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC144336221.01_gaia | G | 99.4 [98.8, 99.7] | 0.93 [0.86, 0.94] | – | – | – | – | – | – | – | nan | 5 / 7 / 16 | nan | e_grid_edge;alias_ambiguous | 389 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC172171873.01_gaia | G | 60.8 [60.3, 61.2] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | nan | 2 / 8 / 8 | nan | alias_ambiguous | 360 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC103683084.01_gaia | G | 28.1 [28.0, 28.4] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | nan | 3 / 8 / 12 | nan | e_grid_edge;alias_ambiguous | 357 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC103566595.01_gaia | G | 68.1 [65.8, 68.4] | 0.92 [0.86, 0.94] | – | – | – | – | – | – | – | nan | 2 / 9 / 4 | nan | gaia_scan_alias;e_grid_edge;alias_ambiguous | 320 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC146597035.01_gaia | G | 26.0 [25.9, 26.1] | 0.92 [0.82, 0.94] | – | – | – | – | – | – | – | nan | 5 / 5 / 9 | nan | p1_harmonic;alias_ambiguous | 402 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC40378419.01_gaia | G | 29.9 [29.8, 30.0] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | nan | 0 / 14 / 11 | nan | alias_ambiguous | 392 | False | not_converged;dBIC<=10;e_at_limit;no_signal |
| TIC187930369.01_gaia | G | 46.2 [46.1, 46.3] | 0.18 [0.05, 0.92] | – | – | – | – | – | – | – | nan | 8 / 10 / 18 | nan |  | 632 | False | not_converged;dBIC<=10;no_signal |
| TIC379215982.01_gaia | G | 64.3 [63.9, 66.0] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | nan | 7 / 9 / 3 | nan | e_grid_edge;alias_ambiguous | 329 | False | not_converged;dBIC<=10;e_at_limit;no_signal |

## Notes

- The analytic FAP assumes each data set's scaled residuals are white; TESS eclipse times carry spot noise, so the empirical FAP (residuals permuted, eclipse-time residuals kept within their sector) is the check on it.
- Not modelled: the third body's dynamical pull on the eclipse times (compare step 13's dyn_etv_s with the light-time amplitude), apsidal motion, period changes beyond the quadratic term of semi-detached pairs.
- Astrometric transits and RVs inside the TESS eclipses are left out (--keep-eclipse-points keeps them).
- beta and the branch it picks (light centre following the EB or the third star) are set by the prior (--light ms / ms-upper / free / dark), not by these data; M3 is not affected when the eclipse times or RVs measure the EB's motion. Under 'ms' a companion above 1.6 Msun must shine like a main-sequence star (within a factor 3), one below 1.2 Msun may be dark, and the floor on its light share rises linearly in between.
- Flags not blocking a fit: beyond_gaia_baseline (P2 > 1900 d: Gaia sees an arc, slow period changes mimic such orbits), gaia_acceleration (Gaia gave the source an acceleration solution), alias_ambiguous (a distinct second joint peak, at least a peak width away, within Delta chi^2 10 of the best), e_grid_edge, longer_than_data.

