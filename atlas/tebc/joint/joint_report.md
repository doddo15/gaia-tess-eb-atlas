# Joint search for outer orbits: TESS eclipse times + Gaia epoch astrometry + Gaia epoch RVs (tebc)

Step 20 (scripts/20_joint_search.py; model in src/ebatlas/joint_fit.py). The three data sets share one outer orbit; no Gaia orbit is needed to find one.

## Inputs

- Catalog EBs: 4584; with a DR4 source: 4560; off-target hosts left out: 487; ephemerides: refit where graded A/B (data/tebc/refit_graded.csv), catalog elsewhere
- With TESS light curves or eclipse times: 4073; with epoch astrometry: 4072; with epoch RVs: 4040
- Searched (at least 2 usable data sets): 3836; too few data sets: 237; failed: 0
- Settings: P2 from max(5 P1, 1 d) to 3000 d, oversampling 5; candidates at log10 FAP <= -3 and empirical FAP <= 0.05 (50 null data sets); light prior 'ms'; sampler 32 walkers x 5000 steps; tiers fitted: A B T

Epoch astrometry: one along-scan position per transit with the DR4 orbit catalog's cuts (level 'transit'); 408313 transits read, 291830 kept.
- fewer than 3 AF CCDs used by AGIS: 56348
- flagged multipeak: 28066
- fewer than 3 valid CCDs without ccd_proc_flags bits 4 or 6: 17250
- flagged blended: 13148
- fewer than 3 CCDs within 5 sigma of the transit median: 1318
- flagged blended and multipeak: 353
Error scale: k = 1 (gaiamock not installed) (4072 sources)

Data-set combinations searched: timing+astrometry+rv 2753; astrometry+rv 546; timing+astrometry 300; timing+rv 237
Eclipse times from: measured 2821; eclipse widths unknown 141; file tertiary_vetting/timings 104; file joint/timings 770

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
| TIC138971570.01 | A | 1.5018 | 1342.4 | 0.1 | timing+astrometry+rv | -39492.9 | -34621.7 / -4878.4 / 0.0 | 0.020 | alias_ambiguous | 1360.9 |
| TIC231922417.01 | A | 0.6872 | 66.8 | 0.0 | timing+astrometry+rv | -25951.4 | -724.6 / -108.7 / -25123.1 | 0.020 | alias_ambiguous | 66.8 |
| TIC394452884.01 | A | 0.3027 | 491.8 | 0.4 | timing+astrometry+rv | -20967.2 | -20740.6 / -214.8 / -15.5 | 0.020 | alias_ambiguous | 488.3 |
| TIC294206429.01 | A | 1.0550 | 1167.6 | 0.3 | timing+astrometry+rv | -20742.0 | -20623.8 / -125.0 / 0.0 | 0.020 |  | 1186.9 |
| TIC120251815.01 | A | 1.5102 | 570.6 | 0.6 | timing+astrometry+rv | -18755.5 | -18752.8 / -11.1 / 0.0 | 0.020 | alias_ambiguous | 1938.0 |
| TIC32000625.01 | A | 0.7018 | 756.8 | 0.4 | timing+rv | -15849.0 | -15846.8 / – / -3.7 | 0.020 |  | nan |
| TIC198280388.01 | A | 0.4884 | 626.4 | 0.2 | timing+astrometry+rv | -15288.6 | -14366.3 / -927.6 / 0.0 | 0.020 |  | 632.0 |
| TIC333127661.01 | A | 7.8944 | 2092.1 | 0.1 | timing+astrometry+rv | -14977.5 | -262.8 / -14710.5 / -8.4 | 0.020 | beyond_gaia_baseline | 2024.1 |
| TIC154067797.01 | A | 0.2366 | 1592.7 | 0.5 | timing+astrometry+rv | -14341.6 | -14336.0 / -4.6 / -5.5 | 0.020 | alias_ambiguous | nan |
| TIC159723646.01 | A | 1.0731 | 1452.0 | 0.8 | timing+astrometry+rv | -13764.7 | -13702.3 / -69.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1468.7 |
| TIC273872891.01 | A | 0.6607 | 946.0 | 0.4 | timing+astrometry+rv | -10898.9 | -10725.2 / -180.4 / 0.0 | 0.020 | alias_ambiguous | 937.9 |
| TIC435715608.01 | A | 2.3892 | 1787.6 | 0.1 | timing+astrometry+rv | -10548.4 | -299.5 / -9072.8 / -1179.2 | 0.020 |  | 1801.4 |
| TIC141685465.01 | A | 7.8075 | 1303.5 | 0.2 | timing+astrometry+rv | -10034.6 | -5700.1 / -4333.8 / -5.0 | 0.020 |  | nan |
| TIC31655792.01 | A | 0.4161 | 700.8 | 0.3 | timing+astrometry+rv | -9905.2 | -9793.0 / -118.4 / 0.0 | 0.020 | alias_ambiguous | 3077.6 |
| TIC258351350.01 | A | 0.7729 | 383.9 | 0.3 | timing+astrometry+rv | -9734.5 | -9609.0 / -119.9 / -9.5 | 0.020 |  | 384.7 |
| TIC164557531.01 | A | 2.6963 | 1166.3 | 0.1 | timing+astrometry+rv | -8562.4 | -4786.7 / -3759.4 / -19.7 | 0.020 |  | 1176.2 |
| TIC167304040.01 | A | 5.8190 | 1213.6 | 0.8 | timing+astrometry+rv | -6644.9 | -6648.0 / -4.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC92776364.01 | A | 0.8463 | 1741.1 | 0.6 | timing+astrometry+rv | -6141.9 | -6089.4 / -57.8 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC424461577.01 | A | 0.7448 | 999.1 | 0.5 | timing+astrometry+rv | -5819.4 | -5751.3 / -74.4 / 0.0 | 0.020 |  | 1013.3 |
| TIC3815360.01 | A | 19.4612 | 350.2 | 0.2 | astrometry+rv | -5537.8 | – / -5498.9 / -41.4 | 0.020 | alias_ambiguous | 349.1 |
| TIC316317026.01 | A | 3.5507 | 1616.1 | 0.1 | timing+astrometry+rv | -5261.1 | -0.0 / -5194.1 / -70.6 | 0.020 |  | 1657.6 |
| TIC286031430.01 | A | 0.3170 | 121.1 | 0.0 | timing+astrometry+rv | -4594.5 | 0.0 / -1277.1 / -3321.6 | 0.020 |  | 121.1 |
| TIC118826280.01 | A | 0.2465 | 465.5 | 0.1 | timing+astrometry+rv | -4572.8 | -4574.8 / -2.5 / -0.0 | 0.020 | alias_ambiguous | 1831.9 |
| TIC229751802.01 | A | 0.5163 | 216.8 | 0.5 | timing+astrometry+rv | -4427.9 | -4294.9 / -113.5 / -22.0 | 0.020 |  | 217.0 |
| TIC247205466.01 | A | 1.1529 | 3000.0 | 0.3 | timing+astrometry+rv | -4427.0 | -149.9 / -4144.7 / -134.1 | 0.020 | beyond_gaia_baseline | 3609.8 |
| TIC279323859.01 | A | 1.0800 | 569.6 | 0.3 | timing+astrometry+rv | -4031.4 | -4031.1 / -6.4 / 0.0 | 0.020 |  | nan |
| TIC76989773.01 | A | 3.5383 | 1202.9 | 0.2 | timing+astrometry+rv | -3990.1 | -629.7 / -3232.0 / -130.9 | 0.020 | alias_ambiguous | 1195.0 |
| TIC438071843.01 | A | 5.2415 | 1351.8 | 0.1 | timing+astrometry+rv | -3980.4 | -64.2 / -3842.5 / -76.6 | 0.020 |  | 1348.2 |
| TIC141975903.01 | A | 0.2577 | 1723.5 | 0.5 | timing+astrometry+rv | -3896.8 | -3854.3 / -47.1 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC237130278.01 | A | 0.4130 | 517.2 | 0.3 | timing+astrometry+rv | -3715.9 | -3538.8 / -181.6 / 0.0 | 0.020 | alias_ambiguous | 509.3 |
| TIC166773165.01 | A | 5.0315 | 2573.2 | 0.1 | timing+astrometry+rv | -3616.1 | -975.6 / -2475.8 / -167.5 | 0.020 | beyond_gaia_baseline | 2527.4 |
| TIC418720347.01 | A | 1.8039 | 2598.3 | 0.1 | timing+astrometry | -3522.0 | -3495.5 / -29.5 / – | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC357979050.01 | A | 2.3466 | 2456.5 | 0.6 | timing+astrometry+rv | -3484.9 | -3482.3 / -8.9 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC237944385.01 | A | 4.4249 | 1313.2 | 0.8 | timing+astrometry+rv | -3469.5 | -2286.4 / -1187.4 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC260161144.01 | A | 2.2341 | 2154.7 | 0.7 | timing+astrometry+rv | -3379.9 | -3341.5 / -42.1 / -0.2 | 0.020 | beyond_gaia_baseline | 2051.3 |
| TIC115275539.01 | A | 1.7631 | 2634.2 | 0.2 | timing+astrometry+rv | -3329.4 | -2.6 / -2766.2 / -562.4 | 0.020 | beyond_gaia_baseline | 3480.1 |
| TIC219176881.01 | A | 0.4637 | 599.8 | 0.4 | timing+astrometry+rv | -3273.7 | -3239.0 / -39.8 / 0.0 | 0.020 |  | 4862.7 |
| TIC198076334.01 | A | 0.7826 | 609.3 | 0.1 | timing+astrometry+rv | -3217.4 | -3110.9 / -109.1 / -0.1 | 0.020 |  | nan |
| TIC150361911.01 | A | 2.4939 | 591.6 | 0.6 | timing+astrometry+rv | -3190.5 | -3190.3 / -7.0 / 0.0 | 0.020 |  | 2437.6 |
| TIC377296926.01 | A | 0.4314 | 586.8 | 0.8 | timing+astrometry+rv | -3186.2 | -3186.1 / -6.2 / 0.0 | 0.020 | e_grid_edge | 2342.8 |
| TIC356150515.01 | A | 0.6121 | 1794.9 | 0.6 | timing+astrometry+rv | -3133.4 | -3107.4 / -30.9 / 0.0 | 0.020 |  | 2086.3 |
| TIC31796120.01 | A | 1.9942 | 2616.4 | 0.3 | timing+astrometry+rv | -3116.8 | -3081.9 / -40.8 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC263930790.01 | A | 1.1248 | 2017.6 | 0.5 | timing+astrometry+rv | -3034.6 | -2993.5 / -45.9 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC229910746.01 | A | 2.5063 | 1760.8 | 0.2 | timing+astrometry+rv | -3029.5 | -2247.8 / -785.7 / -0.0 | 0.020 |  | 1827.1 |
| TIC99254945.01 | A | 7.7078 | 2712.3 | 0.2 | astrometry+rv | -3019.7 | – / -3015.0 / -6.6 | 0.020 | longer_than_data;beyond_gaia_baseline | nan |
| TIC55369219.01 | A | 1.9796 | 621.6 | 0.3 | timing+astrometry+rv | -2824.0 | -2169.6 / -658.1 / -0.0 | 0.020 |  | 621.8 |
| TIC353650675.01 | A | 1.2462 | 1222.2 | 0.4 | timing+astrometry+rv | -2762.4 | -2321.0 / -445.3 / 0.0 | 0.020 | alias_ambiguous | 1214.9 |
| TIC278861826.01 | A | 1.0676 | 2081.5 | 0.5 | timing+astrometry+rv | -2760.6 | -2746.4 / -15.9 / -1.5 | 0.020 | beyond_gaia_baseline | nan |
| TIC359676320.01 | A | 0.4976 | 1650.0 | 0.3 | timing+astrometry | -2540.6 | -2232.0 / -309.8 / – | 0.020 |  | 1699.4 |
| TIC49671442.01 | A | 4.2004 | 2114.2 | 0.2 | astrometry+rv | -2529.5 | – / -2457.4 / -73.7 | 0.020 | longer_than_data;beyond_gaia_baseline | 2084.3 |
| TIC342782002.01 | A | 1.0976 | 799.2 | 0.1 | astrometry+rv | -2524.8 | – / -2384.9 / -140.8 | 0.020 |  | 792.1 |
| TIC260502102.01 | A | 7.3154 | 1238.2 | 0.8 | timing+astrometry+rv | -2510.2 | -2482.1 / -34.4 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC373915220.01 | A | 6.4708 | 2408.8 | 0.3 | timing+astrometry+rv | -2415.9 | -2026.4 / -391.6 / -1.2 | 0.020 | beyond_gaia_baseline | nan |
| TIC435863262.01 | A | 3.6574 | 905.0 | 0.3 | timing+astrometry+rv | -2388.4 | -2175.7 / -158.0 / -58.0 | 0.020 | alias_ambiguous | 902.3 |
| TIC121945407.01 | A | 0.9057 | 45.5 | 0.0 | timing+astrometry+rv | -2312.9 | -12.1 / -1024.6 / -1277.5 | 0.020 |  | 45.5 |
| TIC12790306.01 | A | 1.1847 | 54.7 | 0.0 | timing+astrometry+rv | -2288.6 | -125.0 / -189.4 / -1976.4 | 0.020 |  | 54.7 |
| TIC229804573.01 | A | 1.4641 | 719.0 | 0.2 | timing+astrometry+rv | -2213.6 | -36.7 / -2087.8 / -90.2 | 0.020 |  | 723.6 |
| TIC300560295.01 | A | 20.5888 | 2243.3 | 0.1 | timing+astrometry+rv | -2212.0 | -256.9 / -1931.5 / -27.0 | 0.020 | beyond_gaia_baseline | 2071.4 |
| TIC252294709.01 | A | 7.8589 | 2457.6 | 0.2 | timing+astrometry+rv | -2203.7 | -0.7 / -2202.2 / -3.5 | 0.020 | beyond_gaia_baseline | 3524.5 |
| TIC268404844.01 | A | 3.1609 | 166.9 | 0.5 | timing+astrometry+rv | -2157.1 | -2141.8 / -18.2 / -1.0 | 0.020 | alias_ambiguous | nan |
| TIC469979014.01 | A | 1.1626 | 1925.5 | 0.3 | timing+astrometry+rv | -2148.3 | -1762.0 / -389.4 / -0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 2074.9 |
| TIC128790976.01 | A | 3.5188 | 2524.3 | 0.2 | timing+astrometry+rv | -2146.8 | 0.0 / -2080.3 / -70.0 | 0.020 | beyond_gaia_baseline | 9824.8 |
| TIC242944454.01 | A | 0.4048 | 780.0 | 0.8 | timing+astrometry+rv | -2139.1 | -2136.5 / -3.4 / -1.8 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC427240420.01 | A | 1.3884 | 321.4 | 0.3 | timing+astrometry+rv | -1892.2 | -1371.0 / -519.8 / -3.0 | 0.020 |  | 322.7 |
| TIC150326668.01 | A | 2.9578 | 3000.0 | 0.3 | timing+astrometry+rv | -1815.1 | -7.9 / -1808.6 / -0.5 | 0.020 | beyond_gaia_baseline | 2928.0 |
| TIC24972851.01 | A | 4.0217 | 1383.5 | 0.3 | timing+astrometry+rv | -1808.6 | -102.5 / -1709.6 / 0.0 | 0.020 |  | 1357.2 |
| TIC396134795.01 | A | 2.5885 | 1408.6 | 0.2 | timing+astrometry+rv | -1799.1 | -0.0 / -1714.4 / -87.6 | 0.020 |  | 1424.8 |
| TIC365301387.01 | A | 0.2754 | 212.0 | 0.2 | timing+astrometry+rv | -1697.2 | -1585.6 / -6.7 / -106.7 | 0.020 | gaia_acceleration;alias_ambiguous | 211.6 |
| TIC415345299.01 | A | 3.1863 | 912.4 | 0.1 | timing+astrometry+rv | -1681.6 | -0.0 / -1637.2 / -46.8 | 0.020 |  | 908.3 |
| TIC207496306.01 | A | 0.3293 | 113.3 | 0.0 | timing+astrometry+rv | -1660.1 | -1453.0 / -210.1 / 0.0 | 0.020 |  | 112.7 |
| TIC197886566.01 | A | 0.8722 | 3000.0 | 0.3 | timing+astrometry+rv | -1642.4 | -94.7 / -1501.8 / -46.4 | 0.020 | beyond_gaia_baseline | 2377.2 |
| TIC332488398.01 | A | 2.0836 | 1332.1 | 0.4 | timing+astrometry+rv | -1625.8 | -1492.8 / -116.1 / -19.2 | 0.020 | alias_ambiguous | 1291.6 |
| TIC402918064.01 | A | 1.2812 | 746.2 | 0.2 | timing+astrometry+rv | -1617.6 | 0.0 / -1587.1 / -34.0 | 0.020 |  | 746.7 |
| TIC77557473.01 | A | 0.5816 | 1218.2 | 0.8 | timing+astrometry+rv | -1569.2 | -1444.1 / -126.5 / -0.1 | 0.020 | e_grid_edge;alias_ambiguous | 2147.2 |
| TIC233574062.01 | A | 0.2995 | 349.7 | 0.2 | timing+astrometry+rv | -1563.0 | -1394.4 / -172.5 / 0.0 | 0.020 |  | nan |
| TIC143022688.01 | A | 1.5662 | 2045.1 | 0.7 | timing+astrometry+rv | -1555.1 | -1554.1 / -5.7 / 0.0 | 0.039 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC33862174.01 | A | 1.4145 | 1727.7 | 0.1 | timing+astrometry+rv | -1541.8 | -1535.1 / -10.9 / -0.0 | 0.020 |  | nan |
| TIC233193944.01 | A | 2.5056 | 2187.4 | 0.5 | timing+astrometry+rv | -1526.4 | -1505.8 / -18.1 / -5.7 | 0.020 | beyond_gaia_baseline | 3617.2 |
| TIC309434176.01 | A | 3.8188 | 1090.4 | 0.2 | timing+astrometry+rv | -1504.2 | -858.7 / -628.3 / -19.3 | 0.020 | alias_ambiguous | 1081.1 |
| TIC320536498.01 | A | 0.4106 | 1082.5 | 0.5 | timing+astrometry | -1459.1 | -1440.2 / -20.6 / – | 0.020 | alias_ambiguous | 1083.3 |
| TIC231010756.01 | A | 3.7845 | 2258.2 | 0.6 | timing+astrometry+rv | -1413.8 | -1357.0 / -61.9 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 2488.5 |
| TIC239022536.01 | A | 1.9311 | 627.2 | 0.3 | timing+astrometry+rv | -1404.5 | -1141.6 / -264.6 / -0.2 | 0.020 | alias_ambiguous | 623.6 |
| TIC7849727.01 | A | 0.9933 | 245.2 | 0.4 | timing+astrometry+rv | -1400.7 | -1331.5 / -73.7 / 0.0 | 0.020 | alias_ambiguous | 245.8 |
| TIC14207118.01 | A | 2.7047 | 2249.2 | 0.2 | timing+astrometry+rv | -1398.5 | -1.5 / -1400.8 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 2862.1 |
| TIC178938417.01 | A | 6.2653 | 2113.0 | 0.5 | timing+astrometry+rv | -1395.6 | 0.0 / -1370.6 / -28.7 | 0.020 | beyond_gaia_baseline | nan |
| TIC384031569.01 | A | 20.8225 | 1462.5 | 0.4 | timing+astrometry+rv | -1373.3 | -894.3 / -484.0 / 0.0 | 0.020 |  | 1476.5 |
| TIC82580956.01 | A | 1.8943 | 1299.4 | 0.2 | timing+astrometry+rv | -1340.9 | -1277.4 / -68.3 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC219843981.01 | A | 0.3016 | 639.7 | 0.4 | timing+astrometry+rv | -1308.6 | -975.4 / -336.3 / 0.0 | 0.020 | alias_ambiguous | 636.6 |
| TIC38699825.01 | A | 2.0846 | 1477.7 | 0.7 | timing+astrometry+rv | -1308.4 | -1215.1 / -97.8 / 0.0 | 0.020 | alias_ambiguous | 1472.1 |
| TIC272609309.01 | A | 1.5592 | 478.2 | 0.2 | timing+astrometry+rv | -1307.5 | -422.8 / -888.3 / 0.0 | 0.020 |  | 479.5 |
| TIC219900027.01 | A | 0.5153 | 1137.8 | 0.7 | timing+astrometry+rv | -1307.3 | -1308.7 / -3.6 / 0.0 | 0.020 | alias_ambiguous | 1976.9 |
| TIC237290473.01 | A | 0.8324 | 1368.7 | 0.2 | timing+astrometry | -1234.4 | -1040.4 / -195.0 / – | 0.020 |  | 1371.5 |
| TIC418292424.01 | A | 3.3638 | 1367.4 | 0.5 | timing+astrometry+rv | -1216.4 | -930.4 / -247.1 / -41.1 | 0.020 |  | 1347.7 |
| TIC220397947.01 | A | 3.5520 | 76.8 | 0.4 | timing+astrometry+rv | -1211.9 | -1000.3 / -216.0 / 0.0 | 0.020 |  | 76.5 |
| TIC298246821.01 | A | 0.3525 | 438.5 | 0.8 | timing+astrometry+rv | -1197.3 | -1123.8 / -77.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC470208013.01 | A | 5.5429 | 204.7 | 0.8 | timing+astrometry+rv | -1155.3 | -1127.4 / -33.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2127.4 |
| TIC270507305.01 | A | 1.2283 | 1351.4 | 0.3 | timing+astrometry+rv | -1153.5 | -798.1 / -331.6 / -24.8 | 0.020 |  | 1366.5 |
| TIC159636127.01 | A | 0.8147 | 291.8 | 0.2 | timing+astrometry+rv | -1152.0 | 0.0 / -1016.7 / -137.7 | 0.020 |  | 291.9 |
| TIC71612483.01 | A | 1.2164 | 80.8 | 0.2 | timing+astrometry+rv | -1120.6 | -116.3 / -813.9 / -191.0 | 0.020 |  | 80.8 |
| TIC366972961.01 | A | 2.5127 | 1439.3 | 0.2 | timing+astrometry+rv | -1092.5 | -265.9 / -829.6 / 0.0 | 0.020 |  | 1445.5 |
| TIC423524230.01 | A | 2.5812 | 132.2 | 0.0 | timing+astrometry+rv | -1081.4 | -0.0 / -828.1 / -255.3 | 0.020 |  | 132.1 |
| TIC470124714.01 | A | 5.5192 | 775.5 | 0.1 | timing+astrometry+rv | -1076.4 | -547.0 / -531.0 / -0.5 | 0.020 |  | 774.5 |
| TIC373844472.01 | A | 1.8391 | 175.4 | 0.6 | timing+astrometry+rv | -1060.8 | -845.4 / -175.9 / -41.0 | 0.020 |  | 175.5 |
| TIC417497545.01 | A | 4.7585 | 919.3 | 0.1 | timing+astrometry+rv | -1029.5 | -59.0 / -764.9 / -207.3 | 0.020 |  | 924.5 |
| TIC154511165.01 | A | 0.8404 | 2119.5 | 0.5 | timing+astrometry+rv | -1017.2 | -769.8 / -250.4 / 0.0 | 0.020 | beyond_gaia_baseline | 3708.6 |
| TIC7851729.01 | A | 1.2526 | 1096.1 | 0.3 | timing+astrometry+rv | -1002.6 | -971.3 / -35.4 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC377251803.01 | A | 0.5714 | 1460.1 | 0.2 | timing+astrometry+rv | -995.8 | -757.4 / -240.9 / 0.0 | 0.020 |  | 1309.0 |
| TIC300972613.01 | A | 0.7761 | 1984.6 | 0.1 | timing+astrometry+rv | -994.5 | -135.5 / -820.5 / -38.5 | 0.020 | beyond_gaia_baseline | 5474.7 |
| TIC393894013.01 | A | 0.8159 | 334.2 | 0.2 | timing+astrometry+rv | -987.0 | -1.9 / -987.6 / 0.0 | 0.020 |  | 334.4 |
| TIC265613590.01 | A | 4.8180 | 795.5 | 0.2 | timing+astrometry+rv | -972.0 | -18.1 / -847.0 / -108.4 | 0.020 |  | 793.3 |
| TIC174157888.01 | A | 0.3804 | 325.3 | 0.5 | timing+astrometry+rv | -947.5 | -735.3 / -215.3 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC164784457.01 | A | 1.2504 | 107.0 | 0.1 | timing+astrometry+rv | -942.3 | -806.7 / -127.2 / -9.7 | 0.020 |  | 106.7 |
| TIC27654882.01 | A | 2.2313 | 2407.3 | 0.4 | timing+astrometry+rv | -931.0 | -725.6 / -209.2 / 0.0 | 0.020 | beyond_gaia_baseline | 2569.9 |
| TIC462785373.01 | A | 31.8438 | 1977.7 | 0.1 | astrometry+rv | -929.6 | – / -925.7 / -5.9 | 0.020 | longer_than_data;beyond_gaia_baseline | 1884.0 |
| TIC367106469.01 | A | 1.4228 | 1524.6 | 0.5 | timing+astrometry | -926.2 | -670.7 / -256.4 / – | 0.020 | alias_ambiguous | 1596.9 |
| TIC412063998.01 | A | 0.3266 | 844.4 | 0.6 | timing+astrometry+rv | -923.3 | -926.2 / -1.7 / 0.0 | 0.020 | alias_ambiguous | 722.3 |
| TIC139703005.01 | A | 0.3319 | 763.0 | 0.4 | timing+astrometry+rv | -908.9 | -557.7 / -353.3 / 0.0 | 0.020 | alias_ambiguous | 762.6 |
| TIC237105551.01 | A | 95.6494 | 3000.0 | 0.3 | astrometry+rv | -903.3 | – / -887.8 / -18.0 | 0.020 | longer_than_data;beyond_gaia_baseline | 9993.9 |
| TIC436103335.01 | A | 7.7038 | 1948.0 | 0.2 | astrometry+rv | -887.0 | – / -739.4 / -148.9 | 0.020 | longer_than_data;beyond_gaia_baseline | 1985.4 |
| TIC26568753.01 | A | 5.1479 | 2006.2 | 0.3 | timing+astrometry+rv | -881.2 | 0.0 / -882.5 / -2.4 | 0.020 | beyond_gaia_baseline | 6296.9 |
| TIC409934687.01 | A | 5.8727 | 660.6 | 0.1 | timing+astrometry+rv | -857.8 | -0.0 / -831.7 / -28.4 | 0.020 |  | 662.4 |
| TIC128721058.01 | A | 5.7932 | 1296.9 | 0.3 | astrometry+rv | -853.2 | – / -846.1 / -8.2 | 0.020 |  | 1314.8 |
| TIC364186087.01 | A | 2.4524 | 1016.8 | 0.1 | timing+astrometry | -851.5 | -237.8 / -614.3 / – | 0.020 |  | 1019.2 |
| TIC59739922.01 | A | 0.5544 | 353.9 | 0.3 | timing+astrometry+rv | -821.8 | 0.0 / -692.7 / -130.8 | 0.020 |  | nan |
| TIC77139245.01 | A | 1.7371 | 2541.4 | 0.3 | timing+astrometry+rv | -811.3 | 0.0 / -809.3 / -4.7 | 0.020 | beyond_gaia_baseline | 5050.8 |
| TIC24704862.01 | A | 17.2005 | 1081.2 | 0.1 | astrometry+rv | -804.5 | – / -697.5 / -108.7 | 0.020 |  | 1092.4 |
| TIC327259175.01 | A | 2.1742 | 1200.6 | 0.4 | timing+astrometry+rv | -803.1 | -457.0 / -319.8 / -27.4 | 0.020 | alias_ambiguous | 1205.1 |
| TIC209313886.01 | A | 1.2912 | 235.0 | 0.2 | timing+astrometry+rv | -790.2 | -0.3 / -747.9 / -42.4 | 0.020 |  | 234.8 |
| TIC237069277.01 | A | 2.9004 | 620.2 | 0.8 | timing+astrometry+rv | -789.8 | -788.2 / -5.7 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2270.4 |
| TIC417175621.01 | A | 3.3328 | 556.7 | 0.8 | timing+astrometry+rv | -784.4 | -726.4 / -61.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC178858648.01 | A | 8.9465 | 1999.9 | 0.6 | timing+astrometry+rv | -778.7 | -282.4 / -499.9 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC219423316.01 | A | 1.1967 | 1403.9 | 0.1 | timing+astrometry+rv | -769.3 | -20.3 / -751.0 / 0.0 | 0.020 | alias_ambiguous | 1495.4 |
| TIC269762258.01 | A | 1.3246 | 431.8 | 0.2 | timing+astrometry+rv | -760.6 | -449.5 / -314.5 / 0.0 | 0.020 |  | 434.0 |
| TIC421285598.01 | A | 2.3580 | 1326.3 | 0.2 | timing+astrometry+rv | -748.2 | -715.2 / -37.2 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC206556127.01 | A | 2.2110 | 1504.6 | 0.8 | timing+astrometry+rv | -748.1 | -741.7 / -10.9 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC193822785.01 | A | 0.9668 | 547.2 | 0.3 | timing+astrometry+rv | -739.4 | -502.4 / -211.7 / -25.8 | 0.020 |  | 545.7 |
| TIC237234024.01 | A | 1.8958 | 172.3 | 0.2 | timing+astrometry+rv | -731.8 | -591.5 / -141.8 / -0.1 | 0.020 |  | 171.8 |
| TIC59091000.01 | A | 14.7912 | 2704.3 | 0.2 | astrometry+rv | -729.5 | – / -688.7 / -42.4 | 0.020 | longer_than_data;beyond_gaia_baseline | 2014.1 |
| TIC394179296.01 | A | 0.7309 | 654.3 | 0.1 | timing+astrometry+rv | -715.8 | -377.8 / -341.0 / 0.0 | 0.020 |  | 656.6 |
| TIC305386053.01 | A | 1.2420 | 602.3 | 0.2 | timing+astrometry+rv | -714.1 | -23.4 / -693.5 / 0.0 | 0.020 |  | 600.4 |
| TIC8673277.01 | A | 0.4212 | 456.9 | 0.3 | timing+astrometry+rv | -696.6 | -441.5 / -256.5 / 0.0 | 0.020 |  | 456.7 |
| TIC388602832.01 | A | 1.4791 | 1187.9 | 0.8 | timing+astrometry+rv | -695.8 | -685.7 / -13.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2038.7 |
| TIC76698707.01 | A | 0.5279 | 144.5 | 0.3 | timing+astrometry+rv | -689.9 | -18.5 / -503.3 / -167.8 | 0.020 |  | 144.4 |
| TIC356001283.01 | A | 0.2687 | 1044.6 | 0.2 | timing+astrometry+rv | -677.3 | -155.6 / -523.3 / 0.0 | 0.020 |  | 1034.4 |
| TIC337370789.01 | A | 0.8382 | 259.4 | 0.2 | timing+astrometry+rv | -667.8 | 0.0 / -662.2 / -7.9 | 0.020 |  | 259.7 |
| TIC207174531.01 | A | 0.6251 | 2321.3 | 0.4 | timing+astrometry+rv | -615.0 | -601.2 / -17.6 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | nan |
| TIC255802749.01 | A | 2.3978 | 174.2 | 0.2 | timing+astrometry+rv | -603.7 | -314.7 / -250.8 / -39.2 | 0.020 |  | 174.4 |
| TIC85031598.01 | A | 1.1550 | 7.5 | 0.5 | astrometry+rv | -602.5 | – / -598.1 / -4.8 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC376339249.01 | A | 6.3016 | 3000.0 | 0.5 | astrometry+rv | -586.0 | – / -580.8 / -6.2 | 0.020 | longer_than_data;beyond_gaia_baseline | 3519.3 |
| TIC122070918.01 | A | 1.0648 | 750.7 | 0.3 | timing+astrometry+rv | -573.0 | -152.1 / -423.2 / 0.0 | 0.020 |  | 753.9 |
| TIC261746657.01 | A | 1.3170 | 396.9 | 0.8 | timing+astrometry+rv | -564.2 | -502.4 / -63.3 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 396.0 |
| TIC289166536.01 | A | 0.4688 | 876.8 | 0.3 | timing+astrometry | -557.9 | -471.3 / -87.0 / – | 0.020 |  | nan |
| TIC437230910.01 | A | 0.3805 | 295.0 | 0.4 | astrometry+rv | -544.6 | – / -531.0 / -13.4 | 0.020 |  | 294.2 |
| TIC67808952.01 | A | 0.3279 | 82.3 | 0.8 | timing+astrometry+rv | -541.4 | -360.9 / -183.1 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC661540044.01 | A | 0.4613 | 456.9 | 0.2 | astrometry+rv | -531.1 | – / -442.9 / -88.2 | 0.020 |  | 459.9 |
| TIC172193428.01 | A | 2.9413 | 930.6 | 0.4 | timing+astrometry+rv | -524.0 | -0.0 / -481.4 / -44.3 | 0.020 |  | 929.6 |
| TIC229082842.01 | A | 0.3762 | 979.4 | 0.0 | timing+astrometry+rv | -523.5 | -13.4 / -474.8 / -34.2 | 0.020 |  | 975.8 |
| TIC436158814.01 | A | 7.2169 | 213.2 | 0.2 | astrometry+rv | -518.2 | – / -510.7 / -8.5 | 0.020 |  | nan |
| TIC387107961.01 | A | 2.7147 | 452.4 | 0.5 | timing+astrometry+rv | -517.3 | -372.4 / -147.5 / 0.0 | 0.020 |  | 443.1 |
| TIC239309691.01 | A | 0.3210 | 3000.0 | 0.2 | timing+astrometry+rv | -501.7 | -13.4 / -371.2 / -115.9 | 0.020 | beyond_gaia_baseline | 3496.6 |
| TIC337470211.01 | A | 1.3238 | 1617.2 | 0.2 | timing+astrometry+rv | -499.6 | -155.5 / -345.4 / -0.0 | 0.020 |  | 1547.4 |
| TIC196920546.01 | A | 1.5360 | 1377.9 | 0.5 | timing+astrometry+rv | -496.3 | -262.7 / -236.2 / 0.0 | 0.020 | alias_ambiguous | 1358.8 |
| TIC93316328.01 | A | 0.5158 | 422.6 | 0.3 | timing+astrometry+rv | -493.7 | -115.9 / -379.9 / 0.0 | 0.020 |  | 423.1 |
| TIC178938437.01 | A | 0.6236 | 2071.3 | 0.4 | timing+astrometry+rv | -484.0 | -376.4 / -109.8 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC278956474.01 | A | 5.4880 | 1213.9 | 0.2 | timing+astrometry+rv | -480.9 | -30.8 / -452.4 / -0.0 | 0.020 | alias_ambiguous | 1204.9 |
| TIC99931724.01 | A | 0.8079 | 863.4 | 0.2 | timing+astrometry+rv | -480.4 | -9.1 / -472.7 / -0.0 | 0.020 |  | 880.4 |
| TIC165310952.01 | A | 1.8053 | 2252.6 | 0.4 | timing+astrometry+rv | -466.7 | -187.7 / -281.7 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC370678161.01 | A | 7.5560 | 494.6 | 0.2 | timing+astrometry+rv | -462.5 | -76.1 / -385.6 / -2.1 | 0.020 |  | 489.5 |
| TIC431633352.01 | A | 0.5924 | 836.8 | 0.3 | timing+astrometry+rv | -453.3 | -11.0 / -444.1 / 0.0 | 0.020 |  | 843.5 |
| TIC371738956.01 | A | 0.2687 | 1394.4 | 0.7 | timing+astrometry | -452.3 | -428.9 / -23.9 / – | 0.020 | alias_ambiguous | 1450.1 |
| TIC381011161.01 | A | 1.3125 | 1058.0 | 0.2 | timing+astrometry+rv | -443.5 | -106.1 / -339.5 / 0.0 | 0.020 |  | 1072.9 |
| TIC191926695.01 | A | 1.9348 | 1386.5 | 0.8 | timing+astrometry+rv | -434.6 | -405.2 / -32.9 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC219373406.01 | A | 0.8619 | 1779.1 | 0.8 | timing+astrometry+rv | -431.6 | -417.3 / -17.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC121048789.01 | A | 1.2882 | 8.9 | 0.6 | timing+astrometry+rv | -429.9 | 0.0 / -26.0 / -406.2 | 0.020 | alias_ambiguous | 2557.7 |
| TIC116417661.01 | A | 2.2777 | 351.8 | 0.3 | timing+astrometry+rv | -418.6 | -0.0 / -401.1 / -19.0 | 0.020 |  | 352.3 |
| TIC140212820.01 | A | 0.7777 | 433.6 | 0.4 | timing+astrometry+rv | -418.3 | -24.2 / -359.6 / -33.7 | 0.020 |  | 434.0 |
| TIC143848624.01 | A | 5.4326 | 1235.3 | 0.4 | timing+astrometry+rv | -408.3 | 0.0 / -408.3 / -2.8 | 0.020 |  | 1226.2 |
| TIC452575636.01 | A | 2.0396 | 782.7 | 0.7 | timing+astrometry+rv | -405.6 | -291.6 / -116.6 / 0.0 | 0.020 |  | 803.9 |
| TIC368180294.01 | A | 1.2473 | 1374.5 | 0.8 | timing+astrometry+rv | -391.9 | -344.2 / -50.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC150388753.01 | A | 1.4135 | 998.7 | 0.1 | timing+astrometry+rv | -386.6 | -0.1 / -374.3 / -12.2 | 0.020 |  | 995.4 |
| TIC417728778.01 | A | 3.4310 | 807.2 | 0.3 | timing+astrometry+rv | -383.7 | -2.2 / -384.2 / 0.0 | 0.020 |  | 806.1 |
| TIC315937374.01 | A | 0.6058 | 663.1 | 0.2 | timing+astrometry+rv | -381.3 | -61.5 / -320.8 / 0.0 | 0.020 |  | 664.7 |
| TIC55753802.01 | A | 0.4156 | 2424.0 | 0.5 | timing+astrometry+rv | -373.8 | -323.7 / -52.5 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 2319.4 |
| TIC271924412.01 | A | 4.1511 | 112.9 | 0.3 | timing+astrometry+rv | -371.0 | -127.7 / -183.7 / -60.5 | 0.020 |  | 112.9 |
| TIC264508409.01 | A | 0.9745 | 542.3 | 0.3 | timing+astrometry+rv | -367.9 | -87.8 / -238.2 / -41.5 | 0.020 |  | 547.7 |
| TIC279314488.01 | A | 1.8325 | 2220.7 | 0.1 | timing+astrometry+rv | -365.7 | -2.5 / -362.0 / -1.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC240911922.01 | A | 12.0988 | 383.5 | 0.7 | astrometry+rv | -362.4 | – / -359.8 / -3.7 | 0.020 | alias_ambiguous | 2756.5 |
| TIC455463415.01 | A | 5.8531 | 1834.0 | 0.2 | timing+astrometry | -362.4 | -95.4 / -267.6 / – | 0.020 |  | nan |
| TIC63192395.01 | A | 3.0651 | 183.7 | 0.3 | timing+astrometry+rv | -357.2 | -243.0 / -116.2 / -0.0 | 0.020 | alias_ambiguous | 182.9 |
| TIC376963666.01 | A | 1.2491 | 923.3 | 0.8 | timing+astrometry+rv | -357.0 | -342.4 / -18.1 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 936.3 |
| TIC441687696.01 | A | 2.2264 | 1672.0 | 0.5 | timing+astrometry+rv | -353.8 | -119.0 / -237.4 / 0.0 | 0.020 |  | 1737.2 |
| TIC44631957.01 | A | 15.3114 | 721.3 | 0.0 | astrometry+rv | -347.1 | – / -344.4 / -3.9 | 0.020 |  | 722.1 |
| TIC307304908.01 | A | 2.8281 | 2584.3 | 0.5 | timing+astrometry+rv | -346.9 | 0.0 / -348.0 / -1.4 | 0.020 | beyond_gaia_baseline | 2417.8 |
| TIC55339898.01 | A | 0.7196 | 865.8 | 0.3 | timing+astrometry+rv | -342.8 | -0.3 / -308.7 / -33.1 | 0.020 |  | 869.3 |
| TIC99013269.01 | A | 6.5701 | 606.0 | 0.5 | timing+astrometry+rv | -341.2 | -0.5 / -303.4 / -38.3 | 0.020 |  | 603.8 |
| TIC278068108.01 | A | 1.6258 | 221.9 | 0.5 | timing+astrometry+rv | -331.9 | -325.3 / -9.8 / 0.0 | 0.020 | alias_ambiguous | 223.8 |
| TIC390554357.01 | A | 3.6474 | 1323.4 | 0.4 | timing+astrometry+rv | -330.6 | -172.9 / -158.4 / -0.1 | 0.020 |  | 1319.2 |
| TIC333868181.01 | A | 15.6156 | 2016.6 | 0.2 | timing+astrometry+rv | -317.1 | -16.8 / -303.6 / 0.0 | 0.020 | beyond_gaia_baseline | 2563.9 |
| TIC417585921.01 | A | 4.9421 | 568.6 | 0.3 | timing+astrometry+rv | -301.5 | -49.6 / -253.6 / -0.0 | 0.020 |  | 566.0 |
| TIC220569051.01 | A | 2.7783 | 1642.5 | 0.3 | timing+astrometry+rv | -299.2 | -115.4 / -184.1 / -0.2 | 0.020 |  | 1828.4 |
| TIC275423476.01 | A | 2.9288 | 2088.4 | 0.7 | timing+astrometry+rv | -298.2 | -234.1 / -67.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC335720078.01 | A | 0.3779 | 991.1 | 0.3 | timing+astrometry+rv | -296.9 | -10.5 / -282.2 / -2.6 | 0.020 | alias_ambiguous | 996.4 |
| TIC454058066.01 | A | 6.4590 | 994.8 | 0.3 | timing+astrometry+rv | -295.9 | -1.6 / -294.4 / -0.6 | 0.020 |  | 965.7 |
| TIC294197236.01 | A | 1.9346 | 1668.6 | 0.5 | timing+astrometry+rv | -295.8 | -6.5 / -290.9 / 0.0 | 0.020 |  | nan |
| TIC190885165.01 | A | 3.3014 | 226.9 | 0.1 | timing+astrometry | -294.0 | -4.1 / -290.1 / – | 0.020 |  | 227.3 |
| TIC306272819.01 | A | 2.5460 | 937.5 | 0.4 | timing+astrometry+rv | -290.1 | -172.8 / -120.0 / 0.0 | 0.020 |  | 910.2 |
| TIC123625970.01 | A | 0.3171 | 3000.0 | 0.6 | timing+astrometry+rv | -290.0 | -165.3 / -102.5 / -20.8 | 0.020 | beyond_gaia_baseline | 1722.9 |
| TIC14091704.01 | A | 0.7650 | 1885.2 | 0.5 | timing+astrometry+rv | -279.2 | 0.0 / -277.4 / -2.5 | 0.020 |  | 3833.4 |
| TIC471013508.01 | A | 1.1626 | 2009.8 | 0.3 | timing+astrometry+rv | -278.9 | -1.7 / -277.8 / -0.0 | 0.020 | beyond_gaia_baseline | 2074.9 |
| TIC363847487.01 | A | 2.4012 | 1624.7 | 0.8 | timing+astrometry+rv | -275.6 | -123.8 / -153.9 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC198416591.01 | A | 0.3387 | 1077.0 | 0.8 | timing+astrometry+rv | -268.1 | -245.7 / -24.7 / 0.0 | 0.020 | e_grid_edge | 1120.5 |
| TIC80059889.01 | A | 3.0319 | 101.5 | 0.8 | timing+astrometry+rv | -261.2 | -72.9 / -188.1 / -0.5 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC320268279.01 | A | 0.4507 | 828.0 | 0.4 | timing+astrometry+rv | -261.0 | -91.1 / -169.8 / -0.0 | 0.020 |  | 824.6 |
| TIC52280468.01 | A | 1.1365 | 550.2 | 0.1 | timing+astrometry+rv | -258.4 | -4.5 / -255.6 / 0.0 | 0.020 |  | 551.6 |
| TIC331947033.01 | A | 3.0253 | 218.2 | 0.6 | timing+astrometry+rv | -254.9 | -6.1 / -234.1 / -14.8 | 0.020 |  | 218.9 |
| TIC343757299.01 | A | 5.8192 | 1628.5 | 0.4 | timing+astrometry+rv | -250.9 | -17.6 / -222.2 / -11.5 | 0.020 | alias_ambiguous | 3013.3 |
| TIC264592553.01 | A | 4.5551 | 1294.0 | 0.6 | timing+astrometry+rv | -248.8 | -85.2 / -165.1 / -0.0 | 0.020 |  | nan |
| TIC322493523.01 | A | 1.5323 | 1048.7 | 0.7 | timing+astrometry+rv | -237.4 | -180.4 / -57.4 / -0.0 | 0.020 | alias_ambiguous | 1064.2 |
| TIC307488184.01 | A | 10.0669 | 99.2 | 0.1 | timing+astrometry+rv | -237.0 | -2.4 / -237.3 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC410359089.01 | A | 0.7523 | 2322.6 | 0.2 | timing+astrometry+rv | -234.8 | -4.7 / -225.5 / -3.2 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 5129.7 |
| TIC144598282.01 | A | 0.6604 | 381.7 | 0.4 | timing+astrometry+rv | -229.6 | -23.1 / -208.0 / 0.0 | 0.020 |  | 377.6 |
| TIC364964726.01 | A | 2.0601 | 104.6 | 0.2 | timing+astrometry+rv | -217.6 | 0.0 / -210.9 / -8.7 | 0.020 | alias_ambiguous | 104.6 |
| TIC452955107.01 | A | 0.3880 | 450.2 | 0.3 | timing+astrometry+rv | -215.7 | -7.9 / -134.0 / -72.6 | 0.020 |  | 450.7 |
| TIC177118177.01 | A | 2.5043 | 1335.2 | 0.2 | timing+astrometry+rv | -215.2 | -1.7 / -214.3 / -0.0 | 0.020 |  | 1338.3 |
| TIC301072091.01 | A | 7.9087 | 2568.4 | 0.2 | timing+astrometry+rv | -215.1 | -85.4 / -131.5 / -0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC275367529.01 | A | 2.5799 | 103.8 | 0.6 | timing+astrometry+rv | -213.9 | 0.0 / -178.5 / -37.5 | 0.020 |  | 103.9 |
| TIC316918055.01 | A | 0.8085 | 34.7 | 0.1 | astrometry+rv | -205.4 | – / -202.5 / -2.7 | 0.020 | alias_ambiguous | nan |
| TIC410654298.01 | A | 20.1213 | 169.1 | 0.4 | astrometry+rv | -205.3 | – / -180.6 / -26.0 | 0.020 |  | 169.5 |
| TIC123042728.01 | A | 1.3129 | 105.9 | 0.6 | timing+astrometry+rv | -204.4 | -98.0 / -102.7 / -3.1 | 0.020 |  | 106.0 |
| TIC77320223.01 | A | 8.6063 | 207.8 | 0.2 | astrometry+rv | -203.2 | – / -199.5 / -4.5 | 0.020 |  | 209.2 |
| TIC167656297.01 | A | 2.2656 | 1388.9 | 0.3 | timing+astrometry | -202.5 | -28.2 / -174.3 / – | 0.020 |  | nan |
| TIC173710176.01 | A | 1.6188 | 48.3 | 0.5 | timing+astrometry+rv | -199.3 | 0.0 / -117.1 / -83.4 | 0.020 |  | 48.3 |
| TIC219310882.01 | A | 0.7542 | 3000.0 | 0.3 | timing+astrometry+rv | -198.9 | -195.3 / -5.5 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC176983267.01 | A | 0.4181 | 1743.4 | 0.2 | timing+astrometry+rv | -197.9 | -36.1 / -162.9 / 0.0 | 0.020 |  | 4259.3 |
| TIC5981829.01 | A | 1.7991 | 1129.8 | 0.8 | timing+astrometry+rv | -196.4 | -102.6 / -95.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1160.5 |
| TIC29478974.01 | A | 12.4541 | 1872.2 | 0.4 | timing+astrometry+rv | -195.5 | -0.0 / -183.2 / -13.9 | 0.020 |  | 2119.9 |
| TIC402130407.01 | A | 0.2991 | 2542.4 | 0.2 | timing+astrometry+rv | -190.9 | -19.4 / -172.0 / 0.0 | 0.020 | beyond_gaia_baseline | 3347.0 |
| TIC48476907.01 | A | 4.7107 | 768.4 | 0.7 | astrometry+rv | -188.0 | – / -185.9 / -2.5 | 0.020 |  | 776.4 |
| TIC441406061.01 | A | 3.0183 | 2056.4 | 0.2 | timing+astrometry+rv | -187.2 | -9.8 / -178.6 / -0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC167208380.01 | A | 18.3189 | 916.6 | 0.5 | timing+astrometry+rv | -185.9 | -21.2 / -161.6 / -4.5 | 0.020 |  | 903.8 |
| TIC276162169.01 | A | 2.5502 | 117.6 | 0.3 | timing+astrometry+rv | -181.8 | -141.8 / -42.7 / 0.0 | 0.020 |  | 117.3 |
| TIC313142195.01 | A | 1.4619 | 8.3 | 0.1 | timing+astrometry+rv | -180.7 | 0.0 / -1.5 / -182.3 | 0.020 | gaia_acceleration | 8.3 |
| TIC245950209.01 | A | 0.9933 | 543.8 | 0.3 | timing+astrometry+rv | -180.4 | -26.1 / -149.6 / -3.4 | 0.020 | alias_ambiguous | 543.7 |
| TIC281341249.01 | A | 4.3830 | 958.8 | 0.8 | timing+astrometry+rv | -177.2 | -0.0 / -173.4 / -5.0 | 0.020 | e_grid_edge | 946.0 |
| TIC129913061.01 | A | 1.0964 | 60.4 | 0.6 | timing+astrometry+rv | -174.3 | -86.8 / -73.9 / -12.8 | 0.020 | alias_ambiguous | 60.4 |
| TIC189639080.01 | A | 3.1337 | 1558.5 | 0.3 | timing+astrometry | -173.9 | -100.1 / -74.1 / – | 0.020 |  | nan |
| TIC139419658.01 | A | 1.8468 | 1278.0 | 0.7 | timing+astrometry+rv | -172.2 | 0.0 / -164.6 / -8.6 | 0.020 |  | 1451.4 |
| TIC316660881.01 | A | 1.2507 | 1341.4 | 0.4 | timing+astrometry+rv | -171.8 | -97.6 / -75.0 / -0.0 | 0.020 |  | nan |
| TIC396339551.01 | A | 0.2516 | 157.3 | 0.1 | astrometry+rv | -170.2 | – / -166.8 / -2.6 | 0.020 |  | 157.7 |
| TIC92350408.01 | A | 2.9574 | 1485.4 | 0.5 | timing+astrometry+rv | -169.5 | 0.0 / -162.7 / -8.4 | 0.020 |  | 1580.8 |
| TIC310519261.01 | A | 0.3188 | 97.8 | 0.4 | timing+astrometry+rv | -167.1 | -163.8 / -3.7 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC335265326.01 | A | 3.8086 | 531.0 | 0.8 | timing+astrometry+rv | -163.6 | -164.9 / -1.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC255921197.01 | A | 0.8893 | 1025.1 | 0.3 | timing+astrometry+rv | -161.4 | -12.1 / -144.2 / -3.8 | 0.020 |  | 1047.0 |
| TIC387901176.01 | A | 3.7156 | 99.5 | 0.2 | timing+astrometry+rv | -161.1 | -5.8 / -157.3 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC79403459.01 | A | 0.4353 | 1215.8 | 0.7 | timing+astrometry+rv | -157.3 | -75.8 / -82.2 / 0.0 | 0.020 | alias_ambiguous | 1247.4 |
| TIC335499997.01 | A | 0.4328 | 52.7 | 0.5 | timing+astrometry+rv | -156.3 | -149.3 / -9.2 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC164646288.01 | A | 0.7337 | 192.7 | 0.1 | timing+astrometry+rv | -154.8 | -20.0 / -135.5 / 0.0 | 0.020 |  | 192.6 |
| TIC416264037.01 | A | 1.1600 | 700.3 | 0.2 | timing+astrometry+rv | -153.9 | -41.3 / -114.0 / 0.0 | 0.020 |  | 691.1 |
| TIC167795859.01 | A | 6.2127 | 1238.2 | 0.4 | timing+astrometry+rv | -153.8 | -76.8 / -76.8 / -0.7 | 0.020 |  | 1361.8 |
| TIC374447935.01 | A | 15.5146 | 3000.0 | 0.5 | astrometry+rv | -153.1 | – / -133.8 / -20.3 | 0.020 | longer_than_data;beyond_gaia_baseline | 5755.5 |
| TIC199661915.01 | A | 8.3999 | 1335.9 | 0.6 | timing+astrometry+rv | -152.6 | 0.0 / -148.1 / -6.8 | 0.020 |  | 1345.6 |
| TIC315120782.01 | A | 0.9338 | 1835.4 | 0.5 | timing+astrometry+rv | -150.8 | -23.8 / -126.9 / -0.0 | 0.020 |  | 2881.1 |
| TIC452563490.01 | A | 4.4272 | 595.7 | 0.3 | timing+astrometry+rv | -149.4 | -41.7 / -109.5 / 0.0 | 0.020 |  | 598.6 |
| TIC441804888.01 | A | 2.7375 | 629.7 | 0.8 | timing+astrometry+rv | -148.0 | -147.8 / -2.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC102929927.01 | A | 5.5294 | 163.0 | 0.2 | timing+astrometry+rv | -140.8 | -84.6 / -38.0 / -18.8 | 0.020 | alias_ambiguous | nan |
| TIC255908136.01 | A | 3.8259 | 843.1 | 0.8 | timing+astrometry+rv | -135.9 | -43.0 / -94.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC183469904.01 | A | 3.5086 | 325.6 | 0.4 | timing+astrometry+rv | -134.0 | 0.0 / -133.4 / -2.2 | 0.020 |  | 328.7 |
| TIC147201138.01 | A | 1.8805 | 856.8 | 0.7 | timing+astrometry+rv | -133.9 | -106.3 / -29.8 / 0.0 | 0.020 | alias_ambiguous | 844.5 |
| TIC240873079.01 | A | 0.8056 | 605.2 | 0.6 | timing+astrometry+rv | -133.6 | -24.9 / -110.1 / 0.0 | 0.020 | alias_ambiguous | 603.5 |
| TIC270622446.01 | A | 2.4451 | 1623.0 | 0.5 | timing+astrometry+rv | -133.1 | -2.5 / -132.0 / 0.0 | 0.020 |  | nan |
| TIC97402522.01 | A | 0.8007 | 2334.8 | 0.4 | timing+astrometry+rv | -128.4 | -0.0 / -84.6 / -43.7 | 0.020 | longer_than_data;beyond_gaia_baseline | 2285.7 |
| TIC39643723.01 | A | 1.3132 | 281.9 | 0.2 | timing+astrometry+rv | -124.9 | -100.0 / -27.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC296449358.01 | A | 0.3351 | 307.2 | 0.5 | timing+astrometry+rv | -124.3 | -4.3 / -120.4 / 0.0 | 0.020 | alias_ambiguous | 307.4 |
| TIC24606516.01 | A | 0.4020 | 1645.3 | 0.5 | timing+astrometry+rv | -122.5 | -59.1 / -64.1 / 0.0 | 0.020 | alias_ambiguous | 1655.3 |
| TIC198008281.01 | A | 0.1316 | 138.1 | 0.4 | astrometry+rv | -122.0 | – / -92.9 / -28.1 | 0.020 |  | 137.6 |
| TIC401889117.01 | A | 6.5861 | 2124.6 | 0.6 | timing+astrometry+rv | -121.7 | -3.1 / -120.7 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC219222201.01 | A | 2.3833 | 1879.1 | 0.5 | timing+astrometry+rv | -121.2 | -4.8 / -117.7 / 0.0 | 0.020 |  | 2584.8 |
| TIC424723563.01 | A | 0.3698 | 2260.5 | 0.8 | timing+astrometry+rv | -119.1 | -107.9 / -8.5 / -1.3 | 0.020 | e_grid_edge;beyond_gaia_baseline | 3213.3 |
| TIC350480660.01 | A | 4.4639 | 2498.8 | 0.3 | timing+astrometry+rv | -118.2 | -19.9 / -82.1 / -16.0 | 0.020 | beyond_gaia_baseline | 4069.0 |
| TIC190390679.01 | A | 6.0545 | 1957.5 | 0.6 | timing+astrometry+rv | -115.1 | 0.0 / -113.9 / -3.2 | 0.020 | beyond_gaia_baseline | 5696.9 |
| TIC41536849.01 | A | 1.9145 | 1383.2 | 0.7 | timing+astrometry+rv | -113.3 | -3.4 / -111.2 / 0.0 | 0.020 |  | 1393.4 |
| TIC13968858.01 | A | 3.4849 | 292.6 | 0.6 | timing+astrometry | -109.1 | -1.4 / -107.6 / – | 0.020 |  | 291.3 |
| TIC255744818.01 | A | 3.0473 | 1832.3 | 0.3 | timing+astrometry+rv | -107.1 | -0.7 / -104.4 / -1.4 | 0.020 |  | 1695.1 |
| TIC262434790.01 | A | 0.3144 | 1127.2 | 0.5 | timing+astrometry+rv | -107.0 | -78.1 / -30.0 / 0.0 | 0.020 | alias_ambiguous | 1042.7 |
| TIC167692429.01 | A | 10.2639 | 329.9 | 0.5 | timing+astrometry+rv | -106.9 | -5.3 / -103.5 / 0.0 | 0.020 |  | 329.1 |
| TIC212344482.01 | A | 1.5051 | 1841.4 | 0.6 | timing+astrometry | -106.7 | -5.7 / -100.4 / – | 0.020 | alias_ambiguous | nan |
| TIC26432264.01 | A | 1.0499 | 1391.1 | 0.8 | timing+astrometry | -105.3 | -68.7 / -36.3 / – | 0.020 | e_grid_edge;alias_ambiguous | 1384.6 |
| TIC390661644.01 | A | 5.0810 | 1131.0 | 0.1 | timing+astrometry+rv | -104.6 | 0.0 / -102.8 / -3.7 | 0.020 |  | nan |
| TIC14617089.01 | A | 1.6689 | 485.9 | 0.7 | timing+astrometry | -99.7 | -85.1 / -14.8 / – | 0.020 | alias_ambiguous | nan |
| TIC166624433.01 | A | 2.4829 | 176.5 | 0.3 | timing+astrometry | -98.9 | -28.8 / -69.8 / – | 0.020 |  | 180.4 |
| TIC11113164.01 | A | 2.8390 | 1348.9 | 0.4 | timing+astrometry | -95.1 | -23.3 / -71.6 / – | 0.020 |  | 1423.0 |
| TIC231973885.01 | A | 2.8947 | 100.6 | 0.5 | timing+astrometry+rv | -94.9 | -9.5 / -87.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC426803687.01 | A | 1.4749 | 1058.0 | 0.6 | timing+astrometry+rv | -94.6 | -56.3 / -38.3 / -0.0 | 0.020 |  | 1131.6 |
| TIC156091346.01 | A | 2.3155 | 258.6 | 0.6 | timing+astrometry+rv | -94.0 | 0.0 / -79.6 / -15.6 | 0.020 |  | 257.3 |
| TIC85785338.01 | A | 2.2286 | 2736.5 | 0.8 | timing+astrometry+rv | -88.3 | -13.5 / -73.4 / -0.3 | 0.020 | e_grid_edge;beyond_gaia_baseline | nan |
| TIC95778110.01 | A | 1.5327 | 994.9 | 0.6 | timing+astrometry+rv | -86.3 | 0.0 / -80.4 / -6.6 | 0.020 |  | 982.4 |
| TIC337094559.01 | A | 1.7807 | 1209.0 | 0.5 | timing+astrometry+rv | -85.8 | -4.5 / -80.9 / -0.0 | 0.020 |  | 1220.7 |
| TIC17468122.01 | A | 4.9338 | 131.9 | 0.7 | timing+astrometry+rv | -84.3 | 0.0 / -80.3 / -5.3 | 0.020 |  | 132.4 |
| TIC280055342.01 | A | 0.7866 | 245.1 | 0.8 | timing+astrometry+rv | -82.6 | -11.9 / -70.6 / 0.0 | 0.020 | e_grid_edge | 245.6 |
| TIC305536358.01 | A | 0.5465 | 468.5 | 0.6 | timing+astrometry+rv | -82.2 | -9.7 / -72.3 / 0.0 | 0.020 |  | 470.4 |
| TIC273571987.01 | A | 0.7515 | 658.3 | 0.4 | timing+astrometry | -79.3 | -1.8 / -76.5 / – | 0.020 |  | 656.1 |
| TIC452895993.01 | A | 3.3374 | 1568.1 | 0.4 | timing+astrometry | -77.9 | -49.0 / -29.0 / – | 0.020 | alias_ambiguous | 1802.8 |
| TIC317507345.01 | A | 3.9402 | 2263.6 | 0.6 | timing+astrometry+rv | -75.2 | -0.0 / -60.5 / -15.0 | 0.020 | beyond_gaia_baseline | 2500.5 |
| TIC345482340.01 | A | 0.3651 | 44.4 | 0.4 | timing+astrometry+rv | -72.0 | -60.8 / -11.9 / 0.0 | 0.039 | alias_ambiguous | 2005.6 |
| TIC146039664.01 | A | 16.4953 | 849.7 | 0.8 | astrometry+rv | -68.1 | – / -65.4 / -3.3 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC170937974.01 | A | 0.8061 | 415.0 | 0.2 | timing+astrometry+rv | -68.1 | -21.7 / -46.8 / 0.0 | 0.020 |  | 409.9 |
| TIC229741985.01 | A | 0.1739 | 2275.5 | 0.2 | timing+astrometry+rv | -67.7 | -63.4 / -5.1 / 0.0 | 0.020 | beyond_gaia_baseline | 47.8 |
| TIC468754960.01 | A | 14.4983 | 914.7 | 0.3 | timing+astrometry+rv | -65.5 | -19.0 / -41.9 / -5.1 | 0.020 |  | 944.7 |
| TIC26542657.01 | A | 11.0056 | 570.8 | 0.6 | timing+astrometry+rv | -65.1 | -45.8 / -18.8 / -1.0 | 0.020 |  | nan |
| TIC184246521.01 | A | 2.4703 | 100.8 | 0.6 | timing+astrometry | -60.6 | -2.9 / -57.2 / – | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC366557556.01 | A | 0.4488 | 235.0 | 0.7 | timing+astrometry | -60.3 | -20.9 / -38.2 / – | 0.020 |  | 234.9 |
| TIC338071673.01 | A | 3.3784 | 1362.9 | 0.7 | timing+astrometry+rv | -58.9 | -11.1 / -45.3 / -1.6 | 0.020 |  | 1381.5 |
| TIC155915231.01 | A | 0.8669 | 80.4 | 0.4 | timing+astrometry+rv | -58.9 | -59.5 / 0.0 / -1.4 | 0.020 | alias_ambiguous | nan |
| TIC439519959.01 | A | 2.4468 | 2051.7 | 0.4 | timing+astrometry+rv | -57.7 | -9.7 / -48.0 / -0.0 | 0.039 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC8245065.01 | A | 0.3280 | 56.1 | 0.2 | timing+astrometry+rv | -56.9 | -0.0 / -49.1 / -6.3 | 0.020 | alias_ambiguous | nan |
| TIC238742795.01 | A | 2.7988 | 858.3 | 0.3 | timing+rv | -55.4 | -33.2 / – / -21.9 | 0.020 | alias_ambiguous | 881.6 |
| TIC359618989.01 | A | 1.8747 | 178.9 | 0.2 | timing+astrometry+rv | -53.0 | -45.7 / -8.4 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC11480287.01 | A | 2.3168 | 421.6 | 0.3 | timing+astrometry+rv | -50.9 | -18.8 / -32.7 / 0.0 | 0.020 | alias_ambiguous | 424.0 |
| TIC175182754.01 | A | 3.8093 | 100.3 | 0.5 | timing+astrometry+rv | -48.9 | -6.0 / -44.0 / 0.0 | 0.020 | alias_ambiguous | 1909.0 |
| TIC303441920.01 | A | 0.9176 | 491.8 | 0.7 | timing+astrometry+rv | -48.7 | -1.5 / -46.5 / 0.0 | 0.020 | alias_ambiguous | 489.1 |
| TIC316250867.01 | A | 0.6851 | 1203.5 | 0.7 | timing+astrometry+rv | -48.4 | -27.1 / -22.1 / 0.0 | 0.020 | alias_ambiguous | 1258.1 |
| TIC59834339.01 | A | 3.7945 | 399.3 | 0.7 | timing+astrometry+rv | -48.0 | 0.0 / -30.1 / -19.0 | 0.020 | alias_ambiguous | 399.8 |
| TIC159803421.01 | A | 0.5522 | 1776.6 | 0.7 | timing+astrometry+rv | -47.3 | -2.5 / -35.7 / -6.4 | 0.020 |  | 1888.8 |
| TIC320228013.01 | A | 6.8001 | 1195.8 | 0.8 | timing+astrometry+rv | -46.9 | -15.3 / -33.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC178242590.01 | A | 1.3020 | 1077.2 | 0.5 | timing+astrometry+rv | -46.3 | -3.1 / -43.8 / 0.0 | 0.020 |  | 1069.2 |
| TIC36883123.01 | A | 0.3353 | 42.7 | 0.8 | timing+astrometry+rv | -46.1 | 0.0 / -30.7 / -15.5 | 0.020 | e_grid_edge;alias_ambiguous | 2194.5 |
| TIC21184505.01 | A | 5.2920 | 264.5 | 0.2 | timing+astrometry+rv | -44.9 | 0.0 / -6.2 / -40.1 | 0.039 |  | nan |
| TIC261136311.01 | A | 8.8713 | 3000.0 | 0.7 | timing+astrometry+rv | -44.3 | -36.4 / -9.1 / -0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC339666028.01 | A | 1.0070 | 513.8 | 0.3 | timing+astrometry+rv | -41.9 | -0.8 / -16.4 / -22.7 | 0.020 | alias_ambiguous | nan |
| TIC283939331.01 | A | 3.5208 | 100.8 | 0.4 | timing+astrometry+rv | -41.3 | -37.5 / -4.8 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC339752629.01 | A | 0.3974 | 61.9 | 0.6 | timing+rv | -40.9 | -31.8 / – / -7.8 | 0.020 | alias_ambiguous | nan |
| TIC333057755.01 | A | 1.6609 | 150.6 | 0.8 | timing+astrometry+rv | -40.8 | -15.8 / -25.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC61730680.01 | A | 0.3366 | 1042.3 | 0.8 | timing+astrometry+rv | -40.7 | -37.6 / -0.0 / -2.4 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC5506314.01 | A | 8.2440 | 1221.5 | 0.8 | timing+astrometry | -40.0 | -5.2 / -34.7 / – | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC25078120.01 | A | 0.8232 | 1426.7 | 0.2 | timing+astrometry+rv | -39.6 | -7.9 / -31.3 / 0.0 | 0.020 |  | nan |
| TIC373702832.01 | A | 4.0339 | 997.0 | 0.6 | timing+astrometry | -37.6 | -4.7 / -32.4 / – | 0.020 |  | 994.6 |
| TIC153166843.01 | A | 1.9316 | 1685.4 | 0.8 | timing+astrometry+rv | -36.7 | -5.3 / -29.8 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC315810194.01 | A | 0.5434 | 1480.5 | 0.8 | timing+astrometry | -36.6 | -8.8 / -26.5 / – | 0.020 | e_grid_edge | nan |
| TIC330234754.01 | A | 2.7529 | 127.2 | 0.6 | timing+astrometry+rv | -35.3 | -23.4 / -12.9 / 0.0 | 0.020 | alias_ambiguous | 401.5 |
| TIC296672022.01 | A | 3.4668 | 85.8 | 0.7 | astrometry+rv | -34.8 | – / -31.5 / -3.1 | 0.020 | alias_ambiguous | 1987.3 |
| TIC248410138.01 | A | 0.8220 | 1625.5 | 0.3 | timing+astrometry+rv | -33.3 | -6.5 / -27.4 / 0.0 | 0.039 |  | 1325.8 |
| TIC220082557.01 | A | 2.2572 | 1352.0 | 0.5 | timing+astrometry | -32.9 | -14.8 / -17.5 / – | 0.020 |  | nan |
| TIC139148071.01 | A | 0.7008 | 2607.3 | 0.4 | timing+astrometry+rv | -32.5 | -2.8 / -24.1 / -2.8 | 0.020 | beyond_gaia_baseline | nan |
| TIC140346195.01 | A | 1.7291 | 60.7 | 0.7 | astrometry+rv | -32.1 | – / -11.7 / -20.1 | 0.020 | alias_ambiguous | 60.9 |
| TIC424508303.01 | A | 2.0832 | 1061.3 | 0.8 | timing+astrometry+rv | -30.4 | -2.7 / -27.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC140288359.01 | A | 2.7661 | 216.6 | 0.2 | timing+astrometry+rv | -30.2 | 0.0 / -24.8 / -5.7 | 0.020 | alias_ambiguous | nan |
| TIC461662516.01 | A | 0.3733 | 21.7 | 0.5 | timing+astrometry+rv | -29.7 | -24.0 / -3.1 / -0.2 | 0.020 | alias_ambiguous | 904.2 |
| TIC158113583.01 | A | 1.3872 | 474.8 | 0.8 | timing+astrometry+rv | -29.1 | -3.5 / -25.7 / 0.0 | 0.020 | e_grid_edge | 472.0 |
| TIC90716944.01 | A | 16.0510 | 987.5 | 0.8 | astrometry+rv | -28.4 | – / -26.3 / -2.4 | 0.020 | e_grid_edge | nan |
| TIC197760286.01 | A | 0.6013 | 11.9 | 0.4 | astrometry+rv | -28.1 | – / -24.2 / -2.8 | 0.020 | alias_ambiguous | 2306.9 |
| TIC179368346.01 | A | 0.2627 | 91.4 | 0.4 | timing+astrometry+rv | -24.7 | -8.9 / -0.0 / -13.7 | 0.020 | alias_ambiguous | nan |
| TIC147314529.01 | A | 0.9256 | 69.1 | 0.5 | timing+astrometry+rv | -24.1 | -13.7 / 0.0 / -11.0 | 0.020 | alias_ambiguous | nan |
| TIC90911675.01 | A | 3.9624 | 2528.9 | 0.7 | timing+astrometry+rv | -22.9 | -2.9 / -20.2 / 0.0 | 0.020 | beyond_gaia_baseline | 2257.4 |
| TIC180730928.01 | A | 1.1349 | 238.4 | 0.8 | timing+astrometry+rv | -22.8 | -14.0 / -8.5 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC377506471.01 | A | 1.7747 | 474.6 | 0.8 | timing+astrometry+rv | -22.6 | -5.2 / -17.4 / 0.0 | 0.020 | e_grid_edge | 466.2 |
| TIC140659978.01 | A | 9.4401 | 946.4 | 0.7 | timing+astrometry+rv | -20.7 | -9.7 / -11.7 / 0.0 | 0.020 |  | nan |
| TIC370134610.01 | A | 14.4934 | 112.1 | 0.1 | astrometry+rv | -17.6 | – / -8.5 / -9.4 | 0.020 | alias_ambiguous | nan |
| TIC664915372.01 | A | 2.9727 | 74.6 | 0.5 | astrometry+rv | -17.4 | – / -6.3 / -10.8 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC103777040.01 | A | 0.4732 | 16.4 | 0.5 | timing+astrometry+rv | -17.0 | -14.1 / -1.7 / 0.0 | 0.039 | alias_ambiguous | 1741.3 |
| TIC83939434.01 | A | 0.9210 | 29.1 | 0.8 | timing+astrometry+rv | -16.9 | -6.5 / -9.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1892.0 |
| TIC457427613.01 | A | 1.2224 | 1652.9 | 0.7 | astrometry+rv | -16.5 | – / -4.9 / -10.9 | 0.020 |  | nan |
| TIC425077106.01 | A | 2.2322 | 285.8 | 0.8 | timing+astrometry | -16.4 | -9.7 / -5.9 / – | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC115046240.01 | A | 0.3458 | 815.0 | 0.8 | timing+astrometry+rv | -15.9 | -8.8 / -6.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 769.3 |
| TIC322549898.01 | A | 1.7945 | 2119.5 | 0.8 | timing+astrometry+rv | -15.6 | -2.6 / -13.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | nan |
| TIC365059891.01 | A | 14.8856 | 116.9 | 0.2 | astrometry+rv | -15.4 | – / -13.3 / -2.2 | 0.020 |  | nan |
| TIC292321872.01 | A | 8.6699 | 50.4 | 0.6 | astrometry+rv | -15.4 | – / -6.9 / -8.5 | 0.020 | alias_ambiguous | nan |
| TIC99028319.01 | A | 9.4615 | 194.7 | 0.1 | astrometry+rv | -15.3 | – / -8.9 / -6.4 | 0.020 | alias_ambiguous | nan |
| TIC458490358.01 | A | 0.3807 | 35.1 | 0.4 | timing+astrometry+rv | -15.1 | -9.0 / -4.1 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC43846099.01 | A | 0.4234 | 19.9 | 0.4 | timing+astrometry+rv | -14.9 | -3.7 / -7.2 / -0.9 | 0.020 | alias_ambiguous | nan |
| TIC118271395.01 | A | 0.3998 | 30.6 | 0.5 | timing+astrometry+rv | -13.8 | -11.1 / 0.0 / -3.4 | 0.039 | alias_ambiguous | nan |
| TIC431338625.01 | A | 0.6000 | 100.3 | 0.2 | timing+astrometry+rv | -13.7 | -10.7 / 0.0 / -2.5 | 0.020 | alias_ambiguous | nan |
| TIC404123632.01 | A | 3.3655 | 102.7 | 0.6 | timing+astrometry+rv | -13.5 | -4.3 / 0.0 / -10.6 | 0.020 |  | nan |
| TIC98828631.01 | A | 1.0157 | 20.9 | 0.3 | timing+astrometry+rv | -12.4 | -11.5 / 0.0 / -1.5 | 0.020 | alias_ambiguous | nan |
| TIC21442712.01 | A | 0.3495 | 292.8 | 0.4 | timing+astrometry+rv | -12.4 | -9.8 / -1.8 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC118271404.01 | A | 0.3998 | 39.0 | 0.8 | timing+astrometry+rv | -12.1 | -6.6 / -4.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | 9.4 |
| TIC124199788.01 | A | 2.3522 | 12.6 | 0.3 | timing+astrometry+rv | -11.5 | -0.0 / -5.0 / -5.6 | 0.020 | alias_ambiguous | nan |
| TIC43712632.01 | A | 0.9265 | 94.9 | 0.4 | timing+astrometry+rv | -10.3 | -6.1 / -0.2 / -1.3 | 0.039 | alias_ambiguous | nan |
| TIC142677613.01 | A | 6.1827 | 1493.4 | 0.4 | timing+astrometry+rv | -9.6 | 0.0 / -3.7 / -6.4 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC123153249.01 | A | 5.8784 | 72.5 | 0.7 | astrometry+rv | -9.6 | – / -3.2 / -6.1 | 0.020 | alias_ambiguous | nan |
| TIC161563111.01 | A | 0.7178 | 15.8 | 0.7 | timing+astrometry+rv | -9.5 | -7.8 / -1.4 / 0.0 | 0.020 |  | nan |
| TIC233390838.01 | A | 12.8950 | 153.9 | 0.2 | timing+astrometry+rv | -9.4 | 0.0 / -2.4 / -7.9 | 0.020 |  | nan |
| TIC601366244.01 | A | 4.7184 | 59.0 | 0.8 | timing+astrometry+rv | -9.3 | -5.7 / -3.3 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC229975095.01 | A | 5.1854 | 34.9 | 0.3 | timing+astrometry+rv | -8.6 | -3.5 / 0.0 / -6.3 | 0.020 | alias_ambiguous | nan |
| TIC99135781.01 | A | 3.2343 | 73.0 | 0.8 | astrometry+rv | -8.5 | – / -3.7 / -4.1 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC297701617.01 | A | 18.5553 | 325.1 | 0.7 | astrometry+rv | -7.8 | – / -5.5 / -2.3 | 0.020 | alias_ambiguous | nan |
| TIC160065970.01 | A | 1.3682 | 1711.0 | 0.8 | timing+astrometry+rv | -7.7 | -3.7 / -3.8 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC311925584.01 | A | 3.6460 | 176.1 | 0.3 | timing+astrometry+rv | -7.6 | 0.0 / -5.2 / -2.4 | 0.020 | alias_ambiguous | 22.4 |
| TIC99784331.01 | A | 0.5235 | 88.0 | 0.8 | timing+astrometry+rv | -7.4 | -2.1 / -4.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC5364915.01 | A | 11.1449 | 347.1 | 0.2 | timing+astrometry+rv | -7.2 | -0.0 / -2.8 / -4.5 | 0.020 | alias_ambiguous | nan |
| TIC461271719.01 | A | 3.8123 | 36.8 | 0.2 | timing+astrometry+rv | -6.6 | 0.0 / -1.5 / -4.8 | 0.020 | alias_ambiguous | nan |
| TIC258826816.01 | A | 41.6423 | 390.6 | 0.8 | timing+astrometry+rv | -6.5 | -0.0 / -5.7 / -1.5 | 0.020 | e_grid_edge | nan |
| TIC12723924.01 | A | 22.0002 | 226.1 | 0.7 | astrometry+rv | -6.0 | – / -3.2 / -2.9 | 0.039 |  | nan |
| TIC399253092.01 | A | 8.7210 | 465.7 | 0.8 | timing+astrometry+rv | -6.0 | -3.1 / -2.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC267542728.01 | A | 39.7265 | 1204.3 | 0.7 | timing+astrometry+rv | -5.8 | -4.2 / -2.1 / -0.0 | 0.020 |  | nan |
| TIC39018208.01 | A | 6.6493 | 490.6 | 0.6 | timing+astrometry+rv | -5.8 | -3.6 / -2.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC408618999.01 | A | 7.0731 | 580.0 | 0.5 | astrometry+rv | -5.5 | – / -2.7 / -2.4 | 0.020 | alias_ambiguous | 567.0 |
| TIC357358259.01 | A | 2.4959 | 19.1 | 0.6 | astrometry+rv | -5.3 | – / -1.6 / -3.0 | 0.020 | alias_ambiguous | 19.1 |
| TIC422844353.01 | A | 13.2694 | 173.0 | 0.8 | timing+astrometry+rv | -5.2 | -0.0 / -1.3 / -3.9 | 0.020 | e_grid_edge | nan |
| TIC150251466.01 | A | 12.3880 | 307.8 | 0.8 | astrometry+rv | -5.1 | – / -1.4 / -3.6 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC34236395.01 | A | 0.8793 | 15.0 | 0.8 | timing+astrometry+rv | -5.0 | 0.0 / -2.5 / -2.1 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC311062274.01 | A | 8.1895 | 304.8 | 0.4 | astrometry+rv | -4.5 | – / -1.9 / -2.2 | 0.020 | alias_ambiguous | nan |
| TIC349762699.01 | B | 31.3984 | 993.8 | 0.1 | timing+astrometry+rv | -5084.3 | -0.0 / -5090.9 / -0.0 | 0.020 |  | 991.0 |
| TIC268299560.01 | B | 8.7529 | 2699.4 | 0.1 | timing+astrometry+rv | -3106.7 | 0.0 / -3112.8 / -0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | 6879.3 |
| TIC376067182.01 | B | 3.1777 | 27.1 | 0.7 | timing+astrometry+rv | -2486.4 | 0.0 / -2490.3 / -0.3 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC368319105.01 | B | 2.7746 | 762.6 | 0.1 | timing+astrometry | -2316.5 | -0.0 / -2319.0 / – | 0.020 | alias_ambiguous | 764.3 |
| TIC260703820.01 | B | 27.0838 | 217.9 | 0.8 | astrometry+rv | -1664.4 | – / -1667.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC409319605.01 | B | 1.1360 | 2123.4 | 0.1 | timing+astrometry+rv | -1648.2 | 0.0 / -1653.1 / 0.0 | 0.039 | beyond_gaia_baseline | 2129.9 |
| TIC39011225.01 | B | 2.6286 | 2145.7 | 0.3 | timing+astrometry+rv | -1241.6 | 0.0 / -1245.5 / -0.0 | 0.020 | beyond_gaia_baseline | 2323.6 |
| TIC164552564.01 | B | 5.5890 | 2243.3 | 0.2 | timing+astrometry+rv | -1203.8 | 0.0 / -1209.7 / 0.0 | 0.020 | beyond_gaia_baseline | 16805.9 |
| TIC306763456.01 | B | 1.8330 | 1245.0 | 0.2 | timing+astrometry+rv | -1073.9 | -0.6 / -1074.1 / -0.3 | 0.020 |  | 1253.0 |
| TIC376915487.01 | B | 2.5401 | 2204.5 | 0.2 | timing+astrometry+rv | -1007.2 | 0.0 / -1012.3 / 0.0 | 0.020 | beyond_gaia_baseline | 2520.2 |
| TIC140659980.01 | B | 9.4401 | 507.4 | 0.2 | timing+astrometry+rv | -999.7 | -0.7 / -1002.4 / -0.0 | 0.020 | alias_ambiguous | 507.8 |
| TIC32551761.01 | B | 1.0850 | 982.9 | 0.1 | astrometry+rv | -954.1 | – / -956.5 / 0.0 | 0.020 |  | 995.1 |
| TIC156215585.01 | B | 2.9597 | 18.3 | 0.6 | timing+astrometry+rv | -850.0 | 0.0 / -855.0 / -0.0 | 0.020 | alias_ambiguous | 1900.7 |
| TIC269078565.01 | B | 2.4555 | 2324.7 | 0.3 | timing+astrometry+rv | -826.5 | 0.0 / -831.3 / 0.0 | 0.020 | beyond_gaia_baseline | 2760.5 |
| TIC279692257.01 | B | 2.6166 | 2242.6 | 0.1 | timing+astrometry+rv | -792.9 | 0.0 / -797.5 / 0.0 | 0.020 | beyond_gaia_baseline | 2439.9 |
| TIC38125059.01 | B | 4.2299 | 48.3 | 0.8 | astrometry+rv | -725.6 | – / -726.7 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC220435095.01 | B | 3.4231 | 99.6 | 0.1 | timing+astrometry+rv | -716.0 | 0.0 / -720.2 / -0.0 | 0.020 | alias_ambiguous | 3334.1 |
| TIC33742428.01 | B | 4.9778 | 26.4 | 0.6 | timing+astrometry+rv | -691.8 | 0.0 / -696.7 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC28586609.01 | B | 3.8668 | 44.3 | 0.8 | timing+astrometry+rv | -669.9 | -0.0 / -674.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC264594193.01 | B | 2.2288 | 1446.4 | 0.1 | timing+astrometry+rv | -632.0 | 0.0 / -636.2 / 0.0 | 0.020 |  | 2082.4 |
| TIC232632890.01 | B | 1.3493 | 542.6 | 0.2 | astrometry+rv | -602.2 | – / -604.6 / 0.0 | 0.020 | alias_ambiguous | 546.8 |
| TIC394340319.01 | B | 3.0373 | 462.4 | 0.2 | timing+astrometry+rv | -585.2 | -0.0 / -589.6 / 0.0 | 0.020 |  | 461.5 |
| TIC365570620.01 | B | 0.8583 | 521.3 | 0.2 | astrometry+rv | -584.0 | – / -586.9 / 0.0 | 0.020 |  | 518.7 |
| TIC354535363.01 | B | 1.7997 | 382.6 | 0.4 | timing+astrometry+rv | -565.1 | 0.0 / -567.8 / -0.0 | 0.020 | alias_ambiguous | 381.5 |
| TIC44797681.01 | B | 0.4009 | 860.9 | 0.2 | timing+astrometry+rv | -521.2 | 0.0 / -525.8 / 0.0 | 0.020 |  | 852.5 |
| TIC262958558.01 | B | 3.5361 | 3000.0 | 0.1 | timing+astrometry+rv | -460.2 | 0.0 / -463.6 / -0.0 | 0.020 | beyond_gaia_baseline | 3126.0 |
| TIC157273321.01 | B | 5.5201 | 100.2 | 0.1 | timing+astrometry+rv | -448.6 | 0.0 / -453.2 / -0.0 | 0.020 | gaia_acceleration | nan |
| TIC167756615.01 | B | 19.1811 | 931.8 | 0.2 | astrometry+rv | -432.0 | – / -433.9 / -0.0 | 0.020 |  | 934.7 |
| TIC328350926.01 | B | 1.6981 | 24.8 | 0.8 | timing+astrometry+rv | -422.1 | 0.0 / -426.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC272650576.01 | B | 16.2568 | 2572.1 | 0.4 | timing+astrometry+rv | -420.7 | -0.0 / -425.3 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC409056401.01 | B | 4.9973 | 2021.5 | 0.3 | timing+astrometry+rv | -420.1 | 0.0 / -425.0 / 0.0 | 0.020 | beyond_gaia_baseline | 2882.0 |
| TIC1400770435.01 | B | 13.7431 | 99.6 | 0.4 | timing+astrometry+rv | -417.8 | 0.0 / -422.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC315777423.01 | B | 4.9318 | 101.3 | 0.2 | timing+astrometry+rv | -391.7 | 0.0 / -396.6 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC455769191.01 | B | 4.5424 | 116.9 | 0.1 | timing+astrometry+rv | -377.5 | 0.0 / -378.6 / -1.2 | 0.020 |  | 116.9 |
| TIC189814368.01 | B | 2.7925 | 49.2 | 0.8 | timing+astrometry+rv | -366.3 | 0.0 / -367.2 / -1.3 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC256640561.01 | B | 1.7202 | 11.4 | 0.2 | timing+astrometry+rv | -357.8 | 0.0 / -362.4 / 0.0 | 0.020 | alias_ambiguous | 5673.4 |
| TIC302457456.01 | B | 0.9752 | 2318.4 | 0.3 | timing+astrometry+rv | -351.9 | 0.0 / -355.9 / 0.0 | 0.020 | beyond_gaia_baseline | 7053.0 |
| TIC434437489.01 | B | 1.8520 | 710.6 | 0.1 | timing+astrometry+rv | -336.2 | -1.3 / -336.6 / 0.0 | 0.020 |  | 709.8 |
| TIC436802660.01 | B | 1.5378 | 2375.7 | 0.3 | timing+astrometry | -332.8 | -0.0 / -333.7 / – | 0.020 | beyond_gaia_baseline | nan |
| TIC420448703.01 | B | 1.1734 | 1532.1 | 0.5 | astrometry+rv | -332.0 | – / -334.2 / 0.0 | 0.020 |  | 1528.0 |
| TIC38686737.01 | B | 2.2471 | 13.6 | 0.5 | timing+astrometry+rv | -312.2 | 0.0 / -316.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC377390037.01 | B | 1.8052 | 1649.7 | 0.6 | timing+astrometry+rv | -311.7 | 0.0 / -314.3 / -0.0 | 0.020 |  | 1727.4 |
| TIC320913313.01 | B | 5.4726 | 51.1 | 0.8 | timing+astrometry+rv | -298.5 | 0.0 / -303.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC116380226.01 | B | 15.3227 | 1223.7 | 0.2 | astrometry+rv | -297.3 | – / -299.2 / -0.0 | 0.020 |  | 1237.9 |
| TIC158979332.01 | B | 1.5322 | 18.0 | 0.4 | timing+astrometry+rv | -294.0 | 0.0 / -298.7 / 0.0 | 0.020 | alias_ambiguous | 2394.0 |
| TIC369334982.01 | B | 6.9590 | 1829.3 | 0.2 | timing+astrometry+rv | -290.1 | -0.5 / -292.0 / -0.0 | 0.020 |  | 1906.6 |
| TIC256775514.01 | B | 0.2977 | 296.8 | 0.3 | timing+astrometry+rv | -264.8 | 0.0 / -269.5 / 0.0 | 0.020 |  | nan |
| TIC468162834.01 | B | 2.6221 | 1486.5 | 0.4 | timing+astrometry | -261.7 | -0.0 / -263.2 / – | 0.020 |  | 1459.1 |
| TIC428003183.01 | B | 0.7426 | 1823.4 | 0.5 | timing+astrometry+rv | -252.9 | -1.3 / -251.8 / -0.0 | 0.020 |  | 2636.1 |
| TIC126586580.01 | B | 3.9277 | 1527.5 | 0.5 | timing+astrometry | -246.5 | -0.6 / -246.0 / – | 0.020 |  | nan |
| TIC365069916.01 | B | 6.3130 | 48.3 | 0.8 | astrometry+rv | -218.5 | – / -220.9 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2449.2 |
| TIC415469752.01 | B | 42.6306 | 1751.2 | 0.5 | astrometry+rv | -207.3 | – / -209.6 / -0.0 | 0.020 |  | nan |
| TIC259373684.01 | B | 21.6868 | 816.6 | 0.8 | timing+astrometry+rv | -203.1 | -0.0 / -206.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC57232909.01 | B | 3.4099 | 100.4 | 0.8 | timing+astrometry+rv | -202.5 | -0.0 / -205.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 3559.8 |
| TIC259470701.01 | B | 2.5430 | 1378.5 | 0.3 | timing+astrometry+rv | -202.2 | -0.7 / -203.4 / 0.0 | 0.020 | alias_ambiguous | 1419.2 |
| TIC456307422.01 | B | 2.6124 | 1225.8 | 0.4 | timing+astrometry | -199.6 | -0.0 / -200.3 / – | 0.020 |  | 1231.9 |
| TIC319863494.01 | B | 5.1355 | 999.2 | 0.3 | astrometry+rv | -196.4 | – / -198.3 / -0.0 | 0.020 |  | 1021.4 |
| TIC41896812.01 | B | 1.2608 | 56.0 | 0.8 | timing+astrometry+rv | -196.0 | 0.0 / -199.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC388843945.01 | B | 2.2096 | 2204.0 | 0.2 | timing+astrometry+rv | -189.1 | -0.0 / -191.7 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC376606423.01 | B | 0.8547 | 22.6 | 0.1 | timing+rv | -183.2 | 0.0 / – / -185.8 | 0.020 |  | 22.6 |
| TIC2353789.01 | B | 1.8717 | 1894.1 | 0.5 | timing+astrometry+rv | -180.9 | -0.3 / -182.0 / 0.0 | 0.020 |  | 1574.5 |
| TIC60658382.01 | B | 7.7505 | 41.1 | 0.8 | astrometry+rv | -180.0 | – / -182.2 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC36729364.01 | B | 0.3275 | 766.0 | 0.5 | timing+astrometry+rv | -179.5 | 0.0 / -181.5 / -0.0 | 0.020 | alias_ambiguous | 767.1 |
| TIC274700641.01 | B | 1.1813 | 1034.8 | 0.3 | timing+astrometry+rv | -176.9 | 0.0 / -179.8 / -0.0 | 0.020 | alias_ambiguous | 1043.2 |
| TIC11002748.01 | B | 0.7787 | 1252.4 | 0.2 | timing+astrometry+rv | -176.8 | -0.1 / -178.6 / 0.0 | 0.020 |  | 1265.1 |
| TIC386431674.01 | B | 17.4804 | 160.2 | 0.8 | astrometry+rv | -176.1 | – / -178.4 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC35101462.01 | B | 4.1729 | 24.6 | 0.8 | timing+astrometry+rv | -173.9 | 0.0 / -177.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC139303531.01 | B | 0.5395 | 4.0 | 0.6 | timing+astrometry+rv | -165.9 | 0.0 / -169.5 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC149583965.01 | B | 0.4628 | 936.2 | 0.4 | timing+astrometry+rv | -164.3 | 0.0 / -166.2 / -0.0 | 0.020 | alias_ambiguous | 927.4 |
| TIC299443090.01 | B | 1.1745 | 385.5 | 0.7 | timing+astrometry+rv | -156.2 | -0.0 / -157.0 / -0.0 | 0.020 | alias_ambiguous | 384.9 |
| TIC434479378.01 | B | 1.5663 | 192.5 | 0.3 | timing+astrometry+rv | -152.7 | -0.0 / -153.6 / -0.0 | 0.020 | alias_ambiguous | 190.6 |
| TIC288882010.01 | B | 2.5924 | 19.7 | 0.7 | timing+astrometry+rv | -148.9 | 0.0 / -152.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC291145873.01 | B | 3.2394 | 24.6 | 0.8 | timing+astrometry+rv | -148.5 | 0.0 / -150.0 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | 2299.2 |
| TIC399814051.01 | B | 1.1024 | 1958.0 | 0.8 | timing+astrometry+rv | -148.2 | 0.0 / -151.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 6545.8 |
| TIC170635351.01 | B | 11.7650 | 1791.3 | 0.4 | astrometry+rv | -146.7 | – / -148.5 / -0.0 | 0.020 | longer_than_data | 1960.1 |
| TIC201293780.01 | B | 0.9378 | 101.8 | 0.8 | timing+astrometry+rv | -145.4 | -0.8 / -144.2 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC219865181.01 | B | 1.1178 | 1412.3 | 0.6 | astrometry+rv | -142.3 | – / -143.1 / -0.0 | 0.020 | alias_ambiguous | 1410.7 |
| TIC129810365.01 | B | 0.2923 | 100.5 | 0.2 | timing+astrometry+rv | -142.3 | -0.2 / -142.7 / 0.0 | 0.020 | alias_ambiguous | 3676.2 |
| TIC284595199.01 | B | 3.4726 | 254.3 | 0.6 | timing+astrometry+rv | -142.0 | 0.0 / -145.4 / 0.0 | 0.020 |  | 255.0 |
| TIC407147727.01 | B | 0.5995 | 101.6 | 0.8 | timing+astrometry+rv | -141.1 | 0.0 / -143.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC304458680.01 | B | 1.0388 | 549.5 | 0.3 | timing+astrometry+rv | -140.8 | 0.0 / -143.4 / -0.0 | 0.020 |  | 547.4 |
| TIC409900613.01 | B | 2.2065 | 104.2 | 0.1 | timing+astrometry | -138.7 | 0.0 / -140.5 / – | 0.020 |  | 104.0 |
| TIC122707747.01 | B | 10.1650 | 1248.0 | 0.6 | timing+astrometry+rv | -137.0 | -0.0 / -138.3 / -0.6 | 0.020 |  | 1236.8 |
| TIC200282468.01 | B | 0.8520 | 1882.5 | 0.8 | timing+astrometry+rv | -130.5 | 0.0 / -133.9 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 3909.6 |
| TIC198109209.01 | B | 0.9582 | 1610.6 | 0.4 | timing+astrometry+rv | -128.3 | -0.0 / -130.6 / 0.0 | 0.020 | alias_ambiguous | 1804.6 |
| TIC326815804.01 | B | 1.0428 | 515.1 | 0.0 | timing+astrometry | -122.1 | 0.0 / -124.0 / – | 0.020 |  | 509.8 |
| TIC21827849.01 | B | 0.9426 | 427.6 | 0.3 | timing+astrometry | -121.7 | 0.0 / -123.8 / – | 0.020 |  | 422.8 |
| TIC26543048.01 | B | 2.0053 | 12.1 | 0.8 | timing+astrometry+rv | -120.9 | -0.4 / -121.3 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC308751185.01 | B | 1.3617 | 7.7 | 0.4 | timing+astrometry+rv | -117.6 | 0.0 / -121.5 / 0.0 | 0.020 | alias_ambiguous | 2738.8 |
| TIC178857934.01 | B | 1.4267 | 939.8 | 0.7 | timing+astrometry+rv | -116.6 | 0.0 / -120.4 / 0.0 | 0.020 |  | 939.7 |
| TIC60979860.01 | B | 2.3870 | 17.9 | 0.8 | timing+astrometry+rv | -113.9 | 0.0 / -116.2 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC193627658.01 | B | 0.7872 | 1982.4 | 0.4 | timing+astrometry+rv | -113.8 | -0.1 / -115.2 / 0.0 | 0.020 | beyond_gaia_baseline | 3110.6 |
| TIC214198381.01 | B | 10.6817 | 1434.1 | 0.1 | astrometry+rv | -113.5 | – / -115.1 / -0.0 | 0.020 |  | 1552.1 |
| TIC164677806.01 | B | 2.2236 | 1612.5 | 0.5 | astrometry+rv | -110.7 | – / -112.3 / 0.0 | 0.020 |  | 1740.7 |
| TIC293066086.01 | B | 0.4654 | 7.9 | 0.8 | timing+astrometry+rv | -109.2 | 0.0 / -112.9 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC25226885.01 | B | 1.6321 | 10.5 | 0.6 | timing+astrometry+rv | -107.1 | -0.0 / -107.4 / -0.0 | 0.020 | alias_ambiguous | 2586.3 |
| TIC253781040.01 | B | 0.2887 | 621.3 | 0.3 | timing+astrometry+rv | -106.3 | 0.0 / -108.2 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC265139391.01 | B | 3.5871 | 210.1 | 0.1 | timing+astrometry+rv | -106.2 | -0.0 / -109.1 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC395459736.01 | B | 3.6081 | 520.4 | 0.8 | astrometry+rv | -105.2 | – / -107.2 / 0.0 | 0.020 | e_grid_edge | 518.7 |
| TIC23753424.01 | B | 0.3456 | 136.9 | 0.0 | timing+astrometry+rv | -97.5 | 0.0 / -99.2 / 0.0 | 0.020 |  | 136.8 |
| TIC119058688.01 | B | 1.3480 | 12.6 | 0.8 | timing+astrometry+rv | -96.2 | -0.4 / -96.4 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC1450518.01 | B | 0.3337 | 629.2 | 0.5 | timing+astrometry+rv | -94.1 | 0.0 / -97.3 / 0.0 | 0.020 |  | 629.0 |
| TIC352951628.01 | B | 0.7071 | 101.4 | 0.4 | timing+astrometry+rv | -94.0 | 0.0 / -95.7 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC468887783.01 | B | 4.5293 | 39.0 | 0.8 | timing+astrometry+rv | -93.2 | 0.0 / -95.5 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC260003467.01 | B | 2.6044 | 99.4 | 0.2 | timing+astrometry+rv | -92.7 | 0.0 / -96.3 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC370960295.01 | B | 1.0939 | 285.3 | 0.4 | timing+astrometry+rv | -91.9 | -0.0 / -93.4 / 0.0 | 0.020 | alias_ambiguous | 285.1 |
| TIC389525208.01 | B | 6.7518 | 41.8 | 0.8 | astrometry+rv | -90.9 | – / -90.8 / -0.5 | 0.020 | e_grid_edge;alias_ambiguous | 2252.6 |
| TIC114819301.01 | B | 9.7721 | 199.5 | 0.7 | astrometry+rv | -90.8 | – / -92.7 / 0.0 | 0.020 | gaia_acceleration | nan |
| TIC206462116.01 | B | 2.9673 | 17.2 | 0.8 | timing+astrometry+rv | -89.9 | 0.0 / -92.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC34107676.01 | B | 0.3401 | 13.5 | 0.8 | timing+astrometry+rv | -88.0 | 0.0 / -90.6 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC299032481.01 | B | 0.7769 | 19.7 | 0.8 | astrometry+rv | -87.7 | – / -89.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC286566392.01 | B | 1.4467 | 346.4 | 0.7 | timing+astrometry+rv | -84.2 | 0.0 / -86.9 / 0.0 | 0.020 |  | 348.6 |
| TIC219707463.01 | B | 4.5073 | 23.6 | 0.5 | timing+astrometry+rv | -83.3 | -1.1 / -83.8 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC259671983.01 | B | 1.8737 | 1393.2 | 0.8 | timing+astrometry+rv | -82.8 | -0.8 / -81.9 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1443.7 |
| TIC254039358.01 | B | 1.4956 | 1361.4 | 0.7 | astrometry+rv | -79.7 | – / -80.6 / -0.0 | 0.020 |  | 1356.8 |
| TIC342332827.01 | B | 4.2254 | 954.4 | 0.3 | timing+astrometry | -79.5 | -0.0 / -80.0 / – | 0.020 |  | 949.8 |
| TIC16805617.01 | B | 8.4908 | 45.2 | 0.2 | astrometry+rv | -77.5 | – / -79.4 / 0.0 | 0.020 | alias_ambiguous | 1903.2 |
| TIC428257299.01 | B | 0.6390 | 9.0 | 0.5 | timing+astrometry+rv | -74.0 | 0.0 / -77.2 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC229808144.01 | B | 11.6100 | 100.0 | 0.8 | timing+astrometry+rv | -73.1 | -0.0 / -74.1 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC67688552.01 | B | 1.4622 | 495.2 | 0.6 | timing+astrometry+rv | -71.7 | -1.0 / -71.8 / 0.0 | 0.020 |  | 495.1 |
| TIC179034615.01 | B | 0.6622 | 1510.5 | 0.1 | timing+astrometry | -71.5 | 0.0 / -73.3 / – | 0.020 |  | nan |
| TIC176752680.01 | B | 1.5574 | 1660.1 | 0.5 | timing+astrometry+rv | -69.8 | -0.0 / -72.0 / 0.0 | 0.020 |  | 2582.1 |
| TIC138650903.01 | B | 2.5274 | 19.0 | 0.8 | timing+astrometry+rv | -68.5 | 0.0 / -71.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC270622440.01 | B | 2.4451 | 20.2 | 0.4 | timing+astrometry+rv | -65.9 | 0.0 / -67.5 / -0.0 | 0.020 |  | nan |
| TIC199662929.01 | B | 2.2936 | 99.3 | 0.2 | timing+astrometry+rv | -64.1 | -0.2 / -65.1 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC332079835.01 | B | 6.9564 | 1198.2 | 0.6 | astrometry+rv | -63.9 | – / -65.1 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC405387285.01 | B | 0.9879 | 7.7 | 0.7 | astrometry+rv | -63.6 | – / 0.0 / -67.3 | 0.020 | alias_ambiguous | nan |
| TIC458859193.01 | B | 1.1499 | 7.7 | 0.8 | timing+astrometry | -60.9 | 0.0 / -62.7 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC319606464.01 | B | 1.4965 | 297.2 | 0.4 | timing+astrometry | -60.6 | 0.0 / -62.3 / – | 0.020 |  | 298.1 |
| TIC13070701.01 | B | 0.4141 | 5.5 | 0.8 | timing+astrometry+rv | -55.9 | 0.0 / -58.3 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC265274458.01 | B | 2.9978 | 57.5 | 0.2 | timing+astrometry+rv | -55.8 | -0.0 / -55.5 / -0.2 | 0.020 |  | 57.5 |
| TIC135085261.01 | B | 4.4866 | 27.2 | 0.8 | astrometry+rv | -55.8 | – / -56.6 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC219164808.01 | B | 3.3546 | 472.9 | 0.6 | timing+astrometry+rv | -55.5 | 0.0 / -57.6 / 0.0 | 0.020 | alias_ambiguous | 469.9 |
| TIC191965113.01 | B | 20.8290 | 205.1 | 0.8 | astrometry+rv | -54.5 | – / -56.1 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1573.6 |
| TIC441694629.01 | B | 7.3300 | 99.3 | 0.7 | timing+astrometry+rv | -51.8 | -0.0 / -54.3 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC362104293.01 | B | 28.9625 | 262.4 | 0.8 | timing+astrometry+rv | -51.7 | -0.0 / -54.2 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC28359831.01 | B | 0.8905 | 19.7 | 0.3 | timing+astrometry+rv | -50.4 | 0.0 / -53.1 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC280206394.01 | B | 11.2366 | 1869.8 | 0.5 | astrometry+rv | -49.7 | – / -50.0 / -0.2 | 0.020 |  | 1503.4 |
| TIC322078735.01 | B | 0.7316 | 778.3 | 0.6 | timing+astrometry+rv | -48.8 | -0.1 / -48.7 / 0.0 | 0.020 |  | 772.0 |
| TIC452786194.01 | B | 1.0199 | 989.3 | 0.8 | timing+astrometry+rv | -48.6 | 0.0 / -49.7 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1020.0 |
| TIC117234769.01 | B | 2.0577 | 11.7 | 0.5 | timing+astrometry+rv | -48.4 | 0.0 / 0.0 / -52.8 | 0.020 | alias_ambiguous | nan |
| TIC427385758.01 | B | 4.9088 | 1060.3 | 0.7 | timing+astrometry+rv | -47.0 | 0.0 / -48.5 / -0.0 | 0.020 |  | nan |
| TIC251858265.01 | B | 1.0574 | 8.7 | 0.8 | timing+astrometry+rv | -45.2 | 0.0 / -47.5 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC201747686.01 | B | 1.3454 | 26.4 | 0.8 | timing+astrometry+rv | -45.0 | 0.0 / -47.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC71847068.01 | B | 2.5873 | 361.7 | 0.1 | timing+rv | -44.5 | 0.0 / – / -46.2 | 0.020 |  | nan |
| TIC177057901.01 | B | 0.6847 | 60.4 | 0.8 | timing+astrometry+rv | -42.9 | 0.0 / -45.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC146539195.01 | B | 0.2802 | 795.7 | 0.8 | astrometry+rv | -42.0 | – / -43.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 778.3 |
| TIC27845677.01 | B | 33.1602 | 799.7 | 0.8 | astrometry+rv | -41.7 | – / -43.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC60657338.01 | B | 0.2997 | 32.3 | 0.6 | timing+astrometry+rv | -41.7 | -0.1 / 0.0 / -41.8 | 0.020 | alias_ambiguous | nan |
| TIC364186197.01 | B | 4.4247 | 99.3 | 0.2 | timing+astrometry+rv | -41.7 | 0.0 / -43.9 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC458199516.01 | B | 3.0172 | 2297.9 | 0.2 | astrometry+rv | -36.7 | – / 0.0 / -39.8 | 0.020 | longer_than_data;beyond_gaia_baseline | nan |
| TIC421714420.01 | B | 38.6544 | 254.0 | 0.4 | astrometry+rv | -36.5 | – / -37.9 / -0.0 | 0.020 |  | nan |
| TIC143171265.01 | B | 1.1411 | 167.9 | 0.2 | timing+astrometry+rv | -36.5 | 0.0 / -35.7 / -1.1 | 0.020 |  | 167.8 |
| TIC164674435.01 | B | 1.7418 | 2343.5 | 0.3 | timing+astrometry+rv | -35.7 | 0.0 / -34.6 / -0.7 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC14709809.01 | B | 9.3911 | 749.9 | 0.1 | astrometry+rv | -35.1 | – / -0.2 / -36.4 | 0.020 |  | nan |
| TIC186337556.01 | B | 0.5256 | 16.8 | 0.8 | astrometry+rv | -34.8 | – / -35.7 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC139378835.01 | B | 1.0295 | 13.1 | 0.8 | timing+astrometry+rv | -34.5 | 0.0 / -35.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 6009.4 |
| TIC388431711.01 | B | 3.7538 | 156.5 | 0.4 | timing+astrometry+rv | -33.7 | 0.0 / -36.2 / 0.0 | 0.020 | alias_ambiguous | 156.6 |
| TIC233211759.01 | B | 100.2057 | 1859.5 | 0.2 | astrometry+rv | -33.2 | – / -34.0 / -0.4 | 0.020 |  | nan |
| TIC440657189.01 | B | 0.2601 | 336.2 | 0.8 | astrometry+rv | -32.9 | – / -33.8 / 0.0 | 0.020 | e_grid_edge | 332.9 |
| TIC441794509.01 | B | 14.0063 | 2587.4 | 0.4 | timing+astrometry+rv | -32.0 | -1.1 / -32.3 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC219765652.01 | B | 0.6660 | 99.0 | 0.1 | timing+astrometry+rv | -32.0 | 0.0 / -34.2 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC301160638.01 | B | 16.0184 | 82.0 | 0.8 | astrometry+rv | -31.4 | – / -31.6 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC273778807.01 | B | 1.1109 | 2453.9 | 0.8 | timing+astrometry+rv | -30.9 | -0.3 / -30.9 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 2162.9 |
| TIC257648522.01 | B | 2.6949 | 25.2 | 0.8 | timing+astrometry+rv | -30.1 | 0.0 / -32.9 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC303909865.01 | B | 2.1267 | 3000.0 | 0.3 | timing+astrometry+rv | -29.9 | -0.0 / -27.9 / -0.8 | 0.020 | beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | nan |
| TIC392909786.01 | B | 0.2038 | 82.7 | 0.8 | timing+astrometry+rv | -29.6 | 0.0 / -29.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC291651765.01 | B | 0.8274 | 2622.6 | 0.2 | timing+astrometry+rv | -29.5 | 0.0 / -31.0 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC407584737.01 | B | 5.6506 | 1899.3 | 0.6 | timing+astrometry+rv | -28.8 | -0.0 / -30.2 / 0.0 | 0.020 | alias_ambiguous | 1562.1 |
| TIC254258206.01 | B | 8.0195 | 41.0 | 0.2 | astrometry+rv | -28.7 | – / -29.8 / -0.0 | 0.020 | alias_ambiguous | 1890.2 |
| TIC159202185.01 | B | 0.2836 | 16.0 | 0.5 | timing+astrometry+rv | -28.0 | 0.0 / -25.9 / -0.8 | 0.020 | alias_ambiguous | nan |
| TIC445921773.01 | B | 2.4303 | 13.5 | 0.8 | timing+astrometry+rv | -27.7 | 0.0 / -27.6 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC300161053.01 | B | 13.3068 | 99.3 | 0.2 | timing+astrometry+rv | -27.6 | -0.0 / -29.8 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC458842028.01 | B | 7.7125 | 1164.9 | 0.5 | timing+astrometry+rv | -26.4 | 0.0 / -28.9 / 0.0 | 0.020 |  | 1165.8 |
| TIC410418820.01 | B | 8.5691 | 99.5 | 0.3 | timing+astrometry+rv | -26.2 | 0.0 / -27.8 / -0.0 | 0.020 | gaia_acceleration | nan |
| TIC73884611.01 | B | 1.6396 | 521.7 | 0.7 | timing+astrometry+rv | -25.6 | 0.0 / -0.0 / -27.5 | 0.020 | alias_ambiguous | nan |
| TIC177417406.01 | B | 1.9578 | 25.0 | 0.4 | timing+astrometry+rv | -25.2 | 0.0 / -26.9 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC323292655.01 | B | 1.6699 | 99.9 | 0.1 | timing+astrometry+rv | -24.7 | 0.0 / -26.2 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC293689267.01 | B | 14.8408 | 100.6 | 0.5 | astrometry+rv | -24.5 | – / -25.8 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC437242640.01 | B | 8.6354 | 3000.0 | 0.3 | timing+astrometry+rv | -24.2 | 0.0 / -26.4 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC16728252.01 | B | 4.8524 | 1533.2 | 0.7 | timing+astrometry+rv | -24.0 | 0.0 / -26.2 / 0.0 | 0.020 |  | nan |
| TIC144440290.01 | B | 15.0147 | 468.9 | 0.5 | astrometry+rv | -23.2 | – / -24.7 / 0.0 | 0.020 |  | nan |
| TIC350618622.01 | B | 52.9785 | 891.5 | 0.8 | timing+astrometry+rv | -21.6 | -0.0 / -23.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC353871287.01 | B | 3.1756 | 1748.8 | 0.8 | timing+astrometry+rv | -21.3 | -0.4 / -19.1 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | 2424.9 |
| TIC219403686.01 | B | 0.7602 | 1111.9 | 0.4 | timing+rv | -21.2 | 0.0 / – / -21.8 | 0.020 |  | 1121.8 |
| TIC301741193.01 | B | 6.8574 | 3000.0 | 0.4 | astrometry+rv | -21.1 | – / -22.5 / 0.0 | 0.020 | longer_than_data;beyond_gaia_baseline;gaia_acceleration | nan |
| TIC308015513.01 | B | 4.3257 | 44.0 | 0.8 | timing+astrometry+rv | -20.5 | 0.0 / -22.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC270219706.01 | B | 0.5132 | 4.5 | 0.8 | astrometry+rv | -19.8 | – / -21.2 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC202291965.01 | B | 1.5297 | 13.0 | 0.8 | timing+astrometry+rv | -19.3 | 0.0 / -21.6 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC1449640.01 | B | 3.5018 | 25.1 | 0.3 | timing+astrometry+rv | -19.1 | 0.0 / -20.1 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC262758522.01 | B | 12.3238 | 205.4 | 0.8 | astrometry+rv | -18.4 | – / -19.5 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC96106862.01 | B | 5.3798 | 50.0 | 0.8 | timing+astrometry+rv | -18.3 | 0.0 / -20.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC164554097.01 | B | 9.7266 | 99.9 | 0.1 | timing+astrometry+rv | -18.2 | 0.0 / -20.7 / 0.0 | 0.020 | gaia_acceleration | nan |
| TIC138171285.01 | B | 21.4976 | 384.5 | 0.8 | astrometry+rv | -17.8 | – / -18.5 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC196433833.01 | B | 23.8403 | 330.9 | 0.8 | astrometry+rv | -17.6 | – / -17.0 / -0.9 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC446872386.01 | B | 13.0807 | 1744.3 | 0.6 | timing+astrometry+rv | -17.5 | -0.6 / -17.9 / 0.0 | 0.020 |  | nan |
| TIC34145330.01 | B | 0.6405 | 5.5 | 0.8 | timing+astrometry+rv | -17.1 | 0.0 / -19.8 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC286355915.01 | B | 4.0767 | 129.2 | 0.1 | timing+astrometry+rv | -17.0 | -0.0 / -18.2 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC286923464.01 | B | 6.1350 | 2564.0 | 0.3 | timing+astrometry+rv | -16.4 | -0.0 / -16.6 / -0.1 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC423387084.01 | B | 0.7408 | 4.3 | 0.2 | timing+astrometry+rv | -15.7 | -0.0 / -12.8 / -0.9 | 0.039 | alias_ambiguous | 2502.5 |
| TIC117516791.01 | B | 19.4501 | 2716.3 | 0.8 | astrometry+rv | -15.6 | – / -16.5 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline;gaia_acceleration | nan |
| TIC121122016.01 | B | 13.9955 | 100.7 | 0.6 | timing+astrometry+rv | -15.6 | 0.0 / -18.1 / 0.0 | 0.020 |  | nan |
| TIC367448265.01 | B | 1.8655 | 226.4 | 0.8 | timing+astrometry+rv | -14.6 | 0.0 / -14.8 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC300293197.01 | B | 13.1176 | 67.4 | 0.4 | timing+rv | -14.5 | 0.0 / – / -16.1 | 0.020 |  | nan |
| TIC58018570.01 | B | 2.0297 | 10.4 | 0.3 | timing+astrometry+rv | -14.1 | 0.0 / -15.7 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC157999789.01 | B | 26.1409 | 153.9 | 0.8 | timing+astrometry+rv | -13.7 | -0.0 / -14.6 / -0.1 | 0.020 | e_grid_edge | nan |
| TIC142262969.01 | B | 15.5149 | 163.2 | 0.8 | astrometry+rv | -13.4 | – / -14.3 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC142852841.01 | B | 3.4208 | 204.9 | 0.8 | timing+astrometry+rv | -13.1 | -0.0 / -13.6 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC451211626.01 | B | 2.4527 | 1737.2 | 0.4 | timing+astrometry | -13.1 | 0.0 / -13.9 / – | 0.020 | gaia_acceleration | nan |
| TIC8669966.01 | B | 3.3943 | 1099.5 | 0.8 | timing+astrometry+rv | -12.3 | 0.0 / -13.4 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1138.0 |
| TIC290170195.01 | B | 0.2089 | 4.0 | 0.3 | astrometry+rv | -12.0 | – / -11.0 / -0.0 | 0.020 | alias_ambiguous | 6066.1 |
| TIC230050959.01 | B | 2.2345 | 3000.0 | 0.4 | astrometry+rv | -11.9 | – / -13.2 / 0.0 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC63126950.01 | B | 30.2993 | 455.6 | 0.8 | astrometry+rv | -11.8 | – / -12.2 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC454855280.01 | B | 7.9614 | 100.0 | 0.8 | timing+astrometry+rv | -11.7 | -0.0 / -13.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC93053299.01 | B | 0.4111 | 1478.3 | 0.8 | timing+astrometry+rv | -11.7 | -0.0 / -11.7 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 2031.6 |
| TIC396170777.01 | B | 6.5656 | 43.1 | 0.4 | timing+astrometry+rv | -11.5 | 0.0 / -13.3 / 0.0 | 0.020 |  | nan |
| TIC269701147.01 | B | 8.8803 | 1818.2 | 0.3 | timing+astrometry+rv | -11.3 | -0.0 / -13.1 / 0.0 | 0.020 | gaia_acceleration | nan |
| TIC197887879.01 | B | 14.5286 | 255.6 | 0.8 | astrometry+rv | -11.2 | – / -11.8 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC10467747.01 | B | 0.3026 | 2.1 | 0.8 | timing+astrometry+rv | -11.0 | -0.1 / -10.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC270517432.01 | B | 33.8466 | 228.0 | 0.8 | astrometry+rv | -10.8 | – / -11.6 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC267195931.01 | B | 4.3702 | 78.0 | 0.3 | timing+rv | -10.2 | 0.0 / – / -11.5 | 0.039 |  | nan |
| TIC136317809.01 | B | 2.7912 | 38.7 | 0.2 | timing+rv | -10.0 | 0.0 / – / -11.4 | 0.020 |  | nan |
| TIC356978132.01 | B | 60.1841 | 872.5 | 0.8 | astrometry+rv | -10.0 | – / -10.9 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC259006174.01 | B | 1.9396 | 1350.8 | 0.5 | timing+astrometry+rv | -9.6 | 0.0 / -10.7 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC9033144.01 | B | 14.1451 | 105.3 | 0.7 | astrometry+rv | -9.6 | – / -10.0 / -0.0 | 0.020 |  | nan |
| TIC258389327.01 | B | 26.5457 | 172.6 | 0.8 | timing+astrometry+rv | -9.4 | -0.0 / -10.3 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC28051929.01 | B | 13.6356 | 160.7 | 0.8 | astrometry+rv | -9.2 | – / -8.5 / -0.6 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC199688472.01 | B | 1.4412 | 1397.6 | 0.3 | timing+rv | -9.2 | 0.0 / – / -10.4 | 0.020 | alias_ambiguous | 1466.3 |
| TIC459809633.01 | B | 0.5095 | 6.7 | 0.6 | timing+astrometry | -9.0 | -0.0 / -8.0 / – | 0.020 | alias_ambiguous | nan |
| TIC268766053.01 | B | 6.6197 | 1436.3 | 0.7 | timing+astrometry+rv | -8.7 | -0.0 / -10.3 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC365070128.01 | B | 7.2515 | 41.6 | 0.7 | astrometry+rv | -8.6 | – / -9.8 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC312102715.01 | B | 0.9937 | 767.4 | 0.8 | timing+astrometry | -8.6 | 0.0 / -9.7 / – | 0.020 | e_grid_edge;alias_ambiguous | 765.5 |
| TIC24935204.01 | B | 13.4448 | 2101.8 | 0.8 | astrometry+rv | -8.6 | – / -9.4 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline | nan |
| TIC311183180.01 | B | 13.2498 | 147.0 | 0.4 | astrometry+rv | -8.5 | – / -7.2 / -1.2 | 0.020 | alias_ambiguous | nan |
| TIC1003831.01 | B | 1.6511 | 23.8 | 0.7 | astrometry+rv | -8.5 | – / -8.9 / -0.0 | 0.020 |  | nan |
| TIC122446076.01 | B | 1.5195 | 100.6 | 0.8 | timing+astrometry+rv | -8.5 | 0.0 / -10.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC394881270.01 | B | 4.8304 | 805.8 | 0.8 | timing+astrometry | -8.5 | -0.8 / -6.8 / – | 0.020 | e_grid_edge | nan |
| TIC453012065.01 | B | 13.4476 | 1142.7 | 0.6 | astrometry+rv | -8.4 | – / -7.6 / -0.7 | 0.020 | alias_ambiguous | nan |
| TIC162035117.01 | B | 13.1500 | 199.6 | 0.8 | astrometry+rv | -8.3 | – / -8.8 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC120896927.01 | B | 4.7580 | 58.7 | 0.8 | timing+astrometry+rv | -8.2 | -0.0 / -8.3 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC11286209.01 | B | 1.1909 | 9.9 | 0.8 | timing+astrometry+rv | -8.1 | -0.0 / -6.2 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC88118399.01 | B | 0.2478 | 58.5 | 0.3 | timing+astrometry+rv | -8.0 | -0.7 / -0.0 / -4.2 | 0.020 | alias_ambiguous | 8.3 |
| TIC307433122.01 | B | 27.8514 | 238.4 | 0.6 | timing+astrometry+rv | -8.0 | -0.0 / -9.4 / -0.0 | 0.020 |  | nan |
| TIC174757717.01 | B | 8.6399 | 455.7 | 0.8 | astrometry+rv | -7.9 | – / -8.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC231860752.01 | B | 1.9596 | 23.8 | 0.3 | timing+astrometry+rv | -7.8 | -0.0 / -6.8 / -0.1 | 0.020 | alias_ambiguous | nan |
| TIC458479571.01 | B | 36.6020 | 224.1 | 0.8 | timing+astrometry+rv | -7.7 | -0.0 / -9.4 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC307084982.01 | B | 19.2687 | 741.5 | 0.8 | timing+astrometry+rv | -7.7 | 0.0 / -9.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC137136194.01 | B | 3.1307 | 367.4 | 0.2 | timing+rv | -7.7 | 0.0 / – / -8.9 | 0.039 | alias_ambiguous | nan |
| TIC64366964.01 | B | 4.4594 | 1660.4 | 0.5 | timing+astrometry+rv | -7.6 | 0.0 / -8.3 / -0.0 | 0.020 |  | 1602.7 |
| TIC229864787.01 | B | 0.6510 | 4.7 | 0.3 | timing+astrometry+rv | -7.5 | 0.0 / -6.9 / 0.0 | 0.039 | alias_ambiguous | 6.5 |
| TIC342010156.01 | B | 7.9603 | 81.2 | 0.8 | astrometry+rv | -7.4 | – / -8.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC322650462.01 | B | 0.9792 | 46.3 | 0.1 | astrometry+rv | -7.4 | – / 0.0 / -8.5 | 0.020 |  | nan |
| TIC303427297.01 | B | 4.2967 | 68.7 | 0.8 | timing+rv | -7.2 | 0.0 / – / -8.4 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC165976940.01 | B | 5.9390 | 42.5 | 0.8 | astrometry+rv | -7.2 | – / -5.8 / -0.8 | 0.020 | e_grid_edge | nan |
| TIC407824089.01 | B | 17.9449 | 196.9 | 0.8 | timing+astrometry+rv | -6.9 | -0.0 / -6.3 / -0.3 | 0.020 | e_grid_edge | nan |
| TIC176874060.01 | B | 8.7299 | 52.9 | 0.4 | timing+astrometry+rv | -6.8 | -1.2 / -0.8 / -3.6 | 0.020 | alias_ambiguous | nan |
| TIC283390331.01 | B | 1.7801 | 20.0 | 0.8 | timing+astrometry+rv | -6.8 | -0.0 / -7.1 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC266845051.01 | B | 1.4697 | 9.9 | 0.8 | timing+astrometry+rv | -6.8 | -0.2 / -6.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 1905.4 |
| TIC255806138.01 | B | 23.8271 | 129.3 | 0.8 | astrometry+rv | -6.8 | – / -7.6 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC350141132.01 | B | 4.6089 | 32.1 | 0.7 | astrometry+rv | -6.6 | – / -0.7 / -5.6 | 0.039 | alias_ambiguous | nan |
| TIC27112021.01 | B | 0.4080 | 3000.0 | 0.7 | timing+rv | -6.5 | 0.0 / – / -7.8 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC173077938.01 | B | 0.6485 | 11.6 | 0.8 | timing+astrometry+rv | -6.3 | -0.0 / -3.3 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | 10.6 |
| TIC248074315.01 | B | 15.7232 | 163.7 | 0.8 | astrometry+rv | -6.2 | – / -6.3 / -0.1 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC257691369.01 | B | 85.8516 | 1833.1 | 0.4 | astrometry+rv | -6.0 | – / -6.0 / -0.5 | 0.020 | gaia_acceleration | nan |
| TIC138333980.01 | B | 17.8883 | 330.0 | 0.8 | astrometry+rv | -6.0 | – / -6.2 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC382067804.01 | B | 26.1313 | 933.5 | 0.7 | timing+astrometry+rv | -6.0 | -0.0 / -5.2 / -0.7 | 0.020 | alias_ambiguous | nan |
| TIC193994472.01 | B | 6.3517 | 100.8 | 0.8 | timing+astrometry+rv | -5.9 | -0.9 / -4.9 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC4247738.01 | B | 1.3023 | 1948.7 | 0.8 | timing+astrometry | -5.9 | -0.0 / -5.2 / – | 0.020 | e_grid_edge;beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | nan |
| TIC13062697.01 | B | 4.8427 | 24.8 | 0.2 | astrometry+rv | -5.9 | – / -0.1 / -5.8 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC1129452.01 | B | 0.7140 | 57.5 | 0.8 | timing+astrometry+rv | -5.8 | -0.0 / -0.0 / -4.6 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC101547609.01 | B | 21.4543 | 109.4 | 0.8 | astrometry+rv | -5.7 | – / -6.2 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC25354620.01 | B | 5.0234 | 56.5 | 0.4 | astrometry+rv | -5.6 | – / -0.0 / -6.8 | 0.020 | alias_ambiguous | nan |
| TIC407661994.01 | B | 25.1116 | 392.3 | 0.4 | timing+astrometry+rv | -5.6 | -0.0 / -0.0 / -6.7 | 0.039 |  | nan |
| TIC120893542.01 | B | 11.2580 | 334.3 | 0.8 | timing+astrometry+rv | -5.5 | 0.0 / -5.7 / -0.2 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC272532173.01 | B | 3.2740 | 2170.1 | 0.6 | timing+astrometry+rv | -5.5 | 0.0 / -5.1 / -0.3 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC319558164.01 | B | 8.9799 | 103.0 | 0.7 | timing+astrometry+rv | -5.4 | -0.0 / -4.9 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC89045042.01 | B | 12.6428 | 1293.7 | 0.8 | timing+astrometry+rv | -5.4 | -0.4 / -4.5 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC396059992.01 | B | 9.1022 | 71.9 | 0.8 | astrometry+rv | -5.4 | – / -5.8 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC425206121.01 | B | 4.6117 | 111.7 | 0.8 | astrometry+rv | -5.3 | – / -4.8 / -0.1 | 0.039 | e_grid_edge;alias_ambiguous | 359.0 |
| TIC97833468.01 | B | 2.2836 | 12.6 | 0.4 | timing+astrometry+rv | -5.2 | 0.0 / -0.0 / -6.4 | 0.020 | alias_ambiguous | nan |
| TIC356641568.01 | B | 11.4955 | 1528.1 | 0.7 | astrometry+rv | -5.0 | – / -0.1 / -5.3 | 0.020 | alias_ambiguous | nan |
| TIC391550834.01 | B | 3.6017 | 19.1 | 0.2 | astrometry+rv | -5.0 | – / -4.0 / -0.3 | 0.020 | alias_ambiguous | nan |
| TIC57297550.01 | B | 0.3822 | 16.7 | 0.5 | timing+astrometry+rv | -4.9 | -0.2 / -1.6 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | 281.3 |
| TIC279537689.01 | B | 11.5709 | 229.3 | 0.8 | astrometry+rv | -4.9 | – / -4.4 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC271773721.01 | B | 21.5705 | 235.6 | 0.8 | astrometry+rv | -4.8 | – / -4.9 / -0.1 | 0.020 | e_grid_edge | nan |
| TIC138857475.01 | B | 12.9378 | 70.4 | 0.8 | astrometry+rv | -4.7 | – / -5.4 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC422920321.01 | B | 30.8483 | 269.3 | 0.8 | astrometry+rv | -4.7 | – / -4.1 / -0.7 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC281948821.01 | B | 0.1121 | 1.4 | 0.2 | timing+astrometry | -4.7 | 0.0 / -5.5 / – | 0.020 |  | nan |
| TIC233282561.01 | B | 1.6028 | 17.4 | 0.8 | timing+astrometry+rv | -4.6 | -1.1 / 0.0 / -3.2 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC443055162.01 | B | 8.1676 | 60.6 | 0.8 | astrometry+rv | -4.6 | – / -5.4 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC317839169.01 | B | 4.6689 | 72.2 | 0.4 | timing+astrometry+rv | -4.5 | -0.1 / -1.5 / -1.3 | 0.039 | alias_ambiguous | nan |
| TIC461662295.01 | B | 20.5446 | 116.7 | 0.5 | astrometry+rv | -4.5 | – / -3.3 / -1.1 | 0.020 |  | nan |
| TIC19271382.01 | B | 2.5883 | 34.8 | 0.8 | timing+astrometry+rv | -4.5 | -0.0 / -5.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC288507910.01 | B | 16.6955 | 1817.3 | 0.4 | timing+astrometry+rv | -4.5 | 0.0 / -4.9 / -0.1 | 0.039 | gaia_acceleration;alias_ambiguous | nan |
| TIC103573024.01 | B | 21.5566 | 2290.6 | 0.8 | astrometry+rv | -4.4 | – / -4.6 / -0.0 | 0.020 | longer_than_data;e_grid_edge;beyond_gaia_baseline | nan |
| TIC379783522.01 | B | 2.4501 | 33.0 | 0.7 | timing+rv | -4.4 | 0.0 / – / -5.6 | 0.020 | alias_ambiguous | nan |
| TIC420962954.01 | B | 0.9970 | 143.8 | 0.2 | timing+astrometry+rv | -4.3 | -0.0 / 0.0 / -5.4 | 0.039 | alias_ambiguous | nan |
| TIC343667351.01 | B | 1.5422 | 14.3 | 0.8 | timing+astrometry+rv | -4.3 | 0.0 / -2.6 / -1.2 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC92594505.01 | B | 22.8700 | 689.4 | 0.8 | astrometry+rv | -4.2 | – / -1.2 / -3.1 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC165470014.01 | B | 18.9510 | 390.1 | 0.8 | astrometry+rv | -3.9 | – / -4.3 / -0.0 | 0.039 | e_grid_edge | nan |
| TIC343127696.01 | B | 4.6723 | 24.9 | 0.8 | timing+astrometry | -3.9 | 0.0 / -4.7 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC362043085.01 | B | 6.8616 | 55.8 | 0.7 | astrometry+rv | -3.8 | – / -3.8 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC302668828.01 | B | 5.5076 | 191.9 | 0.8 | timing+astrometry+rv | -3.8 | -0.0 / -4.4 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC286169068.01 | B | 0.4146 | 295.1 | 0.4 | timing+astrometry+rv | -3.8 | -0.7 / 0.0 / -2.4 | 0.020 | alias_ambiguous | nan |
| TIC56912737.01 | B | 20.6830 | 151.8 | 0.8 | astrometry+rv | -3.7 | – / -4.6 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC296780789.01 | B | 13.5773 | 83.6 | 0.8 | astrometry+rv | -3.7 | – / -4.6 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC441422527.01 | B | 2.9363 | 16.8 | 0.7 | astrometry+rv | -3.7 | – / -1.7 / -1.1 | 0.020 | alias_ambiguous | nan |
| TIC117978580.01 | B | 0.5273 | 6.1 | 0.6 | timing+astrometry+rv | -3.7 | -0.8 / 0.0 / -1.4 | 0.020 | alias_ambiguous | nan |
| TIC13068361.01 | B | 0.3074 | 9.6 | 0.8 | astrometry+rv | -3.6 | – / -4.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC347448707.01 | B | 2.1996 | 16.1 | 0.2 | timing+astrometry+rv | -3.6 | 0.0 / 0.0 / -6.2 | 0.039 | alias_ambiguous | nan |
| TIC157018051.01 | B | 15.0821 | 114.0 | 0.8 | astrometry+rv | -3.5 | – / -3.3 / -0.1 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC252791409.01 | B | 17.9412 | 509.1 | 0.7 | astrometry+rv | -3.4 | – / -0.3 / -3.3 | 0.020 |  | nan |
| TIC146344020.01 | B | 2.4918 | 16.2 | 0.8 | timing+astrometry+rv | -3.2 | -0.2 / 0.0 / -2.9 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC401926767.01 | B | 13.6019 | 69.7 | 0.8 | astrometry+rv | -3.2 | – / -2.6 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC35349987.01 | B | 42.9560 | 1596.4 | 0.8 | astrometry+rv | -3.2 | – / -4.0 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC186942457.01 | B | 12.7864 | 99.6 | 0.8 | astrometry+rv | -3.1 | – / -2.6 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC53059882.01 | B | 8.9582 | 63.6 | 0.8 | timing+rv | -3.1 | -0.0 / – / -3.8 | 0.020 | e_grid_edge | nan |
| TIC52924466.01 | B | 37.2683 | 192.9 | 0.8 | astrometry+rv | -3.1 | – / -3.6 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC157774304.01 | B | 11.7851 | 238.2 | 0.4 | astrometry+rv | -3.1 | – / -0.0 / -3.4 | 0.020 | alias_ambiguous | nan |
| TIC252914221.01 | B | 19.5472 | 3000.0 | 0.5 | astrometry+rv | -3.1 | – / -1.2 / -1.7 | 0.020 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC434106760.01 | T | 0.2806 | 1870.0 | 0.3 | timing+astrometry+rv | -19628.2 | -19637.9 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC374828411.01 | T | 0.2829 | 340.0 | 0.7 | timing+astrometry+rv | -13714.1 | -13723.4 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC52368472.01 | T | 0.3260 | 347.8 | 0.4 | timing+astrometry+rv | -6115.1 | -6126.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC389728831.01 | T | 0.2609 | 309.7 | 0.4 | timing+astrometry+rv | -5610.9 | -5619.8 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC419994778.01 | T | 0.4307 | 373.5 | 0.8 | timing+astrometry+rv | -4486.3 | -4496.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | 5.9 |
| TIC401626459.01 | T | 1.5120 | 487.1 | 0.5 | timing+astrometry+rv | -3104.1 | -3112.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC299156852.01 | T | 0.7451 | 1225.9 | 0.5 | timing+astrometry+rv | -2423.2 | -2432.2 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC67686556.01 | T | 0.3216 | 123.2 | 0.8 | timing+astrometry+rv | -2247.7 | -2255.0 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC124604724.01 | T | 0.1169 | 367.3 | 0.8 | timing+astrometry | -2111.5 | -2118.0 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC279481568.01 | T | 0.3165 | 1291.0 | 0.6 | timing+astrometry+rv | -2038.1 | -2047.4 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC167722431.01 | T | 0.5412 | 1778.7 | 0.3 | timing+astrometry+rv | -1987.6 | -1997.2 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC16617827.01 | T | 0.2906 | 315.4 | 0.8 | timing+astrometry+rv | -1955.7 | -1963.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC193538686.01 | T | 0.4050 | 158.6 | 0.4 | timing+astrometry+rv | -1953.5 | -1961.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC260162199.01 | T | 0.2681 | 430.2 | 0.3 | timing+rv | -1795.7 | -1798.4 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC137687487.01 | T | 0.5135 | 506.8 | 0.6 | timing+astrometry+rv | -1769.6 | -1777.3 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC323442776.01 | T | 1.1494 | 567.7 | 0.2 | timing+rv | -1640.5 | -1643.6 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC175458611.01 | T | 0.3360 | 708.4 | 0.2 | timing+astrometry+rv | -1572.8 | -1581.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC356896561.01 | T | 2.2534 | 476.1 | 0.3 | timing+rv | -1359.3 | -1362.6 / – / 0.0 | 0.020 |  | nan |
| TIC198408416.01 | T | 0.3647 | 1143.5 | 0.8 | timing+astrometry+rv | -1291.0 | -1299.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC303833577.01 | T | 0.2785 | 722.7 | 0.4 | timing+astrometry+rv | -1134.4 | -1141.2 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC367681735.01 | T | 0.2568 | 492.4 | 0.3 | timing+astrometry+rv | -1114.2 | -1123.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC158565141.01 | T | 0.2752 | 640.8 | 0.1 | timing+astrometry+rv | -1085.8 | -1093.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC436592342.01 | T | 4.4220 | 1791.4 | 0.7 | timing+rv | -1027.9 | -1030.3 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC198388252.01 | T | 0.3952 | 574.6 | 0.8 | timing+astrometry+rv | -1027.7 | -1035.4 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC77209028.01 | T | 1.1385 | 201.3 | 0.6 | timing+rv | -967.8 | -970.9 / – / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC409469477.01 | T | 0.6805 | 3.5 | 0.8 | timing+astrometry+rv | -897.0 | -903.1 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC436660156.01 | T | 0.4150 | 2303.8 | 0.8 | timing+astrometry+rv | -891.7 | -899.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC404854539.01 | T | 0.3622 | 1873.0 | 0.4 | timing+rv | -891.5 | -894.7 / – / 0.0 | 0.020 |  | nan |
| TIC388179896.01 | T | 0.3098 | 309.8 | 0.8 | timing+astrometry+rv | -672.6 | -680.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC73455146.01 | T | 0.6694 | 180.6 | 0.3 | timing+astrometry+rv | -669.5 | -677.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC289969374.01 | T | 0.2559 | 1012.5 | 0.6 | timing+astrometry+rv | -661.3 | -669.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC256298934.01 | T | 0.5225 | 1218.4 | 0.6 | timing+astrometry+rv | -627.9 | -636.4 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC141606986.01 | T | 0.3438 | 615.1 | 0.8 | timing+astrometry+rv | -620.2 | -628.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC224605072.01 | T | 0.6649 | 1137.3 | 0.5 | timing+astrometry+rv | -612.3 | -619.8 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC237915523.01 | T | 0.3323 | 2310.3 | 0.7 | timing+astrometry+rv | -606.1 | -613.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC441734144.01 | T | 0.3254 | 1137.9 | 0.8 | timing+astrometry+rv | -587.6 | -594.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC124205037.01 | T | 0.3327 | 244.3 | 0.8 | timing+astrometry+rv | -583.7 | -591.0 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC158389967.01 | T | 0.3927 | 390.8 | 0.1 | timing+astrometry+rv | -561.5 | -566.6 / -0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC441764197.01 | T | 0.2729 | 347.3 | 0.7 | timing+astrometry | -554.3 | -559.7 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC219244444.01 | T | 0.3037 | 1636.6 | 0.8 | timing+astrometry | -541.2 | -545.3 / 0.0 / – | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC393978805.01 | T | 0.4218 | 122.1 | 0.2 | timing+rv | -540.3 | -543.2 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC166660531.01 | T | 0.3432 | 96.5 | 0.2 | timing+astrometry+rv | -539.8 | -548.2 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC230478637.01 | T | 0.6677 | 582.6 | 0.8 | timing+astrometry+rv | -521.5 | -529.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC198313291.01 | T | 0.3067 | 556.8 | 0.6 | timing+astrometry+rv | -511.7 | -517.7 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC140757590.01 | T | 0.4184 | 588.3 | 0.1 | timing+astrometry+rv | -508.2 | -516.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC159510983.01 | T | 0.3243 | 350.4 | 0.5 | timing+astrometry+rv | -506.4 | -513.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC417118871.01 | T | 0.2822 | 1184.5 | 0.3 | timing+astrometry+rv | -483.0 | -489.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC179244391.01 | T | 0.2855 | 303.6 | 0.7 | timing+astrometry+rv | -465.2 | -471.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC165458777.01 | T | 0.2927 | 600.2 | 0.5 | timing+astrometry+rv | -458.0 | -465.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC146879345.01 | T | 3.0135 | 71.3 | 0.2 | timing+rv | -451.7 | -451.2 / – / -1.1 | 0.020 | alias_ambiguous | nan |
| TIC382266319.01 | T | 0.3443 | 2007.9 | 0.7 | timing+astrometry+rv | -416.7 | -424.4 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC164782264.01 | T | 0.4440 | 1128.4 | 0.8 | timing+astrometry+rv | -403.3 | -410.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC280033934.01 | T | 0.2788 | 586.3 | 0.6 | timing+astrometry+rv | -392.8 | -400.9 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC167338355.01 | T | 0.2884 | 1387.0 | 0.8 | timing+rv | -386.0 | -388.0 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC310169616.01 | T | 0.4117 | 138.6 | 0.2 | timing+astrometry+rv | -385.8 | -392.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC272841995.01 | T | 0.4453 | 1399.3 | 0.5 | timing+rv | -385.5 | -386.3 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC294396726.01 | T | 0.8995 | 1498.7 | 0.3 | timing+astrometry+rv | -381.9 | -385.6 / -0.1 / 0.0 | 0.020 |  | nan |
| TIC243352809.01 | T | 0.5125 | 2093.5 | 0.1 | timing+astrometry+rv | -380.5 | -388.0 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC167890109.01 | T | 0.3770 | 527.4 | 0.2 | timing+astrometry+rv | -362.7 | -369.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC231810776.01 | T | 0.2327 | 1410.2 | 0.2 | timing+astrometry+rv | -357.7 | -364.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC269697721.01 | T | 0.1372 | 6.9 | 0.1 | timing+astrometry+rv | -352.5 | -359.0 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC159854359.01 | T | 0.3267 | 670.0 | 0.6 | timing+astrometry+rv | -351.3 | -358.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC318185328.01 | T | 0.3683 | 848.1 | 0.8 | timing+rv | -341.1 | -343.6 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC329246824.01 | T | 0.5877 | 2260.0 | 0.1 | timing+astrometry+rv | -339.3 | -345.2 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC425864141.01 | T | 0.2184 | 589.6 | 0.7 | timing+astrometry | -328.5 | -333.4 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC138543573.01 | T | 1.1647 | 840.2 | 0.5 | timing+astrometry+rv | -327.7 | -333.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC284925600.01 | T | 1.2457 | 7.5 | 0.1 | timing+astrometry+rv | -323.7 | -330.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC386437695.01 | T | 3.5753 | 1204.8 | 0.8 | timing+astrometry+rv | -307.1 | -312.5 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC207085748.01 | T | 0.3624 | 360.4 | 0.6 | timing+astrometry+rv | -300.8 | -303.9 / -0.1 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC453784977.01 | T | 0.4097 | 241.2 | 0.5 | timing+astrometry+rv | -297.5 | -303.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC51955546.01 | T | 1.8160 | 420.7 | 0.5 | timing+rv | -294.6 | -297.3 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC161262226.01 | T | 0.3073 | 239.7 | 0.6 | timing+rv | -283.9 | -285.7 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC140661916.01 | T | 0.5220 | 1630.8 | 0.8 | timing+astrometry+rv | -283.2 | -289.8 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC192087959.01 | T | 2.4809 | 149.2 | 0.6 | timing+astrometry+rv | -274.0 | -279.6 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC277104322.01 | T | 0.2822 | 1644.3 | 0.4 | timing+astrometry+rv | -271.6 | -278.1 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC233904049.01 | T | 0.3113 | 1325.7 | 0.7 | timing+astrometry+rv | -264.2 | -267.8 / -0.0 / 0.0 | 0.020 |  | nan |
| TIC293081694.01 | T | 1.2561 | 352.5 | 0.7 | timing+astrometry+rv | -259.9 | -262.0 / 0.0 / -0.8 | 0.020 | alias_ambiguous | nan |
| TIC394006752.01 | T | 0.4549 | 574.0 | 0.8 | timing+astrometry+rv | -248.6 | -255.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC389916225.01 | T | 0.5509 | 1500.8 | 0.7 | timing+astrometry+rv | -248.1 | -253.2 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC193553960.01 | T | 0.4141 | 71.3 | 0.5 | timing+astrometry+rv | -247.4 | -254.0 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC224607716.01 | T | 0.5108 | 7.4 | 0.1 | timing+astrometry+rv | -247.2 | -250.6 / 0.0 / -0.0 | 0.020 |  | 73.6 |
| TIC312160410.01 | T | 0.3023 | 156.7 | 0.2 | timing+astrometry+rv | -245.2 | -250.8 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC229676244.01 | T | 0.1060 | 1.0 | 0.1 | timing+astrometry+rv | -241.7 | -248.9 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC387513384.01 | T | 0.2975 | 390.7 | 0.4 | timing+astrometry+rv | -228.7 | -235.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC43398254.01 | T | 0.3017 | 67.3 | 0.6 | timing+astrometry+rv | -227.4 | -232.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC219780464.01 | T | 2.0009 | 1246.2 | 0.4 | timing+rv | -220.6 | -223.2 / – / 0.0 | 0.020 |  | nan |
| TIC261105201.01 | T | 0.9556 | 2507.5 | 0.1 | timing+astrometry+rv | -218.5 | -225.2 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC419635446.01 | T | 0.3908 | 137.7 | 0.8 | timing+astrometry+rv | -211.5 | -216.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC468293391.01 | T | 0.3174 | 74.7 | 0.7 | timing+astrometry+rv | -204.1 | -210.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC390021728.01 | T | 0.3020 | 156.4 | 0.8 | timing+astrometry+rv | -196.6 | -201.8 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC286338346.01 | T | 0.3733 | 28.8 | 0.4 | timing+astrometry+rv | -192.2 | -196.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC396953669.01 | T | 0.3328 | 2.5 | 0.8 | timing+astrometry+rv | -192.0 | -195.3 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC219967673.01 | T | 0.8586 | 1005.8 | 0.4 | timing+astrometry+rv | -190.8 | -196.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC193770329.01 | T | 0.3163 | 341.2 | 0.8 | timing+astrometry+rv | -190.8 | -197.7 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC158218818.01 | T | 0.4239 | 946.5 | 0.8 | timing+astrometry+rv | -190.0 | -196.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC281498280.01 | T | 0.7506 | 360.3 | 0.8 | timing+astrometry+rv | -186.5 | -191.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC243319567.01 | T | 0.4393 | 1157.4 | 0.8 | timing+astrometry+rv | -182.7 | -186.9 / 0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC165184400.01 | T | 0.6650 | 240.4 | 0.3 | timing+astrometry+rv | -179.3 | -186.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC355635441.01 | T | 0.3926 | 251.0 | 0.8 | timing+rv | -176.8 | -178.2 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC231809798.01 | T | 0.9057 | 1410.3 | 0.8 | timing+astrometry+rv | -174.9 | -180.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC66080183.01 | T | 0.4012 | 77.6 | 0.2 | timing+astrometry+rv | -174.1 | -177.0 / -0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC387463207.01 | T | 0.3799 | 62.0 | 0.8 | timing+astrometry+rv | -169.3 | -174.7 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC142587827.01 | T | 0.4394 | 1060.9 | 0.3 | timing+astrometry | -164.8 | -168.9 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC294273900.01 | T | 0.4723 | 586.0 | 0.8 | timing+astrometry+rv | -163.6 | -169.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC30382918.01 | T | 0.5720 | 634.2 | 0.8 | timing+astrometry+rv | -163.4 | -167.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC468343249.01 | T | 0.3716 | 565.7 | 0.8 | timing+rv | -160.3 | -162.6 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC263078276.01 | T | 0.2840 | 226.0 | 0.6 | timing+astrometry+rv | -159.6 | -164.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC167694820.01 | T | 0.5222 | 205.8 | 0.7 | timing+astrometry+rv | -151.0 | -156.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC202490797.01 | T | 3.3926 | 595.1 | 0.6 | timing+astrometry+rv | -150.8 | -153.3 / -0.2 / -0.0 | 0.020 | alias_ambiguous | 3283.1 |
| TIC137975907.01 | T | 1.7033 | 499.5 | 0.8 | timing+astrometry+rv | -138.8 | -142.2 / 0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC232634196.01 | T | 1.2511 | 570.7 | 0.4 | timing+astrometry+rv | -138.7 | -144.9 / 0.0 / 0.0 | 0.039 |  | nan |
| TIC359677968.01 | T | 0.6175 | 1274.9 | 0.6 | timing+astrometry+rv | -138.4 | -144.0 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC180724703.01 | T | 1.1226 | 2349.1 | 0.8 | timing+astrometry+rv | -135.8 | -137.5 / -1.1 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC40534599.01 | T | 0.3568 | 626.9 | 0.2 | timing+rv | -134.2 | -136.6 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC159983399.01 | T | 0.4190 | 112.9 | 0.6 | timing+astrometry+rv | -131.2 | -136.3 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC158673914.01 | T | 0.3734 | 101.4 | 0.5 | timing+astrometry+rv | -130.8 | -134.9 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC67707714.01 | T | 0.3171 | 125.1 | 0.7 | timing+astrometry+rv | -129.6 | -131.3 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC345451479.01 | T | 0.4430 | 88.5 | 0.3 | timing+astrometry+rv | -128.8 | -131.9 / 0.0 / -0.2 | 0.020 | alias_ambiguous | nan |
| TIC452406965.01 | T | 0.2555 | 413.0 | 0.5 | timing+astrometry | -128.0 | -131.8 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC388129029.01 | T | 0.2973 | 564.1 | 0.8 | timing+astrometry+rv | -128.0 | -133.7 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC418532689.01 | T | 0.3804 | 790.6 | 0.8 | timing+astrometry | -127.0 | -128.2 / -0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC243352373.01 | T | 0.3343 | 371.2 | 0.8 | timing+astrometry+rv | -126.7 | -131.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC382512330.01 | T | 0.8911 | 590.6 | 0.8 | timing+astrometry+rv | -126.1 | -129.1 / -0.1 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC116484192.01 | T | 0.2765 | 333.9 | 0.5 | timing+astrometry+rv | -123.5 | -128.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC157175641.01 | T | 0.3702 | 271.2 | 0.7 | timing+astrometry+rv | -123.0 | -128.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC308451526.01 | T | 0.7897 | 2294.9 | 0.8 | timing+astrometry+rv | -122.5 | -127.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC396486931.01 | T | 1.0238 | 579.6 | 0.5 | timing+rv | -121.0 | -120.2 / – / -0.5 | 0.020 | alias_ambiguous | nan |
| TIC274676647.01 | T | 0.3543 | 61.9 | 0.5 | timing+astrometry+rv | -119.7 | -125.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC239290086.01 | T | 0.3682 | 68.9 | 0.2 | timing+astrometry+rv | -119.4 | -123.3 / -0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC445181450.01 | T | 5.9625 | 551.2 | 0.8 | timing+astrometry+rv | -116.8 | -120.2 / -0.0 / -0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC241578867.01 | T | 0.3441 | 42.7 | 0.2 | timing+astrometry+rv | -116.3 | -118.6 / 0.0 / -0.4 | 0.020 | alias_ambiguous | nan |
| TIC272622914.01 | T | 1.3157 | 424.8 | 0.8 | timing+astrometry+rv | -115.7 | -118.7 / -0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC188594653.01 | T | 0.3741 | 110.5 | 0.7 | timing+astrometry+rv | -115.6 | -120.7 / 0.0 / 0.0 | 0.039 | gaia_acceleration;alias_ambiguous | nan |
| TIC160492551.01 | T | 0.6075 | 162.0 | 0.8 | timing+astrometry+rv | -113.9 | -118.2 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC394596952.01 | T | 0.2838 | 143.7 | 0.6 | timing+astrometry+rv | -113.5 | -119.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC263968694.01 | T | 1.5324 | 483.6 | 0.8 | timing+astrometry+rv | -110.0 | -116.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC18534775.01 | T | 0.3359 | 196.1 | 0.3 | timing+rv | -109.6 | -110.8 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC116520408.01 | T | 0.2909 | 104.8 | 0.8 | timing+astrometry+rv | -108.7 | -110.3 / -0.5 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC219739347.01 | T | 0.7735 | 806.6 | 0.2 | timing+astrometry+rv | -108.6 | -114.6 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC157448336.01 | T | 0.3371 | 854.5 | 0.6 | timing+astrometry+rv | -108.1 | -109.5 / 0.0 / -0.6 | 0.020 | alias_ambiguous | nan |
| TIC271799672.01 | T | 0.3283 | 1074.1 | 0.8 | timing+astrometry+rv | -107.1 | -111.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC353565609.01 | T | 0.3804 | 160.9 | 0.8 | timing+astrometry+rv | -107.0 | -113.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC47309500.01 | T | 0.3868 | 617.5 | 0.8 | timing+astrometry+rv | -106.3 | -111.1 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC243643549.01 | T | 1.7923 | 240.2 | 0.4 | timing+astrometry+rv | -105.0 | -110.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC139452314.01 | T | 0.3468 | 182.6 | 0.5 | timing+astrometry+rv | -99.1 | -101.0 / -0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC40102236.01 | T | 0.3817 | 15.1 | 0.1 | timing+astrometry+rv | -98.6 | -104.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC144194304.01 | T | 0.4835 | 447.7 | 0.8 | timing+astrometry+rv | -97.9 | -103.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC261677352.01 | T | 1.1461 | 83.4 | 0.8 | timing+astrometry | -96.0 | -100.3 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC18269802.01 | T | 0.3432 | 230.8 | 0.7 | timing+astrometry+rv | -92.6 | -94.5 / -0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC371108287.01 | T | 0.8687 | 1900.6 | 0.8 | timing+astrometry+rv | -91.8 | -97.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC193728983.01 | T | 0.4550 | 93.6 | 0.7 | timing+astrometry+rv | -91.1 | -96.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC420137341.01 | T | 0.3758 | 405.8 | 0.8 | timing+rv | -84.9 | -87.0 / – / 0.0 | 0.020 | e_grid_edge | nan |
| TIC142105466.01 | T | 0.4332 | 3000.0 | 0.1 | timing+astrometry+rv | -84.4 | -89.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC139468902.01 | T | 0.4547 | 354.3 | 0.7 | timing+astrometry+rv | -83.3 | -87.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC117549840.01 | T | 0.6660 | 1538.0 | 0.3 | timing+astrometry+rv | -82.6 | -87.3 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC274039489.01 | T | 0.3053 | 3.5 | 0.8 | timing+astrometry | -81.3 | -83.5 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC137152301.01 | T | 0.4920 | 678.2 | 0.8 | timing+astrometry+rv | -80.5 | -84.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC380127556.01 | T | 0.4511 | 594.5 | 0.2 | timing+astrometry+rv | -79.3 | -82.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC434097226.01 | T | 0.4455 | 283.9 | 0.8 | timing+astrometry+rv | -79.2 | -84.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC155657581.01 | T | 0.3681 | 727.6 | 0.8 | timing+astrometry+rv | -78.8 | -82.5 / 0.0 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC364325969.01 | T | 0.4199 | 52.7 | 0.1 | timing+astrometry+rv | -76.9 | -81.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC371066950.01 | T | 0.6313 | 86.0 | 0.3 | timing+astrometry+rv | -76.0 | -81.2 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC182894226.01 | T | 0.4087 | 100.5 | 0.3 | timing+rv | -74.9 | -75.2 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC120826084.01 | T | 3.3046 | 243.7 | 0.0 | timing+astrometry+rv | -74.2 | -79.5 / 0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC121213501.01 | T | 0.4738 | 1272.8 | 0.8 | timing+astrometry+rv | -73.6 | -78.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC345835653.01 | T | 0.9242 | 134.5 | 0.8 | timing+astrometry | -73.1 | -76.0 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC229461186.01 | T | 0.4027 | 1562.2 | 0.8 | timing+astrometry+rv | -69.2 | -74.2 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC142409400.01 | T | 1.3869 | 1832.8 | 0.8 | timing+astrometry+rv | -68.3 | -72.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC143234741.01 | T | 1.9180 | 3000.0 | 0.8 | timing+astrometry+rv | -67.9 | -72.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC288391801.01 | T | 0.3906 | 421.2 | 0.8 | timing+astrometry+rv | -67.7 | -72.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC352954787.01 | T | 0.7386 | 320.9 | 0.8 | timing+astrometry+rv | -67.4 | -72.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC402065927.01 | T | 0.6315 | 559.3 | 0.6 | timing+astrometry+rv | -66.2 | -71.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC340782794.01 | T | 0.3799 | 1378.7 | 0.2 | timing+astrometry+rv | -65.3 | -69.8 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC117515123.01 | T | 0.2595 | 118.1 | 0.8 | timing+rv | -65.2 | -67.2 / – / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC353939279.01 | T | 4.5267 | 655.8 | 0.6 | timing+astrometry+rv | -60.3 | -65.1 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC275575030.01 | T | 1.0459 | 1160.6 | 0.8 | timing+astrometry+rv | -60.3 | -61.9 / 0.0 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC121463130.01 | T | 0.5085 | 230.5 | 0.3 | timing+rv | -59.9 | -61.6 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC399788405.01 | T | 0.4304 | 238.5 | 0.5 | timing+astrometry+rv | -59.3 | -63.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC219435542.01 | T | 7.1990 | 523.7 | 0.8 | timing+astrometry+rv | -57.1 | -61.0 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC271999940.01 | T | 0.5642 | 683.9 | 0.8 | timing+astrometry+rv | -56.3 | -59.2 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC142013583.01 | T | 0.3220 | 1961.0 | 0.7 | timing+astrometry+rv | -54.8 | -59.6 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC99746674.01 | T | 0.2717 | 6.5 | 0.8 | timing+astrometry+rv | -54.6 | -57.3 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC405687343.01 | T | 0.5331 | 524.9 | 0.8 | timing+astrometry+rv | -54.5 | -58.0 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC256516208.01 | T | 3.5725 | 2189.1 | 0.1 | timing+astrometry+rv | -53.7 | -57.9 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline | nan |
| TIC260541250.01 | T | 0.3359 | 721.0 | 0.8 | timing+astrometry+rv | -52.9 | -57.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC370101325.01 | T | 0.5091 | 2505.0 | 0.3 | timing+astrometry+rv | -51.8 | -55.4 / 0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC247145147.01 | T | 12.9593 | 255.3 | 0.8 | timing+rv | -51.6 | -53.3 / – / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC141914317.01 | T | 0.4372 | 391.1 | 0.8 | timing+astrometry+rv | -51.6 | -54.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC59038877.01 | T | 0.3054 | 986.3 | 0.8 | timing+astrometry+rv | -51.0 | -55.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC123311124.01 | T | 0.8716 | 518.5 | 0.7 | timing+astrometry+rv | -51.0 | -55.3 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC25078924.01 | T | 0.9044 | 234.9 | 0.8 | timing+astrometry+rv | -48.0 | -52.1 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC364392434.01 | T | 1.7217 | 1393.2 | 0.8 | timing+astrometry+rv | -47.7 | -51.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC382069435.01 | T | 5.4909 | 564.4 | 0.5 | timing+astrometry+rv | -47.7 | -51.5 / 0.0 / -0.0 | 0.020 | alias_ambiguous | 983.6 |
| TIC421110675.01 | T | 0.3189 | 162.7 | 0.8 | timing+astrometry+rv | -47.3 | -49.7 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC166606391.01 | T | 0.7672 | 76.9 | 0.2 | timing+astrometry | -46.5 | -47.9 / -0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC164883253.01 | T | 0.3152 | 115.9 | 0.6 | timing+rv | -46.2 | -48.1 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC198457457.01 | T | 0.4035 | 532.0 | 0.1 | timing+astrometry+rv | -45.4 | -50.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration | nan |
| TIC158329676.01 | T | 3.0673 | 146.9 | 0.7 | timing+rv | -45.4 | -46.0 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC380117288.01 | T | 1.4177 | 144.2 | 0.4 | timing+astrometry+rv | -43.7 | -46.4 / 0.0 / -0.0 | 0.039 | alias_ambiguous | 98.3 |
| TIC309528896.01 | T | 1.8957 | 244.4 | 0.8 | timing+rv | -43.6 | -44.1 / – / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC270491862.01 | T | 0.4488 | 85.9 | 0.8 | timing+astrometry+rv | -43.5 | -48.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC301909087.01 | T | 2.2300 | 907.7 | 0.3 | timing+astrometry+rv | -42.6 | -44.3 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC13345143.01 | T | 0.6724 | 524.0 | 0.8 | timing+astrometry+rv | -42.0 | -45.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC288778712.01 | T | 0.4989 | 242.8 | 0.8 | timing+astrometry+rv | -41.4 | -44.9 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC377055044.01 | T | 1.4957 | 222.4 | 0.7 | timing+astrometry | -41.2 | -42.1 / -0.0 / – | 0.039 | alias_ambiguous | nan |
| TIC38586438.01 | T | 1.1113 | 1845.9 | 0.8 | timing+astrometry+rv | -40.8 | -45.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC356199330.01 | T | 0.3466 | 561.0 | 0.8 | timing+astrometry+rv | -40.5 | -42.8 / 0.0 / -0.1 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC240706234.01 | T | 0.2337 | 196.5 | 0.2 | timing+astrometry+rv | -40.2 | -44.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | 1.2 |
| TIC188630094.01 | T | 0.8627 | 132.2 | 0.3 | timing+astrometry+rv | -39.6 | -42.2 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC132448273.01 | T | 2.2527 | 105.7 | 0.8 | timing+astrometry+rv | -39.6 | -42.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC317470793.01 | T | 0.4174 | 46.9 | 0.8 | timing+astrometry+rv | -38.5 | -41.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC161287859.01 | T | 0.5662 | 2.9 | 0.2 | timing+astrometry+rv | -38.4 | -41.9 / 0.0 / 0.0 | 0.020 |  | 3291.6 |
| TIC306578324.01 | T | 1.2948 | 906.3 | 0.8 | timing+astrometry+rv | -38.2 | -41.4 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC374265995.01 | T | 0.3319 | 67.1 | 0.2 | timing+astrometry+rv | -36.5 | -39.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC423530755.01 | T | 4.6843 | 242.3 | 0.8 | timing+astrometry+rv | -35.9 | -39.3 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC350478924.01 | T | 0.4371 | 394.0 | 0.8 | timing+astrometry+rv | -35.8 | -39.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC233731070.01 | T | 1.1072 | 1246.2 | 0.6 | timing+astrometry+rv | -35.8 | -37.8 / -0.0 / 0.0 | 0.020 |  | nan |
| TIC25195864.01 | T | 0.7436 | 6.4 | 0.3 | timing+astrometry+rv | -35.3 | -39.2 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC230386284.01 | T | 0.3415 | 721.2 | 0.8 | timing+rv | -33.2 | -34.5 / – / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC140066660.01 | T | 1.6643 | 16.4 | 0.2 | timing+astrometry+rv | -33.2 | -36.3 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC207384197.01 | T | 0.5353 | 100.7 | 0.8 | timing+astrometry+rv | -33.0 | -35.5 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC204327008.01 | T | 0.3232 | 158.1 | 0.5 | timing+astrometry+rv | -32.4 | -34.5 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC199574208.01 | T | 1.2684 | 622.2 | 0.8 | timing+astrometry+rv | -32.4 | -36.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC228760807.01 | T | 0.7780 | 368.6 | 0.8 | timing+rv | -31.8 | -33.7 / – / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | 18.3 |
| TIC401309413.01 | T | 7.9125 | 66.9 | 0.6 | timing+astrometry+rv | -31.6 | -35.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC53997651.01 | T | 2.9173 | 146.7 | 0.6 | timing+astrometry+rv | -31.4 | -36.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC207496824.01 | T | 0.8027 | 942.1 | 0.7 | timing+astrometry+rv | -31.2 | -35.2 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC160585813.01 | T | 2.7638 | 2029.9 | 0.8 | timing+astrometry+rv | -30.5 | -35.0 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | nan |
| TIC135244338.01 | T | 0.6150 | 244.9 | 0.2 | timing+rv | -30.3 | -31.8 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC255682622.01 | T | 0.3216 | 517.6 | 0.0 | timing+astrometry+rv | -29.6 | -33.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC22481474.01 | T | 0.4403 | 483.2 | 0.3 | timing+astrometry | -29.5 | -30.1 / -0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC284891601.01 | T | 0.3103 | 145.7 | 0.8 | timing+astrometry+rv | -29.4 | -33.6 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC75352949.01 | T | 0.4720 | 93.1 | 0.2 | timing+rv | -29.2 | -29.2 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC260708271.01 | T | 0.3588 | 1013.0 | 0.8 | timing+astrometry+rv | -28.9 | -33.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC348897766.01 | T | 0.4421 | 474.2 | 0.8 | timing+astrometry+rv | -28.2 | -32.7 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC164375251.01 | T | 0.5396 | 101.9 | 0.8 | timing+astrometry+rv | -27.8 | -31.6 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC121119758.01 | T | 2.3024 | 518.1 | 0.8 | timing+astrometry+rv | -27.4 | -27.2 / -0.0 / -0.2 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC85585153.01 | T | 0.4976 | 403.1 | 0.8 | timing+astrometry+rv | -27.0 | -28.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC160425283.01 | T | 0.2654 | 46.7 | 0.8 | timing+astrometry | -27.0 | -29.4 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC35744707.01 | T | 0.3465 | 37.3 | 0.8 | timing+astrometry+rv | -26.6 | -27.1 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC293954660.01 | T | 2.8137 | 431.1 | 0.8 | timing+astrometry | -26.5 | -25.7 / -0.8 / – | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC396201681.01 | T | 7.0383 | 1863.1 | 0.4 | timing+rv | -26.4 | -27.3 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC349294422.01 | T | 0.3104 | 614.8 | 0.7 | timing+astrometry+rv | -26.0 | -29.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC126637765.01 | T | 0.2734 | 110.7 | 0.5 | timing+astrometry+rv | -25.7 | -28.2 / 0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC233043818.01 | T | 0.3708 | 32.9 | 0.5 | timing+astrometry+rv | -25.2 | -28.6 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC287174076.01 | T | 0.3247 | 192.2 | 0.1 | timing+rv | -25.0 | -23.9 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC13135572.01 | T | 0.3984 | 43.1 | 0.5 | timing+astrometry+rv | -24.1 | -26.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC193635719.01 | T | 0.4866 | 5.1 | 0.4 | timing+astrometry+rv | -24.1 | -28.0 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC233233639.01 | T | 0.4403 | 699.4 | 0.7 | timing+astrometry+rv | -24.0 | -28.2 / 0.0 / 0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC270665642.01 | T | 1.5745 | 209.4 | 0.6 | timing+astrometry+rv | -23.9 | -27.4 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC365034219.01 | T | 0.3777 | 316.4 | 0.3 | timing+astrometry+rv | -23.5 | -23.1 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC308457026.01 | T | 0.6439 | 24.2 | 0.5 | timing+astrometry+rv | -23.2 | -25.6 / 0.0 / -0.0 | 0.039 | alias_ambiguous | nan |
| TIC369506001.01 | T | 4.1522 | 90.4 | 0.1 | timing+astrometry+rv | -23.0 | -25.1 / -0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC278988794.01 | T | 7.5923 | 1327.0 | 0.3 | timing+astrometry | -22.4 | -24.7 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC136879755.01 | T | 1.5015 | 709.9 | 0.8 | timing+astrometry+rv | -22.2 | -25.1 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC164775666.01 | T | 0.3169 | 2854.6 | 0.7 | timing+astrometry+rv | -22.1 | -23.6 / -0.0 / 0.0 | 0.020 | beyond_gaia_baseline;alias_ambiguous | nan |
| TIC236327696.01 | T | 0.5889 | 153.9 | 0.4 | timing+astrometry+rv | -21.9 | -22.3 / -0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC67474119.01 | T | 0.4570 | 81.9 | 0.8 | timing+astrometry+rv | -21.8 | -22.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC198410119.01 | T | 0.2939 | 312.5 | 0.5 | timing+astrometry+rv | -21.6 | -26.2 / 0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC121134517.01 | T | 0.3352 | 15.0 | 0.4 | timing+astrometry+rv | -21.6 | -22.2 / 0.0 / -0.0 | 0.039 | alias_ambiguous | nan |
| TIC202134374.01 | T | 3.0420 | 131.4 | 0.5 | timing+astrometry+rv | -21.2 | -22.9 / -0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC143350469.01 | T | 0.6609 | 743.5 | 0.8 | timing+astrometry+rv | -20.3 | -23.6 / 0.0 / 0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC17562290.01 | T | 0.3082 | 31.5 | 0.6 | timing+astrometry+rv | -20.0 | -21.8 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC357372327.01 | T | 0.4205 | 740.7 | 0.8 | timing+astrometry+rv | -19.9 | -23.1 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC32050581.01 | T | 3.1132 | 192.8 | 0.8 | timing+astrometry+rv | -19.8 | -23.7 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC376023519.01 | T | 0.3644 | 698.8 | 0.4 | timing+astrometry+rv | -19.2 | -21.3 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC391927558.01 | T | 0.5429 | 1213.4 | 0.8 | timing+astrometry | -18.8 | -18.3 / -0.0 / – | 0.020 | e_grid_edge | nan |
| TIC120362128.01 | T | 1.6440 | 51.4 | 0.4 | timing+rv | -18.7 | -20.2 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC352979549.01 | T | 1.1620 | 960.6 | 0.7 | timing+astrometry+rv | -18.2 | -19.1 / 0.0 / -0.7 | 0.020 |  | nan |
| TIC167692491.01 | T | 0.4209 | 2409.1 | 0.8 | timing+astrometry+rv | -17.8 | -21.3 / 0.0 / 0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline | nan |
| TIC353894978.01 | T | 3.3418 | 313.6 | 0.8 | timing+astrometry+rv | -17.7 | -19.4 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC66355834.01 | T | 10.3692 | 737.7 | 0.4 | timing+astrometry+rv | -17.6 | -17.7 / -0.0 / -0.7 | 0.020 | alias_ambiguous | nan |
| TIC258923466.01 | T | 4.8741 | 540.3 | 0.8 | timing+astrometry+rv | -17.3 | -19.7 / -0.0 / 0.0 | 0.020 | e_grid_edge;gaia_acceleration | nan |
| TIC382069441.01 | T | 5.4787 | 1084.8 | 0.6 | timing+astrometry+rv | -17.0 | -20.8 / 0.0 / 0.0 | 0.020 |  | nan |
| TIC388196465.01 | T | 1.7430 | 311.6 | 0.2 | timing+astrometry+rv | -17.0 | -19.1 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC429021446.01 | T | 0.1943 | 4.2 | 0.7 | timing+astrometry | -16.9 | -17.1 / -0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC445133704.01 | T | 0.3240 | 459.4 | 0.2 | timing+astrometry+rv | -16.7 | -18.7 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC307990280.01 | T | 2.3157 | 1488.6 | 0.8 | timing+astrometry+rv | -16.2 | -19.2 / 0.0 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC408256672.01 | T | 0.2549 | 182.8 | 0.8 | timing+astrometry+rv | -15.6 | -13.3 / -0.0 / -0.3 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC47831368.01 | T | 0.3659 | 18.9 | 0.2 | timing+astrometry+rv | -14.8 | -18.3 / 0.0 / 0.0 | 0.039 | alias_ambiguous | 3.2 |
| TIC219882262.01 | T | 1.0327 | 821.2 | 0.6 | timing+astrometry+rv | -14.6 | -18.5 / 0.0 / 0.0 | 0.020 | alias_ambiguous | 2216.9 |
| TIC47352608.01 | T | 0.4434 | 207.2 | 0.5 | timing+astrometry+rv | -14.4 | -16.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC22221233.01 | T | 1.8623 | 146.7 | 0.8 | timing+astrometry+rv | -14.4 | -16.1 / 0.0 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC456905229.01 | T | 1.6926 | 170.6 | 0.3 | timing+rv | -14.2 | -15.7 / – / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC231048083.01 | T | 0.3179 | 1523.6 | 0.2 | timing+astrometry+rv | -13.4 | -14.4 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC448913059.01 | T | 0.3678 | 186.4 | 0.7 | timing+astrometry+rv | -13.1 | -15.7 / 0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC198410480.01 | T | 1.1234 | 337.0 | 0.8 | timing+astrometry+rv | -12.9 | -16.4 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC3034524.01 | T | 0.3575 | 179.0 | 0.4 | timing+astrometry | -12.7 | -14.7 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC263925187.01 | T | 0.6662 | 4.1 | 0.8 | timing+astrometry+rv | -12.0 | -12.0 / -0.2 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC252949892.01 | T | 0.2554 | 2.1 | 0.3 | timing+astrometry | -11.9 | -12.0 / -0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC359987981.01 | T | 1.0656 | 594.3 | 0.2 | timing+astrometry+rv | -11.9 | -13.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC156380098.01 | T | 0.3455 | 374.3 | 0.7 | timing+astrometry | -11.5 | -14.1 / 0.0 / – | 0.039 | alias_ambiguous | nan |
| TIC141148940.01 | T | 1.7304 | 233.6 | 0.5 | timing+rv | -11.0 | -10.4 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC167005326.01 | T | 0.7204 | 401.5 | 0.4 | timing+astrometry+rv | -10.6 | -12.6 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC229143092.01 | T | 0.3510 | 66.8 | 0.4 | timing+astrometry+rv | -10.6 | -10.7 / 0.0 / -0.1 | 0.020 | alias_ambiguous | nan |
| TIC38423705.01 | T | 0.5336 | 710.3 | 0.8 | timing+astrometry+rv | -10.6 | -11.9 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC381857817.01 | T | 0.7024 | 15.4 | 0.2 | timing+astrometry | -10.6 | -12.6 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC138256675.01 | T | 0.5689 | 1263.1 | 0.8 | timing+astrometry+rv | -10.6 | -11.5 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC30028394.01 | T | 0.4571 | 23.5 | 0.5 | timing+astrometry+rv | -10.1 | -7.4 / -0.8 / -0.0 | 0.039 | alias_ambiguous | nan |
| TIC141809359.01 | T | 12.1575 | 1302.8 | 0.8 | timing+astrometry+rv | -10.1 | -10.9 / -0.2 / -0.0 | 0.020 | e_grid_edge | nan |
| TIC331201939.01 | T | 0.5545 | 82.1 | 0.7 | timing+astrometry+rv | -9.9 | -9.9 / -0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC278076037.01 | T | 1.2337 | 43.5 | 0.8 | timing+astrometry+rv | -9.4 | -9.8 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC1713419350.01 | T | 0.1297 | 4.1 | 0.8 | timing+astrometry | -9.2 | -11.8 / 0.0 / – | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC38589392.01 | T | 0.3777 | 288.8 | 0.8 | timing+astrometry+rv | -9.0 | -11.2 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC290035575.01 | T | 0.9524 | 7.7 | 0.8 | timing+astrometry+rv | -8.9 | -11.0 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC193537392.01 | T | 0.1647 | 6.5 | 0.8 | timing+astrometry | -8.6 | -10.3 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC382425148.01 | T | 0.3651 | 39.3 | 0.4 | timing+astrometry+rv | -8.4 | -6.5 / 0.0 / -1.0 | 0.039 | alias_ambiguous | nan |
| TIC138726174.01 | T | 3.5117 | 31.1 | 0.8 | timing+astrometry+rv | -7.7 | -6.6 / -0.8 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC445924091.01 | T | 0.4640 | 4.4 | 0.2 | timing+astrometry+rv | -7.5 | -7.4 / 0.0 / -0.1 | 0.020 | alias_ambiguous | nan |
| TIC61120063.01 | T | 1.3196 | 886.8 | 0.0 | timing+astrometry+rv | -7.2 | -7.8 / -0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC90836525.01 | T | 0.3139 | 160.6 | 0.3 | timing+astrometry | -6.6 | -8.4 / 0.0 / – | 0.020 | alias_ambiguous | nan |
| TIC278826516.01 | T | 14.0837 | 2508.0 | 0.8 | timing+astrometry+rv | -6.3 | -8.9 / 0.0 / -0.0 | 0.020 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | nan |
| TIC61285257.01 | T | 0.2345 | 15.6 | 0.4 | timing+astrometry | -6.3 | -5.1 / -0.0 / – | 0.039 | alias_ambiguous | nan |
| TIC229687624.01 | T | 0.6176 | 497.3 | 0.8 | timing+astrometry+rv | -6.2 | -8.9 / 0.0 / 0.0 | 0.020 | e_grid_edge | nan |
| TIC141622065.01 | T | 2.9279 | 36.0 | 0.8 | timing+astrometry+rv | -6.1 | -8.0 / -0.0 / 0.0 | 0.039 | e_grid_edge;gaia_acceleration;alias_ambiguous | nan |
| TIC151300352.01 | T | 0.6214 | 84.4 | 0.8 | timing+astrometry+rv | -6.0 | -4.0 / -0.0 / -0.4 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC231833204.01 | T | 0.2090 | 578.0 | 0.8 | timing+astrometry+rv | -5.9 | -8.9 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC406336313.01 | T | 2.0316 | 91.5 | 0.8 | timing+astrometry+rv | -5.9 | -5.5 / -0.1 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC396934949.01 | T | 0.3774 | 5.0 | 0.6 | timing+astrometry+rv | -5.8 | -6.2 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC120826158.01 | T | 5.1833 | 1168.1 | 0.8 | timing+astrometry+rv | -5.7 | -7.6 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC1981434198.01 | T | 0.3062 | 68.1 | 0.6 | timing+astrometry | -5.6 | -7.4 / 0.0 / – | 0.020 |  | nan |
| TIC219738202.01 | T | 0.5790 | 191.8 | 0.6 | timing+astrometry+rv | -5.6 | -8.6 / 0.0 / 0.0 | 0.039 | alias_ambiguous | nan |
| TIC9209932.01 | T | 3.5225 | 25.9 | 0.4 | timing+astrometry+rv | -5.6 | -2.4 / -0.7 / -0.4 | 0.020 | alias_ambiguous | nan |
| TIC441804674.01 | T | 4.2703 | 556.4 | 0.8 | timing+astrometry+rv | -5.4 | -6.1 / -0.0 / -0.0 | 0.039 | e_grid_edge;alias_ambiguous | nan |
| TIC159444225.01 | T | 0.2840 | 114.0 | 0.5 | timing+astrometry+rv | -5.4 | -6.7 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC329248002.01 | T | 3.1089 | 20.8 | 0.6 | timing+astrometry+rv | -5.3 | -6.7 / 0.0 / -0.0 | 0.020 |  | nan |
| TIC63451547.01 | T | 0.9792 | 5.0 | 0.1 | timing+astrometry+rv | -5.2 | -5.1 / 0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC153742549.01 | T | 6.0705 | 286.8 | 0.7 | timing+astrometry+rv | -5.2 | -3.9 / -0.0 / -0.4 | 0.020 | alias_ambiguous | nan |
| TIC402107145.01 | T | 0.2923 | 6.0 | 0.6 | timing+rv | -4.9 | -4.4 / – / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC279918206.01 | T | 1.0837 | 1998.9 | 0.2 | timing+astrometry+rv | -4.8 | -4.6 / -0.1 / 0.0 | 0.020 | beyond_gaia_baseline;gaia_acceleration | nan |
| TIC415783540.01 | T | 0.4338 | 466.6 | 0.8 | timing+astrometry+rv | -4.8 | -2.2 / -1.3 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC161840630.01 | T | 2.1298 | 533.6 | 0.7 | timing+astrometry+rv | -4.6 | -3.4 / -0.2 / -0.0 | 0.020 | gaia_acceleration;alias_ambiguous | nan |
| TIC367683204.01 | T | 0.2207 | 1001.1 | 0.3 | timing+astrometry+rv | -4.5 | -5.9 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC93000166.01 | T | 2.8571 | 191.1 | 0.8 | timing+astrometry+rv | -4.5 | -5.1 / 0.0 / -0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC233169434.01 | T | 0.1758 | 6.0 | 0.7 | timing+astrometry+rv | -4.5 | -7.1 / 0.0 / 0.0 | 0.020 | alias_ambiguous | nan |
| TIC23139612.01 | T | 0.4113 | 18.6 | 0.8 | timing+astrometry+rv | -4.4 | -3.7 / -0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC288434781.01 | T | 6.3346 | 87.5 | 0.5 | timing+astrometry+rv | -3.9 | -4.3 / -0.0 / -0.0 | 0.020 | alias_ambiguous | nan |
| TIC172517058.01 | T | 2.4365 | 1124.9 | 0.8 | timing+astrometry+rv | -3.1 | -5.8 / 0.0 / 0.0 | 0.020 | e_grid_edge;alias_ambiguous | nan |
| TIC233531814.01 | T | 2.7041 | 676.2 | 0.8 | timing+astrometry | -3.0 | -4.9 / 0.0 / – | 0.039 | e_grid_edge;alias_ambiguous | nan |

Found only jointly (no data set alone reaches log10 FAP -3): 16: TIC415783540.01, TIC34236395.01, TIC343667351.01, TIC146344020.01, TIC357358259.01, TIC9209932.01, TIC317839169.01, TIC408618999.01, TIC311062274.01, TIC186942457.01, TIC401926767.01, TIC252914221.01, TIC57297550.01, TIC286169068.01, TIC117978580.01, TIC441422527.01

Significant peaks with flags (blocking ones are not fitted): e_grid_edge 424; alias_ambiguous 836; beyond_gaia_baseline 116; gaia_acceleration 189; p1_harmonic 21; gaia_scan_alias 214; tess_systematics 11; longer_than_data 18

### Gaia outer orbits (step 13) in the search

472 searched EBs have a Gaia outer orbit; for 279 one of the three best joint peaks is within 5% of Gaia's period. By step 13 class and step 16 verdict:

| class / verdict | EBs | recovered |
|---|---|---|
| outer_candidate / not vetted | 194 | 162 |
| outer_suspect / not vetted | 144 | 34 |
| outer_confirmed / undecided | 43 | 21 |
| outer_confirmed / supported | 25 | 24 |
| outer_unstable / not vetted | 24 | 10 |
| outer_confirmed / gaia_only | 17 | 17 |
| outer_candidate / gaia_only | 14 | 6 |
| outer_contradicted / not vetted | 6 | 2 |
| outer_candidate / supported | 4 | 3 |
| outer_candidate / alias | 1 | 0 |

## Full fits

Two models: the physical one (one orbit, masses and light share) where two or more data sets see the orbit (tier A, and Gaia orbits on tier-A EBs), and a Keplerian one with free amplitudes per data set where one data set does (tiers B and T, other Gaia orbits): it fits only what that data set measures.

| model | fits | converged (>= 20 tau, >= 400 effective samples) | Delta BIC < 10 | M3 > 5 Msun | M3 prior-dominated | i prior-dominated |
|---|---|---|---|---|---|---|
| physical | 517 | 223 | 14 | 19 | 17 | 78 |
| Keplerian | 774 | 475 | 180 | – | – | – |

By tier: A 401; B 320; T 339; G 231.

## Fit table: physical model

517 fitted (0 failed in all). Medians with 16-84% ranges; quantities in 'prior-dominated' are the prior handed back (posterior at least half as wide as the prior), not measurements. Omega is the light centre's ascending node (0-360 deg when eclipse times or RVs fix the line of sight; 'node resolved' is the share of samples on the preferred side). 'follows third' is the share of samples in which the light centre follows the third star (beta > M3/M): no data here decide it, the prior does. Delta chi^2 per data set is the improvement over no outer orbit, in units of its fitted error scale.

| fit | tier | P2 (d) | e | i (°) | Omega (°) | node resolved | M3 (Msun) | beta | follows third | light time (s) | a0 (mas) | K12 (km/s) | ΔBIC | Δχ² timing / astrometry / RV | i_m (°) | prior-dominated | flags | ESS | converged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC294206429.01_pg | A | 1183.2 [1182.9, 1183.7] | 0.41 [0.41, 0.42] | 81 [80, 83] | 334 [332, 335] | 1.00 | 3.23 [3.01, 3.57] | 0.06 [0.05, 0.07] | 0.00 | 660 [659, 661] | 2.21 [2.16, 2.24] | 13.4 [13.4, 13.4] | 12675 | 1189590 / 2140 / 10 | – | nan |  | 1137 | True |
| TIC141975903.01_pg | A | 1823.4 [1820.1, 1826.4] | 0.66 [0.66, 0.67] | 24 [19, 34] | 339 [334, 344] | 1.00 | 1.12 [0.69, 1.54] | 0.20 [0.08, 0.64] | 0.37 | 325 [324, 327] | 4.38 [4.10, 4.76] | 5.2 [5.2, 5.3] | 9950 | 63213 / 569 / 2 | – | nan | alias_ambiguous | 328 | False |
| TIC258351350.01_pg | A | 384.0 [383.9, 384.2] | 0.29 [0.29, 0.30] | 111 [109, 113] | 306 [304, 307] | 1.00 | 1.62 [1.41, 1.91] | 0.23 [0.21, 0.49] | 0.23 | 269 [268, 270] | 1.01 [0.97, 1.04] | 16.7 [16.6, 16.7] | 9042 | 94165 / 1350 / 1767 | – | nan |  | 1310 | True |
| TIC424461577.01_pg | A | 1008.4 [1007.5, 1009.3] | 0.46 [0.46, 0.47] | 95 [94, 96] | 349 [348, 350] | 1.00 | 1.08 [0.88, 1.32] | 0.22 [0.19, 0.24] | 0.09 | 463 [459, 466] | 0.77 [0.76, 0.79] | 11.6 [11.5, 11.7] | 8987 | 112080 / 2378 / 1 | – | nan |  | 1172 | True |
| TIC32000625.01_pg | A | 756.5 [754.9, 758.3] | 0.36 [0.33, 0.39] | 110 [93, 124] | 198 [84, 320] | 0.51 | 0.88 [0.73, 1.15] | 0.30 [0.11, 0.50] | 0.35 | 359 [353, 365] | – | 11.8 [11.3, 12.3] | 8711 | 93834 / – / 203 | – | nan |  | 360 | False |
| TIC229751802.01_pg | A | 217.2 [217.2, 217.3] | 0.48 [0.47, 0.49] | 100 [99, 101] | 12 [12, 13] | 1.00 | 1.35 [1.27, 1.39] | 0.06 [0.05, 0.06] | 0.00 | 223 [221, 224] | 1.77 [1.75, 1.79] | 28.6 [28.3, 29.0] | 8487 | 32807 / 11813 / 1093 | – | nan |  | 1154 | True |
| TIC377296926.01_gaia | G | 2601.5 [2515.9, 2675.5] | 0.42 [0.41, 0.43] | 94 [93, 95] | 356 [354, 357] | 1.00 | 0.62 [0.51, 0.75] | 0.01 [0.00, 0.03] | 0.00 | 550 [525, 578] | 1.43 [1.36, 1.50] | 5.2 [5.0, 5.3] | 7913 | 103684 / 1569 / 1 | – | nan | e_grid_edge | 947 | True |
| TIC219176881.01_gaia | G | 5157.2 [3867.5, 5993.9] | 0.24 [0.20, 0.29] | 153 [137, 158] | 116 [89, 126] | 1.00 | 3.31 [1.28, 5.27] | 0.92 [0.10, 0.99] | 0.80 | 1375 [877, 1684] | 7.01 [4.26, 8.61] | 6.1 [5.1, 6.6] | 7190 | 34583 / 1742 / 4 | – | nan |  | 338 | False |
| TIC198280388.01_pg | A | 627.6 [627.3, 628.0] | 0.15 [0.14, 0.16] | 83 [81, 85] | 307 [305, 308] | 1.00 | 0.59 [0.51, 0.71] | 0.01 [0.00, 0.01] | 0.00 | 216 [215, 217] | 0.85 [0.84, 0.86] | 7.7 [7.6, 7.7] | 6434 | 97902 / 2528 / 4 | – | nan |  | 1324 | True |
| TIC359676320.01_pg | A | 1695.5 [1693.2, 1697.7] | 0.36 [0.36, 0.36] | 107 [107, 107] | 74 [74, 74] | 1.00 | 1.11 [0.94, 1.26] | 0.08 [0.08, 0.09] | 0.01 | 755 [746, 762] | 15.54 [15.52, 15.56] | 10.7 [10.6, 10.9] | 5346 | 11300 / 1298033 / – | – | nan |  | 820 | True |
| TIC237130278.01_pg | A | 519.1 [518.3, 519.8] | 0.34 [0.32, 0.37] | 46 [39, 55] | 262 [254, 270] | 1.00 | 1.65 [1.30, 2.21] | 0.53 [0.24, 0.58] | 0.70 | 285 [282, 287] | 0.56 [0.47, 0.63] | 13.2 [13.0, 13.5] | 5118 | 19187 / 57 / 1 | – | nan | alias_ambiguous | 471 | False |
| TIC394452884.01_pg | A | 494.0 [493.0, 495.3] | 0.39 [0.38, 0.40] | 77 [72, 81] | 128 [124, 131] | 1.00 | 1.37 [1.23, 1.52] | 0.78 [0.13, 0.84] | 0.69 | 380 [378, 383] | 3.28 [3.08, 3.46] | 19.3 [19.0, 19.6] | 4897 | 588465 / 284 / 69 | – | nan | alias_ambiguous | 486 | False |
| TIC260161144.01_gaia | G | 2125.0 [2121.1, 2129.2] | 0.75 [0.74, 0.76] | 101 [100, 101] | 164 [163, 165] | 1.00 | 1.02 [0.88, 1.26] | 0.24 [0.22, 0.46] | 0.20 | 773 [767, 780] | 1.90 [1.86, 1.94] | 12.0 [11.8, 12.3] | 4759 | 164091 / 5518 / 13 | – | nan | beyond_gaia_baseline | 1147 | True |
| TIC260161144.01_pg | A | 2124.6 [2120.9, 2128.6] | 0.75 [0.74, 0.75] | 101 [100, 101] | 164 [163, 165] | 1.00 | 1.03 [0.87, 1.25] | 0.24 [0.22, 0.46] | 0.17 | 774 [767, 779] | 1.90 [1.86, 1.93] | 12.1 [11.8, 12.3] | 4759 | 164072 / 5475 / 13 | – | nan | beyond_gaia_baseline | 1195 | True |
| TIC154067797.01_pg | A | 1631.4 [1554.6, 1699.9] | 0.54 [0.47, 0.61] | 130 [119, 139] | 339 [321, 356] | 1.00 | 0.94 [0.72, 1.29] | 0.25 [0.20, 0.46] | 0.24 | 475 [452, 511] | 2.58 [2.13, 3.17] | 7.7 [6.8, 8.9] | 4373 | 147774 / 49 / 28 | – | nan | alias_ambiguous | 313 | False |
| TIC219900027.01_gaia | G | 1936.2 [1923.2, 1949.1] | 0.61 [0.60, 0.62] | 33 [30, 35] | 358 [355, 2] | 1.00 | 0.42 [0.34, 0.52] | 0.02 [0.01, 0.04] | 0.00 | 172 [171, 175] | 1.11 [1.09, 1.14] | 2.5 [2.5, 2.6] | 4178 | 8637 / 4661 / 0 | – | nan | alias_ambiguous | 1228 | True |
| TIC219900027.01_pg | A | 1471.8 [1461.3, 1477.6] | 0.58 [0.56, 0.59] | 31 [24, 37] | 109 [104, 116] | 1.00 | 0.41 [0.32, 0.57] | 0.03 [0.01, 0.07] | 0.00 | 133 [131, 134] | 0.80 [0.74, 0.87] | 2.5 [2.5, 2.6] | 4065 | 8565 / 126 / 2 | – | nan | alias_ambiguous | 466 | False |
| TIC278861826.01_pg | A | 2462.6 [2399.9, 2583.2] | 0.60 [0.56, 0.68] | 71 [59, 81] | 324 [318, 332] | 1.00 | 1.09 [0.85, 1.43] | 0.35 [0.30, 0.39] | 0.40 | 733 [705, 779] | 0.49 [0.43, 0.58] | 9.2 [8.4, 10.8] | 3954 | 14917 / 127 / 2 | – | nan | beyond_gaia_baseline | 390 | False |
| TIC233574062.01_pg | A | 347.5 [347.2, 347.9] | 0.20 [0.17, 0.23] | 112 [111, 114] | 300 [297, 303] | 1.00 | 0.79 [0.65, 0.94] | 0.20 [0.19, 0.23] | 0.06 | 190 [188, 192] | 0.68 [0.66, 0.71] | 12.2 [12.0, 12.4] | 3904 | 6491 / 1909 / 0 | – | nan |  | 1481 | True |
| TIC263930790.01_pg | A | 1719.8 [1710.0, 1728.1] | 0.54 [0.53, 0.55] | 96 [94, 99] | 69 [67, 71] | 1.00 | 1.04 [0.85, 1.26] | 0.14 [0.13, 0.16] | 0.02 | 570 [561, 579] | 1.00 [0.96, 1.02] | 9.3 [9.1, 9.6] | 3504 | 41414 / 1734 / 3 | – | nan | beyond_gaia_baseline;alias_ambiguous | 1281 | True |
| TIC159723646.01_pg | A | 1489.7 [1477.4, 1498.6] | 0.81 [0.78, 0.83] | 110 [109, 111] | 310 [308, 312] | 1.00 | 0.69 [0.58, 0.82] | 0.01 [0.00, 0.01] | 0.00 | 385 [371, 398] | 0.89 [0.84, 0.93] | 9.7 [8.8, 10.6] | 3138 | 287879 / 3710 / 0 | – | nan | e_grid_edge;alias_ambiguous | 1018 | True |
| TIC356150515.01_pg | A | 1966.7 [1947.6, 1984.9] | 0.55 [0.53, 0.57] | 96 [92, 100] | 121 [119, 125] | 1.00 | 0.43 [0.36, 0.53] | 0.00 [0.00, 0.00] | 0.00 | 344 [338, 350] | 0.95 [0.92, 0.97] | 4.6 [4.5, 4.8] | 3043 | 39705 / 1219 / 0 | – | nan |  | 1010 | True |
| TIC356150515.01_gaia | G | 1964.6 [1948.7, 1982.9] | 0.55 [0.53, 0.57] | 97 [92, 101] | 122 [119, 125] | 1.00 | 0.43 [0.36, 0.52] | 0.00 [0.00, 0.00] | 0.00 | 345 [339, 352] | 0.95 [0.92, 0.98] | 4.6 [4.5, 4.8] | 3042 | 39689 / 1201 / 0 | – | nan |  | 986 | True |
| TIC150361911.01_gaia | G | 2470.9 [2466.0, 2476.8] | 0.42 [0.42, 0.43] | 22 [21, 23] | 149 [148, 149] | 1.00 | 1.18 [1.04, 1.33] | 0.01 [0.00, 0.03] | 0.00 | 347 [345, 349] | 2.24 [2.23, 2.25] | 3.6 [3.6, 3.6] | 3026 | 33731 / 112070 / 1 | – | nan |  | 1067 | True |
| TIC31655792.01_gaia | G | 3058.9 [3021.1, 3099.9] | 0.22 [0.19, 0.26] | 72 [71, 74] | 127 [125, 128] | 1.00 | 0.45 [0.36, 0.53] | 0.07 [0.05, 0.08] | 0.00 | 469 [444, 496] | 4.25 [4.09, 4.40] | 3.5 [3.4, 3.6] | 2959 | 46921 / 9903 / 2 | – | nan | alias_ambiguous | 1402 | True |
| TIC38699825.01_pg | A | 1471.0 [1469.2, 1472.7] | 0.64 [0.63, 0.65] | 127 [126, 128] | 344 [343, 345] | 1.00 | 0.73 [0.69, 0.77] | 0.01 [0.01, 0.02] | 0.00 | 237 [234, 239] | 2.46 [2.42, 2.50] | 5.7 [5.6, 5.8] | 2950 | 17432 / 10320 / 1 | – | nan | alias_ambiguous | 1625 | True |
| TIC31655792.01_pg | A | 697.8 [696.4, 699.3] | 0.34 [0.33, 0.36] | 89 [79, 101] | 112 [31, 184] | 0.73 | 2.32 [2.06, 2.66] | 0.49 [0.42, 0.54] | 0.85 | 551 [548, 554] | 0.94 [0.41, 1.52] | 19.2 [18.9, 19.5] | 2811 | 46827 / 3 / 1 | – | nan | alias_ambiguous | 340 | False |
| TIC55369219.01_pg | A | 621.5 [620.6, 622.4] | 0.32 [0.30, 0.34] | 82 [80, 85] | 210 [208, 211] | 1.00 | 0.95 [0.81, 1.13] | 0.11 [0.10, 0.12] | 0.00 | 293 [290, 296] | 1.23 [1.19, 1.27] | 10.9 [10.7, 11.0] | 2732 | 14852 / 1122 / 4 | – | nan |  | 1388 | True |
| TIC198076334.01_pg | A | 603.9 [602.4, 605.5] | 0.12 [0.09, 0.15] | 56 [38, 85] | 269 [232, 319] | 0.91 | 0.81 [0.60, 1.31] | 0.20 [0.11, 0.37] | 0.18 | 241 [238, 245] | 1.20 [0.58, 1.72] | 8.8 [8.7, 8.9] | 2665 | 9073 / 6 / 1 | – | i |  | 385 | False |
| TIC279323859.01_pg | A | 567.5 [565.4, 569.4] | 0.33 [0.30, 0.36] | 110 [79, 127] | 332 [285, 13] | 0.89 | 1.52 [1.24, 2.00] | 0.36 [0.27, 0.49] | 0.50 | 345 [340, 351] | 0.16 [0.06, 0.28] | 14.7 [14.3, 15.1] | 2523 | 5427 / 6 / 2 | – | i |  | 432 | False |
| TIC377296926.01_pg | A | 595.3 [594.1, 596.5] | 0.94 [0.93, 0.94] | 96 [61, 123] | 184 [101, 281] | 0.67 | 1.34 [1.03, 1.74] | 0.36 [0.28, 0.43] | 0.44 | 139 [137, 142] | 0.10 [0.03, 0.20] | 38.2 [33.9, 39.8] | 2520 | 5322 / 1 / 2 | – | i | e_grid_edge | 400 | False |
| TIC377251803.01_pg | A | 1309.0 [1306.6, 1311.9] | 0.23 [0.22, 0.23] | 12 [11, 13] | 186 [185, 188] | 1.00 | 1.22 [1.03, 1.36] | 0.03 [0.01, 0.08] | 0.07 | 125 [122, 126] | 3.72 [3.71, 3.73] | 2.1 [2.1, 2.2] | 2434 | 3517 / 191794 / 2 | – | nan |  | 648 | True |
| TIC377251803.01_gaia | G | 1309.5 [1306.6, 1312.0] | 0.23 [0.22, 0.23] | 12 [11, 13] | 186 [185, 187] | 1.00 | 1.23 [1.05, 1.36] | 0.03 [0.01, 0.06] | 0.04 | 124 [122, 126] | 3.72 [3.71, 3.73] | 2.1 [2.1, 2.2] | 2434 | 3517 / 192702 / 2 | – | nan |  | 655 | True |
| TIC229910746.01_pg | A | 1788.2 [1778.9, 1797.0] | 0.28 [0.27, 0.28] | 25 [24, 25] | 254 [252, 256] | 1.00 | 0.57 [0.55, 0.60] | 0.01 [0.01, 0.02] | 0.00 | 177 [175, 179] | 3.23 [3.20, 3.24] | 2.2 [2.2, 2.3] | 2360 | 10599 / 181558 / 1 | – | nan |  | 1312 | True |
| TIC207496306.01_pg | A | 113.1 [113.1, 113.2] | 0.03 [0.01, 0.05] | 102 [99, 106] | 17 [13, 20] | 1.00 | 0.71 [0.61, 0.84] | 0.03 [0.01, 0.05] | 0.00 | 84 [83, 85] | 0.55 [0.52, 0.58] | 16.1 [15.9, 16.4] | 2268 | 6679 / 349 / 3 | – | nan |  | 1415 | True |
| TIC365301387.01_pg | A | 212.0 [211.9, 212.1] | 0.18 [0.18, 0.19] | 91 [85, 97] | 277 [270, 286] | 1.00 | 0.79 [0.74, 0.83] | 0.37 [0.30, 0.49] | 0.49 | 170 [168, 171] | 0.28 [0.23, 0.34] | 17.9 [17.7, 18.1] | 2214 | 34586 / 42 / 859 | – | nan | gaia_acceleration;alias_ambiguous | 725 | True |
| TIC237290473.01_pg | A | 1321.2 [1315.1, 1327.1] | 0.19 [0.17, 0.22] | 82 [80, 84] | 215 [213, 216] | 1.00 | 0.54 [0.45, 0.64] | 0.19 [0.17, 0.21] | 0.03 | 442 [434, 451] | 0.97 [0.94, 1.01] | 7.6 [7.4, 7.7] | 2158 | 5007 / 1106 / – | – | nan |  | 1445 | True |
| TIC233193944.01_gaia | G | 3170.5 [3160.4, 3180.1] | 0.73 [0.71, 0.75] | 140 [94, 158] | 122 [104, 133] | 1.00 | 0.51 [0.25, 1.45] | 0.19 [0.00, 0.34] | 0.12 | 339 [336, 342] | 3.98 [2.74, 9.38] | 4.5 [4.3, 5.0] | 2154 | 17585 / 17914 / 297 | – | i | beyond_gaia_baseline | 285 | False |
| TIC33862174.01_pg | A | 1739.5 [1725.8, 1752.0] | 0.12 [0.08, 0.15] | 74 [69, 80] | 132 [124, 139] | 1.00 | 0.57 [0.49, 0.66] | 0.05 [0.05, 0.05] | 0.00 | 184 [180, 187] | 0.10 [0.08, 0.11] | 2.3 [2.3, 2.4] | 2136 | 7210 / 32 / 3 | – | nan |  | 1157 | True |
| TIC320536498.01_pg | A | 1081.9 [1080.0, 1083.4] | 0.62 [0.60, 0.63] | 123 [122, 124] | 338 [337, 339] | 1.00 | 0.63 [0.53, 0.74] | 0.01 [0.00, 0.02] | 0.00 | 224 [220, 227] | 5.05 [4.98, 5.12] | 6.9 [6.7, 7.1] | 2074 | 6984 / 15058 / – | – | nan | alias_ambiguous | 1622 | True |
| TIC118826280.01_pg | A | 465.7 [465.2, 466.2] | 0.11 [0.08, 0.15] | 86 [75, 99] | 34 [18, 53] | 0.95 | 2.22 [1.62, 2.63] | 0.79 [0.63, 0.92] | 0.92 | 491 [482, 501] | 4.08 [2.11, 4.68] | 23.3 [22.8, 23.8] | 2016 | 41605 / 0 / 3 | – | nan | alias_ambiguous | 315 | False |
| TIC118826280.01_gaia | G | 1980.5 [1971.3, 1990.7] | 0.55 [0.53, 0.56] | 93 [92, 93] | 176 [175, 176] | 1.00 | 1.30 [1.11, 1.47] | 0.67 [0.18, 0.75] | 0.64 | 878 [861, 894] | 11.10 [10.97, 11.26] | 13.0 [12.6, 13.4] | 1969 | 23966 / 11408 / 710 | – | nan | alias_ambiguous | 1310 | True |
| TIC31796120.01_pg | A | 3281.7 [3137.2, 3369.7] | 0.40 [0.37, 0.44] | 93 [85, 101] | 37 [31, 42] | 1.00 | 0.39 [0.32, 0.46] | 0.05 [0.05, 0.05] | 0.00 | 315 [300, 325] | 0.81 [0.73, 0.89] | 2.4 [2.4, 2.5] | 1928 | 15683 / 295 / 2 | – | nan | beyond_gaia_baseline;gaia_acceleration | 706 | True |
| TIC435715608.01_pg | A | 1810.8 [1808.5, 1812.8] | 0.12 [0.12, 0.13] | 91 [91, 91] | 90 [90, 90] | 1.00 | 1.37 [1.33, 1.39] | 0.21 [0.19, 0.22] | 0.00 | 1308 [1277, 1335] | 11.66 [11.65, 11.67] | 15.9 [15.5, 16.3] | 1903 | 1293 / 2798275 / 233653 | – | nan |  | 1151 | True |
| TIC412063998.01_pg | A | 826.9 [820.9, 833.8] | 0.61 [0.60, 0.62] | 120 [106, 136] | 184 [172, 194] | 1.00 | 0.88 [0.72, 1.20] | 0.19 [0.13, 0.43] | 0.16 | 265 [261, 270] | 0.99 [0.82, 1.14] | 11.1 [11.0, 11.3] | 1899 | 17098 / 48 / 1 | – | nan | alias_ambiguous | 427 | False |
| TIC412063998.01_gaia | G | 826.4 [820.6, 834.4] | 0.61 [0.60, 0.62] | 124 [108, 137] | 185 [172, 196] | 1.00 | 0.89 [0.69, 1.22] | 0.21 [0.15, 0.52] | 0.22 | 266 [261, 271] | 0.97 [0.81, 1.14] | 11.1 [11.0, 11.3] | 1898 | 17087 / 47 / 1 | – | nan | alias_ambiguous | 372 | False |
| TIC120251815.01_gaia | G | 2135.4 [2118.9, 2153.2] | 0.17 [0.15, 0.19] | 92 [92, 93] | 85 [84, 86] | 1.00 | 0.99 [0.85, 1.24] | 0.13 [0.11, 0.14] | 0.00 | 713 [705, 721] | 1.14 [1.11, 1.18] | 7.5 [7.3, 7.7] | 1877 | 98525 / 2725 / 10 | – | nan | alias_ambiguous | 1306 | True |
| TIC92776364.01_pg | A | 1681.1 [1645.1, 1712.5] | 0.66 [0.60, 0.75] | 95 [89, 100] | 325 [320, 330] | 1.00 | 0.57 [0.46, 0.69] | 0.05 [0.05, 0.05] | 0.00 | 205 [202, 209] | 0.25 [0.22, 0.27] | 4.4 [4.0, 5.2] | 1853 | 53114 / 93 / 4 | – | nan | gaia_acceleration;alias_ambiguous | 415 | False |
| TIC233193944.01_pg | A | 2256.7 [2204.4, 2303.9] | 0.56 [0.54, 0.58] | 92 [86, 97] | 315 [309, 322] | 1.00 | 0.70 [0.52, 0.89] | 0.05 [0.05, 0.05] | 0.00 | 284 [280, 288] | 3.37 [3.02, 3.71] | 3.9 [3.8, 4.0] | 1843 | 17859 / 34 / 7 | – | nan | beyond_gaia_baseline | 841 | True |
| TIC219176881.01_pg | A | 599.7 [598.6, 600.9] | 0.39 [0.36, 0.42] | 84 [52, 116] | 276 [231, 321] | 0.84 | 0.38 [0.29, 0.49] | 0.04 [0.01, 0.06] | 0.00 | 112 [110, 116] | 0.55 [0.45, 0.68] | 4.8 [4.7, 5.0] | 1797 | 2668 / 2 / 0 | – | i |  | 449 | False |
| TIC273872891.01_pg | A | 944.0 [942.6, 945.6] | 0.35 [0.31, 0.38] | 99 [98, 101] | 92 [90, 94] | 1.00 | 1.42 [1.16, 1.67] | 0.18 [0.17, 0.20] | 0.03 | 479 [477, 482] | 0.64 [0.62, 0.65] | 12.0 [11.9, 12.2] | 1788 | 60553 / 1778 / 1 | – | nan | alias_ambiguous | 1415 | True |
| TIC373844472.01_pg | A | 175.7 [175.6, 175.8] | 0.34 [0.32, 0.37] | 91 [90, 93] | 79 [75, 84] | 1.00 | 1.40 [1.39, 1.40] | 0.56 [0.54, 0.59] | 0.00 | 313 [310, 316] | 1.84 [1.69, 1.96] | 43.4 [43.0, 43.9] | 1708 | 4614 / 210 / 9 | – | nan |  | 1153 | True |
| TIC220397947.01_pg | A | 76.8 [76.8, 76.8] | 0.45 [0.44, 0.46] | 94 [91, 97] | 315 [310, 320] | 1.00 | 10.43 [10.10, 10.73] | 1.00 [1.00, 1.00] | 1.00 | 311 [309, 314] | 0.33 [0.33, 0.34] | 110.1 [108.9, 111.1] | 1591 | 13275 / 138 / 1 | – | nan |  | 795 | True |
| TIC178938417.01_pg | A | 2742.8 [2739.4, 2745.8] | 0.62 [0.62, 0.62] | 53 [53, 53] | 62 [62, 62] | 0.98 | 2.47 [1.91, 3.20] | 0.71 [0.68, 0.76] | 0.99 | 1209 [1125, 1317] | 26.52 [26.47, 26.58] | 13.1 [12.3, 14.4] | 1574 | 1 / 795649 / 1424 | – | nan | beyond_gaia_baseline | 319 | False |
| TIC427240420.01_pg | A | 322.6 [322.5, 322.7] | 0.28 [0.26, 0.29] | 89 [89, 90] | 161 [161, 162] | 1.00 | 0.18 [0.16, 0.20] | 0.12 [0.11, 0.13] | 0.00 | 95 [93, 96] | 2.10 [2.08, 2.12] | 6.9 [6.8, 7.0] | 1564 | 8120 / 10441 / 28 | – | nan |  | 1443 | True |
| TIC164557531.01_pg | A | 1171.3 [1170.2, 1172.4] | 0.08 [0.07, 0.09] | 113 [113, 113] | 360 [359, 360] | 1.00 | 0.66 [0.56, 0.80] | 0.03 [0.02, 0.03] | 0.00 | 358 [356, 360] | 1.51 [1.50, 1.51] | 6.7 [6.7, 6.7] | 1557 | 47941 / 61094 / 104 | 24 [18, 31] | nan |  | 1417 | True |
| TIC242944454.01_pg | A | 752.7 [749.0, 759.4] | 0.44 [0.39, 0.49] | 90 [84, 98] | 221 [73, 255] | 0.51 | 16.62 [14.19, 18.99] | 1.00 [1.00, 1.00] | 1.00 | 1676 [1554, 1790] | 1.94 [1.60, 2.24] | 59.0 [57.5, 60.7] | 1495 | 10267 / -21 / 60 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 380 | False |
| TIC373915220.01_pg | A | 2435.4 [2426.7, 2444.8] | 0.33 [0.32, 0.34] | 119 [118, 120] | 270 [269, 271] | 1.00 | 1.28 [1.13, 1.37] | 0.11 [0.10, 0.12] | 0.08 | 871 [863, 879] | 3.20 [3.16, 3.24] | 8.8 [8.6, 8.9] | 1483 | 23574 / 11319 / 93 | – | nan | beyond_gaia_baseline | 1093 | True |
| TIC115275539.01_gaia | G | 3384.8 [3325.4, 3461.0] | 0.32 [0.31, 0.33] | 61 [61, 62] | 148 [148, 148] | 1.00 | 1.36 [1.31, 1.39] | 0.01 [0.00, 0.02] | 0.00 | 1715 [1676, 1754] | 6.32 [6.21, 6.44] | 11.6 [11.5, 11.8] | 1456 | 1 / 147984 / 49836 | – | nan | beyond_gaia_baseline | 1047 | True |
| TIC115275539.01_pg | A | 3359.1 [3284.8, 3406.2] | 0.31 [0.30, 0.32] | 61 [61, 62] | 148 [148, 148] | 1.00 | 1.36 [1.29, 1.39] | 0.01 [0.00, 0.02] | 0.00 | 1704 [1659, 1735] | 6.28 [6.15, 6.34] | 11.6 [11.5, 11.8] | 1456 | 1 / 148157 / 49721 | – | nan | beyond_gaia_baseline | 850 | True |
| TIC270507305.01_pg | A | 1370.0 [1367.0, 1372.9] | 0.38 [0.38, 0.39] | 84 [83, 84] | 322 [322, 322] | 1.00 | 1.28 [1.22, 1.34] | 0.00 [0.00, 0.01] | 0.00 | 738 [735, 743] | 4.27 [4.26, 4.28] | 13.1 [13.0, 13.2] | 1442 | 3834 / 316577 / 471 | – | nan |  | 1318 | True |
| TIC77557473.01_gaia | G | 2166.9 [2106.7, 2254.3] | 0.47 [0.45, 0.48] | 13 [8, 16] | 1 [353, 6] | 1.00 | 0.55 [0.41, 0.89] | 0.08 [0.03, 0.30] | 0.12 | 119 [116, 121] | 7.94 [7.79, 8.20] | 1.5 [1.5, 1.5] | 1436 | 6785 / 36304 / 18 | – | nan | e_grid_edge;alias_ambiguous | 331 | False |
| TIC154511165.01_gaia | G | 2884.7 [2861.9, 2926.7] | 0.48 [0.40, 0.55] | 13 [11, 19] | 36 [23, 48] | 1.00 | 2.00 [1.26, 2.67] | 0.69 [0.11, 0.77] | 0.76 | 315 [300, 336] | 1.88 [1.78, 2.05] | 3.0 [2.9, 3.1] | 1393 | 4383 / 3393 / 0 | – | nan | beyond_gaia_baseline | 400 | False |
| TIC219373406.01_pg | A | 1792.4 [1783.5, 1800.5] | 0.94 [0.93, 0.95] | 117 [108, 125] | 344 [330, 357] | 1.00 | 0.38 [0.31, 0.47] | 0.04 [0.03, 0.05] | 0.00 | 174 [170, 177] | 0.49 [0.45, 0.55] | 7.8 [6.9, 8.5] | 1373 | 3484 / 98 / 1 | – | nan | e_grid_edge;alias_ambiguous | 532 | False |
| TIC7849727.01_pg | A | 245.3 [245.1, 245.5] | 0.40 [0.37, 0.43] | 77 [74, 80] | 241 [237, 245] | 1.00 | 0.34 [0.32, 0.35] | 0.01 [0.00, 0.01] | 0.00 | 54 [54, 55] | 0.28 [0.26, 0.29] | 5.7 [5.5, 5.9] | 1340 | 8267 / 441 / 0 | – | nan | alias_ambiguous | 1251 | True |
| TIC231922417.01_pg | A | 66.9 [66.8, 66.9] | 0.00 [0.00, 0.01] | 76 [71, 83] | 112 [108, 115] | 1.00 | 2.22 [2.02, 2.42] | 0.72 [0.70, 0.73] | 0.89 | 115 [113, 118] | 0.27 [0.25, 0.28] | 37.7 [36.8, 38.4] | 1310 | 3331 / 304 / 105452 | – | nan | alias_ambiguous | 650 | True |
| TIC154511165.01_pg | A | 2250.3 [2194.3, 2313.4] | 0.26 [0.25, 0.28] | 48 [47, 50] | 198 [194, 202] | 1.00 | 0.71 [0.57, 0.88] | 0.02 [0.01, 0.04] | 0.00 | 393 [362, 433] | 1.21 [1.14, 1.29] | 4.1 [3.8, 4.4] | 1308 | 3249 / 11411 / 0 | – | nan | beyond_gaia_baseline | 1280 | True |
| TIC193822785.01_pg | A | 545.7 [545.5, 546.1] | 0.34 [0.33, 0.34] | 80 [79, 80] | 228 [228, 229] | 1.00 | 0.91 [0.87, 0.95] | 0.01 [0.00, 0.02] | 0.00 | 345 [341, 351] | 2.61 [2.60, 2.62] | 15.5 [15.3, 15.8] | 1269 | 2366 / 97371 / 899 | – | nan |  | 1507 | True |
| TIC418292424.01_pg | A | 1356.9 [1355.3, 1358.9] | 0.50 [0.50, 0.51] | 87 [86, 87] | 215 [215, 215] | 1.00 | 1.13 [0.95, 1.36] | 0.03 [0.03, 0.04] | 0.00 | 465 [461, 470] | 4.34 [4.31, 4.36] | 8.7 [8.5, 8.8] | 1266 | 23044 / 68092 / 3466 | 6 [3, 10] | nan |  | 1480 | True |
| TIC198416591.01_pg | A | 1115.1 [1107.8, 1123.2] | 0.74 [0.70, 0.79] | 132 [129, 135] | 28 [25, 32] | 1.00 | 0.24 [0.20, 0.30] | 0.01 [0.00, 0.02] | 0.00 | 90 [87, 92] | 3.04 [2.82, 3.28] | 3.3 [2.9, 3.9] | 1261 | 1377 / 1227 / 1 | – | nan | e_grid_edge | 818 | True |
| TIC388602832.01_gaia | G | 2104.2 [2097.6, 2111.2] | 0.87 [0.86, 0.88] | 153 [149, 159] | 279 [276, 282] | 1.00 | 1.17 [0.93, 1.66] | 0.14 [0.09, 0.58] | 0.21 | 347 [340, 354] | 5.24 [5.03, 5.45] | 7.6 [7.2, 8.0] | 1255 | 4534 / 9446 / 13 | – | nan | e_grid_edge;alias_ambiguous | 443 | False |
| TIC138971570.01_pg | A | 1358.8 [1356.5, 1361.0] | 0.08 [0.07, 0.09] | 109 [109, 110] | 180 [180, 181] | 1.00 | 1.18 [1.02, 1.32] | 0.12 [0.11, 0.13] | 0.04 | 624 [617, 630] | 1.17 [1.17, 1.18] | 10.0 [9.9, 10.2] | 1236 | 186310 / 41933 / 0 | – | nan | alias_ambiguous | 1057 | True |
| TIC353650675.01_pg | A | 1214.1 [1213.1, 1215.2] | 0.40 [0.39, 0.40] | 132 [131, 132] | 203 [203, 204] | 1.00 | 0.50 [0.47, 0.53] | 0.04 [0.04, 0.04] | 0.00 | 273 [270, 275] | 3.61 [3.61, 3.62] | 5.4 [5.4, 5.5] | 1214 | 10958 / 297091 / 2 | – | nan | alias_ambiguous | 1587 | True |
| TIC237069277.01_gaia | G | 2318.2 [2289.4, 2354.3] | 0.71 [0.70, 0.72] | 70 [70, 71] | 274 [273, 274] | 1.00 | 1.01 [0.86, 1.25] | 0.02 [0.01, 0.04] | 0.00 | 563 [532, 607] | 2.66 [2.64, 2.69] | 8.7 [8.3, 9.3] | 1211 | 8081 / 36550 / 12 | 39 [35, 43] | nan | e_grid_edge;alias_ambiguous | 1241 | True |
| TIC237234024.01_pg | A | 172.2 [172.1, 172.3] | 0.25 [0.22, 0.28] | 92 [90, 93] | 37 [36, 39] | 1.00 | 0.99 [0.86, 1.18] | 0.33 [0.28, 0.65] | 0.48 | 174 [171, 177] | 0.36 [0.35, 0.38] | 23.5 [22.9, 24.1] | 1190 | 2986 / 1103 / 3 | – | nan |  | 1516 | True |
| TIC300972613.01_gaia | G | 6579.7 [6183.4, 6991.4] | 0.64 [0.62, 0.66] | 97 [97, 97] | 180 [180, 180] | 1.00 | 1.17 [0.96, 1.32] | 0.04 [0.02, 0.07] | 0.01 | 1804 [1661, 1913] | 27.09 [25.81, 28.28] | 9.1 [8.6, 9.5] | 1170 | 590 / 432277 / 523 | – | nan | beyond_gaia_baseline | 525 | False |
| TIC150361911.01_pg | A | 594.1 [591.9, 597.0] | 0.74 [0.68, 0.80] | 81 [48, 114] | 82 [33, 134] | 0.84 | 1.21 [0.90, 1.71] | 0.31 [0.10, 0.60] | 0.42 | 239 [234, 244] | 0.39 [0.13, 0.71] | 18.2 [15.0, 23.1] | 1161 | 3351 / 4 / 1 | – | i |  | 365 | False |
| TIC164784457.01_pg | A | 106.9 [106.8, 106.9] | 0.12 [0.09, 0.15] | 80 [78, 82] | 195 [193, 198] | 1.00 | 1.00 [0.84, 1.22] | 0.07 [0.06, 0.08] | 0.00 | 94 [93, 96] | 0.19 [0.18, 0.19] | 19.5 [19.1, 19.8] | 1141 | 3867 / 739 / 51 | – | nan |  | 1463 | True |
| TIC77557473.01_pg | A | 1259.5 [1238.9, 1292.2] | 0.74 [0.62, 0.84] | 13 [10, 18] | 185 [162, 206] | 1.00 | 1.73 [1.18, 2.52] | 0.94 [0.25, 0.99] | 0.81 | 154 [146, 165] | 7.91 [6.89, 9.05] | 5.5 [4.2, 8.6] | 1140 | 6810 / 95 / 0 | – | nan | e_grid_edge;alias_ambiguous | 319 | False |
| TIC289166536.01_pg | A | 870.2 [862.3, 879.2] | 0.35 [0.28, 0.43] | 153 [145, 159] | 25 [17, 32] | 1.00 | 1.35 [0.99, 1.96] | 0.24 [0.11, 0.65] | 0.48 | 225 [214, 235] | 1.08 [1.01, 1.15] | 6.4 [5.8, 7.2] | 1134 | 2305 / 701 / – | – | nan |  | 542 | False |
| TIC261746657.01_pg | A | 396.7 [396.5, 396.9] | 0.65 [0.63, 0.67] | 125 [124, 126] | 341 [340, 343] | 1.00 | 0.86 [0.72, 1.04] | 0.06 [0.05, 0.07] | 0.00 | 137 [135, 139] | 0.96 [0.95, 0.98] | 12.5 [12.0, 13.1] | 1122 | 5301 / 12998 / 26 | – | nan | e_grid_edge;alias_ambiguous | 1482 | True |
| TIC383722507.01_gaia | G | 655.5 [654.5, 656.7] | 0.22 [0.19, 0.24] | 116 [115, 117] | 25 [24, 27] | 1.00 | 0.60 [0.50, 0.72] | 0.00 [0.00, 0.01] | 0.00 | 180 [176, 184] | 0.47 [0.47, 0.48] | 6.3 [6.2, 6.4] | 1115 | 5832 / 7262 / 0 | – | nan |  | 1328 | True |
| TIC207174531.01_pg | A | 2855.6 [2634.0, 2976.2] | 0.74 [0.64, 0.83] | 97 [84, 109] | 86 [70, 101] | 1.00 | 0.30 [0.24, 0.39] | 0.04 [0.03, 0.05] | 0.00 | 249 [224, 279] | 0.70 [0.62, 0.82] | 3.3 [2.7, 4.2] | 1112 | 2821 / 146 / 0 | – | nan | beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | 473 | False |
| TIC123625970.01_gaia | G | 1721.2 [1716.6, 1730.7] | 0.57 [0.56, 0.58] | 41 [40, 41] | 19 [18, 19] | 1.00 | 1.89 [1.30, 2.23] | 0.86 [0.03, 0.92] | 0.65 | 607 [518, 633] | 7.91 [7.88, 7.95] | 11.1 [9.2, 11.7] | 1072 | 811 / 191112 / 1226 | – | nan | beyond_gaia_baseline | 711 | True |
| TIC120251815.01_pg | A | 570.2 [568.3, 572.4] | 0.69 [0.63, 0.75] | 89 [65, 114] | 160 [80, 237] | 0.72 | 1.53 [1.20, 1.93] | 0.39 [0.33, 0.44] | 0.52 | 289 [284, 294] | 0.06 [0.02, 0.13] | 19.8 [17.2, 24.0] | 1070 | 13331 / 1 / 1 | 54 [29, 78] | i | alias_ambiguous | 469 | False |
| TIC388602832.01_pg | A | 1323.9 [1299.3, 1369.7] | 0.80 [0.76, 0.83] | 132 [124, 146] | 101 [85, 120] | 1.00 | 0.64 [0.50, 0.86] | 0.06 [0.02, 0.14] | 0.02 | 245 [238, 255] | 3.22 [2.79, 3.69] | 7.1 [6.5, 7.8] | 1061 | 4550 / 108 / 1 | – | nan | e_grid_edge;alias_ambiguous | 487 | False |
| TIC376963666.01_pg | A | 935.9 [935.1, 936.8] | 0.92 [0.92, 0.92] | 58 [44, 92] | 177 [166, 205] | 1.00 | 1.67 [1.41, 2.45] | 0.47 [0.23, 0.55] | 0.54 | 268 [264, 272] | 0.53 [0.45, 0.61] | 29.8 [29.3, 30.4] | 1028 | 7768 / 71 / 0 | – | i | e_grid_edge;alias_ambiguous | 314 | False |
| TIC7851729.01_pg | A | 1108.3 [1101.8, 1115.1] | 0.33 [0.27, 0.38] | 90 [86, 93] | 317 [313, 321] | 1.00 | 0.79 [0.68, 0.91] | 0.16 [0.14, 0.18] | 0.00 | 405 [389, 428] | 0.46 [0.43, 0.50] | 8.5 [8.0, 9.1] | 1021 | 5721 / 222 / 2 | – | nan | alias_ambiguous | 1302 | True |
| TIC60479151.01_gaia | G | 182.5 [182.5, 182.6] | 0.65 [0.65, 0.66] | 76 [76, 77] | 249 [249, 250] | 1.00 | 2.74 [2.20, 3.51] | 0.94 [0.88, 0.98] | 0.96 | 261 [231, 292] | 1.36 [1.35, 1.37] | 46.0 [41.0, 51.9] | 1010 | 38 / 26996 / 9536 | – | nan | gaia_scan_alias | 721 | True |
| TIC269762258.01_pg | A | 434.1 [433.8, 434.4] | 0.38 [0.37, 0.40] | 153 [151, 155] | 214 [213, 216] | 1.00 | 0.54 [0.46, 0.66] | 0.24 [0.19, 0.69] | 0.42 | 112 [109, 114] | 2.43 [2.40, 2.45] | 6.5 [6.4, 6.7] | 1002 | 1920 / 21165 / 0 | – | nan |  | 1328 | True |
| TIC139703005.01_pg | A | 761.8 [760.9, 762.7] | 0.20 [0.18, 0.21] | 72 [71, 72] | 243 [243, 244] | 1.00 | 0.80 [0.66, 0.96] | 0.10 [0.09, 0.11] | 0.00 | 321 [312, 328] | 2.65 [2.63, 2.66] | 9.5 [9.3, 9.7] | 996 | 2731 / 63491 / 5 | – | nan | alias_ambiguous | 1451 | True |
| TIC247205466.01_pg | A | 3803.4 [3703.9, 3873.0] | 0.35 [0.34, 0.36] | 102 [101, 102] | 145 [144, 145] | 1.00 | 2.02 [1.70, 2.35] | 0.89 [0.82, 0.95] | 0.87 | 1891 [1765, 2050] | 15.38 [14.98, 15.66] | 11.6 [11.0, 12.5] | 992 | 707 / 350675 / 5164 | – | nan | beyond_gaia_baseline | 520 | False |
| TIC247205466.01_gaia | G | 3926.1 [3751.9, 4169.5] | 0.36 [0.35, 0.38] | 102 [101, 102] | 145 [144, 145] | 1.00 | 2.41 [1.82, 3.46] | 0.93 [0.83, 0.98] | 0.90 | 2122 [1829, 2675] | 15.83 [15.19, 16.73] | 12.6 [11.3, 15.2] | 992 | 707 / 351385 / 5132 | – | nan | beyond_gaia_baseline | 429 | False |
| TIC76989773.01_pg | A | 1195.9 [1195.3, 1196.5] | 0.19 [0.18, 0.19] | 94 [94, 94] | 358 [358, 358] | 1.00 | 0.84 [0.81, 0.87] | 0.03 [0.02, 0.04] | 0.00 | 641 [629, 651] | 11.30 [11.29, 11.30] | 12.1 [11.8, 12.3] | 990 | 3072 / 1572729 / 3836 | – | nan | alias_ambiguous | 1480 | True |
| TIC8673277.01_pg | A | 457.2 [456.4, 458.0] | 0.30 [0.27, 0.32] | 106 [105, 108] | 307 [306, 308] | 1.00 | 1.72 [1.46, 2.05] | 0.58 [0.52, 0.62] | 0.91 | 371 [360, 383] | 1.83 [1.80, 1.85] | 19.2 [18.8, 19.9] | 974 | 2115 / 5442 / 14 | – | nan |  | 1494 | True |
| TIC174157888.01_pg | A | 325.1 [324.5, 325.7] | 0.50 [0.48, 0.53] | 82 [81, 83] | 316 [315, 317] | 1.00 | 0.75 [0.64, 0.89] | 0.02 [0.01, 0.03] | 0.00 | 170 [166, 174] | 1.04 [1.01, 1.07] | 13.3 [12.8, 13.7] | 946 | 7883 / 5042 / 1 | – | nan | alias_ambiguous | 1533 | True |
| TIC394179296.01_pg | A | 654.1 [653.0, 655.4] | 0.05 [0.02, 0.09] | 77 [76, 78] | 191 [189, 192] | 1.00 | 0.57 [0.49, 0.69] | 0.00 [0.00, 0.01] | 0.00 | 198 [193, 202] | 0.55 [0.54, 0.56] | 6.6 [6.5, 6.7] | 945 | 1757 / 2205 / 0 | – | nan |  | 1281 | True |
| TIC55753802.01_pg | A | 2194.9 [2177.6, 2219.9] | 0.62 [0.62, 0.63] | 19 [16, 21] | 187 [179, 194] | 1.00 | 0.67 [0.54, 0.90] | 0.07 [0.05, 0.11] | 0.00 | 143 [139, 147] | 3.21 [3.17, 3.25] | 2.2 [2.1, 2.3] | 934 | 1484 / 65286 / 1 | – | nan | beyond_gaia_baseline;alias_ambiguous | 461 | False |
| TIC333127661.01_pg | A | 1971.9 [1958.7, 1986.5] | 0.16 [0.15, 0.17] | 104 [104, 104] | 337 [337, 338] | 1.00 | 0.70 [0.59, 0.83] | 0.02 [0.01, 0.03] | 0.00 | 521 [509, 532] | 3.47 [3.44, 3.51] | 5.8 [5.7, 6.0] | 930 | 2665 / 141667 / 47 | 44 [41, 47] | nan | beyond_gaia_baseline | 1587 | True |
| TIC418720347.01_pg | A | 3300.6 [3227.4, 3347.8] | 0.20 [0.16, 0.26] | 94 [92, 96] | 306 [299, 311] | 1.00 | 0.21 [0.17, 0.26] | 0.03 [0.01, 0.04] | 0.00 | 284 [278, 289] | 1.78 [1.46, 2.22] | 1.9 [1.9, 2.0] | 899 | 16248 / 159 / – | – | nan | beyond_gaia_baseline;alias_ambiguous | 795 | True |
| TIC231010756.01_pg | A | 2286.5 [2277.6, 2294.6] | 0.59 [0.59, 0.60] | 81 [81, 81] | 105 [105, 105] | 1.00 | 0.36 [0.34, 0.39] | 0.01 [0.01, 0.01] | 0.00 | 428 [421, 435] | 17.92 [17.74, 18.12] | 5.1 [5.1, 5.2] | 885 | 20763 / 77187 / 4 | 38 [34, 42] | nan | beyond_gaia_baseline;alias_ambiguous | 1453 | True |
| TIC231010756.01_gaia | G | 2287.9 [2278.3, 2296.0] | 0.59 [0.59, 0.60] | 81 [81, 81] | 105 [105, 105] | 1.00 | 0.37 [0.34, 0.39] | 0.01 [0.01, 0.01] | 0.00 | 427 [421, 434] | 17.94 [17.75, 18.13] | 5.1 [5.1, 5.2] | 885 | 20761 / 77201 / 4 | 39 [35, 43] | nan | beyond_gaia_baseline;alias_ambiguous | 1613 | True |
| TIC49671442.01_pg | A | 2087.4 [2085.0, 2091.0] | 0.20 [0.20, 0.21] | 66 [66, 66] | 129 [309, 129] | 0.50 | 0.48 [0.46, 0.50] | 0.00 [0.00, 0.01] | 0.00 | 366 [361, 375] | 5.90 [5.88, 5.91] | 3.9 [3.9, 4.0] | 883 | – / 578538 / 791 | – | nan | longer_than_data;beyond_gaia_baseline | 293 | False |
| TIC332488398.01_pg | A | 1359.7 [1352.4, 1367.5] | 0.51 [0.49, 0.54] | 85 [83, 87] | 181 [180, 183] | 1.00 | 0.50 [0.45, 0.55] | 0.00 [0.00, 0.01] | 0.00 | 520 [502, 539] | 10.74 [10.45, 11.02] | 9.9 [9.4, 10.4] | 873 | 24942 / 1810 / 456 | – | nan | alias_ambiguous | 1168 | True |
| TIC219843981.01_pg | A | 640.7 [635.8, 644.7] | 0.67 [0.62, 0.75] | 77 [74, 80] | 83 [81, 85] | 1.00 | 1.07 [0.94, 1.34] | 0.52 [0.32, 0.61] | 0.54 | 397 [378, 430] | 1.43 [1.37, 1.52] | 19.4 [16.9, 25.2] | 872 | 6128 / 2503 / 3 | – | nan | alias_ambiguous | 548 | False |
| TIC128721058.01_pg | A | 1316.5 [1312.4, 1320.5] | 0.33 [0.32, 0.34] | 158 [157, 160] | 120 [111, 294] | 0.51 | 0.49 [0.45, 0.55] | 0.01 [0.00, 0.01] | 0.00 | 104 [97, 110] | 2.54 [2.52, 2.56] | 1.9 [1.7, 2.0] | 860 | – / 65295 / 63 | – | nan |  | 276 | False |
| TIC371738956.01_pg | A | 1441.2 [1433.3, 1450.3] | 0.87 [0.82, 0.90] | 100 [99, 101] | 270 [269, 271] | 1.00 | 1.36 [1.27, 1.82] | 0.05 [0.01, 0.86] | 0.26 | 580 [565, 615] | 3.75 [3.48, 4.06] | 27.1 [22.7, 31.5] | 848 | 2037 / 14061 / – | – | nan | alias_ambiguous | 447 | False |
| TIC99013269.01_pg | A | 603.8 [603.6, 604.1] | 0.47 [0.47, 0.48] | 93 [92, 93] | 268 [268, 269] | 1.00 | 1.39 [1.38, 1.40] | 0.26 [0.26, 0.27] | 0.00 | 724 [722, 726] | 1.20 [1.19, 1.21] | 29.7 [29.6, 29.8] | 838 | 1 / 17550 / 172682 | – | nan |  | 1187 | True |
| TIC265613590.01_pg | A | 793.9 [793.7, 794.1] | 0.24 [0.24, 0.24] | 92 [92, 92] | 106 [106, 106] | 1.00 | 1.14 [0.99, 1.31] | 0.01 [0.00, 0.03] | 0.00 | 416 [405, 438] | 11.49 [11.48, 11.50] | 12.1 [11.7, 12.7] | 836 | 76 / 840263 / 8214 | 7 [6, 10] | nan |  | 927 | True |
| TIC27654882.01_gaia | G | 2381.2 [2372.9, 2389.3] | 0.39 [0.38, 0.41] | 74 [74, 75] | 342 [342, 343] | 1.00 | 0.83 [0.78, 0.89] | 0.17 [0.16, 0.18] | 0.00 | 702 [691, 713] | 2.37 [2.35, 2.38] | 7.6 [7.5, 7.8] | 822 | 7120 / 32309 / 1 | – | nan | beyond_gaia_baseline | 1459 | True |
| TIC27654882.01_pg | A | 2381.4 [2373.5, 2389.0] | 0.39 [0.38, 0.41] | 74 [73, 75] | 343 [342, 343] | 1.00 | 0.83 [0.79, 0.88] | 0.17 [0.16, 0.18] | 0.00 | 703 [692, 714] | 2.37 [2.35, 2.38] | 7.6 [7.5, 7.8] | 822 | 7120 / 32304 / 1 | – | nan | beyond_gaia_baseline | 1572 | True |
| TIC469979014.01_gaia | G | 2044.2 [2019.3, 2070.3] | 0.35 [0.31, 0.38] | 78 [77, 79] | 31 [30, 32] | 1.00 | 1.10 [0.92, 1.27] | 0.02 [0.01, 0.03] | 0.00 | 636 [623, 649] | 0.75 [0.74, 0.77] | 7.6 [7.3, 7.9] | 822 | 8253 / 4269 / 4 | – | nan | beyond_gaia_baseline;alias_ambiguous | 1527 | True |
| TIC469979014.01_pg | A | 2040.2 [2015.0, 2067.1] | 0.35 [0.32, 0.39] | 78 [77, 79] | 31 [30, 32] | 1.00 | 1.11 [0.96, 1.27] | 0.02 [0.01, 0.03] | 0.00 | 637 [625, 651] | 0.75 [0.74, 0.77] | 7.7 [7.3, 8.0] | 822 | 8252 / 4269 / 4 | – | nan | beyond_gaia_baseline;alias_ambiguous | 1358 | True |
| TIC24972851.01_pg | A | 1381.5 [1379.1, 1383.5] | 0.27 [0.26, 0.28] | 51 [51, 52] | 156 [155, 156] | 1.00 | 0.96 [0.81, 1.16] | 0.09 [0.08, 0.11] | 0.00 | 392 [376, 410] | 2.43 [2.42, 2.44] | 6.6 [6.3, 6.9] | 819 | 681 / 85840 / 1 | – | nan |  | 1541 | True |
| TIC272609309.01_pg | A | 479.4 [479.1, 479.8] | 0.15 [0.12, 0.17] | 124 [123, 125] | 25 [24, 26] | 1.00 | 0.81 [0.67, 0.99] | 0.02 [0.02, 0.03] | 0.00 | 180 [175, 184] | 0.61 [0.60, 0.62] | 8.3 [8.1, 8.6] | 819 | 2122 / 8891 / 1 | – | nan |  | 1612 | True |
| TIC366972961.01_pg | A | 1445.2 [1443.0, 1447.9] | 0.21 [0.20, 0.22] | 144 [144, 145] | 274 [273, 275] | 1.00 | 0.91 [0.85, 0.96] | 0.00 [0.00, 0.01] | 0.00 | 291 [286, 296] | 1.80 [1.79, 1.81] | 4.5 [4.4, 4.6] | 818 | 1501 / 97317 / 3 | – | nan |  | 1343 | True |
| TIC48476907.01_pg | A | 776.3 [775.7, 776.7] | 0.71 [0.70, 0.72] | 168 [166, 172] | 229 [222, 47] | 0.52 | 0.76 [0.73, 0.80] | 0.01 [0.00, 0.01] | 0.00 | 45 [31, 52] | 2.39 [2.37, 2.41] | 2.5 [1.7, 2.9] | 818 | – / 184202 / 57 | – | nan |  | 291 | False |
| TIC415345299.01_pg | A | 908.9 [908.5, 909.2] | 0.09 [0.08, 0.09] | 53 [53, 53] | 186 [186, 186] | 1.00 | 0.37 [0.30, 0.46] | 0.02 [0.00, 0.05] | 0.00 | 213 [200, 234] | 5.30 [5.30, 5.31] | 5.1 [4.8, 5.7] | 816 | 2 / 975961 / 335 | – | nan |  | 593 | False |
| TIC172193428.01_pg | A | 929.2 [928.8, 929.7] | 0.40 [0.40, 0.41] | 100 [100, 100] | 166 [166, 166] | 0.85 | 1.38 [1.36, 1.39] | 0.01 [0.00, 0.02] | 0.00 | 537 [531, 551] | 5.32 [5.31, 5.33] | 14.8 [14.6, 15.2] | 814 | -18 / 471565 / 1376 | – | nan |  | 307 | False |
| TIC356001283.01_pg | A | 1013.8 [1010.5, 1017.3] | 0.28 [0.26, 0.32] | 113 [112, 115] | 276 [275, 277] | 1.00 | 0.40 [0.33, 0.48] | 0.01 [0.00, 0.01] | 0.00 | 236 [230, 243] | 2.45 [2.42, 2.48] | 5.3 [5.2, 5.5] | 789 | 2354 / 8046 / 1 | – | nan |  | 1309 | True |
| TIC197886566.01_gaia | G | 2369.5 [2334.0, 2414.1] | 0.19 [0.18, 0.20] | 104 [103, 104] | 204 [204, 204] | 1.00 | 1.16 [1.13, 1.20] | 0.00 [0.00, 0.01] | 0.00 | 1002 [987, 1017] | 9.44 [9.32, 9.57] | 9.5 [9.5, 9.6] | 784 | 369 / 128177 / 3467 | – | nan | beyond_gaia_baseline | 1282 | True |
| TIC229804573.01_pg | A | 723.9 [723.6, 724.2] | 0.20 [0.20, 0.21] | 70 [70, 70] | 299 [298, 299] | 1.00 | 1.13 [0.98, 1.31] | 0.01 [0.00, 0.02] | 0.00 | 382 [375, 395] | 12.46 [12.42, 12.50] | 11.8 [11.6, 12.2] | 778 | 179 / 551207 / 1255 | – | nan |  | 1005 | True |
| TIC166773165.01_pg | A | 2280.2 [2266.4, 2293.6] | 0.06 [0.04, 0.09] | 79 [79, 80] | 23 [22, 23] | 1.00 | 0.45 [0.37, 0.56] | 0.00 [0.00, 0.00] | 0.00 | 277 [272, 284] | 2.38 [2.35, 2.41] | 2.7 [2.6, 2.7] | 766 | 4630 / 14677 / 830 | 35 [31, 39] | nan | beyond_gaia_baseline | 1186 | True |
| TIC140493525.01_gaia | G | 524.2 [523.2, 525.2] | 0.59 [0.55, 0.63] | 97 [94, 100] | 182 [178, 185] | 1.00 | 1.06 [0.89, 1.25] | 0.29 [0.23, 0.58] | 0.44 | 315 [302, 330] | 1.44 [1.36, 1.53] | 18.0 [17.2, 19.0] | 762 | 2347 / 442 / 1 | – | nan | alias_ambiguous | 1459 | True |
| TIC123625970.01_pg | A | 2315.0 [2309.0, 2327.9] | 0.18 [0.16, 0.22] | 20 [15, 24] | 353 [338, 360] | 0.92 | 4.71 [1.33, 10.87] | 0.96 [0.01, 0.99] | 0.59 | 645 [475, 812] | 10.64 [10.33, 10.96] | 6.3 [4.6, 7.9] | 756 | 762 / 3135 / 140 | – | nan | beyond_gaia_baseline | 286 | False |
| TIC298246821.01_pg | A | 468.6 [461.5, 474.2] | 0.82 [0.73, 0.87] | 89 [73, 107] | 4 [320, 45] | 0.94 | 0.23 [0.19, 0.28] | 0.05 [0.02, 0.06] | 0.00 | 71 [64, 76] | 0.79 [0.68, 0.97] | 7.2 [5.7, 9.7] | 752 | 7130 / 1 / 0 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 350 | False |
| TIC316317026.01_pg | A | 1646.3 [1644.0, 1648.5] | 0.11 [0.11, 0.11] | 45 [45, 45] | 218 [218, 218] | 1.00 | 0.85 [0.70, 1.05] | 0.02 [0.00, 0.04] | 0.00 | 360 [344, 397] | 9.76 [9.75, 9.77] | 4.8 [4.6, 5.3] | 744 | 5 / 647915 / 336 | 70 [65, 75] | nan |  | 812 | True |
| TIC121048789.01_gaia | G | 2411.1 [2373.9, 2462.3] | 0.19 [0.18, 0.21] | 97 [97, 97] | 313 [313, 313] | 1.00 | 1.36 [1.15, 1.99] | 0.08 [0.01, 0.93] | 0.45 | 1168 [1037, 1395] | 19.87 [19.30, 20.41] | 10.9 [9.5, 13.1] | 708 | 32 / 31030 / 13494 | – | nan | alias_ambiguous | 509 | False |
| TIC264508409.01_pg | A | 547.7 [547.2, 548.1] | 0.25 [0.24, 0.26] | 154 [153, 154] | 300 [299, 301] | 1.00 | 1.38 [1.36, 1.40] | 0.00 [0.00, 0.01] | 0.00 | 208 [202, 216] | 1.09 [1.09, 1.10] | 8.8 [8.5, 9.1] | 707 | 415 / 38619 / 3022 | – | nan |  | 1058 | True |
| TIC309434176.01_pg | A | 1081.8 [1080.4, 1083.3] | 0.25 [0.23, 0.26] | 95 [95, 96] | 75 [75, 76] | 1.00 | 0.53 [0.45, 0.65] | 0.00 [0.00, 0.00] | 0.00 | 206 [204, 208] | 1.70 [1.68, 1.71] | 4.4 [4.3, 4.5] | 705 | 3636 / 16162 / 123 | 12 [7, 16] | nan | alias_ambiguous | 1256 | True |
| TIC128790976.01_gaia | G | 9099.3 [8492.3, 9827.8] | 0.68 [0.67, 0.70] | 60 [59, 60] | 221 [221, 221] | 1.00 | 1.29 [1.17, 1.37] | 0.02 [0.00, 0.03] | 0.00 | 1659 [1600, 1743] | 65.56 [62.37, 69.27] | 7.3 [7.1, 7.7] | 704 | 2 / 2479987 / 2050 | – | nan | beyond_gaia_baseline | 353 | False |
| TIC197886566.01_pg | A | 2326.2 [2313.1, 2392.3] | 0.18 [0.18, 0.20] | 104 [103, 104] | 204 [204, 204] | 1.00 | 1.74 [1.67, 1.79] | 0.88 [0.87, 0.89] | 1.00 | 1229 [1216, 1254] | 9.28 [9.19, 9.50] | 11.9 [11.7, 11.9] | 703 | 242 / 122670 / 3006 | – | nan | beyond_gaia_baseline | 601 | False |
| TIC357979050.01_pg | A | 2223.7 [2065.6, 2657.5] | 0.38 [0.15, 0.54] | 95 [84, 110] | 153 [146, 161] | 1.00 | 1.34 [1.07, 1.93] | 0.40 [0.35, 0.46] | 0.52 | 919 [847, 1052] | 0.42 [0.33, 0.54] | 10.1 [8.4, 13.2] | 688 | 26751 / 68 / 0 | 14 [6, 27] | nan | beyond_gaia_baseline;alias_ambiguous | 308 | False |
| TIC300972613.01_pg | A | 1785.6 [1778.1, 1792.9] | 0.20 [0.17, 0.22] | 94 [93, 95] | 1 [1, 2] | 1.00 | 0.98 [0.73, 1.21] | 0.00 [0.00, 0.00] | 0.00 | 657 [641, 672] | 10.45 [10.33, 10.55] | 8.3 [8.1, 8.5] | 677 | 415 / 7567 / 135 | – | nan | beyond_gaia_baseline | 1309 | True |
| TIC300560295.01_gaia | G | 2225.9 [2205.2, 2244.2] | 0.12 [0.11, 0.12] | 109 [109, 109] | 94 [93, 94] | 1.00 | 1.51 [1.30, 1.69] | 0.86 [0.09, 0.90] | 0.68 | 1135 [1082, 1167] | 7.63 [7.53, 7.72] | 11.3 [10.7, 11.5] | 676 | 983 / 234377 / 127 | – | nan | beyond_gaia_baseline | 945 | True |
| TIC300560295.01_pg | A | 2225.8 [2203.4, 2244.1] | 0.12 [0.11, 0.12] | 109 [109, 109] | 94 [93, 94] | 1.00 | 1.48 [1.31, 1.67] | 0.87 [0.09, 0.91] | 0.70 | 1136 [1085, 1163] | 7.63 [7.52, 7.72] | 11.3 [10.7, 11.5] | 676 | 973 / 236839 / 127 | – | nan | beyond_gaia_baseline | 940 | True |
| TIC12790306.01_pg | A | 54.7 [54.7, 54.7] | 0.00 [0.00, 0.01] | 75 [73, 77] | 321 [319, 323] | 1.00 | 5.19 [4.57, 5.93] | 0.03 [0.02, 0.04] | 0.00 | 86 [84, 89] | 0.41 [0.39, 0.42] | 34.4 [33.3, 35.6] | 663 | 593 / 935 / 929471 | – | nan |  | 1300 | True |
| TIC143022688.01_pg | A | 2083.3 [2070.9, 2147.3] | 0.84 [0.81, 0.86] | 65 [59, 71] | 273 [264, 294] | 1.00 | 0.22 [0.18, 0.27] | 0.06 [0.04, 0.10] | 0.01 | 259 [247, 328] | 6.03 [5.19, 7.17] | 5.2 [4.8, 6.2] | 662 | 13007 / 52 / 4 | – | nan | beyond_gaia_baseline;alias_ambiguous | 434 | False |
| TIC331947033.01_pg | A | 218.9 [218.8, 219.0] | 0.59 [0.59, 0.60] | 93 [92, 93] | 8 [7, 8] | 0.90 | 1.12 [1.05, 1.28] | 0.01 [0.00, 0.03] | 0.03 | 191 [186, 202] | 2.51 [2.48, 2.53] | 23.6 [23.0, 25.1] | 654 | 2 / 25257 / 5502 | – | nan |  | 303 | False |
| TIC342782002.01_pg | A | 791.7 [789.9, 792.9] | 0.08 [0.06, 0.10] | 72 [72, 73] | 261 [81, 262] | 0.52 | 0.89 [0.79, 1.06] | 0.01 [0.00, 0.01] | 0.00 | 282 [274, 290] | 1.66 [1.65, 1.68] | 7.8 [7.6, 8.0] | 651 | – / 21951 / 907 | – | nan |  | 298 | False |
| TIC367106469.01_pg | A | 1580.9 [1574.6, 1587.1] | 0.38 [0.37, 0.40] | 126 [125, 126] | 240 [239, 241] | 1.00 | 0.33 [0.27, 0.39] | 0.00 [0.00, 0.01] | 0.00 | 204 [200, 208] | 2.68 [2.66, 2.70] | 3.2 [3.2, 3.3] | 651 | 3169 / 41019 / – | – | nan | alias_ambiguous | 1275 | True |
| TIC387107961.01_pg | A | 447.3 [447.0, 447.7] | 0.54 [0.52, 0.56] | 94 [91, 97] | 5 [3, 8] | 1.00 | 1.61 [1.43, 1.85] | 0.65 [0.60, 0.69] | 0.94 | 326 [322, 330] | 0.79 [0.77, 0.82] | 22.5 [21.7, 23.3] | 645 | 6753 / 898 / 1 | – | nan |  | 1392 | True |
| TIC71612483.01_pg | A | 80.8 [80.8, 80.8] | 0.24 [0.22, 0.25] | 86 [85, 86] | 139 [138, 139] | 1.00 | 17.50 [1.40, 19.30] | 1.00 [0.15, 1.00] | 0.83 | 393 [144, 408] | 0.79 [0.78, 0.80] | 111.2 [41.1, 115.3] | 643 | 216 / 9029 / 4142 | – | nan |  | 650 | True |
| TIC93316328.01_pg | A | 422.7 [422.3, 423.0] | 0.32 [0.30, 0.33] | 56 [55, 57] | 162 [161, 163] | 1.00 | 0.31 [0.26, 0.38] | 0.00 [0.00, 0.01] | 0.00 | 100 [98, 103] | 1.44 [1.43, 1.45] | 5.5 [5.4, 5.7] | 640 | 534 / 41787 / 1 | – | nan |  | 1424 | True |
| TIC237105551.01_gaia | G | 9964.3 [9952.0, 9974.8] | 0.70 [0.70, 0.71] | 45 [44, 45] | 72 [252, 73] | 0.56 | 0.83 [0.81, 0.86] | 0.00 [0.00, 0.01] | 0.00 | 1070 [1052, 1092] | 14.85 [14.72, 14.95] | 4.0 [4.0, 4.1] | 639 | – / 326228 / 160 | – | nan | longer_than_data;beyond_gaia_baseline | 310 | False |
| TIC14091704.01_gaia | G | 3943.5 [3894.9, 4002.5] | 0.74 [0.74, 0.74] | 23 [22, 23] | 184 [183, 185] | 1.00 | 3.24 [2.19, 4.55] | 0.99 [0.98, 1.00] | 1.00 | 784 [654, 908] | 12.05 [11.96, 12.15] | 9.3 [7.7, 10.7] | 638 | -4 / 739794 / 364 | – | nan |  | 371 | False |
| TIC82580956.01_pg | A | 1227.8 [1219.4, 1237.7] | 0.47 [0.40, 0.52] | 98 [81, 106] | 270 [251, 298] | 1.00 | 5.20 [4.65, 5.86] | 0.47 [0.41, 0.49] | 0.83 | 977 [945, 1028] | 0.56 [0.39, 0.69] | 21.6 [21.0, 22.4] | 636 | 8098 / 15 / 0 | – | nan | gaia_acceleration;alias_ambiguous | 307 | False |
| TIC470208013.01_gaia | G | 2226.2 [2174.7, 2304.0] | 0.37 [0.34, 0.40] | 124 [121, 126] | 77 [74, 81] | 1.00 | 0.34 [0.28, 0.42] | 0.05 [0.05, 0.06] | 0.00 | 222 [217, 228] | 0.95 [0.93, 1.00] | 2.5 [2.4, 2.5] | 634 | 7531 / 5103 / 1 | 40 [35, 46] | nan | e_grid_edge;alias_ambiguous | 1153 | True |
| TIC281341249.01_pg | A | 943.7 [942.3, 945.9] | 0.83 [0.81, 0.84] | 92 [91, 93] | 334 [333, 335] | 0.97 | 7.47 [6.72, 8.73] | 0.06 [0.05, 0.09] | 0.00 | 657 [615, 723] | 2.36 [2.30, 2.44] | 31.6 [29.3, 35.4] | 630 | 3 / 11461 / 450 | – | nan | e_grid_edge | 294 | False |
| TIC121945407.01_pg | A | 45.5 [45.5, 45.5] | 0.00 [0.00, 0.00] | 94 [93, 95] | 261 [260, 262] | 1.00 | 2.86 [2.26, 3.71] | 0.97 [0.93, 0.99] | 1.00 | 125 [112, 141] | 0.62 [0.62, 0.63] | 59.9 [53.7, 67.7] | 617 | 69 / 6804 / 813788 | – | nan |  | 1150 | True |
| TIC327259175.01_pg | A | 1204.8 [1203.5, 1206.2] | 0.38 [0.37, 0.38] | 58 [58, 59] | 220 [220, 221] | 1.00 | 4.22 [3.66, 5.01] | 0.86 [0.80, 0.92] | 1.00 | 970 [949, 992] | 6.79 [6.77, 6.81] | 19.9 [19.5, 20.4] | 615 | 2231 / 195892 / 425 | – | nan | alias_ambiguous | 1299 | True |
| TIC239022536.01_pg | A | 622.8 [622.6, 623.1] | 0.35 [0.34, 0.36] | 68 [68, 69] | 199 [199, 200] | 1.00 | 1.33 [1.24, 1.38] | 0.06 [0.06, 0.07] | 0.00 | 408 [403, 415] | 4.99 [4.96, 5.01] | 16.1 [15.8, 16.4] | 599 | 6475 / 82641 / 6 | – | nan | alias_ambiguous | 1395 | True |
| TIC470124714.01_pg | A | 761.8 [759.5, 763.9] | 0.14 [0.09, 0.19] | 89 [88, 90] | 154 [153, 156] | 1.00 | 0.92 [0.77, 1.09] | 0.32 [0.28, 0.41] | 0.39 | 388 [374, 402] | 0.80 [0.79, 0.82] | 11.3 [10.8, 11.9] | 597 | 2712 / 2564 / 16 | – | nan |  | 1149 | True |
| TIC294197236.01_pg | A | 1694.2 [1682.8, 1705.4] | 0.53 [0.52, 0.54] | 123 [122, 124] | 98 [97, 99] | 1.00 | 0.67 [0.61, 0.78] | 0.03 [0.01, 0.05] | 0.00 | 342 [315, 387] | 1.87 [1.85, 1.88] | 5.7 [5.2, 6.4] | 596 | 43 / 50847 / 2 | – | nan |  | 1119 | True |
| TIC55339898.01_pg | A | 869.4 [869.1, 869.6] | 0.33 [0.33, 0.34] | 89 [89, 89] | 108 [108, 108] | 1.00 | 2.67 [1.63, 3.83] | 0.94 [0.82, 0.99] | 0.90 | 880 [654, 1064] | 7.30 [7.28, 7.31] | 23.9 [17.8, 28.9] | 585 | 14 / 382754 / 8047 | – | nan |  | 311 | False |
| TIC122070918.01_pg | A | 752.8 [750.3, 755.2] | 0.27 [0.24, 0.30] | 104 [104, 105] | 164 [163, 164] | 1.00 | 0.69 [0.56, 0.81] | 0.00 [0.00, 0.01] | 0.00 | 246 [241, 252] | 0.68 [0.67, 0.69] | 7.6 [7.4, 7.8] | 585 | 716 / 8450 / 3 | – | nan |  | 1417 | True |
| TIC26568753.01_gaia | G | 7050.8 [6928.3, 7172.3] | 0.78 [0.77, 0.79] | 43 [42, 44] | 159 [158, 161] | 0.95 | 1.25 [1.07, 1.34] | 0.02 [0.01, 0.04] | 0.02 | 1216 [1167, 1303] | 5.69 [5.60, 5.77] | 7.6 [7.3, 8.0] | 583 | -10 / 54316 / 32 | – | nan | beyond_gaia_baseline | 307 | False |
| TIC364186087.01_pg | A | 1029.3 [1025.3, 1033.6] | 0.06 [0.02, 0.09] | 94 [93, 96] | 351 [350, 353] | 1.00 | 0.38 [0.32, 0.45] | 0.03 [0.03, 0.05] | 0.00 | 304 [294, 314] | 1.07 [1.05, 1.08] | 6.5 [6.2, 6.7] | 583 | 1106 / 3638 / – | – | nan |  | 1506 | True |
| TIC237105551.01_pg | A | 3896.8 [3893.4, 3898.3] | 0.45 [0.44, 0.46] | 51 [51, 52] | 256 [76, 257] | 0.52 | 1.62 [1.53, 1.74] | 0.99 [0.98, 1.00] | 1.00 | 1659 [1599, 1713] | 7.40 [7.37, 7.44] | 11.0 [10.7, 11.4] | 577 | – / 154084 / 138 | – | nan | longer_than_data;beyond_gaia_baseline | 281 | False |
| TIC165310952.01_pg | A | 2039.0 [2000.0, 2081.5] | 0.41 [0.37, 0.45] | 45 [41, 47] | 167 [165, 170] | 1.00 | 1.87 [1.54, 2.32] | 0.18 [0.16, 0.21] | 0.08 | 587 [559, 615] | 1.27 [1.24, 1.31] | 7.4 [6.8, 8.1] | 576 | 920 / 5006 / 1 | – | nan | beyond_gaia_baseline;gaia_acceleration | 1305 | True |
| TIC76698707.01_pg | A | 144.4 [144.4, 144.5] | 0.26 [0.25, 0.27] | 87 [86, 87] | 208 [207, 209] | 1.00 | 1.28 [1.13, 1.37] | 0.01 [0.00, 0.03] | 0.00 | 172 [168, 178] | 1.10 [1.09, 1.12] | 27.0 [26.4, 28.0] | 573 | 99 / 12412 / 11660 | – | nan |  | 1185 | True |
| TIC143848624.01_pg | A | 1226.0 [1225.3, 1226.7] | 0.41 [0.40, 0.41] | 149 [148, 149] | 188 [187, 189] | 0.85 | 0.82 [0.74, 0.99] | 0.01 [0.00, 0.02] | 0.00 | 196 [189, 209] | 4.24 [4.23, 4.26] | 3.9 [3.8, 4.2] | 566 | 1 / 290839 / 36 | – | nan |  | 282 | False |
| TIC24704862.01_pg | A | 1090.3 [1088.1, 1091.8] | 0.10 [0.09, 0.11] | 90 [90, 90] | 9 [189, 189] | 0.54 | 0.36 [0.34, 0.40] | 0.00 [0.00, 0.01] | 0.00 | 218 [216, 222] | 5.46 [5.43, 5.49] | 4.4 [4.4, 4.5] | 565 | – / 50420 / 1120 | – | nan |  | 289 | False |
| TIC123042728.01_pg | A | 106.0 [106.0, 106.0] | 0.56 [0.53, 0.58] | 77 [76, 79] | 206 [204, 208] | 1.00 | 17.02 [14.83, 18.77] | 0.53 [0.52, 0.53] | 1.00 | 270 [261, 279] | 0.81 [0.78, 0.83] | 80.7 [76.6, 84.4] | 564 | 1090 / 2091 / 11 | – | nan |  | 1169 | True |
| TIC178938437.01_pg | A | 1988.7 [1957.5, 2034.2] | 0.93 [0.91, 0.94] | 105 [82, 122] | 106 [101, 114] | 1.00 | 0.85 [0.71, 1.11] | 0.10 [0.08, 0.14] | 0.01 | 217 [193, 275] | 2.49 [2.25, 2.72] | 14.8 [13.4, 16.6] | 547 | 2555 / 392 / 0 | – | i | beyond_gaia_baseline;alias_ambiguous | 399 | False |
| TIC438071843.01_pg | A | 1345.5 [1341.7, 1350.0] | 0.08 [0.07, 0.08] | 95 [95, 95] | 303 [303, 304] | 1.00 | 1.13 [1.03, 1.23] | 0.02 [0.01, 0.04] | 0.00 | 676 [656, 708] | 2.65 [2.64, 2.66] | 11.0 [10.7, 11.5] | 538 | 317 / 85612 / 381 | – | nan |  | 1344 | True |
| TIC199661915.01_pg | A | 1348.8 [1347.7, 1349.9] | 0.63 [0.63, 0.64] | 107 [107, 107] | 253 [73, 253] | 0.67 | 1.01 [0.97, 1.08] | 0.01 [0.00, 0.01] | 0.00 | 436 [430, 445] | 39.25 [39.14, 39.41] | 10.6 [10.5, 10.8] | 536 | -1 / 556081 / 5540 | – | nan |  | 270 | False |
| TIC252294709.01_pg | A | 3132.4 [3043.1, 3175.6] | 0.31 [0.30, 0.32] | 85 [85, 85] | 143 [143, 143] | 1.00 | 1.32 [1.15, 2.05] | 0.04 [0.01, 0.82] | 0.33 | 1152 [1079, 1600] | 10.58 [10.34, 10.71] | 8.7 [8.1, 11.9] | 535 | 13 / 396655 / 34 | – | nan | beyond_gaia_baseline | 380 | False |
| TIC252294709.01_gaia | G | 3416.3 [3199.7, 3665.5] | 0.35 [0.32, 0.38] | 85 [84, 85] | 143 [143, 143] | 1.00 | 1.32 [1.10, 2.03] | 0.03 [0.01, 0.81] | 0.30 | 1258 [1140, 1641] | 11.34 [10.77, 12.03] | 8.6 [8.0, 11.6] | 535 | 13 / 399870 / 34 | – | nan | beyond_gaia_baseline | 291 | False |
| TIC159636127.01_pg | A | 292.1 [292.0, 292.3] | 0.24 [0.22, 0.25] | 101 [101, 102] | 143 [143, 144] | 0.79 | 0.51 [0.49, 0.56] | 0.01 [0.00, 0.01] | 0.00 | 107 [105, 111] | 2.24 [2.22, 2.26] | 8.5 [8.2, 8.8] | 533 | 0 / 33427 / 6346 | – | nan |  | 308 | False |
| TIC426541180.01_gaia | G | 365.6 [365.4, 365.9] | 0.31 [0.30, 0.32] | 95 [94, 96] | 73 [255, 76] | 0.57 | 0.65 [0.60, 0.71] | 0.00 [0.00, 0.01] | 0.00 | 171 [166, 177] | 1.53 [1.49, 1.56] | 11.0 [10.6, 11.4] | 531 | -5 / 35758 / 518 | 7 [4, 12] | nan | gaia_scan_alias | 305 | False |
| TIC320268279.01_pg | A | 828.8 [827.1, 830.6] | 0.47 [0.45, 0.49] | 115 [114, 116] | 106 [105, 107] | 1.00 | 0.77 [0.63, 0.94] | 0.01 [0.00, 0.03] | 0.00 | 271 [258, 285] | 0.71 [0.70, 0.72] | 8.2 [7.7, 8.7] | 528 | 444 / 8907 / 0 | – | nan |  | 1229 | True |
| TIC140212820.01_pg | A | 434.0 [433.7, 434.3] | 0.38 [0.36, 0.39] | 97 [96, 97] | 76 [76, 77] | 1.00 | 1.30 [1.22, 1.36] | 0.02 [0.01, 0.03] | 0.00 | 344 [335, 355] | 0.80 [0.79, 0.81] | 20.2 [19.5, 20.8] | 525 | 127 / 13939 / 479 | – | nan |  | 1317 | True |
| TIC240911922.01_gaia | G | 2668.9 [2662.3, 2674.9] | 0.47 [0.45, 0.49] | 60 [59, 62] | 64 [247, 69] | 0.52 | 1.32 [1.21, 1.39] | 0.02 [0.01, 0.03] | 0.00 | 991 [926, 1039] | 8.96 [8.65, 9.50] | 9.1 [8.6, 9.6] | 509 | – / 36843 / 574 | – | nan | alias_ambiguous | 277 | False |
| TIC424723563.01_pg | A | 2247.1 [2202.8, 2294.5] | 0.63 [0.58, 0.69] | 131 [123, 139] | 84 [75, 91] | 1.00 | 0.25 [0.21, 0.31] | 0.01 [0.00, 0.01] | 0.00 | 176 [154, 205] | 1.09 [1.00, 1.17] | 2.2 [2.0, 2.5] | 507 | 537 / 239 / 102 | – | nan | e_grid_edge;beyond_gaia_baseline | 973 | True |
| TIC286031430.01_pg | A | 121.1 [121.1, 121.1] | 0.02 [0.01, 0.02] | 83 [82, 83] | 10 [9, 11] | 1.00 | 1.27 [1.16, 1.36] | 0.01 [0.00, 0.02] | 0.00 | 171 [169, 176] | 2.93 [2.90, 2.96] | 30.9 [30.4, 31.7] | 507 | -17 / 8123 / 707298 | – | nan |  | 1006 | True |
| TIC173710176.01_pg | A | 48.3 [48.3, 48.3] | 0.45 [0.44, 0.47] | 108 [106, 110] | 157 [155, 158] | 1.00 | 1.57 [1.21, 2.27] | 0.03 [0.01, 0.09] | 0.00 | 50 [43, 63] | 0.48 [0.47, 0.51] | 25.8 [22.1, 32.2] | 507 | 3 / 863 / 3900 | – | nan |  | 322 | False |
| TIC150326668.01_pg | A | 3631.0 [3249.9, 3821.7] | 0.38 [0.34, 0.40] | 93 [92, 93] | 241 [240, 241] | 1.00 | 0.67 [0.56, 0.81] | 0.01 [0.00, 0.04] | 0.00 | 779 [708, 862] | 2.61 [2.35, 2.77] | 5.1 [4.8, 5.6] | 507 | 23 / 56914 / 17 | – | nan | beyond_gaia_baseline | 608 | False |
| TIC255802749.01_pg | A | 173.8 [173.7, 173.9] | 0.23 [0.22, 0.25] | 83 [81, 85] | 285 [283, 286] | 1.00 | 0.99 [0.93, 1.07] | 0.03 [0.02, 0.04] | 0.00 | 103 [100, 106] | 0.41 [0.40, 0.42] | 13.4 [13.0, 13.8] | 506 | 2945 / 1365 / 152 | – | nan |  | 1488 | True |
| TIC337470211.01_pg | A | 1562.8 [1556.9, 1568.3] | 0.25 [0.24, 0.26] | 130 [129, 130] | 157 [157, 158] | 1.00 | 0.53 [0.45, 0.64] | 0.13 [0.10, 0.74] | 0.23 | 460 [432, 490] | 7.79 [7.74, 7.84] | 6.6 [6.2, 7.1] | 501 | 718 / 76699 / 8 | 40 [34, 47] | nan |  | 1148 | True |
| TIC52280468.01_pg | A | 551.7 [551.2, 552.1] | 0.13 [0.12, 0.14] | 174 [171, 175] | 192 [169, 206] | 1.00 | 0.36 [0.22, 0.62] | 0.17 [0.07, 0.56] | 0.20 | 25 [19, 32] | 3.06 [3.04, 3.07] | 1.0 [0.7, 1.3] | 498 | 32 / 57246 / 1 | – | nan |  | 388 | False |
| TIC141685465.01_pg | A | 1200.8 [1194.3, 1209.2] | 0.74 [0.69, 0.78] | 68 [56, 88] | 124 [86, 154] | 0.93 | 1.44 [1.18, 2.01] | 0.46 [0.38, 0.54] | 0.64 | 456 [445, 468] | 0.51 [0.21, 0.81] | 17.9 [15.3, 21.0] | 498 | 1835 / 9 / 0 | – | i |  | 433 | False |
| TIC41536849.01_pg | A | 1392.7 [1390.7, 1394.7] | 0.71 [0.70, 0.72] | 87 [86, 87] | 330 [329, 330] | 1.00 | 0.25 [0.19, 0.35] | 0.05 [0.02, 0.10] | 0.00 | 270 [227, 333] | 3.50 [3.45, 3.54] | 6.4 [5.3, 7.8] | 492 | 11 / 32782 / 0 | – | nan |  | 635 | False |
| TIC275423476.01_pg | A | 2502.8 [2303.0, 2648.7] | 0.64 [0.54, 0.77] | 86 [79, 93] | 228 [223, 233] | 1.00 | 1.47 [1.18, 1.85] | 0.20 [0.16, 0.61] | 0.34 | 864 [802, 922] | 0.72 [0.67, 0.80] | 11.7 [10.1, 15.3] | 492 | 1352 / 1034 / 1 | – | nan | beyond_gaia_baseline | 553 | False |
| TIC67808952.01_pg | A | 81.8 [81.7, 82.0] | 0.32 [0.27, 0.39] | 95 [89, 101] | 49 [28, 78] | 0.98 | 19.36 [18.34, 19.78] | 1.00 [1.00, 1.00] | 1.00 | 420 [406, 431] | 0.38 [0.37, 0.40] | 123.0 [120.4, 126.4] | 490 | 1585 / 1 / 2 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 376 | False |
| TIC193867475.01_gaia | G | 180.3 [180.2, 180.4] | 0.61 [0.60, 0.63] | 98 [97, 99] | 29 [28, 30] | 1.00 | 2.44 [2.09, 3.00] | 0.94 [0.89, 0.98] | 1.00 | 275 [255, 300] | 0.69 [0.67, 0.70] | 44.3 [41.0, 48.5] | 489 | 126 / 8748 / 2842 | – | nan | gaia_scan_alias | 1399 | True |
| TIC317507345.01_pg | A | 2569.1 [2522.1, 2638.8] | 0.70 [0.69, 0.70] | 91 [90, 91] | 5 [5, 5] | 0.88 | 0.64 [0.49, 0.81] | 0.02 [0.00, 0.03] | 0.00 | 384 [355, 409] | 3.50 [3.43, 3.56] | 5.8 [5.4, 6.3] | 483 | -1 / 55213 / 525 | – | nan | beyond_gaia_baseline | 236 | False |
| TIC317507345.01_gaia | G | 2578.9 [2516.9, 2640.1] | 0.70 [0.69, 0.71] | 90 [90, 91] | 5 [4, 5] | 0.90 | 0.60 [0.50, 0.78] | 0.01 [0.00, 0.02] | 0.00 | 370 [354, 404] | 3.49 [3.44, 3.59] | 5.6 [5.4, 6.0] | 483 | -1 / 55189 / 526 | – | nan | beyond_gaia_baseline | 215 | False |
| TIC350480660.01_gaia | G | 3624.1 [3434.5, 3951.5] | 0.43 [0.42, 0.45] | 90 [90, 90] | 122 [122, 123] | 1.00 | 0.72 [0.55, 1.15] | 0.05 [0.01, 0.16] | 0.12 | 748 [611, 1177] | 3.85 [3.58, 4.31] | 5.4 [4.6, 8.1] | 481 | 102 / 25978 / 93 | – | nan | beyond_gaia_baseline | 427 | False |
| TIC350480660.01_pg | A | 3211.3 [3142.9, 3239.5] | 0.41 [0.40, 0.42] | 90 [90, 90] | 122 [122, 123] | 1.00 | 0.53 [0.44, 0.64] | 0.01 [0.00, 0.02] | 0.00 | 549 [524, 584] | 3.26 [3.18, 3.33] | 4.4 [4.2, 4.7] | 475 | 96 / 25948 / 91 | – | nan | beyond_gaia_baseline | 865 | True |
| TIC196920546.01_pg | A | 1396.7 [1380.8, 1416.4] | 0.50 [0.48, 0.51] | 59 [58, 59] | 293 [292, 294] | 1.00 | 0.38 [0.31, 0.48] | 0.06 [0.05, 0.08] | 0.00 | 241 [224, 265] | 1.05 [1.04, 1.08] | 4.4 [4.2, 4.9] | 474 | 1075 / 18024 / 0 | – | nan | alias_ambiguous | 1253 | True |
| TIC424723563.01_gaia | G | 2521.4 [2500.9, 2565.0] | 0.88 [0.86, 0.90] | 131 [120, 140] | 236 [227, 247] | 0.96 | 0.32 [0.25, 0.42] | 0.04 [0.02, 0.06] | 0.00 | 126 [112, 147] | 1.10 [0.93, 1.24] | 4.5 [3.5, 5.2] | 470 | 539 / 54 / 49 | – | nan | e_grid_edge;beyond_gaia_baseline | 584 | False |
| TIC275367529.01_pg | A | 103.9 [103.8, 103.9] | 0.60 [0.58, 0.62] | 113 [112, 114] | 127 [126, 129] | 0.73 | 0.49 [0.45, 0.54] | 0.01 [0.00, 0.02] | 0.00 | 55 [54, 59] | 1.03 [1.01, 1.04] | 16.1 [15.3, 17.0] | 466 | 0 / 14685 / 2720 | – | nan |  | 286 | False |
| TIC44631957.01_pg | A | 722.3 [722.1, 722.6] | 0.06 [0.05, 0.06] | 8 [5, 10] | 356 [180, 5] | 0.52 | 0.47 [0.46, 0.50] | 0.01 [0.00, 0.02] | 0.00 | 31 [19, 38] | 3.93 [3.92, 3.94] | 0.9 [0.6, 1.1] | 466 | – / 737801 / 27 | – | nan |  | 268 | False |
| TIC437230910.01_pg | A | 294.1 [293.8, 294.4] | 0.38 [0.35, 0.40] | 100 [99, 100] | 101 [100, 280] | 0.50 | 0.22 [0.21, 0.25] | 0.00 [0.00, 0.02] | 0.00 | 59 [57, 65] | 1.29 [1.27, 1.30] | 5.1 [4.9, 5.6] | 465 | – / 11796 / 235 | – | nan |  | 286 | False |
| TIC384031569.01_pg | A | 1530.2 [1512.5, 1537.8] | 0.38 [0.36, 0.40] | 90 [89, 90] | 148 [148, 149] | 1.00 | 1.60 [1.39, 1.93] | 0.54 [0.21, 0.58] | 0.62 | 806 [790, 823] | 1.52 [1.50, 1.55] | 12.5 [12.3, 12.8] | 465 | 3759 / 18107 / 1 | – | nan |  | 1167 | True |
| TIC376339249.01_pg | A | 3897.4 [3894.6, 3899.8] | 0.56 [0.54, 0.57] | 94 [94, 94] | 35 [216, 215] | 0.54 | 0.49 [0.45, 0.54] | 0.01 [0.00, 0.02] | 0.00 | 568 [540, 601] | 13.17 [12.70, 13.57] | 4.6 [4.3, 4.8] | 463 | – / 48533 / 322 | – | nan | longer_than_data;beyond_gaia_baseline | 286 | False |
| TIC376339249.01_gaia | G | 3899.8 [3883.5, 3914.7] | 0.56 [0.54, 0.57] | 94 [93, 94] | 35 [34, 215] | 0.53 | 0.50 [0.44, 0.59] | 0.01 [0.00, 0.02] | 0.00 | 572 [545, 625] | 13.20 [12.47, 13.95] | 4.6 [4.3, 5.1] | 463 | – / 48570 / 319 | – | nan | longer_than_data;beyond_gaia_baseline | 295 | False |
| TIC99254945.01_pg | A | 3478.1 [3463.1, 3501.6] | 0.28 [0.27, 0.29] | 86 [86, 86] | 349 [170, 350] | 0.54 | 0.28 [0.26, 0.30] | 0.00 [0.00, 0.01] | 0.00 | 451 [443, 463] | 7.70 [7.58, 7.79] | 3.0 [3.0, 3.1] | 462 | – / 126365 / 36 | 20 [17, 22] | nan | longer_than_data;beyond_gaia_baseline | 291 | False |
| TIC59739922.01_pg | A | 353.4 [353.2, 353.6] | 0.30 [0.30, 0.30] | 90 [88, 93] | 186 [181, 192] | 1.00 | 2.08 [1.39, 2.71] | 0.91 [0.13, 0.97] | 0.84 | 407 [353, 474] | 3.37 [3.31, 3.47] | 26.4 [22.9, 30.7] | 461 | 4 / 6880 / 214544 | – | nan |  | 529 | False |
| TIC381011161.01_pg | A | 1067.2 [1061.4, 1073.5] | 0.18 [0.14, 0.22] | 44 [40, 47] | 187 [183, 191] | 1.00 | 0.68 [0.58, 0.79] | 0.11 [0.09, 0.13] | 0.00 | 224 [212, 237] | 0.32 [0.31, 0.33] | 4.7 [4.5, 5.0] | 461 | 506 / 2288 / 4 | – | nan |  | 1437 | True |
| TIC402918064.01_pg | A | 746.6 [744.9, 747.9] | 0.18 [0.17, 0.20] | 135 [134, 136] | 118 [115, 120] | 0.76 | 0.33 [0.30, 0.38] | 0.01 [0.00, 0.02] | 0.00 | 124 [118, 134] | 2.14 [2.12, 2.15] | 3.7 [3.5, 4.0] | 461 | 0 / 28379 / 272 | – | nan |  | 304 | False |
| TIC435863262.01_pg | A | 905.0 [903.5, 906.4] | 0.34 [0.33, 0.35] | 86 [85, 86] | 197 [196, 197] | 1.00 | 1.53 [1.33, 1.77] | 0.79 [0.72, 0.84] | 0.87 | 612 [598, 626] | 1.88 [1.87, 1.89] | 16.6 [16.1, 17.0] | 455 | 10684 / 43264 / 2619 | – | nan | alias_ambiguous | 1598 | True |
| TIC374447935.01_gaia | G | 5008.0 [4997.5, 5020.0] | 0.59 [0.58, 0.60] | 71 [71, 71] | 135 [134, 314] | 0.51 | 0.89 [0.81, 0.95] | 0.01 [0.00, 0.01] | 0.00 | 981 [962, 999] | 16.68 [16.43, 16.80] | 6.5 [6.5, 6.6] | 455 | – / 85563 / 2326 | – | nan | longer_than_data;beyond_gaia_baseline | 282 | False |
| TIC431633352.01_pg | A | 838.7 [836.7, 841.0] | 0.31 [0.29, 0.33] | 81 [80, 82] | 73 [72, 74] | 1.00 | 1.16 [1.03, 1.32] | 0.01 [0.00, 0.02] | 0.00 | 483 [467, 498] | 0.96 [0.94, 0.97] | 13.6 [13.1, 14.0] | 453 | 50 / 8378 / 0 | – | nan |  | 1210 | True |
| TIC436103335.01_pg | A | 1986.6 [1983.1, 1988.9] | 0.21 [0.20, 0.22] | 56 [55, 57] | 99 [97, 277] | 0.50 | 1.39 [1.36, 1.40] | 0.01 [0.00, 0.02] | 0.00 | 1125 [1107, 1146] | 5.56 [5.49, 5.62] | 12.7 [12.5, 12.9] | 450 | – / 18264 / 24764 | – | nan | longer_than_data;beyond_gaia_baseline | 321 | False |
| TIC417728778.01_pg | A | 807.8 [806.4, 809.2] | 0.34 [0.32, 0.36] | 32 [30, 33] | 265 [262, 269] | 1.00 | 1.12 [0.91, 1.37] | 0.02 [0.00, 0.04] | 0.00 | 140 [128, 154] | 0.95 [0.94, 0.96] | 4.2 [3.8, 4.7] | 446 | 18 / 9827 / 0 | – | nan |  | 1408 | True |
| TIC441687696.01_pg | A | 1721.0 [1699.2, 1745.8] | 0.50 [0.47, 0.53] | 60 [58, 61] | 140 [139, 142] | 1.00 | 0.28 [0.23, 0.34] | 0.00 [0.00, 0.01] | 0.00 | 183 [175, 192] | 0.54 [0.52, 0.55] | 2.8 [2.6, 3.0] | 444 | 519 / 5580 / 0 | – | nan |  | 1231 | True |
| TIC374447935.01_pg | A | 3898.7 [3896.9, 3899.7] | 0.53 [0.52, 0.54] | 71 [70, 71] | 135 [315, 136] | 0.52 | 1.32 [1.22, 1.38] | 0.05 [0.03, 0.05] | 0.00 | 948 [885, 976] | 13.32 [13.12, 13.51] | 7.3 [6.9, 7.5] | 436 | – / 81816 / 771 | – | nan | longer_than_data;beyond_gaia_baseline | 287 | False |
| TIC237944385.01_pg | A | 1225.4 [1219.4, 1231.9] | 0.35 [0.31, 0.40] | 74 [66, 84] | 8 [357, 19] | 1.00 | 1.74 [1.40, 2.09] | 0.45 [0.36, 0.49] | 0.67 | 671 [652, 696] | 1.07 [0.91, 1.22] | 13.6 [13.3, 14.0] | 436 | 6267 / 50 / 0 | – | nan | e_grid_edge;gaia_acceleration | 392 | False |
| TIC79403459.01_pg | A | 1215.0 [1206.9, 1223.0] | 0.57 [0.53, 0.61] | 46 [44, 48] | 244 [242, 246] | 1.00 | 0.50 [0.42, 0.59] | 0.01 [0.00, 0.02] | 0.00 | 211 [200, 223] | 12.78 [12.51, 13.07] | 5.6 [5.2, 5.9] | 434 | 394 / 4224 / 1 | – | nan | alias_ambiguous | 1221 | True |
| TIC333868181.01_gaia | G | 2654.7 [2633.1, 2682.9] | 0.27 [0.26, 0.28] | 72 [72, 72] | 288 [287, 288] | 1.00 | 0.50 [0.39, 0.63] | 0.13 [0.10, 0.16] | 0.01 | 562 [490, 635] | 3.43 [3.37, 3.50] | 4.9 [4.2, 5.5] | 424 | 87 / 36678 / 0 | 26 [18, 33] | nan | beyond_gaia_baseline | 832 | True |
| TIC99931724.01_pg | A | 872.7 [870.7, 876.5] | 0.14 [0.11, 0.21] | 52 [50, 54] | 29 [215, 38] | 0.50 | 1.38 [1.35, 1.40] | 0.01 [0.00, 0.02] | 0.00 | 451 [428, 485] | 0.58 [0.57, 0.59] | 11.5 [10.9, 12.3] | 415 | 0 / 3780 / 1 | – | nan |  | 297 | False |
| TIC343757299.01_gaia | G | 2779.2 [2746.7, 2812.1] | 0.66 [0.64, 0.68] | 122 [120, 124] | 317 [316, 319] | 1.00 | 0.28 [0.23, 0.34] | 0.00 [0.00, 0.00] | 0.00 | 149 [140, 157] | 1.30 [1.27, 1.33] | 1.7 [1.6, 1.8] | 414 | 34 / 4627 / 287 | 72 [67, 78] | nan | alias_ambiguous | 1272 | True |
| TIC275537496.01_gaia | G | 534.7 [521.4, 540.3] | 0.13 [0.04, 0.34] | 46 [40, 53] | 153 [135, 200] | 0.95 | 0.36 [0.29, 0.46] | 0.04 [0.03, 0.05] | 0.00 | 70 [59, 82] | 0.20 [0.17, 0.22] | 3.0 [2.7, 3.7] | 413 | 566 / 223 / 1 | – | nan | alias_ambiguous | 602 | False |
| TIC98337456.01_gaia | G | 375.8 [374.8, 376.7] | 0.40 [0.36, 0.43] | 90 [88, 91] | 213 [38, 221] | 0.53 | 0.41 [0.35, 0.50] | 0.00 [0.00, 0.01] | 0.00 | 125 [121, 131] | 2.17 [2.13, 2.23] | 8.4 [8.0, 9.0] | 413 | – / 9095 / 218 | 12 [9, 16] | nan | gaia_scan_alias | 291 | False |
| TIC368180294.01_pg | A | 1360.1 [1340.3, 1379.1] | 0.88 [0.83, 0.92] | 98 [96, 101] | 291 [288, 293] | 1.00 | 2.23 [1.82, 2.91] | 0.08 [0.05, 0.13] | 0.00 | 561 [505, 651] | 1.34 [1.11, 1.62] | 19.2 [15.6, 23.5] | 409 | 1821 / 1099 / 0 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 662 | True |
| TIC421285598.01_pg | A | 1314.0 [1260.2, 1339.4] | 0.30 [0.07, 0.68] | 106 [93, 120] | 198 [179, 210] | 1.00 | 1.57 [1.22, 2.20] | 0.44 [0.39, 0.48] | 0.58 | 699 [462, 860] | 0.27 [0.23, 0.31] | 13.6 [12.4, 15.4] | 397 | 3815 / 88 / 0 | – | nan | alias_ambiguous | 354 | False |
| TIC167795859.01_pg | A | 1271.8 [1265.3, 1278.8] | 0.27 [0.22, 0.31] | 62 [60, 64] | 88 [85, 90] | 1.00 | 0.54 [0.46, 0.63] | 0.01 [0.00, 0.01] | 0.00 | 313 [300, 327] | 0.85 [0.83, 0.86] | 5.7 [5.4, 5.9] | 397 | 312 / 1918 / 17 | – | nan |  | 1392 | True |
| TIC167795859.01_gaia | G | 1271.3 [1263.7, 1278.6] | 0.26 [0.22, 0.31] | 62 [60, 65] | 87 [85, 90] | 1.00 | 0.53 [0.45, 0.66] | 0.01 [0.00, 0.01] | 0.00 | 314 [301, 326] | 0.84 [0.82, 0.86] | 5.7 [5.4, 5.9] | 397 | 312 / 1924 / 17 | – | nan |  | 1367 | True |
| TIC316660881.01_pg | A | 1360.0 [1349.4, 1369.5] | 0.48 [0.42, 0.53] | 141 [135, 146] | 162 [155, 167] | 1.00 | 1.95 [1.55, 2.56] | 0.45 [0.25, 0.52] | 0.58 | 497 [456, 547] | 0.21 [0.19, 0.22] | 9.1 [8.3, 10.1] | 397 | 502 / 801 / 7 | – | nan |  | 1122 | True |
| TIC156091346.01_pg | A | 257.3 [257.2, 257.4] | 0.55 [0.55, 0.56] | 93 [92, 95] | 290 [287, 293] | 0.83 | 1.11 [0.96, 1.30] | 0.02 [0.01, 0.08] | 0.09 | 252 [238, 275] | 0.42 [0.41, 0.43] | 26.8 [25.3, 29.2] | 396 | 1 / 2085 / 42612 | – | nan |  | 291 | False |
| TIC306272819.01_pg | A | 974.5 [970.7, 978.1] | 0.56 [0.48, 0.63] | 84 [82, 87] | 282 [278, 286] | 1.00 | 0.54 [0.44, 0.68] | 0.05 [0.03, 0.07] | 0.00 | 233 [222, 252] | 0.79 [0.72, 0.86] | 7.5 [6.7, 8.8] | 395 | 1748 / 91 / 3 | – | nan |  | 779 | True |
| TIC95778110.01_pg | A | 982.6 [981.3, 984.2] | 0.72 [0.69, 0.75] | 103 [102, 104] | 188 [187, 191] | 0.74 | 0.39 [0.36, 0.40] | 0.00 [0.00, 0.01] | 0.00 | 154 [148, 159] | 3.31 [3.25, 3.41] | 7.0 [6.5, 7.5] | 391 | 1 / 16140 / 578 | – | nan |  | 300 | False |
| TIC278956474.01_pg | A | 1214.8 [1206.7, 1221.9] | 0.24 [0.22, 0.26] | 90 [89, 90] | 61 [61, 62] | 1.00 | 1.30 [1.15, 1.53] | 0.04 [0.01, 0.86] | 0.21 | 700 [658, 815] | 1.34 [1.32, 1.35] | 13.1 [12.3, 15.1] | 388 | 149 / 16036 / 4 | – | nan | alias_ambiguous | 749 | True |
| TIC26568753.01_pg | A | 2605.5 [2601.0, 2607.3] | 0.47 [0.45, 0.48] | 50 [49, 51] | 172 [353, 173] | 0.57 | 1.18 [1.10, 1.28] | 0.01 [0.00, 0.02] | 0.00 | 803 [771, 833] | 2.97 [2.94, 2.99] | 8.4 [8.0, 8.7] | 383 | -25 / 28628 / 19 | – | nan | beyond_gaia_baseline | 304 | False |
| TIC333868181.01_pg | A | 2262.0 [2173.8, 2425.7] | 0.22 [0.20, 0.24] | 70 [69, 71] | 107 [288, 108] | 0.77 | 0.22 [0.18, 0.27] | 0.01 [0.00, 0.02] | 0.00 | 244 [219, 276] | 2.78 [2.62, 3.03] | 2.4 [2.3, 2.6] | 379 | 10 / 34583 / 0 | 24 [17, 30] | nan | beyond_gaia_baseline | 322 | False |
| TIC454058066.01_pg | A | 970.6 [967.7, 974.7] | 0.24 [0.22, 0.27] | 43 [41, 45] | 5 [192, 183] | 0.53 | 1.30 [1.26, 1.33] | 0.00 [0.00, 0.01] | 0.00 | 416 [399, 434] | 1.50 [1.48, 1.52] | 9.9 [9.4, 10.5] | 379 | 0 / 18909 / 14 | – | nan |  | 263 | False |
| TIC128790976.01_pg | A | 2260.0 [2235.3, 2287.6] | 0.20 [0.18, 0.22] | 72 [71, 73] | 40 [39, 41] | 1.00 | 1.22 [1.08, 1.33] | 0.01 [0.00, 0.02] | 0.00 | 877 [855, 909] | 24.74 [24.53, 24.94] | 8.7 [8.5, 9.1] | 378 | -22 / 18141 / 1384 | 23 [17, 30] | nan | beyond_gaia_baseline | 1235 | True |
| TIC337370789.01_pg | A | 259.7 [259.5, 259.9] | 0.19 [0.17, 0.21] | 148 [146, 149] | 283 [107, 287] | 0.71 | 0.56 [0.46, 0.69] | 0.01 [0.00, 0.03] | 0.00 | 62 [58, 68] | 0.78 [0.78, 0.79] | 5.3 [5.0, 5.9] | 377 | 0 / 20204 / 78 | – | nan |  | 323 | False |
| TIC24606516.01_pg | A | 1654.5 [1645.3, 1662.2] | 0.49 [0.47, 0.50] | 94 [94, 95] | 293 [293, 294] | 1.00 | 1.91 [1.69, 2.21] | 0.89 [0.84, 0.94] | 0.97 | 964 [923, 1008] | 2.76 [2.73, 2.78] | 16.3 [15.6, 17.2] | 376 | 289 / 18677 / 0 | – | nan | alias_ambiguous | 1286 | True |
| TIC661540044.01_pg | A | 459.7 [459.4, 459.9] | 0.23 [0.22, 0.24] | 48 [47, 48] | 179 [0, 181] | 0.51 | 1.37 [1.32, 1.39] | 0.00 [0.00, 0.01] | 0.00 | 264 [260, 267] | 7.15 [7.12, 7.18] | 13.1 [12.9, 13.2] | 376 | – / 93922 / 11408 | – | nan |  | 302 | False |
| TIC315937374.01_pg | A | 665.3 [662.5, 667.6] | 0.23 [0.20, 0.26] | 100 [99, 100] | 109 [108, 110] | 1.00 | 1.20 [0.99, 1.48] | 0.04 [0.02, 0.06] | 0.00 | 307 [289, 329] | 1.18 [1.16, 1.20] | 10.4 [9.9, 11.2] | 376 | 300 / 6810 / 5 | – | nan |  | 1605 | True |
| TIC167208380.01_pg | A | 908.9 [907.0, 911.1] | 0.53 [0.51, 0.55] | 116 [115, 116] | 152 [151, 153] | 1.00 | 2.88 [2.19, 3.89] | 0.70 [0.66, 0.74] | 0.99 | 664 [597, 733] | 0.98 [0.97, 0.99] | 21.0 [19.1, 23.3] | 375 | 33 / 20847 / 84 | 27 [21, 33] | nan |  | 1000 | True |
| TIC322493523.01_pg | A | 1063.2 [1058.3, 1067.1] | 0.71 [0.67, 0.73] | 97 [96, 98] | 25 [24, 26] | 1.00 | 0.61 [0.50, 0.74] | 0.05 [0.04, 0.07] | 0.00 | 249 [232, 266] | 0.87 [0.86, 0.89] | 9.1 [8.1, 10.1] | 373 | 878 / 7504 / 5 | – | nan | alias_ambiguous | 1259 | True |
| TIC276162169.01_pg | A | 117.7 [117.7, 117.8] | 0.33 [0.28, 0.37] | 90 [87, 94] | 260 [256, 264] | 1.00 | 3.79 [3.30, 4.41] | 0.61 [0.57, 0.65] | 0.99 | 216 [207, 223] | 0.09 [0.08, 0.10] | 42.7 [41.1, 44.4] | 371 | 999 / 276 / 0 | – | nan |  | 1525 | True |
| TIC126602778.01_gaia | G | 338.3 [337.4, 339.3] | 0.24 [0.18, 0.31] | 71 [64, 79] | 299 [289, 308] | 1.00 | 2.38 [1.89, 2.98] | 0.51 [0.43, 0.54] | 0.85 | 329 [304, 354] | 0.24 [0.22, 0.26] | 22.4 [20.3, 24.4] | 369 | 599 / 187 / 6 | – | nan | alias_ambiguous | 1059 | True |
| TIC139419658.01_pg | A | 1442.8 [1431.2, 1455.0] | 0.81 [0.79, 0.82] | 54 [52, 56] | 113 [112, 116] | 0.93 | 0.78 [0.65, 0.94] | 0.02 [0.00, 0.04] | 0.00 | 407 [372, 433] | 1.91 [1.84, 1.98] | 10.6 [9.3, 11.5] | 363 | 2 / 13145 / 12481 | – | nan |  | 322 | False |
| TIC139419658.01_gaia | G | 1449.7 [1433.5, 1467.2] | 0.81 [0.79, 0.82] | 54 [52, 55] | 114 [111, 115] | 0.94 | 0.77 [0.62, 0.91] | 0.01 [0.00, 0.04] | 0.00 | 391 [364, 434] | 1.90 [1.83, 1.98] | 10.0 [8.9, 11.4] | 363 | 2 / 13166 / 12384 | – | nan |  | 296 | False |
| TIC278068108.01_pg | A | 223.0 [222.4, 223.5] | 0.70 [0.54, 0.78] | 33 [21, 49] | 100 [91, 110] | 1.00 | 4.99 [2.50, 12.37] | 0.91 [0.59, 1.00] | 0.85 | 176 [159, 188] | 0.16 [0.13, 0.19] | 31.7 [21.2, 43.0] | 361 | 1620 / 93 / 20 | – | nan | alias_ambiguous | 343 | False |
| TIC164776925.01_gaia | G | 2881.1 [2528.4, 3123.6] | 0.66 [0.61, 0.71] | 84 [80, 88] | 348 [342, 355] | 1.00 | 1.25 [0.85, 1.67] | 0.49 [0.24, 0.58] | 0.56 | 965 [731, 1180] | 2.60 [2.31, 2.89] | 12.2 [9.8, 13.8] | 359 | 729 / 275 / 3 | – | nan | alias_ambiguous | 474 | False |
| TIC63192395.01_pg | A | 183.2 [182.9, 183.5] | 0.32 [0.24, 0.39] | 83 [81, 86] | 56 [54, 58] | 1.00 | 1.21 [0.97, 1.48] | 0.25 [0.20, 0.54] | 0.35 | 162 [150, 176] | 0.31 [0.30, 0.33] | 21.5 [19.2, 24.1] | 357 | 1052 / 861 / 5 | – | nan | alias_ambiguous | 1398 | True |
| TIC237069277.01_pg | A | 616.1 [613.8, 621.0] | 0.84 [0.81, 0.84] | 83 [62, 101] | 91 [5, 165] | 0.70 | 2.19 [1.77, 2.82] | 0.46 [0.34, 0.55] | 0.71 | 270 [258, 279] | 0.37 [0.10, 0.62] | 31.0 [27.7, 32.9] | 352 | 941 / 3 / 1 | – | i | e_grid_edge;alias_ambiguous | 512 | False |
| TIC197760286.01_gaia | G | 2276.7 [2272.9, 2281.8] | 0.90 [0.89, 0.91] | 109 [109, 110] | 204 [26, 206] | 0.50 | 1.01 [0.97, 1.07] | 0.01 [0.00, 0.02] | 0.00 | 674 [649, 708] | 7.84 [7.62, 8.06] | 16.1 [15.1, 17.2] | 351 | – / 33944 / 5196 | – | nan | alias_ambiguous | 279 | False |
| TIC305386053.01_pg | A | 600.2 [599.1, 601.3] | 0.20 [0.16, 0.23] | 83 [83, 84] | 323 [322, 324] | 1.00 | 0.42 [0.35, 0.51] | 0.01 [0.00, 0.02] | 0.00 | 152 [146, 163] | 0.43 [0.43, 0.44] | 5.7 [5.5, 6.1] | 350 | 117 / 5669 / 1 | – | nan |  | 1341 | True |
| TIC423524230.01_pg | A | 132.3 [132.2, 132.4] | 0.03 [0.01, 0.07] | 99 [97, 101] | 352 [351, 353] | 1.00 | 0.72 [0.59, 0.88] | 0.02 [0.00, 0.04] | 0.00 | 85 [81, 95] | 0.65 [0.63, 0.66] | 14.1 [13.3, 15.7] | 349 | 6 / 4632 / 1311 | 33 [25, 39] | nan |  | 1238 | True |
| TIC77139245.01_gaia | G | 6562.9 [6557.2, 6565.0] | 0.61 [0.60, 0.62] | 48 [47, 49] | 271 [267, 89] | 0.53 | 0.35 [0.34, 0.39] | 0.01 [0.00, 0.01] | 0.00 | 535 [519, 558] | 10.28 [9.89, 10.62] | 2.3 [2.3, 2.4] | 343 | 0 / 33832 / 27 | 48 [41, 54] | nan | beyond_gaia_baseline | 272 | False |
| TIC178858648.01_pg | A | 2556.6 [2496.7, 2586.7] | 0.70 [0.66, 0.74] | 87 [84, 90] | 63 [60, 67] | 1.00 | 0.54 [0.49, 0.60] | 0.01 [0.00, 0.03] | 0.00 | 401 [365, 434] | 2.04 [1.82, 2.23] | 5.3 [4.7, 6.0] | 343 | 86 / 3381 / 2 | – | nan | beyond_gaia_baseline;gaia_acceleration | 977 | True |
| TIC211412634.01_gaia | G | 2012.6 [1866.1, 2346.1] | 0.45 [0.36, 0.56] | 106 [101, 113] | 145 [139, 148] | 1.00 | 0.62 [0.49, 0.81] | 0.03 [0.01, 0.07] | 0.00 | 378 [358, 474] | 5.17 [4.70, 6.62] | 5.1 [4.7, 6.2] | 343 | 610 / 11832 / 1 | – | nan | alias_ambiguous | 422 | False |
| TIC396134795.01_pg | A | 1423.9 [1419.1, 1428.5] | 0.15 [0.14, 0.17] | 108 [107, 108] | 317 [317, 318] | 1.00 | 1.05 [0.91, 1.29] | 0.02 [0.01, 0.07] | 0.06 | 521 [491, 607] | 2.85 [2.84, 2.87] | 8.1 [7.7, 9.5] | 343 | 3 / 61321 / 766 | – | nan |  | 365 | False |
| TIC462785373.01_pg | A | 2036.6 [2032.8, 2040.6] | 0.13 [0.11, 0.15] | 89 [88, 89] | 42 [222, 43] | 0.54 | 1.38 [1.36, 1.39] | 0.01 [0.00, 0.02] | 0.00 | 867 [846, 887] | 2.90 [2.87, 2.94] | 9.4 [9.2, 9.6] | 343 | – / 17175 / 34 | – | nan | longer_than_data;beyond_gaia_baseline | 285 | False |
| TIC271924412.01_pg | A | 112.9 [112.7, 113.1] | 0.14 [0.09, 0.19] | 83 [79, 87] | 318 [140, 323] | 0.54 | 1.35 [1.27, 1.39] | 0.02 [0.01, 0.04] | 0.00 | 150 [142, 158] | 0.21 [0.21, 0.22] | 29.2 [27.6, 31.1] | 342 | 1 / 922 / 314 | – | nan |  | 294 | False |
| TIC409934687.01_pg | A | 661.9 [659.7, 663.8] | 0.08 [0.04, 0.11] | 105 [104, 106] | 297 [295, 298] | 1.00 | 0.16 [0.13, 0.21] | 0.01 [0.00, 0.02] | 0.00 | 67 [62, 77] | 0.57 [0.56, 0.58] | 2.2 [2.1, 2.6] | 340 | 5 / 4968 / 149 | 36 [32, 40] | nan |  | 1023 | True |
| TIC310519261.01_pg | A | 97.8 [97.6, 98.0] | 0.36 [0.27, 0.45] | 78 [33, 120] | 31 [280, 144] | 0.52 | 0.28 [0.21, 0.42] | 0.03 [0.01, 0.06] | 0.02 | 27 [26, 28] | 0.09 [0.06, 0.13] | 6.9 [6.5, 7.3] | 334 | 866 / 1 / 2 | – | i | alias_ambiguous | 418 | False |
| TIC150388753.01_pg | A | 995.1 [994.1, 996.3] | 0.07 [0.07, 0.08] | 125 [125, 126] | 270 [270, 271] | 1.00 | 1.15 [0.93, 1.63] | 0.04 [0.01, 0.09] | 0.00 | 304 [260, 370] | 4.18 [4.17, 4.19] | 6.7 [5.7, 8.1] | 332 | 6 / 129464 / 80 | – | nan |  | 525 | False |
| TIC264592553.01_pg | A | 1293.3 [1275.8, 1312.3] | 0.55 [0.52, 0.57] | 156 [152, 160] | 320 [313, 327] | 1.00 | 9.82 [7.58, 12.64] | 0.71 [0.10, 0.77] | 0.82 | 566 [519, 618] | 4.55 [4.44, 4.65] | 11.4 [10.4, 12.7] | 331 | 414 / 5440 / 8 | – | nan |  | 434 | False |
| TIC390554357.01_pg | A | 1325.3 [1316.6, 1336.3] | 0.35 [0.33, 0.37] | 50 [49, 51] | 226 [225, 227] | 1.00 | 1.17 [0.94, 1.47] | 0.02 [0.01, 0.05] | 0.00 | 325 [303, 359] | 2.05 [2.03, 2.07] | 6.0 [5.6, 6.7] | 329 | 834 / 16204 / 10 | – | nan |  | 1326 | True |
| TIC209313886.01_pg | A | 234.8 [234.7, 234.9] | 0.21 [0.21, 0.22] | 86 [85, 86] | 45 [45, 46] | 1.00 | 1.58 [1.17, 2.25] | 0.81 [0.03, 0.90] | 0.61 | 264 [206, 315] | 2.04 [2.02, 2.05] | 25.7 [20.1, 30.6] | 329 | 12 / 16651 / 12090 | – | nan |  | 582 | False |
| TIC285339013.01_gaia | G | 2137.8 [2102.6, 2179.6] | 0.52 [0.51, 0.53] | 145 [142, 147] | 298 [296, 300] | 1.00 | 1.26 [1.02, 1.74] | 0.05 [0.01, 0.82] | 0.31 | 518 [441, 645] | 7.18 [7.07, 7.31] | 6.7 [5.6, 8.4] | 328 | 6 / 9746 / 1388 | – | nan |  | 833 | True |
| TIC338071673.01_pg | A | 1394.9 [1390.5, 1399.3] | 0.68 [0.67, 0.71] | 111 [110, 112] | 45 [44, 46] | 1.00 | 0.53 [0.44, 0.63] | 0.00 [0.00, 0.01] | 0.00 | 242 [235, 249] | 1.30 [1.28, 1.33] | 6.2 [6.0, 6.6] | 326 | 66 / 9252 / 130 | – | nan |  | 1147 | True |
| TIC402130407.01_gaia | G | 4123.2 [3878.0, 4281.6] | 0.38 [0.36, 0.40] | 21 [19, 23] | 212 [201, 221] | 1.00 | 1.35 [1.11, 1.81] | 0.63 [0.34, 0.69] | 0.69 | 624 [559, 684] | 4.75 [4.50, 4.98] | 3.6 [3.3, 3.9] | 325 | 286 / 25045 / 0 | – | nan | beyond_gaia_baseline | 633 | False |
| TIC77139245.01_pg | A | 3301.5 [3297.2, 3303.5] | 0.40 [0.38, 0.42] | 40 [39, 43] | 273 [269, 279] | 0.78 | 0.40 [0.33, 0.53] | 0.01 [0.00, 0.04] | 0.00 | 261 [223, 313] | 5.22 [5.04, 5.46] | 1.9 [1.7, 2.3] | 322 | 1 / 22774 / 28 | 60 [53, 68] | nan | beyond_gaia_baseline | 281 | False |
| TIC219310882.01_pg | A | 3419.1 [3353.1, 3529.9] | 0.35 [0.26, 0.46] | 97 [92, 106] | 89 [75, 100] | 1.00 | 1.09 [0.91, 1.32] | 0.10 [0.03, 0.69] | 0.24 | 1170 [1084, 1303] | 2.77 [2.17, 3.22] | 8.4 [7.8, 9.4] | 319 | 931 / 58 / 6 | – | nan | beyond_gaia_baseline;alias_ambiguous | 612 | False |
| TIC452575636.01_pg | A | 804.2 [802.8, 805.7] | 0.65 [0.63, 0.68] | 87 [86, 88] | 128 [128, 129] | 1.00 | 1.12 [0.78, 1.99] | 0.08 [0.02, 0.68] | 0.30 | 362 [283, 599] | 2.59 [2.52, 2.66] | 14.6 [11.2, 22.5] | 315 | 13 / 19288 / 2 | – | nan |  | 309 | False |
| TIC417497545.01_pg | A | 924.9 [920.8, 929.2] | 0.14 [0.11, 0.17] | 106 [105, 107] | 289 [287, 290] | 1.00 | 1.37 [1.33, 1.39] | 0.01 [0.00, 0.01] | 0.00 | 702 [685, 719] | 0.70 [0.69, 0.70] | 16.7 [16.3, 17.2] | 311 | 287 / 5257 / 33 | – | nan |  | 1078 | True |
| TIC3815360.01_pg | A | 348.7 [348.5, 349.0] | 0.13 [0.12, 0.14] | 87 [87, 88] | 118 [298, 119] | 0.51 | 1.38 [1.36, 1.39] | 0.00 [0.00, 0.01] | 0.00 | 307 [302, 310] | 3.56 [3.53, 3.59] | 19.3 [19.1, 19.5] | 310 | – / 64993 / 6860 | – | nan | alias_ambiguous | 325 | False |
| TIC14207118.01_gaia | G | 2880.0 [2776.9, 2978.6] | 0.35 [0.33, 0.37] | 12 [8, 15] | 314 [292, 331] | 0.98 | 0.96 [0.68, 1.88] | 0.09 [0.02, 0.59] | 0.25 | 162 [106, 300] | 4.41 [4.29, 4.54] | 1.4 [0.9, 2.5] | 309 | 17 / 88899 / 0 | – | nan | beyond_gaia_baseline;alias_ambiguous | 286 | False |
| TIC14207118.01_pg | A | 2856.3 [2773.4, 2897.7] | 0.35 [0.33, 0.36] | 13 [10, 15] | 306 [287, 325] | 1.00 | 1.01 [0.66, 1.50] | 0.09 [0.03, 0.56] | 0.18 | 174 [131, 245] | 4.38 [4.30, 4.46] | 1.5 [1.1, 2.1] | 309 | 17 / 89058 / 0 | – | nan | beyond_gaia_baseline;alias_ambiguous | 342 | False |
| TIC370678161.01_pg | A | 490.8 [489.4, 492.5] | 0.20 [0.14, 0.26] | 93 [91, 94] | 8 [6, 10] | 1.00 | 1.80 [1.27, 2.56] | 0.61 [0.46, 0.64] | 0.84 | 444 [375, 497] | 1.19 [1.16, 1.22] | 20.4 [17.1, 22.9] | 309 | 39 / 1975 / 29 | 12 [7, 19] | nan |  | 717 | True |
| TIC38215399.01_gaia | G | 868.8 [866.6, 871.3] | 0.61 [0.59, 0.63] | 28 [25, 30] | 124 [120, 128] | 1.00 | 0.67 [0.55, 0.82] | 0.00 [0.00, 0.01] | 0.00 | 110 [97, 121] | 3.66 [3.58, 3.73] | 3.5 [3.1, 3.9] | 308 | 21 / 32567 / 13 | – | nan |  | 1122 | True |
| TIC343757299.01_pg | A | 1676.6 [1665.6, 1690.5] | 0.36 [0.33, 0.39] | 119 [117, 120] | 327 [325, 328] | 1.00 | 0.28 [0.23, 0.35] | 0.00 [0.00, 0.00] | 0.00 | 121 [116, 126] | 0.96 [0.93, 0.98] | 1.7 [1.7, 1.8] | 308 | -3 / 2722 / 118 | 67 [61, 73] | nan | alias_ambiguous | 1491 | True |
| TIC366557556.01_pg | A | 234.8 [234.8, 234.9] | 0.70 [0.70, 0.71] | 24 [23, 25] | 325 [321, 328] | 1.00 | 1.32 [1.04, 1.64] | 0.04 [0.03, 0.07] | 0.00 | 50 [46, 54] | 2.56 [2.54, 2.58] | 8.8 [8.1, 9.6] | 308 | 125 / 57697 / – | – | nan |  | 1072 | True |
| TIC402130407.01_pg | A | 3172.0 [2702.7, 3269.9] | 0.31 [0.29, 0.34] | 29 [21, 36] | 235 [221, 246] | 1.00 | 0.64 [0.38, 1.02] | 0.12 [0.04, 0.27] | 0.13 | 389 [298, 431] | 3.71 [3.21, 3.89] | 2.8 [2.5, 3.1] | 307 | 282 / 13394 / 0 | – | nan | beyond_gaia_baseline | 380 | False |
| TIC179368346.01_pg | A | 91.5 [91.3, 91.7] | 0.09 [0.03, 0.25] | 62 [52, 79] | 92 [73, 105] | 0.95 | 0.11 [0.09, 0.14] | 0.04 [0.03, 0.05] | 0.00 | 14 [13, 15] | 0.09 [0.06, 0.12] | 3.4 [3.1, 3.9] | 305 | 654 / 19 / 168 | – | nan | alias_ambiguous | 351 | False |
| TIC167656297.01_pg | A | 1353.1 [1345.6, 1359.9] | 0.31 [0.28, 0.35] | 82 [81, 83] | 142 [141, 144] | 1.00 | 0.48 [0.41, 0.59] | 0.03 [0.01, 0.05] | 0.00 | 366 [339, 394] | 0.90 [0.88, 0.92] | 6.3 [5.9, 6.8] | 304 | 153 / 2759 / – | – | nan |  | 1438 | True |
| TIC14091704.01_pg | A | 2424.2 [1914.2, 2445.8] | 0.67 [0.46, 0.70] | 10 [9, 42] | 181 [178, 188] | 0.76 | 1.01 [0.77, 1.19] | 0.02 [0.00, 0.06] | 0.01 | 120 [98, 453] | 8.86 [8.06, 9.07] | 2.0 [1.6, 6.4] | 304 | -10 / 5194 / 443 | – | nan |  | 356 | False |
| TIC239309691.01_gaia | G | 3565.2 [3478.2, 3668.8] | 0.28 [0.26, 0.30] | 73 [72, 73] | 137 [137, 138] | 1.00 | 1.35 [1.28, 1.39] | 0.02 [0.01, 0.05] | 0.00 | 1847 [1754, 1943] | 2.65 [2.51, 2.77] | 11.8 [11.4, 12.2] | 304 | 64 / 10169 / 954 | – | nan | beyond_gaia_baseline | 1226 | True |
| TIC229082842.01_pg | A | 967.2 [964.6, 969.7] | 0.10 [0.06, 0.12] | 98 [98, 99] | 241 [240, 242] | 1.00 | 1.12 [0.94, 1.28] | 0.01 [0.00, 0.03] | 0.00 | 505 [488, 535] | 0.97 [0.95, 0.98] | 11.4 [11.1, 12.1] | 299 | 73 / 3865 / 182 | – | nan |  | 1245 | True |
| TIC219222201.01_gaia | G | 2466.9 [2421.4, 2522.2] | 0.58 [0.57, 0.59] | 115 [114, 116] | 111 [110, 112] | 1.00 | 0.74 [0.67, 0.85] | 0.02 [0.01, 0.04] | 0.00 | 471 [433, 531] | 3.52 [3.46, 3.58] | 5.2 [4.8, 5.8] | 298 | 38 / 38086 / 0 | – | nan |  | 1125 | True |
| TIC219222201.01_pg | A | 2419.6 [2394.0, 2435.4] | 0.58 [0.57, 0.58] | 115 [114, 115] | 111 [111, 112] | 1.00 | 0.71 [0.65, 0.79] | 0.01 [0.00, 0.03] | 0.00 | 446 [420, 486] | 3.46 [3.42, 3.50] | 5.0 [4.7, 5.4] | 298 | 37 / 38044 / 0 | – | nan |  | 1074 | True |
| TIC393894013.01_pg | A | 334.1 [333.8, 334.4] | 0.18 [0.17, 0.20] | 98 [98, 99] | 306 [305, 306] | 1.00 | 0.64 [0.52, 0.80] | 0.02 [0.00, 0.04] | 0.00 | 123 [114, 138] | 0.96 [0.95, 0.97] | 8.3 [7.7, 9.3] | 295 | 12 / 14965 / 2 | – | nan |  | 1379 | True |
| TIC5981829.01_pg | A | 1167.9 [1162.5, 1173.0] | 0.60 [0.58, 0.63] | 99 [98, 100] | 235 [235, 236] | 1.00 | 0.83 [0.66, 1.02] | 0.04 [0.01, 0.07] | 0.00 | 356 [323, 400] | 2.97 [2.93, 3.02] | 9.9 [9.0, 11.0] | 294 | 438 / 37108 / 26 | 27 [13, 57] | nan | e_grid_edge;alias_ambiguous | 1218 | True |
| TIC220569051.01_pg | A | 1715.5 [1686.9, 1741.9] | 0.36 [0.29, 0.43] | 107 [104, 110] | 216 [213, 219] | 1.00 | 1.03 [0.76, 1.38] | 0.28 [0.25, 0.41] | 0.27 | 624 [543, 744] | 0.35 [0.33, 0.37] | 8.8 [7.8, 10.5] | 294 | 308 / 1104 / 0 | – | nan |  | 980 | True |
| TIC191926695.01_pg | A | 1320.4 [1304.0, 1335.5] | 0.53 [0.38, 0.64] | 85 [75, 94] | 118 [108, 129] | 1.00 | 2.22 [1.77, 2.87] | 0.47 [0.32, 0.53] | 0.71 | 774 [648, 919] | 1.01 [0.79, 1.20] | 16.2 [14.0, 18.7] | 292 | 1899 / 46 / 0 | – | nan | e_grid_edge;alias_ambiguous | 686 | True |
| TIC31134762.01_gaia | G | 125.3 [125.2, 125.4] | 0.30 [0.27, 0.33] | 87 [86, 89] | 61 [242, 63] | 0.52 | 0.71 [0.63, 0.82] | 0.01 [0.00, 0.02] | 0.00 | 79 [77, 83] | 1.28 [1.26, 1.29] | 14.9 [14.5, 15.7] | 292 | – / 10418 / 188 | – | nan | gaia_scan_alias;alias_ambiguous | 287 | False |
| TIC417585921.01_pg | A | 567.8 [566.5, 569.2] | 0.30 [0.25, 0.34] | 106 [105, 108] | 229 [228, 231] | 1.00 | 1.25 [1.09, 1.37] | 0.08 [0.05, 0.12] | 0.10 | 340 [316, 374] | 0.36 [0.35, 0.37] | 14.3 [13.3, 15.7] | 292 | 234 / 2315 / 1 | – | nan |  | 1246 | True |
| TIC426803687.01_gaia | G | 1133.2 [1116.8, 1145.0] | 0.81 [0.78, 0.84] | 158 [152, 162] | 140 [123, 155] | 1.00 | 1.05 [0.80, 1.34] | 0.03 [0.01, 0.07] | 0.00 | 124 [91, 175] | 0.39 [0.37, 0.41] | 4.9 [4.1, 6.7] | 291 | 291 / 1657 / 2 | – | nan |  | 460 | False |
| TIC426803687.01_pg | A | 1130.6 [1111.9, 1144.2] | 0.81 [0.77, 0.84] | 158 [151, 162] | 138 [116, 156] | 1.00 | 1.08 [0.85, 1.39] | 0.03 [0.01, 0.07] | 0.00 | 119 [88, 196] | 0.39 [0.37, 0.42] | 4.9 [4.0, 7.4] | 291 | 290 / 1666 / 3 | – | nan |  | 451 | False |
| TIC262434790.01_pg | A | 1124.0 [1114.0, 1135.2] | 0.46 [0.39, 0.53] | 24 [18, 31] | 51 [45, 58] | 1.00 | 1.09 [0.79, 1.71] | 0.13 [0.03, 0.74] | 0.36 | 238 [215, 258] | 2.07 [1.97, 2.20] | 5.2 [4.7, 5.9] | 291 | 396 / 618 / 0 | – | nan | alias_ambiguous | 646 | True |
| TIC262434790.01_gaia | G | 1121.5 [1103.9, 1137.0] | 0.47 [0.34, 0.56] | 30 [22, 39] | 59 [48, 76] | 1.00 | 0.85 [0.63, 1.17] | 0.05 [0.01, 0.19] | 0.14 | 239 [208, 271] | 2.12 [2.01, 2.49] | 5.3 [4.4, 6.5] | 291 | 396 / 610 / 0 | – | nan | alias_ambiguous | 378 | False |
| TIC220569051.01_gaia | G | 1587.1 [1553.4, 1649.4] | 0.60 [0.34, 0.91] | 102 [94, 106] | 224 [220, 233] | 1.00 | 0.53 [0.38, 0.71] | 0.06 [0.05, 0.13] | 0.00 | 275 [198, 412] | 0.36 [0.33, 0.68] | 7.6 [2.9, 12.7] | 289 | 309 / 1017 / 0 | 52 [46, 58] | nan |  | 378 | False |
| TIC190390679.01_gaia | G | 7401.6 [7390.1, 7404.4] | 0.86 [0.86, 0.87] | 23 [19, 26] | 14 [196, 20] | 0.51 | 0.92 [0.87, 0.99] | 0.01 [0.01, 0.02] | 0.00 | 389 [311, 444] | 6.20 [6.13, 6.27] | 2.8 [2.3, 3.2] | 288 | 0 / 28686 / 35 | – | nan | beyond_gaia_baseline | 294 | False |
| TIC239309691.01_pg | A | 3035.5 [3007.2, 3072.7] | 0.23 [0.22, 0.25] | 71 [71, 72] | 317 [316, 318] | 1.00 | 1.26 [1.14, 1.36] | 0.02 [0.00, 0.05] | 0.00 | 1375 [1316, 1473] | 1.98 [1.92, 2.05] | 10.2 [9.8, 10.8] | 288 | 45 / 11746 / 749 | – | nan | beyond_gaia_baseline | 988 | True |
| TIC92350408.01_gaia | G | 1543.2 [1540.2, 1545.5] | 0.52 [0.50, 0.54] | 95 [94, 96] | 293 [292, 113] | 0.56 | 0.56 [0.52, 0.64] | 0.01 [0.00, 0.02] | 0.00 | 394 [386, 415] | 2.41 [2.35, 2.44] | 6.7 [6.5, 7.1] | 284 | 0 / 30256 / 226 | – | nan |  | 293 | False |
| TIC92350408.01_pg | A | 1547.3 [1544.4, 1550.2] | 0.53 [0.51, 0.54] | 95 [94, 95] | 293 [113, 293] | 0.54 | 0.55 [0.49, 0.59] | 0.01 [0.00, 0.03] | 0.00 | 404 [392, 429] | 2.43 [2.39, 2.46] | 6.9 [6.7, 7.3] | 284 | 0 / 30187 / 226 | – | nan |  | 305 | False |
| TIC129913061.01_pg | A | 60.4 [60.4, 60.4] | 0.46 [0.43, 0.48] | 79 [78, 81] | 260 [259, 262] | 1.00 | 13.36 [9.60, 15.72] | 0.99 [0.95, 1.00] | 0.87 | 261 [222, 277] | 0.69 [0.67, 0.70] | 117.9 [97.2, 126.8] | 282 | 396 / 3077 / 7955 | – | nan | alias_ambiguous | 553 | False |
| TIC206556127.01_pg | A | 1509.0 [1475.6, 1545.2] | 0.85 [0.74, 0.90] | 99 [91, 108] | 256 [246, 268] | 1.00 | 1.08 [0.87, 1.27] | 0.55 [0.49, 0.61] | 0.47 | 702 [676, 733] | 2.37 [1.72, 2.98] | 23.4 [17.5, 29.4] | 279 | 3063 / 30 / 0 | – | nan | e_grid_edge;alias_ambiguous | 463 | False |
| TIC26432264.01_pg | A | 1378.7 [1369.6, 1388.8] | 0.67 [0.62, 0.75] | 91 [89, 92] | 351 [347, 354] | 1.00 | 2.24 [1.76, 2.85] | 0.11 [0.07, 0.64] | 0.27 | 531 [454, 649] | 3.24 [3.12, 3.50] | 15.5 [13.8, 18.7] | 277 | 437 / 3331 / – | – | nan | e_grid_edge;alias_ambiguous | 410 | False |
| TIC455463415.01_pg | A | 2288.3 [2233.0, 2338.4] | 0.24 [0.19, 0.29] | 47 [45, 50] | 284 [280, 290] | 1.00 | 18.93 [17.43, 19.68] | 0.54 [0.53, 0.56] | 0.99 | 1931 [1836, 2029] | 1.20 [1.14, 1.26] | 19.2 [18.2, 20.0] | 276 | 440 / 1539 / – | – | nan |  | 1104 | True |
| TIC116417661.01_pg | A | 351.8 [351.2, 352.2] | 0.32 [0.30, 0.34] | 91 [91, 92] | 190 [188, 192] | 0.86 | 0.31 [0.26, 0.43] | 0.01 [0.00, 0.03] | 0.00 | 84 [80, 98] | 1.00 [0.97, 1.02] | 5.8 [5.6, 6.6] | 275 | 1 / 10863 / 88 | 12 [8, 17] | nan |  | 301 | False |
| TIC29478974.01_gaia | G | 2137.1 [2055.5, 2213.4] | 0.47 [0.45, 0.49] | 66 [66, 67] | 244 [244, 245] | 1.00 | 0.75 [0.63, 0.90] | 0.02 [0.00, 0.04] | 0.03 | 610 [588, 650] | 6.66 [6.48, 6.82] | 8.0 [7.8, 8.5] | 273 | -11 / 60351 / 200 | – | nan |  | 437 | False |
| TIC29478974.01_pg | A | 2122.6 [2051.9, 2199.7] | 0.47 [0.45, 0.49] | 66 [66, 67] | 244 [244, 245] | 1.00 | 0.76 [0.63, 0.91] | 0.01 [0.00, 0.03] | 0.01 | 608 [583, 638] | 6.63 [6.46, 6.79] | 8.0 [7.8, 8.4] | 273 | -11 / 59951 / 200 | – | nan |  | 456 | False |
| TIC396339551.01_pg | A | 157.7 [157.6, 157.7] | 0.06 [0.04, 0.08] | 98 [97, 98] | 224 [44, 43] | 0.54 | 0.61 [0.53, 0.77] | 0.02 [0.01, 0.04] | 0.00 | 127 [123, 136] | 2.73 [2.71, 2.76] | 17.7 [17.1, 18.8] | 272 | – / 30364 / 14 | – | nan |  | 295 | False |
| TIC418295363.01_gaia | G | 177.6 [177.3, 177.9] | 0.22 [0.17, 0.29] | 12 [4, 24] | 228 [54, 243] | 0.56 | 0.52 [0.49, 0.69] | 0.01 [0.00, 0.02] | 0.00 | 9 [3, 19] | 0.56 [0.55, 0.59] | 1.2 [0.4, 2.4] | 270 | -0 / 1372 / 119 | – | nan | gaia_scan_alias | 294 | False |
| TIC144598282.01_pg | A | 379.5 [378.3, 380.3] | 0.23 [0.20, 0.29] | 91 [91, 92] | 150 [331, 327] | 0.54 | 0.18 [0.16, 0.21] | 0.00 [0.00, 0.01] | 0.00 | 75 [74, 79] | 1.04 [1.02, 1.07] | 4.5 [4.3, 4.7] | 266 | -0 / 6540 / 0 | – | nan |  | 295 | False |
| TIC315120782.01_gaia | G | 3608.3 [3446.6, 3696.0] | 0.84 [0.81, 0.87] | 140 [137, 144] | 192 [186, 201] | 1.00 | 0.36 [0.27, 0.50] | 0.26 [0.19, 0.46] | 0.23 | 430 [375, 504] | 4.09 [3.91, 4.46] | 5.8 [5.0, 6.6] | 262 | 125 / 8272 / 2 | – | nan |  | 493 | False |
| TIC410654298.01_pg | A | 169.3 [169.1, 169.4] | 0.22 [0.21, 0.22] | 156 [153, 163] | 300 [125, 307] | 0.51 | 0.46 [0.41, 0.51] | 0.00 [0.00, 0.01] | 0.00 | 32 [24, 38] | 4.26 [4.16, 4.34] | 4.2 [3.2, 5.0] | 261 | – / 5327 / 1027 | – | nan |  | 289 | False |
| TIC17468122.01_pg | A | 132.2 [132.1, 132.4] | 0.54 [0.52, 0.55] | 16 [10, 22] | 134 [126, 142] | 0.91 | 0.21 [0.18, 0.26] | 0.01 [0.01, 0.03] | 0.00 | 7 [4, 10] | 0.33 [0.31, 0.34] | 1.5 [0.9, 2.2] | 261 | 2 / 1481 / 256 | 82 [75, 88] | nan |  | 295 | False |
| TIC189639080.01_pg | A | 2018.3 [2008.3, 2023.9] | 0.27 [0.15, 0.39] | 82 [77, 87] | 50 [47, 55] | 1.00 | 0.37 [0.30, 0.43] | 0.25 [0.22, 0.46] | 0.23 | 525 [496, 556] | 1.77 [1.68, 1.86] | 6.0 [5.6, 6.6] | 260 | 391 / 422 / – | – | nan |  | 1046 | True |
| TIC229741985.01_pg | A | 2052.8 [1976.1, 2124.2] | 0.23 [0.15, 0.33] | 82 [73, 92] | 241 [231, 250] | 1.00 | 0.16 [0.13, 0.20] | 0.05 [0.04, 0.05] | 0.01 | 115 [102, 130] | 0.12 [0.10, 0.14] | 1.3 [1.2, 1.4] | 260 | 312 / 50 / 0 | – | nan | beyond_gaia_baseline | 1159 | True |
| TIC296449358.01_pg | A | 307.6 [307.5, 307.7] | 0.49 [0.48, 0.50] | 149 [148, 150] | 91 [89, 92] | 1.00 | 0.60 [0.46, 0.78] | 0.08 [0.05, 0.12] | 0.00 | 63 [53, 71] | 3.55 [3.53, 3.56] | 5.8 [4.9, 6.6] | 259 | 38 / 112183 / 0 | – | nan | alias_ambiguous | 624 | False |
| TIC369218857.01_gaia | G | 2096.2 [1984.0, 2207.8] | 0.20 [0.16, 0.24] | 129 [128, 132] | 144 [142, 146] | 1.00 | 1.13 [0.89, 1.46] | 0.18 [0.12, 0.70] | 0.38 | 689 [614, 792] | 2.83 [2.71, 2.94] | 7.4 [6.5, 8.8] | 252 | 124 / 42634 / 0 | – | nan | alias_ambiguous | 484 | False |
| TIC147201138.01_pg | A | 835.8 [826.4, 848.3] | 0.75 [0.49, 0.88] | 96 [93, 100] | 97 [94, 101] | 1.00 | 1.65 [1.01, 2.57] | 0.19 [0.07, 0.71] | 0.49 | 343 [296, 394] | 0.57 [0.50, 0.71] | 20.6 [10.6, 38.7] | 251 | 520 / 600 / 1 | – | nan | alias_ambiguous | 346 | False |
| TIC115046240.01_pg | A | 771.2 [770.1, 772.3] | 0.42 [0.41, 0.43] | 170 [167, 172] | 236 [222, 254] | 1.00 | 2.00 [1.54, 2.81] | 0.68 [0.63, 0.73] | 0.90 | 107 [78, 138] | 2.26 [2.24, 2.28] | 3.6 [2.7, 4.7] | 248 | 38 / 26436 / 0 | – | nan | e_grid_edge;alias_ambiguous | 583 | False |
| TIC436158814.01_pg | A | 213.5 [213.3, 213.8] | 0.21 [0.17, 0.24] | 92 [90, 93] | 334 [155, 336] | 0.54 | 0.33 [0.27, 0.42] | 0.02 [0.00, 0.03] | 0.00 | 99 [94, 106] | 1.47 [1.45, 1.50] | 10.5 [10.1, 11.4] | 245 | – / 5504 / 46 | – | nan |  | 317 | False |
| TIC363847487.01_pg | A | 1943.0 [1861.1, 2021.6] | 0.91 [0.83, 0.92] | 49 [34, 60] | 91 [78, 103] | 0.95 | 1.20 [0.81, 1.69] | 0.23 [0.12, 0.51] | 0.33 | 529 [409, 685] | 3.63 [2.86, 5.02] | 14.0 [9.2, 20.5] | 245 | 476 / 724 / 13 | – | i | e_grid_edge | 420 | False |
| TIC59091000.01_pg | A | 2760.7 [2749.1, 2774.0] | 0.20 [0.18, 0.22] | 24 [17, 28] | 184 [177, 359] | 0.51 | 3.12 [2.82, 3.42] | 0.06 [0.04, 0.08] | 0.00 | 452 [323, 557] | 4.46 [4.40, 4.53] | 3.7 [2.6, 4.6] | 242 | – / 25377 / 173 | – | nan | longer_than_data;beyond_gaia_baseline | 269 | False |
| TIC115046240.01_gaia | G | 770.0 [769.3, 771.1] | 0.43 [0.42, 0.45] | 166 [163, 169] | 328 [309, 340] | 1.00 | 0.75 [0.60, 1.00] | 0.03 [0.01, 0.07] | 0.00 | 74 [59, 89] | 2.28 [2.26, 2.30] | 2.3 [1.9, 2.8] | 240 | 8 / 45420 / 0 | – | nan | e_grid_edge;alias_ambiguous | 521 | False |
| TIC277565268.01_gaia | G | 3328.7 [2860.3, 4042.8] | 0.65 [0.60, 0.70] | 103 [98, 108] | 261 [259, 263] | 1.00 | 1.89 [1.50, 2.44] | 0.27 [0.20, 0.52] | 0.41 | 1215 [999, 1477] | 1.70 [1.42, 2.14] | 11.3 [10.0, 12.9] | 236 | 205 / 4391 / 1 | – | nan | gaia_scan_alias;alias_ambiguous | 729 | True |
| TIC305536358.01_pg | A | 470.7 [469.9, 471.8] | 0.62 [0.59, 0.65] | 49 [47, 50] | 276 [273, 278] | 1.00 | 1.24 [1.02, 1.35] | 0.67 [0.55, 0.81] | 0.49 | 349 [312, 384] | 2.66 [2.57, 2.76] | 21.5 [19.3, 23.5] | 234 | 53 / 5625 / 8 | – | nan |  | 1003 | True |
| TIC272539879.01_gaia | G | 581.3 [577.0, 585.3] | 0.71 [0.59, 0.79] | 153 [145, 160] | 48 [38, 58] | 1.00 | 4.56 [3.22, 7.20] | 0.86 [0.75, 0.97] | 0.94 | 315 [285, 353] | 0.24 [0.21, 0.27] | 17.7 [14.0, 22.4] | 233 | 347 / 253 / 1 | – | nan |  | 403 | False |
| TIC14617089.01_pg | A | 484.2 [479.2, 489.1] | 0.59 [0.43, 0.72] | 138 [131, 146] | 86 [70, 103] | 1.00 | 1.43 [1.09, 1.90] | 0.05 [0.02, 0.09] | 0.00 | 117 [110, 129] | 0.13 [0.12, 0.15] | 8.0 [6.5, 10.3] | 232 | 409 / 122 / – | – | nan | alias_ambiguous | 580 | False |
| TIC59091000.01_gaia | G | 2031.7 [2019.8, 2037.3] | 0.11 [0.09, 0.15] | 41 [38, 43] | 357 [180, 175] | 0.53 | 2.55 [2.31, 2.78] | 0.06 [0.04, 0.08] | 0.00 | 581 [520, 634] | 3.46 [3.43, 3.50] | 6.2 [5.6, 6.9] | 230 | – / 20591 / 145 | – | nan | longer_than_data;beyond_gaia_baseline | 311 | False |
| TIC190885165.01_pg | A | 227.0 [226.5, 227.5] | 0.10 [0.04, 0.17] | 94 [93, 96] | 294 [116, 112] | 0.58 | 0.13 [0.09, 0.17] | 0.05 [0.01, 0.09] | 0.00 | 54 [41, 67] | 0.89 [0.86, 0.91] | 5.2 [4.0, 6.5] | 228 | 0 / 1659 / – | – | nan |  | 302 | False |
| TIC313142195.01_pg | A | 8.3 [8.3, 8.3] | 0.04 [0.03, 0.06] | 159 [129, 175] | 110 [345, 240] | 0.52 | 0.06 [0.03, 0.10] | 0.02 [0.01, 0.04] | 0.40 | 0 [0, 1] | 0.00 [0.00, 0.00] | 1.0 [0.3, 2.7] | 228 | 0 / 1 / 9968 | – | nan | gaia_acceleration | 286 | False |
| TIC268404844.01_pg | A | 166.3 [165.9, 166.7] | 0.39 [0.24, 0.49] | 91 [78, 105] | 104 [8, 224] | 0.59 | 3.59 [2.91, 4.31] | 0.51 [0.43, 0.57] | 0.86 | 235 [226, 245] | 0.31 [0.14, 0.48] | 36.0 [32.3, 40.6] | 225 | 571 / 2 / 0 | – | nan | alias_ambiguous | 612 | False |
| TIC416264037.01_pg | A | 705.7 [702.4, 708.8] | 0.30 [0.21, 0.40] | 101 [96, 105] | 203 [200, 206] | 1.00 | 1.10 [0.91, 1.26] | 0.01 [0.00, 0.01] | 0.00 | 318 [296, 347] | 0.26 [0.25, 0.28] | 10.7 [9.8, 12.2] | 225 | 194 / 478 / 4 | – | nan |  | 1180 | True |
| TIC142148228.01_gaia | G | 1635.8 [1619.7, 1652.2] | 0.44 [0.43, 0.46] | 75 [75, 75] | 81 [80, 81] | 1.00 | 1.26 [1.12, 1.35] | 0.01 [0.00, 0.02] | 0.00 | 751 [734, 775] | 9.92 [9.80, 10.03] | 11.2 [10.9, 11.5] | 222 | -4 / 32079 / 81 | – | nan |  | 1248 | True |
| TIC274509791.01_gaia | G | 388.8 [388.2, 389.7] | 0.59 [0.57, 0.63] | 36 [33, 40] | 32 [28, 36] | 1.00 | 1.03 [0.82, 1.34] | 0.03 [0.01, 0.06] | 0.00 | 90 [83, 97] | 1.83 [1.78, 1.88] | 7.8 [7.0, 8.5] | 220 | 116 / 9974 / 1 | – | nan |  | 1156 | True |
| TIC97402522.01_pg | A | 2400.9 [2385.2, 2418.8] | 0.39 [0.35, 0.41] | 89 [89, 90] | 299 [296, 118] | 0.60 | 0.59 [0.50, 0.71] | 0.02 [0.00, 0.06] | 0.03 | 577 [534, 633] | 2.02 [1.82, 2.11] | 6.1 [5.6, 6.6] | 219 | 0 / 637 / 1517 | – | nan | longer_than_data;beyond_gaia_baseline | 305 | False |
| TIC315120782.01_pg | A | 2375.4 [2359.6, 2383.1] | 0.60 [0.55, 0.64] | 138 [135, 142] | 148 [143, 156] | 1.00 | 0.58 [0.28, 1.12] | 0.45 [0.21, 0.63] | 0.34 | 444 [278, 674] | 2.84 [2.76, 2.92] | 6.2 [4.1, 9.4] | 218 | 124 / 2532 / 9 | – | nan |  | 396 | False |
| TIC255921197.01_pg | A | 1043.5 [1039.5, 1047.0] | 0.36 [0.34, 0.38] | 87 [86, 87] | 98 [98, 99] | 1.00 | 1.13 [0.87, 1.46] | 0.18 [0.13, 0.26] | 0.14 | 500 [428, 577] | 1.51 [1.49, 1.53] | 11.2 [9.6, 13.0] | 217 | 65 / 11809 / 36 | – | nan |  | 954 | True |
| TIC178242590.01_pg | A | 1068.4 [1065.7, 1071.4] | 0.51 [0.48, 0.54] | 143 [142, 145] | 307 [301, 123] | 0.67 | 0.45 [0.38, 0.52] | 0.01 [0.00, 0.02] | 0.00 | 124 [114, 136] | 1.08 [1.06, 1.10] | 3.4 [3.2, 3.7] | 215 | 1 / 10166 / 0 | – | nan |  | 303 | False |
| TIC441804888.01_pg | A | 625.2 [615.3, 630.0] | 0.76 [0.47, 0.83] | 84 [74, 97] | 206 [178, 225] | 0.99 | 0.21 [0.16, 0.27] | 0.05 [0.04, 0.05] | 0.00 | 59 [55, 63] | 0.10 [0.07, 0.13] | 4.1 [2.6, 5.3] | 212 | 331 / -1 / 4 | – | nan | e_grid_edge;gaia_acceleration | 389 | False |
| TIC190390679.01_pg | A | 2538.3 [2522.1, 2543.5] | 0.65 [0.63, 0.67] | 45 [43, 46] | 48 [39, 222] | 0.50 | 0.86 [0.71, 1.13] | 0.04 [0.01, 0.07] | 0.00 | 402 [357, 458] | 3.30 [3.26, 3.33] | 5.4 [4.9, 6.4] | 210 | 0 / 7466 / 13 | – | nan | beyond_gaia_baseline | 295 | False |
| TIC452563490.01_pg | A | 598.1 [596.3, 600.4] | 0.20 [0.12, 0.30] | 85 [84, 87] | 158 [157, 160] | 1.00 | 2.66 [1.99, 3.60] | 0.69 [0.63, 0.74] | 0.97 | 575 [506, 641] | 0.36 [0.34, 0.39] | 22.0 [19.0, 24.8] | 210 | 214 / 621 / 0 | 39 [30, 50] | nan |  | 876 | True |
| TIC40244907.01_gaia | G | 1391.4 [1346.4, 1476.9] | 0.65 [0.57, 0.74] | 44 [40, 49] | 233 [226, 240] | 1.00 | 0.66 [0.52, 0.94] | 0.02 [0.01, 0.05] | 0.00 | 191 [168, 223] | 0.39 [0.36, 0.43] | 4.2 [3.5, 5.6] | 207 | 101 / 993 / 1 | – | nan |  | 779 | True |
| TIC337094559.01_pg | A | 1219.2 [1216.4, 1222.0] | 0.52 [0.50, 0.54] | 105 [105, 106] | 180 [179, 181] | 1.00 | 0.56 [0.47, 0.67] | 0.01 [0.00, 0.02] | 0.00 | 240 [231, 254] | 1.32 [1.30, 1.35] | 5.5 [5.3, 5.9] | 206 | 29 / 6148 / 25 | – | nan |  | 1429 | True |
| TIC103777040.01_gaia | G | 1719.5 [1713.5, 1723.2] | 0.74 [0.73, 0.76] | 120 [119, 121] | 319 [140, 139] | 0.54 | 0.41 [0.38, 0.44] | 0.00 [0.00, 0.01] | 0.00 | 211 [205, 218] | 3.74 [3.71, 3.78] | 4.6 [4.4, 4.9] | 199 | 0 / 89889 / 26 | – | nan | alias_ambiguous | 297 | False |
| TIC115105140.01_gaia | G | 3780.3 [3366.6, 4268.5] | 0.67 [0.63, 0.72] | 48 [39, 55] | 196 [183, 207] | 1.00 | 0.91 [0.68, 1.21] | 0.06 [0.02, 0.13] | 0.04 | 644 [441, 835] | 18.97 [16.37, 21.96] | 5.8 [4.7, 6.9] | 196 | 268 / 393 / 0 | – | nan | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 700 | True |
| TIC301072091.01_pg | A | 2733.8 [2603.0, 2882.9] | 0.33 [0.27, 0.38] | 144 [138, 151] | 332 [323, 344] | 1.00 | 4.44 [3.20, 5.75] | 0.68 [0.62, 0.73] | 0.94 | 1023 [862, 1250] | 2.30 [2.17, 2.50] | 8.8 [7.8, 10.4] | 196 | -0 / 636 / 7 | – | nan | beyond_gaia_baseline | 717 | True |
| TIC176983267.01_gaia | G | 3322.3 [3287.2, 3411.9] | 0.17 [0.14, 0.21] | 147 [139, 157] | 143 [136, 153] | 1.00 | 0.34 [0.26, 0.45] | 0.03 [0.01, 0.07] | 0.00 | 220 [181, 258] | 0.64 [0.60, 0.70] | 1.5 [1.2, 1.7] | 193 | 170 / 1905 / 1 | – | nan |  | 537 | False |
| TIC330234754.01_gaia | G | 403.4 [402.7, 404.1] | 0.79 [0.76, 0.81] | 72 [66, 78] | 332 [327, 337] | 1.00 | 6.50 [5.26, 7.89] | 0.66 [0.61, 0.71] | 0.99 | 364 [335, 389] | 0.20 [0.19, 0.22] | 50.6 [43.9, 55.0] | 193 | 421 / 161 / 4 | – | nan | alias_ambiguous | 1214 | True |
| TIC335265326.01_pg | A | 530.1 [525.8, 535.3] | 0.68 [0.52, 0.78] | 71 [47, 117] | 232 [195, 269] | 0.94 | 7.24 [5.11, 10.09] | 0.35 [0.30, 0.41] | 0.41 | 435 [381, 483] | 0.07 [0.03, 0.12] | 30.1 [21.2, 39.9] | 192 | 711 / 10 / 0 | – | i | e_grid_edge;gaia_acceleration;alias_ambiguous | 358 | False |
| TIC167692429.01_pg | A | 328.8 [328.1, 329.6] | 0.53 [0.49, 0.56] | 86 [85, 88] | 216 [214, 218] | 0.96 | 0.87 [0.75, 1.20] | 0.04 [0.01, 0.10] | 0.00 | 149 [131, 190] | 0.48 [0.47, 0.49] | 13.7 [12.1, 17.1] | 191 | 3 / 3174 / 1 | – | nan |  | 288 | False |
| TIC270622446.01_pg | A | 1700.1 [1677.3, 1728.5] | 0.58 [0.53, 0.65] | 36 [29, 43] | 354 [348, 1] | 0.94 | 1.82 [1.35, 2.89] | 0.05 [0.01, 0.14] | 0.07 | 306 [246, 504] | 3.27 [3.09, 3.56] | 5.0 [4.0, 8.1] | 190 | 17 / 2414 / 3 | – | nan |  | 288 | False |
| TIC345482340.01_pg | A | 44.4 [44.3, 44.4] | 0.37 [0.27, 0.47] | 25 [17, 40] | 148 [128, 162] | 1.00 | 2.46 [1.31, 4.70] | 0.94 [0.19, 0.99] | 0.82 | 48 [44, 52] | 0.33 [0.27, 0.38] | 26.0 [23.3, 29.4] | 188 | 335 / 29 / 0 | – | nan | alias_ambiguous | 371 | False |
| TIC279314488.01_pg | A | 2108.6 [2035.4, 2226.4] | 0.12 [0.10, 0.15] | 106 [105, 107] | 339 [337, 341] | 1.00 | 0.50 [0.39, 0.70] | 0.03 [0.01, 0.07] | 0.00 | 400 [352, 484] | 1.41 [1.31, 1.58] | 4.1 [3.6, 5.0] | 185 | 23 / 2972 / 18 | 45 [34, 56] | nan | beyond_gaia_baseline;alias_ambiguous | 653 | True |
| TIC245950209.01_pg | A | 541.8 [540.6, 543.0] | 0.26 [0.22, 0.31] | 104 [103, 106] | 229 [228, 230] | 1.00 | 1.05 [0.85, 1.25] | 0.06 [0.03, 0.09] | 0.00 | 290 [264, 318] | 2.87 [2.80, 2.93] | 12.4 [11.3, 13.7] | 185 | 130 / 7910 / 30 | – | nan | alias_ambiguous | 1417 | True |
| TIC452955107.01_pg | A | 449.7 [449.0, 450.4] | 0.22 [0.20, 0.25] | 132 [132, 133] | 70 [69, 71] | 1.00 | 7.95 [5.59, 11.24] | 0.99 [0.97, 1.00] | 1.00 | 638 [547, 738] | 2.95 [2.92, 2.98] | 32.5 [27.9, 37.6] | 184 | 47 / 31265 / 681 | – | nan |  | 762 | True |
| TIC176983267.01_pg | A | 2010.5 [1894.9, 2146.3] | 0.19 [0.07, 0.30] | 159 [155, 164] | 312 [291, 341] | 1.00 | 0.20 [0.16, 0.28] | 0.01 [0.00, 0.04] | 0.00 | 69 [63, 74] | 0.32 [0.30, 0.35] | 0.8 [0.7, 0.8] | 183 | 186 / 488 / 0 | – | nan |  | 841 | True |
| TIC164646288.01_pg | A | 192.3 [192.0, 192.6] | 0.08 [0.02, 0.16] | 95 [92, 99] | 42 [37, 47] | 1.00 | 0.58 [0.46, 0.72] | 0.05 [0.03, 0.07] | 0.00 | 84 [75, 92] | 0.22 [0.21, 0.24] | 9.6 [8.6, 10.5] | 180 | 105 / 745 / 4 | – | nan |  | 1352 | True |
| TIC121420805.01_gaia | G | 452.6 [451.6, 453.5] | 0.48 [0.37, 0.59] | 98 [95, 100] | 262 [260, 265] | 1.00 | 3.60 [2.83, 4.84] | 0.64 [0.61, 0.67] | 1.00 | 469 [436, 507] | 0.46 [0.44, 0.48] | 29.5 [26.0, 34.9] | 177 | 162 / 573 / 3 | 20 [15, 25] | nan | alias_ambiguous | 1186 | True |
| TIC11113164.01_pg | A | 1447.4 [1429.8, 1469.4] | 0.48 [0.36, 0.63] | 62 [56, 67] | 84 [78, 90] | 1.00 | 1.44 [1.11, 1.84] | 0.02 [0.01, 0.04] | 0.00 | 365 [325, 403] | 0.19 [0.18, 0.21] | 6.8 [5.6, 8.3] | 174 | 117 / 440 / – | – | nan |  | 994 | True |
| TIC11113164.01_gaia | G | 1450.6 [1431.1, 1470.2] | 0.50 [0.38, 0.60] | 60 [56, 66] | 84 [78, 90] | 1.00 | 1.40 [1.14, 1.79] | 0.02 [0.01, 0.04] | 0.00 | 358 [319, 399] | 0.19 [0.18, 0.21] | 6.7 [5.6, 7.9] | 174 | 117 / 440 / – | – | nan |  | 1360 | True |
| TIC364964726.01_pg | A | 104.6 [104.5, 104.7] | 0.22 [0.15, 0.26] | 59 [57, 62] | 203 [27, 19] | 0.61 | 0.14 [0.11, 0.19] | 0.01 [0.00, 0.02] | 0.00 | 21 [19, 24] | 0.26 [0.25, 0.27] | 4.4 [4.1, 5.1] | 173 | 0 / 1162 / 98 | – | nan | alias_ambiguous | 290 | False |
| TIC65348716.01_gaia | G | 2760.9 [2557.5, 3112.2] | 0.77 [0.74, 0.80] | 88 [87, 89] | 64 [63, 66] | 1.00 | 0.84 [0.60, 1.13] | 0.08 [0.03, 0.13] | 0.03 | 486 [376, 632] | 2.73 [2.49, 3.14] | 9.0 [7.5, 11.4] | 172 | 65 / 2959 / 8 | – | nan | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 657 | True |
| TIC292013448.01_gaia | G | 1604.3 [1583.4, 1631.9] | 0.70 [0.66, 0.75] | 96 [95, 97] | 294 [293, 296] | 1.00 | 1.09 [0.87, 1.48] | 0.05 [0.02, 0.10] | 0.00 | 398 [339, 506] | 2.46 [2.30, 2.64] | 9.2 [7.2, 12.9] | 169 | 140 / 3049 / 2 | – | nan | gaia_scan_alias;alias_ambiguous | 665 | True |
| TIC77320223.01_pg | A | 208.4 [207.5, 208.9] | 0.15 [0.07, 0.21] | 85 [82, 87] | 2 [184, 7] | 0.51 | 0.55 [0.45, 0.69] | 0.01 [0.00, 0.03] | 0.00 | 94 [88, 102] | 0.44 [0.42, 0.45] | 10.1 [9.4, 10.9] | 169 | – / 1145 / 28 | – | nan |  | 281 | False |
| TIC441406061.01_pg | A | 2274.9 [2180.5, 2579.7] | 0.78 [0.35, 0.92] | 77 [71, 80] | 223 [221, 226] | 1.00 | 0.47 [0.35, 0.60] | 0.01 [0.00, 0.03] | 0.00 | 256 [184, 301] | 1.01 [0.78, 1.17] | 5.9 [3.3, 9.8] | 165 | 56 / 1378 / 14 | – | nan | beyond_gaia_baseline | 315 | False |
| TIC39643723.01_pg | A | 281.2 [279.7, 282.6] | 0.17 [0.05, 0.32] | 97 [90, 103] | 16 [9, 24] | 1.00 | 1.20 [0.91, 1.51] | 0.37 [0.31, 0.42] | 0.46 | 221 [201, 247] | 0.13 [0.12, 0.14] | 17.5 [15.9, 20.1] | 163 | 489 / 166 / 0 | – | nan | alias_ambiguous | 1095 | True |
| TIC26542657.01_pg | A | 575.7 [574.2, 576.8] | 0.46 [0.41, 0.52] | 89 [82, 97] | 164 [150, 175] | 1.00 | 11.18 [3.88, 13.89] | 1.00 [0.68, 1.00] | 1.00 | 1177 [607, 1292] | 1.63 [1.54, 1.75] | 57.3 [28.8, 62.5] | 163 | 460 / 130 / 372 | – | nan |  | 474 | False |
| TIC471013508.01_pg | A | 2005.2 [1927.3, 2099.7] | 0.33 [0.27, 0.39] | 78 [77, 79] | 31 [30, 33] | 1.00 | 1.67 [1.17, 2.52] | 0.04 [0.01, 0.12] | 0.13 | 695 [611, 960] | 0.74 [0.72, 0.77] | 8.4 [7.4, 11.2] | 162 | 22 / 4109 / 5 | – | nan | beyond_gaia_baseline | 431 | False |
| TIC183469904.01_pg | A | 326.1 [325.1, 327.1] | 0.44 [0.40, 0.49] | 61 [59, 63] | 326 [323, 328] | 0.98 | 1.70 [1.26, 2.40] | 0.04 [0.02, 0.08] | 0.00 | 175 [154, 208] | 0.37 [0.36, 0.38] | 13.5 [11.9, 16.0] | 162 | 2 / 2372 / 31 | 85 [80, 88] | nan |  | 298 | False |
| TIC280055342.01_pg | A | 244.8 [244.4, 245.1] | 0.66 [0.62, 0.71] | 115 [112, 117] | 15 [13, 17] | 1.00 | 1.06 [0.78, 1.50] | 0.17 [0.10, 0.60] | 0.27 | 172 [137, 209] | 1.08 [1.03, 1.15] | 21.2 [16.3, 27.6] | 157 | 58 / 6328 / 0 | 36 [27, 47] | nan | e_grid_edge | 686 | True |
| TIC219423316.01_gaia | G | 1474.3 [1455.6, 1491.8] | 0.29 [0.26, 0.32] | 130 [129, 131] | 222 [221, 224] | 1.00 | 2.52 [1.97, 3.48] | 0.62 [0.59, 0.64] | 0.98 | 797 [717, 893] | 3.59 [3.52, 3.68] | 12.4 [11.2, 13.8] | 155 | 57 / 18002 / 4 | – | nan | alias_ambiguous | 1097 | True |
| TIC219423316.01_pg | A | 1475.4 [1454.6, 1492.3] | 0.29 [0.26, 0.32] | 130 [128, 131] | 222 [221, 224] | 1.00 | 2.55 [1.95, 3.40] | 0.62 [0.59, 0.64] | 0.98 | 793 [712, 884] | 3.60 [3.52, 3.69] | 12.5 [11.2, 13.8] | 155 | 57 / 18104 / 4 | – | nan | alias_ambiguous | 1296 | True |
| TIC155915231.01_pg | A | 80.3 [80.2, 80.4] | 0.39 [0.30, 0.49] | 66 [48, 95] | 158 [125, 187] | 0.94 | 0.89 [0.69, 1.28] | 0.20 [0.12, 0.35] | 0.15 | 63 [59, 66] | 0.10 [0.04, 0.15] | 20.1 [18.4, 22.2] | 153 | 346 / 6 / 29 | – | i | alias_ambiguous | 444 | False |
| TIC401889117.01_pg | A | 2110.3 [2094.7, 2136.4] | 0.80 [0.71, 0.86] | 94 [90, 98] | 20 [17, 23] | 0.98 | 0.07 [0.03, 0.10] | 0.02 [0.00, 0.04] | 0.28 | 43 [22, 63] | 0.72 [0.66, 0.77] | 1.2 [0.5, 1.8] | 148 | 36 / 725 / 0 | 13 [8, 18] | nan | beyond_gaia_baseline;gaia_acceleration | 414 | False |
| TIC335720078.01_pg | A | 992.0 [986.3, 998.5] | 0.29 [0.24, 0.35] | 157 [153, 162] | 186 [176, 194] | 1.00 | 0.84 [0.61, 1.33] | 0.11 [0.05, 0.22] | 0.12 | 141 [120, 171] | 1.35 [1.32, 1.39] | 3.3 [2.8, 4.0] | 147 | 62 / 5427 / 16 | – | nan | alias_ambiguous | 553 | False |
| TIC175182754.01_gaia | G | 2227.8 [2065.2, 2380.0] | 0.63 [0.47, 0.80] | 107 [98, 118] | 1 [357, 9] | 1.00 | 0.46 [0.35, 0.61] | 0.01 [0.00, 0.03] | 0.00 | 138 [117, 176] | 0.54 [0.45, 0.68] | 2.1 [1.6, 3.1] | 145 | 54 / 455 / 2 | – | nan | alias_ambiguous | 648 | True |
| TIC273571987.01_pg | A | 656.3 [652.1, 660.0] | 0.47 [0.39, 0.55] | 96 [93, 98] | 345 [342, 347] | 1.00 | 0.60 [0.40, 0.88] | 0.32 [0.14, 0.71] | 0.38 | 324 [242, 408] | 1.25 [1.19, 1.31] | 14.0 [10.4, 17.4] | 145 | 22 / 675 / – | – | nan |  | 1088 | True |
| TIC320228013.01_pg | A | 1204.9 [1191.9, 1215.5] | 0.79 [0.75, 0.82] | 112 [109, 114] | 180 [176, 184] | 1.00 | 2.38 [1.74, 3.39] | 0.95 [0.75, 0.99] | 0.99 | 946 [837, 1158] | 0.34 [0.31, 0.36] | 29.2 [24.7, 35.5] | 144 | 88 / 821 / 2 | – | nan | e_grid_edge | 727 | True |
| TIC261136311.01_pg | A | 3079.1 [2878.4, 3482.3] | 0.60 [0.43, 0.76] | 43 [22, 63] | 264 [244, 279] | 1.00 | 0.02 [0.01, 0.03] | 0.03 [0.02, 0.04] | 0.90 | 15 [13, 16] | 0.15 [0.11, 0.27] | 0.1 [0.1, 0.2] | 143 | 197 / 77 / 5 | – | nan | beyond_gaia_baseline;gaia_acceleration | 421 | False |
| TIC170937974.01_pg | A | 412.8 [411.3, 414.4] | 0.21 [0.12, 0.30] | 134 [130, 139] | 210 [204, 217] | 1.00 | 0.36 [0.29, 0.46] | 0.03 [0.01, 0.05] | 0.00 | 71 [63, 83] | 0.18 [0.17, 0.19] | 3.9 [3.4, 4.5] | 143 | 116 / 471 / 2 | – | nan |  | 1211 | True |
| TIC198008281.01_pg | A | 138.2 [138.0, 138.4] | 0.37 [0.33, 0.43] | 128 [125, 131] | 261 [252, 74] | 0.51 | 0.42 [0.33, 0.61] | 0.02 [0.01, 0.06] | 0.00 | 40 [35, 51] | 0.62 [0.60, 0.65] | 7.1 [6.4, 9.2] | 142 | – / 2075 / 297 | – | nan |  | 302 | False |
| TIC410359089.01_gaia | G | 4839.0 [4810.4, 4872.9] | 0.41 [0.39, 0.43] | 125 [124, 126] | 328 [323, 332] | 0.76 | 0.70 [0.62, 0.81] | 0.01 [0.00, 0.01] | 0.00 | 611 [578, 685] | 12.28 [11.69, 13.03] | 3.1 [2.9, 3.4] | 140 | 1 / 44781 / 58 | – | nan | beyond_gaia_baseline;alias_ambiguous | 272 | False |
| TIC166624433.01_pg | A | 174.6 [174.1, 175.2] | 0.54 [0.39, 0.66] | 77 [73, 81] | 331 [326, 335] | 1.00 | 3.97 [3.11, 5.05] | 0.65 [0.60, 0.74] | 1.00 | 280 [252, 318] | 1.74 [1.45, 2.38] | 44.0 [37.1, 52.6] | 139 | 404 / 69 / – | 18 [11, 25] | nan |  | 532 | False |
| TIC410359089.01_pg | A | 2865.8 [2694.3, 2976.6] | 0.26 [0.25, 0.28] | 134 [133, 136] | 327 [324, 329] | 1.00 | 0.56 [0.44, 0.70] | 0.03 [0.01, 0.06] | 0.00 | 324 [268, 397] | 6.14 [5.66, 6.57] | 2.6 [2.2, 3.1] | 139 | 4 / 39856 / 51 | – | nan | beyond_gaia_baseline;alias_ambiguous | 328 | False |
| TIC258837989.01_gaia | G | 381.7 [380.3, 382.9] | 0.41 [0.35, 0.46] | 109 [105, 115] | 82 [80, 83] | 1.00 | 3.64 [2.67, 4.56] | 0.63 [0.57, 0.68] | 0.90 | 426 [359, 478] | 1.21 [1.10, 1.32] | 27.1 [22.8, 30.7] | 136 | 51 / 2484 / 36 | 21 [14, 29] | nan |  | 952 | True |
| TIC36883123.01_gaia | G | 2848.1 [2839.7, 2851.7] | 0.41 [0.36, 0.46] | 36 [17, 44] | 244 [234, 58] | 0.51 | 0.96 [0.82, 1.12] | 0.02 [0.01, 0.05] | 0.02 | 477 [230, 584] | 8.38 [7.57, 8.88] | 4.1 [2.1, 5.2] | 136 | 0 / 1107 / 172 | – | nan | e_grid_edge;alias_ambiguous | 305 | False |
| TIC296672022.01_gaia | G | 2576.3 [2555.0, 2581.3] | 0.42 [0.30, 0.54] | 65 [57, 73] | 17 [4, 191] | 0.53 | 0.11 [0.06, 0.15] | 0.02 [0.01, 0.04] | 0.00 | 100 [74, 144] | 0.38 [0.36, 0.43] | 0.9 [0.7, 1.4] | 135 | – / 447 / 19 | – | nan | alias_ambiguous | 268 | False |
| TIC316250867.01_pg | A | 1246.0 [1220.8, 1267.2] | 0.67 [0.58, 0.76] | 61 [53, 67] | 33 [28, 36] | 1.00 | 2.24 [1.76, 2.93] | 0.57 [0.25, 0.64] | 0.81 | 716 [604, 810] | 0.78 [0.70, 0.91] | 17.4 [13.4, 21.8] | 134 | 140 / 968 / 0 | – | nan | alias_ambiguous | 859 | True |
| TIC240873079.01_pg | A | 590.6 [585.5, 596.0] | 0.60 [0.49, 0.69] | 75 [72, 77] | 284 [281, 287] | 1.00 | 0.72 [0.57, 0.91] | 0.01 [0.00, 0.02] | 0.00 | 212 [188, 242] | 0.81 [0.73, 0.91] | 10.0 [8.1, 12.8] | 131 | 127 / 1380 / 1 | – | nan | alias_ambiguous | 1006 | True |
| TIC85785338.01_pg | A | 2965.0 [2784.5, 3280.9] | 0.93 [0.89, 0.94] | 165 [161, 170] | 44 [40, 49] | 1.00 | 0.27 [0.21, 0.40] | 0.02 [0.00, 0.05] | 0.00 | 35 [31, 38] | 1.62 [1.37, 1.98] | 1.6 [1.1, 2.0] | 130 | 108 / 328 / 14 | – | nan | e_grid_edge;beyond_gaia_baseline | 631 | False |
| TIC61730680.01_pg | A | 1169.2 [1013.4, 1266.7] | 0.52 [0.14, 0.78] | 138 [114, 151] | 80 [336, 155] | 0.71 | 0.98 [0.65, 1.35] | 0.36 [0.33, 0.43] | 0.47 | 325 [247, 399] | 0.13 [0.06, 0.18] | 7.8 [5.5, 14.1] | 130 | 186 / 13 / 22 | – | i | e_grid_edge;alias_ambiguous | 354 | False |
| TIC71298511.01_gaia | G | 1070.1 [1062.2, 1077.0] | 0.77 [0.57, 0.87] | 89 [85, 92] | 54 [50, 58] | 1.00 | 0.38 [0.28, 0.49] | 0.02 [0.01, 0.03] | 0.00 | 143 [116, 168] | 0.29 [0.24, 0.37] | 4.9 [3.0, 7.3] | 128 | 117 / 152 / 5 | – | nan | e_grid_edge;alias_ambiguous | 624 | False |
| TIC255744818.01_pg | A | 1760.5 [1724.2, 1796.7] | 0.34 [0.31, 0.37] | 76 [75, 77] | 87 [86, 88] | 1.00 | 0.66 [0.49, 0.90] | 0.04 [0.01, 0.08] | 0.00 | 359 [308, 432] | 1.24 [1.21, 1.27] | 5.0 [4.3, 6.0] | 128 | 14 / 6360 / 16 | – | nan |  | 1059 | True |
| TIC255744818.01_gaia | G | 1765.8 [1727.8, 1806.0] | 0.34 [0.31, 0.37] | 76 [75, 77] | 87 [86, 88] | 1.00 | 0.70 [0.55, 0.91] | 0.04 [0.01, 0.08] | 0.00 | 367 [307, 441] | 1.25 [1.22, 1.28] | 5.1 [4.3, 6.1] | 128 | 14 / 6360 / 16 | – | nan |  | 1118 | True |
| TIC59834339.01_pg | A | 395.7 [393.5, 397.6] | 0.56 [0.50, 0.63] | 73 [62, 82] | 311 [305, 320] | 0.94 | 0.68 [0.53, 0.85] | 0.02 [0.01, 0.04] | 0.00 | 170 [138, 196] | 1.07 [0.99, 1.16] | 12.8 [11.0, 14.5] | 126 | -1 / 335 / 650 | – | nan | alias_ambiguous | 290 | False |
| TIC408552008.01_gaia | G | 366.2 [364.8, 367.8] | 0.27 [0.09, 0.55] | 98 [91, 102] | 245 [232, 259] | 1.00 | 0.25 [0.17, 0.36] | 0.27 [0.24, 0.39] | 0.17 | 138 [119, 169] | 1.12 [0.94, 1.42] | 9.0 [7.5, 11.9] | 123 | 81 / 959 / 0 | – | nan | gaia_scan_alias;alias_ambiguous | 420 | False |
| TIC424508303.01_pg | A | 1067.1 [1055.5, 1076.3] | 0.79 [0.72, 0.84] | 87 [84, 90] | 211 [208, 214] | 1.00 | 3.69 [2.33, 5.31] | 0.18 [0.07, 0.64] | 0.47 | 749 [515, 954] | 2.68 [2.41, 3.03] | 26.2 [17.6, 35.2] | 123 | 22 / 559 / 2 | – | nan | e_grid_edge;alias_ambiguous | 796 | True |
| TIC330234754.01_pg | A | 127.1 [126.9, 127.3] | 0.61 [0.55, 0.64] | 45 [37, 58] | 168 [155, 181] | 1.00 | 5.18 [3.92, 7.17] | 0.67 [0.57, 0.76] | 0.87 | 143 [132, 153] | 0.11 [0.10, 0.14] | 38.7 [33.9, 42.2] | 121 | 269 / 52 / 0 | – | nan | alias_ambiguous | 713 | True |
| TIC11480287.01_pg | A | 420.1 [417.1, 423.2] | 0.25 [0.11, 0.40] | 23 [16, 31] | 77 [51, 98] | 1.00 | 1.28 [0.92, 1.94] | 0.05 [0.02, 0.14] | 0.09 | 86 [73, 107] | 0.13 [0.12, 0.15] | 4.8 [4.2, 6.0] | 116 | 89 / 268 / 1 | – | nan | alias_ambiguous | 558 | False |
| TIC140346195.01_pg | A | 60.6 [60.6, 60.7] | 0.58 [0.53, 0.61] | 163 [143, 172] | 211 [141, 341] | 0.51 | 0.09 [0.04, 0.18] | 0.02 [0.00, 0.05] | 0.34 | 2 [1, 4] | 0.07 [0.02, 0.15] | 0.9 [0.3, 1.9] | 115 | – / 9 / 1673 | – | nan | alias_ambiguous | 271 | False |
| TIC240911922.01_pg | A | 381.1 [377.1, 384.4] | 0.51 [0.37, 0.56] | 142 [121, 169] | 206 [145, 342] | 0.50 | 1.10 [0.67, 2.01] | 0.04 [0.01, 0.94] | 0.30 | 126 [38, 337] | 1.27 [1.07, 1.45] | 9.2 [2.7, 23.6] | 115 | – / 131 / 17 | – | nan | alias_ambiguous | 314 | False |
| TIC468754960.01_pg | A | 918.6 [906.2, 935.8] | 0.11 [0.03, 0.23] | 118 [115, 122] | 291 [284, 297] | 0.97 | 0.10 [0.04, 0.15] | 0.04 [0.02, 0.05] | 0.20 | 51 [21, 67] | 0.08 [0.07, 0.09] | 1.2 [0.5, 1.6] | 113 | 20 / 258 / 30 | 30 [23, 38] | nan |  | 306 | False |
| TIC359618989.01_pg | A | 177.7 [175.7, 179.7] | 0.22 [0.07, 0.48] | 29 [18, 103] | 262 [221, 333] | 0.89 | 5.73 [2.34, 11.11] | 0.79 [0.06, 0.97] | 0.65 | 146 [127, 179] | 0.32 [0.15, 0.46] | 18.5 [16.3, 25.9] | 112 | 228 / 20 / 0 | – | i | alias_ambiguous | 314 | False |
| TIC90911675.01_pg | A | 2455.7 [2357.0, 2554.8] | 0.71 [0.64, 0.77] | 48 [43, 53] | 245 [236, 252] | 0.98 | 0.49 [0.35, 0.69] | 0.05 [0.01, 0.10] | 0.01 | 230 [177, 317] | 0.47 [0.43, 0.53] | 4.0 [2.9, 5.4] | 110 | 24 / 710 / 3 | – | nan | beyond_gaia_baseline | 645 | True |
| TIC90911675.01_gaia | G | 2464.6 [2366.0, 2552.2] | 0.71 [0.65, 0.76] | 48 [43, 53] | 245 [237, 252] | 0.99 | 0.46 [0.35, 0.64] | 0.04 [0.01, 0.08] | 0.00 | 223 [180, 285] | 0.48 [0.43, 0.53] | 3.8 [3.0, 5.0] | 110 | 24 / 710 / 3 | – | nan | beyond_gaia_baseline | 862 | True |
| TIC470208013.01_pg | A | 204.9 [203.7, 206.0] | 0.39 [0.25, 0.52] | 84 [56, 119] | 224 [120, 328] | 0.63 | 1.16 [0.91, 1.62] | 0.36 [0.28, 0.44] | 0.43 | 157 [149, 166] | 0.09 [0.03, 0.21] | 18.7 [16.9, 21.7] | 110 | 378 / 3 / 0 | – | i | e_grid_edge;alias_ambiguous | 509 | False |
| TIC260502102.01_pg | A | 1605.5 [1598.2, 1608.7] | 0.77 [0.63, 0.83] | 91 [87, 95] | 327 [323, 331] | 1.00 | 0.15 [0.10, 0.21] | 0.04 [0.03, 0.05] | 0.00 | 123 [102, 151] | 0.77 [0.63, 0.92] | 2.8 [2.1, 3.8] | 105 | 25 / 333 / 8 | – | nan | e_grid_edge | 608 | False |
| TIC345482340.01_gaia | G | 2006.5 [1907.8, 2169.7] | 0.57 [0.35, 0.90] | 51 [17, 63] | 103 [81, 160] | 0.95 | 1.47 [0.45, 2.12] | 0.58 [0.04, 0.72] | 0.58 | 802 [142, 1042] | 1.67 [1.36, 2.59] | 10.8 [1.6, 25.9] | 105 | 100 / 381 / 1 | – | nan | alias_ambiguous | 284 | False |
| TIC153166843.01_pg | A | 1780.7 [1726.2, 1829.0] | 0.87 [0.78, 0.92] | 54 [33, 71] | 240 [217, 257] | 1.00 | 0.06 [0.04, 0.08] | 0.03 [0.01, 0.04] | 0.45 | 26 [21, 31] | 0.20 [0.18, 0.23] | 0.9 [0.6, 1.4] | 103 | 39 / 184 / 9 | – | nan | e_grid_edge;gaia_acceleration | 455 | False |
| TIC335499997.01_pg | A | 52.6 [52.6, 52.7] | 0.38 [0.27, 0.45] | 94 [88, 101] | 169 [158, 185] | 1.00 | 19.09 [17.15, 19.74] | 1.00 [1.00, 1.00] | 0.89 | 301 [281, 313] | 0.74 [0.69, 0.85] | 144.9 [136.2, 151.9] | 103 | 224 / 22 / 0 | – | nan | alias_ambiguous | 576 | False |
| TIC373702832.01_pg | A | 1001.9 [985.2, 1015.9] | 0.54 [0.43, 0.63] | 37 [27, 44] | 314 [296, 330] | 1.00 | 1.46 [1.01, 2.27] | 0.14 [0.06, 0.50] | 0.20 | 250 [195, 303] | 0.16 [0.15, 0.18] | 7.3 [5.6, 9.1] | 102 | 35 / 295 / – | – | nan |  | 786 | True |
| TIC13968858.01_pg | A | 292.5 [291.1, 293.9] | 0.42 [0.32, 0.53] | 83 [81, 86] | 327 [324, 330] | 1.00 | 1.35 [1.27, 1.39] | 0.01 [0.00, 0.03] | 0.00 | 276 [250, 301] | 0.31 [0.30, 0.33] | 24.6 [22.9, 27.7] | 102 | 8 / 781 / – | – | nan |  | 354 | False |
| TIC461662516.01_gaia | G | 916.4 [902.2, 931.0] | 0.39 [0.28, 0.49] | 21 [14, 31] | 238 [219, 259] | 1.00 | 0.44 [0.32, 0.74] | 0.08 [0.03, 0.19] | 0.05 | 89 [74, 107] | 2.19 [2.05, 2.35] | 2.4 [2.0, 2.8] | 100 | -26 / 19840 / 2 | – | nan | alias_ambiguous | 531 | False |
| TIC167304040.01_pg | A | 1200.4 [1167.3, 1246.5] | 0.41 [0.24, 0.53] | 89 [81, 95] | 245 [230, 255] | 1.00 | 0.35 [0.25, 0.49] | 0.05 [0.05, 0.05] | 0.00 | 121 [107, 137] | 0.11 [0.08, 0.14] | 2.6 [2.2, 3.1] | 99 | 667 / -47 / 1 | – | nan | e_grid_edge;gaia_acceleration | 857 | True |
| TIC90716944.01_pg | A | 1042.4 [1009.5, 1079.3] | 0.41 [0.23, 0.59] | 94 [87, 105] | 220 [129, 313] | 0.54 | 0.01 [0.01, 0.03] | 0.01 [0.01, 0.02] | 0.68 | 8 [4, 22] | 0.20 [0.17, 0.23] | 0.2 [0.1, 0.6] | 98 | – / 40 / 87 | 10 [5, 18] | nan | e_grid_edge | 322 | False |
| TIC390661644.01_pg | A | 1131.8 [1103.7, 1172.2] | 0.09 [0.03, 0.19] | 125 [121, 130] | 286 [118, 99] | 0.60 | 3.04 [1.30, 4.54] | 0.08 [0.02, 0.74] | 0.45 | 590 [400, 868] | 0.90 [0.86, 0.94] | 11.6 [7.7, 16.8] | 98 | 0 / 774 / 25 | 41 [34, 49] | i;M3 |  | 300 | False |
| TIC356820646.01_gaia | G | 1050.8 [1028.1, 1070.9] | 0.58 [0.44, 0.71] | 149 [139, 158] | 324 [305, 342] | 1.00 | 0.10 [0.07, 0.15] | 0.02 [0.00, 0.03] | 0.02 | 29 [26, 33] | 0.11 [0.10, 0.13] | 0.8 [0.6, 1.0] | 96 | 105 / 152 / 0 | 60 [50, 70] | nan |  | 899 | True |
| TIC307304908.01_pg | A | 2789.6 [2271.4, 3155.0] | 0.68 [0.37, 0.86] | 41 [18, 84] | 214 [66, 294] | 0.53 | 0.02 [0.01, 0.07] | 0.02 [0.00, 0.05] | 0.78 | 6 [1, 18] | 0.16 [0.00, 0.29] | 0.1 [0.0, 0.3] | 96 | 0 / 473 / 15 | – | i;M3 | beyond_gaia_baseline | 316 | False |
| TIC417175621.01_pg | A | 546.9 [536.5, 554.7] | 0.50 [0.33, 0.65] | 69 [59, 84] | 76 [54, 98] | 0.97 | 2.34 [1.85, 3.09] | 0.48 [0.27, 0.56] | 0.64 | 400 [377, 428] | 1.50 [1.07, 1.90] | 19.9 [17.5, 24.0] | 94 | 3771 / 25 / 1 | 26 [14, 41] | nan | e_grid_edge;alias_ambiguous | 385 | False |
| TIC439519959.01_pg | A | 2326.7 [2241.6, 2452.3] | 0.30 [0.16, 0.47] | 122 [111, 144] | 288 [279, 306] | 0.99 | 0.46 [0.35, 0.63] | 0.01 [0.00, 0.02] | 0.00 | 176 [126, 226] | 0.25 [0.23, 0.30] | 1.8 [1.3, 2.2] | 94 | 52 / 322 / 3 | – | nan | beyond_gaia_baseline;gaia_acceleration | 582 | False |
| TIC339752629.01_pg | A | 62.0 [61.9, 62.1] | 0.15 [0.06, 0.31] | 110 [55, 156] | 24 [263, 136] | 0.52 | 1.64 [1.11, 7.59] | 0.53 [0.14, 1.00] | 0.61 | 78 [69, 89] | – | 28.2 [25.4, 31.7] | 93 | 159 / – / 81 | – | i | alias_ambiguous | 417 | False |
| TIC461662516.01_pg | A | 21.6 [21.6, 21.7] | 0.51 [0.40, 0.63] | 34 [12, 118] | 119 [81, 170] | 0.88 | 0.70 [0.34, 2.64] | 0.12 [0.03, 0.97] | 0.41 | 13 [12, 15] | 0.23 [0.15, 0.59] | 17.5 [14.7, 21.7] | 90 | 169 / 13 / 6 | – | i | alias_ambiguous | 354 | False |
| TIC404123632.01_pg | A | 102.6 [102.4, 102.8] | 0.43 [0.34, 0.50] | 100 [55, 142] | 89 [334, 226] | 0.51 | 0.09 [0.06, 0.16] | 0.03 [0.01, 0.04] | 0.29 | 8 [6, 10] | 0.03 [0.01, 0.07] | 2.0 [1.4, 2.6] | 89 | -0 / -0 / 190 | – | i |  | 301 | False |
| TIC297701617.01_pg | A | 260.5 [259.1, 263.2] | 0.30 [0.18, 0.37] | 152 [120, 173] | 108 [307, 142] | 0.54 | 0.02 [0.01, 0.05] | 0.01 [0.01, 0.02] | 0.79 | 1 [0, 4] | 0.09 [0.06, 0.12] | 0.1 [0.0, 0.4] | 87 | – / 22 / 45 | 63 [37, 83] | i | alias_ambiguous | 336 | False |
| TIC212344482.01_pg | A | 2082.6 [1839.6, 2278.5] | 0.62 [0.47, 0.80] | 108 [70, 137] | 193 [180, 213] | 1.00 | 0.51 [0.32, 0.78] | 0.04 [0.01, 0.11] | 0.04 | 291 [235, 379] | 2.44 [2.20, 2.77] | 4.7 [3.2, 8.3] | 87 | 41 / 1453 / – | – | i | alias_ambiguous | 473 | False |
| TIC255908136.01_pg | A | 848.0 [821.8, 868.2] | 0.82 [0.78, 0.85] | 98 [89, 108] | 48 [38, 57] | 1.00 | 0.20 [0.15, 0.25] | 0.04 [0.02, 0.05] | 0.00 | 87 [77, 107] | 0.30 [0.25, 0.36] | 4.7 [4.1, 5.4] | 86 | 213 / 51 / 7 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 480 | False |
| TIC238742795.01_pg | A | 870.6 [861.9, 877.2] | 0.37 [0.31, 0.42] | 81 [18, 133] | 184 [64, 304] | 0.52 | 0.73 [0.47, 2.61] | 0.04 [0.01, 0.49] | 0.19 | 154 [134, 182] | – | 4.3 [3.8, 5.2] | 86 | 113 / – / 685 | – | i | alias_ambiguous | 369 | False |
| TIC175182754.01_pg | A | 100.1 [99.8, 100.5] | 0.34 [0.11, 0.48] | 144 [132, 155] | 41 [11, 68] | 0.95 | 4.16 [2.15, 7.31] | 0.19 [0.06, 0.57] | 0.36 | 91 [44, 138] | 0.27 [0.22, 0.31] | 21.9 [10.2, 32.4] | 85 | 0 / 77 / 5 | – | nan | alias_ambiguous | 368 | False |
| TIC307488184.01_pg | A | 99.2 [98.9, 99.5] | 0.09 [0.03, 0.17] | 175 [171, 177] | 176 [146, 205] | 0.98 | 0.73 [0.50, 1.41] | 0.05 [0.01, 0.63] | 0.19 | 8 [5, 11] | 0.81 [0.67, 0.93] | 1.8 [1.1, 2.5] | 83 | 0 / 106 / 0 | 85 [80, 88] | nan | alias_ambiguous | 404 | False |
| TIC220082557.01_pg | A | 1408.2 [1379.4, 1426.2] | 0.65 [0.50, 0.79] | 82 [76, 89] | 171 [164, 178] | 1.00 | 3.14 [2.19, 4.32] | 0.56 [0.18, 0.63] | 0.73 | 978 [769, 1141] | 0.17 [0.15, 0.21] | 20.1 [16.2, 25.7] | 83 | 78 / 166 / – | – | nan |  | 862 | True |
| TIC315810194.01_pg | A | 1545.2 [1494.5, 1584.4] | 0.65 [0.49, 0.78] | 96 [94, 99] | 256 [252, 259] | 1.00 | 1.13 [0.79, 1.57] | 0.28 [0.20, 0.49] | 0.32 | 678 [583, 786] | 1.01 [0.83, 1.29] | 12.7 [10.8, 16.1] | 82 | 67 / 213 / – | – | nan | e_grid_edge | 816 | True |
| TIC177118177.01_pg | A | 1349.2 [1325.9, 1376.7] | 0.15 [0.08, 0.22] | 81 [78, 83] | 9 [7, 11] | 1.00 | 0.78 [0.64, 0.98] | 0.01 [0.00, 0.03] | 0.00 | 377 [354, 410] | 0.62 [0.60, 0.64] | 6.2 [5.8, 6.8] | 82 | 18 / 1494 / 7 | – | nan |  | 1072 | True |
| TIC159803421.01_pg | A | 1783.4 [1750.5, 1816.8] | 0.70 [0.64, 0.80] | 40 [16, 106] | 27 [6, 51] | 0.97 | 0.10 [0.04, 0.21] | 0.02 [0.00, 0.05] | 0.19 | 42 [27, 53] | 3.17 [0.95, 6.03] | 0.9 [0.5, 1.3] | 82 | 26 / 22 / 2421 | – | i |  | 323 | False |
| TIC303441920.01_pg | A | 490.5 [488.1, 493.2] | 0.74 [0.71, 0.78] | 166 [162, 170] | 194 [163, 222] | 1.00 | 1.44 [1.10, 2.03] | 0.04 [0.01, 0.10] | 0.00 | 46 [35, 66] | 0.72 [0.68, 0.75] | 3.9 [3.0, 5.2] | 81 | 19 / 2144 / 4 | – | nan | alias_ambiguous | 550 | False |
| TIC159803421.01_gaia | G | 1777.7 [1744.9, 1816.5] | 0.68 [0.63, 0.84] | 137 [51, 163] | 34 [13, 52] | 0.97 | 0.12 [0.06, 0.24] | 0.01 [0.00, 0.04] | 0.11 | 44 [32, 56] | 4.00 [1.68, 6.62] | 0.9 [0.6, 1.6] | 80 | 26 / 19 / 2266 | – | i |  | 327 | False |
| TIC158113583.01_pg | A | 469.8 [467.5, 471.9] | 0.61 [0.52, 0.71] | 87 [84, 91] | 307 [303, 311] | 1.00 | 0.15 [0.12, 0.19] | 0.01 [0.00, 0.01] | 0.00 | 47 [42, 54] | 0.14 [0.13, 0.16] | 2.8 [2.4, 3.6] | 78 | 36 / 236 / 8 | – | nan | e_grid_edge | 1165 | True |
| TIC140288359.01_pg | A | 216.3 [215.7, 216.9] | 0.23 [0.15, 0.29] | 122 [118, 127] | 353 [349, 357] | 0.97 | 0.82 [0.65, 1.25] | 0.03 [0.01, 0.09] | 0.00 | 83 [69, 118] | 1.34 [1.24, 1.44] | 8.6 [7.2, 12.1] | 75 | 2 / 1163 / 171 | – | nan | alias_ambiguous | 321 | False |
| TIC124199788.01_pg | A | 12.6 [12.6, 12.6] | 0.03 [0.01, 0.04] | 81 [64, 95] | 49 [260, 71] | 0.68 | 0.01 [0.00, 0.05] | 0.04 [0.01, 0.05] | 0.55 | 1 [0, 3] | 0.12 [0.10, 0.15] | 1.1 [0.5, 5.1] | 75 | 0 / 17 / 42 | – | i | alias_ambiguous | 348 | False |
| TIC219699532.01_gaia | G | 897.0 [892.6, 902.1] | 0.67 [0.62, 0.74] | 43 [29, 51] | 216 [212, 221] | 0.98 | 0.56 [0.43, 0.80] | 0.05 [0.02, 0.13] | 0.03 | 137 [93, 180] | 2.06 [1.99, 2.13] | 6.0 [4.4, 7.7] | 74 | 6 / 6437 / – | – | nan | alias_ambiguous | 359 | False |
| TIC220318793.01_gaia | G | 122.0 [121.8, 122.3] | 0.49 [0.38, 0.59] | 81 [78, 84] | 239 [234, 243] | 1.00 | 1.15 [0.91, 1.31] | 0.54 [0.39, 0.74] | 0.45 | 152 [125, 170] | 0.37 [0.34, 0.41] | 35.1 [29.5, 39.7] | 73 | 34 / 298 / 0 | – | nan | gaia_scan_alias;alias_ambiguous | 999 | True |
| TIC197760286.01_pg | A | 11.9 [11.8, 12.0] | 0.41 [0.25, 0.46] | 139 [62, 163] | 258 [150, 9] | 0.57 | 0.04 [0.01, 1.16] | 0.01 [0.00, 0.04] | 0.50 | 1 [0, 9] | 0.01 [0.00, 0.27] | 1.3 [0.2, 20.8] | 72 | – / 13 / 65 | – | i;M3 | alias_ambiguous | 342 | False |
| TIC5364915.01_pg | A | 363.1 [353.3, 368.0] | 0.36 [0.17, 0.52] | 123 [29, 172] | 214 [116, 346] | 0.55 | 0.03 [0.01, 0.24] | 0.01 [0.00, 0.03] | 0.56 | 2 [0, 7] | 0.06 [0.01, 0.24] | 0.1 [0.0, 0.5] | 71 | -0 / 5 / 53 | – | i;M3 | alias_ambiguous | 325 | False |
| TIC180730928.01_pg | A | 238.2 [236.9, 239.5] | 0.75 [0.60, 0.82] | 139 [127, 149] | 12 [337, 46] | 0.99 | 2.25 [1.48, 3.29] | 0.15 [0.06, 0.27] | 0.13 | 126 [103, 159] | 0.20 [0.16, 0.24] | 18.0 [13.7, 24.0] | 70 | 80 / 98 / 4 | – | nan | e_grid_edge | 627 | False |
| TIC422844353.01_pg | A | 169.5 [166.7, 179.8] | 0.21 [0.08, 0.33] | 121 [45, 165] | 82 [334, 207] | 0.55 | 0.01 [0.00, 0.04] | 0.01 [0.00, 0.03] | 0.80 | 1 [0, 5] | 0.02 [0.00, 0.06] | 0.1 [0.0, 0.6] | 70 | -0 / -0 / 62 | – | i | e_grid_edge | 309 | False |
| TIC140659978.01_pg | A | 952.1 [940.6, 965.3] | 0.45 [0.27, 0.59] | 95 [88, 101] | 122 [116, 130] | 1.00 | 0.09 [0.07, 0.13] | 0.05 [0.04, 0.05] | 0.10 | 52 [44, 59] | 0.08 [0.07, 0.09] | 1.5 [1.2, 1.8] | 67 | 53 / 105 / 1 | 13 [6, 21] | nan |  | 1276 | True |
| TIC302771290.01_gaia | G | 358.9 [355.1, 379.6] | 0.17 [0.06, 0.37] | 134 [126, 149] | 166 [146, 192] | 0.98 | 0.20 [0.10, 0.27] | 0.03 [0.02, 0.05] | 0.12 | 30 [14, 40] | 0.62 [0.54, 0.72] | 1.9 [0.9, 2.6] | 66 | 32 / 138 / 1 | – | nan | gaia_scan_alias;alias_ambiguous | 332 | False |
| TIC452895993.01_pg | A | 1584.6 [1496.3, 1661.2] | 0.32 [0.09, 0.84] | 68 [56, 77] | 312 [301, 321] | 1.00 | 0.95 [0.21, 1.76] | 0.32 [0.04, 0.47] | 0.29 | 650 [147, 799] | 0.51 [0.42, 0.63] | 9.6 [2.4, 12.7] | 65 | 204 / 234 / – | – | nan | alias_ambiguous | 298 | False |
| TIC452895993.01_gaia | G | 1597.9 [1526.9, 1700.6] | 0.38 [0.13, 0.72] | 72 [64, 81] | 312 [307, 319] | 1.00 | 1.51 [1.18, 1.89] | 0.42 [0.31, 0.50] | 0.58 | 745 [668, 853] | 0.51 [0.43, 0.96] | 11.7 [9.9, 16.8] | 65 | 207 / 228 / – | – | nan | alias_ambiguous | 500 | False |
| TIC34236395.01_pg | A | 15.0 [15.0, 15.0] | 0.25 [0.10, 0.38] | 75 [25, 147] | 106 [320, 199] | 0.59 | 0.01 [0.00, 0.10] | 0.03 [0.01, 0.05] | 0.68 | 0 [0, 3] | 0.02 [0.01, 0.03] | 0.3 [0.1, 4.3] | 64 | 0 / 14 / 25 | – | i;M3 | e_grid_edge;alias_ambiguous | 325 | False |
| TIC177631209.01_gaia | G | 59.9 [59.6, 60.4] | 0.45 [0.29, 0.53] | 123 [50, 165] | 32 [262, 126] | 0.55 | 0.01 [0.00, 0.11] | 0.01 [0.00, 0.03] | 0.79 | 0 [0, 2] | 0.04 [0.01, 0.08] | 0.1 [0.0, 1.0] | 63 | -0 / 9 / 24 | – | i;M3 | alias_ambiguous | 324 | False |
| TIC377506471.01_pg | A | 468.2 [465.5, 470.6] | 0.70 [0.57, 0.80] | 70 [66, 75] | 354 [349, 359] | 1.00 | 2.43 [1.77, 3.32] | 0.04 [0.02, 0.07] | 0.00 | 202 [163, 259] | 0.38 [0.31, 0.46] | 13.6 [9.8, 19.9] | 62 | 42 / 195 / 0 | – | nan | e_grid_edge | 1065 | True |
| TIC231973885.01_pg | A | 100.7 [100.6, 100.9] | 0.46 [0.35, 0.55] | 153 [143, 161] | 318 [304, 334] | 1.00 | 4.69 [2.84, 10.71] | 0.98 [0.83, 1.00] | 1.00 | 114 [98, 130] | 0.22 [0.19, 0.24] | 30.5 [24.8, 36.5] | 62 | 60 / 116 / 0 | – | nan | gaia_acceleration;alias_ambiguous | 409 | False |
| TIC123153249.01_pg | A | 72.4 [72.0, 72.9] | 0.15 [0.04, 0.28] | 66 [20, 128] | 199 [81, 291] | 0.53 | 0.01 [0.00, 0.02] | 0.03 [0.01, 0.04] | 0.80 | 0 [0, 2] | 0.09 [0.03, 0.13] | 0.1 [0.0, 0.5] | 61 | – / 6 / 18 | – | i | alias_ambiguous | 351 | False |
| TIC401928563.01_gaia | G | 2584.4 [2562.3, 2597.8] | 0.62 [0.37, 0.84] | 100 [91, 114] | 285 [282, 103] | 0.59 | 0.49 [0.36, 0.69] | 0.02 [0.00, 0.04] | 0.00 | 339 [283, 411] | 1.53 [1.23, 1.95] | 4.8 [3.3, 8.1] | 61 | 0 / 2686 / 37 | – | nan | e_grid_edge;alias_ambiguous | 296 | False |
| TIC279224984.01_gaia | G | 1961.1 [1884.4, 2051.2] | 0.76 [0.69, 0.84] | 132 [126, 145] | 218 [51, 236] | 0.54 | 0.40 [0.30, 0.54] | 0.02 [0.00, 0.05] | 0.00 | 194 [122, 259] | 0.51 [0.44, 0.58] | 3.9 [3.0, 5.3] | 60 | 0 / 600 / 2 | – | nan | alias_ambiguous | 307 | False |
| TIC316918055.01_pg | A | 34.9 [34.6, 35.4] | 0.36 [0.16, 0.56] | 81 [24, 170] | 254 [131, 24] | 0.52 | 0.01 [0.00, 1.02] | 0.03 [0.01, 0.05] | 0.77 | 0 [0, 2] | 0.02 [0.00, 0.14] | 0.2 [0.1, 1.6] | 59 | – / 18 / 24 | – | i;M3 | alias_ambiguous | 344 | False |
| TIC142677613.01_pg | A | 1531.1 [1217.3, 1780.3] | 0.42 [0.20, 0.69] | 50 [14, 82] | 306 [145, 360] | 0.56 | 0.01 [0.00, 0.02] | 0.00 [0.00, 0.01] | 0.69 | 3 [1, 7] | 0.05 [0.03, 0.07] | 0.1 [0.0, 0.1] | 56 | 0 / 32 / 42 | 52 [26, 81] | i | gaia_acceleration;alias_ambiguous | 301 | False |
| TIC333057755.01_pg | A | 154.3 [152.4, 154.9] | 0.34 [0.15, 0.51] | 35 [26, 145] | 30 [1, 147] | 0.73 | 9.37 [6.88, 13.39] | 0.98 [0.93, 0.99] | 1.00 | 222 [197, 256] | 1.60 [1.40, 1.88] | 34.2 [29.5, 41.7] | 55 | 85 / 60 / 7 | – | i | e_grid_edge;alias_ambiguous | 349 | False |
| TIC399253092.01_pg | A | 477.2 [451.4, 504.2] | 0.41 [0.14, 0.62] | 78 [47, 101] | 167 [70, 193] | 0.74 | 0.05 [0.03, 0.08] | 0.03 [0.01, 0.04] | 0.61 | 13 [8, 20] | 0.06 [0.03, 0.08] | 0.6 [0.4, 1.2] | 54 | -0 / 16 / 1 | – | i | e_grid_edge;alias_ambiguous | 328 | False |
| TIC339666028.01_pg | A | 525.8 [511.4, 539.1] | 0.30 [0.08, 0.59] | 33 [8, 50] | 280 [177, 325] | 0.76 | 0.15 [0.08, 0.21] | 0.02 [0.00, 0.04] | 0.08 | 24 [5, 51] | 0.09 [0.07, 0.11] | 1.1 [0.3, 2.3] | 50 | -0 / 85 / 216 | – | nan | alias_ambiguous | 297 | False |
| TIC283939331.01_pg | A | 100.3 [100.1, 100.5] | 0.30 [0.11, 0.47] | 97 [89, 104] | 284 [273, 295] | 1.00 | 1.39 [1.28, 2.43] | 0.61 [0.47, 0.74] | 0.73 | 160 [147, 173] | 0.20 [0.17, 0.24] | 37.4 [33.8, 41.5] | 47 | 89 / 41 / 7 | – | nan | alias_ambiguous | 436 | False |
| TIC296672022.01_pg | A | 85.8 [85.6, 86.2] | 0.37 [0.13, 0.50] | 16 [4, 41] | 87 [287, 137] | 0.54 | 0.19 [0.14, 0.32] | 0.02 [0.00, 0.05] | 0.02 | 6 [1, 16] | 0.10 [0.08, 0.12] | 1.9 [0.4, 4.8] | 46 | – / 48 / 30 | – | nan | alias_ambiguous | 311 | False |
| TIC248410138.01_gaia | G | 1287.8 [1199.1, 1384.6] | 0.25 [0.12, 0.42] | 88 [86, 90] | 47 [43, 50] | 1.00 | 0.24 [0.19, 0.31] | 0.03 [0.01, 0.04] | 0.00 | 143 [119, 167] | 0.44 [0.39, 0.49] | 2.6 [2.2, 3.2] | 46 | 42 / 243 / 0 | – | nan |  | 1067 | True |
| TIC248410138.01_pg | A | 1333.1 [1278.2, 1424.1] | 0.25 [0.11, 0.40] | 89 [87, 91] | 47 [44, 50] | 1.00 | 0.23 [0.18, 0.30] | 0.02 [0.01, 0.04] | 0.00 | 141 [121, 169] | 0.45 [0.40, 0.50] | 2.5 [2.1, 2.9] | 46 | 42 / 243 / 0 | – | nan |  | 1076 | True |
| TIC139148071.01_pg | A | 3059.7 [2738.2, 3294.2] | 0.19 [0.06, 0.41] | 122 [106, 144] | 178 [167, 193] | 0.99 | 0.15 [0.10, 0.21] | 0.02 [0.01, 0.04] | 0.00 | 124 [92, 165] | 0.61 [0.46, 0.84] | 1.0 [0.7, 1.4] | 46 | 28 / 143 / 30 | – | nan | beyond_gaia_baseline | 675 | True |
| TIC99135781.01_pg | A | 69.9 [69.6, 70.2] | 0.45 [0.32, 0.50] | 44 [8, 95] | 156 [13, 292] | 0.55 | 0.01 [0.00, 0.04] | 0.02 [0.01, 0.03] | 0.77 | 0 [0, 2] | 0.04 [0.01, 0.06] | 0.2 [0.1, 0.8] | 46 | – / 12 / 138 | – | i | e_grid_edge;alias_ambiguous | 335 | False |
| TIC169573910.01_gaia | G | 341.3 [339.8, 343.3] | 0.47 [0.31, 0.60] | 30 [15, 44] | 210 [190, 229] | 0.97 | 0.97 [0.66, 1.38] | 0.03 [0.01, 0.09] | 0.02 | 59 [27, 83] | 0.40 [0.30, 0.48] | 4.7 [2.4, 6.9] | 45 | -0 / 30 / 71 | – | i | alias_ambiguous | 318 | False |
| TIC80059889.01_pg | A | 101.7 [101.5, 102.0] | 0.55 [0.43, 0.59] | 115 [104, 130] | 333 [312, 351] | 0.94 | 0.74 [0.46, 1.51] | 0.08 [0.02, 0.55] | 0.20 | 58 [39, 102] | 0.38 [0.33, 0.43] | 16.6 [11.1, 30.1] | 43 | 14 / 149 / 4 | – | nan | e_grid_edge;alias_ambiguous | 322 | False |
| TIC322549898.01_pg | A | 2458.2 [2227.0, 2667.3] | 0.45 [0.14, 0.81] | 92 [65, 116] | 170 [158, 182] | 1.00 | 0.04 [0.03, 0.08] | 0.02 [0.01, 0.04] | 0.41 | 40 [29, 55] | 0.43 [0.32, 0.67] | 0.5 [0.3, 1.1] | 43 | 24 / 89 / 1 | – | i | e_grid_edge;beyond_gaia_baseline | 419 | False |
| TIC21184505.01_pg | A | 264.3 [263.0, 265.2] | 0.22 [0.13, 0.33] | 90 [77, 107] | 73 [261, 235] | 0.52 | 0.03 [0.01, 0.06] | 0.03 [0.01, 0.04] | 0.69 | 7 [3, 15] | 0.13 [0.11, 0.16] | 0.6 [0.2, 1.3] | 41 | 0 / 53 / 352 | – | i |  | 303 | False |
| TIC147314529.01_pg | A | 69.4 [69.3, 69.5] | 0.55 [0.19, 0.70] | 104 [72, 125] | 312 [224, 64] | 0.65 | 3.50 [2.56, 4.75] | 0.39 [0.21, 0.57] | 0.53 | 116 [96, 133] | 0.11 [0.04, 0.22] | 43.4 [33.8, 56.1] | 41 | 72 / 4 / 47 | – | i | alias_ambiguous | 566 | False |
| TIC229975095.01_pg | A | 34.9 [34.7, 35.0] | 0.07 [0.03, 0.12] | 104 [32, 154] | 11 [262, 133] | 0.53 | 0.01 [0.00, 0.08] | 0.03 [0.01, 0.05] | 0.80 | 0 [0, 3] | 0.00 [0.00, 0.01] | 0.2 [0.1, 1.9] | 40 | -0 / 1 / 131 | – | i;M3 | alias_ambiguous | 368 | False |
| TIC25078120.01_pg | A | 1514.7 [1449.6, 1570.8] | 0.16 [0.04, 0.31] | 165 [161, 170] | 319 [294, 337] | 1.00 | 0.77 [0.59, 1.18] | 0.04 [0.01, 0.14] | 0.09 | 118 [100, 137] | 1.02 [0.94, 1.10] | 1.8 [1.5, 2.1] | 40 | 50 / 186 / 7 | – | nan |  | 787 | True |
| TIC357358259.01_pg | A | 19.1 [19.1, 19.1] | 0.13 [0.06, 0.18] | 51 [13, 103] | 189 [79, 286] | 0.53 | 0.02 [0.01, 0.10] | 0.02 [0.01, 0.03] | 0.75 | 0 [0, 1] | 0.02 [0.01, 0.04] | 0.4 [0.1, 1.6] | 40 | – / 16 / 34 | – | i | alias_ambiguous | 302 | False |
| TIC457427613.01_pg | A | 1643.5 [1593.7, 1751.5] | 0.55 [0.45, 0.65] | 84 [48, 122] | 46 [350, 191] | 0.50 | 0.09 [0.05, 0.12] | 0.02 [0.00, 0.04] | 0.02 | 101 [57, 159] | 0.07 [0.05, 0.09] | 1.7 [0.9, 2.6] | 40 | – / 33 / 127 | – | i |  | 295 | False |
| TIC258826816.01_pg | A | 384.0 [376.1, 390.5] | 0.17 [0.08, 0.24] | 22 [6, 57] | 258 [162, 1] | 0.55 | 0.01 [0.00, 0.03] | 0.01 [0.01, 0.02] | 0.78 | 1 [0, 5] | 0.06 [0.05, 0.08] | 0.1 [0.0, 0.3] | 39 | 0 / 40 / 18 | 80 [68, 88] | nan | e_grid_edge | 314 | False |
| TIC118271404.01_gaia | G | 9.4 [9.4, 9.4] | 0.13 [0.08, 0.18] | 62 [44, 79] | 327 [293, 3] | 0.84 | 0.25 [0.11, 0.39] | 0.02 [0.01, 0.05] | 0.08 | 6 [2, 9] | 0.11 [0.05, 0.15] | 13.3 [4.8, 21.6] | 38 | 2 / 15 / 19161 | – | i | e_grid_edge;gaia_acceleration;alias_ambiguous | 298 | False |
| TIC387901176.01_pg | A | 100.0 [99.6, 100.3] | 0.12 [0.05, 0.25] | 32 [17, 41] | 306 [289, 355] | 0.85 | 0.73 [0.49, 1.21] | 0.04 [0.01, 0.16] | 0.10 | 41 [17, 55] | 0.41 [0.35, 0.48] | 9.1 [3.9, 12.4] | 37 | 4 / 172 / 0 | – | nan | gaia_acceleration;alias_ambiguous | 299 | False |
| TIC370134610.01_pg | A | 112.1 [111.7, 112.5] | 0.09 [0.02, 0.16] | 88 [77, 97] | 96 [285, 259] | 0.55 | 0.14 [0.10, 0.20] | 0.01 [0.00, 0.03] | 0.00 | 21 [16, 28] | 0.08 [0.06, 0.10] | 4.2 [3.2, 5.5] | 37 | – / 50 / 53 | – | nan | alias_ambiguous | 363 | False |
| TIC458490358.01_pg | A | 35.1 [35.0, 35.1] | 0.50 [0.33, 0.65] | 33 [21, 50] | 175 [144, 201] | 1.00 | 0.76 [0.49, 1.33] | 0.06 [0.01, 0.25] | 0.15 | 21 [18, 24] | 0.15 [0.11, 0.18] | 15.6 [12.8, 19.4] | 35 | 71 / 32 / 0 | – | nan | alias_ambiguous | 615 | False |
| TIC307304908.01_gaia | G | 2355.8 [2005.3, 2714.0] | 0.65 [0.39, 0.85] | 94 [28, 160] | 242 [135, 17] | 0.55 | 0.02 [0.00, 0.10] | 0.01 [0.00, 0.05] | 0.77 | 3 [1, 20] | 0.02 [0.00, 0.21] | 0.1 [0.0, 0.3] | 34 | 0 / 128 / 11 | – | i;M3 | beyond_gaia_baseline | 303 | False |
| TIC468997317.01_gaia | G | 131.8 [131.1, 132.6] | 0.21 [0.06, 0.47] | 42 [8, 118] | 150 [25, 245] | 0.54 | 0.09 [0.01, 1.68] | 0.01 [0.00, 0.05] | 0.58 | 3 [0, 21] | 0.03 [0.00, 0.41] | 0.5 [0.0, 3.9] | 34 | 0 / 5 / 5100 | – | i;M3 | gaia_scan_alias | 294 | False |
| TIC118271404.01_pg | A | 39.0 [39.0, 39.1] | 0.49 [0.26, 0.67] | 52 [43, 63] | 122 [90, 140] | 0.91 | 1.10 [0.77, 1.44] | 0.38 [0.26, 0.48] | 0.43 | 46 [39, 53] | 0.19 [0.15, 0.23] | 30.7 [24.8, 38.7] | 34 | 54 / 51 / 4 | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 697 | True |
| TIC83939434.01_pg | A | 29.1 [29.1, 29.1] | 0.43 [0.21, 0.54] | 106 [95, 116] | 159 [152, 166] | 1.00 | 1.64 [1.21, 2.18] | 0.56 [0.27, 0.62] | 0.73 | 57 [50, 65] | 0.25 [0.22, 0.30] | 49.3 [41.3, 57.0] | 33 | 52 / 177 / 1 | – | nan | e_grid_edge;alias_ambiguous | 856 | True |
| TIC103777040.01_pg | A | 16.4 [16.3, 16.5] | 0.33 [0.10, 0.53] | 101 [31, 154] | 32 [261, 141] | 0.50 | 0.01 [0.00, 0.06] | 0.03 [0.01, 0.05] | 0.85 | 0 [0, 1] | 0.03 [0.01, 0.06] | 0.2 [0.1, 1.4] | 32 | 0 / 1 / 8 | – | i;M3 | alias_ambiguous | 364 | False |
| TIC664915372.01_pg | A | 74.2 [73.3, 74.8] | 0.38 [0.16, 0.50] | 117 [92, 163] | 254 [195, 38] | 0.53 | 0.01 [0.00, 0.02] | 0.01 [0.00, 0.01] | 0.73 | 1 [0, 2] | 0.08 [0.05, 0.14] | 0.2 [0.1, 0.5] | 32 | – / 63 / 24 | – | i | gaia_acceleration;alias_ambiguous | 336 | False |
| TIC425077106.01_pg | A | 281.7 [276.4, 284.5] | 0.63 [0.43, 0.74] | 90 [76, 105] | 280 [264, 293] | 1.00 | 1.21 [0.89, 1.64] | 0.36 [0.28, 0.45] | 0.43 | 181 [157, 211] | 0.20 [0.14, 0.25] | 22.4 [16.5, 28.1] | 30 | 60 / 31 / – | – | nan | e_grid_edge;gaia_acceleration;alias_ambiguous | 667 | True |
| TIC431338625.01_pg | A | 100.6 [100.4, 100.8] | 0.22 [0.07, 0.47] | 85 [60, 111] | 320 [224, 25] | 0.71 | 0.14 [0.09, 0.21] | 0.03 [0.01, 0.05] | 0.03 | 15 [13, 17] | 0.02 [0.01, 0.04] | 3.4 [2.8, 4.2] | 30 | 61 / 7 / 29 | – | i | alias_ambiguous | 673 | True |
| TIC365059891.01_pg | A | 117.2 [116.7, 117.8] | 0.10 [0.03, 0.17] | 94 [84, 108] | 329 [158, 141] | 0.53 | 0.12 [0.08, 0.17] | 0.02 [0.00, 0.04] | 0.03 | 17 [13, 24] | 0.15 [0.12, 0.17] | 3.3 [2.4, 4.4] | 30 | – / 82 / 19 | 11 [5, 23] | nan |  | 356 | False |
| TIC102929927.01_pg | A | 161.9 [161.0, 162.9] | 0.42 [0.21, 0.52] | 83 [66, 95] | 327 [310, 340] | 0.99 | 2.78 [2.19, 3.77] | 0.95 [0.87, 0.98] | 1.00 | 258 [232, 282] | 2.39 [2.03, 2.79] | 40.7 [34.7, 47.9] | 29 | 124 / 12 / 2 | 43 [33, 60] | nan | alias_ambiguous | 717 | True |
| TIC161563111.01_pg | A | 15.8 [15.8, 15.8] | 0.40 [0.27, 0.48] | 91 [46, 143] | 216 [104, 344] | 0.52 | 0.28 [0.20, 0.46] | 0.02 [0.01, 0.04] | 0.04 | 5 [4, 5] | 0.02 [0.01, 0.04] | 7.3 [6.4, 8.5] | 29 | 93 / 2 / 4 | – | i |  | 497 | False |
| TIC233205987.01_gaia | G | 41.0 [40.7, 41.1] | 0.40 [0.19, 0.64] | 69 [19, 151] | 131 [11, 252] | 0.52 | 0.00 [0.00, 0.01] | 0.03 [0.01, 0.04] | 0.87 | 0 [0, 1] | 0.02 [0.00, 0.05] | 0.1 [0.0, 0.4] | 29 | 0 / 0 / 46 | – | i | e_grid_edge;alias_ambiguous | 371 | False |
| TIC292321872.01_pg | A | 50.2 [50.2, 50.4] | 0.05 [0.01, 0.07] | 99 [84, 132] | 293 [140, 339] | 0.51 | 0.34 [0.22, 0.66] | 0.04 [0.01, 0.11] | 0.04 | 23 [12, 42] | 0.08 [0.05, 0.10] | 10.1 [5.2, 18.1] | 29 | – / 47 / 46 | – | i | alias_ambiguous | 363 | False |
| TIC21442712.01_pg | A | 296.3 [290.9, 301.9] | 0.38 [0.14, 0.65] | 134 [121, 149] | 1 [308, 57] | 0.97 | 0.41 [0.30, 0.65] | 0.41 [0.34, 0.53] | 0.47 | 122 [101, 143] | 0.06 [0.05, 0.08] | 10.1 [8.4, 13.5] | 27 | 63 / 45 / 3 | – | nan | alias_ambiguous | 447 | False |
| TIC160065970.01_pg | A | 1978.2 [1673.8, 2185.8] | 0.46 [0.21, 0.72] | 47 [19, 81] | 8 [314, 142] | 0.66 | 0.04 [0.01, 0.08] | 0.03 [0.01, 0.04] | 0.52 | 20 [5, 77] | 0.16 [0.13, 0.21] | 0.3 [0.1, 0.9] | 27 | -0 / 43 / 1 | – | i | e_grid_edge;alias_ambiguous | 297 | False |
| TIC36883123.01_pg | A | 42.0 [42.0, 42.2] | 0.78 [0.71, 0.80] | 97 [39, 135] | 117 [10, 187] | 0.66 | 0.25 [0.17, 0.55] | 0.03 [0.01, 0.05] | 0.00 | 13 [11, 14] | 0.13 [0.09, 0.24] | 10.5 [8.9, 12.1] | 27 | 82 / 6 / 9 | – | i | e_grid_edge;alias_ambiguous | 288 | False |
| TIC229741985.01_gaia | G | 47.7 [47.6, 48.2] | 0.75 [0.48, 0.84] | 168 [99, 177] | 85 [340, 177] | 0.65 | 0.28 [0.03, 0.50] | 0.01 [0.00, 0.05] | 0.14 | 2 [0, 5] | 0.10 [0.02, 0.15] | 1.3 [0.3, 4.4] | 26 | 0 / 52 / 1 | – | i;M3 | beyond_gaia_baseline | 329 | False |
| TIC99028319.01_pg | A | 195.7 [193.2, 197.4] | 0.15 [0.06, 0.29] | 77 [67, 84] | 309 [283, 115] | 0.52 | 0.01 [0.00, 0.02] | 0.03 [0.02, 0.04] | 0.79 | 3 [1, 8] | 0.31 [0.23, 0.41] | 0.3 [0.2, 1.0] | 24 | – / 38 / 47 | – | nan | alias_ambiguous | 336 | False |
| TIC118271395.01_pg | A | 30.6 [30.5, 30.8] | 0.54 [0.23, 0.72] | 71 [15, 131] | 157 [60, 280] | 0.51 | 0.01 [0.00, 0.03] | 0.01 [0.00, 0.02] | 0.69 | 0 [0, 1] | 0.01 [0.00, 0.03] | 0.2 [0.1, 0.9] | 24 | -0 / 2 / 217 | – | i | alias_ambiguous | 313 | False |
| TIC184246521.01_pg | A | 100.6 [100.3, 101.0] | 0.36 [0.21, 0.50] | 9 [5, 15] | 309 [282, 332] | 1.00 | 2.94 [1.27, 7.40] | 0.83 [0.05, 0.99] | 0.77 | 29 [23, 34] | 0.20 [0.16, 0.23] | 7.0 [5.7, 8.6] | 23 | 22 / 68 / – | 81 [73, 87] | nan | gaia_acceleration;alias_ambiguous | 446 | False |
| TIC150251466.01_pg | A | 315.1 [308.4, 327.1] | 0.36 [0.17, 0.51] | 43 [16, 78] | 59 [263, 117] | 0.54 | 0.02 [0.01, 0.08] | 0.01 [0.01, 0.03] | 0.76 | 2 [1, 8] | 0.04 [0.03, 0.06] | 0.2 [0.1, 0.7] | 19 | – / 12 / 4 | 79 [67, 87] | i | e_grid_edge;alias_ambiguous | 308 | False |
| TIC99784331.01_pg | A | 88.3 [88.1, 88.5] | 0.55 [0.41, 0.69] | 91 [71, 111] | 156 [142, 170] | 0.96 | 0.32 [0.24, 0.40] | 0.02 [0.01, 0.04] | 0.00 | 29 [24, 34] | 0.32 [0.26, 0.37] | 9.2 [7.7, 10.4] | 19 | 41 / 49 / 1 | – | i | e_grid_edge;alias_ambiguous | 718 | True |
| TIC121048789.01_pg | A | 8.9 [8.9, 8.9] | 0.09 [0.03, 0.13] | 88 [29, 158] | 41 [275, 154] | 0.53 | 0.01 [0.00, 0.03] | 0.03 [0.01, 0.05] | 0.80 | 0 [0, 0] | 0.02 [0.01, 0.05] | 0.2 [0.1, 0.8] | 17 | -0 / 0 / 34 | – | i | alias_ambiguous | 355 | False |
| TIC256640207.01_gaia | G | 1265.2 [1154.9, 1442.8] | 0.38 [0.12, 0.69] | 43 [25, 57] | 147 [84, 217] | 0.94 | 0.03 [0.02, 0.05] | 0.01 [0.01, 0.02] | 0.50 | 12 [9, 15] | 0.05 [0.04, 0.06] | 0.2 [0.2, 0.3] | 17 | 38 / 36 / 3 | – | nan |  | 401 | False |
| TIC85031598.01_pg | A | 7.5 [7.5, 7.5] | 0.04 [0.01, 0.08] | 104 [97, 113] | 254 [228, 53] | 0.50 | 1.35 [1.20, 2.81] | 0.03 [0.01, 0.97] | 0.31 | 29 [25, 35] | 0.58 [0.51, 0.65] | 84.0 [73.3, 100.9] | 16 | – / 98 / 1 | – | nan | gaia_acceleration;alias_ambiguous | 368 | False |
| TIC146039664.01_pg | A | 884.2 [823.6, 947.5] | 0.45 [0.14, 0.64] | 55 [13, 126] | 7 [247, 111] | 0.52 | 0.01 [0.00, 0.17] | 0.03 [0.01, 0.05] | 0.61 | 3 [1, 52] | 0.35 [0.19, 0.58] | 0.1 [0.0, 1.4] | 15 | – / 10 / 15 | – | i;M3 | e_grid_edge;alias_ambiguous | 331 | False |
| TIC233390838.01_pg | A | 153.7 [152.5, 154.6] | 0.15 [0.04, 0.27] | 115 [93, 145] | 180 [29, 341] | 0.52 | 0.01 [0.00, 0.03] | 0.02 [0.01, 0.03] | 0.91 | 1 [0, 3] | 0.05 [0.04, 0.07] | 0.1 [0.1, 0.5] | 13 | -0 / 24 / 51 | – | i |  | 375 | False |
| TIC311925584.01_pg | A | 176.7 [175.5, 177.9] | 0.25 [0.09, 0.47] | 94 [83, 108] | 172 [2, 332] | 0.54 | 0.01 [0.00, 0.01] | 0.03 [0.02, 0.03] | 0.91 | 2 [1, 4] | 0.12 [0.10, 0.15] | 0.3 [0.2, 0.5] | 13 | 0 / 41 / 29 | – | nan | alias_ambiguous | 382 | False |
| TIC311062274.01_pg | A | 299.1 [293.9, 304.8] | 0.39 [0.29, 0.50] | 92 [25, 138] | 3 [228, 93] | 0.51 | 0.01 [0.00, 0.03] | 0.01 [0.00, 0.02] | 0.62 | 1 [1, 6] | 0.03 [0.01, 0.06] | 0.1 [0.0, 0.5] | 10 | – / 12 / 78 | 68 [34, 84] | i | alias_ambiguous | 295 | False |
| TIC601366244.01_pg | A | 58.7 [58.3, 59.3] | 0.23 [0.10, 0.32] | 94 [73, 126] | 81 [39, 246] | 0.54 | 0.06 [0.01, 0.18] | 0.02 [0.01, 0.04] | 0.47 | 5 [0, 12] | 0.09 [0.04, 0.13] | 1.8 [0.2, 4.8] | 9 | 21 / 33 / 5 | – | i;M3 | e_grid_edge;alias_ambiguous | 404 | False |
| TIC43712632.01_pg | A | 94.9 [94.7, 95.2] | 0.38 [0.10, 0.63] | 47 [30, 80] | 164 [128, 201] | 0.99 | 0.47 [0.31, 0.71] | 0.03 [0.01, 0.09] | 0.02 | 32 [25, 40] | 0.10 [0.08, 0.13] | 8.4 [6.3, 12.1] | 9 | 46 / 18 / 3 | – | i | alias_ambiguous | 386 | False |
| TIC5506314.01_pg | A | 1343.7 [1242.6, 1410.1] | 0.61 [0.24, 0.77] | 76 [54, 105] | 96 [86, 270] | 0.61 | 0.44 [0.24, 0.77] | 0.03 [0.01, 0.06] | 0.03 | 176 [121, 280] | 0.54 [0.42, 0.79] | 4.4 [2.6, 7.6] | 7 | 1 / 319 / – | – | i | e_grid_edge;gaia_acceleration;alias_ambiguous | 277 | False |
| TIC311925584.01_gaia | G | 22.4 [22.4, 22.4] | 0.06 [0.02, 0.10] | 75 [61, 85] | 348 [177, 7] | 0.56 | 0.10 [0.07, 0.14] | 0.02 [0.01, 0.05] | 0.00 | 8 [5, 10] | 0.12 [0.10, 0.15] | 7.4 [4.9, 9.5] | 6 | 0 / 58 / 12 | – | nan | alias_ambiguous | 339 | False |
| TIC98828631.01_pg | A | 20.9 [20.9, 21.0] | 0.25 [0.10, 0.39] | 92 [60, 121] | 96 [35, 175] | 0.79 | 1.34 [0.94, 1.79] | 0.38 [0.26, 0.48] | 0.47 | 37 [31, 43] | 0.02 [0.00, 0.05] | 40.7 [34.1, 48.1] | 5 | 69 / 1 / 15 | – | i | alias_ambiguous | 350 | False |
| TIC83939434.01_gaia | G | 2135.4 [1814.8, 2378.6] | 0.39 [0.11, 0.82] | 87 [65, 124] | 273 [123, 316] | 0.51 | 0.03 [0.01, 0.08] | 0.02 [0.01, 0.04] | 0.64 | 21 [8, 52] | 0.32 [0.25, 0.45] | 0.3 [0.1, 0.9] | 4 | 0 / 124 / 0 | – | i | e_grid_edge;alias_ambiguous | 305 | False |
| TIC408618999.01_pg | A | 575.5 [555.3, 595.7] | 0.39 [0.17, 0.57] | 85 [60, 99] | 35 [5, 201] | 0.53 | 0.01 [0.00, 0.02] | 0.01 [0.01, 0.02] | 0.74 | 3 [1, 10] | 0.11 [0.07, 0.14] | 0.1 [0.1, 0.5] | 4 | – / 28 / 29 | – | i | alias_ambiguous | 326 | False |
| TIC461271719.01_pg | A | 36.8 [36.7, 36.9] | 0.14 [0.04, 0.23] | 110 [32, 157] | 42 [278, 140] | 0.52 | 0.01 [0.00, 0.06] | 0.03 [0.01, 0.04] | 0.82 | 0 [0, 2] | 0.03 [0.01, 0.04] | 0.2 [0.0, 1.1] | 2 | 0 / 11 / 37 | – | i;M3 | alias_ambiguous | 327 | False |
| TIC43846099.01_pg | A | 20.0 [19.7, 20.1] | 0.31 [0.07, 0.52] | 34 [11, 91] | 55 [337, 167] | 0.66 | 0.26 [0.10, 1.20] | 0.04 [0.01, 0.13] | 0.18 | 6 [4, 7] | 0.10 [0.03, 0.42] | 7.2 [4.6, 9.4] | -1 | 26 / 13 / 6 | – | i;M3 | alias_ambiguous | 338 | False |
| TIC12723924.01_pg | A | 230.8 [223.5, 238.5] | 0.18 [0.08, 0.26] | 42 [15, 102] | 205 [122, 337] | 0.52 | 0.01 [0.00, 0.03] | 0.01 [0.00, 0.02] | 0.47 | 1 [1, 5] | 0.03 [0.01, 0.05] | 0.1 [0.1, 0.5] | -1 | – / 10 / 37 | – | i |  | 313 | False |
| TIC8245065.01_pg | A | 55.6 [55.1, 56.2] | 0.55 [0.19, 0.69] | 157 [118, 175] | 197 [65, 285] | 0.56 | 0.18 [0.04, 1.14] | 0.03 [0.01, 0.14] | 0.30 | 5 [2, 8] | 0.08 [0.02, 0.40] | 2.5 [1.0, 4.5] | -3 | 27 / 24 / 2 | – | i;M3 | alias_ambiguous | 404 | False |
| TIC39018208.01_pg | A | 496.7 [469.0, 520.5] | 0.45 [0.17, 0.62] | 55 [33, 77] | 165 [97, 281] | 0.60 | 0.05 [0.01, 0.09] | 0.02 [0.01, 0.04] | 0.56 | 12 [2, 24] | 0.02 [0.02, 0.03] | 0.6 [0.1, 1.3] | -4 | 12 / 28 / 5 | 54 [31, 78] | i | alias_ambiguous | 322 | False |
| TIC267542728.01_pg | A | 1237.1 [1050.9, 1395.8] | 0.42 [0.15, 0.55] | 90 [55, 126] | 328 [196, 124] | 0.53 | 0.01 [0.00, 0.02] | 0.01 [0.00, 0.02] | 0.74 | 4 [2, 11] | 0.03 [0.01, 0.04] | 0.1 [0.0, 0.2] | -16 | 0 / 20 / 8 | 72 [54, 86] | i |  | 368 | False |

Against Gaia's own outer orbit (where step 13 has one):

| fit | Gaia solution | P2 Gaia / joint (d) | e Gaia / joint | i Gaia / joint (°) | node mod 180 Gaia / joint (°) |
|---|---|---|---|---|---|
| TIC286031430.01_pg | SB1 | 121.1 / 121.1 | 0.02 / 0.02 | nan / 83 | nan / 10 |
| TIC437230910.01_pg | Orbital | 294.2 / 294.1 | 0.35 / 0.38 | 100 / 100 | 100 / 100 |
| TIC229082842.01_pg | AstroSpectroSB1 | 975.8 / 967.2 | 0.02 / 0.10 | 99 / 98 | 61 / 61 |
| TIC103777040.01_pg | Orbital | 1741.3 / 16.4 | 0.73 / 0.33 | 120 / 101 | 138 / 61 |
| TIC229741985.01_pg | Orbital | 47.8 / 2052.8 | 0.20 / 0.23 | 118 / 82 | 89 / 61 |
| TIC79403459.01_pg | OrbitalAlternative | 1247.4 / 1215.0 | 0.58 / 0.57 | 41 / 46 | 62 / 64 |
| TIC359676320.01_pg | OrbitalAlternative | 1699.4 / 1695.5 | 0.36 / 0.36 | 107 / 107 | 74 / 74 |
| TIC93316328.01_pg | Orbital | 423.1 / 422.7 | 0.33 / 0.32 | 58 / 56 | 163 / 162 |
| TIC219900027.01_pg | Orbital | 1976.9 / 1471.8 | 0.51 / 0.58 | 37 / 31 | 10 / 109 |
| TIC76698707.01_pg | AstroSpectroSB1 | 144.4 / 144.4 | 0.26 / 0.26 | 87 / 87 | 27 / 28 |
| TIC229751802.01_pg | Orbital | 217.0 / 217.2 | 0.53 / 0.48 | 100 / 100 | 12 / 12 |
| TIC159803421.01_pg | AstroSpectroSB1 | 1888.8 / 1783.4 | 0.70 / 0.70 | 91 / 40 | 47 / 26 |
| TIC305536358.01_pg | Orbital | 470.4 / 470.7 | 0.66 / 0.62 | 48 / 49 | 91 / 96 |
| TIC77557473.01_pg | OrbitalAlternative | 2147.2 / 1259.5 | 0.50 / 0.74 | 28 / 13 | 134 / 5 |
| TIC197760286.01_pg | Orbital | 2306.9 / 11.9 | 0.90 / 0.41 | 109 / 139 | 26 / 13 |
| TIC431633352.01_pg | Orbital | 843.5 / 838.7 | 0.29 / 0.31 | 80 / 81 | 73 / 73 |
| TIC231922417.01_pg | AstroSpectroSB1 | 66.8 / 66.9 | 0.00 / 0.00 | 84 / 76 | 294 / 112 |
| TIC55339898.01_pg | AstroSpectroSB1 | 869.3 / 869.4 | 0.33 / 0.33 | 89 / 89 | 288 / 108 |
| TIC394179296.01_pg | Orbital | 656.6 / 654.1 | 0.07 / 0.05 | 76 / 77 | 12 / 11 |
| TIC273571987.01_pg | Orbital | 656.1 / 656.3 | 0.47 / 0.47 | 98 / 96 | 167 / 165 |
| TIC164646288.01_pg | Orbital | 192.6 / 192.3 | 0.14 / 0.08 | 90 / 95 | 34 / 42 |
| TIC14091704.01_pg | AstroSpectroSB1 | 3833.4 / 2424.2 | 0.73 / 0.67 | 24 / 10 | 3 / 1 |
| TIC424461577.01_pg | VIMO | 1013.3 / 1008.4 | 0.42 / 0.46 | 96 / 95 | 169 / 169 |
| TIC300972613.01_pg | AstroSpectroSB1 | 5474.7 / 1785.6 | 0.60 / 0.20 | 97 / 94 | 360 / 1 |
| TIC258351350.01_pg | Orbital | 384.7 / 384.0 | 0.25 / 0.29 | 112 / 111 | 125 / 126 |
| TIC140212820.01_pg | AstroSpectroSB1 | 434.0 / 434.0 | 0.37 / 0.38 | 97 / 97 | 256 / 76 |
| TIC280055342.01_pg | Orbital | 245.6 / 244.8 | 0.53 / 0.66 | 113 / 115 | 15 / 15 |
| TIC97402522.01_pg | SB1 | 2285.7 / 2400.9 | 0.43 / 0.39 | nan / 89 | nan / 118 |
| TIC99931724.01_pg | Orbital | 880.4 / 872.7 | 0.10 / 0.14 | 54 / 52 | 35 / 36 |
| TIC170937974.01_pg | Orbital | 409.9 / 412.8 | 0.35 / 0.21 | 130 / 134 | 27 / 30 |
| TIC159636127.01_pg | AstroSpectroSB1 | 291.9 / 292.1 | 0.24 / 0.24 | 101 / 101 | 323 / 143 |
| TIC393894013.01_pg | Orbital | 334.4 / 334.1 | 0.16 / 0.18 | 98 / 98 | 126 / 126 |
| TIC248410138.01_pg | Orbital | 1325.8 / 1333.1 | 0.16 / 0.25 | 89 / 89 | 51 / 47 |
| TIC337370789.01_pg | Orbital | 259.7 / 259.7 | 0.21 / 0.19 | 147 / 148 | 103 / 103 |
| TIC237290473.01_pg | Orbital | 1371.5 / 1321.2 | 0.50 / 0.19 | 84 / 82 | 35 / 35 |
| TIC154511165.01_pg | Orbital | 3708.6 / 2250.3 | 0.00 / 0.26 | 37 / 48 | 9 / 18 |
| TIC197886566.01_pg | AstroSpectroSB1 | 2377.2 / 2326.2 | 0.19 / 0.18 | 104 / 104 | 24 / 24 |
| TIC255921197.01_pg | Orbital | 1047.0 / 1043.5 | 0.38 / 0.36 | 87 / 87 | 98 / 98 |
| TIC121945407.01_pg | Orbital | 45.5 / 45.5 | 0.03 / 0.00 | 94 / 94 | 82 / 81 |
| TIC315120782.01_pg | VIMO | 2881.1 / 2375.4 | 0.80 / 0.60 | 144 / 138 | 175 / 148 |
| TIC264508409.01_pg | AstroSpectroSB1 | 547.7 / 547.7 | 0.25 / 0.25 | 155 / 154 | 119 / 120 |
| TIC193822785.01_pg | AstroSpectroSB1 | 545.7 / 545.7 | 0.33 / 0.34 | 80 / 80 | 48 / 48 |
| TIC7849727.01_pg | Orbital | 245.8 / 245.3 | 0.18 / 0.40 | 77 / 77 | 55 / 61 |
| TIC122070918.01_pg | Orbital | 753.9 / 752.8 | 0.29 / 0.27 | 104 / 104 | 162 / 164 |
| TIC159723646.01_pg | Orbital | 1468.7 / 1489.7 | 0.79 / 0.81 | 111 / 110 | 129 / 130 |
| TIC294206429.01_pg | Orbital | 1186.9 / 1183.2 | 0.42 / 0.41 | 82 / 81 | 151 / 154 |
| TIC129913061.01_pg | AstroSpectroSB1 | 60.4 / 60.4 | 0.50 / 0.46 | 78 / 79 | 81 / 80 |
| TIC342782002.01_pg | AstroSpectroSB1 | 792.1 / 791.7 | 0.08 / 0.08 | 73 / 72 | 262 / 81 |
| TIC52280468.01_pg | Orbital | 551.6 / 551.7 | 0.12 / 0.13 | 171 / 174 | 105 / 12 |
| TIC247205466.01_pg | AstroSpectroSB1 | 3609.8 / 3803.4 | 0.35 / 0.35 | 101 / 102 | 325 / 145 |
| TIC12790306.01_pg | Orbital | 54.7 / 54.7 | 0.04 / 0.00 | 77 / 75 | 141 / 141 |
| TIC416264037.01_pg | Orbital | 691.1 / 705.7 | 0.11 / 0.30 | 96 / 101 | 22 / 23 |
| TIC71612483.01_pg | AstroSpectroSB1 | 80.8 / 80.8 | 0.23 / 0.24 | 85 / 86 | 319 / 139 |
| TIC270507305.01_pg | AstroSpectroSB1 | 1366.5 / 1370.0 | 0.38 / 0.38 | 84 / 84 | 142 / 142 |
| TIC305386053.01_pg | Orbital | 600.4 / 600.2 | 0.22 / 0.20 | 84 / 83 | 142 / 143 |
| TIC353650675.01_pg | Orbital | 1214.9 / 1214.1 | 0.40 / 0.40 | 132 / 132 | 23 / 23 |
| TIC376963666.01_pg | OrbitalPoorlyConstrained | 936.3 / 935.9 | 0.93 / 0.92 | 91 / 58 | 16 / 177 |
| TIC164784457.01_pg | Orbital | 106.7 / 106.9 | 0.21 / 0.12 | 80 / 80 | 17 / 15 |
| TIC121048789.01_pg | AstroSpectroSB1 | 2557.7 / 8.9 | 0.17 / 0.09 | 97 / 88 | 133 / 116 |
| TIC402918064.01_pg | AstroSpectroSB1 | 746.7 / 746.6 | 0.17 / 0.18 | 136 / 135 | 297 / 118 |
| TIC209313886.01_pg | AstroSpectroSB1 | 234.8 / 234.8 | 0.21 / 0.21 | 86 / 86 | 225 / 45 |
| TIC178242590.01_pg | Orbital | 1069.2 / 1068.4 | 0.48 / 0.51 | 141 / 143 | 128 / 127 |
| TIC123042728.01_pg | Orbital | 106.0 / 106.0 | 0.57 / 0.56 | 76 / 77 | 25 / 26 |
| TIC381011161.01_pg | Orbital | 1072.9 / 1067.2 | 0.18 / 0.18 | 46 / 44 | 3 / 7 |
| TIC261746657.01_pg | Orbital | 396.0 / 396.7 | 0.63 / 0.65 | 128 / 125 | 169 / 161 |
| TIC337470211.01_pg | OrbitalAlternative | 1547.4 / 1562.8 | 0.23 / 0.25 | 129 / 130 | 158 / 157 |
| TIC269762258.01_pg | Orbital | 434.0 / 434.1 | 0.43 / 0.38 | 154 / 153 | 39 / 34 |
| TIC158113583.01_pg | OrbitalPoorlyConstrained | 472.0 / 469.8 | 0.61 / 0.61 | 86 / 87 | 129 / 127 |
| TIC427240420.01_pg | Orbital | 322.7 / 322.6 | 0.28 / 0.28 | 89 / 89 | 161 / 161 |
| TIC367106469.01_pg | Orbital | 1596.9 / 1580.9 | 0.40 / 0.38 | 126 / 126 | 60 / 60 |
| TIC313142195.01_pg | SB1 | 8.3 / 8.3 | 0.04 / 0.04 | nan / 159 | nan / 94 |
| TIC229804573.01_pg | Orbital | 723.6 / 723.9 | 0.21 / 0.20 | 70 / 70 | 118 / 119 |
| TIC426803687.01_pg | Orbital | 1131.6 / 1130.6 | 0.83 / 0.81 | 147 / 158 | 6 / 138 |
| TIC388602832.01_pg | Orbital | 2038.7 / 1323.9 | 0.83 / 0.80 | 152 / 132 | 128 / 101 |
| TIC138971570.01_pg | Orbital | 1360.9 / 1358.8 | 0.08 / 0.08 | 109 / 109 | 1 / 0 |
| TIC120251815.01_pg | Orbital | 1938.0 / 570.2 | 0.18 / 0.69 | 93 / 89 | 84 / 167 |
| TIC95778110.01_pg | AstroSpectroSB1 | 982.4 / 982.6 | 0.74 / 0.72 | 104 / 103 | 8 / 8 |
| TIC322493523.01_pg | Orbital | 1064.2 / 1063.2 | 0.70 / 0.71 | 95 / 97 | 25 / 25 |
| TIC196920546.01_pg | Orbital | 1358.8 / 1396.7 | 0.47 / 0.50 | 58 / 59 | 110 / 113 |
| TIC278068108.01_pg | Orbital | 223.8 / 223.0 | 0.73 / 0.70 | 67 / 33 | 66 / 100 |
| TIC272609309.01_pg | Orbital | 479.5 / 479.4 | 0.13 / 0.15 | 124 / 124 | 24 / 25 |
| TIC140346195.01_pg | SB2 | 60.9 / 60.6 | 0.71 / 0.58 | nan / 163 | nan / 155 |
| TIC77139245.01_pg | OrbitalAlternative | 5050.8 / 3301.5 | 0.50 / 0.40 | 50 / 40 | 95 / 92 |
| TIC115275539.01_pg | Orbital | 3480.1 / 3359.1 | 0.33 / 0.31 | 62 / 61 | 149 / 148 |
| TIC377506471.01_pg | RVS | 466.2 / 468.2 | 0.59 / 0.70 | 73 / 70 | nan / 174 |
| TIC337094559.01_pg | Orbital | 1220.7 / 1219.2 | 0.55 / 0.52 | 105 / 105 | 0 / 180 |
| TIC5981829.01_pg | Orbital | 1160.5 / 1167.9 | 0.63 / 0.60 | 100 / 99 | 55 / 55 |
| TIC373844472.01_pg | AstroSpectroSB1 | 175.5 / 175.7 | 0.51 / 0.34 | 95 / 91 | 267 / 79 |
| TIC147201138.01_pg | Orbital | 844.5 / 835.8 | 0.78 / 0.75 | 90 / 96 | 93 / 97 |
| TIC237234024.01_pg | Orbital | 171.8 / 172.2 | 0.27 / 0.25 | 92 / 92 | 38 / 37 |
| TIC41536849.01_pg | Orbital | 1393.4 / 1392.7 | 0.70 / 0.71 | 87 / 87 | 150 / 150 |
| TIC239022536.01_pg | OrbitalAlternative | 623.6 / 622.8 | 0.34 / 0.35 | 69 / 68 | 20 / 19 |
| TIC452575636.01_pg | Orbital | 803.9 / 804.2 | 0.67 / 0.65 | 87 / 87 | 128 / 128 |
| TIC55369219.01_pg | Orbital | 621.8 / 621.5 | 0.27 / 0.32 | 82 / 82 | 33 / 30 |
| TIC364964726.01_pg | Orbital | 104.6 / 104.6 | 0.24 / 0.22 | 61 / 59 | 24 / 23 |
| TIC332488398.01_pg | AstroSpectroSB1 | 1291.6 / 1359.7 | 0.68 / 0.51 | 88 / 85 | 2 / 1 |
| TIC327259175.01_pg | Orbital | 1205.1 / 1204.8 | 0.38 / 0.38 | 58 / 58 | 40 / 40 |
| TIC38699825.01_pg | Orbital | 1472.1 / 1471.0 | 0.60 / 0.64 | 126 / 127 | 166 / 164 |
| TIC441687696.01_pg | Orbital | 1737.2 / 1721.0 | 0.52 / 0.50 | 62 / 60 | 139 / 140 |
| TIC27654882.01_pg | Orbital | 2569.9 / 2381.4 | 0.44 / 0.39 | 74 / 74 | 162 / 163 |
| TIC260161144.01_pg | Orbital | 2051.3 / 2124.6 | 0.67 / 0.75 | 101 / 101 | 165 / 164 |
| TIC116417661.01_pg | Orbital | 352.3 / 351.8 | 0.37 / 0.32 | 92 / 91 | 10 / 10 |
| TIC156091346.01_pg | SB1 | 257.3 / 257.3 | 0.55 / 0.55 | nan / 93 | nan / 110 |
| TIC11480287.01_pg | Orbital | 424.0 / 420.1 | 0.49 / 0.25 | 33 / 23 | 80 / 77 |
| TIC219222201.01_pg | Orbital | 2584.8 / 2419.6 | 0.60 / 0.58 | 115 / 115 | 110 / 111 |
| TIC435715608.01_pg | RVS | 1801.4 / 1810.8 | 0.12 / 0.12 | 91 / 91 | nan / 90 |
| TIC255802749.01_pg | Orbital | 174.4 / 173.8 | 0.17 / 0.23 | 84 / 83 | 108 / 105 |
| TIC364186087.01_pg | Orbital | 1019.2 / 1029.3 | 0.16 / 0.06 | 95 / 94 | 173 / 171 |
| TIC166624433.01_pg | Orbital | 180.4 / 174.6 | 0.06 / 0.54 | 83 / 77 | 147 / 151 |
| TIC357358259.01_pg | Orbital | 19.1 / 19.1 | 0.34 / 0.13 | 81 / 51 | 152 / 92 |
| TIC150361911.01_pg | Orbital | 2437.6 / 594.1 | 0.41 / 0.74 | 24 / 81 | 147 / 78 |
| TIC177118177.01_pg | Orbital | 1338.3 / 1349.2 | 0.17 / 0.15 | 83 / 81 | 7 / 9 |
| TIC233193944.01_pg | Orbital | 3617.2 / 2256.7 | 0.74 / 0.56 | 94 / 92 | 133 / 135 |
| TIC366972961.01_pg | Orbital | 1445.5 / 1445.2 | 0.21 / 0.21 | 143 / 144 | 93 / 94 |
| TIC229910746.01_pg | Orbital | 1827.1 / 1788.2 | 0.30 / 0.28 | 26 / 25 | 72 / 74 |
| TIC275367529.01_pg | AstroSpectroSB1 | 103.9 / 103.9 | 0.61 / 0.60 | 113 / 113 | 127 / 127 |
| TIC306272819.01_pg | Orbital | 910.2 / 974.5 | 0.47 / 0.56 | 87 / 84 | 98 / 102 |
| TIC276162169.01_pg | Orbital | 117.3 / 117.7 | 0.33 / 0.33 | 90 / 90 | 82 / 80 |
| TIC423524230.01_pg | Orbital | 132.1 / 132.3 | 0.02 / 0.03 | 101 / 99 | 173 / 172 |
| TIC396134795.01_pg | Orbital | 1424.8 / 1423.9 | 0.16 / 0.15 | 108 / 108 | 137 / 137 |
| TIC14207118.01_pg | Orbital | 2862.1 / 2856.3 | 0.36 / 0.35 | 13 / 13 | 134 / 126 |
| TIC164557531.01_pg | Orbital | 1176.2 / 1171.3 | 0.09 / 0.08 | 113 / 113 | 179 / 180 |
| TIC387107961.01_pg | Orbital | 443.1 / 447.3 | 0.30 / 0.54 | 88 / 94 | 1 / 5 |
| TIC330234754.01_pg | Orbital | 401.5 / 127.1 | 0.50 / 0.61 | 75 / 45 | 149 / 168 |
| TIC238742795.01_pg | SB1 | 881.6 / 870.6 | 0.34 / 0.37 | nan / 81 | nan / 36 |
| TIC220569051.01_pg | Orbital | 1828.4 / 1715.5 | 0.28 / 0.36 | 108 / 107 | 36 / 36 |
| TIC307304908.01_pg | Orbital | 2417.8 / 2789.6 | 0.45 / 0.68 | 69 / 41 | 58 / 59 |
| TIC11113164.01_pg | Orbital | 1423.0 / 1447.4 | 0.43 / 0.48 | 70 / 62 | 90 / 84 |
| TIC237069277.01_pg | Orbital | 2270.4 / 616.1 | 0.72 / 0.84 | 71 / 83 | 94 / 96 |
| TIC172193428.01_pg | Orbital | 929.6 / 929.2 | 0.40 / 0.40 | 100 / 100 | 166 / 166 |
| TIC92350408.01_pg | AstroSpectroSB1 | 1580.8 / 1547.3 | 0.52 / 0.53 | 95 / 95 | 113 / 113 |
| TIC150326668.01_pg | Orbital | 2928.0 / 3631.0 | 0.31 / 0.38 | 92 / 93 | 61 / 61 |
| TIC331947033.01_pg | AstroSpectroSB1 | 218.9 / 218.9 | 0.60 / 0.59 | 93 / 93 | 8 / 8 |
| TIC255744818.01_pg | Orbital | 1695.1 / 1760.5 | 0.34 / 0.34 | 76 / 76 | 89 / 87 |
| TIC63192395.01_pg | Orbital | 182.9 / 183.2 | 0.23 / 0.32 | 86 / 83 | 56 / 56 |
| TIC415345299.01_pg | AstroSpectroSB1 | 908.3 / 908.9 | 0.09 / 0.09 | 53 / 53 | 186 / 6 |
| TIC190885165.01_pg | OrbitalAlternative | 227.3 / 227.0 | 0.10 / 0.10 | 94 / 94 | 114 / 113 |
| TIC418292424.01_pg | Orbital | 1347.7 / 1356.9 | 0.50 / 0.50 | 87 / 87 | 35 / 35 |
| TIC338071673.01_pg | Orbital | 1381.5 / 1394.9 | 0.69 / 0.68 | 110 / 111 | 44 / 45 |
| TIC296672022.01_pg | Orbital | 1987.3 / 85.8 | 0.48 / 0.37 | 71 / 16 | 16 / 103 |
| TIC417728778.01_pg | Orbital | 806.1 / 807.8 | 0.36 / 0.34 | 31 / 32 | 94 / 85 |
| TIC13968858.01_pg | Orbital | 291.3 / 292.5 | 0.69 / 0.42 | 85 / 83 | 153 / 147 |
| TIC128790976.01_pg | Orbital | 9824.8 / 2260.0 | 0.70 / 0.20 | 60 / 72 | 41 / 40 |
| TIC183469904.01_pg | Orbital | 328.7 / 326.1 | 0.45 / 0.44 | 63 / 61 | 146 / 146 |
| TIC76989773.01_pg | AstroSpectroSB1 | 1195.0 / 1195.9 | 0.19 / 0.19 | 94 / 94 | 178 / 178 |
| TIC316317026.01_pg | Orbital | 1657.6 / 1646.3 | 0.11 / 0.11 | 45 / 45 | 38 / 38 |
| TIC220397947.01_pg | Orbital | 76.5 / 76.8 | 0.15 / 0.45 | 98 / 94 | 131 / 135 |
| TIC311925584.01_pg | RVS | 22.4 / 176.7 | 0.51 / 0.25 | 74 / 94 | nan / 174 |
| TIC390554357.01_pg | Orbital | 1319.2 / 1325.3 | 0.33 / 0.35 | 50 / 50 | 47 / 46 |
| TIC435863262.01_pg | AstroSpectroSB1 | 902.3 / 905.0 | 0.34 / 0.34 | 86 / 86 | 17 / 17 |
| TIC175182754.01_pg | Orbital | 1909.0 / 100.1 | 0.53 / 0.34 | 100 / 144 | 179 / 43 |
| TIC59834339.01_pg | SB1 | 399.8 / 395.7 | 0.64 / 0.56 | nan / 73 | nan / 132 |
| TIC231010756.01_pg | Orbital | 2488.5 / 2286.5 | 0.61 / 0.59 | 81 / 81 | 105 / 105 |
| TIC309434176.01_pg | Orbital | 1081.1 / 1081.8 | 0.20 / 0.25 | 95 / 95 | 76 / 75 |
| TIC317507345.01_pg | Orbital | 2500.5 / 2569.1 | 0.68 / 0.70 | 90 / 91 | 5 / 5 |
| TIC373702832.01_pg | Orbital | 994.6 / 1001.9 | 0.60 / 0.54 | 46 / 37 | 104 / 134 |
| TIC90911675.01_pg | OrbitalPoorlyConstrained | 2257.4 / 2455.7 | 0.71 / 0.71 | 44 / 48 | 65 / 65 |
| TIC24972851.01_pg | Orbital | 1357.2 / 1381.5 | 0.26 / 0.27 | 51 / 51 | 156 / 156 |
| TIC49671442.01_pg | AstroSpectroSB1 | 2084.3 / 2087.4 | 0.21 / 0.20 | 67 / 66 | 309 / 129 |
| TIC271924412.01_pg | AstroSpectroSB1 | 112.9 / 112.9 | 0.25 / 0.14 | 84 / 83 | 323 / 139 |
| TIC281341249.01_pg | AstroSpectroSB1 | 946.0 / 943.7 | 0.85 / 0.83 | 92 / 92 | 334 / 154 |
| TIC452563490.01_pg | Orbital | 598.6 / 598.1 | 0.32 / 0.20 | 84 / 85 | 157 / 158 |
| TIC350480660.01_pg | OrbitalAlternative | 4069.0 / 3211.3 | 0.46 / 0.41 | 90 / 90 | 122 / 122 |
| TIC48476907.01_pg | Orbital | 776.4 / 776.3 | 0.71 / 0.71 | 169 / 168 | 54 / 48 |
| TIC417497545.01_pg | AstroSpectroSB1 | 924.5 / 924.9 | 0.15 / 0.14 | 108 / 106 | 109 / 109 |
| TIC265613590.01_pg | Orbital | 793.3 / 793.9 | 0.25 / 0.24 | 92 / 92 | 106 / 106 |
| TIC17468122.01_pg | RVS | 132.4 / 132.2 | 0.81 / 0.54 | 30 / 16 | nan / 134 |
| TIC417585921.01_pg | Orbital | 566.0 / 567.8 | 0.24 / 0.30 | 102 / 106 | 51 / 49 |
| TIC166773165.01_pg | Orbital | 2527.4 / 2280.2 | 0.05 / 0.06 | 80 / 79 | 23 / 23 |
| TIC26568753.01_pg | Orbital | 6296.9 / 2605.5 | 0.76 / 0.47 | 45 / 50 | 160 / 172 |
| TIC438071843.01_pg | AstroSpectroSB1 | 1348.2 / 1345.5 | 0.08 / 0.08 | 95 / 95 | 123 / 123 |
| TIC143848624.01_pg | Orbital | 1226.2 / 1226.0 | 0.41 / 0.41 | 149 / 149 | 7 / 8 |
| TIC278956474.01_pg | Orbital | 1204.9 / 1214.8 | 0.22 / 0.24 | 89 / 90 | 61 / 61 |
| TIC470124714.01_pg | Orbital | 774.5 / 761.8 | 0.14 / 0.14 | 88 / 89 | 155 / 154 |
| TIC470208013.01_pg | Orbital | 2127.4 / 204.9 | 0.41 / 0.39 | 119 / 84 | 76 / 131 |
| TIC128721058.01_pg | Orbital | 1314.8 / 1316.5 | 0.33 / 0.33 | 158 / 158 | 112 / 112 |
| TIC343757299.01_pg | Orbital | 3013.3 / 1676.6 | 0.66 / 0.36 | 119 / 119 | 136 / 147 |
| TIC409934687.01_pg | Orbital | 662.4 / 661.9 | 0.11 / 0.08 | 106 / 105 | 115 / 117 |
| TIC190390679.01_pg | Orbital | 5696.9 / 2538.3 | 0.83 / 0.65 | 28 / 45 | 21 / 40 |
| TIC167795859.01_pg | Orbital | 1361.8 / 1271.8 | 0.25 / 0.27 | 65 / 62 | 91 / 88 |
| TIC376339249.01_pg | OrbitalAlternative | 3519.3 / 3897.4 | 0.54 / 0.56 | 94 / 94 | 35 / 35 |
| TIC454058066.01_pg | Orbital | 965.7 / 970.6 | 0.24 / 0.24 | 43 / 43 | 6 / 4 |
| TIC99013269.01_pg | AstroSpectroSB1 | 603.8 / 603.8 | 0.47 / 0.47 | 93 / 93 | 268 / 88 |
| TIC408618999.01_pg | Orbital | 567.0 / 575.5 | 0.16 / 0.39 | 89 / 85 | 16 / 23 |
| TIC436103335.01_pg | SB1 | 1985.4 / 1986.6 | 0.21 / 0.21 | nan / 56 | nan / 97 |
| TIC370678161.01_pg | OrbitalAlternative | 489.5 / 490.8 | 0.28 / 0.20 | 94 / 93 | 6 / 8 |
| TIC252294709.01_pg | Orbital | 3524.5 / 3132.4 | 0.36 / 0.31 | 85 / 85 | 143 / 143 |
| TIC333127661.01_pg | Orbital | 2024.1 / 1971.9 | 0.13 / 0.16 | 104 / 104 | 158 / 157 |
| TIC199661915.01_pg | RVS | 1345.6 / 1348.8 | 0.63 / 0.63 | 107 / 107 | nan / 73 |
| TIC77320223.01_pg | Orbital | 209.2 / 208.4 | 0.10 / 0.15 | 85 / 85 | 2 / 4 |
| TIC167692429.01_pg | Orbital | 329.1 / 328.8 | 0.59 / 0.53 | 88 / 86 | 36 / 36 |
| TIC240911922.01_pg | AstroSpectroSB1 | 2756.5 / 381.1 | 0.48 / 0.51 | 60 / 142 | 245 / 155 |
| TIC29478974.01_pg | Orbital | 2119.9 / 2122.6 | 0.50 / 0.47 | 66 / 66 | 65 / 64 |
| TIC59091000.01_pg | SB1 | 2014.1 / 2760.7 | 0.10 / 0.20 | nan / 24 | nan / 178 |
| TIC468754960.01_pg | Orbital | 944.7 / 918.6 | 0.30 / 0.11 | 114 / 118 | 116 / 111 |
| TIC44631957.01_pg | Orbital | 722.1 / 722.3 | 0.05 / 0.06 | 9 / 8 | 8 / 180 |
| TIC374447935.01_pg | AstroSpectroSB1 | 5755.5 / 3898.7 | 0.63 / 0.53 | 70 / 71 | 313 / 135 |
| TIC333868181.01_pg | Orbital | 2563.9 / 2262.0 | 0.25 / 0.22 | 72 / 70 | 107 / 107 |
| TIC24704862.01_pg | Orbital | 1092.4 / 1090.3 | 0.08 / 0.10 | 90 / 90 | 9 / 9 |
| TIC167208380.01_pg | Orbital | 903.8 / 908.9 | 0.52 / 0.53 | 116 / 116 | 150 / 152 |
| TIC410654298.01_pg | AstroSpectroSB1 | 169.5 / 169.3 | 0.40 / 0.22 | 150 / 156 | 302 / 126 |
| TIC3815360.01_pg | AstroSpectroSB1 | 349.1 / 348.7 | 0.14 / 0.13 | 88 / 87 | 119 / 119 |
| TIC300560295.01_pg | Orbital | 2071.4 / 2225.8 | 0.10 / 0.12 | 110 / 109 | 93 / 94 |
| TIC384031569.01_pg | Orbital | 1476.5 / 1530.2 | 0.35 / 0.38 | 89 / 90 | 148 / 148 |
| TIC462785373.01_pg | Orbital | 1884.0 / 2036.6 | 0.14 / 0.13 | 88 / 89 | 42 / 42 |
| TIC237105551.01_pg | Orbital | 9993.9 / 3896.8 | 0.70 / 0.45 | 45 / 51 | 72 / 76 |
| TIC198008281.01_pg | Orbital | 137.6 / 138.2 | 0.46 / 0.37 | 129 / 128 | 81 / 73 |
| TIC118826280.01_pg | OrbitalAlternative | 1831.9 / 465.7 | 0.56 / 0.11 | 93 / 86 | 177 / 34 |
| TIC396339551.01_pg | Orbital | 157.7 / 157.7 | 0.05 / 0.06 | 98 / 98 | 44 / 44 |
| TIC356001283.01_pg | OrbitalAlternative | 1034.4 / 1013.8 | 0.26 / 0.28 | 115 / 113 | 93 / 96 |
| TIC371738956.01_pg | Orbital | 1450.1 / 1441.2 | 0.92 / 0.87 | 100 / 100 | 92 / 90 |
| TIC365301387.01_pg | SB1 | 211.6 / 212.0 | 0.04 / 0.18 | nan / 91 | nan / 97 |
| TIC402130407.01_pg | VIMO | 3347.0 / 3172.0 | 0.29 / 0.31 | 30 / 29 | 87 / 55 |
| TIC219843981.01_pg | Orbital | 636.6 / 640.7 | 0.40 / 0.67 | 75 / 77 | 81 / 83 |
| TIC394452884.01_pg | SB1 | 488.3 / 494.0 | 0.30 / 0.39 | nan / 77 | nan / 128 |
| TIC123625970.01_pg | AstroSpectroSB1 | 1722.9 / 2315.0 | 0.57 / 0.18 | 41 / 20 | 199 / 175 |
| TIC262434790.01_pg | Orbital | 1042.7 / 1124.0 | 0.12 / 0.46 | 25 / 24 | 139 / 51 |
| TIC239309691.01_pg | OrbitalPoorlyConstrained | 3496.6 / 3035.5 | 0.28 / 0.23 | 72 / 71 | 137 / 137 |
| TIC412063998.01_pg | Orbital | 722.3 / 826.9 | 0.34 / 0.61 | 107 / 120 | 13 / 4 |
| TIC207496306.01_pg | Orbital | 112.7 / 113.1 | 0.04 / 0.03 | 99 / 102 | 9 / 17 |
| TIC36883123.01_pg | SB1 | 2194.5 / 42.0 | 0.32 / 0.78 | nan / 97 | nan / 162 |
| TIC139703005.01_pg | Orbital | 762.6 / 761.8 | 0.19 / 0.20 | 72 / 72 | 63 / 63 |
| TIC296449358.01_pg | Orbital | 307.4 / 307.6 | 0.48 / 0.49 | 148 / 149 | 89 / 91 |
| TIC115046240.01_pg | Orbital | 769.3 / 771.2 | 0.43 / 0.42 | 160 / 170 | 163 / 56 |
| TIC461662516.01_pg | Orbital | 904.2 / 21.6 | 0.47 / 0.51 | 48 / 34 | 7 / 115 |
| TIC345482340.01_pg | Orbital | 2005.6 / 44.4 | 0.23 / 0.37 | 46 / 25 | 5 / 148 |
| TIC198416591.01_pg | Orbital | 1120.5 / 1115.1 | 0.51 / 0.74 | 128 / 132 | 46 / 28 |
| TIC424723563.01_pg | VIMO | 3213.3 / 2247.1 | 0.80 / 0.63 | 112 / 131 | 85 / 84 |
| TIC335720078.01_pg | Orbital | 996.4 / 992.0 | 0.34 / 0.29 | 158 / 157 | 16 / 6 |
| TIC452955107.01_pg | AstroSpectroSB1 | 450.7 / 449.7 | 0.28 / 0.22 | 132 / 132 | 69 / 70 |
| TIC118271404.01_pg | SB2 | 9.4 / 39.0 | 0.11 / 0.49 | nan / 52 | nan / 126 |
| TIC24606516.01_pg | Orbital | 1655.3 / 1654.5 | 0.48 / 0.49 | 95 / 94 | 113 / 113 |
| TIC320536498.01_pg | Orbital | 1083.3 / 1081.9 | 0.68 / 0.62 | 123 / 123 | 161 / 158 |
| TIC31655792.01_pg | OrbitalAlternative | 3077.6 / 697.8 | 0.54 / 0.34 | 77 / 89 | 133 / 117 |
| TIC55753802.01_pg | Orbital | 2319.4 / 2194.9 | 0.64 / 0.62 | 22 / 19 | 2 / 7 |
| TIC8673277.01_pg | OrbitalAlternative | 456.7 / 457.2 | 0.28 / 0.30 | 106 / 106 | 127 / 127 |
| TIC237130278.01_pg | Orbital | 509.3 / 519.1 | 0.17 / 0.34 | 76 / 46 | 121 / 82 |
| TIC320268279.01_pg | Orbital | 824.6 / 828.8 | 0.44 / 0.47 | 115 / 115 | 106 / 106 |
| TIC366557556.01_pg | Orbital | 234.9 / 234.8 | 0.69 / 0.70 | 26 / 24 | 142 / 145 |
| TIC176983267.01_pg | OrbitalPoorlyConstrained | 4259.3 / 2010.5 | 0.31 / 0.19 | 143 / 159 | 144 / 132 |
| TIC377296926.01_pg | Orbital | 2342.8 / 595.3 | 0.45 / 0.94 | 94 / 96 | 175 / 168 |
| TIC661540044.01_pg | OrbitalAlternative | 459.9 / 459.7 | 0.23 / 0.23 | 48 / 48 | 0 / 1 |
| TIC198280388.01_pg | Orbital | 632.0 / 627.6 | 0.08 / 0.15 | 83 / 83 | 125 / 127 |
| TIC219176881.01_pg | OrbitalPoorlyConstrained | 4862.7 / 599.7 | 0.35 / 0.39 | 126 / 84 | 60 / 95 |
| TIC315937374.01_pg | Orbital | 664.7 / 665.3 | 0.24 / 0.23 | 99 / 100 | 108 / 109 |
| TIC377251803.01_pg | Orbital | 1309.0 / 1309.0 | 0.23 / 0.23 | 13 / 12 | 9 / 6 |
| TIC356150515.01_pg | Orbital | 2086.3 / 1966.7 | 0.35 / 0.55 | 101 / 96 | 130 / 121 |
| TIC144598282.01_pg | Orbital | 377.6 / 379.5 | 0.22 / 0.23 | 92 / 91 | 151 / 150 |
| TIC316250867.01_pg | Orbital | 1258.1 / 1246.0 | 0.68 / 0.67 | 70 / 61 | 33 / 33 |
| TIC273872891.01_pg | Orbital | 937.9 / 944.0 | 0.22 / 0.35 | 98 / 99 | 89 / 92 |
| TIC410359089.01_pg | OrbitalPoorlyConstrained | 5129.7 / 2865.8 | 0.43 / 0.26 | 124 / 134 | 149 / 147 |
| TIC240873079.01_pg | Orbital | 603.5 / 590.6 | 0.58 / 0.60 | 76 / 75 | 105 / 104 |
| TIC83939434.01_pg | Orbital | 1892.0 / 29.1 | 0.35 / 0.43 | 64 / 106 | 102 / 159 |
| TIC303441920.01_pg | Orbital | 489.1 / 490.5 | 0.85 / 0.74 | 141 / 166 | 35 / 14 |
| TIC245950209.01_pg | Orbital | 543.7 / 541.8 | 0.28 / 0.26 | 104 / 104 | 48 / 49 |
| TIC26432264.01_pg | Orbital | 1384.6 / 1378.7 | 0.72 / 0.67 | 89 / 91 | 174 / 171 |
| TIC471013508.01_pg | Orbital | 2074.9 / 2005.2 | 0.33 / 0.33 | 78 / 78 | 30 / 31 |
| TIC469979014.01_pg | Orbital | 2074.9 / 2040.2 | 0.33 / 0.35 | 78 / 78 | 30 / 31 |
| TIC219423316.01_pg | Orbital | 1495.4 / 1475.4 | 0.28 / 0.29 | 130 / 130 | 41 / 42 |
| TIC150388753.01_pg | Orbital | 995.4 / 995.1 | 0.06 / 0.07 | 126 / 125 | 91 / 90 |
| TIC173710176.01_pg | Orbital | 48.3 / 48.3 | 0.60 / 0.45 | 108 / 108 | 155 / 157 |
| TIC139419658.01_pg | AstroSpectroSB1 | 1451.4 / 1442.8 | 0.81 / 0.81 | 55 / 54 | 293 / 113 |
| TIC452895993.01_pg | OrbitalPoorlyConstrained | 1802.8 / 1584.6 | 0.26 / 0.32 | 75 / 68 | 134 / 132 |
| TIC118826280.01_gaia | OrbitalAlternative | 1831.9 / 1980.5 | 0.56 / 0.55 | 93 / 93 | 177 / 176 |
| TIC402130407.01_gaia | VIMO | 3347.0 / 4123.2 | 0.29 / 0.38 | 30 / 21 | 87 / 32 |
| TIC229741985.01_gaia | Orbital | 47.8 / 47.7 | 0.20 / 0.75 | 118 / 168 | 89 / 88 |
| TIC140493525.01_gaia | Orbital | 525.6 / 524.2 | 0.20 / 0.59 | 97 / 97 | 3 / 2 |
| TIC262434790.01_gaia | Orbital | 1042.7 / 1121.5 | 0.12 / 0.47 | 25 / 30 | 139 / 59 |
| TIC123625970.01_gaia | AstroSpectroSB1 | 1722.9 / 1721.2 | 0.57 / 0.57 | 41 / 41 | 199 / 19 |
| TIC239309691.01_gaia | OrbitalPoorlyConstrained | 3496.6 / 3565.2 | 0.28 / 0.28 | 72 / 73 | 137 / 137 |
| TIC412063998.01_gaia | Orbital | 722.3 / 826.4 | 0.34 / 0.61 | 107 / 124 | 13 / 5 |
| TIC36883123.01_gaia | SB1 | 2194.5 / 2848.1 | 0.32 / 0.41 | nan / 36 | nan / 58 |
| TIC369218857.01_gaia | Orbital | 2039.8 / 2096.2 | 0.19 / 0.20 | 127 / 129 | 145 / 144 |
| TIC164776925.01_gaia | VIMO | 2775.2 / 2881.1 | 0.54 / 0.66 | 86 / 84 | 168 / 168 |
| TIC401928563.01_gaia | Orbital | 1999.9 / 2584.4 | 0.49 / 0.62 | 96 / 100 | 102 / 103 |
| TIC115046240.01_gaia | Orbital | 769.3 / 770.0 | 0.43 / 0.43 | 160 / 166 | 163 / 148 |
| TIC233205987.01_gaia | SB1 | 41.1 / 41.0 | 0.47 / 0.40 | nan / 69 | nan / 144 |
| TIC345482340.01_gaia | Orbital | 2005.6 / 2006.5 | 0.23 / 0.57 | 46 / 51 | 5 / 109 |
| TIC461662516.01_gaia | Orbital | 904.2 / 916.4 | 0.47 / 0.39 | 48 / 21 | 7 / 58 |
| TIC424723563.01_gaia | VIMO | 3213.3 / 2521.4 | 0.80 / 0.88 | 112 / 131 | 85 / 55 |
| TIC118271404.01_gaia | SB2 | 9.4 / 9.4 | 0.11 / 0.13 | nan / 62 | nan / 149 |
| TIC115105140.01_gaia | OrbitalAlternative | 3569.2 / 3780.3 | 0.69 / 0.67 | 42 / 48 | 14 / 16 |
| TIC31655792.01_gaia | OrbitalAlternative | 3077.6 / 3058.9 | 0.54 / 0.22 | 77 / 72 | 133 / 127 |
| TIC103777040.01_gaia | Orbital | 1741.3 / 1719.5 | 0.73 / 0.74 | 120 / 120 | 138 / 139 |
| TIC219176881.01_gaia | OrbitalPoorlyConstrained | 4862.7 / 5157.2 | 0.35 / 0.24 | 126 / 153 | 60 / 116 |
| TIC176983267.01_gaia | OrbitalPoorlyConstrained | 4259.3 / 3322.3 | 0.31 / 0.17 | 143 / 147 | 144 / 143 |
| TIC377296926.01_gaia | Orbital | 2342.8 / 2601.5 | 0.45 / 0.42 | 94 / 94 | 175 / 176 |
| TIC65348716.01_gaia | VIMO | 2819.7 / 2760.9 | 0.80 / 0.77 | 88 / 88 | 66 / 64 |
| TIC408552008.01_gaia | OrbitalAlternative | 367.9 / 366.2 | 0.29 / 0.27 | 95 / 98 | 48 / 65 |
| TIC383722507.01_gaia | Orbital | 655.8 / 655.5 | 0.30 / 0.22 | 114 / 116 | 27 / 25 |
| TIC159803421.01_gaia | AstroSpectroSB1 | 1888.8 / 1777.7 | 0.70 / 0.68 | 91 / 137 | 47 / 34 |
| TIC219900027.01_gaia | Orbital | 1976.9 / 1936.2 | 0.51 / 0.61 | 37 / 33 | 10 / 178 |
| TIC197760286.01_gaia | Orbital | 2306.9 / 2276.7 | 0.90 / 0.90 | 109 / 109 | 26 / 26 |
| TIC77557473.01_gaia | OrbitalAlternative | 2147.2 / 2166.9 | 0.50 / 0.47 | 28 / 13 | 134 / 1 |
| TIC377251803.01_gaia | Orbital | 1309.0 / 1309.5 | 0.23 / 0.23 | 13 / 12 | 9 / 6 |
| TIC356150515.01_gaia | Orbital | 2086.3 / 1964.6 | 0.35 / 0.55 | 101 / 97 | 130 / 122 |
| TIC126602778.01_gaia | RVS | 348.6 / 338.3 | 0.33 / 0.24 | 74 / 71 | nan / 119 |
| TIC410359089.01_gaia | OrbitalPoorlyConstrained | 5129.7 / 4839.0 | 0.43 / 0.41 | 124 / 125 | 149 / 149 |
| TIC211412634.01_gaia | Orbital | 2039.0 / 2012.6 | 0.46 / 0.45 | 101 / 106 | 144 / 145 |
| TIC14091704.01_gaia | AstroSpectroSB1 | 3833.4 / 3943.5 | 0.73 / 0.74 | 24 / 23 | 3 / 4 |
| TIC300972613.01_gaia | AstroSpectroSB1 | 5474.7 / 6579.7 | 0.60 / 0.64 | 97 / 97 | 360 / 180 |
| TIC248410138.01_gaia | Orbital | 1325.8 / 1287.8 | 0.16 / 0.25 | 89 / 88 | 51 / 47 |
| TIC60479151.01_gaia | SB1 | 182.5 / 182.5 | 0.65 / 0.65 | nan / 76 | nan / 69 |
| TIC154511165.01_gaia | Orbital | 3708.6 / 2884.7 | 0.00 / 0.48 | 37 / 13 | 9 / 36 |
| TIC356820646.01_gaia | Orbital | 1019.8 / 1050.8 | 0.39 / 0.58 | 128 / 149 | 11 / 144 |
| TIC275537496.01_gaia | Orbital | 558.3 / 534.7 | 0.42 / 0.13 | 52 / 46 | 113 / 151 |
| TIC197886566.01_gaia | AstroSpectroSB1 | 2377.2 / 2369.5 | 0.19 / 0.19 | 104 / 104 | 24 / 24 |
| TIC83939434.01_gaia | Orbital | 1892.0 / 2135.4 | 0.35 / 0.39 | 64 / 87 | 102 / 127 |
| TIC258837989.01_gaia | Orbital | 384.2 / 381.7 | 0.33 / 0.41 | 117 / 109 | 82 / 82 |
| TIC315120782.01_gaia | VIMO | 2881.1 / 3608.3 | 0.80 / 0.84 | 144 / 140 | 175 / 12 |
| TIC279224984.01_gaia | Orbital | 2186.1 / 1961.1 | 0.71 / 0.76 | 133 / 132 | 35 / 48 |
| TIC418295363.01_gaia | SB1 | 176.5 / 177.6 | 0.20 / 0.22 | nan / 12 | nan / 51 |
| TIC219699532.01_gaia | OrbitalAlternative | 877.8 / 897.0 | 0.75 / 0.67 | 43 / 43 | 29 / 36 |
| TIC277565268.01_gaia | OrbitalPoorlyConstrained | 3516.3 / 3328.7 | 0.67 / 0.65 | 104 / 103 | 79 / 81 |
| TIC247205466.01_gaia | AstroSpectroSB1 | 3609.8 / 3926.1 | 0.35 / 0.36 | 101 / 102 | 325 / 145 |
| TIC469979014.01_gaia | Orbital | 2074.9 / 2044.2 | 0.33 / 0.35 | 78 / 78 | 30 / 31 |
| TIC256640207.01_gaia | Orbital | 1197.1 / 1265.2 | 0.54 / 0.38 | 34 / 43 | 5 / 65 |
| TIC302771290.01_gaia | Orbital | 355.7 / 358.9 | 0.11 / 0.17 | 142 / 134 | 178 / 165 |
| TIC219423316.01_gaia | Orbital | 1495.4 / 1474.3 | 0.28 / 0.29 | 130 / 130 | 41 / 42 |
| TIC274509791.01_gaia | Orbital | 388.6 / 388.8 | 0.61 / 0.59 | 41 / 36 | 30 / 32 |
| TIC121048789.01_gaia | AstroSpectroSB1 | 2557.7 / 2411.1 | 0.17 / 0.19 | 97 / 97 | 133 / 133 |
| TIC169573910.01_gaia | Orbital | 339.9 / 341.3 | 0.65 / 0.47 | 139 / 30 | 121 / 31 |
| TIC426803687.01_gaia | Orbital | 1131.6 / 1133.2 | 0.83 / 0.81 | 147 / 158 | 6 / 140 |
| TIC120251815.01_gaia | Orbital | 1938.0 / 2135.4 | 0.18 / 0.17 | 93 / 92 | 84 / 85 |
| TIC388602832.01_gaia | Orbital | 2038.7 / 2104.2 | 0.83 / 0.87 | 152 / 153 | 128 / 99 |
| TIC142148228.01_gaia | Orbital | 1833.1 / 1635.8 | 0.51 / 0.44 | 76 / 75 | 80 / 81 |
| TIC77139245.01_gaia | OrbitalAlternative | 5050.8 / 6562.9 | 0.50 / 0.61 | 50 / 48 | 95 / 88 |
| TIC121420805.01_gaia | Orbital | 448.4 / 452.6 | 0.08 / 0.48 | 96 / 98 | 80 / 82 |
| TIC115275539.01_gaia | Orbital | 3480.1 / 3384.8 | 0.33 / 0.32 | 62 / 61 | 149 / 148 |
| TIC193867475.01_gaia | AstroSpectroSB1 | 180.3 / 180.3 | 0.61 / 0.61 | 99 / 98 | 210 / 29 |
| TIC139419658.01_gaia | AstroSpectroSB1 | 1451.4 / 1449.7 | 0.81 / 0.81 | 55 / 54 | 293 / 114 |
| TIC285339013.01_gaia | SB1ScanAngleK1 | 2122.0 / 2137.8 | 0.56 / 0.52 | nan / 145 | nan / 118 |
| TIC177631209.01_gaia | Orbital | 59.4 / 59.9 | 0.24 / 0.45 | 107 / 123 | 60 / 57 |
| TIC272539879.01_gaia | Orbital | 579.1 / 581.3 | 0.38 / 0.71 | 133 / 153 | 18 / 48 |
| TIC71298511.01_gaia | Orbital | 1002.1 / 1070.1 | 0.28 / 0.77 | 90 / 89 | 53 / 54 |
| TIC27654882.01_gaia | Orbital | 2569.9 / 2381.2 | 0.44 / 0.39 | 74 / 74 | 162 / 162 |
| TIC260161144.01_gaia | Orbital | 2051.3 / 2125.0 | 0.67 / 0.75 | 101 / 101 | 165 / 164 |
| TIC219222201.01_gaia | Orbital | 2584.8 / 2466.9 | 0.60 / 0.58 | 115 / 115 | 110 / 111 |
| TIC38215399.01_gaia | Orbital | 873.2 / 868.8 | 0.62 / 0.61 | 31 / 28 | 133 / 124 |
| TIC150361911.01_gaia | Orbital | 2437.6 / 2470.9 | 0.41 / 0.42 | 24 / 22 | 147 / 149 |
| TIC233193944.01_gaia | Orbital | 3617.2 / 3170.5 | 0.74 / 0.73 | 94 / 140 | 133 / 122 |
| TIC14207118.01_gaia | Orbital | 2862.1 / 2880.0 | 0.36 / 0.35 | 13 / 12 | 134 / 135 |
| TIC330234754.01_gaia | Orbital | 401.5 / 403.4 | 0.50 / 0.79 | 75 / 72 | 149 / 152 |
| TIC220318793.01_gaia | Orbital | 121.9 / 122.0 | 0.52 / 0.49 | 81 / 81 | 59 / 59 |
| TIC220569051.01_gaia | Orbital | 1828.4 / 1587.1 | 0.28 / 0.60 | 108 / 102 | 36 / 44 |
| TIC307304908.01_gaia | Orbital | 2417.8 / 2355.8 | 0.45 / 0.65 | 69 / 94 | 58 / 50 |
| TIC11113164.01_gaia | Orbital | 1423.0 / 1450.6 | 0.43 / 0.50 | 70 / 60 | 90 / 84 |
| TIC92350408.01_gaia | AstroSpectroSB1 | 1580.8 / 1543.2 | 0.52 / 0.52 | 95 / 95 | 113 / 113 |
| TIC237069277.01_gaia | Orbital | 2270.4 / 2318.2 | 0.72 / 0.71 | 71 / 70 | 94 / 94 |
| TIC255744818.01_gaia | Orbital | 1695.1 / 1765.8 | 0.34 / 0.34 | 76 / 76 | 89 / 87 |
| TIC452895993.01_gaia | OrbitalPoorlyConstrained | 1802.8 / 1597.9 | 0.26 / 0.38 | 75 / 72 | 134 / 132 |
| TIC40244907.01_gaia | Orbital | 1363.0 / 1391.4 | 0.66 / 0.65 | 42 / 44 | 52 / 53 |
| TIC296672022.01_gaia | Orbital | 1987.3 / 2576.3 | 0.48 / 0.42 | 71 / 65 | 16 / 13 |
| TIC311925584.01_gaia | RVS | 22.4 / 22.4 | 0.51 / 0.06 | 74 / 75 | nan / 173 |
| TIC128790976.01_gaia | Orbital | 9824.8 / 9099.3 | 0.70 / 0.68 | 60 / 60 | 41 / 41 |
| TIC468997317.01_gaia | SB1ScanAngleK1 | 129.8 / 131.8 | 0.54 / 0.21 | nan / 42 | nan / 10 |
| TIC31134762.01_gaia | Orbital | 125.3 / 125.3 | 0.29 / 0.30 | 86 / 87 | 65 / 62 |
| TIC231010756.01_gaia | Orbital | 2488.5 / 2287.9 | 0.61 / 0.59 | 81 / 81 | 105 / 105 |
| TIC175182754.01_gaia | Orbital | 1909.0 / 2227.8 | 0.53 / 0.63 | 100 / 107 | 179 / 1 |
| TIC317507345.01_gaia | Orbital | 2500.5 / 2578.9 | 0.68 / 0.70 | 90 / 90 | 5 / 5 |
| TIC90911675.01_gaia | OrbitalPoorlyConstrained | 2257.4 / 2464.6 | 0.71 / 0.71 | 44 / 48 | 65 / 65 |
| TIC292013448.01_gaia | Orbital | 1576.0 / 1604.3 | 0.75 / 0.70 | 96 / 96 | 116 / 114 |
| TIC426541180.01_gaia | Orbital | 365.1 / 365.6 | 0.31 / 0.31 | 94 / 95 | 74 / 74 |
| TIC350480660.01_gaia | OrbitalAlternative | 4069.0 / 3624.1 | 0.46 / 0.43 | 90 / 90 | 122 / 122 |
| TIC26568753.01_gaia | Orbital | 6296.9 / 7050.8 | 0.76 / 0.78 | 45 / 43 | 160 / 159 |
| TIC470208013.01_gaia | Orbital | 2127.4 / 2226.2 | 0.41 / 0.37 | 119 / 124 | 76 / 77 |
| TIC343757299.01_gaia | Orbital | 3013.3 / 2779.2 | 0.66 / 0.66 | 119 / 122 | 136 / 137 |
| TIC190390679.01_gaia | Orbital | 5696.9 / 7401.6 | 0.83 / 0.86 | 28 / 23 | 21 / 15 |
| TIC376339249.01_gaia | OrbitalAlternative | 3519.3 / 3899.8 | 0.54 / 0.56 | 94 / 94 | 35 / 35 |
| TIC167795859.01_gaia | Orbital | 1361.8 / 1271.3 | 0.25 / 0.26 | 65 / 62 | 91 / 87 |
| TIC252294709.01_gaia | Orbital | 3524.5 / 3416.3 | 0.36 / 0.35 | 85 / 85 | 143 / 143 |
| TIC98337456.01_gaia | Orbital | 374.6 / 375.8 | 0.56 / 0.40 | 98 / 90 | 32 / 39 |
| TIC240911922.01_gaia | AstroSpectroSB1 | 2756.5 / 2668.9 | 0.48 / 0.47 | 60 / 60 | 245 / 67 |
| TIC29478974.01_gaia | Orbital | 2119.9 / 2137.1 | 0.50 / 0.47 | 66 / 66 | 65 / 64 |
| TIC59091000.01_gaia | SB1 | 2014.1 / 2031.7 | 0.10 / 0.11 | nan / 41 | nan / 176 |
| TIC374447935.01_gaia | AstroSpectroSB1 | 5755.5 / 5008.0 | 0.63 / 0.59 | 70 / 71 | 313 / 134 |
| TIC333868181.01_gaia | Orbital | 2563.9 / 2654.7 | 0.25 / 0.27 | 72 / 72 | 107 / 108 |
| TIC237105551.01_gaia | Orbital | 9993.9 / 9964.3 | 0.70 / 0.70 | 45 / 45 | 72 / 72 |
| TIC300560295.01_gaia | Orbital | 2071.4 / 2225.9 | 0.10 / 0.12 | 110 / 109 | 93 / 94 |

## Fit table: Keplerian model (one data set sees the orbit)

Only the data set with the signal (Delta chi^2 >= 25 in the fit) gives quantities: astrometry a0, i, node (mod 180) and M3 if the companion is dark (a luminous one is heavier); eclipse times the light-time amplitude and the minimum M3 (sin i = 1); RVs K and the minimum M3. M3 assumes the EB mass prior's median.

| fit | tier | P2 (d) | e | a0 (mas) | i (°) | node mod 180 (°) | M3 dark (Msun) | light time (s) | M3 min (Msun) | K (km/s) | ΔBIC | Δχ² timing / astrometry / RV | flags | ESS | converged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC231810776.01_pg | T | 1401.1 [1397.6, 1404.4] | 0.16 [0.15, 0.17] | – | – | – | – | 39 [39, 40] | 0.04 | – | 5054 | 15003 / 8 / 1 | alias_ambiguous | 2093 | True |
| TIC167722431.01_pg | T | 1791.2 [1776.2, 1805.6] | 0.31 [0.30, 0.33] | – | – | – | – | 71 [70, 72] | 0.10 | – | 4794 | 10294 / 1 / 1 |  | 1824 | True |
| TIC198408416.01_pg | T | 1147.3 [1145.4, 1149.4] | 0.77 [0.76, 0.78] | – | – | – | – | 81 [80, 81] | 0.12 | – | 4492 | 15672 / 1 / 1 | e_grid_edge | 2111 | True |
| TIC260162199.01_pg | T | 430.2 [429.8, 430.4] | 0.30 [0.28, 0.32] | – | – | – | – | 34 [33, 34] | 0.07 | – | 4453 | 8839 / – / 1 | alias_ambiguous | 2026 | True |
| TIC124604724.01_pg | T | 366.4 [366.2, 366.6] | 0.91 [0.90, 0.93] | – | – | – | – | 120 [117, 122] | 0.67 | – | 3502 | 14163 / 2 / – | e_grid_edge;alias_ambiguous | 2286 | True |
| TIC279481568.01_pg | T | 1338.7 [1329.1, 1345.9] | 0.84 [0.79, 0.87] | – | – | – | – | 110 [108, 111] | 0.17 | – | 3472 | 10574 / 6 / 2 |  | 2010 | True |
| TIC52368472.01_pg | T | 339.7 [339.6, 339.9] | 0.95 [0.93, 0.95] | – | – | – | – | 5405 [5365, 5443] | 1000.00 | – | 3402 | 48607 / 1 / 2 | alias_ambiguous | 946 | True |
| TIC141606986.01_pg | T | 614.5 [614.0, 615.1] | 0.82 [0.79, 0.84] | – | – | – | – | 19 [19, 19] | 0.07 | – | 2692 | 4787 / 2 / 2 | e_grid_edge;alias_ambiguous | 2080 | True |
| TIC441734144.01_pg | T | 1241.8 [1238.0, 1245.0] | 0.95 [0.94, 0.95] | – | – | – | – | 48 [48, 49] | 0.14 | – | 2603 | 4718 / 4 / 1 | e_grid_edge;alias_ambiguous | 1934 | True |
| TIC434106760.01_pg | T | 1818.7 [1766.2, 1885.1] | 0.42 [0.35, 0.50] | – | – | – | – | 279 [264, 301] | 0.30 | – | 2348 | 96874 / 7 / 10 | alias_ambiguous | 1076 | True |
| TIC256298934.01_pg | T | 1195.3 [1190.2, 1200.4] | 0.66 [0.64, 0.68] | – | – | – | – | 49 [48, 50] | 0.10 | – | 2344 | 5817 / 1 / 4 |  | 1918 | True |
| TIC404854539.01_pg | T | 1792.5 [1746.9, 1941.4] | 0.43 [0.39, 0.46] | – | – | – | – | 141 [135, 157] | 0.18 | – | 2336 | 5067 / – / 0 |  | 594 | False |
| TIC388179896.01_pg | T | 310.5 [310.4, 310.7] | 0.77 [0.75, 0.79] | – | – | – | – | 53 [52, 54] | 0.29 | – | 2194 | 4944 / 2 / 3 | e_grid_edge;alias_ambiguous | 2121 | True |
| TIC367681735.01_pg | T | 492.2 [489.9, 494.3] | 0.25 [0.23, 0.27] | – | – | – | – | 344 [340, 348] | 0.93 | – | 2096 | 6183 / 1 / 2 | alias_ambiguous | 2252 | True |
| TIC179244391.01_pg | T | 303.1 [302.9, 303.4] | 0.74 [0.69, 0.80] | – | – | – | – | 15 [15, 16] | 0.07 | – | 2091 | 3383 / 5 / 2 | alias_ambiguous | 2096 | True |
| TIC389728831.01_pg | T | 309.4 [309.1, 309.8] | 0.42 [0.40, 0.45] | – | – | – | – | 82 [82, 83] | 0.26 | – | 2086 | 39378 / 2 / 20 | alias_ambiguous | 2285 | True |
| TIC167338355.01_pg | T | 1359.4 [1348.2, 1373.0] | 0.93 [0.91, 0.95] | – | – | – | – | 51 [49, 53] | 0.13 | – | 2038 | 3088 / – / 4 | e_grid_edge;alias_ambiguous | 1740 | True |
| TIC140757590.01_pg | T | 588.8 [587.4, 590.0] | 0.14 [0.11, 0.17] | – | – | – | – | 21 [21, 22] | 0.05 | – | 1988 | 2696 / 2 / 0 | alias_ambiguous | 2119 | True |
| TIC356896561.01_pg | T | 475.9 [475.1, 476.6] | 0.30 [0.28, 0.33] | – | – | – | – | 51 [51, 52] | 0.15 | – | 1905 | 8150 / – / 1 |  | 2137 | True |
| TIC441764197.01_pg | T | 354.0 [353.4, 354.6] | 0.90 [0.87, 0.93] | – | – | – | – | 18 [17, 18] | 0.07 | – | 1869 | 3429 / 10 / – | alias_ambiguous | 2146 | True |
| TIC198388252.01_pg | T | 575.7 [574.6, 576.5] | 0.89 [0.85, 0.93] | – | – | – | – | 74 [73, 76] | 0.43 | – | 1839 | 3220 / 3 / 1 | e_grid_edge | 1635 | True |
| TIC224605072.01_pg | T | 1157.8 [1148.4, 1167.4] | 0.45 [0.42, 0.49] | – | – | – | – | 110 [108, 112] | 0.21 | – | 1642 | 3588 / 3 / 3 |  | 2176 | True |
| TIC303833577.01_pg | T | 751.2 [745.9, 755.7] | 0.57 [0.52, 0.63] | – | – | – | – | 89 [88, 90] | 0.18 | – | 1637 | 6176 / 1 / 3 | alias_ambiguous | 2087 | True |
| TIC16617827.01_pg | T | 314.6 [314.4, 314.9] | 0.94 [0.93, 0.95] | – | – | – | – | 57 [57, 58] | 0.35 | – | 1629 | 29558 / 9 / 5 | e_grid_edge;alias_ambiguous | 1641 | True |
| TIC382266319.01_pg | T | 2562.5 [2506.8, 2599.1] | 0.36 [0.33, 0.40] | – | – | – | – | 118 [113, 123] | 0.11 | – | 1614 | 2490 / 2 / 2 | beyond_gaia_baseline;alias_ambiguous | 1721 | True |
| TIC436660156.01_pg | T | 2787.0 [2249.1, 2940.7] | 0.92 [0.84, 0.94] | – | – | – | – | 237 [166, 293] | 0.51 | – | 1551 | 4238 / 2 / 2 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 513 | False |
| TIC374828411.01_pg | T | 355.8 [352.7, 359.0] | 0.93 [0.89, 0.94] | – | – | – | – | 5573 [5364, 5652] | 1000.00 | – | 1519 | 2619930 / 3 / 9 | alias_ambiguous | 709 | True |
| TIC280033934.01_pg | T | 587.5 [586.6, 588.6] | 0.81 [0.74, 0.87] | – | – | – | – | 65 [61, 68] | 0.20 | – | 1512 | 2052 / 0 / 1 | gaia_acceleration;alias_ambiguous | 2233 | True |
| TIC159510983.01_pg | T | 348.9 [347.3, 350.4] | 0.49 [0.45, 0.54] | – | – | – | – | 35 [34, 36] | 0.11 | – | 1495 | 2919 / 2 / 6 | alias_ambiguous | 2235 | True |
| TIC237915523.01_pg | T | 1786.5 [1779.0, 1801.1] | 0.95 [0.94, 0.95] | – | – | – | – | 57 [55, 59] | 0.05 | – | 1491 | 3622 / 1 / 5 | beyond_gaia_baseline | 566 | False |
| TIC198313291.01_pg | T | 573.5 [571.8, 575.0] | 0.67 [0.65, 0.69] | – | – | – | – | 67 [65, 69] | 0.16 | – | 1445 | 3850 / 1 / 1 | gaia_acceleration;alias_ambiguous | 1958 | True |
| TIC219244444.01_pg | T | 1597.8 [1498.4, 1675.5] | 0.87 [0.59, 0.93] | – | – | – | – | 14 [12, 16] | 0.02 | – | 1401 | 3032 / 7 / – | e_grid_edge;gaia_acceleration;alias_ambiguous | 775 | True |
| TIC269697721.01_pg | T | 6.9 [6.9, 6.9] | 0.06 [0.02, 0.12] | – | – | – | – | 402 [392, 413] | 1000.00 | – | 1366 | 1688 / 1 / 6 |  | 1887 | True |
| TIC165458777.01_pg | T | 601.6 [601.0, 602.2] | 0.57 [0.56, 0.59] | – | – | – | – | 368 [357, 378] | 0.99 | – | 1354 | 6340 / 2 / 1 | alias_ambiguous | 2193 | True |
| TIC289969374.01_pg | T | 1012.7 [1005.7, 1019.7] | 0.60 [0.57, 0.64] | – | – | – | – | 77 [75, 79] | 0.11 | – | 1302 | 4685 / 1 / 5 | alias_ambiguous | 1971 | True |
| TIC140661916.01_pg | T | 1925.0 [1894.6, 1968.5] | 0.95 [0.94, 0.95] | – | – | – | – | 108 [104, 111] | 0.19 | – | 1256 | 1641 / 2 / 24 | e_grid_edge;alias_ambiguous | 561 | False |
| TIC158565141.01_pg | T | 636.3 [630.1, 640.7] | 0.11 [0.07, 0.20] | – | – | – | – | 155 [148, 163] | 0.32 | – | 1234 | 5156 / 7 / 3 | alias_ambiguous | 1049 | True |
| TIC299156852.01_pg | T | 1269.8 [1204.4, 1370.3] | 0.53 [0.50, 0.56] | – | – | – | – | 153 [143, 171] | 0.32 | – | 1229 | 16052 / 4 / 2 | alias_ambiguous | 412 | False |
| TIC329246824.01_pg | T | 2848.6 [2676.0, 2913.1] | 0.15 [0.11, 0.19] | – | – | – | – | 181 [163, 201] | 0.17 | – | 1218 | 1610 / 4 / 5 | beyond_gaia_baseline;alias_ambiguous | 1679 | True |
| TIC167890109.01_pg | T | 526.5 [524.4, 528.8] | 0.16 [0.10, 0.20] | – | – | – | – | 18 [18, 19] | 0.05 | – | 1174 | 1745 / 5 / 1 | alias_ambiguous | 2090 | True |
| TIC389916225.01_pg | T | 1426.3 [1420.8, 1432.5] | 0.81 [0.79, 0.84] | – | – | – | – | 20 [20, 21] | 0.05 | – | 1151 | 1523 / 8 / 0 | alias_ambiguous | 2107 | True |
| TIC425864141.01_pg | T | 582.6 [580.6, 584.8] | 0.72 [0.68, 0.75] | – | – | – | – | 204 [192, 219] | 0.41 | – | 1144 | 2109 / 4 / – | alias_ambiguous | 2130 | True |
| TIC137687487.01_pg | T | 506.3 [500.2, 511.0] | 0.60 [0.49, 0.68] | – | – | – | – | 61 [60, 63] | 0.20 | – | 1106 | 9168 / 7 / 0 | alias_ambiguous | 1627 | True |
| TIC277104322.01_pg | T | 1666.0 [1632.7, 1700.7] | 0.41 [0.35, 0.44] | – | – | – | – | 305 [292, 322] | 0.37 | – | 1094 | 1344 / 4 / 1 |  | 1637 | True |
| TIC193538686.01_pg | T | 159.0 [158.8, 159.2] | 0.42 [0.40, 0.45] | – | – | – | – | 330 [325, 335] | 3.72 | – | 1069 | 4557 / 3 / 2 | alias_ambiguous | 2119 | True |
| TIC294396726.01_pg | T | 1534.5 [1493.1, 1735.2] | 0.20 [0.08, 0.41] | – | – | – | – | 60 [58, 64] | 0.08 | – | 1067 | 1794 / 20 / 3 |  | 614 | False |
| TIC158389967.01_pg | T | 391.6 [389.4, 394.3] | 0.06 [0.02, 0.12] | – | – | – | – | 58 [56, 59] | 0.17 | – | 995 | 2633 / 14 / 3 | gaia_acceleration;alias_ambiguous | 1600 | True |
| TIC394006752.01_pg | T | 571.7 [571.3, 572.3] | 0.77 [0.74, 0.80] | – | – | – | – | 192 [184, 201] | 0.63 | – | 988 | 2033 / 2 / 2 | e_grid_edge;alias_ambiguous | 1990 | True |
| TIC390021728.01_pg | T | 156.2 [156.2, 156.4] | 0.86 [0.82, 0.90] | – | – | – | – | 43 [41, 44] | 0.50 | – | 979 | 1309 / 5 / 2 | e_grid_edge | 2132 | True |
| TIC243352809.01_pg | T | 2598.6 [2361.3, 2691.9] | 0.15 [0.10, 0.26] | – | – | – | – | 125 [102, 148] | 0.14 | – | 979 | 1767 / 2 / 1 | beyond_gaia_baseline | 585 | False |
| TIC281498280.01_pg | T | 359.3 [358.8, 360.0] | 0.83 [0.80, 0.85] | – | – | – | – | 97 [94, 100] | 0.35 | – | 947 | 2445 / 4 / 4 | e_grid_edge;alias_ambiguous | 2159 | True |
| TIC229676244.01_pg | T | 1.0 [1.0, 1.0] | 0.06 [0.02, 0.12] | – | – | – | – | 348 [333, 360] | 1000.00 | – | 925 | 1166 / 1 / 0 |  | 1093 | True |
| TIC73455146.01_pg | T | 180.6 [180.4, 180.8] | 0.28 [0.24, 0.32] | – | – | – | – | 142 [138, 146] | 1.07 | – | 923 | 3530 / 4 / 3 | alias_ambiguous | 1957 | True |
| TIC224607716.01_pg | T | 7.4 [7.4, 7.4] | 0.06 [0.02, 0.11] | – | – | – | – | 106 [103, 109] | 31.13 | – | 922 | 1172 / 9 / 11 |  | 1809 | True |
| TIC233904049.01_pg | T | 1128.2 [1125.9, 1134.9] | 0.94 [0.93, 0.95] | – | – | – | – | 18 [18, 20] | 0.05 | – | 918 | 1688 / 13 / 4 |  | 787 | True |
| TIC159854359.01_pg | T | 706.3 [705.7, 707.1] | 0.94 [0.93, 0.95] | – | – | – | – | 72 [71, 73] | 0.14 | – | 897 | 2877 / 2 / 1 | alias_ambiguous | 2032 | True |
| TIC323442776.01_pg | T | 570.0 [568.7, 571.2] | 0.14 [0.11, 0.18] | – | – | – | – | 346 [331, 360] | 1.10 | – | 886 | 31936 / – / 2 | alias_ambiguous | 2024 | True |
| TIC419994778.01_pg | T | 360.3 [351.9, 370.5] | 0.92 [0.86, 0.94] | – | – | – | – | 2663 [2366, 2875] | 1000.00 | – | 877 | 27586 / 5 / 7 | e_grid_edge;alias_ambiguous | 397 | False |
| TIC164782264.01_pg | T | 1111.1 [1090.3, 1137.1] | 0.93 [0.90, 0.95] | – | – | – | – | 38 [36, 39] | 0.18 | – | 858 | 2312 / 2 / 8 | e_grid_edge;alias_ambiguous | 449 | False |
| TIC161262226.01_pg | T | 239.8 [239.7, 239.9] | 0.62 [0.60, 0.65] | – | – | – | – | 129 [125, 133] | 0.89 | – | 847 | 4223 / – / 1 | alias_ambiguous | 2041 | True |
| TIC263078276.01_pg | T | 221.7 [219.8, 223.9] | 0.89 [0.75, 0.94] | – | – | – | – | 37 [35, 39] | 0.34 | – | 841 | 2333 / 3 / 5 | alias_ambiguous | 659 | True |
| TIC124205037.01_pg | T | 244.7 [244.4, 245.0] | 0.90 [0.86, 0.93] | – | – | – | – | 144 [139, 152] | 1.38 | – | 838 | 4649 / 4 / 5 | e_grid_edge;alias_ambiguous | 1759 | True |
| TIC175458611.01_pg | T | 721.5 [714.7, 728.1] | 0.90 [0.32, 0.94] | – | – | – | – | 256 [215, 275] | 1.60 | – | 837 | 7261 / 8 / 3 | alias_ambiguous | 664 | True |
| TIC240706234.01_pg | T | 203.3 [203.0, 203.5] | 0.44 [0.41, 0.46] | – | – | – | – | 31 [29, 33] | 0.12 | – | 837 | 3149 / 3 / 1 | alias_ambiguous | 940 | True |
| TIC142587827.01_pg | T | 1086.9 [1011.3, 1212.3] | 0.30 [0.11, 0.55] | – | – | – | – | 15 [13, 17] | 0.03 | – | 815 | 1689 / 4 / – | alias_ambiguous | 1017 | True |
| TIC272841995.01_pg | T | 1544.6 [1408.7, 1702.0] | 0.58 [0.50, 0.89] | – | – | – | – | 60 [54, 87] | 0.09 | – | 809 | 1966 / – / 3 | alias_ambiguous | 809 | True |
| TIC393978805.01_pg | T | 122.0 [122.0, 122.1] | 0.27 [0.21, 0.32] | – | – | – | – | 142 [138, 145] | 1.31 | – | 788 | 3043 / – / 0 | alias_ambiguous | 2397 | True |
| TIC308451526.01_pg | T | 2847.6 [2703.6, 2944.9] | 0.94 [0.93, 0.95] | – | – | – | – | 64 [61, 68] | 0.06 | – | 754 | 1005 / 6 / 5 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 829 | True |
| TIC318185328.01_pg | T | 963.1 [954.1, 970.0] | 0.82 [0.77, 0.87] | – | – | – | – | 64 [61, 67] | 0.16 | – | 742 | 2372 / – / 0 | e_grid_edge;alias_ambiguous | 1905 | True |
| TIC417118871.01_pg | T | 1204.6 [1191.2, 1225.3] | 0.45 [0.21, 0.60] | – | – | – | – | 456 [398, 502] | 0.77 | – | 718 | 3230 / 5 / 1 | alias_ambiguous | 1185 | True |
| TIC452406965.01_pg | T | 414.5 [408.4, 420.6] | 0.52 [0.45, 0.57] | – | – | – | – | 40 [39, 42] | 0.10 | – | 713 | 1461 / 5 / – | alias_ambiguous | 1448 | True |
| TIC401626459.01_pg | T | 487.7 [485.7, 489.2] | 0.92 [0.87, 0.95] | – | – | – | – | 8623 [7997, 9425] | 1000.00 | 531.4 [268.8, 868.8] | 702 | 17603 / 4 / 36 | alias_ambiguous | 494 | False |
| TIC166660531.01_pg | T | 96.5 [96.4, 96.5] | 0.20 [0.14, 0.25] | – | – | – | – | 38 [37, 39] | 0.29 | – | 692 | 4708 / 1 / 0 | alias_ambiguous | 2113 | True |
| TIC453152562.01_gaia | G | 1914.5 [1872.5, 1958.1] | 0.50 [0.48, 0.51] | 3.96 [3.90, 4.03] | 134 [133, 135] | 140 [138, 141] | 0.09 [0.08, 0.09] | – | – | – | 678 | – / 18255 / – | nan | 2173 | True |
| TIC388129029.01_pg | T | 595.4 [592.2, 599.0] | 0.94 [0.93, 0.95] | – | – | – | – | 106 [101, 112] | 0.50 | – | 675 | 813 / 5 / 1 | e_grid_edge;alias_ambiguous | 1221 | True |
| TIC243319567.01_pg | T | 1164.6 [1161.0, 1168.6] | 0.95 [0.94, 0.95] | – | – | – | – | 22 [21, 22] | 0.04 | – | 671 | 1052 / 4 / 8 | e_grid_edge;gaia_acceleration | 1749 | True |
| TIC77209028.01_pg | T | 202.9 [202.6, 203.3] | 0.91 [0.82, 0.94] | – | – | – | – | 3545 [3170, 3820] | 1000.00 | – | 669 | 6363 / – / 1 | alias_ambiguous | 723 | True |
| TIC468343249.01_pg | T | 565.4 [564.1, 567.2] | 0.94 [0.92, 0.95] | – | – | – | – | 62 [59, 64] | 0.17 | – | 667 | 1186 / – / 6 | e_grid_edge;alias_ambiguous | 1439 | True |
| TIC294273900.01_pg | T | 579.8 [575.1, 585.8] | 0.90 [0.82, 0.94] | – | – | – | – | 40 [39, 43] | 0.20 | – | 647 | 790 / 5 / 1 | e_grid_edge | 1213 | True |
| TIC219780464.01_pg | T | 1477.5 [1246.9, 1600.2] | 0.52 [0.43, 0.71] | – | – | – | – | 439 [366, 558] | 0.64 | – | 644 | 1147 / – / 4 |  | 333 | False |
| TIC27112021.01_pg | B | 3889.5 [3873.0, 3897.4] | 0.95 [0.94, 0.95] | – | – | – | – | 92310790 [90904587, 93728115] | 1000.00 | 53.7 [41.2, 77.7] | 631 | 6106 / – / 31 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 1419 | True |
| TIC202490797.01_gaia | G | 3612.2 [3174.8, 4011.1] | 0.67 [0.64, 0.70] | 7.04 [6.31, 7.68] | 73 [72, 73] | 141 [140, 141] | 0.97 [0.94, 1.00] | 2936 [1881, 4084] | 5.44 | – | 631 | 1245 / 15887 / 8 | alias_ambiguous | 820 | True |
| TIC468293391.01_pg | T | 74.7 [74.7, 74.7] | 0.84 [0.70, 0.92] | – | – | – | – | 20 [18, 21] | 0.19 | – | 617 | 1105 / 5 / 4 | alias_ambiguous | 1764 | True |
| TIC193770329.01_pg | T | 340.6 [339.2, 342.3] | 0.92 [0.82, 0.94] | – | – | – | – | 256 [227, 284] | 1.58 | – | 617 | 961 / 2 / 2 | e_grid_edge;alias_ambiguous | 533 | False |
| TIC261105201.01_pg | T | 3117.0 [2877.4, 3218.0] | 0.08 [0.03, 0.15] | – | – | – | – | 231 [203, 258] | 0.20 | – | 616 | 1050 / 2 / 1 | beyond_gaia_baseline;alias_ambiguous | 1562 | True |
| TIC207085748.01_pg | T | 359.9 [359.4, 360.6] | 0.89 [0.76, 0.94] | – | – | – | – | 614 [516, 723] | 4.17 | – | 602 | 1477 / 21 / 17 | alias_ambiguous | 614 | False |
| TIC167694820.01_pg | T | 204.4 [204.3, 204.6] | 0.89 [0.81, 0.94] | – | – | – | – | 26 [25, 27] | 0.20 | – | 602 | 900 / 7 / 7 | alias_ambiguous | 1139 | True |
| TIC67686556.01_pg | T | 124.4 [122.5, 126.3] | 0.93 [0.88, 0.94] | – | – | – | – | 500 [467, 703] | 50.76 | – | 600 | 12415 / 2 / 3 | e_grid_edge;alias_ambiguous | 385 | False |
| TIC419635446.01_pg | T | 137.9 [137.8, 138.0] | 0.94 [0.93, 0.95] | – | – | – | – | 111 [108, 114] | 3.43 | – | 597 | 1358 / 4 / 6 | e_grid_edge;alias_ambiguous | 1271 | True |
| TIC376915487.01_gaia | G | 2539.6 [2503.4, 2583.4] | 0.29 [0.29, 0.30] | 8.24 [8.11, 8.38] | 165 [163, 166] | 98 [93, 103] | 0.35 [0.35, 0.36] | – | – | – | 595 | 0 / 608335 / 3 | beyond_gaia_baseline | 1936 | True |
| TIC376915487.01_pg | B | 2541.7 [2499.6, 2576.8] | 0.29 [0.28, 0.30] | 8.25 [8.10, 8.38] | 165 [163, 166] | 98 [94, 104] | 0.35 [0.35, 0.36] | – | – | – | 595 | 0 / 608337 / 3 | beyond_gaia_baseline | 1995 | True |
| TIC291145873.01_gaia | G | 2716.3 [2510.6, 2875.6] | 0.40 [0.39, 0.41] | 8.09 [7.40, 8.80] | 41 [38, 45] | 122 [119, 124] | 0.97 [0.93, 1.03] | 533 [265, 912] | 0.83 | 4.2 [3.7, 4.8] | 584 | 50 / 86841 / 55 | e_grid_edge;alias_ambiguous | 869 | True |
| TIC421110675.01_pg | T | 163.2 [163.1, 163.3] | 0.95 [0.95, 0.95] | – | – | – | – | 60 [58, 62] | 1.24 | 995.1 [705.4, 1236.7] | 582 | 1636 / 5 / 44 | e_grid_edge;alias_ambiguous | 891 | True |
| TIC420448703.01_pg | B | 1528.6 [1525.9, 1531.3] | 0.53 [0.52, 0.53] | 2.63 [2.61, 2.65] | 135 [135, 136] | 10 [9, 11] | 0.09 [0.09, 0.09] | – | – | – | 577 | – / 46163 / 1 |  | 2043 | True |
| TIC114500611.01_gaia | G | 3361.8 [3351.3, 3367.0] | 0.95 [0.94, 0.95] | 4.28 [3.86, 4.73] | 107 [101, 116] | 164 [158, 169] | 1.31 [1.14, 1.53] | 66805330 [65534615, 68025144] | 1000.00 | – | 573 | 5167 / 238 / 1 | alias_ambiguous | 1154 | True |
| TIC312160410.01_pg | T | 156.9 [156.3, 157.6] | 0.24 [0.16, 0.35] | – | – | – | – | 88 [84, 93] | 0.39 | – | 570 | 1211 / 11 / 1 | alias_ambiguous | 1986 | True |
| TIC387463207.01_pg | T | 61.9 [61.9, 62.0] | 0.80 [0.74, 0.89] | – | – | – | – | 34 [32, 35] | 0.44 | – | 566 | 1675 / 1 / 7 | e_grid_edge;alias_ambiguous | 1529 | True |
| TIC158218818.01_pg | T | 918.4 [897.9, 938.3] | 0.94 [0.93, 0.95] | – | – | – | – | 38 [37, 39] | 0.08 | – | 558 | 1097 / 1 / 2 | e_grid_edge;alias_ambiguous | 479 | False |
| TIC39011225.01_pg | B | 2320.7 [2296.8, 2347.5] | 0.39 [0.38, 0.40] | 11.82 [11.72, 11.92] | 68 [67, 68] | 47 [46, 47] | 1.89 [1.87, 1.90] | – | – | – | 553 | 2 / 346930 / 20 | beyond_gaia_baseline | 2338 | True |
| TIC39011225.01_gaia | G | 2322.7 [2297.2, 2347.2] | 0.39 [0.38, 0.40] | 11.83 [11.72, 11.92] | 68 [67, 68] | 46 [46, 47] | 1.89 [1.87, 1.90] | – | – | – | 553 | 2 / 346932 / 20 | beyond_gaia_baseline | 2105 | True |
| TIC231809798.01_pg | T | 1428.8 [1405.8, 1455.4] | 0.90 [0.80, 0.94] | – | – | – | – | 27 [25, 29] | 0.02 | – | 550 | 906 / 3 / 1 | e_grid_edge;alias_ambiguous | 1011 | True |
| TIC138543573.01_pg | T | 845.9 [836.3, 855.7] | 0.92 [0.87, 0.95] | – | – | – | – | 779 [684, 866] | 6.45 | – | 548 | 2375 / 6 / 1 | alias_ambiguous | 1373 | True |
| TIC310169616.01_pg | T | 138.7 [138.6, 138.9] | 0.22 [0.17, 0.27] | – | – | – | – | 39 [38, 40] | 0.25 | – | 542 | 2033 / 1 / 4 | alias_ambiguous | 1944 | True |
| TIC357719182.01_gaia | G | 4980.8 [4453.4, 5284.8] | 0.27 [0.22, 0.29] | 10.27 [8.90, 11.07] | 140 [139, 142] | 148 [146, 150] | 0.83 [0.78, 0.87] | – | – | – | 542 | 0 / 157598 / 1 | gaia_scan_alias;alias_ambiguous | 1003 | True |
| TIC160492551.01_pg | T | 162.2 [162.0, 162.4] | 0.92 [0.88, 0.94] | – | – | – | – | 231 [222, 241] | 6.42 | – | 540 | 904 / 3 / 5 | e_grid_edge;alias_ambiguous | 1572 | True |
| TIC274676647.01_pg | T | 62.2 [62.2, 62.2] | 0.94 [0.91, 0.95] | – | – | – | – | 17 [17, 18] | 0.33 | – | 533 | 1306 / 1 / 4 | alias_ambiguous | 1702 | True |
| TIC453784977.01_pg | T | 242.0 [241.4, 242.6] | 0.43 [0.36, 0.51] | – | – | – | – | 169 [150, 188] | 1.00 | – | 532 | 2214 / 9 / 0 | alias_ambiguous | 2116 | True |
| TIC230478637.01_pg | T | 574.1 [572.3, 576.4] | 0.88 [0.84, 0.92] | – | – | – | – | 39 [38, 40] | 0.23 | – | 531 | 3625 / 2 / 1 | e_grid_edge;alias_ambiguous | 1755 | True |
| TIC193553960.01_pg | T | 71.3 [71.2, 71.4] | 0.45 [0.40, 0.50] | – | – | – | – | 30 [29, 30] | 0.33 | – | 518 | 2004 / 0 / 5 | gaia_acceleration;alias_ambiguous | 2055 | True |
| TIC387513384.01_pg | T | 391.7 [389.4, 394.3] | 0.32 [0.24, 0.40] | – | – | – | – | 121 [108, 136] | 0.38 | – | 516 | 1166 / 4 / 2 | alias_ambiguous | 1817 | True |
| TIC43398254.01_pg | T | 67.3 [67.3, 67.3] | 0.59 [0.56, 0.62] | – | – | – | – | 50 [48, 53] | 0.68 | – | 513 | 3070 / 9 / 2 | alias_ambiguous | 2101 | True |
| TIC302457456.01_gaia | G | 9050.3 [8832.2, 9136.8] | 0.94 [0.93, 0.95] | 1664.31 [1136.18, 2270.63] | 92 [92, 93] | 45 [37, 55] | 1000.00 [1000.00, 1000.00] | 186483541 [181609052, 189168022] | 1000.00 | – | 509 | 5847846 / 659 / 2 | beyond_gaia_baseline | 364 | False |
| TIC359677968.01_pg | T | 1271.3 [1261.6, 1284.6] | 0.92 [0.75, 0.94] | – | – | – | – | 46 [41, 48] | 0.07 | – | 504 | 734 / 1 / 3 |  | 1154 | True |
| TIC219865181.01_pg | B | 1411.4 [1407.5, 1415.1] | 0.70 [0.69, 0.70] | 2.55 [2.53, 2.57] | 149 [149, 150] | 73 [71, 75] | 0.34 [0.34, 0.34] | – | – | – | 500 | – / 163282 / 9 | alias_ambiguous | 2435 | True |
| TIC198037741.01_gaia | G | 562.9 [561.1, 565.0] | 0.62 [0.49, 0.73] | 2.87 [2.45, 3.58] | 59 [53, 63] | 8 [5, 11] | 1.14 [0.93, 1.51] | 95 [89, 100] | 0.30 | – | 494 | 674 / 1764 / 21 | alias_ambiguous | 2020 | True |
| TIC157175641.01_pg | T | 268.7 [268.4, 269.0] | 0.93 [0.90, 0.94] | – | – | – | – | 79 [76, 82] | 0.50 | – | 492 | 1107 / 2 / 5 | alias_ambiguous | 1501 | True |
| TIC271799672.01_pg | T | 1102.8 [1097.3, 1109.8] | 0.95 [0.94, 0.95] | – | – | – | – | 53 [51, 57] | 0.17 | – | 489 | 606 / 2 / 15 | e_grid_edge;alias_ambiguous | 1187 | True |
| TIC355635441.01_pg | T | 251.0 [250.7, 251.3] | 0.91 [0.88, 0.94] | – | – | – | – | 126 [121, 131] | 0.66 | – | 482 | 1009 / – / 9 | e_grid_edge;alias_ambiguous | 1635 | True |
| TIC418532689.01_pg | T | 784.8 [779.6, 791.9] | 0.89 [0.82, 0.93] | – | – | – | – | 209 [173, 315] | 0.49 | – | 454 | 686 / 16 / – | e_grid_edge;alias_ambiguous | 1495 | True |
| TIC243352373.01_pg | T | 367.4 [366.5, 368.4] | 0.94 [0.92, 0.95] | – | – | – | – | 40 [38, 42] | 0.23 | – | 452 | 633 / 11 / 3 | e_grid_edge;alias_ambiguous | 1443 | True |
| TIC32551761.01_pg | B | 996.3 [995.0, 997.9] | 0.15 [0.15, 0.16] | 3.24 [3.23, 3.25] | 49 [48, 50] | 143 [143, 144] | 0.66 [0.65, 0.66] | – | – | – | 447 | – / 102944 / 3 |  | 2131 | True |
| TIC232634196.01_pg | T | 571.9 [566.8, 576.8] | 0.36 [0.29, 0.44] | – | – | – | – | 131 [125, 138] | 0.39 | – | 447 | 641 / 3 / 1 |  | 2108 | True |
| TIC18534775.01_pg | T | 194.9 [193.2, 196.5] | 0.24 [0.15, 0.40] | – | – | – | – | 47 [40, 52] | 0.22 | – | 438 | 978 / – / 5 | alias_ambiguous | 560 | False |
| TIC178857934.01_pg | B | 940.9 [939.8, 941.9] | 0.84 [0.80, 0.90] | 2.49 [2.38, 2.71] | 96 [96, 97] | 44 [43, 45] | 0.58 [0.55, 0.63] | – | – | – | 438 | 3 / 42118 / 0 |  | 1659 | True |
| TIC193728983.01_pg | T | 93.6 [93.5, 93.7] | 0.68 [0.64, 0.73] | – | – | – | – | 17 [16, 18] | 0.19 | – | 434 | 948 / 10 / 1 | alias_ambiguous | 2068 | True |
| TIC468162834.01_pg | B | 1457.4 [1455.4, 1459.4] | 0.46 [0.45, 0.47] | 8.78 [8.74, 8.81] | 108 [108, 108] | 55 [54, 55] | 0.13 [0.13, 0.13] | – | – | – | 431 | 3 / 118693 / – |  | 2248 | True |
| TIC293081694.01_pg | T | 352.8 [351.1, 353.9] | 0.93 [0.90, 0.94] | – | – | – | – | 10516 [9615, 11482] | 1000.00 | – | 430 | 1570 / 10 / 4 | alias_ambiguous | 1704 | True |
| TIC30382918.01_pg | T | 636.9 [634.0, 639.6] | 0.93 [0.86, 0.94] | – | – | – | – | 445 [363, 548] | 1.48 | – | 421 | 854 / 22 / 2 | e_grid_edge;alias_ambiguous | 591 | False |
| TIC420137341.01_pg | T | 403.3 [400.7, 406.2] | 0.89 [0.82, 0.94] | – | – | – | – | 88 [83, 93] | 0.48 | – | 415 | 491 / – / 1 | e_grid_edge | 1119 | True |
| TIC382512330.01_pg | T | 586.8 [578.5, 593.3] | 0.92 [0.86, 0.94] | – | – | – | – | 199 [186, 211] | 1.50 | – | 414 | 571 / 4 / 0 | e_grid_edge;gaia_acceleration | 715 | True |
| TIC159983399.01_pg | T | 112.9 [112.8, 112.9] | 0.63 [0.57, 0.70] | – | – | – | – | 59 [57, 62] | 0.48 | – | 413 | 1167 / 4 / 0 | alias_ambiguous | 2157 | True |
| TIC345170707.01_gaia | G | 1703.0 [1698.4, 1707.5] | 0.67 [0.65, 0.68] | 1.03 [1.02, 1.04] | 86 [85, 86] | 62 [62, 63] | 0.23 [0.22, 0.23] | – | – | – | 407 | 2 / 37028 / 5 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 2157 | True |
| TIC395459736.01_pg | B | 518.8 [518.1, 519.4] | 0.86 [0.82, 0.92] | 2.51 [2.33, 2.99] | 119 [117, 120] | 1 [175, 4] | 0.10 [0.09, 0.12] | – | – | – | 406 | – / 8611 / 0 | e_grid_edge | 1730 | True |
| TIC126763885.01_gaia | G | 5000.0 [4539.4, 5208.8] | 0.45 [0.38, 0.51] | 4.26 [3.52, 4.82] | 72 [70, 74] | 154 [152, 156] | 0.70 [0.58, 0.83] | 1065 [955, 1183] | 0.76 | – | 401 | 281 / 15314 / 25 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 1695 | True |
| TIC268299560.01_gaia | G | 8037.7 [6956.7, 8713.1] | 0.54 [0.49, 0.56] | 2.79 [2.47, 3.02] | 42 [39, 45] | 128 [124, 132] | 0.81 [0.78, 0.85] | – | – | – | 401 | 1 / 19879 / 3 | beyond_gaia_baseline;alias_ambiguous | 1536 | True |
| TIC354535363.01_pg | B | 381.4 [381.1, 381.7] | 0.34 [0.33, 0.36] | 1.98 [1.96, 2.00] | 136 [135, 137] | 123 [121, 124] | 0.73 [0.72, 0.74] | – | – | – | 397 | 4 / 32703 / 15 | alias_ambiguous | 1968 | True |
| TIC349762699.01_pg | B | 990.3 [989.0, 991.7] | 0.07 [0.06, 0.08] | 1.44 [1.43, 1.45] | 63 [63, 63] | 179 [179, 179] | 0.82 [0.82, 0.83] | – | – | – | 397 | 1 / 52463 / 3 |  | 2155 | True |
| TIC288391801.01_pg | T | 421.1 [420.1, 421.7] | 0.94 [0.93, 0.95] | – | – | – | – | 21 [20, 22] | 0.09 | – | 385 | 529 / 2 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1498 | True |
| TIC268299560.01_pg | B | 3381.2 [3169.1, 3476.4] | 0.22 [0.18, 0.24] | 1.33 [1.26, 1.38] | 50 [47, 51] | 137 [135, 139] | 0.67 [0.66, 0.69] | – | – | – | 382 | 1 / 19675 / 3 | beyond_gaia_baseline;alias_ambiguous | 1842 | True |
| TIC116484192.01_pg | T | 329.6 [326.7, 332.5] | 0.44 [0.41, 0.48] | – | – | – | – | 102 [93, 112] | 0.36 | – | 380 | 877 / 2 / 4 | alias_ambiguous | 559 | False |
| TIC219739347.01_pg | T | 795.9 [768.2, 838.3] | 0.66 [0.22, 0.93] | – | – | – | – | 36 [28, 50] | 0.05 | – | 378 | 541 / 2 / 1 |  | 772 | True |
| TIC436592342.01_pg | T | 1792.5 [1784.5, 1797.9] | 0.68 [0.64, 0.72] | – | – | – | – | 255 [250, 261] | 0.28 | – | 375 | 8514 / – / 9 | alias_ambiguous | 2064 | True |
| TIC188594653.01_pg | T | 110.5 [110.4, 110.6] | 0.81 [0.74, 0.91] | – | – | – | – | 74 [67, 83] | 0.79 | – | 375 | 1100 / 7 / 1 | gaia_acceleration;alias_ambiguous | 1815 | True |
| TIC44797681.01_pg | B | 853.7 [851.9, 855.4] | 0.18 [0.16, 0.20] | 1.07 [1.06, 1.08] | 110 [109, 111] | 31 [30, 31] | 0.68 [0.67, 0.69] | – | – | – | 375 | 3 / 17491 / 1 |  | 2248 | True |
| TIC367683204.01_pg | T | 1172.9 [1077.2, 1250.6] | 0.93 [0.86, 0.94] | – | – | – | – | 2096 [640, 5468] | 29.36 | – | 372 | 1612 / 4 / 3 | alias_ambiguous | 467 | False |
| TIC396486931.01_pg | T | 577.4 [574.5, 580.0] | 0.54 [0.49, 0.59] | – | – | – | – | 333 [313, 353] | 1.14 | 15.4 [13.9, 16.9] | 370 | 600 / – / 256 | alias_ambiguous | 1888 | True |
| TIC263968694.01_pg | T | 476.1 [475.0, 477.9] | 0.94 [0.93, 0.95] | – | – | – | – | 1453 [1398, 1521] | 242.52 | – | 368 | 779 / 0 / 0 | e_grid_edge;alias_ambiguous | 1657 | True |
| TIC284925600.01_pg | T | 7.5 [7.5, 7.5] | 0.04 [0.01, 0.10] | – | – | – | – | 219 [214, 225] | 204.91 | – | 368 | 1674 / 2 / 2 | alias_ambiguous | 1909 | True |
| TIC47309500.01_pg | T | 621.8 [620.3, 623.0] | 0.94 [0.92, 0.95] | – | – | – | – | 64 [61, 68] | 0.39 | – | 361 | 682 / 4 / 20 | e_grid_edge;alias_ambiguous | 1768 | True |
| TIC377390037.01_pg | B | 1718.8 [1697.0, 1737.0] | 0.86 [0.80, 0.90] | 3.68 [3.46, 3.87] | 115 [112, 120] | 8 [5, 9] | 0.33 [0.31, 0.35] | – | – | – | 360 | 3 / 27621 / 2 |  | 2134 | True |
| TIC353565609.01_pg | T | 162.5 [161.8, 162.8] | 0.54 [0.46, 0.91] | – | – | – | – | 41 [38, 49] | 0.28 | – | 360 | 645 / 4 / 1 | e_grid_edge;alias_ambiguous | 427 | False |
| TIC164552564.01_gaia | G | 18912.8 [15411.2, 21192.0] | 0.84 [0.82, 0.86] | 5.79 [5.04, 6.27] | 94 [93, 95] | 156 [156, 157] | 0.67 [0.66, 0.69] | – | – | – | 357 | 0 / 12807 / 1 | beyond_gaia_baseline | 1266 | True |
| TIC59038877.01_pg | T | 988.2 [964.3, 1013.9] | 0.93 [0.86, 0.94] | – | – | – | – | 188 [144, 213] | 0.36 | – | 356 | 695 / 0 / 3 | e_grid_edge;alias_ambiguous | 439 | False |
| TIC67707714.01_pg | T | 125.5 [125.3, 125.6] | 0.79 [0.73, 0.85] | – | – | – | – | 21 [21, 22] | 0.14 | – | 355 | 1294 / 18 / 7 | alias_ambiguous | 1231 | True |
| TIC57232909.01_gaia | G | 4424.4 [4186.9, 4565.6] | 0.57 [0.55, 0.58] | 3.58 [3.36, 3.79] | 29 [26, 32] | 47 [40, 53] | 0.16 [0.16, 0.17] | – | – | – | 353 | 8 / 19122 / 7 | e_grid_edge;alias_ambiguous | 1483 | True |
| TIC66080183.01_pg | T | 77.6 [77.6, 77.6] | 0.19 [0.12, 0.26] | – | – | – | – | 23 [22, 24] | 0.20 | – | 351 | 890 / 12 / 12 | alias_ambiguous | 2151 | True |
| TIC137975907.01_pg | T | 492.6 [489.3, 496.1] | 0.94 [0.91, 0.95] | – | – | – | – | 241 [231, 250] | 0.98 | – | 349 | 1019 / 2 / 5 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1473 | True |
| TIC415469752.01_pg | B | 1829.4 [1740.6, 1931.1] | 0.55 [0.52, 0.59] | 3.90 [3.75, 4.09] | 108 [107, 109] | 100 [99, 101] | 0.11 [0.11, 0.12] | – | – | – | 348 | – / 5647 / 2 |  | 2151 | True |
| TIC241578867.01_pg | T | 42.7 [42.6, 42.7] | 0.20 [0.14, 0.27] | – | – | – | – | 28 [27, 28] | 0.37 | – | 348 | 1113 / 3 / 17 | alias_ambiguous | 1829 | True |
| TIC142105466.01_pg | T | 3785.4 [3617.4, 3871.2] | 0.25 [0.16, 0.33] | – | – | – | – | 418 [349, 512] | 0.32 | – | 348 | 432 / 2 / 2 | beyond_gaia_baseline | 1724 | True |
| TIC157448336.01_pg | T | 908.2 [842.3, 984.9] | 0.90 [0.61, 0.94] | – | – | – | – | 144 [91, 281] | 0.22 | – | 347 | 531 / 9 / 10 | alias_ambiguous | 342 | False |
| TIC158979332.01_gaia | G | 2957.4 [2758.1, 3077.6] | 0.49 [0.48, 0.51] | 10.32 [9.12, 11.09] | 56 [54, 59] | 107 [104, 111] | 0.57 [0.52, 0.62] | – | – | – | 347 | 0 / 64276 / 0 | alias_ambiguous | 1689 | True |
| TIC428003183.01_gaia | G | 2993.3 [2710.4, 3273.5] | 0.76 [0.73, 0.79] | 2.32 [2.13, 2.50] | 66 [66, 67] | 120 [117, 121] | 0.67 [0.65, 0.70] | – | – | – | 344 | 21 / 9918 / 4 |  | 1855 | True |
| TIC139378835.01_gaia | G | 6024.0 [5526.5, 6749.9] | 0.82 [0.81, 0.83] | 14.35 [13.21, 15.76] | 46 [45, 48] | 93 [92, 94] | 1.52 [1.46, 1.57] | – | 0.94 | 9.1 [8.2, 10.0] | 343 | 3 / 136795 / 106 | e_grid_edge;alias_ambiguous | 560 | False |
| TIC155657581.01_pg | T | 730.2 [723.2, 738.3] | 0.91 [0.84, 0.94] | – | – | – | – | 5 [5, 6] | 0.01 | 4417.6 [1941.1, 7125.4] | 343 | 451 / 4 / 1649 | e_grid_edge;alias_ambiguous | 976 | True |
| TIC158673914.01_pg | T | 101.4 [101.4, 101.4] | 0.56 [0.49, 0.63] | – | – | – | – | 35 [33, 36] | 0.29 | – | 342 | 726 / 4 / 7 | alias_ambiguous | 2233 | True |
| TIC259671983.01_pg | B | 1434.9 [1415.0, 1461.0] | 0.85 [0.83, 0.88] | 1.50 [1.40, 1.63] | 125 [122, 127] | 101 [100, 103] | 1.39 [1.28, 1.52] | – | – | – | 342 | 15 / 12761 / 2 | e_grid_edge;alias_ambiguous | 1998 | True |
| TIC18269802.01_pg | T | 232.2 [231.6, 232.9] | 0.94 [0.92, 0.95] | – | – | – | – | 32 [30, 34] | 0.15 | – | 336 | 771 / 19 / 2 | alias_ambiguous | 1893 | True |
| TIC306763456.01_pg | B | 1253.0 [1245.2, 1260.9] | 0.18 [0.15, 0.22] | 0.66 [0.65, 0.67] | 54 [52, 55] | 64 [62, 66] | 1.68 [1.63, 1.72] | – | – | – | 336 | 15 / 8417 / 15 |  | 2161 | True |
| TIC284595199.01_pg | B | 254.9 [254.8, 255.0] | 0.61 [0.59, 0.63] | 1.19 [1.17, 1.21] | 81 [80, 81] | 151 [151, 152] | 0.38 [0.38, 0.39] | – | – | – | 334 | 2 / 13843 / 2 |  | 2081 | True |
| TIC229461186.01_pg | T | 1446.3 [1311.9, 1532.5] | 0.94 [0.93, 0.95] | – | – | – | – | 28 [27, 30] | 0.11 | – | 331 | 460 / 5 / 4 | e_grid_edge | 619 | False |
| TIC428003183.01_pg | B | 2323.5 [2256.2, 2358.7] | 0.67 [0.65, 0.70] | 1.88 [1.83, 1.94] | 67 [66, 67] | 114 [113, 115] | 0.65 [0.63, 0.67] | – | – | – | 330 | 20 / 9905 / 5 |  | 1763 | True |
| TIC278296621.01_gaia | G | 5381.0 [5053.4, 5580.6] | 0.39 [0.35, 0.44] | 12.24 [10.03, 15.39] | 59 [56, 63] | 12 [9, 15] | 1.76 [1.41, 2.39] | 675 [568, 776] | 0.56 | 7.3 [5.1, 11.0] | 329 | 87 / 21187 / 26 | gaia_scan_alias;alias_ambiguous | 1661 | True |
| TIC117515123.01_pg | T | 117.7 [117.6, 117.8] | 0.78 [0.73, 0.84] | – | – | – | – | 61 [57, 64] | 0.59 | – | 329 | 472 / – / 0 | e_grid_edge;alias_ambiguous | 2112 | True |
| TIC286338346.01_pg | T | 28.8 [28.8, 28.8] | 0.45 [0.35, 0.54] | – | – | – | – | 32 [31, 34] | 0.69 | – | 327 | 1108 / 7 / 6 | alias_ambiguous | 2021 | True |
| TIC239290086.01_pg | T | 68.9 [68.8, 68.9] | 0.18 [0.09, 0.25] | – | – | – | – | 19 [18, 20] | 0.20 | – | 326 | 597 / 11 / 1 | alias_ambiguous | 1578 | True |
| TIC126586580.01_pg | B | 1938.3 [1875.6, 1972.1] | 0.51 [0.47, 0.54] | 1.59 [1.53, 1.64] | 88 [87, 89] | 65 [63, 66] | 0.62 [0.59, 0.64] | – | – | – | 324 | 13 / 2591 / – |  | 1869 | True |
| TIC28449295.01_gaia | G | 3178.4 [3026.5, 3249.3] | 0.92 [0.82, 0.94] | 22.83 [13.20, 30.08] | 78 [71, 81] | 168 [160, 174] | 176.28 [39.26, 390.38] | – | – | – | 323 | 0 / 18709 / 4 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 830 | True |
| TIC156215585.01_gaia | G | 2467.2 [2460.7, 2470.0] | 0.94 [0.93, 0.95] | 5.22 [4.68, 5.79] | 88 [85, 91] | 54 [48, 60] | 1.01 [0.88, 1.14] | 32391209 [24544273, 40202492] | 1000.00 | – | 323 | 42 / 7738 / 10 | alias_ambiguous | 1528 | True |
| TIC164775666.01_pg | T | 2646.1 [2622.2, 2690.1] | 0.95 [0.94, 0.95] | – | – | – | – | 305 [266, 387] | 0.27 | – | 319 | 734 / 12 / 1 | beyond_gaia_baseline;alias_ambiguous | 880 | True |
| TIC116520408.01_pg | T | 104.7 [104.6, 104.8] | 0.91 [0.84, 0.94] | – | – | – | – | 20 [17, 23] | 0.25 | – | 318 | 648 / 19 / 1 | e_grid_edge;alias_ambiguous | 362 | False |
| TIC164552564.01_pg | B | 2862.2 [2766.4, 2904.4] | 0.36 [0.34, 0.39] | 1.64 [1.60, 1.67] | 92 [91, 93] | 157 [156, 157] | 0.67 [0.66, 0.68] | – | – | – | 318 | 0 / 11631 / 1 | beyond_gaia_baseline | 1640 | True |
| TIC272622914.01_pg | T | 430.3 [425.2, 439.9] | 0.83 [0.79, 0.88] | – | – | – | – | 224 [212, 241] | 2.40 | – | 316 | 741 / 20 / 1 | e_grid_edge;alias_ambiguous | 815 | True |
| TIC434097226.01_pg | T | 283.9 [283.8, 284.1] | 0.92 [0.88, 0.94] | – | – | – | – | 55 [53, 58] | 0.57 | – | 316 | 695 / 5 / 2 | e_grid_edge;alias_ambiguous | 1752 | True |
| TIC40102236.01_pg | T | 15.1 [15.1, 15.2] | 0.09 [0.03, 0.20] | – | – | – | – | 478 [457, 501] | 532.23 | – | 316 | 500 / 1 / 0 | alias_ambiguous | 1954 | True |
| TIC232632890.01_pg | B | 547.4 [546.2, 548.4] | 0.24 [0.21, 0.26] | 1.21 [1.19, 1.22] | 88 [88, 89] | 178 [178, 179] | 0.79 [0.77, 0.80] | – | – | – | 313 | – / 7610 / 1 | alias_ambiguous | 2255 | True |
| TIC408256672.01_pg | T | 182.8 [182.8, 182.9] | 0.86 [0.72, 0.94] | – | – | – | – | 114 [19, 135] | 0.74 | – | 308 | 571 / 10 / 8 | e_grid_edge;alias_ambiguous | 457 | False |
| TIC140659980.01_pg | B | 508.0 [507.5, 508.6] | 0.16 [0.15, 0.18] | 2.42 [2.40, 2.45] | 147 [146, 148] | 138 [136, 140] | 0.54 [0.53, 0.54] | – | – | – | 301 | 12 / 25501 / 4 | alias_ambiguous | 1920 | True |
| TIC176752680.01_gaia | G | 3270.4 [2832.1, 3338.4] | 0.67 [0.64, 0.68] | 3.79 [3.34, 3.89] | 31 [28, 33] | 69 [63, 74] | 0.51 [0.49, 0.52] | – | – | – | 301 | 18 / 22482 / 1 |  | 506 | False |
| TIC180724703.01_pg | T | 2952.7 [2820.0, 3025.8] | 0.93 [0.88, 0.95] | – | – | – | – | 614 [553, 742] | 1.63 | – | 300 | 646 / 22 / 1 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 569 | False |
| TIC51955546.01_pg | T | 419.0 [415.5, 425.1] | 0.75 [0.28, 0.92] | – | – | – | – | 88 [71, 104] | 0.59 | – | 300 | 1462 / – / 2 | alias_ambiguous | 1097 | True |
| TIC165184400.01_pg | T | 239.7 [237.7, 243.6] | 0.91 [0.59, 0.94] | – | – | – | – | 16995 [12835, 19173] | 1000.00 | 28.6 [9.4, 58.2] | 299 | 842 / 0 / 30 | alias_ambiguous | 483 | False |
| TIC264594193.01_gaia | G | 2008.5 [1824.0, 2589.9] | 0.30 [0.25, 0.39] | 4.84 [4.32, 6.51] | 84 [83, 84] | 106 [105, 106] | 1.61 [1.52, 1.88] | – | – | – | 298 | 6 / 14197 / 2 |  | 348 | False |
| TIC264594193.01_pg | B | 1805.3 [1731.5, 1858.8] | 0.25 [0.22, 0.27] | 4.26 [4.06, 4.42] | 83 [83, 83] | 106 [105, 106] | 1.50 [1.46, 1.54] | – | – | – | 297 | 8 / 14492 / 2 |  | 1747 | True |
| TIC219967673.01_pg | T | 1065.9 [902.9, 1081.1] | 0.92 [0.81, 0.94] | – | – | – | – | 3947 [2573, 5462] | 546.15 | – | 294 | 964 / 17 / 0 | alias_ambiguous | 323 | False |
| TIC272650576.01_pg | B | 3280.1 [3191.5, 3326.3] | 0.54 [0.51, 0.56] | 1.97 [1.92, 2.01] | 109 [108, 110] | 37 [36, 38] | 0.29 [0.29, 0.30] | – | – | – | 294 | 2 / 10835 / 3 | beyond_gaia_baseline | 1611 | True |
| TIC116380226.01_pg | B | 1236.8 [1232.4, 1241.0] | 0.22 [0.20, 0.23] | 0.77 [0.76, 0.78] | 113 [112, 114] | 78 [77, 79] | 0.16 [0.15, 0.16] | – | – | – | 293 | – / 8214 / 2 |  | 2063 | True |
| TIC1190662.01_gaia | G | 590.8 [589.5, 592.1] | 0.63 [0.60, 0.67] | 1.99 [1.92, 2.05] | 34 [32, 36] | 172 [167, 177] | 0.23 [0.22, 0.24] | – | – | – | 291 | – / 8136 / – | nan | 2299 | True |
| TIC40534599.01_pg | T | 613.7 [601.9, 635.5] | 0.12 [0.03, 0.34] | – | – | – | – | 155 [133, 175] | 0.38 | – | 286 | 664 / – / 1 | alias_ambiguous | 1119 | True |
| TIC306723230.01_gaia | G | 3164.8 [3005.5, 3249.1] | 0.53 [0.50, 0.55] | 2.22 [2.09, 2.31] | 84 [83, 85] | 165 [165, 166] | 0.51 [0.49, 0.53] | – | 0.51 | 4.6 [3.7, 5.5] | 278 | 0 / 5340 / 27 | gaia_scan_alias;alias_ambiguous | 1560 | True |
| TIC271999940.01_pg | T | 725.9 [723.4, 728.3] | 0.94 [0.92, 0.95] | – | – | – | – | 30 [28, 31] | 0.18 | – | 276 | 402 / 5 / 1 | e_grid_edge;alias_ambiguous | 1703 | True |
| TIC139452314.01_pg | T | 183.4 [182.2, 184.5] | 0.52 [0.47, 0.57] | – | – | – | – | 189 [133, 263] | 1.33 | – | 274 | 1483 / 20 / 3 | alias_ambiguous | 1328 | True |
| TIC409319605.01_pg | B | 2316.9 [2182.5, 2479.8] | 0.16 [0.11, 0.20] | 3.54 [3.29, 3.88] | 42 [40, 45] | 15 [13, 17] | 0.08 [0.08, 0.09] | – | – | – | 270 | 4 / 47116 / 3 | beyond_gaia_baseline | 1115 | True |
| TIC290170195.01_gaia | G | 6930.8 [6068.2, 7562.5] | 0.93 [0.92, 0.94] | 23.43 [21.21, 25.13] | 79 [78, 80] | 61 [61, 62] | 1.45 [1.42, 1.48] | – | 1.55 | 18.5 [15.2, 23.4] | 269 | – / 28604 / 94 | alias_ambiguous | 927 | True |
| TIC380127556.01_pg | T | 587.0 [575.8, 596.4] | 0.21 [0.07, 0.72] | – | – | – | – | 282 [147, 318] | 0.84 | – | 266 | 401 / 13 / 1 | alias_ambiguous | 502 | False |
| TIC2353789.01_pg | B | 2174.8 [1959.6, 2372.8] | 0.52 [0.46, 0.56] | 0.50 [0.45, 0.55] | 98 [97, 100] | 177 [176, 179] | 0.22 [0.21, 0.23] | – | – | – | 265 | 14 / 1529 / 6 |  | 678 | True |
| TIC345451479.01_pg | T | 88.5 [88.3, 88.6] | 0.28 [0.20, 0.38] | – | – | – | – | 27 [26, 28] | 0.22 | – | 264 | 662 / 2 / 11 | alias_ambiguous | 2067 | True |
| TIC2353789.01_gaia | G | 1941.5 [1790.1, 2018.5] | 0.48 [0.43, 0.53] | 0.45 [0.41, 0.47] | 99 [97, 101] | 178 [177, 180] | 0.21 [0.20, 0.22] | – | – | – | 263 | 13 / 1549 / 5 |  | 898 | True |
| TIC176752680.01_pg | B | 2144.0 [2122.0, 2155.0] | 0.55 [0.54, 0.56] | 2.62 [2.59, 2.66] | 21 [17, 23] | 116 [108, 125] | 0.46 [0.45, 0.47] | – | – | – | 263 | 2 / 19857 / 0 |  | 1734 | True |
| TIC394340319.01_pg | B | 462.1 [461.3, 462.8] | 0.18 [0.16, 0.21] | 0.74 [0.73, 0.75] | 80 [79, 81] | 21 [20, 22] | 0.49 [0.48, 0.50] | – | – | – | 257 | 4 / 6150 / 1 |  | 2190 | True |
| TIC364325969.01_pg | T | 52.7 [52.6, 52.7] | 0.08 [0.02, 0.18] | – | – | – | – | 27 [26, 29] | 0.35 | – | 257 | 393 / 7 / 0 | alias_ambiguous | 1938 | True |
| TIC260541250.01_pg | T | 725.8 [722.3, 729.1] | 0.93 [0.89, 0.94] | – | – | – | – | 85 [79, 91] | 0.36 | – | 257 | 354 / 5 / 0 | e_grid_edge;alias_ambiguous | 1548 | True |
| TIC394596952.01_pg | T | 142.7 [142.5, 143.3] | 0.91 [0.81, 0.94] | – | – | – | – | 477 [423, 528] | 34.75 | – | 253 | 686 / 6 / 2 | alias_ambiguous | 612 | False |
| TIC121213501.01_pg | T | 1437.1 [1320.8, 1575.8] | 0.93 [0.87, 0.95] | – | – | – | – | 92 [65, 136] | 0.29 | – | 251 | 389 / 5 / 1 | e_grid_edge;alias_ambiguous | 386 | False |
| TIC161287859.01_gaia | G | 4149.2 [3960.2, 4247.3] | 0.28 [0.04, 0.94] | 12.92 [5.32, 159.80] | 122 [95, 147] | 111 [103, 126] | 12.25 [2.33, 1000.00] | 553 [253, 2018] | 0.57 | – | 250 | 82 / 4290 / 0 |  | 364 | False |
| TIC256775514.01_pg | B | 296.8 [296.3, 297.2] | 0.33 [0.31, 0.35] | 0.52 [0.52, 0.53] | 160 [156, 165] | 149 [130, 164] | 0.35 [0.35, 0.36] | – | – | – | 250 | 0 / 8010 / 1 |  | 2302 | True |
| TIC402065927.01_pg | T | 535.8 [534.0, 537.4] | 0.69 [0.65, 0.73] | – | – | – | – | 142 [133, 150] | 0.65 | – | 248 | 520 / 1 / 1 | gaia_acceleration;alias_ambiguous | 2138 | True |
| TIC192087959.01_pg | T | 150.9 [150.6, 151.2] | 0.93 [0.90, 0.95] | – | – | – | – | 7379 [7088, 7648] | 1000.00 | – | 246 | 2951 / 6 / 10 | alias_ambiguous | 1493 | True |
| TIC129810365.01_gaia | G | 4586.1 [4273.5, 4717.1] | 0.58 [0.52, 0.77] | 31.21 [22.28, 73.87] | 119 [105, 125] | 117 [113, 121] | 0.84 [0.56, 3.15] | – | – | – | 245 | 15 / 33902 / 0 | alias_ambiguous | 1196 | True |
| TIC368319105.01_pg | B | 766.7 [765.6, 768.0] | 0.11 [0.09, 0.13] | 1.04 [1.03, 1.05] | 148 [147, 149] | 28 [26, 31] | 0.83 [0.82, 0.84] | – | – | – | 243 | 5 / 28925 / – | alias_ambiguous | 2181 | True |
| TIC142013583.01_pg | T | 1977.4 [1963.3, 1988.1] | 0.84 [0.76, 0.89] | – | – | – | – | 96 [90, 102] | 0.18 | – | 240 | 327 / 12 / 1 | beyond_gaia_baseline | 1618 | True |
| TIC167756615.01_pg | B | 923.4 [918.7, 928.2] | 0.23 [0.19, 0.26] | 0.60 [0.59, 0.61] | 78 [77, 79] | 170 [169, 171] | 0.20 [0.19, 0.20] | – | – | – | 239 | – / 4006 / 3 |  | 2310 | True |
| TIC286566392.01_pg | B | 349.3 [348.3, 350.4] | 0.75 [0.67, 0.85] | 0.35 [0.31, 0.43] | 102 [100, 105] | 29 [27, 33] | 0.83 [0.73, 1.03] | – | – | – | 239 | 1 / 1112 / 3 |  | 2133 | True |
| TIC137152301.01_pg | T | 713.3 [678.2, 741.0] | 0.93 [0.88, 0.95] | – | – | – | – | 165 [146, 188] | 0.42 | – | 236 | 441 / 8 / 5 | e_grid_edge;alias_ambiguous | 369 | False |
| TIC269078565.01_gaia | G | 3431.7 [3112.6, 3565.1] | 0.46 [0.41, 0.49] | 1.41 [1.32, 1.45] | 99 [97, 100] | 168 [167, 169] | 0.95 [0.93, 0.97] | – | – | – | 232 | 2 / 12022 / 0 | beyond_gaia_baseline | 600 | False |
| TIC365570620.01_pg | B | 517.2 [515.6, 518.9] | 0.14 [0.10, 0.17] | 0.86 [0.85, 0.88] | 78 [78, 79] | 97 [96, 97] | 0.63 [0.62, 0.65] | – | – | – | 231 | – / 4319 / 0 |  | 2147 | True |
| TIC440657189.01_pg | B | 333.0 [332.7, 333.4] | 0.80 [0.79, 0.82] | 1.76 [1.71, 1.83] | 50 [49, 51] | 81 [80, 83] | 0.33 [0.32, 0.35] | – | – | – | 231 | – / 11990 / 7 | e_grid_edge | 2264 | True |
| TIC35744707.01_pg | T | 37.4 [37.3, 37.5] | 0.93 [0.90, 0.94] | – | – | – | – | 20 [19, 21] | 0.56 | – | 229 | 1185 / 23 / 3 | e_grid_edge;alias_ambiguous | 644 | True |
| TIC269078565.01_pg | B | 2854.0 [2659.7, 2970.5] | 0.38 [0.33, 0.41] | 1.24 [1.18, 1.28] | 98 [96, 100] | 168 [167, 169] | 0.95 [0.93, 0.97] | – | – | – | 225 | 4 / 12067 / 0 | beyond_gaia_baseline | 1173 | True |
| TIC25078924.01_pg | T | 234.5 [234.1, 234.9] | 0.90 [0.84, 0.94] | – | – | – | – | 298 [280, 320] | 5.53 | – | 225 | 334 / 5 / 1 | e_grid_edge | 1274 | True |
| TIC399788405.01_pg | T | 238.9 [238.4, 239.5] | 0.91 [0.73, 0.94] | – | – | – | – | 10 [9, 11] | 0.07 | – | 225 | 323 / 2 / 5 | alias_ambiguous | 1174 | True |
| TIC371108287.01_pg | T | 2211.8 [1850.2, 2429.8] | 0.92 [0.84, 0.94] | – | – | – | – | 1282 [882, 2035] | 2.51 | – | 225 | 449 / 1 / 0 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 385 | False |
| TIC319863494.01_pg | B | 1010.0 [999.9, 1020.6] | 0.27 [0.21, 0.33] | 0.59 [0.57, 0.61] | 101 [99, 102] | 56 [54, 57] | 0.31 [0.30, 0.32] | – | – | – | 224 | – / 1337 / 2 |  | 2169 | True |
| TIC93053299.01_gaia | G | 2157.0 [2080.2, 2242.4] | 0.63 [0.60, 0.66] | 2.00 [1.96, 2.04] | 99 [98, 100] | 101 [100, 101] | 0.66 [0.65, 0.67] | – | – | – | 223 | 8 / 16960 / 9 | e_grid_edge;alias_ambiguous | 1684 | True |
| TIC1450518.01_pg | B | 629.3 [628.6, 630.0] | 0.51 [0.50, 0.53] | 1.45 [1.44, 1.47] | 81 [81, 82] | 1 [1, 2] | 0.14 [0.13, 0.14] | – | – | – | 221 | 1 / 18427 / 3 |  | 2417 | True |
| TIC382069435.01_gaia | G | 985.2 [982.6, 987.2] | 0.32 [0.31, 0.34] | 1.94 [1.93, 1.95] | 91 [90, 92] | 52 [51, 52] | 0.40 [0.39, 0.40] | – | – | – | 219 | 23 / 29897 / 1 | alias_ambiguous | 2167 | True |
| TIC121463130.01_pg | T | 230.9 [228.8, 233.1] | 0.26 [0.10, 0.49] | – | – | – | – | 95 [88, 102] | 0.52 | – | 219 | 305 / – / 1 | alias_ambiguous | 1344 | True |
| TIC261677352.01_pg | T | 82.9 [82.8, 83.2] | 0.87 [0.79, 0.93] | – | – | – | – | 1221 [1163, 1269] | 1000.00 | – | 219 | 666 / 1 / – | e_grid_edge;alias_ambiguous | 934 | True |
| TIC139468902.01_pg | T | 352.5 [350.1, 355.8] | 0.85 [0.74, 0.94] | – | – | – | – | 2951 [2121, 3592] | 391.21 | – | 217 | 459 / 11 / 16 | alias_ambiguous | 804 | True |
| TIC220435095.01_gaia | G | 4168.3 [3912.5, 4287.6] | 0.92 [0.86, 0.94] | 27.11 [19.38, 35.83] | 91 [91, 92] | 34 [30, 38] | 102.37 [39.01, 218.25] | – | – | – | 216 | 18 / 3741 / 13 | alias_ambiguous | 1218 | True |
| TIC340782794.01_pg | T | 1385.3 [1376.3, 1394.3] | 0.27 [0.19, 0.34] | – | – | – | – | 448 [415, 480] | 0.71 | – | 216 | 431 / 5 / 3 | alias_ambiguous | 2025 | True |
| TIC144194304.01_pg | T | 459.5 [453.5, 463.6] | 0.93 [0.87, 0.94] | – | – | – | – | 31 [28, 34] | 0.25 | – | 216 | 492 / 9 / 7 | e_grid_edge;alias_ambiguous | 640 | False |
| TIC122707747.01_pg | B | 1245.9 [1235.9, 1254.0] | 0.57 [0.53, 0.62] | 0.76 [0.73, 0.79] | 107 [105, 108] | 175 [173, 176] | 0.55 [0.53, 0.57] | – | 0.60 | 4.3 [3.4, 5.1] | 214 | 2 / 2289 / 28 |  | 2340 | True |
| TIC67688552.01_pg | B | 495.5 [494.2, 496.8] | 0.60 [0.56, 0.63] | 1.07 [1.05, 1.11] | 160 [156, 166] | 125 [108, 144] | 0.27 [0.26, 0.27] | 492 [394, 638] | 2.57 | – | 214 | 26 / 7629 / 1 |  | 2139 | True |
| TIC93053299.01_pg | B | 1910.5 [1894.6, 1918.9] | 0.53 [0.51, 0.56] | 1.90 [1.87, 1.92] | 99 [98, 100] | 101 [101, 102] | 0.68 [0.66, 0.69] | – | – | – | 211 | 7 / 13510 / 8 | e_grid_edge;alias_ambiguous | 1579 | True |
| TIC13135572.01_pg | T | 43.0 [43.0, 43.1] | 0.60 [0.36, 0.87] | – | – | – | – | 12 [12, 14] | 0.18 | – | 205 | 603 / 6 / 3 | alias_ambiguous | 1446 | True |
| TIC256640561.01_gaia | G | 7243.8 [7046.1, 7340.1] | 0.93 [0.89, 0.95] | 2134.44 [1585.17, 2497.27] | 90 [90, 91] | 170 [167, 174] | 1000.00 [1000.00, 1000.00] | 777862 [332835, 1516247] | 1000.00 | – | 204 | 64 / 2553 / 4 | alias_ambiguous | 607 | False |
| TIC146879345.01_pg | T | 71.2 [71.2, 71.3] | 0.18 [0.12, 0.23] | – | – | – | – | 68 [66, 69] | 0.80 | – | 204 | 2919 / – / 8 | alias_ambiguous | 2032 | True |
| TIC164883253.01_pg | T | 116.5 [116.3, 116.8] | 0.84 [0.72, 0.92] | – | – | – | – | 57 [53, 61] | 0.60 | – | 203 | 291 / – / 0 | alias_ambiguous | 1561 | True |
| TIC352954787.01_pg | T | 308.3 [304.8, 310.9] | 0.84 [0.78, 0.89] | – | – | – | – | 1682 [1591, 1768] | 311.88 | – | 202 | 750 / 8 / 1 | e_grid_edge;alias_ambiguous | 780 | True |
| TIC243643549.01_pg | T | 239.7 [238.6, 240.6] | 0.51 [0.41, 0.66] | – | – | – | – | 197 [186, 210] | 1.47 | – | 201 | 771 / 3 / 2 | alias_ambiguous | 1180 | True |
| TIC117549840.01_pg | T | 1520.2 [1310.9, 1750.1] | 0.92 [0.77, 0.94] | – | – | – | – | 39 [24, 62] | 0.05 | – | 200 | 417 / 0 / 7 | alias_ambiguous | 393 | False |
| TIC229585356.01_gaia | G | 2444.9 [2356.6, 2479.4] | 0.90 [0.60, 0.94] | 11.22 [3.78, 18.01] | 114 [105, 127] | 31 [166, 45] | 0.67 [0.19, 1.24] | – | – | – | 199 | 3 / 7596 / 5 | e_grid_edge | 780 | True |
| TIC455769191.01_pg | B | 117.0 [116.9, 117.1] | 0.13 [0.08, 0.16] | 0.63 [0.61, 0.64] | 85 [84, 86] | 73 [72, 75] | 0.69 [0.67, 0.71] | – | – | – | 197 | 3 / 2591 / 13 |  | 1997 | True |
| TIC370101325.01_pg | T | 3157.3 [3004.8, 3229.5] | 0.25 [0.07, 0.88] | – | – | – | – | 69 [55, 97] | 0.06 | – | 196 | 251 / 5 / 3 | beyond_gaia_baseline;alias_ambiguous | 577 | False |
| TIC38586438.01_pg | T | 1862.1 [1826.8, 1899.1] | 0.92 [0.86, 0.94] | – | – | – | – | 13 [12, 14] | 0.01 | – | 195 | 291 / 3 / 0 | e_grid_edge | 1441 | True |
| TIC121134517.01_pg | T | 15.0 [15.0, 15.0] | 0.54 [0.44, 0.72] | – | – | – | – | 21 [19, 24] | 0.83 | – | 195 | 476 / 6 / 12 | alias_ambiguous | 1675 | True |
| TIC164677806.01_gaia | G | 2000.6 [1774.7, 2175.7] | 0.53 [0.49, 0.56] | 0.74 [0.65, 0.81] | 94 [93, 95] | 122 [121, 123] | 0.39 [0.36, 0.41] | – | – | – | 193 | – / 2967 / 0 |  | 1425 | True |
| TIC254039358.01_pg | B | 1360.7 [1347.4, 1374.0] | 0.89 [0.86, 0.93] | 1.99 [1.80, 2.28] | 104 [101, 107] | 57 [54, 61] | 0.24 [0.21, 0.27] | – | 0.61 | 12.8 [11.3, 21.8] | 193 | – / 803 / 1286 |  | 2102 | True |
| TIC164677806.01_pg | B | 1896.3 [1750.1, 2036.2] | 0.52 [0.48, 0.55] | 0.70 [0.64, 0.76] | 94 [93, 95] | 122 [121, 123] | 0.38 [0.36, 0.40] | – | – | – | 192 | – / 2985 / 0 |  | 1667 | True |
| TIC405687343.01_pg | T | 496.3 [492.8, 499.4] | 0.92 [0.86, 0.94] | – | – | – | – | 1082 [1011, 1218] | 11.21 | – | 191 | 399 / 4 / 3 | e_grid_edge;alias_ambiguous | 1083 | True |
| TIC141914317.01_pg | T | 389.2 [388.4, 390.3] | 0.94 [0.91, 0.95] | – | – | – | – | 7 [7, 8] | 0.06 | – | 185 | 287 / 8 / 4 | e_grid_edge;alias_ambiguous | 759 | True |
| TIC143234741.01_pg | T | 3641.3 [3343.0, 3817.8] | 0.93 [0.90, 0.94] | – | – | – | – | 427 [378, 503] | 0.76 | – | 183 | 383 / 2 / 4 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 577 | False |
| TIC230386284.01_pg | T | 730.5 [718.9, 739.9] | 0.91 [0.84, 0.94] | – | – | – | – | 3 [3, 4] | 0.01 | – | 182 | 245 / – / 0 | e_grid_edge;alias_ambiguous | 1782 | True |
| TIC149583965.01_pg | B | 923.4 [920.3, 926.7] | 0.51 [0.48, 0.53] | 3.28 [3.24, 3.36] | 15 [10, 19] | 70 [15, 103] | 0.70 [0.69, 0.72] | – | – | – | 182 | 3 / 49021 / 7 | alias_ambiguous | 2253 | True |
| TIC389525208.01_gaia | G | 2813.5 [2627.4, 2902.3] | 0.40 [0.26, 0.93] | 3.89 [2.51, 46.54] | 119 [95, 131] | 139 [132, 149] | 0.73 [0.45, 87.17] | – | 0.62 | 5.1 [3.6, 94.1] | 182 | – / 680 / 69 | e_grid_edge;alias_ambiguous | 447 | False |
| TIC382069435.01_pg | T | 562.8 [558.0, 567.6] | 0.54 [0.39, 0.75] | – | – | – | – | 772 [721, 827] | 3.29 | 114.8 [70.2, 197.6] | 181 | 253 / 8 / 39 | alias_ambiguous | 1815 | True |
| TIC456307422.01_pg | B | 1234.8 [1228.8, 1241.0] | 0.43 [0.39, 0.46] | 0.83 [0.81, 0.84] | 78 [77, 79] | 146 [145, 148] | 0.46 [0.45, 0.47] | – | – | – | 181 | 8 / 5395 / – |  | 2213 | True |
| TIC309528896.01_pg | T | 245.6 [244.8, 246.9] | 0.94 [0.92, 0.95] | – | – | – | – | 103 [97, 108] | 1.90 | – | 179 | 414 / – / 6 | e_grid_edge;alias_ambiguous | 593 | False |
| TIC436802660.01_pg | B | 2791.1 [2640.7, 2983.4] | 0.40 [0.37, 0.44] | 1.59 [1.52, 1.69] | 112 [110, 114] | 61 [59, 62] | 3.06 [2.95, 3.19] | – | – | – | 178 | 10 / 4349 / – | beyond_gaia_baseline | 1814 | True |
| TIC365069916.01_gaia | G | 3078.2 [2913.6, 3158.1] | 0.92 [0.86, 0.94] | 17.88 [10.83, 24.71] | 93 [92, 95] | 159 [152, 165] | 22.25 [7.09, 52.74] | – | – | – | 175 | – / 1698 / 1 | e_grid_edge;alias_ambiguous | 625 | False |
| TIC182894226.01_pg | T | 100.6 [100.5, 100.7] | 0.83 [0.49, 0.93] | – | – | – | – | 139 [95, 162] | 1.58 | – | 173 | 356 / – / 15 | alias_ambiguous | 751 | True |
| TIC356199330.01_pg | T | 564.7 [563.1, 566.3] | 0.93 [0.91, 0.95] | – | – | – | – | 72 [67, 77] | 0.35 | – | 173 | 258 / 0 / 15 | e_grid_edge;alias_ambiguous | 1438 | True |
| TIC364392434.01_pg | T | 1420.6 [1402.7, 1436.8] | 0.90 [0.77, 0.94] | – | – | – | – | 136 [126, 153] | 0.27 | – | 173 | 296 / 3 / 6 | e_grid_edge;alias_ambiguous | 973 | True |
| TIC409056401.01_gaia | G | 3617.7 [3455.5, 3708.3] | 0.48 [0.46, 0.50] | 6.14 [5.75, 6.47] | 84 [83, 84] | 112 [111, 114] | 0.07 [0.07, 0.07] | – | – | – | 171 | 0 / 8769 / 0 | beyond_gaia_baseline | 1436 | True |
| TIC317470793.01_pg | T | 46.9 [46.9, 46.9] | 0.93 [0.90, 0.95] | – | – | – | – | 21 [19, 22] | 0.89 | – | 171 | 319 / 7 / 1 | e_grid_edge;alias_ambiguous | 1844 | True |
| TIC306578324.01_pg | T | 900.6 [894.3, 910.8] | 0.93 [0.90, 0.95] | – | – | – | – | 111 [104, 117] | 0.76 | – | 170 | 260 / 2 / 8 | e_grid_edge;alias_ambiguous | 1106 | True |
| TIC279692257.01_gaia | G | 2539.8 [2222.1, 2936.8] | 0.15 [0.10, 0.22] | 1.93 [1.64, 2.27] | 63 [61, 65] | 102 [101, 104] | 0.78 [0.72, 0.86] | – | – | – | 170 | 2 / 5811 / 4 | beyond_gaia_baseline | 1595 | True |
| TIC279692257.01_pg | B | 2482.0 [2217.3, 2767.6] | 0.14 [0.09, 0.19] | 1.88 [1.61, 2.15] | 63 [61, 64] | 103 [100, 105] | 0.77 [0.71, 0.84] | – | – | – | 169 | 2 / 5979 / 4 | beyond_gaia_baseline | 1918 | True |
| TIC371066950.01_pg | T | 85.9 [85.7, 86.0] | 0.32 [0.21, 0.43] | – | – | – | – | 96 [91, 101] | 2.29 | – | 167 | 413 / 1 / 4 | alias_ambiguous | 1676 | True |
| TIC262958558.01_pg | B | 3757.5 [3526.3, 3866.5] | 0.22 [0.14, 0.93] | 2.43 [1.96, 85.68] | 121 [93, 125] | 26 [19, 41] | 0.48 [0.39, 441.81] | – | – | – | 166 | 0 / 1355 / 12 | beyond_gaia_baseline | 396 | False |
| TIC270491862.01_pg | T | 85.9 [85.8, 86.0] | 0.93 [0.91, 0.95] | – | – | – | – | 22 [20, 23] | 0.30 | – | 165 | 276 / 2 / 2 | e_grid_edge;alias_ambiguous | 1192 | True |
| TIC142409400.01_pg | T | 2283.2 [2025.7, 2360.4] | 0.93 [0.86, 0.95] | – | – | – | – | 130 [73, 240] | 0.10 | – | 164 | 346 / 3 / 1 | e_grid_edge;alias_ambiguous | 336 | False |
| TIC304458680.01_pg | B | 546.0 [544.7, 547.7] | 0.25 [0.22, 0.28] | 1.06 [1.05, 1.08] | 101 [100, 102] | 61 [60, 62] | 0.86 [0.84, 0.88] | – | – | – | 162 | 4 / 5611 / 5 |  | 2149 | True |
| TIC259470701.01_pg | B | 1406.9 [1390.1, 1424.4] | 0.38 [0.34, 0.42] | 0.50 [0.49, 0.51] | 25 [19, 29] | 93 [81, 101] | 0.17 [0.16, 0.17] | – | – | – | 160 | 15 / 5408 / 1 | alias_ambiguous | 2110 | True |
| TIC434479378.01_pg | B | 190.0 [189.6, 190.6] | 0.41 [0.20, 0.63] | 1.79 [1.39, 2.34] | 68 [66, 71] | 38 [35, 42] | 0.56 [0.42, 0.77] | – | – | – | 160 | 4 / 4048 / 2 | alias_ambiguous | 1085 | True |
| TIC409056401.01_pg | B | 2361.9 [2142.2, 2548.8] | 0.36 [0.33, 0.39] | 3.84 [3.45, 4.19] | 83 [82, 83] | 111 [110, 113] | 0.06 [0.05, 0.06] | – | – | – | 160 | 0 / 8790 / 0 | beyond_gaia_baseline | 829 | True |
| TIC369334982.01_pg | B | 2143.0 [1885.6, 2312.1] | 0.25 [0.18, 0.31] | 1.91 [1.64, 2.15] | 101 [100, 102] | 70 [68, 72] | 0.05 [0.05, 0.05] | – | – | – | 159 | 11 / 1617 / 3 |  | 1668 | True |
| TIC332079835.01_pg | B | 1178.1 [1163.5, 1196.2] | 0.59 [0.51, 0.66] | 0.75 [0.70, 0.83] | 42 [36, 47] | 176 [169, 5] | 1.15 [1.05, 1.29] | – | – | – | 158 | – / 1112 / 2 | alias_ambiguous | 2214 | True |
| TIC275575030.01_pg | T | 1161.1 [1117.9, 1365.4] | 0.92 [0.87, 0.94] | – | – | – | – | 105 [85, 130] | 0.20 | – | 157 | 335 / 7 / 13 | e_grid_edge;alias_ambiguous | 343 | False |
| TIC146539195.01_pg | B | 855.4 [801.0, 864.7] | 0.95 [0.91, 0.95] | 1.62 [1.29, 1.85] | 78 [71, 83] | 114 [106, 123] | 0.03 [0.03, 0.04] | – | 7.20 | 127.2 [35.4, 144.8] | 155 | – / 177 / 150 | e_grid_edge;alias_ambiguous | 485 | False |
| TIC376067182.01_pg | B | 27.1 [27.1, 27.2] | 0.88 [0.70, 0.94] | 2.31 [1.76, 2.99] | 95 [91, 100] | 39 [32, 46] | 36.77 [18.41, 78.24] | – | – | – | 154 | 2 / 386 / 12 | gaia_acceleration;alias_ambiguous | 708 | True |
| TIC353939279.01_pg | T | 655.4 [630.6, 672.5] | 0.89 [0.78, 0.94] | – | – | – | – | 1132 [1074, 1198] | 41.91 | 25.7 [12.7, 85.3] | 154 | 381 / 4 / 59 |  | 1169 | True |
| TIC25226885.01_gaia | G | 3139.1 [2531.5, 3320.7] | 0.37 [0.31, 0.41] | 2.86 [2.28, 3.10] | 94 [93, 94] | 42 [42, 43] | 0.74 [0.67, 0.81] | – | – | – | 153 | 7 / 4107 / 19 | alias_ambiguous | 575 | False |
| TIC434437489.01_pg | B | 708.5 [705.6, 711.9] | 0.06 [0.02, 0.12] | 0.50 [0.48, 0.51] | 74 [73, 75] | 114 [112, 115] | 0.51 [0.49, 0.53] | – | – | – | 152 | 18 / 1804 / 4 |  | 1619 | True |
| TIC302457456.01_pg | B | 2844.5 [2654.2, 2974.4] | 0.44 [0.38, 0.48] | 2.43 [2.32, 2.51] | 96 [94, 98] | 157 [156, 158] | 0.40 [0.39, 0.41] | – | – | – | 151 | 1 / 11896 / 7 | beyond_gaia_baseline | 1675 | True |
| TIC123311124.01_pg | T | 512.0 [505.0, 517.2] | 0.89 [0.73, 0.94] | – | – | – | – | 53 [46, 78] | 0.22 | – | 151 | 326 / 3 / 6 |  | 698 | True |
| TIC17562290.01_pg | T | 31.4 [31.4, 31.5] | 0.49 [0.37, 0.68] | – | – | – | – | 8 [8, 9] | 0.13 | – | 151 | 342 / 11 / 6 | alias_ambiguous | 1143 | True |
| TIC428534573.01_gaia | G | 2125.5 [2080.2, 2168.7] | 0.33 [0.31, 0.34] | 4.19 [4.08, 4.30] | 35 [34, 37] | 96 [95, 98] | 0.36 [0.36, 0.37] | – | – | – | 151 | 3 / 47638 / 1 | e_grid_edge;alias_ambiguous | 2222 | True |
| TIC219882262.01_gaia | G | 2747.2 [2572.5, 2846.0] | 0.93 [0.89, 0.95] | 3.74 [2.55, 4.81] | 82 [77, 85] | 160 [150, 169] | 0.51 [0.34, 0.67] | – | – | – | 148 | 25 / 1183 / 5 | alias_ambiguous | 1279 | True |
| TIC198457457.01_pg | T | 537.6 [530.2, 546.2] | 0.26 [0.07, 0.90] | – | – | – | – | 10 [10, 13] | 0.03 | – | 147 | 233 / 3 / 18 | gaia_acceleration | 759 | True |
| TIC283677584.01_gaia | G | 4247.6 [4170.9, 4953.9] | 0.52 [0.50, 0.54] | 12.85 [10.81, 16.21] | 49 [45, 54] | 18 [15, 21] | 0.60 [0.50, 0.76] | – | – | – | 144 | 11 / 12706 / 2 | alias_ambiguous | 463 | False |
| TIC199574208.01_pg | T | 617.8 [614.9, 621.6] | 0.90 [0.81, 0.94] | – | – | – | – | 2 [2, 2] | 0.00 | – | 144 | 260 / 1 / 1 | e_grid_edge | 1643 | True |
| TIC163965682.01_gaia | G | 873.2 [867.5, 878.5] | 0.70 [0.65, 0.76] | 0.81 [0.77, 0.87] | 28 [22, 33] | 132 [112, 154] | 0.15 [0.14, 0.16] | – | – | – | 144 | 10 / 1503 / 6 |  | 2072 | True |
| TIC67474119.01_pg | T | 83.1 [82.7, 83.2] | 0.92 [0.84, 0.94] | – | – | – | – | 11 [10, 12] | 0.30 | – | 144 | 367 / 6 / 2 | e_grid_edge;alias_ambiguous | 882 | True |
| TIC197933923.01_gaia | G | 706.4 [705.5, 707.1] | 0.66 [0.65, 0.69] | 3.17 [3.12, 3.23] | 106 [105, 106] | 103 [102, 103] | 0.59 [0.58, 0.60] | 94 [82, 105] | 0.28 | – | 144 | 60 / 19861 / 4 | alias_ambiguous | 2104 | True |
| TIC256516208.01_pg | T | 2636.1 [2486.7, 2776.0] | 0.93 [0.87, 0.95] | – | – | – | – | 67599 [50592, 80585] | 1000.00 | – | 143 | 256 / 6 / 2 | beyond_gaia_baseline | 791 | True |
| TIC170635351.01_gaia | G | 2190.6 [1956.9, 2417.0] | 0.53 [0.46, 0.59] | 1.11 [1.00, 1.21] | 59 [55, 61] | 126 [122, 130] | 0.30 [0.29, 0.32] | – | – | – | 140 | – / 2010 / 0 | longer_than_data | 1834 | True |
| TIC170635351.01_pg | B | 2104.1 [1905.3, 2264.7] | 0.51 [0.44, 0.57] | 1.07 [0.97, 1.15] | 58 [55, 60] | 125 [122, 130] | 0.30 [0.28, 0.31] | – | – | – | 139 | – / 2043 / 0 | longer_than_data | 1693 | True |
| TIC160425283.01_pg | T | 46.7 [46.7, 46.7] | 0.94 [0.92, 0.95] | – | – | – | – | 91 [83, 97] | 6.39 | – | 138 | 238 / 3 / – | e_grid_edge;alias_ambiguous | 1648 | True |
| TIC386437695.01_pg | T | 1252.4 [1182.4, 1301.0] | 0.93 [0.86, 0.94] | – | – | – | – | 1470 [796, 1869] | 7.96 | – | 138 | 1870 / 11 / 5 | e_grid_edge;alias_ambiguous | 434 | False |
| TIC11002748.01_pg | B | 1264.8 [1256.9, 1272.5] | 0.20 [0.18, 0.22] | 0.88 [0.87, 0.89] | 98 [97, 99] | 19 [18, 19] | 0.88 [0.86, 0.89] | – | – | – | 137 | 12 / 9673 / 1 |  | 1970 | True |
| TIC193627658.01_gaia | G | 3680.1 [3277.3, 3939.8] | 0.69 [0.65, 0.72] | 1.59 [1.48, 1.67] | 106 [104, 109] | 106 [105, 108] | 0.37 [0.36, 0.38] | – | – | – | 137 | 12 / 3750 / 1 | beyond_gaia_baseline | 1147 | True |
| TIC202490797.01_pg | T | 585.8 [579.7, 592.4] | 0.86 [0.62, 0.94] | – | – | – | – | 573 [527, 626] | 6.93 | – | 136 | 248 / 2 / 10 | alias_ambiguous | 1161 | True |
| TIC301063488.01_gaia | G | 73.3 [73.2, 73.3] | 0.19 [0.14, 0.23] | – | – | – | – | – | 2.07 | 36.6 [35.1, 38.1] | 133 | – / – / 668 | nan | 2080 | True |
| TIC273778807.01_gaia | G | 2455.8 [2299.4, 2636.8] | 0.85 [0.80, 0.92] | 0.96 [0.86, 1.17] | 35 [28, 43] | 98 [80, 121] | 0.47 [0.43, 0.61] | – | – | – | 130 | 13 / 4311 / 1 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 1618 | True |
| TIC273778807.01_pg | B | 2481.7 [2292.9, 2654.6] | 0.85 [0.80, 0.92] | 0.96 [0.87, 1.19] | 35 [29, 43] | 98 [78, 121] | 0.47 [0.43, 0.61] | – | – | – | 130 | 14 / 5640 / 1 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 1751 | True |
| TIC160585813.01_pg | T | 2569.2 [2465.3, 2618.7] | 0.93 [0.89, 0.95] | – | – | – | – | 70 [64, 76] | 0.17 | – | 130 | 192 / 1 / 1 | e_grid_edge;beyond_gaia_baseline | 1068 | True |
| TIC284364590.01_gaia | G | 2877.3 [2748.7, 2927.7] | 0.91 [0.64, 0.94] | 5.70 [1.76, 9.53] | 70 [56, 79] | 126 [82, 173] | 2.02 [0.47, 4.63] | – | – | – | 128 | 14 / 3420 / 7 |  | 580 | False |
| TIC350478924.01_pg | T | 394.4 [393.3, 395.9] | 0.92 [0.84, 0.94] | – | – | – | – | 9 [8, 10] | 0.05 | – | 125 | 228 / 3 / 5 | e_grid_edge;alias_ambiguous | 825 | True |
| TIC16805617.01_gaia | G | 2399.7 [2305.5, 2455.9] | 0.92 [0.82, 0.94] | 1.73 [0.94, 2.60] | 86 [79, 91] | 53 [41, 69] | 0.02 [0.01, 0.03] | – | – | – | 125 | – / 512 / 11 | alias_ambiguous | 889 | True |
| TIC399814051.01_gaia | G | 8281.1 [7955.5, 8455.0] | 0.93 [0.90, 0.95] | 807.23 [554.62, 1069.06] | 88 [87, 89] | 177 [163, 19] | 1000.00 [1000.00, 1000.00] | – | – | – | 124 | 7 / 298 / 1 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 504 | False |
| TIC13345143.01_pg | T | 524.7 [497.8, 543.9] | 0.93 [0.88, 0.95] | – | – | – | – | 59 [51, 73] | 0.26 | – | 123 | 260 / 4 / 15 | e_grid_edge;alias_ambiguous | 377 | False |
| TIC233731070.01_pg | T | 1266.0 [1231.7, 1308.5] | 0.81 [0.59, 0.93] | – | – | – | – | 501 [460, 548] | 1.06 | – | 123 | 199 / 13 / 3 |  | 1436 | True |
| TIC299443090.01_pg | B | 386.9 [386.3, 387.5] | 0.88 [0.79, 0.93] | 3.20 [2.46, 4.34] | 48 [39, 57] | 101 [93, 114] | 1.55 [1.06, 2.43] | – | 1000.00 | 3317.6 [1579.7, 6575.2] | 123 | 9 / 5168 / 2996 | alias_ambiguous | 1349 | True |
| TIC207384197.01_pg | T | 100.8 [100.7, 100.9] | 0.93 [0.88, 0.94] | – | – | – | – | 20 [18, 21] | 0.23 | – | 121 | 274 / 2 / 5 | e_grid_edge;alias_ambiguous | 1291 | True |
| TIC353871287.01_gaia | G | 2407.8 [2323.9, 2474.6] | 0.62 [0.59, 0.66] | 5.55 [5.31, 5.81] | 63 [62, 65] | 162 [161, 164] | 0.60 [0.58, 0.63] | – | – | – | 121 | 23 / 35814 / 18 | e_grid_edge;alias_ambiguous | 1760 | True |
| TIC288778712.01_pg | T | 242.1 [241.6, 242.6] | 0.93 [0.90, 0.95] | – | – | – | – | 29 [26, 31] | 0.20 | – | 118 | 260 / 1 / 2 | e_grid_edge;alias_ambiguous | 1242 | True |
| TIC353871287.01_pg | B | 2237.9 [2195.3, 2264.2] | 0.61 [0.57, 0.64] | 5.24 [5.04, 5.42] | 65 [64, 67] | 163 [162, 165] | 0.60 [0.58, 0.63] | – | – | – | 118 | 21 / 34573 / 18 | e_grid_edge;alias_ambiguous | 1634 | True |
| TIC193627658.01_pg | B | 2475.1 [2340.5, 2548.9] | 0.54 [0.50, 0.58] | 1.25 [1.21, 1.29] | 105 [103, 107] | 105 [103, 106] | 0.38 [0.37, 0.39] | – | – | – | 117 | 13 / 3866 / 1 | beyond_gaia_baseline | 1435 | True |
| TIC356896550.01_gaia | G | 2775.3 [2683.9, 2838.7] | 0.76 [0.73, 0.81] | 1.22 [1.14, 1.34] | 96 [94, 99] | 101 [99, 103] | 0.27 [0.25, 0.30] | 9807 [7815, 12111] | 167.76 | – | 117 | 27 / 1988 / 0 | e_grid_edge;alias_ambiguous | 1726 | True |
| TIC370960295.01_pg | B | 285.0 [284.7, 285.4] | 0.47 [0.44, 0.50] | 1.46 [1.42, 1.50] | 52 [50, 55] | 135 [133, 137] | 0.82 [0.79, 0.84] | – | – | – | 116 | 14 / 7946 / 1 | alias_ambiguous | 2491 | True |
| TIC167086201.01_gaia | G | 4563.1 [4438.8, 4648.7] | 0.88 [0.73, 0.94] | 72.98 [33.28, 125.43] | 95 [93, 99] | 38 [36, 40] | 58.95 [7.20, 269.36] | – | – | – | 115 | 6 / 5223 / 3 | e_grid_edge;alias_ambiguous | 1144 | True |
| TIC388843945.01_pg | B | 2718.9 [2473.4, 2832.4] | 0.28 [0.21, 0.36] | 10.04 [8.47, 11.88] | 88 [86, 91] | 158 [157, 161] | 0.71 [0.61, 0.86] | – | – | – | 115 | 8 / 1053 / 1 | beyond_gaia_baseline;alias_ambiguous | 1183 | True |
| TIC280206394.01_gaia | G | 1589.6 [1538.2, 1767.3] | 0.78 [0.52, 0.93] | 0.21 [0.18, 0.27] | 92 [88, 97] | 41 [38, 44] | 0.02 [0.01, 0.02] | – | – | – | 114 | – / 320 / 14 |  | 863 | True |
| TIC280206394.01_pg | B | 1772.1 [1549.6, 2245.5] | 0.61 [0.45, 0.89] | 0.24 [0.19, 0.29] | 92 [88, 97] | 42 [39, 46] | 0.02 [0.02, 0.02] | – | – | – | 114 | – / 320 / 15 |  | 516 | False |
| TIC207496824.01_pg | T | 952.3 [947.1, 957.9] | 0.91 [0.72, 0.94] | – | – | – | – | 30 [27, 45] | 0.14 | – | 112 | 221 / 3 / 2 |  | 479 | False |
| TIC284891601.01_pg | T | 145.5 [145.3, 145.7] | 0.92 [0.86, 0.94] | – | – | – | – | 105 [97, 113] | 2.71 | – | 110 | 211 / 8 / 1 | e_grid_edge | 1328 | True |
| TIC377055044.01_pg | T | 222.7 [221.8, 223.7] | 0.72 [0.55, 0.89] | – | – | – | – | 29 [26, 32] | 0.12 | – | 109 | 220 / 15 / – | alias_ambiguous | 1640 | True |
| TIC380117288.01_pg | T | 144.6 [144.1, 145.0] | 0.87 [0.56, 0.94] | – | – | – | – | 144 [116, 200] | 1.36 | – | 109 | 225 / 7 / 9 | alias_ambiguous | 684 | True |
| TIC260708271.01_pg | T | 947.5 [940.2, 960.0] | 0.94 [0.90, 0.95] | – | – | – | – | 33 [30, 35] | 0.08 | – | 109 | 196 / 1 / 1 | e_grid_edge;alias_ambiguous | 1013 | True |
| TIC191965113.01_gaia | G | 1958.4 [1786.2, 2026.3] | 0.90 [0.71, 0.94] | 0.65 [0.29, 1.15] | 100 [95, 106] | 70 [57, 80] | 0.30 [0.13, 0.54] | – | – | – | 108 | – / 414 / 0 | e_grid_edge;alias_ambiguous | 837 | True |
| TIC135244338.01_pg | T | 244.3 [243.3, 245.3] | 0.23 [0.06, 0.78] | – | – | – | – | 236 [195, 368] | 1.64 | – | 107 | 158 / – / 1 | alias_ambiguous | 1130 | True |
| TIC200282468.01_gaia | G | 4845.6 [4533.1, 5009.2] | 0.93 [0.88, 0.95] | 197.07 [100.64, 308.59] | 87 [85, 89] | 95 [81, 110] | 398.61 [52.37, 1000.00] | – | – | – | 107 | 8 / 371 / 2 | e_grid_edge;alias_ambiguous | 368 | False |
| TIC214198381.01_pg | B | 1441.5 [1408.9, 1483.4] | 0.19 [0.09, 0.27] | 0.63 [0.62, 0.65] | 95 [94, 97] | 27 [26, 28] | 0.53 [0.51, 0.56] | – | – | – | 106 | – / 2468 / 2 |  | 1998 | True |
| TIC214198381.01_gaia | G | 1446.3 [1412.5, 1486.0] | 0.20 [0.09, 0.28] | 0.63 [0.62, 0.65] | 96 [94, 97] | 27 [26, 28] | 0.53 [0.51, 0.56] | – | – | – | 106 | – / 2468 / 2 |  | 1978 | True |
| TIC301160638.01_pg | B | 82.5 [82.0, 82.6] | 0.92 [0.83, 0.94] | 0.12 [0.10, 0.14] | 90 [77, 102] | 110 [102, 119] | 0.09 [0.07, 0.11] | – | – | – | 106 | – / 201 / 13 | e_grid_edge;alias_ambiguous | 739 | True |
| TIC21827849.01_pg | B | 424.4 [421.4, 427.1] | 0.20 [0.09, 0.30] | 0.55 [0.53, 0.58] | 99 [97, 101] | 90 [88, 93] | 1.34 [1.25, 1.45] | – | – | – | 106 | 1 / 780 / – |  | 1887 | True |
| TIC349294422.01_pg | T | 555.8 [494.3, 587.8] | 0.89 [0.73, 0.94] | – | – | – | – | 65 [48, 78] | 0.17 | 951.5 [289.9, 2580.1] | 105 | 173 / 5 / 37 | alias_ambiguous | 353 | False |
| TIC254258206.01_gaia | G | 2377.8 [2245.4, 2439.0] | 0.92 [0.87, 0.94] | 11.51 [6.86, 17.06] | 81 [71, 92] | 171 [114, 34] | 10.43 [4.11, 26.22] | – | – | – | 105 | – / 647 / 1 | alias_ambiguous | 535 | False |
| TIC158329676.01_pg | T | 146.6 [146.4, 146.9] | 0.69 [0.54, 0.80] | – | – | – | – | 55 [51, 63] | 0.49 | – | 102 | 260 / – / 15 | alias_ambiguous | 1471 | True |
| TIC158272742.01_gaia | G | 3701.6 [3569.2, 3767.3] | 0.93 [0.84, 0.94] | 32.28 [18.03, 41.82] | 92 [92, 94] | 62 [55, 68] | 125.81 [25.59, 263.67] | 249 [178, 365] | 0.48 | – | 101 | 41 / 333 / 1 | e_grid_edge;alias_ambiguous | 698 | True |
| TIC301909087.01_pg | T | 1071.5 [1005.0, 1106.5] | 0.91 [0.79, 0.94] | – | – | – | – | 67046 [58605, 69610] | 1000.00 | 1029.8 [228.4, 2039.6] | 100 | 6745 / 3 / 31 | alias_ambiguous | 380 | False |
| TIC219164808.01_pg | B | 469.8 [468.7, 471.2] | 0.91 [0.80, 0.94] | 0.85 [0.60, 1.02] | 45 [29, 52] | 51 [33, 62] | 0.75 [0.50, 0.93] | – | – | – | 99 | 4 / 909 / 1 | alias_ambiguous | 1602 | True |
| TIC179034615.01_pg | B | 1651.2 [1516.1, 1830.9] | 0.22 [0.08, 0.42] | 0.29 [0.27, 0.31] | 88 [82, 94] | 87 [81, 92] | 8.82 [7.25, 11.14] | – | – | – | 98 | 1 / 354 / – |  | 1396 | True |
| TIC228760807.01_pg | T | 371.8 [368.7, 378.1] | 0.88 [0.70, 0.93] | – | – | – | – | 780 [402, 1194] | 9.07 | – | 97 | 175 / – / 0 | e_grid_edge;alias_ambiguous | 460 | False |
| TIC164375251.01_pg | T | 101.8 [101.8, 101.9] | 0.93 [0.88, 0.95] | – | – | – | – | 14 [13, 15] | 0.16 | – | 95 | 218 / 5 / 19 | e_grid_edge;alias_ambiguous | 1316 | True |
| TIC348897766.01_pg | T | 469.5 [466.1, 475.8] | 0.93 [0.89, 0.95] | – | – | – | – | 10 [9, 11] | 0.08 | – | 95 | 200 / 1 / 0 | e_grid_edge;alias_ambiguous | 492 | False |
| TIC423387084.01_gaia | G | 3155.2 [2991.2, 3222.7] | 0.93 [0.89, 0.95] | 57.90 [38.09, 73.71] | 85 [83, 86] | 114 [108, 120] | 565.07 [185.74, 1000.00] | – | – | – | 93 | 6 / 8126 / 1 | alias_ambiguous | 586 | False |
| TIC322078735.01_pg | B | 768.5 [762.5, 778.0] | 0.70 [0.54, 0.88] | 0.68 [0.60, 0.99] | 34 [24, 47] | 163 [111, 13] | 13.47 [11.27, 19.52] | – | – | – | 93 | 14 / 364 / 0 |  | 1756 | True |
| TIC188630094.01_pg | T | 132.3 [131.9, 132.8] | 0.30 [0.12, 0.49] | – | – | – | – | 76 [70, 83] | 0.70 | – | 93 | 193 / 11 / 7 | alias_ambiguous | 1837 | True |
| TIC161287859.01_pg | T | 2.9 [2.9, 2.9] | 0.27 [0.10, 0.68] | – | – | – | – | 131 [120, 141] | 339.88 | – | 92 | 198 / 14 / 0 |  | 1082 | True |
| TIC399814051.01_pg | B | 2496.5 [2395.1, 2530.3] | 0.94 [0.91, 0.95] | 1.70 [1.49, 1.88] | 38 [30, 45] | 6 [158, 27] | 0.89 [0.75, 1.01] | – | – | – | 92 | 7 / 2252 / 1 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 704 | True |
| TIC22481474.01_pg | T | 482.8 [480.8, 484.5] | 0.89 [0.64, 0.94] | 18.21 [9.40, 31.42] | 95 [91, 100] | 158 [155, 161] | 6.81 [1.81, 33.43] | 234 [188, 286] | 0.60 | – | 90 | 149 / 68 / – | alias_ambiguous | 523 | False |
| TIC23753424.01_pg | B | 136.9 [136.8, 137.1] | 0.03 [0.01, 0.07] | 0.49 [0.47, 0.50] | 29 [23, 34] | 145 [133, 157] | 0.18 [0.17, 0.18] | – | – | – | 90 | 5 / 2049 / 3 |  | 1898 | True |
| TIC255682622.01_pg | T | 518.1 [513.4, 548.2] | 0.01 [0.00, 0.15] | – | – | – | – | 32303 [24459, 38919] | 1000.00 | – | 88 | 168 / 4 / 4 | alias_ambiguous | 481 | False |
| TIC200282468.01_pg | B | 1868.2 [1632.0, 2234.7] | 0.93 [0.91, 0.95] | 4.84 [3.97, 5.93] | 61 [54, 66] | 1 [172, 19] | 0.39 [0.31, 0.47] | – | 28.74 | 136.0 [94.3, 221.6] | 88 | 0 / 2189 / 149 | e_grid_edge;alias_ambiguous | 462 | False |
| TIC228760807.01_gaia | G | 18.3 [18.3, 18.3] | 0.03 [0.01, 0.05] | – | – | – | – | – | 0.13 | 7.1 [6.9, 7.3] | 87 | 6 / – / 2047 | e_grid_edge;alias_ambiguous | 2021 | True |
| TIC452786194.01_pg | B | 1008.1 [986.0, 1028.6] | 0.76 [0.69, 0.91] | 1.77 [1.59, 2.67] | 137 [125, 142] | 64 [45, 79] | 0.66 [0.58, 1.09] | – | – | – | 87 | 3 / 3188 / 12 | e_grid_edge;alias_ambiguous | 1041 | True |
| TIC16728252.01_pg | B | 1551.6 [1538.9, 1560.5] | 0.93 [0.89, 0.95] | 1.67 [1.31, 1.92] | 64 [58, 67] | 115 [108, 120] | 5.27 [3.73, 6.55] | – | – | – | 87 | 1 / 386 / 0 |  | 1382 | True |
| TIC253781040.01_pg | B | 621.1 [620.3, 621.9] | 0.34 [0.33, 0.35] | 1.14 [1.13, 1.16] | 164 [161, 167] | 50 [40, 59] | 0.59 [0.59, 0.60] | – | – | – | 86 | 0 / 48115 / 9 | alias_ambiguous | 2025 | True |
| TIC407584737.01_pg | B | 2414.3 [2319.0, 2453.9] | 0.93 [0.88, 0.94] | 71.52 [48.52, 94.34] | 90 [87, 92] | 59 [43, 75] | 7.49 [3.61, 13.91] | – | – | – | 86 | 7 / 388 / 1 | alias_ambiguous | 927 | True |
| TIC120826084.01_pg | T | 243.1 [241.7, 244.9] | 0.84 [0.14, 0.93] | – | – | – | – | 11686 [7844, 14867] | 1000.00 | – | 85 | 437 / 1 / 2 | alias_ambiguous | 554 | False |
| TIC121119758.01_pg | T | 517.0 [510.8, 519.7] | 0.92 [0.83, 0.94] | – | – | – | – | 729 [588, 852] | 27.45 | 71.7 [28.1, 120.7] | 85 | 220 / 18 / 32 | e_grid_edge;alias_ambiguous | 784 | True |
| TIC233211759.01_pg | B | 2052.5 [1607.3, 2346.1] | 0.22 [0.06, 0.76] | 0.91 [0.81, 1.07] | 54 [39, 63] | 75 [63, 90] | 0.01 [0.01, 0.01] | – | – | – | 84 | – / 199 / 4 |  | 662 | True |
| TIC204327008.01_pg | T | 160.2 [158.2, 161.3] | 0.59 [0.42, 0.79] | – | – | – | – | 71 [52, 85] | 0.47 | – | 83 | 188 / 6 / 8 | alias_ambiguous | 519 | False |
| TIC357372327.01_pg | T | 749.2 [739.5, 756.7] | 0.94 [0.91, 0.95] | – | – | – | – | 29 [24, 139] | 0.15 | – | 83 | 173 / 4 / 6 | e_grid_edge;alias_ambiguous | 334 | False |
| TIC32050581.01_pg | T | 192.9 [192.4, 193.4] | 0.92 [0.84, 0.94] | – | – | – | – | 173 [155, 189] | 1.16 | – | 82 | 134 / 14 / 5 | e_grid_edge | 921 | True |
| TIC140066660.01_pg | T | 16.4 [16.4, 16.4] | 0.48 [0.18, 0.85] | – | – | – | – | 5112 [4631, 5651] | 1000.00 | – | 81 | 151 / 8 / 9 | gaia_acceleration;alias_ambiguous | 1619 | True |
| TIC427385758.01_pg | B | 1064.8 [1045.2, 1084.3] | 0.92 [0.83, 0.94] | 1.00 [0.76, 1.33] | 92 [87, 96] | 33 [30, 37] | 2.51 [1.79, 3.71] | – | – | – | 81 | 3 / 549 / 4 |  | 976 | True |
| TIC75352949.01_pg | T | 93.3 [93.1, 93.8] | 0.43 [0.20, 0.83] | – | – | – | – | 172 [115, 222] | 2.18 | – | 81 | 137 / – / 16 | alias_ambiguous | 941 | True |
| TIC308751185.01_gaia | G | 3355.1 [3091.8, 3506.7] | 0.77 [0.64, 0.91] | 2.81 [2.28, 4.37] | 56 [46, 67] | 58 [52, 62] | 1.51 [1.14, 2.75] | 1940 [1226, 2897] | 2.88 | – | 80 | 30 / 2454 / 4 | alias_ambiguous | 1516 | True |
| TIC164674435.01_pg | B | 2955.7 [2822.7, 3017.1] | 0.93 [0.88, 0.95] | 246.02 [149.36, 337.39] | 87 [85, 88] | 125 [118, 132] | 295.41 [76.80, 765.51] | – | – | – | 79 | 4 / 212 / 13 | beyond_gaia_baseline;alias_ambiguous | 512 | False |
| TIC409900613.01_pg | B | 104.1 [104.0, 104.3] | 0.12 [0.04, 0.22] | 0.78 [0.75, 0.82] | 100 [98, 102] | 125 [123, 127] | 0.10 [0.09, 0.10] | – | – | – | 79 | 2 / 738 / – |  | 1969 | True |
| TIC117516791.01_pg | B | 3368.6 [3139.9, 3492.2] | 0.92 [0.85, 0.94] | 2.26 [0.91, 4.70] | 92 [86, 101] | 117 [81, 154] | 0.88 [0.32, 2.32] | – | – | – | 79 | – / 83 / 5 | longer_than_data;e_grid_edge;beyond_gaia_baseline;gaia_acceleration | 416 | False |
| TIC274700641.01_pg | B | 1030.3 [1016.8, 1043.6] | 0.28 [0.18, 0.37] | 0.77 [0.72, 0.83] | 96 [93, 99] | 51 [49, 54] | 0.78 [0.71, 0.87] | – | – | – | 78 | 1 / 1546 / 5 | alias_ambiguous | 2074 | True |
| TIC230050959.01_pg | B | 3750.5 [3520.0, 3853.9] | 0.93 [0.86, 0.94] | 45.59 [24.19, 70.49] | 95 [93, 99] | 82 [60, 106] | 393.42 [61.26, 1000.00] | – | – | – | 78 | – / 72 / 1 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 507 | False |
| TIC441794509.01_pg | B | 3261.3 [3106.3, 3335.2] | 0.93 [0.88, 0.94] | 1.90 [1.03, 3.10] | 97 [79, 111] | 39 [177, 88] | 0.83 [0.40, 1.58] | – | – | – | 78 | 17 / 137 / 1 | beyond_gaia_baseline;gaia_acceleration | 555 | False |
| TIC287174076.01_pg | T | 192.3 [191.5, 193.4] | 0.13 [0.04, 0.30] | – | – | – | – | 102 [76, 127] | 0.52 | – | 77 | 125 / – / 2 | alias_ambiguous | 1322 | True |
| TIC326815804.01_pg | B | 512.9 [510.0, 516.0] | 0.07 [0.02, 0.14] | 0.26 [0.25, 0.27] | 81 [79, 83] | 113 [111, 115] | 4.31 [4.07, 4.55] | – | – | – | 76 | 2 / 665 / – |  | 1739 | True |
| TIC85585153.01_pg | T | 421.2 [406.6, 432.4] | 0.93 [0.87, 0.94] | – | – | – | – | 65 [18, 90] | 0.36 | – | 76 | 163 / 18 / 3 | e_grid_edge;alias_ambiguous | 317 | False |
| TIC327121759.01_gaia | G | 2369.4 [2295.8, 2403.7] | 0.93 [0.88, 0.95] | 2.10 [1.36, 2.90] | 99 [96, 104] | 6 [177, 22] | 1.17 [0.68, 1.79] | – | – | – | 76 | 3 / 292 / 2 | gaia_scan_alias;alias_ambiguous | 780 | True |
| TIC407584737.01_gaia | G | 1976.3 [1743.0, 2020.4] | 0.63 [0.11, 0.94] | 5.84 [3.92, 37.12] | 91 [85, 101] | 53 [45, 75] | 0.26 [0.18, 2.67] | – | – | – | 76 | 10 / 330 / 1 | alias_ambiguous | 406 | False |
| TIC23139612.01_pg | T | 18.7 [18.6, 18.8] | 0.64 [0.47, 0.84] | – | – | – | – | 9 [9, 10] | 0.23 | – | 75 | 297 / 15 / 1 | e_grid_edge;alias_ambiguous | 1337 | True |
| TIC196433833.01_pg | B | 332.9 [330.0, 336.9] | 0.92 [0.79, 0.94] | 0.51 [0.36, 0.70] | 98 [92, 105] | 95 [87, 102] | 0.18 [0.12, 0.25] | – | – | – | 75 | – / 118 / 21 | e_grid_edge;alias_ambiguous | 734 | True |
| TIC126637765.01_pg | T | 110.7 [110.5, 110.9] | 0.92 [0.81, 0.94] | – | – | – | – | 236 [175, 294] | 4.48 | – | 74 | 152 / 7 / 2 | alias_ambiguous | 478 | False |
| TIC25195864.01_pg | T | 6.4 [6.4, 6.4] | 0.22 [0.08, 0.41] | – | – | – | – | 16 [15, 17] | 1.24 | – | 72 | 198 / 7 / 1 |  | 1990 | True |
| TIC270665642.01_pg | T | 209.1 [208.2, 210.1] | 0.68 [0.57, 0.83] | – | – | – | – | 86 [78, 97] | 0.92 | – | 71 | 156 / 9 / 4 | alias_ambiguous | 1678 | True |
| TIC115771549.01_gaia | G | 50.8 [50.7, 50.8] | 0.73 [0.47, 0.91] | – | – | – | – | – | 1.13 | 43.2 [26.1, 113.3] | 71 | – / – / 426 | nan | 1206 | True |
| TIC301741193.01_pg | B | 3732.0 [3527.9, 3860.3] | 0.92 [0.87, 0.94] | 4.07 [2.22, 6.54] | 87 [83, 91] | 1 [151, 29] | 0.25 [0.13, 0.43] | – | – | – | 71 | – / 124 / 0 | longer_than_data;beyond_gaia_baseline;gaia_acceleration | 454 | False |
| TIC233233639.01_pg | T | 694.2 [682.7, 709.0] | 0.88 [0.70, 0.94] | – | – | – | – | 22 [20, 25] | 0.08 | – | 70 | 155 / 2 / 2 | gaia_acceleration;alias_ambiguous | 1283 | True |
| TIC2236015.01_gaia | G | 2358.5 [2289.5, 2392.1] | 0.93 [0.86, 0.95] | 7.44 [4.55, 9.83] | 86 [83, 88] | 150 [140, 162] | 1.00 [0.58, 1.35] | – | – | – | 70 | 2 / 403 / 1 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 862 | True |
| TIC374265995.01_pg | T | 67.1 [67.0, 67.2] | 0.19 [0.06, 0.36] | – | – | – | – | 17 [15, 18] | 0.17 | – | 70 | 198 / 8 / 5 | alias_ambiguous | 1575 | True |
| TIC254258206.01_pg | B | 41.0 [40.9, 41.0] | 0.91 [0.76, 0.94] | 1.65 [1.11, 2.42] | 101 [89, 132] | 147 [139, 162] | 190.91 [54.81, 557.09] | – | – | – | 70 | – / 684 / 1 | alias_ambiguous | 591 | False |
| TIC198109209.01_gaia | G | 2292.8 [2237.2, 2330.5] | 0.83 [0.73, 0.92] | 1.22 [0.99, 1.68] | 93 [91, 95] | 76 [73, 78] | 0.41 [0.33, 0.60] | – | – | – | 69 | 7 / 1256 / 1 | alias_ambiguous | 923 | True |
| TIC396201681.01_pg | T | 2152.9 [1826.0, 2342.1] | 0.85 [0.46, 0.93] | – | – | – | – | 394 [300, 501] | 0.82 | – | 69 | 129 / – / 5 | alias_ambiguous | 681 | True |
| TIC136879755.01_pg | T | 718.9 [710.5, 726.1] | 0.93 [0.88, 0.94] | – | – | – | – | 40 [31, 48] | 0.06 | 159.6 [98.7, 270.6] | 69 | 138 / 7 / 48 | e_grid_edge;alias_ambiguous | 1114 | True |
| TIC144440290.01_pg | B | 469.3 [455.8, 476.9] | 0.79 [0.42, 0.93] | 0.54 [0.39, 0.83] | 94 [88, 100] | 62 [55, 70] | 0.06 [0.04, 0.09] | – | – | – | 68 | – / 143 / 1 |  | 562 | False |
| TIC291651765.01_pg | B | 3280.6 [3043.2, 3377.2] | 0.92 [0.87, 0.94] | 1.66 [0.78, 3.32] | 93 [84, 101] | 50 [26, 75] | 0.06 [0.03, 0.12] | – | – | – | 68 | 4 / 157 / 6 | beyond_gaia_baseline;gaia_acceleration | 343 | False |
| TIC57232909.01_pg | B | 100.2 [99.8, 100.6] | 0.92 [0.80, 0.94] | 3.10 [2.07, 3.86] | 71 [63, 75] | 153 [144, 161] | 2.62 [1.46, 3.69] | – | – | – | 67 | 8 / 301 / 0 | e_grid_edge;alias_ambiguous | 648 | True |
| TIC36729364.01_pg | B | 760.8 [749.3, 773.7] | 0.53 [0.45, 0.61] | 0.89 [0.87, 0.94] | 86 [85, 87] | 33 [32, 34] | 0.34 [0.32, 0.36] | – | – | – | 67 | 3 / 4892 / 7 | alias_ambiguous | 973 | True |
| TIC233043818.01_pg | T | 32.9 [32.9, 32.9] | 0.53 [0.40, 0.65] | – | – | – | – | 10 [10, 11] | 0.19 | – | 67 | 228 / 5 / 3 | alias_ambiguous | 1940 | True |
| TIC303909865.01_pg | B | 3757.4 [3572.4, 3857.5] | 0.93 [0.89, 0.95] | 2.59 [1.35, 4.50] | 84 [75, 95] | 38 [161, 94] | 0.10 [0.05, 0.18] | – | – | – | 66 | 9 / 132 / 13 | beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | 476 | False |
| TIC165618747.01_gaia | G | 634.2 [630.8, 636.7] | 0.87 [0.74, 0.93] | 0.70 [0.61, 0.79] | 45 [36, 52] | 174 [165, 16] | 0.86 [0.73, 1.01] | – | – | – | 65 | 5 / 702 / 9 | e_grid_edge;alias_ambiguous | 1634 | True |
| TIC376606423.01_pg | B | 22.6 [22.6, 22.6] | 0.12 [0.10, 0.14] | – | – | – | – | – | 0.59 | 24.4 [23.9, 24.8] | 64 | 0 / – / 4715 |  | 2170 | True |
| TIC114819301.01_pg | B | 198.2 [194.9, 200.7] | 0.90 [0.78, 0.94] | 3.37 [2.36, 4.63] | 92 [87, 96] | 49 [43, 55] | 0.87 [0.52, 1.44] | – | – | – | 64 | – / 117 / 8 | gaia_acceleration | 533 | False |
| TIC458199516.01_pg | B | 2428.5 [2046.7, 2829.7] | 0.21 [0.07, 0.33] | – | – | – | – | – | 0.22 | 3.6 [3.3, 3.9] | 64 | – / 3 / 195 | longer_than_data;beyond_gaia_baseline | 1386 | True |
| TIC67686223.01_gaia | G | 929.1 [926.0, 932.2] | 0.14 [0.12, 0.17] | 1.32 [1.30, 1.35] | 19 [15, 23] | 11 [171, 29] | 0.39 [0.38, 0.40] | – | – | – | 63 | 10 / 11854 / 1 | alias_ambiguous | 1654 | True |
| TIC441732151.01_gaia | G | 516.9 [515.4, 518.7] | 0.12 [0.05, 0.18] | 0.80 [0.78, 0.83] | 49 [47, 52] | 144 [140, 146] | 0.19 [0.18, 0.20] | – | – | – | 62 | 2 / 1641 / 4 | alias_ambiguous | 1913 | True |
| TIC138171285.01_pg | B | 381.1 [377.3, 384.8] | 0.91 [0.75, 0.94] | 0.20 [0.16, 0.28] | 68 [50, 86] | 106 [67, 126] | 0.21 [0.16, 0.29] | – | 0.34 | 14.0 [6.1, 24.4] | 62 | – / 92 / 32 | e_grid_edge;alias_ambiguous | 404 | False |
| TIC328350926.01_pg | B | 24.8 [24.8, 24.8] | 0.93 [0.88, 0.94] | 3.00 [2.72, 3.36] | 79 [74, 84] | 62 [58, 66] | 6.84 [5.52, 8.85] | – | – | – | 62 | 0 / 387 / 3 | e_grid_edge;alias_ambiguous | 1258 | True |
| TIC198109209.01_pg | B | 1880.6 [1737.2, 2028.6] | 0.81 [0.65, 0.91] | 1.06 [0.81, 1.56] | 93 [91, 95] | 75 [72, 78] | 0.41 [0.31, 0.63] | – | – | – | 61 | 8 / 1235 / 1 | alias_ambiguous | 1455 | True |
| TIC156215585.01_pg | B | 18.3 [18.3, 18.3] | 0.88 [0.70, 0.94] | 1.53 [1.23, 1.92] | 89 [84, 95] | 52 [46, 58] | 44.01 [25.17, 81.68] | – | – | – | 60 | 0 / 327 / 1 | alias_ambiguous | 955 | True |
| TIC445181450.01_pg | T | 558.1 [550.6, 565.8] | 0.91 [0.79, 0.94] | – | – | – | – | 2623 [1858, 3567] | 98.51 | 73.0 [36.4, 187.9] | 60 | 492 / 8 / 49 | e_grid_edge;gaia_acceleration;alias_ambiguous | 832 | True |
| TIC153834085.01_gaia | G | 39.7 [39.7, 39.7] | 0.73 [0.72, 0.74] | 0.08 [0.07, 0.09] | 94 [87, 100] | 38 [30, 48] | 0.07 [0.06, 0.08] | – | 0.87 | 44.0 [43.1, 44.9] | 60 | 1 / 32 / 2677 |  | 2463 | True |
| TIC352979549.01_pg | T | 984.2 [958.8, 1109.0] | 0.92 [0.82, 0.94] | – | – | – | – | 4 [3, 6] | 0.02 | 46.6 [23.6, 112.5] | 60 | 143 / 2 / 30 |  | 473 | False |
| TIC270622440.01_pg | B | 20.2 [20.2, 20.2] | 0.61 [0.20, 0.91] | 0.26 [0.21, 0.46] | 38 [27, 50] | 77 [24, 119] | 1.73 [1.34, 3.42] | – | – | – | 59 | 1 / 385 / 7 |  | 1319 | True |
| TIC24935204.01_pg | B | 2638.3 [2487.5, 2707.1] | 0.92 [0.87, 0.94] | 1.34 [0.56, 2.56] | 91 [84, 104] | 21 [166, 59] | 0.16 [0.07, 0.33] | – | – | – | 59 | – / 51 / 1 | longer_than_data;e_grid_edge;beyond_gaia_baseline | 436 | False |
| TIC279254042.01_gaia | G | 126.6 [126.4, 126.7] | 0.11 [0.03, 0.21] | 0.29 [0.27, 0.30] | 129 [124, 134] | 45 [40, 51] | 0.13 [0.13, 0.14] | – | – | – | 59 | 2 / 978 / 1 | alias_ambiguous | 1885 | True |
| TIC365034219.01_pg | T | 319.8 [315.0, 325.3] | 0.44 [0.19, 0.62] | – | – | – | – | 118 [102, 135] | 0.51 | – | 58 | 131 / 10 / 10 | alias_ambiguous | 907 | True |
| TIC260703820.01_pg | B | 194.7 [193.5, 220.5] | 0.92 [0.86, 0.94] | 2.18 [1.60, 3.17] | 103 [76, 124] | 67 [49, 88] | 1.04 [0.67, 1.74] | – | – | – | 58 | – / 80 / 16 | e_grid_edge;gaia_acceleration;alias_ambiguous | 408 | False |
| TIC143350469.01_pg | T | 770.8 [632.1, 814.3] | 0.92 [0.84, 0.94] | – | – | – | – | 41 [29, 60] | 0.12 | – | 58 | 124 / 10 / 0 | e_grid_edge;alias_ambiguous | 400 | False |
| TIC166606391.01_pg | T | 76.9 [76.8, 77.1] | 0.38 [0.09, 0.82] | – | – | – | – | 285 [258, 325] | 7.14 | – | 57 | 235 / 13 / – | alias_ambiguous | 1614 | True |
| TIC258923466.01_pg | T | 543.5 [537.1, 549.9] | 0.93 [0.90, 0.95] | – | – | – | – | 84 [77, 92] | 0.60 | – | 56 | 140 / 5 / 1 | e_grid_edge;gaia_acceleration | 788 | True |
| TIC265274458.01_pg | B | 57.5 [57.4, 57.6] | 0.15 [0.04, 0.29] | 0.13 [0.12, 0.14] | 88 [85, 91] | 105 [102, 108] | 0.98 [0.90, 1.07] | – | – | – | 55 | 6 / 296 / 10 |  | 1645 | True |
| TIC38125059.01_pg | B | 48.3 [48.1, 48.3] | 0.91 [0.78, 0.94] | 3.67 [2.50, 4.67] | 85 [72, 90] | 152 [140, 160] | 1.48 [0.89, 2.11] | – | – | – | 55 | – / 111 / 8 | e_grid_edge;gaia_acceleration;alias_ambiguous | 491 | False |
| TIC135085261.01_pg | B | 27.2 [27.1, 27.2] | 0.92 [0.85, 0.94] | 2.06 [1.76, 2.47] | 67 [56, 76] | 110 [93, 123] | 5.98 [4.33, 8.91] | – | – | – | 53 | – / 163 / 7 | e_grid_edge;gaia_acceleration | 1180 | True |
| TIC71847068.01_pg | B | 363.1 [361.2, 364.5] | 0.12 [0.04, 0.18] | – | – | – | – | – | 227.88 | 182.4 [168.6, 198.7] | 53 | 2 / – / 288 |  | 1767 | True |
| TIC57963765.01_gaia | G | 789.4 [783.9, 796.1] | 0.85 [0.23, 0.94] | 1.14 [0.66, 1.43] | 83 [80, 85] | 49 [47, 52] | 0.50 [0.27, 0.65] | – | – | – | 53 | 6 / 897 / 0 | p1_harmonic;e_grid_edge;alias_ambiguous | 675 | True |
| TIC199688472.01_pg | B | 1450.1 [1423.9, 1478.8] | 0.32 [0.27, 0.36] | – | – | – | – | – | 0.60 | 6.6 [6.3, 6.9] | 52 | 1 / – / 879 | alias_ambiguous | 2028 | True |
| TIC197735761.01_gaia | G | 2108.4 [1912.2, 2165.8] | 0.93 [0.87, 0.94] | 0.51 [0.33, 1.22] | 99 [92, 109] | 51 [24, 74] | 0.26 [0.16, 0.65] | 223 [132, 396] | 0.39 | – | 52 | 57 / 172 / 4 | alias_ambiguous | 342 | False |
| TIC53997651.01_pg | T | 147.0 [146.7, 147.3] | 0.92 [0.81, 0.94] | – | – | – | – | 207 [147, 244] | 3.10 | – | 51 | 184 / 1 / 1 | alias_ambiguous | 360 | False |
| TIC132448273.01_pg | T | 105.5 [105.1, 105.9] | 0.92 [0.83, 0.94] | – | – | – | – | 2448 [2224, 2700] | 1000.00 | – | 51 | 214 / 20 / 7 | e_grid_edge;alias_ambiguous | 533 | False |
| TIC167692491.01_pg | T | 3018.5 [2878.9, 3100.0] | 0.93 [0.89, 0.95] | – | – | – | – | 29 [22, 37] | 0.05 | – | 51 | 112 / 2 / 4 | e_grid_edge;beyond_gaia_baseline | 994 | True |
| TIC319606464.01_pg | B | 298.0 [296.8, 298.9] | 0.52 [0.37, 0.65] | 0.51 [0.45, 0.58] | 96 [94, 98] | 112 [109, 114] | 1.02 [0.87, 1.24] | – | – | – | 50 | 1 / 419 / – |  | 2182 | True |
| TIC423530755.01_pg | T | 243.4 [241.4, 244.8] | 0.93 [0.86, 0.95] | – | – | – | – | 207 [164, 268] | 2.31 | – | 50 | 324 / 8 / 1 | e_grid_edge;alias_ambiguous | 420 | False |
| TIC353894978.01_pg | T | 311.8 [310.3, 313.5] | 0.91 [0.78, 0.94] | – | – | – | – | 14 [13, 15] | 0.13 | – | 50 | 133 / 12 / 0 | e_grid_edge;alias_ambiguous | 996 | True |
| TIC307990280.01_pg | T | 1795.4 [1619.7, 1890.7] | 0.93 [0.87, 0.95] | – | – | – | – | 1383 [1201, 1711] | 8.78 | – | 49 | 103 / 2 / 6 | e_grid_edge | 521 | False |
| TIC425206121.01_gaia | G | 381.3 [368.9, 394.5] | 0.91 [0.81, 0.94] | 2.99 [1.75, 5.86] | 86 [68, 99] | 136 [87, 164] | 2.70 [1.34, 5.95] | – | 6.21 | 86.5 [19.5, 304.7] | 49 | – / 25 / 25341 | e_grid_edge;alias_ambiguous | 332 | False |
| TIC376023519.01_pg | T | 712.2 [700.5, 758.9] | 0.87 [0.34, 0.94] | – | – | – | – | 74 [58, 139] | 0.14 | – | 49 | 115 / 5 / 17 | alias_ambiguous | 484 | False |
| TIC165976940.01_pg | B | 42.5 [42.4, 42.5] | 0.91 [0.86, 0.94] | 0.27 [0.22, 0.33] | 98 [95, 102] | 137 [132, 143] | 0.10 [0.08, 0.12] | – | – | – | 48 | – / 120 / 17 | e_grid_edge | 1429 | True |
| TIC365069916.01_pg | B | 48.1 [48.0, 48.3] | 0.91 [0.80, 0.94] | 1.22 [0.88, 1.71] | 98 [92, 107] | 172 [166, 179] | 25.09 [11.46, 65.16] | – | – | – | 48 | – / 149 / 0 | e_grid_edge;alias_ambiguous | 497 | False |
| TIC252914221.01_pg | B | 3771.1 [3576.0, 3861.4] | 0.92 [0.87, 0.94] | – | – | – | – | – | – | – | 47 | – / 13 / 14 | longer_than_data;beyond_gaia_baseline;alias_ambiguous | 547 | False |
| TIC138333980.01_pg | B | 326.5 [324.5, 328.9] | 0.92 [0.86, 0.94] | 0.66 [0.54, 0.81] | 80 [74, 84] | 94 [89, 100] | 0.08 [0.06, 0.10] | – | – | – | 47 | – / 89 / 20 | e_grid_edge | 1229 | True |
| TIC141148940.01_pg | T | 228.4 [227.4, 233.4] | 0.90 [0.77, 0.94] | – | – | – | – | 316 [185, 485] | 3.87 | 76.7 [36.9, 164.8] | 47 | 58 / – / 52 | alias_ambiguous | 524 | False |
| TIC22221233.01_pg | T | 149.3 [146.2, 149.9] | 0.93 [0.90, 0.95] | – | – | – | – | 4627 [4158, 5074] | 1000.00 | – | 46 | 162 / 3 / 12 | e_grid_edge;alias_ambiguous | 352 | False |
| TIC380117288.01_gaia | G | 98.5 [98.3, 98.7] | 0.92 [0.87, 0.94] | – | – | – | – | 93 [84, 102] | 1.07 | – | 46 | 131 / 5 / 11 | alias_ambiguous | 517 | False |
| TIC197887879.01_pg | B | 257.7 [254.8, 259.8] | 0.92 [0.86, 0.94] | 0.31 [0.23, 0.39] | 74 [68, 79] | 113 [104, 121] | 0.21 [0.15, 0.27] | – | 0.87 | 34.1 [21.9, 61.6] | 46 | – / 78 / 27 | e_grid_edge | 679 | True |
| TIC437242640.01_pg | B | 3716.0 [3459.6, 3860.8] | 0.93 [0.88, 0.95] | 11.14 [7.25, 14.81] | 93 [92, 94] | 35 [26, 44] | 0.55 [0.35, 0.78] | – | – | – | 46 | 2 / 160 / 3 | beyond_gaia_baseline;gaia_acceleration | 458 | False |
| TIC198410119.01_pg | T | 311.9 [310.2, 313.4] | 0.46 [0.16, 0.75] | – | – | – | – | 43 [39, 47] | 0.15 | – | 45 | 136 / 2 / 0 | alias_ambiguous | 1712 | True |
| TIC456905229.01_pg | T | 170.2 [168.5, 171.7] | 0.41 [0.09, 0.91] | – | – | – | – | 43 [36, 52] | 0.29 | – | 45 | 82 / – / 22 | alias_ambiguous | 702 | True |
| TIC142262969.01_pg | B | 161.7 [161.1, 162.4] | 0.91 [0.79, 0.94] | 0.15 [0.11, 0.22] | 96 [89, 105] | 95 [82, 109] | 0.23 [0.16, 0.34] | – | 21.70 | 237.1 [96.5, 443.8] | 45 | – / 54 / 125 | e_grid_edge;gaia_acceleration;alias_ambiguous | 666 | True |
| TIC421714420.01_pg | B | 254.1 [253.1, 257.1] | 0.86 [0.40, 0.94] | 7.98 [5.63, 12.31] | 91 [86, 102] | 72 [68, 82] | 100.91 [30.05, 409.81] | – | – | – | 44 | – / 81 / 0 |  | 443 | False |
| TIC290170195.01_pg | B | 4.0 [4.0, 4.0] | 0.88 [0.34, 0.94] | 5.90 [3.61, 8.78] | 70 [61, 77] | 87 [73, 106] | 1000.00 [1000.00, 1000.00] | – | 0.21 | 28.9 [9.8, 135.0] | 44 | – / 55 / 55 | alias_ambiguous | 366 | False |
| TIC270517432.01_pg | B | 228.9 [227.9, 229.8] | 0.92 [0.86, 0.94] | 0.24 [0.18, 0.30] | 105 [100, 113] | 56 [49, 65] | 0.62 [0.44, 0.83] | – | – | – | 44 | – / 85 / 17 | e_grid_edge | 1381 | True |
| TIC455790537.01_gaia | G | 615.4 [606.5, 623.3] | 0.30 [0.12, 0.50] | 0.21 [0.20, 0.24] | 90 [87, 93] | 147 [143, 150] | 0.53 [0.48, 0.59] | – | – | – | 44 | 23 / 203 / 1 | e_grid_edge;alias_ambiguous | 1825 | True |
| TIC236327696.01_pg | T | 153.3 [152.5, 153.9] | 0.23 [0.08, 0.38] | – | – | – | – | 172 [135, 222] | 1.55 | – | 44 | 121 / 19 / 6 | alias_ambiguous | 1341 | True |
| TIC247145147.01_pg | T | 255.1 [240.3, 258.1] | 0.88 [0.63, 0.94] | – | – | – | – | 352 [302, 414] | 9.57 | – | 44 | 276 / – / 1 | e_grid_edge;alias_ambiguous | 428 | False |
| TIC445133704.01_pg | T | 504.0 [471.2, 515.7] | 0.39 [0.28, 0.62] | – | – | – | – | 470 [307, 679] | 2.08 | – | 44 | 107 / 6 / 10 | alias_ambiguous | 365 | False |
| TIC54018297.01_gaia | G | 2286.4 [2157.3, 2343.2] | 0.92 [0.77, 0.94] | 1.01 [0.63, 2.02] | 96 [90, 106] | 20 [8, 30] | 0.18 [0.12, 0.37] | – | – | – | 43 | 4 / 221 / 6 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 499 | False |
| TIC458842028.01_pg | B | 1178.6 [1149.1, 1332.3] | 0.80 [0.45, 0.93] | 0.13 [0.11, 0.17] | 87 [80, 93] | 25 [19, 30] | 0.04 [0.03, 0.05] | – | – | – | 43 | 1 / 167 / 1 |  | 444 | False |
| TIC320913313.01_pg | B | 51.0 [51.0, 51.1] | 0.93 [0.88, 0.95] | 2.00 [1.57, 2.33] | 91 [90, 93] | 57 [54, 60] | 33.85 [17.99, 50.33] | – | – | – | 43 | 1 / 146 / 0 | e_grid_edge;gaia_acceleration;alias_ambiguous | 874 | True |
| TIC1400770435.01_pg | B | 99.5 [99.3, 99.8] | 0.38 [0.25, 0.53] | 1.93 [1.71, 2.20] | 38 [31, 45] | 163 [151, 178] | 1.22 [1.04, 1.47] | – | – | – | 43 | 1 / 200 / 3 | gaia_acceleration;alias_ambiguous | 1554 | True |
| TIC445921773.01_pg | B | 13.5 [13.4, 13.5] | 0.92 [0.84, 0.94] | 0.56 [0.40, 0.69] | 84 [80, 87] | 110 [105, 117] | 1.20 [0.77, 1.62] | – | – | – | 43 | 1 / 191 / 18 | e_grid_edge;alias_ambiguous | 457 | False |
| TIC219403686.01_pg | B | 1130.9 [1103.6, 1165.9] | 0.35 [0.27, 0.42] | – | – | – | – | – | 0.43 | 5.4 [4.9, 5.8] | 43 | 5 / – / 269 |  | 2215 | True |
| TIC8669966.01_pg | B | 1138.5 [1086.0, 1207.4] | 0.92 [0.86, 0.94] | 1.49 [1.04, 1.84] | 67 [56, 74] | 87 [65, 103] | 0.25 [0.18, 0.31] | – | – | – | 43 | 0 / 273 / 7 | e_grid_edge;alias_ambiguous | 482 | False |
| TIC29778064.01_gaia | G | 2664.8 [1845.1, 2756.9] | 0.94 [0.92, 0.95] | 0.33 [0.25, 0.45] | 81 [76, 87] | 49 [38, 62] | 0.04 [0.03, 0.06] | 50 [26, 63] | 0.10 | – | 42 | 76 / 57 / 17 | alias_ambiguous | 412 | False |
| TIC389525208.01_pg | B | 41.8 [41.8, 41.9] | 0.91 [0.76, 0.94] | 3.07 [2.16, 4.25] | 85 [79, 89] | 71 [65, 78] | 117.25 [43.35, 302.33] | – | – | – | 42 | – / 87 / 6 | e_grid_edge;alias_ambiguous | 1011 | True |
| TIC38589392.01_pg | T | 288.3 [285.1, 292.6] | 0.94 [0.91, 0.95] | – | – | – | – | 29 [25, 102] | 0.34 | – | 41 | 133 / 15 / 1 | e_grid_edge;alias_ambiguous | 609 | False |
| TIC219882262.01_pg | T | 819.5 [801.9, 834.4] | 0.86 [0.58, 0.94] | – | – | – | – | 308 [252, 367] | 0.91 | – | 41 | 115 / 2 / 1 | alias_ambiguous | 789 | True |
| TIC160697480.01_gaia | G | 352.2 [345.9, 360.9] | 0.73 [0.24, 0.92] | 0.69 [0.51, 1.15] | 73 [66, 79] | 163 [132, 48] | 0.89 [0.62, 1.77] | – | – | – | 41 | – / 1271 / – | nan | 423 | False |
| TIC425206121.01_pg | B | 110.8 [107.4, 116.3] | 0.91 [0.72, 0.94] | – | – | – | – | – | 1.35 | 54.8 [10.9, 273.5] | 41 | – / 22 / 592642 | e_grid_edge;alias_ambiguous | 326 | False |
| TIC120362128.01_pg | T | 51.3 [51.3, 51.4] | 0.42 [0.18, 0.64] | – | – | – | – | 815 [734, 894] | 267.49 | – | 40 | 116 / – / 0 | alias_ambiguous | 1721 | True |
| TIC47352608.01_pg | T | 193.8 [193.0, 194.8] | 0.92 [0.84, 0.94] | – | – | – | – | 91 [79, 102] | 0.53 | – | 40 | 98 / 5 / 8 | alias_ambiguous | 635 | False |
| TIC386431674.01_pg | B | 160.2 [158.7, 161.3] | 0.91 [0.78, 0.94] | 1.92 [1.29, 2.67] | 92 [87, 101] | 127 [120, 134] | 5.53 [2.78, 11.50] | – | – | – | 40 | – / 56 / 0 | e_grid_edge;gaia_acceleration;alias_ambiguous | 550 | False |
| TIC157273321.01_pg | B | 100.2 [100.0, 100.5] | 0.12 [0.03, 0.25] | 2.72 [2.47, 2.95] | 61 [55, 66] | 56 [49, 63] | 6.69 [5.76, 7.73] | – | – | – | 39 | 0 / 200 / 4 | gaia_acceleration | 1812 | True |
| TIC311183180.01_pg | B | 147.5 [146.5, 147.9] | 0.90 [0.71, 0.94] | 7.25 [4.46, 10.78] | 92 [90, 94] | 29 [28, 31] | 1.67 [0.84, 3.31] | – | – | – | 39 | – / 549 / 5 | alias_ambiguous | 455 | False |
| TIC177417406.01_pg | B | 25.0 [25.0, 25.0] | 0.60 [0.36, 0.89] | 4.27 [3.59, 6.97] | 116 [107, 126] | 50 [42, 58] | 1000.00 [1000.00, 1000.00] | – | – | – | 39 | 0 / 144 / 10 | alias_ambiguous | 1593 | True |
| TIC293954660.01_pg | T | 429.6 [425.8, 435.2] | 0.93 [0.86, 0.94] | – | – | – | – | 24 [18, 30] | 0.11 | – | 39 | 137 / 20 / – | e_grid_edge;alias_ambiguous | 541 | False |
| TIC316582319.01_gaia | G | 1176.7 [1141.4, 1219.9] | 0.41 [0.29, 0.59] | 0.30 [0.27, 0.34] | 35 [24, 46] | 139 [86, 1] | 0.26 [0.23, 0.30] | – | – | – | 38 | 3 / 457 / 5 | alias_ambiguous | 1293 | True |
| TIC186337556.01_pg | B | 16.8 [16.8, 16.8] | 0.92 [0.80, 0.94] | 0.52 [0.35, 0.70] | 89 [85, 95] | 73 [65, 80] | 1.05 [0.67, 1.54] | – | – | – | 37 | – / 107 / 2 | e_grid_edge;gaia_acceleration;alias_ambiguous | 631 | False |
| TIC138857475.01_pg | B | 70.3 [70.1, 70.4] | 0.93 [0.90, 0.94] | 0.13 [0.11, 0.15] | 84 [69, 101] | 33 [18, 45] | 0.16 [0.14, 0.19] | – | 0.25 | 18.0 [14.1, 26.5] | 37 | – / 66 / 58 | e_grid_edge | 866 | True |
| TIC58018570.01_pg | B | 10.4 [10.3, 10.4] | 0.94 [0.91, 0.95] | 8.85 [5.89, 10.92] | 87 [83, 91] | 101 [91, 110] | 634.78 [216.50, 1000.00] | – | 0.02 | 4.4 [3.4, 5.9] | 36 | 2 / 73 / 131 | alias_ambiguous | 498 | False |
| TIC382069441.01_pg | T | 1078.0 [1040.3, 1095.5] | 0.88 [0.55, 0.94] | – | – | – | – | 22570 [19838, 25723] | 1000.00 | – | 36 | 113 / 5 / 0 |  | 520 | False |
| TIC16805617.01_pg | B | 45.2 [45.1, 45.3] | 0.67 [0.16, 0.92] | 0.28 [0.23, 0.45] | 93 [88, 101] | 60 [51, 68] | 0.04 [0.03, 0.06] | – | – | – | 35 | – / 99 / 1 | alias_ambiguous | 677 | True |
| TIC162035117.01_pg | B | 200.5 [198.9, 201.7] | 0.88 [0.72, 0.94] | 0.27 [0.20, 0.38] | 71 [56, 81] | 161 [148, 174] | 0.08 [0.06, 0.11] | – | – | – | 35 | – / 64 / 6 | e_grid_edge | 702 | True |
| TIC308457026.01_pg | T | 24.2 [24.2, 24.2] | 0.64 [0.41, 0.91] | – | – | – | – | 8 [7, 9] | 0.21 | – | 35 | 136 / 4 / 22 | alias_ambiguous | 1006 | True |
| TIC278076037.01_pg | T | 43.4 [43.4, 43.4] | 0.94 [0.92, 0.95] | – | – | – | – | 160 [137, 180] | 30.05 | 68.8 [57.3, 89.1] | 34 | 78 / 18 / 75 | e_grid_edge;alias_ambiguous | 544 | False |
| TIC193635719.01_pg | T | 5.1 [5.1, 5.1] | 0.42 [0.21, 0.77] | – | – | – | – | 13 [12, 15] | 1.15 | – | 34 | 150 / 3 / 3 | alias_ambiguous | 1625 | True |
| TIC35349987.01_pg | B | 1806.6 [1641.5, 1984.8] | 0.93 [0.87, 0.94] | 0.36 [0.25, 0.45] | 88 [82, 94] | 64 [55, 71] | 0.01 [0.01, 0.01] | – | – | – | 34 | – / 36 / 17 | e_grid_edge | 712 | True |
| TIC61120063.01_pg | T | 886.0 [884.6, 889.6] | 0.00 [0.00, 0.04] | – | – | – | – | 8995678 [7789996, 10410135] | 1000.00 | – | 34 | 55 / 13 / 1 | alias_ambiguous | 430 | False |
| TIC219435542.01_pg | T | 523.5 [518.1, 531.2] | 0.93 [0.86, 0.94] | – | – | – | – | 22 [19, 24] | 0.07 | – | 33 | 188 / 3 / 0 | e_grid_edge;alias_ambiguous | 660 | True |
| TIC101547609.01_pg | B | 109.1 [108.6, 110.0] | 0.91 [0.82, 0.94] | 0.39 [0.27, 0.54] | 84 [71, 94] | 75 [67, 83] | 0.43 [0.27, 0.64] | – | – | – | 33 | – / 50 / 8 | e_grid_edge | 480 | False |
| TIC231048083.01_pg | T | 1343.7 [1239.7, 1535.4] | 0.92 [0.72, 0.94] | – | – | – | – | 3178 [2306, 4688] | 90.97 | – | 32 | 87 / 3 / 13 | alias_ambiguous | 344 | False |
| TIC391927558.01_pg | T | 1203.5 [1196.7, 1210.3] | 0.92 [0.85, 0.94] | – | – | – | – | 34 [28, 39] | 0.07 | – | 32 | 120 / 21 / – | e_grid_edge | 1700 | True |
| TIC165470014.01_pg | B | 385.5 [369.0, 392.9] | 0.91 [0.82, 0.94] | 0.44 [0.35, 0.69] | 102 [88, 117] | 94 [74, 112] | 0.09 [0.07, 0.14] | – | 0.49 | 20.4 [10.4, 46.3] | 32 | – / 34 / 31 | e_grid_edge | 381 | False |
| TIC286923464.01_pg | B | 3226.7 [3042.4, 3309.5] | 0.93 [0.88, 0.95] | 5.14 [2.95, 7.54] | 88 [85, 90] | 151 [133, 171] | 0.18 [0.10, 0.27] | – | – | – | 32 | 4 / 95 / 4 | beyond_gaia_baseline;gaia_acceleration | 426 | False |
| TIC299032481.01_pg | B | 19.7 [19.7, 19.7] | 0.89 [0.69, 0.94] | 0.52 [0.40, 0.72] | 95 [85, 102] | 55 [45, 63] | 33.27 [16.89, 80.87] | – | – | – | 31 | – / 110 / 5 | e_grid_edge;gaia_acceleration;alias_ambiguous | 595 | False |
| TIC14709809.01_pg | B | 766.8 [753.7, 782.0] | 0.06 [0.02, 0.16] | – | – | – | – | – | 9.17 | 40.8 [36.3, 46.7] | 31 | – / 24 / 49 |  | 742 | True |
| TIC279537689.01_pg | B | 233.5 [228.8, 235.7] | 0.92 [0.86, 0.94] | – | – | – | – | – | 1.01 | 41.5 [24.4, 79.7] | 31 | – / 24 / 70 | e_grid_edge;alias_ambiguous | 604 | False |
| TIC268766053.01_pg | B | 1838.7 [1797.7, 1858.9] | 0.93 [0.86, 0.95] | 0.37 [0.30, 0.43] | 95 [91, 100] | 4 [175, 13] | 0.03 [0.03, 0.04] | – | – | – | 31 | 3 / 212 / 0 | gaia_acceleration;alias_ambiguous | 1292 | True |
| TIC429021446.01_pg | T | 4.2 [4.2, 4.2] | 0.84 [0.65, 0.93] | – | – | – | – | 67 [58, 76] | 44.02 | – | 30 | 100 / 23 / – | alias_ambiguous | 1023 | True |
| TIC28586609.01_pg | B | 44.2 [44.1, 44.3] | 0.92 [0.81, 0.94] | 1.23 [1.01, 1.53] | 81 [74, 87] | 109 [104, 115] | 14.49 [9.17, 24.84] | – | – | – | 30 | 5 / 222 / 2 | e_grid_edge;alias_ambiguous | 550 | False |
| TIC60658382.01_pg | B | 41.2 [41.0, 41.3] | 0.92 [0.85, 0.94] | 1.64 [1.24, 2.18] | 93 [89, 101] | 121 [112, 128] | 1.87 [1.31, 2.74] | – | – | – | 30 | – / 68 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 421 | False |
| TIC156380098.01_pg | T | 378.9 [372.8, 386.3] | 0.89 [0.66, 0.94] | – | – | – | – | 538 [427, 646] | 9.64 | – | 29 | 80 / 6 / – | alias_ambiguous | 524 | False |
| TIC158979332.01_pg | B | 18.0 [18.0, 18.0] | 0.89 [0.60, 0.94] | 7.60 [5.75, 10.48] | 102 [97, 107] | 105 [98, 113] | 888.95 [378.25, 1000.00] | – | – | – | 28 | 1 / 136 / 0 | alias_ambiguous | 602 | False |
| TIC278988794.01_pg | T | 1347.2 [1305.6, 1389.4] | 0.76 [0.17, 0.93] | – | – | – | – | 547 [402, 759] | 0.99 | – | 28 | 118 / 4 / – | alias_ambiguous | 782 | True |
| TIC92594505.01_pg | B | 678.7 [668.9, 687.4] | 0.91 [0.82, 0.94] | – | – | – | – | – | 464.46 | 456.8 [167.6, 794.7] | 28 | – / 18 / 44 | e_grid_edge;gaia_acceleration;alias_ambiguous | 615 | False |
| TIC312102715.01_pg | B | 762.1 [744.2, 777.3] | 0.81 [0.61, 0.92] | 0.45 [0.34, 0.71] | 139 [125, 152] | 98 [69, 137] | 0.34 [0.25, 0.56] | – | – | – | 28 | 2 / 618 / – | e_grid_edge;alias_ambiguous | 1626 | True |
| TIC73884611.01_pg | B | 521.4 [516.3, 525.7] | 0.88 [0.72, 0.94] | – | – | – | – | – | 0.02 | 1.2 [0.7, 2.3] | 27 | 3 / 11 / 135 | alias_ambiguous | 790 | True |
| TIC191965113.01_pg | B | 205.1 [200.2, 207.2] | 0.87 [0.50, 0.94] | 0.31 [0.19, 0.46] | 73 [62, 82] | 83 [73, 97] | 0.71 [0.42, 1.15] | – | – | – | 27 | – / 77 / 3 | e_grid_edge;alias_ambiguous | 409 | False |
| TIC198410480.01_pg | T | 337.2 [335.7, 339.1] | 0.93 [0.89, 0.95] | – | – | – | – | 297 [267, 327] | 7.08 | – | 26 | 96 / 7 / 0 | e_grid_edge;alias_ambiguous | 1282 | True |
| TIC342332827.01_pg | B | 960.2 [947.4, 973.8] | 0.26 [0.13, 0.43] | 0.33 [0.30, 0.36] | 103 [99, 107] | 111 [108, 115] | 1.26 [1.12, 1.43] | – | – | – | 26 | 7 / 487 / – |  | 1586 | True |
| TIC9033144.01_pg | B | 105.5 [105.1, 107.0] | 0.84 [0.64, 0.93] | 0.14 [0.10, 0.24] | 92 [86, 101] | 34 [23, 42] | 0.08 [0.06, 0.14] | – | – | – | 26 | – / 71 / 9 |  | 523 | False |
| TIC255806138.01_pg | B | 129.1 [127.0, 129.9] | 0.86 [0.48, 0.93] | 0.41 [0.28, 0.61] | 98 [90, 107] | 173 [163, 4] | 0.22 [0.15, 0.34] | – | – | – | 26 | – / 46 / 5 | e_grid_edge | 434 | False |
| TIC293689267.01_pg | B | 100.5 [100.0, 100.9] | 0.80 [0.38, 0.93] | 0.30 [0.22, 0.44] | 133 [122, 144] | 59 [20, 122] | 0.03 [0.02, 0.04] | – | – | – | 26 | – / 88 / 4 | gaia_acceleration;alias_ambiguous | 1067 | True |
| TIC174757717.01_pg | B | 426.5 [380.5, 448.5] | 0.84 [0.53, 0.93] | 0.21 [0.12, 0.40] | 107 [100, 120] | 132 [85, 150] | 0.06 [0.04, 0.12] | – | – | – | 25 | – / 60 / 12 | e_grid_edge;alias_ambiguous | 402 | False |
| TIC206462116.01_pg | B | 17.2 [17.2, 17.3] | 0.93 [0.88, 0.94] | 1.89 [1.42, 2.57] | 85 [75, 96] | 132 [128, 137] | 144.09 [62.17, 371.06] | – | – | – | 25 | 3 / 322 / 24 | e_grid_edge;alias_ambiguous | 324 | False |
| TIC315777423.01_pg | B | 101.3 [100.9, 101.6] | 0.43 [0.12, 0.92] | 0.48 [0.39, 1.03] | 43 [29, 61] | 120 [97, 160] | 5.08 [3.68, 21.33] | – | – | – | 25 | 1 / 158 / 3 | gaia_acceleration;alias_ambiguous | 928 | True |
| TIC103573024.01_pg | B | 2873.5 [2750.8, 2954.6] | 0.92 [0.86, 0.94] | 1.02 [0.53, 1.93] | 95 [85, 102] | 34 [156, 90] | 0.16 [0.08, 0.31] | – | – | – | 25 | – / 27 / 2 | longer_than_data;e_grid_edge;beyond_gaia_baseline | 691 | True |
| TIC446872386.01_pg | B | 1924.6 [1673.3, 2124.1] | 0.77 [0.45, 0.93] | 0.19 [0.15, 0.26] | 88 [85, 91] | 179 [174, 5] | 0.01 [0.01, 0.02] | – | – | – | 24 | 10 / 97 / 10 |  | 970 | True |
| TIC272532173.01_pg | B | 2708.9 [2558.7, 2791.2] | 0.92 [0.77, 0.94] | 0.40 [0.09, 1.11] | 88 [75, 98] | 81 [47, 117] | 1.84 [0.39, 6.28] | – | – | – | 24 | 0 / 39 / 5 | beyond_gaia_baseline;alias_ambiguous | 456 | False |
| TIC291145873.01_pg | B | 24.6 [24.6, 24.6] | 0.93 [0.88, 0.95] | 7.35 [5.60, 8.81] | 92 [88, 96] | 139 [133, 145] | 365.02 [166.23, 590.83] | – | – | – | 24 | 1 / 116 / 5 | e_grid_edge;alias_ambiguous | 499 | False |
| TIC388196465.01_pg | T | 324.8 [314.8, 330.4] | 0.69 [0.20, 0.94] | – | – | – | – | 97 [75, 127] | 0.75 | – | 24 | 94 / 2 / 10 | alias_ambiguous | 617 | False |
| TIC293066086.01_pg | B | 7.9 [7.9, 7.9] | 0.92 [0.81, 0.94] | 19.65 [13.18, 24.41] | 91 [87, 94] | 15 [10, 20] | 1000.00 [360.41, 1000.00] | – | – | – | 24 | 0 / 110 / 1 | e_grid_edge;alias_ambiguous | 566 | False |
| TIC138256675.01_pg | T | 1030.0 [987.4, 1069.7] | 0.93 [0.88, 0.95] | – | – | – | – | 28 [22, 52] | 0.13 | – | 24 | 88 / 19 / 5 | e_grid_edge;alias_ambiguous | 601 | False |
| TIC63126950.01_pg | B | 453.3 [440.7, 463.3] | 0.89 [0.73, 0.94] | 0.30 [0.22, 0.42] | 117 [105, 133] | 69 [34, 108] | 0.19 [0.14, 0.28] | – | – | – | 24 | – / 38 / 4 | e_grid_edge;gaia_acceleration | 371 | False |
| TIC121122016.01_pg | B | 99.4 [99.3, 100.3] | 0.94 [0.90, 0.95] | 1.21 [0.78, 1.42] | 77 [73, 81] | 14 [179, 21] | 66.51 [25.76, 104.12] | – | – | – | 23 | 4 / 101 / 1 |  | 420 | False |
| TIC356641568.01_pg | B | 1752.9 [1496.8, 1942.1] | 0.90 [0.75, 0.94] | – | – | – | – | – | 0.18 | 6.7 [2.9, 16.4] | 23 | – / 13 / 56 | alias_ambiguous | 370 | False |
| TIC453012065.01_pg | B | 1086.1 [970.3, 1215.7] | 0.65 [0.20, 0.93] | 2.03 [1.39, 4.52] | 92 [86, 96] | 143 [139, 148] | 0.45 [0.28, 1.27] | – | – | – | 23 | – / 40 / 10 | alias_ambiguous | 668 | True |
| TIC33742428.01_pg | B | 26.4 [26.3, 26.4] | 0.91 [0.80, 0.94] | 2.97 [2.13, 4.08] | 58 [44, 69] | 129 [85, 154] | 16.86 [7.14, 39.10] | – | – | – | 23 | 1 / 89 / 6 | alias_ambiguous | 394 | False |
| TIC139303531.01_pg | B | 4.0 [4.0, 4.0] | 0.79 [0.58, 0.92] | 0.85 [0.72, 1.14] | 94 [91, 96] | 143 [138, 150] | 21.72 [14.39, 47.69] | – | – | – | 22 | 4 / 213 / 2 | alias_ambiguous | 1441 | True |
| TIC27845677.01_pg | B | 800.8 [773.2, 822.0] | 0.91 [0.80, 0.94] | 0.26 [0.17, 0.37] | 101 [92, 112] | 107 [95, 120] | 0.34 [0.23, 0.51] | – | – | – | 22 | – / 39 / 0 | e_grid_edge;gaia_acceleration | 897 | True |
| TIC170735592.01_gaia | G | 122.9 [122.5, 123.3] | 0.31 [0.11, 0.83] | 0.11 [0.10, 0.15] | 79 [71, 86] | 1 [174, 10] | 1.51 [1.27, 2.20] | – | – | – | 22 | 3 / 101 / 3 | gaia_scan_alias;alias_ambiguous | 1602 | True |
| TIC388431711.01_pg | B | 156.2 [155.6, 156.8] | 0.60 [0.33, 0.91] | 0.19 [0.15, 0.35] | 59 [47, 71] | 95 [85, 103] | 0.94 [0.71, 1.96] | – | – | – | 21 | 0 / 198 / 3 | alias_ambiguous | 1451 | True |
| TIC252791409.01_pg | B | 507.9 [496.0, 537.5] | 0.83 [0.66, 0.93] | – | – | – | – | – | 0.72 | 17.4 [10.1, 46.6] | 21 | – / 7 / 62 |  | 401 | False |
| TIC248074315.01_pg | B | 163.4 [162.2, 164.4] | 0.90 [0.78, 0.94] | 0.23 [0.16, 0.31] | 87 [71, 100] | 38 [24, 54] | 0.37 [0.25, 0.51] | – | – | – | 21 | – / 37 / 8 | e_grid_edge;gaia_acceleration | 689 | True |
| TIC26543048.01_pg | B | 12.1 [12.1, 12.1] | 0.93 [0.86, 0.95] | 3.23 [2.31, 3.88] | 93 [88, 97] | 2 [178, 7] | 648.08 [235.38, 1000.00] | – | – | – | 21 | 12 / 167 / 17 | e_grid_edge;gaia_acceleration;alias_ambiguous | 765 | True |
| TIC38423705.01_pg | T | 699.6 [689.9, 708.8] | 0.92 [0.87, 0.94] | – | – | – | – | 44 [38, 50] | 0.18 | – | 21 | 97 / 4 / 11 | e_grid_edge;alias_ambiguous | 651 | True |
| TIC448913059.01_pg | T | 186.0 [185.3, 186.7] | 0.88 [0.73, 0.94] | – | – | – | – | 143 [126, 162] | 1.63 | – | 20 | 95 / 10 / 1 | alias_ambiguous | 647 | True |
| TIC1003831.01_pg | B | 23.8 [23.8, 23.8] | 0.90 [0.74, 0.94] | 0.24 [0.16, 0.30] | 98 [93, 105] | 133 [126, 142] | 0.50 [0.32, 0.66] | – | – | – | 20 | – / 77 / 11 |  | 1195 | True |
| TIC25354620.01_pg | B | 56.3 [56.3, 56.6] | 0.75 [0.34, 0.93] | – | – | – | – | – | 2.86 | 83.0 [43.7, 522.5] | 19 | – / 8 / 80 | alias_ambiguous | 704 | True |
| TIC265139391.01_pg | B | 210.6 [209.7, 211.5] | 0.92 [0.78, 0.94] | 0.89 [0.65, 1.22] | 113 [102, 125] | 138 [117, 148] | 0.52 [0.36, 0.76] | – | – | – | 19 | 4 / 101 / 1 | gaia_acceleration;alias_ambiguous | 376 | False |
| TIC342010156.01_pg | B | 80.8 [80.3, 81.3] | 0.88 [0.64, 0.94] | 0.33 [0.23, 0.48] | 71 [56, 89] | 92 [65, 123] | 0.31 [0.20, 0.46] | – | – | – | 19 | – / 51 / 0 | e_grid_edge;alias_ambiguous | 493 | False |
| TIC177057901.01_pg | B | 60.4 [60.3, 60.5] | 0.92 [0.82, 0.94] | 1.20 [0.81, 1.61] | 93 [90, 97] | 70 [62, 77] | 9.70 [5.17, 16.57] | – | – | – | 18 | 1 / 140 / 1 | e_grid_edge;alias_ambiguous | 731 | True |
| TIC28051929.01_pg | B | 160.6 [156.3, 166.1] | 0.89 [0.74, 0.94] | 0.16 [0.10, 0.23] | 73 [53, 101] | 138 [90, 175] | 0.04 [0.03, 0.06] | – | 0.40 | 20.3 [4.7, 60.7] | 18 | – / 25 / 53 | e_grid_edge;alias_ambiguous | 367 | False |
| TIC258389327.01_pg | B | 172.1 [171.1, 173.1] | 0.93 [0.89, 0.95] | 0.19 [0.15, 0.22] | 88 [81, 92] | 76 [70, 83] | 0.31 [0.24, 0.37] | – | – | – | 18 | 3 / 127 / 4 | e_grid_edge | 757 | True |
| TIC66355834.01_pg | T | 732.4 [716.9, 746.0] | 0.91 [0.71, 0.94] | – | – | – | – | 77 [58, 93] | 0.17 | – | 18 | 90 / 8 / 20 | alias_ambiguous | 830 | True |
| TIC369506001.01_pg | T | 90.6 [90.2, 90.8] | 0.31 [0.09, 0.91] | – | – | – | – | 2240 [1959, 2611] | 1000.00 | – | 17 | 113 / 12 / 8 | alias_ambiguous | 881 | True |
| TIC262758522.01_pg | B | 205.0 [202.5, 207.2] | 0.88 [0.64, 0.94] | 0.35 [0.24, 0.53] | 107 [98, 119] | 95 [85, 105] | 0.65 [0.43, 1.12] | – | – | – | 17 | – / 31 / 12 | e_grid_edge;gaia_acceleration;alias_ambiguous | 505 | False |
| TIC266845051.01_gaia | G | 2406.4 [2291.6, 2454.6] | 0.93 [0.88, 0.94] | 1.80 [0.88, 3.06] | 89 [79, 97] | 35 [11, 60] | 0.36 [0.17, 0.63] | – | – | – | 17 | 1 / 96 / 1 | e_grid_edge;alias_ambiguous | 628 | False |
| TIC296780789.01_pg | B | 83.9 [83.6, 84.2] | 0.90 [0.81, 0.94] | 0.25 [0.19, 0.32] | 78 [67, 87] | 51 [35, 65] | 0.05 [0.04, 0.07] | – | – | – | 17 | – / 39 / 1 | e_grid_edge;alias_ambiguous | 353 | False |
| TIC401309413.01_pg | T | 66.9 [66.8, 66.9] | 0.78 [0.60, 0.92] | – | – | – | – | 3316 [3023, 3647] | 1000.00 | – | 16 | 305 / 3 / 5 | alias_ambiguous | 1571 | True |
| TIC468887783.01_pg | B | 39.0 [38.9, 39.0] | 0.93 [0.88, 0.95] | 1.93 [1.41, 2.32] | 88 [86, 91] | 107 [102, 113] | 17.20 [8.34, 26.61] | – | – | – | 16 | 3 / 118 / 7 | e_grid_edge | 839 | True |
| TIC41896812.01_pg | B | 56.2 [56.2, 56.3] | 0.94 [0.91, 0.95] | 0.93 [0.77, 1.08] | 87 [82, 90] | 81 [72, 89] | 4.55 [3.21, 6.09] | – | – | – | 16 | 4 / 113 / 9 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1233 | True |
| TIC244207973.01_gaia | G | 2024.9 [1781.2, 2228.1] | 0.88 [0.71, 0.94] | – | – | – | – | – | 30.91 | 106.5 [35.7, 276.2] | 16 | 1 / – / 34 | tess_systematics;e_grid_edge;alias_ambiguous | 458 | False |
| TIC257691369.01_pg | B | 2296.4 [2025.5, 2359.9] | 0.89 [0.56, 0.94] | 0.30 [0.07, 0.74] | 103 [96, 122] | 87 [48, 149] | 0.01 [0.00, 0.04] | – | – | – | 16 | – / 32 / 3 | gaia_acceleration | 558 | False |
| TIC56912737.01_pg | B | 153.1 [151.8, 153.8] | 0.92 [0.86, 0.94] | 0.24 [0.19, 0.30] | 114 [99, 127] | 133 [106, 149] | 0.14 [0.11, 0.18] | – | – | – | 16 | – / 44 / 9 | e_grid_edge;alias_ambiguous | 491 | False |
| TIC365070128.01_pg | B | 41.5 [41.4, 41.6] | 0.87 [0.61, 0.94] | 0.45 [0.32, 0.68] | 70 [59, 77] | 94 [84, 105] | 0.83 [0.54, 1.44] | – | – | – | 15 | – / 69 / 0 | alias_ambiguous | 835 | True |
| TIC52924466.01_pg | B | 182.3 [180.9, 190.4] | 0.90 [0.74, 0.94] | 0.52 [0.33, 0.87] | 82 [75, 91] | 69 [63, 77] | 0.08 [0.05, 0.14] | – | – | – | 15 | – / 75 / 1 | e_grid_edge;alias_ambiguous | 408 | False |
| TIC157018051.01_pg | B | 114.4 [114.0, 115.0] | 0.89 [0.75, 0.94] | 0.21 [0.15, 0.31] | 89 [81, 95] | 72 [62, 81] | 0.09 [0.06, 0.14] | – | – | – | 15 | – / 36 / 16 | e_grid_edge;alias_ambiguous | 511 | False |
| TIC356978132.01_pg | B | 861.8 [839.5, 883.3] | 0.92 [0.84, 0.94] | 0.55 [0.40, 0.74] | 83 [68, 95] | 13 [178, 29] | 0.11 [0.08, 0.15] | – | – | – | 15 | – / 33 / 2 | e_grid_edge;gaia_acceleration;alias_ambiguous | 713 | True |
| TIC38686737.01_pg | B | 13.6 [13.6, 13.6] | 0.90 [0.66, 0.94] | 0.50 [0.42, 0.58] | 104 [96, 114] | 23 [14, 31] | 51.49 [30.94, 76.85] | – | – | – | 14 | 3 / 145 / 6 | gaia_acceleration;alias_ambiguous | 1006 | True |
| TIC64366964.01_pg | B | 1582.9 [1498.3, 2112.4] | 0.91 [0.81, 0.94] | 0.14 [0.11, 0.20] | 98 [90, 109] | 101 [91, 110] | 0.14 [0.11, 0.20] | – | – | – | 14 | 1 / 45 / 18 |  | 387 | False |
| TIC119058688.01_pg | B | 12.6 [12.6, 12.6] | 0.91 [0.74, 0.94] | 3.16 [2.30, 4.12] | 91 [78, 98] | 19 [4, 30] | 21.67 [9.89, 44.16] | – | – | – | 14 | 19 / 81 / 5 | e_grid_edge;alias_ambiguous | 399 | False |
| TIC193580427.01_gaia | G | 2061.2 [2008.4, 2087.2] | 0.91 [0.85, 0.94] | – | – | – | – | 2448 [1839, 3097] | 11.67 | – | 14 | 38 / 14 / 3 | e_grid_edge;alias_ambiguous | 1156 | True |
| TIC251858265.01_pg | B | 8.7 [8.7, 8.7] | 0.92 [0.87, 0.94] | 0.98 [0.77, 1.38] | 102 [97, 108] | 104 [97, 111] | 7.45 [4.65, 16.40] | – | – | – | 14 | 8 / 121 / 0 | e_grid_edge;gaia_acceleration;alias_ambiguous | 421 | False |
| TIC441804674.01_pg | T | 583.6 [566.4, 598.7] | 0.93 [0.87, 0.94] | – | – | – | – | 9431 [7613, 11322] | 1000.00 | – | 13 | 62 / 8 / 7 | e_grid_edge;alias_ambiguous | 398 | False |
| TIC359987981.01_pg | T | 646.7 [623.4, 695.7] | 0.91 [0.80, 0.94] | – | – | – | – | 137 [90, 370] | 0.71 | – | 13 | 83 / 9 / 21 | alias_ambiguous | 349 | False |
| TIC396059992.01_pg | B | 72.1 [71.8, 72.3] | 0.88 [0.63, 0.94] | 0.16 [0.12, 0.23] | 88 [81, 93] | 165 [158, 173] | 0.13 [0.10, 0.19] | – | – | – | 13 | – / 42 / 12 | e_grid_edge;alias_ambiguous | 628 | False |
| TIC422920321.01_pg | B | 270.4 [265.4, 276.0] | 0.91 [0.80, 0.94] | 0.12 [0.08, 0.16] | 93 [86, 99] | 117 [106, 127] | 0.05 [0.03, 0.06] | – | – | – | 13 | – / 31 / 22 | e_grid_edge;gaia_acceleration;alias_ambiguous | 879 | True |
| TIC157999789.01_pg | B | 154.0 [153.2, 156.0] | 0.92 [0.83, 0.94] | 0.45 [0.33, 0.60] | 100 [95, 109] | 69 [62, 78] | 0.19 [0.14, 0.26] | – | – | – | 12 | 3 / 105 / 2 | e_grid_edge | 547 | False |
| TIC308015513.01_pg | B | 44.0 [44.0, 44.1] | 0.93 [0.87, 0.94] | 0.28 [0.21, 0.35] | 98 [93, 105] | 152 [146, 159] | 0.31 [0.23, 0.41] | – | – | – | 12 | 2 / 117 / 2 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1148 | True |
| TIC201293780.01_pg | B | 101.4 [101.2, 101.6] | 0.91 [0.80, 0.94] | 0.79 [0.58, 1.00] | 129 [117, 142] | 164 [126, 20] | 0.54 [0.38, 0.72] | 142 [112, 171] | 2.06 | – | 12 | 30 / 75 / 1 | e_grid_edge;gaia_acceleration | 768 | True |
| TIC138726174.01_pg | T | 31.1 [31.1, 31.1] | 0.92 [0.82, 0.94] | – | – | – | – | 3929 [3308, 4560] | 1000.00 | – | 12 | 48 / 17 / 13 | e_grid_edge;alias_ambiguous | 892 | True |
| TIC441422527.01_pg | B | 16.9 [16.8, 16.9] | 0.91 [0.78, 0.94] | 0.14 [0.09, 0.20] | 70 [54, 86] | 142 [115, 167] | 0.24 [0.16, 0.36] | – | 0.23 | 28.5 [11.4, 63.4] | 11 | – / 26 / 45 | alias_ambiguous | 406 | False |
| TIC35101462.01_pg | B | 24.6 [24.6, 24.6] | 0.93 [0.88, 0.94] | 2.49 [2.00, 3.14] | 71 [63, 77] | 7 [178, 16] | 50.11 [26.80, 99.55] | – | – | – | 11 | 1 / 129 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 746 | True |
| TIC350141132.01_pg | B | 32.0 [31.9, 32.0] | 0.66 [0.32, 0.87] | – | – | – | – | – | 0.34 | 18.7 [15.1, 29.7] | 11 | – / 14 / 62 | alias_ambiguous | 812 | True |
| TIC88118399.01_pg | B | 57.7 [57.5, 58.4] | 0.82 [0.65, 0.93] | – | – | – | – | – | 208.54 | 585.2 [230.3, 2227.4] | 11 | 17 / 21 / 1412807931 | alias_ambiguous | 345 | False |
| TIC186942457.01_pg | B | 99.4 [98.7, 100.1] | 0.92 [0.83, 0.94] | – | – | – | – | – | 1.55 | 63.0 [27.7, 125.6] | 11 | – / 21 / 32 | e_grid_edge;alias_ambiguous | 804 | True |
| TIC137136194.01_pg | B | 365.7 [360.4, 371.7] | 0.15 [0.06, 0.32] | – | – | – | – | – | 0.23 | 4.0 [3.4, 4.7] | 11 | 1 / – / 34 | alias_ambiguous | 1599 | True |
| TIC3034524.01_pg | T | 178.6 [175.2, 179.8] | 0.79 [0.32, 0.93] | – | – | – | – | 108 [88, 140] | 0.88 | – | 11 | 85 / 4 / – | alias_ambiguous | 544 | False |
| TIC129810365.01_pg | B | 101.0 [100.2, 101.6] | 0.85 [0.27, 0.94] | 4.23 [3.00, 6.64] | 112 [101, 125] | 139 [123, 156] | 1.76 [1.04, 3.74] | – | – | – | 10 | 17 / 55 / 4 | alias_ambiguous | 715 | True |
| TIC151300352.01_pg | T | 84.6 [84.4, 84.8] | 0.92 [0.84, 0.94] | – | – | – | – | 255 [211, 310] | 15.91 | 83.6 [49.3, 163.2] | 10 | 35 / 16 / 240 | e_grid_edge;alias_ambiguous | 837 | True |
| TIC303427297.01_pg | B | 69.0 [68.9, 69.2] | 0.88 [0.74, 0.94] | – | – | – | – | – | 0.45 | 33.1 [14.2, 69.1] | 10 | 0 / – / 222 | e_grid_edge;alias_ambiguous | 824 | True |
| TIC278826516.01_pg | T | 3154.1 [3040.8, 3233.9] | 0.93 [0.89, 0.95] | – | – | – | – | 34 [29, 40] | 0.04 | – | 10 | 46 / 3 / 2 | e_grid_edge;beyond_gaia_baseline;alias_ambiguous | 677 | True |
| TIC392909786.01_pg | B | 82.7 [82.6, 82.8] | 0.93 [0.87, 0.95] | 1.45 [1.16, 1.74] | 108 [102, 113] | 121 [116, 127] | 0.45 [0.35, 0.56] | – | – | – | 9 | 4 / 95 / 13 | e_grid_edge;alias_ambiguous | 796 | True |
| TIC139378835.01_pg | B | 13.1 [13.1, 13.1] | 0.92 [0.86, 0.94] | 7.96 [5.79, 9.99] | 101 [96, 107] | 155 [144, 166] | 1000.00 [1000.00, 1000.00] | – | – | – | 9 | 7 / 79 / 14 | e_grid_edge;alias_ambiguous | 606 | False |
| TIC401926767.01_pg | B | 70.1 [69.7, 70.5] | 0.87 [0.50, 0.94] | 0.11 [0.07, 0.16] | 100 [86, 112] | 64 [50, 83] | 0.04 [0.03, 0.06] | – | – | – | 9 | – / 26 / 15 | e_grid_edge;alias_ambiguous | 489 | False |
| TIC271773721.01_pg | B | 239.3 [235.5, 243.6] | 0.78 [0.24, 0.93] | – | – | – | – | – | 0.68 | 17.6 [6.2, 56.8] | 9 | – / 19 / 32 | e_grid_edge | 533 | False |
| TIC220435095.01_pg | B | 99.4 [99.1, 99.8] | 0.08 [0.02, 0.17] | 0.55 [0.49, 0.62] | 150 [142, 159] | 45 [17, 71] | 3.31 [2.67, 4.04] | – | – | – | 9 | 0 / 148 / 3 | alias_ambiguous | 1878 | True |
| TIC143171265.01_pg | B | 167.5 [166.7, 168.6] | 0.31 [0.15, 0.47] | 0.21 [0.19, 0.24] | 90 [87, 93] | 5 [2, 8] | 0.14 [0.13, 0.16] | – | 0.10 | 2.1 [1.8, 2.6] | 9 | 0 / 227 / 109 |  | 1588 | True |
| TIC167005326.01_pg | T | 397.2 [394.6, 399.9] | 0.89 [0.65, 0.94] | – | – | – | – | 86 [75, 98] | 0.64 | 562.2 [174.8, 2044.5] | 9 | 64 / 4 / 101 | alias_ambiguous | 515 | False |
| TIC257648522.01_pg | B | 25.2 [25.1, 25.2] | 0.92 [0.85, 0.94] | 3.35 [2.45, 4.54] | 97 [90, 103] | 10 [4, 15] | 28.29 [12.30, 63.77] | – | – | – | 9 | 3 / 80 / 0 | e_grid_edge;alias_ambiguous | 438 | False |
| TIC60979860.01_pg | B | 17.9 [17.8, 17.9] | 0.93 [0.88, 0.94] | 1.12 [0.96, 1.42] | 107 [99, 118] | 116 [107, 122] | 2.56 [2.03, 3.70] | – | – | – | 8 | 2 / 159 / 7 | e_grid_edge;gaia_acceleration;alias_ambiguous | 361 | False |
| TIC300293197.01_pg | B | 67.5 [67.3, 67.8] | 0.25 [0.09, 0.42] | – | – | – | – | – | 0.24 | 8.1 [7.0, 9.5] | 8 | 2 / – / 110 |  | 1169 | True |
| TIC405387285.01_pg | B | 7.7 [7.7, 7.7] | 0.84 [0.69, 0.93] | – | – | – | – | – | 0.42 | 43.8 [29.8, 94.2] | 7 | – / 5 / 90 | alias_ambiguous | 1118 | True |
| TIC199662929.01_pg | B | 100.2 [99.4, 100.5] | 0.82 [0.16, 0.94] | 0.59 [0.41, 0.93] | 57 [42, 70] | 13 [178, 25] | 2.22 [1.32, 5.01] | – | – | – | 7 | 17 / 112 / 1 | alias_ambiguous | 724 | True |
| TIC142852841.01_pg | B | 205.2 [204.7, 205.8] | 0.92 [0.87, 0.94] | 0.27 [0.19, 0.35] | 80 [71, 85] | 11 [1, 23] | 0.11 [0.08, 0.15] | – | – | – | 7 | 7 / 87 / 8 | e_grid_edge;alias_ambiguous | 933 | True |
| TIC120893542.01_pg | B | 333.1 [330.0, 341.8] | 0.92 [0.85, 0.94] | 0.19 [0.13, 0.25] | 102 [97, 114] | 177 [164, 8] | 0.85 [0.53, 1.24] | – | – | – | 7 | 4 / 48 / 4 | e_grid_edge;gaia_acceleration;alias_ambiguous | 412 | False |
| TIC13068361.01_pg | B | 9.6 [9.6, 9.6] | 0.75 [0.22, 0.93] | 0.11 [0.08, 0.16] | 83 [67, 97] | 135 [120, 156] | 0.19 [0.14, 0.30] | – | – | – | 6 | – / 56 / 1 | e_grid_edge;alias_ambiguous | 828 | True |
| TIC47831368.01_pg | T | 18.9 [18.9, 18.9] | 0.43 [0.12, 0.87] | – | – | – | – | 39 [34, 43] | 1.41 | – | 6 | 91 / 7 / 0 | alias_ambiguous | 1154 | True |
| TIC219707463.01_pg | B | 23.4 [23.4, 23.5] | 0.91 [0.80, 0.94] | – | – | – | – | 21 [16, 24] | 1.36 | – | 6 | 87 / 11 / 2 | gaia_acceleration;alias_ambiguous | 471 | False |
| TIC189814368.01_pg | B | 49.3 [49.2, 49.4] | 0.93 [0.88, 0.95] | 1.37 [1.00, 2.14] | 91 [82, 98] | 37 [27, 44] | 1.52 [1.01, 3.07] | – | – | – | 6 | 3 / 120 / 5 | e_grid_edge;gaia_acceleration;alias_ambiguous | 784 | True |
| TIC176937887.01_gaia | G | 178.7 [178.2, 179.5] | 0.28 [0.21, 0.86] | – | – | – | – | – | 0.62 | 13.2 [11.4, 291.0] | 5 | 7 / – / 604 | alias_ambiguous | 618 | False |
| TIC295804815.01_gaia | G | 9.3 [9.3, 9.3] | 0.83 [0.59, 0.92] | – | – | – | – | 5683 [4623, 6886] | 1000.00 | – | 5 | 44 / – / – | nan | 1041 | True |
| TIC279918206.01_pg | T | 2547.8 [2459.9, 2584.9] | 0.92 [0.86, 0.94] | – | – | – | – | 69 [53, 86] | 0.12 | – | 5 | 35 / 20 / 1 | beyond_gaia_baseline;gaia_acceleration | 564 | False |
| TIC270219706.01_pg | B | 4.5 [4.5, 4.5] | 0.91 [0.81, 0.94] | 0.32 [0.26, 0.40] | 97 [90, 108] | 110 [104, 118] | 29.42 [16.24, 54.49] | – | – | – | 5 | – / 64 / 3 | e_grid_edge;gaia_acceleration;alias_ambiguous | 1033 | True |
| TIC367448265.01_pg | B | 227.6 [225.7, 229.5] | 0.91 [0.79, 0.94] | 0.81 [0.54, 1.02] | 106 [99, 118] | 134 [127, 139] | 1.04 [0.67, 1.40] | – | – | – | 5 | 4 / 75 / 23 | e_grid_edge;alias_ambiguous | 440 | False |
| TIC117978580.01_pg | B | 6.1 [6.1, 6.1] | 0.77 [0.15, 0.93] | – | – | – | – | 5 [4, 5] | 0.42 | 29.9 [21.4, 78.8] | 5 | 69 / 9 / 44 | alias_ambiguous | 678 | True |
| TIC331201939.01_pg | T | 82.2 [81.9, 82.4] | 0.92 [0.84, 0.94] | – | – | – | – | 10 [9, 12] | 0.23 | – | 5 | 76 / 16 / 5 | alias_ambiguous | 675 | True |
| TIC157774304.01_pg | B | 237.6 [233.7, 240.5] | 0.85 [0.39, 0.93] | – | – | – | – | – | 0.69 | 20.7 [9.3, 84.8] | 4 | – / 8 / 38 | alias_ambiguous | 458 | False |
| TIC106055469.01_gaia | G | 31.6 [31.4, 31.7] | 0.89 [0.69, 0.93] | 0.08 [0.05, 0.11] | 110 [99, 124] | 101 [77, 121] | 0.16 [0.10, 0.24] | – | – | – | 3 | – / 34 / 8 | alias_ambiguous | 389 | False |
| TIC141809359.01_pg | T | 1301.9 [1200.8, 1332.2] | 0.91 [0.77, 0.94] | – | – | – | – | 209 [175, 249] | 0.29 | – | 3 | 63 / 11 / 13 | e_grid_edge | 376 | False |
| TIC269701147.01_pg | B | 2310.1 [2216.2, 2352.7] | 0.93 [0.86, 0.95] | 1.36 [0.69, 1.93] | 91 [90, 93] | 25 [12, 35] | 0.03 [0.02, 0.04] | – | – | – | 3 | 3 / 67 / 1 | gaia_acceleration | 575 | False |
| TIC307084982.01_pg | B | 739.6 [719.6, 776.2] | 0.92 [0.83, 0.94] | 0.31 [0.22, 0.42] | 88 [78, 94] | 154 [145, 162] | 0.09 [0.06, 0.12] | – | – | – | 2 | 1 / 85 / 0 | e_grid_edge;alias_ambiguous | 551 | False |
| TIC213046690.01_gaia | G | 4.6 [4.6, 4.6] | 0.13 [0.04, 0.21] | – | – | – | – | – | 0.50 | 38.0 [34.7, 42.1] | 2 | 1 / – / 418 | alias_ambiguous | 1540 | True |
| TIC451211626.01_pg | B | 2129.5 [1902.9, 2234.0] | 0.90 [0.53, 0.94] | 0.87 [0.39, 2.17] | 97 [87, 111] | 98 [71, 112] | 0.10 [0.04, 0.25] | – | – | – | 2 | 1 / 85 / – | gaia_acceleration | 512 | False |
| TIC461662295.01_pg | B | 116.3 [115.5, 116.8] | 0.86 [0.48, 0.94] | 0.09 [0.06, 0.15] | 91 [83, 98] | 61 [49, 72] | 0.03 [0.02, 0.05] | – | – | – | 2 | – / 28 / 18 |  | 526 | False |
| TIC302668828.01_pg | B | 189.2 [187.3, 191.2] | 0.93 [0.88, 0.94] | 0.67 [0.49, 1.04] | 93 [84, 103] | 150 [139, 164] | 0.20 [0.15, 0.33] | – | – | – | 2 | 5 / 64 / 2 | e_grid_edge;alias_ambiguous | 374 | False |
| TIC9209932.01_pg | T | 25.9 [25.8, 26.0] | 0.90 [0.54, 0.94] | – | – | – | – | – | – | – | 1 | 24 / 22 / 8 | alias_ambiguous | 376 | False |
| TIC34107676.01_pg | B | 13.5 [13.5, 13.5] | 0.93 [0.88, 0.94] | 0.88 [0.78, 1.12] | 81 [76, 86] | 10 [6, 17] | 149.07 [102.42, 277.80] | – | – | – | 1 | 5 / 355 / 2 | e_grid_edge;gaia_acceleration;alias_ambiguous | 534 | False |
| TIC252949892.01_pg | T | 2.1 [2.1, 2.1] | 0.79 [0.24, 0.93] | – | – | – | – | 39 [34, 46] | 38.83 | – | 1 | 80 / 8 / – | alias_ambiguous | 623 | False |
| TIC407824089.01_pg | B | 196.0 [192.0, 197.4] | 0.91 [0.77, 0.94] | 0.31 [0.22, 0.44] | 79 [62, 107] | 66 [51, 84] | 0.09 [0.06, 0.12] | – | – | – | 0 | 13 / 54 / 2 | e_grid_edge | 419 | False |
| TIC410418820.01_pg | B | 99.4 [99.1, 99.8] | 0.31 [0.14, 0.54] | 0.21 [0.18, 0.24] | 133 [124, 142] | 97 [87, 110] | 0.18 [0.15, 0.21] | – | 1.09 | 16.4 [11.2, 22.0] | -0 | 0 / 57 / 28 | gaia_acceleration | 1837 | True |
| TIC441694629.01_pg | B | 99.3 [99.0, 99.5] | 0.86 [0.61, 0.94] | 0.34 [0.24, 0.50] | 53 [41, 65] | 32 [15, 67] | 0.07 [0.05, 0.10] | – | – | – | -2 | 4 / 98 / 2 | alias_ambiguous | 893 | True |
| TIC173077938.01_pg | B | 11.6 [11.6, 11.6] | 0.93 [0.89, 0.94] | 1.93 [1.56, 2.40] | 64 [47, 78] | 100 [73, 133] | 64.32 [35.44, 114.79] | – | – | – | -2 | 6 / 62 / 24 | e_grid_edge;alias_ambiguous | 809 | True |
| TIC229808144.01_pg | B | 99.8 [99.6, 100.1] | 0.91 [0.73, 0.94] | 0.45 [0.30, 0.63] | 115 [107, 128] | 100 [87, 114] | 0.98 [0.60, 1.54] | – | – | – | -2 | 4 / 69 / 6 | e_grid_edge;gaia_acceleration;alias_ambiguous | 842 | True |
| TIC25226885.01_pg | B | 10.5 [10.5, 10.5] | 0.79 [0.42, 0.93] | 1.30 [0.93, 2.21] | 79 [75, 83] | 61 [55, 68] | 377.14 [145.04, 1000.00] | – | – | – | -2 | 8 / 111 / 5 | alias_ambiguous | 953 | True |
| TIC419994778.01_gaia | G | 5.9 [5.9, 5.9] | 0.05 [0.02, 0.10] | – | – | – | – | – | 0.55 | 33.6 [32.6, 34.6] | -2 | 0 / 1 / 1696 | e_grid_edge;alias_ambiguous | 1853 | True |
| TIC260003467.01_pg | B | 99.5 [99.2, 99.8] | 0.16 [0.06, 0.30] | 0.52 [0.46, 0.61] | 143 [136, 151] | 8 [169, 31] | 0.74 [0.63, 0.89] | – | – | – | -3 | 1 / 176 / 1 | gaia_acceleration;alias_ambiguous | 1735 | True |
| TIC229143092.01_pg | T | 66.8 [66.7, 66.9] | 0.63 [0.35, 0.91] | – | – | – | – | 55 [47, 63] | 0.77 | 239.7 [142.5, 1194.2] | -3 | 58 / 5 / 38 | alias_ambiguous | 1133 | True |
| TIC11286209.01_pg | B | 9.8 [9.8, 9.9] | 0.92 [0.86, 0.94] | 0.66 [0.49, 0.89] | 88 [83, 91] | 42 [33, 48] | 49.13 [26.86, 93.67] | – | 14.03 | 393.0 [140.4, 2061.2] | -3 | 9 / 36 / 90 | e_grid_edge;alias_ambiguous | 367 | False |
| TIC30028394.01_pg | T | 23.5 [23.4, 23.5] | 0.85 [0.26, 0.94] | 0.24 [0.16, 0.36] | 102 [91, 117] | 108 [95, 131] | 2.29 [1.27, 4.73] | 19 [16, 23] | 0.63 | – | -3 | 45 / 30 / 10 | alias_ambiguous | 570 | False |
| TIC201747686.01_pg | B | 26.4 [26.4, 26.5] | 0.92 [0.81, 0.94] | 0.96 [0.67, 1.33] | 88 [83, 95] | 14 [4, 23] | 3.34 [1.87, 6.10] | – | – | – | -3 | 5 / 99 / 1 | e_grid_edge;alias_ambiguous | 450 | False |
| TIC176874060.01_pg | B | 53.0 [52.6, 53.1] | 0.92 [0.76, 0.94] | – | – | – | – | – | – | – | -4 | 21 / 20 / 24 | alias_ambiguous | 345 | False |
| TIC288507910.01_pg | B | 2300.1 [2209.0, 2346.3] | 0.92 [0.86, 0.94] | 0.78 [0.25, 1.28] | 95 [92, 103] | 111 [84, 134] | 0.23 [0.07, 0.38] | – | – | – | -4 | 1 / 35 / 1 | gaia_acceleration;alias_ambiguous | 464 | False |
| TIC391550834.01_pg | B | 19.1 [19.0, 19.1] | 0.88 [0.66, 0.94] | 0.17 [0.10, 0.23] | 88 [81, 98] | 124 [113, 136] | 20.29 [6.43, 48.43] | – | 0.06 | 7.5 [1.4, 25.0] | -5 | – / 42 / 36 | alias_ambiguous | 459 | False |
| TIC307433122.01_pg | B | 237.7 [235.7, 239.4] | 0.91 [0.80, 0.94] | 0.44 [0.29, 0.62] | 100 [93, 107] | 45 [35, 54] | 0.06 [0.04, 0.08] | – | – | – | -5 | 3 / 73 / 3 |  | 495 | False |
| TIC415783540.01_pg | T | 429.7 [416.7, 459.0] | 0.92 [0.85, 0.94] | 1.42 [1.00, 2.07] | 109 [98, 125] | 150 [139, 159] | 0.62 [0.40, 0.94] | – | – | – | -5 | 19 / 59 / 1 | e_grid_edge;alias_ambiguous | 411 | False |
| TIC259006174.01_pg | B | 1266.6 [1225.8, 1382.9] | 0.92 [0.65, 0.94] | 0.11 [0.06, 0.14] | 123 [113, 136] | 69 [38, 88] | 0.00 [0.00, 0.01] | – | – | – | -5 | 2 / 94 / 6 | gaia_acceleration;alias_ambiguous | 877 | True |
| TIC322650462.01_pg | B | 46.3 [46.2, 46.3] | 0.13 [0.03, 0.30] | – | – | – | – | – | 0.01 | 0.7 [0.6, 0.8] | -6 | – / 8 / 40 |  | 1835 | True |
| TIC161840630.01_pg | T | 540.3 [529.1, 550.4] | 0.92 [0.80, 0.94] | – | – | – | – | 6030 [4373, 8004] | 1000.00 | – | -6 | 31 / 16 / 6 | gaia_acceleration;alias_ambiguous | 468 | False |
| TIC362043085.01_pg | B | 55.7 [55.4, 55.9] | 0.87 [0.55, 0.94] | – | – | – | – | – | 0.06 | 3.9 [1.7, 14.7] | -6 | – / 25 / 43 | gaia_acceleration;alias_ambiguous | 452 | False |
| TIC97833468.01_pg | B | 12.6 [12.5, 12.6] | 0.92 [0.86, 0.94] | – | – | – | – | – | 108.99 | 1083.5 [415.0, 2568.4] | -7 | 3 / 11 / 245 | alias_ambiguous | 321 | False |
| TIC364186197.01_pg | B | 99.6 [99.2, 100.3] | 0.22 [0.07, 0.54] | 0.21 [0.17, 0.26] | 36 [26, 46] | 126 [94, 168] | 0.13 [0.10, 0.16] | – | – | – | -7 | 3 / 94 / 5 | gaia_acceleration;alias_ambiguous | 1042 | True |
| TIC458479571.01_pg | B | 225.2 [223.5, 225.9] | 0.92 [0.82, 0.94] | 0.18 [0.12, 0.24] | 99 [90, 110] | 44 [33, 58] | 0.08 [0.05, 0.11] | – | – | – | -7 | 0 / 88 / 8 | e_grid_edge | 513 | False |
| TIC407147727.01_pg | B | 101.7 [101.4, 102.0] | 0.88 [0.65, 0.94] | 0.47 [0.34, 0.64] | 121 [112, 132] | 6 [167, 26] | 0.17 [0.12, 0.24] | – | – | – | -7 | 3 / 83 / 6 | e_grid_edge;gaia_acceleration;alias_ambiguous | 878 | True |
| TIC323292655.01_pg | B | 100.2 [99.6, 100.7] | 0.30 [0.08, 0.88] | 0.37 [0.32, 0.59] | 115 [108, 124] | 103 [96, 111] | 0.21 [0.18, 0.34] | – | – | – | -7 | 3 / 66 / 10 | gaia_acceleration;alias_ambiguous | 1053 | True |
| TIC290035575.01_pg | T | 7.7 [7.7, 7.7] | 0.93 [0.88, 0.94] | – | – | – | – | 7 [6, 8] | 0.46 | – | -7 | 77 / 8 / 3 | e_grid_edge | 1475 | True |
| TIC153742549.01_pg | T | 279.3 [276.5, 288.7] | 0.92 [0.85, 0.94] | – | – | – | – | 59 [44, 83] | 0.50 | 135.6 [46.0, 250.3] | -7 | 27 / 5 / 30 | alias_ambiguous | 411 | False |
| TIC1449640.01_pg | B | 25.1 [25.0, 25.1] | 0.33 [0.15, 0.55] | 0.12 [0.11, 0.13] | 94 [87, 100] | 80 [73, 87] | 1.08 [0.95, 1.24] | – | – | – | -7 | 2 / 88 / 10 | alias_ambiguous | 1547 | True |
| TIC136317809.01_pg | B | 38.6 [38.4, 38.7] | 0.25 [0.09, 0.84] | – | – | – | – | – | 0.53 | 18.8 [15.3, 61.0] | -7 | 2 / – / 53 |  | 767 | True |
| TIC382067804.01_pg | B | 933.9 [878.5, 984.8] | 0.91 [0.72, 0.94] | 0.12 [0.09, 0.16] | 103 [92, 118] | 0 [164, 15] | 0.05 [0.03, 0.06] | – | – | – | -7 | 1 / 41 / 10 | alias_ambiguous | 396 | False |
| TIC319558164.01_pg | B | 103.1 [102.7, 103.8] | 0.91 [0.71, 0.94] | 0.11 [0.08, 0.15] | 100 [90, 109] | 171 [159, 4] | 0.04 [0.03, 0.06] | – | – | – | -7 | 10 / 41 / 10 | alias_ambiguous | 375 | False |
| TIC407661994.01_pg | B | 377.7 [374.2, 383.0] | 0.89 [0.49, 0.94] | – | – | – | – | – | 5.87 | 98.5 [27.2, 255.2] | -8 | 5 / 14 / 44 |  | 621 | False |
| TIC89045042.01_pg | B | 1275.7 [1148.0, 1590.4] | 0.93 [0.88, 0.94] | 0.18 [0.13, 0.24] | 83 [78, 88] | 171 [162, 1] | 0.02 [0.01, 0.03] | – | – | – | -8 | 11 / 34 / 20 | e_grid_edge;alias_ambiguous | 407 | False |
| TIC267195931.01_pg | B | 78.1 [77.8, 78.4] | 0.19 [0.07, 0.39] | – | – | – | – | – | 0.35 | 9.3 [8.1, 10.7] | -8 | 1 / – / 90 |  | 1676 | True |
| TIC202134374.01_pg | T | 130.9 [129.4, 131.6] | 0.68 [0.30, 0.93] | – | – | – | – | 4048 [3281, 7514] | 1000.00 | – | -8 | 151 / 15 / 2 | alias_ambiguous | 467 | False |
| TIC259373684.01_pg | B | 865.9 [844.6, 879.0] | 0.92 [0.86, 0.94] | – | – | – | – | – | – | – | -9 | 3 / 25 / 7 | e_grid_edge;gaia_acceleration;alias_ambiguous | 935 | True |
| TIC138650903.01_pg | B | 19.1 [19.0, 19.1] | 0.92 [0.83, 0.94] | 5.39 [3.84, 6.56] | 84 [80, 88] | 1 [173, 8] | 66.05 [27.84, 119.17] | – | – | – | -9 | 1 / 71 / 3 | e_grid_edge;alias_ambiguous | 1077 | True |
| TIC317839169.01_pg | B | 72.2 [71.8, 72.6] | 0.70 [0.24, 0.93] | – | – | – | – | – | – | – | -9 | 13 / 16 / 16 | alias_ambiguous | 457 | False |
| TIC362104293.01_pg | B | 261.5 [256.7, 264.9] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | -10 | 2 / 24 / 7 | e_grid_edge;alias_ambiguous | 446 | False |
| TIC93000166.01_pg | T | 191.5 [187.4, 192.8] | 0.92 [0.84, 0.94] | – | – | – | – | 1968 [1597, 2353] | 1000.00 | – | -10 | 35 / 6 / 18 | e_grid_edge;alias_ambiguous | 440 | False |
| TIC396170777.01_pg | B | 42.9 [42.8, 43.1] | 0.92 [0.79, 0.94] | 0.27 [0.19, 0.38] | 106 [97, 120] | 22 [7, 35] | 0.88 [0.58, 1.37] | – | – | – | -11 | 1 / 80 / 6 |  | 399 | False |
| TIC231833204.01_pg | T | 610.5 [574.9, 628.8] | 0.92 [0.87, 0.94] | – | – | – | – | 909 [605, 1379] | 9.85 | – | -11 | 64 / 3 / 2 | e_grid_edge;alias_ambiguous | 421 | False |
| TIC1713419350.01_pg | T | 4.1 [4.1, 4.1] | 0.91 [0.77, 0.94] | – | – | – | – | 18 [16, 21] | 6.28 | – | -11 | 86 / 2 / – | e_grid_edge;alias_ambiguous | 627 | False |
| TIC231860752.01_pg | B | 23.8 [23.7, 23.8] | 0.92 [0.81, 0.94] | 0.33 [0.24, 0.45] | 94 [87, 102] | 63 [54, 73] | 3.19 [2.17, 4.98] | – | – | – | -12 | 8 / 45 / 15 | alias_ambiguous | 388 | False |
| TIC382425148.01_pg | T | 39.4 [39.3, 39.4] | 0.91 [0.78, 0.94] | 0.08 [0.05, 0.11] | 115 [99, 131] | 102 [55, 164] | 0.23 [0.15, 0.34] | 22 [18, 27] | 0.54 | 1583.9 [477.7, 3444.6] | -12 | 43 / 26 / 66 | alias_ambiguous | 579 | False |
| TIC286355915.01_pg | B | 130.0 [129.1, 130.5] | 0.91 [0.61, 0.94] | 0.21 [0.15, 0.40] | 95 [90, 102] | 40 [32, 46] | 0.28 [0.20, 0.58] | – | – | – | -13 | 17 / 86 / 2 | alias_ambiguous | 432 | False |
| TIC53059882.01_pg | B | 63.6 [63.4, 63.7] | 0.46 [0.11, 0.89] | – | – | – | – | – | 0.13 | 3.8 [2.7, 25.1] | -13 | 1 / – / 49 | e_grid_edge | 621 | False |
| TIC60657338.01_pg | B | 32.4 [32.3, 32.4] | 0.92 [0.84, 0.94] | 0.17 [0.12, 0.21] | 106 [102, 114] | 90 [80, 100] | 0.21 [0.14, 0.27] | – | 566.84 | 1396.8 [582.4, 2368.0] | -13 | 14 / 98 / 423 | alias_ambiguous | 605 | False |
| TIC300161053.01_pg | B | 99.3 [98.9, 99.7] | 0.17 [0.05, 0.45] | 0.14 [0.12, 0.17] | 137 [127, 146] | 148 [132, 168] | 0.31 [0.26, 0.39] | – | – | – | -14 | 4 / 62 / 1 | gaia_acceleration;alias_ambiguous | 1529 | True |
| TIC19271382.01_pg | B | 34.7 [34.6, 34.8] | 0.92 [0.84, 0.94] | 0.42 [0.26, 0.57] | 89 [84, 95] | 25 [18, 31] | 7.49 [3.18, 13.87] | – | – | – | -15 | 17 / 35 / 0 | e_grid_edge;alias_ambiguous | 426 | False |
| TIC120826158.01_pg | T | 1175.5 [1144.9, 1240.8] | 0.92 [0.86, 0.94] | – | – | – | – | 11773 [5836, 17639] | 1000.00 | – | -15 | 45 / 9 / 9 | e_grid_edge;alias_ambiguous | 632 | False |
| TIC229864787.01_gaia | G | 6.6 [6.5, 6.6] | 0.92 [0.88, 0.95] | 1.19 [0.82, 2.31] | 87 [69, 94] | 137 [124, 148] | 10.59 [4.82, 59.09] | – | – | – | -15 | 22 / 46 / 4 | alias_ambiguous | 393 | False |
| TIC193537392.01_pg | T | 6.5 [6.5, 6.5] | 0.87 [0.47, 0.93] | – | – | – | – | 37 [31, 43] | 4.67 | – | -15 | 69 / 8 / – | e_grid_edge;alias_ambiguous | 872 | True |
| TIC443055162.01_pg | B | 60.7 [60.5, 61.2] | 0.89 [0.65, 0.94] | 0.14 [0.10, 0.19] | 104 [82, 124] | 161 [142, 2] | 0.04 [0.03, 0.05] | – | – | – | -15 | – / 35 / 4 | e_grid_edge;gaia_acceleration;alias_ambiguous | 505 | False |
| TIC159202185.01_pg | B | 16.0 [16.0, 16.0] | 0.90 [0.56, 0.94] | 3.27 [2.53, 4.38] | 84 [78, 90] | 107 [100, 114] | 2.69 [1.60, 5.17] | – | 0.09 | 20.1 [7.3, 54.6] | -15 | 5 / 77 / 41 | alias_ambiguous | 625 | False |
| TIC423387084.01_pg | B | 4.3 [4.3, 4.3] | 0.92 [0.82, 0.94] | 4.30 [3.10, 6.68] | 70 [54, 82] | 100 [87, 111] | 1000.00 [1000.00, 1000.00] | – | – | – | -15 | 11 / 108 / 7 | alias_ambiguous | 382 | False |
| TIC63451547.01_pg | T | 5.0 [5.0, 5.0] | 0.67 [0.15, 0.93] | – | – | – | – | 77 [64, 93] | 31.34 | – | -16 | 30 / 10 / 9 | alias_ambiguous | 851 | True |
| TIC229687624.01_pg | T | 500.6 [494.9, 505.8] | 0.92 [0.85, 0.94] | – | – | – | – | 7 [6, 8] | 0.03 | – | -16 | 70 / 6 / 2 | e_grid_edge | 697 | True |
| TIC119327278.01_gaia | G | 7.4 [7.4, 7.4] | 0.29 [0.17, 0.42] | – | – | – | – | – | 0.17 | 8.2 [7.3, 9.3] | -16 | 2 / 4 / 111 | gaia_scan_alias;alias_ambiguous | 1406 | True |
| TIC406336313.01_pg | T | 91.6 [91.3, 91.9] | 0.92 [0.82, 0.94] | – | – | – | – | 1692 [1346, 2006] | 1000.00 | – | -17 | 40 / 19 / 2 | e_grid_edge;alias_ambiguous | 467 | False |
| TIC402107145.01_pg | T | 6.0 [6.0, 6.1] | 0.84 [0.44, 0.93] | – | – | – | – | – | 2.48 | 225.3 [27.2, 703.1] | -17 | 11 / – / 49 | alias_ambiguous | 422 | False |
| TIC172517058.01_pg | T | 1286.0 [1055.4, 1367.3] | 0.92 [0.83, 0.94] | – | – | – | – | 21 [13, 33] | 0.02 | – | -17 | 37 / 4 / 1 | e_grid_edge;alias_ambiguous | 337 | False |
| TIC14948284.01_gaia | G | 54.6 [54.5, 54.8] | 0.92 [0.87, 0.95] | – | – | – | – | 3917 [3060, 4942] | 1000.00 | – | -18 | 34 / 11 / 10 | alias_ambiguous | 493 | False |
| TIC4247738.01_pg | B | 2411.3 [2210.8, 2500.6] | 0.91 [0.80, 0.94] | 2.15 [0.78, 4.70] | 98 [89, 110] | 138 [97, 6] | 0.15 [0.05, 0.36] | – | – | – | -18 | 9 / 38 / – | e_grid_edge;beyond_gaia_baseline;gaia_acceleration;alias_ambiguous | 491 | False |
| TIC224607716.01_gaia | G | 73.8 [73.7, 73.9] | 0.93 [0.86, 0.95] | 0.66 [0.47, 0.81] | 57 [42, 67] | 162 [102, 22] | 2.05 [1.35, 2.74] | 21 [15, 26] | 0.52 | – | -19 | 29 / 111 / 4 |  | 364 | False |
| TIC288882010.01_pg | B | 19.7 [19.7, 19.7] | 0.90 [0.78, 0.94] | 0.90 [0.62, 1.17] | 99 [94, 104] | 72 [64, 80] | 17.39 [7.49, 35.40] | – | – | – | -19 | 2 / 85 / 2 | gaia_acceleration;alias_ambiguous | 534 | False |
| TIC350618622.01_pg | B | 896.5 [871.6, 932.5] | 0.92 [0.87, 0.94] | 0.26 [0.19, 0.36] | 96 [80, 114] | 23 [3, 43] | 0.03 [0.02, 0.04] | – | – | – | -20 | 2 / 26 / 5 | e_grid_edge;gaia_acceleration | 453 | False |
| TIC428257299.01_pg | B | 9.0 [9.0, 9.0] | 0.93 [0.84, 0.94] | 0.59 [0.48, 0.72] | 101 [95, 107] | 103 [96, 111] | 58.43 [32.68, 102.44] | – | – | – | -20 | 1 / 135 / 4 | gaia_acceleration;alias_ambiguous | 476 | False |
| TIC13062697.01_pg | B | 24.8 [24.8, 24.9] | 0.83 [0.22, 0.93] | – | – | – | – | – | – | – | -20 | – / 18 / 13 | gaia_acceleration;alias_ambiguous | 607 | False |
| TIC256640561.01_pg | B | 11.4 [11.4, 11.4] | 0.42 [0.10, 0.93] | 3.64 [2.99, 6.23] | 81 [73, 86] | 22 [14, 30] | 1000.00 [1000.00, 1000.00] | – | – | – | -21 | 1 / 106 / 0 | alias_ambiguous | 741 | True |
| TIC164554097.01_pg | B | 100.0 [99.6, 101.3] | 0.19 [0.04, 0.89] | 0.09 [0.08, 0.13] | 42 [32, 62] | 174 [154, 14] | 0.22 [0.19, 0.33] | – | – | – | -21 | 2 / 79 / 0 | gaia_acceleration | 559 | False |
| TIC61285257.01_pg | T | 15.6 [15.6, 15.6] | 0.80 [0.28, 0.93] | – | – | – | – | 33 [27, 40] | 1.63 | – | -21 | 42 / 19 / – | alias_ambiguous | 834 | True |
| TIC173077938.01_gaia | G | 10.6 [10.6, 10.7] | 0.92 [0.82, 0.94] | – | – | – | – | – | 6.22 | 329.5 [95.9, 913.3] | -21 | 6 / 3 / 47 | e_grid_edge;alias_ambiguous | 394 | False |
| TIC28359831.01_pg | B | 19.7 [19.7, 19.7] | 0.92 [0.82, 0.94] | 0.64 [0.50, 0.90] | 113 [103, 130] | 142 [127, 155] | 26.83 [14.86, 70.68] | – | – | – | -21 | 5 / 109 / 0 | gaia_acceleration;alias_ambiguous | 903 | True |
| TIC409469477.01_pg | T | 3.5 [3.5, 3.5] | 0.93 [0.86, 0.94] | – | – | – | – | – | – | – | -21 | 13 / 11 / 11 | e_grid_edge;alias_ambiguous | 455 | False |
| TIC263925187.01_pg | T | 4.1 [4.1, 4.1] | 0.92 [0.82, 0.94] | – | – | – | – | – | 1.37 | 249.4 [87.8, 733.6] | -22 | 21 / 17 / 33 | e_grid_edge;alias_ambiguous | 410 | False |
| TIC371839073.01_gaia | G | 126.9 [125.9, 127.2] | 0.90 [0.67, 0.94] | – | – | – | – | 107 [90, 122] | 2.10 | – | -22 | 78 / 10 / 2 | e_grid_edge;alias_ambiguous | 580 | False |
| TIC266845051.01_pg | B | 9.9 [9.9, 9.9] | 0.92 [0.83, 0.94] | 0.40 [0.30, 0.54] | 92 [88, 96] | 30 [23, 37] | 4.50 [3.12, 7.04] | – | – | – | -23 | 22 / 56 / 1 | e_grid_edge;alias_ambiguous | 462 | False |
| TIC146344020.01_pg | B | 16.2 [16.1, 16.2] | 0.90 [0.74, 0.94] | – | – | – | – | – | 1.89 | 149.4 [76.7, 480.0] | -23 | 2 / 7 / 52 | e_grid_edge;alias_ambiguous | 429 | False |
| TIC308751185.01_pg | B | 7.7 [7.7, 7.7] | 0.92 [0.76, 0.94] | 2.69 [2.17, 3.42] | 97 [91, 102] | 62 [57, 66] | 1000.00 [1000.00, 1000.00] | – | – | – | -24 | 1 / 308 / 0 | alias_ambiguous | 466 | False |
| TIC394881270.01_pg | B | 798.6 [776.9, 820.7] | 0.91 [0.78, 0.94] | 0.29 [0.19, 0.38] | 88 [84, 93] | 98 [85, 110] | 1.46 [0.90, 2.02] | – | – | – | -24 | 13 / 51 / – | e_grid_edge | 637 | False |
| TIC459809633.01_pg | B | 6.7 [6.6, 6.7] | 0.89 [0.65, 0.94] | 2.43 [1.53, 3.39] | 83 [77, 87] | 75 [64, 80] | 3.15 [1.23, 7.10] | – | – | – | -24 | 14 / 88 / – | alias_ambiguous | 558 | False |
| TIC352951628.01_pg | B | 101.7 [100.8, 102.0] | 0.87 [0.42, 0.94] | 0.64 [0.41, 0.90] | 45 [32, 57] | 38 [6, 86] | 0.95 [0.57, 1.49] | – | – | – | -24 | 1 / 245 / 2 | gaia_acceleration;alias_ambiguous | 946 | True |
| TIC219765652.01_pg | B | 99.0 [98.8, 99.4] | 0.09 [0.03, 0.19] | 0.37 [0.31, 0.42] | 29 [21, 38] | 74 [32, 127] | 0.21 [0.18, 0.25] | – | – | – | -24 | 4 / 201 / 1 | gaia_acceleration;alias_ambiguous | 1918 | True |
| TIC381857817.01_pg | T | 15.4 [15.4, 15.4] | 0.38 [0.12, 0.83] | – | – | – | – | 50 [43, 56] | 1.79 | – | -25 | 65 / 6 / – | alias_ambiguous | 1469 | True |
| TIC347448707.01_pg | B | 16.1 [16.0, 16.1] | 0.92 [0.83, 0.94] | – | – | – | – | – | 0.57 | 69.4 [29.1, 138.3] | -25 | 13 / 1 / 290 | alias_ambiguous | 369 | False |
| TIC454855280.01_pg | B | 100.6 [100.1, 101.1] | 0.92 [0.81, 0.94] | – | – | – | – | 21 [10, 37] | 0.44 | – | -25 | 33 / 12 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 376 | False |
| TIC458859193.01_pg | B | 7.7 [7.7, 7.7] | 0.89 [0.72, 0.94] | 0.44 [0.33, 0.60] | 110 [100, 123] | 27 [9, 42] | 1000.00 [1000.00, 1000.00] | – | – | – | -25 | 0 / 59 / – | e_grid_edge;alias_ambiguous | 375 | False |
| TIC229864787.01_pg | B | 4.7 [4.7, 4.7] | 0.89 [0.28, 0.94] | 1.55 [1.01, 2.26] | 78 [70, 83] | 143 [136, 151] | 33.87 [11.66, 99.08] | – | – | – | -27 | 6 / 43 / 5 | alias_ambiguous | 485 | False |
| TIC141622065.01_pg | T | 36.0 [35.9, 36.0] | 0.91 [0.75, 0.94] | – | – | – | – | 20 [16, 24] | 0.74 | – | -27 | 50 / 10 / 2 | e_grid_edge;gaia_acceleration;alias_ambiguous | 454 | False |
| TIC343667351.01_pg | B | 14.3 [14.3, 14.3] | 0.91 [0.82, 0.94] | 0.68 [0.48, 0.91] | 93 [85, 102] | 57 [43, 69] | 243.00 [91.59, 641.62] | – | 1.39 | 90.9 [36.9, 203.3] | -27 | 0 / 39 / 56 | e_grid_edge;alias_ambiguous | 570 | False |
| TIC343127696.01_pg | B | 24.9 [24.9, 25.0] | 0.89 [0.71, 0.94] | 0.38 [0.27, 0.56] | 95 [80, 108] | 38 [16, 60] | 800.33 [286.19, 1000.00] | – | – | – | -27 | 1 / 64 / – | e_grid_edge;alias_ambiguous | 419 | False |
| TIC120896927.01_pg | B | 58.6 [58.4, 58.7] | 0.92 [0.68, 0.94] | 0.12 [0.09, 0.16] | 87 [77, 97] | 69 [52, 82] | 0.02 [0.02, 0.03] | – | 0.04 | 4.2 [0.8, 8.5] | -28 | 4 / 36 / 30 | e_grid_edge;gaia_acceleration;alias_ambiguous | 453 | False |
| TIC34145330.01_pg | B | 5.5 [5.5, 5.5] | 0.92 [0.86, 0.94] | 0.45 [0.37, 0.55] | 124 [114, 137] | 40 [14, 60] | 12.48 [7.98, 19.17] | – | – | – | -28 | 0 / 107 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 882 | True |
| TIC14826027.01_gaia | G | 5.4 [5.4, 5.4] | 0.93 [0.88, 0.94] | – | – | – | – | – | 1.99 | 257.6 [148.7, 448.0] | -29 | 2 / 5 / 78 | e_grid_edge;alias_ambiguous | 433 | False |
| TIC193994472.01_pg | B | 100.4 [99.0, 101.0] | 0.91 [0.76, 0.94] | – | – | – | – | 59 [46, 84] | 0.78 | – | -29 | 38 / 23 / 1 | e_grid_edge;gaia_acceleration;alias_ambiguous | 385 | False |
| TIC122446076.01_pg | B | 100.6 [100.0, 101.3] | 0.91 [0.72, 0.94] | 0.11 [0.08, 0.15] | 57 [43, 71] | 84 [50, 132] | 0.22 [0.15, 0.30] | – | – | – | -29 | 0 / 54 / 3 | e_grid_edge;gaia_acceleration;alias_ambiguous | 445 | False |
| TIC283390331.01_pg | B | 20.0 [20.0, 20.0] | 0.92 [0.85, 0.94] | 0.16 [0.11, 0.21] | 103 [92, 116] | 105 [92, 115] | 0.78 [0.52, 1.14] | – | – | – | -29 | 15 / 48 / 2 | e_grid_edge;alias_ambiguous | 671 | True |
| TIC1129452.01_pg | B | 57.6 [57.3, 57.8] | 0.91 [0.79, 0.94] | – | – | – | – | – | 15.91 | 305.0 [72.2, 634.1] | -29 | 10 / 10 / 59 | e_grid_edge;alias_ambiguous | 412 | False |
| TIC96106862.01_pg | B | 49.9 [49.8, 50.0] | 0.92 [0.81, 0.94] | 0.31 [0.22, 0.41] | 113 [104, 126] | 14 [172, 32] | 0.43 [0.29, 0.60] | – | – | – | -30 | 1 / 68 / 0 | e_grid_edge;gaia_acceleration;alias_ambiguous | 343 | False |
| TIC379783522.01_pg | B | 33.0 [32.9, 33.0] | 0.65 [0.33, 0.90] | – | – | – | – | – | 0.01 | 0.5 [0.4, 1.7] | -30 | 0 / – / 35 | alias_ambiguous | 728 | True |
| TIC345835653.01_pg | T | 130.3 [127.3, 133.1] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | -30 | 7 / 10 / – | e_grid_edge;alias_ambiguous | 421 | False |
| TIC90836525.01_pg | T | 160.6 [159.8, 161.2] | 0.39 [0.17, 0.84] | – | – | – | – | 213 [169, 265] | 2.02 | – | -32 | 55 / 6 / – | alias_ambiguous | 940 | True |
| TIC286169068.01_pg | B | 326.8 [288.1, 331.4] | 0.91 [0.67, 0.94] | – | – | – | – | – | – | – | -32 | 24 / 24 / 0 | alias_ambiguous | 374 | False |
| TIC288434781.01_pg | T | 87.2 [86.9, 87.5] | 0.91 [0.72, 0.94] | – | – | – | – | 11 [8, 13] | 0.11 | – | -33 | 44 / 9 / 2 | alias_ambiguous | 461 | False |
| TIC64608449.01_gaia | G | 24.8 [24.7, 24.8] | 0.90 [0.55, 0.94] | – | – | – | – | 867 [699, 1033] | 1000.00 | – | -33 | 36 / 2 / 11 | tess_systematics;alias_ambiguous | 427 | False |
| TIC219738202.01_pg | T | 191.8 [190.7, 193.0] | 0.89 [0.57, 0.94] | – | – | – | – | 7 [6, 8] | 0.07 | – | -33 | 54 / 3 / 1 | alias_ambiguous | 577 | False |
| TIC445924091.01_pg | T | 4.4 [4.4, 4.4] | 0.48 [0.11, 0.93] | – | – | – | – | 11 [9, 13] | 1.00 | – | -36 | 45 / 3 / 20 | alias_ambiguous | 674 | True |
| TIC274039489.01_pg | T | 3.5 [3.5, 3.5] | 0.89 [0.70, 0.94] | – | – | – | – | 59 [46, 72] | 76.41 | – | -36 | 27 / 11 / – | e_grid_edge;alias_ambiguous | 395 | False |
| TIC233169434.01_pg | T | 6.0 [6.0, 6.0] | 0.93 [0.86, 0.94] | – | – | – | – | 76 [66, 87] | 162.02 | – | -37 | 61 / 2 / 1 | alias_ambiguous | 586 | False |
| TIC159444225.01_pg | T | 113.7 [112.9, 114.3] | 0.89 [0.59, 0.94] | – | – | – | – | 15 [13, 18] | 0.13 | – | -39 | 50 / 8 / 11 | alias_ambiguous | 458 | False |
| TIC187930369.01_gaia | G | 46.2 [46.1, 46.3] | 0.18 [0.05, 0.92] | – | – | – | – | – | – | – | -39 | 8 / 10 / 18 |  | 632 | False |
| TIC396934949.01_pg | T | 5.0 [5.0, 5.0] | 0.92 [0.82, 0.94] | – | – | – | – | – | – | – | -39 | 11 / 7 / 20 | alias_ambiguous | 410 | False |
| TIC117234769.01_pg | B | 11.6 [11.6, 11.8] | 0.91 [0.80, 0.94] | – | – | – | – | – | 0.08 | 14.3 [3.7, 38.4] | -40 | 2 / 16 / 43 | alias_ambiguous | 337 | False |
| TIC420962954.01_pg | B | 143.3 [141.5, 145.6] | 0.90 [0.18, 0.94] | – | – | – | – | – | 1000.00 | 1096.2 [184.5, 3458.5] | -41 | 6 / 4 / 27 | alias_ambiguous | 457 | False |
| TIC202291965.01_pg | B | 13.0 [12.9, 13.0] | 0.91 [0.79, 0.94] | 0.47 [0.33, 0.63] | 85 [72, 98] | 83 [67, 98] | 1.24 [0.81, 1.84] | – | – | – | -42 | 5 / 40 / 5 | e_grid_edge;gaia_acceleration;alias_ambiguous | 422 | False |
| TIC329248002.01_pg | T | 20.8 [20.7, 20.8] | 0.88 [0.58, 0.94] | – | – | – | – | 21 [17, 25] | 0.87 | – | -44 | 43 / 4 / 6 |  | 571 | False |
| TIC281948821.01_pg | B | 1.4 [1.4, 1.4] | 0.74 [0.25, 0.92] | 0.19 [0.14, 0.29] | 125 [108, 141] | 159 [111, 25] | 1000.00 [903.80, 1000.00] | – | – | – | -44 | 1 / 51 / – |  | 526 | False |
| TIC233282561.01_pg | B | 17.4 [17.4, 17.5] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | -44 | 22 / 11 / 22 | e_grid_edge;alias_ambiguous | 584 | False |
| TIC144336221.01_gaia | G | 99.4 [98.8, 99.7] | 0.93 [0.86, 0.94] | – | – | – | – | – | – | – | -45 | 5 / 7 / 16 | e_grid_edge;alias_ambiguous | 389 | False |
| TIC13070701.01_pg | B | 5.5 [5.5, 5.5] | 0.91 [0.75, 0.94] | 0.60 [0.36, 0.83] | 78 [68, 86] | 127 [106, 141] | 95.56 [22.66, 237.62] | – | 0.33 | 44.0 [22.7, 151.0] | -46 | 1 / 33 / 32 | e_grid_edge;gaia_acceleration;alias_ambiguous | 358 | False |
| TIC233531814.01_pg | T | 820.0 [698.0, 857.1] | 0.89 [0.64, 0.94] | – | – | – | – | 28 [22, 36] | 0.05 | – | -47 | 39 / 7 / – | e_grid_edge;alias_ambiguous | 441 | False |
| TIC172171873.01_gaia | G | 60.8 [60.3, 61.2] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | -49 | 2 / 8 / 8 | alias_ambiguous | 360 | False |
| TIC57297550.01_gaia | G | 272.1 [264.9, 285.9] | 0.90 [0.41, 0.94] | – | – | – | – | – | 37.24 | 234.8 [24.4, 608.5] | -50 | 3 / 1 / 115 | gaia_acceleration;alias_ambiguous | 363 | False |
| TIC88118399.01_gaia | G | 8.2 [8.2, 8.3] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | -50 | 9 / 12 / 9 | alias_ambiguous | 352 | False |
| TIC40378419.01_gaia | G | 29.9 [29.8, 30.0] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | -50 | 0 / 14 / 11 | alias_ambiguous | 392 | False |
| TIC390632932.01_gaia | G | 2.0 [2.0, 2.0] | 0.92 [0.84, 0.94] | – | – | – | – | – | 222.63 | 2573.8 [580.2, 6741.9] | -51 | 0 / 11 / 77 | alias_ambiguous | 327 | False |
| TIC103683084.01_gaia | G | 28.1 [28.0, 28.4] | 0.92 [0.84, 0.94] | – | – | – | – | – | – | – | -51 | 3 / 8 / 12 | e_grid_edge;alias_ambiguous | 357 | False |
| TIC57297550.01_pg | B | 16.7 [16.7, 16.7] | 0.90 [0.68, 0.94] | – | – | – | – | – | – | – | -51 | 18 / 24 / 7 | gaia_acceleration;alias_ambiguous | 401 | False |
| TIC10467747.01_pg | B | 2.1 [2.1, 2.1] | 0.92 [0.85, 0.94] | 1.27 [0.93, 1.77] | 78 [69, 85] | 54 [35, 76] | 74.13 [29.98, 192.05] | – | – | – | -51 | 21 / 56 / 6 | e_grid_edge;alias_ambiguous | 721 | True |
| TIC396953669.01_pg | T | 2.5 [2.4, 2.5] | 0.92 [0.72, 0.94] | – | – | – | – | – | – | – | -53 | 16 / 8 / 19 | e_grid_edge;alias_ambiguous | 333 | False |
| TIC1981434198.01_pg | T | 68.1 [67.9, 68.3] | 0.77 [0.37, 0.92] | – | – | – | – | 19 [16, 22] | 0.25 | – | -55 | 50 / 5 / – |  | 579 | False |
| TIC99746674.01_pg | T | 6.5 [6.5, 6.5] | 0.92 [0.83, 0.94] | – | – | – | – | – | – | – | -58 | 12 / 12 / 15 | e_grid_edge;alias_ambiguous | 394 | False |
| TIC379215982.01_gaia | G | 64.3 [63.9, 66.0] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | -58 | 7 / 9 / 3 | e_grid_edge;alias_ambiguous | 329 | False |
| TIC103566595.01_gaia | G | 68.1 [65.8, 68.4] | 0.92 [0.86, 0.94] | – | – | – | – | – | – | – | -58 | 2 / 9 / 4 | gaia_scan_alias;e_grid_edge;alias_ambiguous | 320 | False |
| TIC373693175.01_gaia | G | 13.4 [13.4, 13.5] | 0.91 [0.83, 0.94] | 0.07 [0.05, 0.09] | 88 [78, 96] | 46 [37, 59] | 0.29 [0.19, 0.41] | – | – | – | -59 | 1 / 29 / 8 | e_grid_edge;alias_ambiguous | 436 | False |
| TIC146597035.01_gaia | G | 26.0 [25.9, 26.1] | 0.92 [0.82, 0.94] | – | – | – | – | – | – | – | -60 | 5 / 5 / 9 | p1_harmonic;alias_ambiguous | 402 | False |
| TIC47831368.01_gaia | G | 3.2 [3.2, 3.2] | 0.92 [0.82, 0.94] | – | – | – | – | – | 0.72 | 133.9 [36.0, 269.1] | -64 | 1 / 21 / 30 | alias_ambiguous | 327 | False |
| TIC95525590.01_gaia | G | 2.6 [2.6, 2.6] | 0.91 [0.81, 0.94] | – | – | – | – | – | – | – | -66 | 7 / 18 / 15 | alias_ambiguous | 380 | False |
| TIC240706234.01_gaia | G | 1.2 [1.2, 1.2] | 0.92 [0.85, 0.94] | – | – | – | – | – | – | – | -86 | 1 / 18 / 9 | alias_ambiguous | 305 | False |

## Notes

- The analytic FAP assumes each data set's scaled residuals are white; TESS eclipse times carry spot noise, so the empirical FAP (residuals permuted, eclipse-time residuals kept within their sector) is the check on it.
- Not modelled: the third body's dynamical pull on the eclipse times (compare step 13's dyn_etv_s with the light-time amplitude), apsidal motion, period changes beyond the quadratic term of semi-detached pairs.
- Astrometric transits and RVs inside the TESS eclipses are left out (--keep-eclipse-points keeps them).
- beta and the branch it picks (light centre following the EB or the third star) are set by the prior (--light ms / ms-upper / free / dark), not by these data; M3 is not affected when the eclipse times or RVs measure the EB's motion. Under 'ms' a companion above 1.4 Msun must shine like a main-sequence star (within a factor 3).
- Flags not blocking a fit: beyond_gaia_baseline (P2 > 1900 d: Gaia sees an arc, slow period changes mimic such orbits), gaia_acceleration (Gaia gave the source an acceleration solution), alias_ambiguous (a second joint peak at least 0.8 as high), e_grid_edge, longer_than_data.

