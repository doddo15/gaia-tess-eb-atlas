# Epoch-RV fits on TESS ephemerides: 30 EBs (30 double-lined, 0 single-lined)

- Times: auto: 18 strongest short-period systems; capped χ² 9737 with the correction added, 9689 without; 'add' fits better in 6 of 18 -> not adding obs_time_bary_corr
- Eccentric orbit preferred (ΔBIC > 10): 27
- Components relabelled (Gaia's primary is eclipsed at the secondary eclipse): 20
- Single-lined fits with K1 < 0 (visible star eclipsed at the secondary eclipse, or times off): 0
- Double-lined fits whose two K have opposite signs (not a clean SB2 fit): 0
- Period doubled (2 × TESS fits better): 2
- χ²ν < 10 and none of the problems above: 11

- K1 ours / Gaia's: median 1.003, 16–84% 1.000–1.008 (11 EBs)
- K2 ours / Gaia's: median 1.000, 16–84% 0.994–1.005 (11 EBs)

## Double-lined masses: 11 EBs

| eb_id | P (d) | e | K1 | K2 | M1 sin³i | M2 sin³i | i (Gaia EB) | M1 | M2 | χ²ν | pts | class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC102691227.01 | 2.4197 | 0.000 | 103.5±0.4 | 109.4±0.3 | 1.243±0.008 | 1.176±0.009 | nan | nan | nan | 4.6 | 62 | consistent |
| TIC103605167.01 | 8.4569 | 0.372 | 84.0±0.5 | 85.4±0.5 | 1.719±0.023 | 1.690±0.023 | nan | nan | nan | 4.2 | 42 | consistent |
| TIC112099606.01 | 10.2870 | 0.170 | 77.5±0.2 | 77.5±0.2 | 1.898±0.012 | 1.898±0.012 | nan | nan | nan | 3.1 | 50 | consistent |
| TIC117175528.01 | 2.2542 | 0.052 | 123.0±1.3 | 125.2±1.3 | 1.795±0.041 | 1.762±0.041 | nan | nan | nan | 4.8 | 56 | consistent |
| TIC129409890.01 | 7.3515 | 0.289 | 95.5±0.2 | 93.6±0.5 | 2.238±0.026 | 2.284±0.017 | nan | nan | nan | 4.6 | 75 | consistent |
| TIC136879755.01 | 1.5015 | 0.000 | 94.3±1.8 | 102.1±1.3 | 0.613±0.020 | 0.566±0.023 | nan | nan | nan | 6.8 | 52 | consistent |
| TIC137501278.01 | 4.2708 | 0.005 | 79.1±0.5 | 91.7±0.4 | 1.184±0.013 | 1.021±0.013 | nan | nan | nan | 6.8 | 64 | not_covered |
| TIC139721086.01 | 8.9737 | 0.278 | 67.1±0.2 | 76.0±0.2 | 1.282±0.008 | 1.131±0.008 | nan | nan | nan | 7.6 | 58 | consistent |
| TIC141268467.01 | 4.1811 | 0.000 | 87.7±0.2 | 90.5±0.2 | 1.246±0.006 | 1.208±0.006 | nan | nan | nan | 3.5 | 72 | consistent |
| TIC144539611.01 | 3.9810 | 0.007 | 70.7±0.4 | 78.0±0.5 | 0.711±0.009 | 0.645±0.008 | nan | nan | nan | 8.0 | 74 | consistent |
| TIC148914403.01 | 18.2902 | 0.400 | 57.6±0.2 | 57.2±0.2 | 1.102±0.007 | 1.110±0.007 | nan | nan | nan | 4.1 | 56 | not_covered |

Masses are M sin³i from the velocities alone; M1, M2 divide by sin³i from Gaia's own eclipsing-binary solution where there is one. Check the page of any system before using its masses.

