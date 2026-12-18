# Step 20: what the by-eye vetting says

Verdicts per sheet (fits):

| sheet | good | unsure | bad |
|---|---|---|---|
| new | 81 | 25 | 56 |
| gaia | 243 | 77 | 14 |
| disagree | 19 | 16 | 25 |
| near | 56 | 44 | 24 |

13 fits noted CBTS ('could be the same' orbit as Gaia's, which the coverage cannot rule in or out) count as agreeing with Gaia.

One disposition per EB (its best-judged fit). Good fits by evidence: tess+gaia, TESS eclipse times and Gaia data (or Gaia's own orbit) see the same orbit; gaia, Gaia data only; tess, eclipse times only. 'new': no Gaia outer orbit for the EB.

| disposition | EBs | new | with a Gaia outer orbit |
|---|---|---|---|
| good, tess+gaia | 230 | 45 | 185 |
| good, gaia | 91 | 12 | 79 |
| good, tess | 43 | 43 | 0 |
| unsure (candidate) | 135 | 39 | 96 |
| bad (rejected) | 99 | 69 | 30 |

49 good EBs come from fits that did not converge (the 'near' sheet): their periods hold, their uncertainties are not reliable.

How often a vetted fit was judged good (all sheets, fits), by what the pipeline knew:

| split | value | fits | good | unsure | bad | good % |
|---|---|---|---|---|---|---|
| model | kepler | 364 | 145 | 123 | 96 | 40 |
| model | physical | 316 | 254 | 39 | 23 | 80 |
| data sets with the signal | astrometry | 174 | 36 | 90 | 48 | 21 |
| data sets with the signal | astrometry+rv | 75 | 55 | 9 | 11 | 73 |
| data sets with the signal | none | 7 | 1 | 2 | 4 | 14 |
| data sets with the signal | rv | 19 | 8 | 4 | 7 | 42 |
| data sets with the signal | timing | 89 | 45 | 18 | 26 | 51 |
| data sets with the signal | timing+astrometry | 246 | 192 | 32 | 22 | 78 |
| data sets with the signal | timing+astrometry+rv | 68 | 60 | 7 | 1 | 88 |
| data sets with the signal | timing+rv | 2 | 2 | 0 | 0 | 100 |
| Delta BIC | 100-1000 | 446 | 272 | 114 | 60 | 61 |
| Delta BIC | 30-100 | 99 | 38 | 34 | 27 | 38 |
| Delta BIC | < 30 | 29 | 1 | 3 | 25 | 3 |
| Delta BIC | > 1000 | 106 | 88 | 11 | 7 | 83 |

## Masses (good physical-model fits, M3 measured)

226 fits: M12 from SB2 RVs 15; M12 pinned by the fit, with Gaia's RVs of a known star giving the velocity scale, 10 (the third star's RVs in 10); M12 the assumed value 198 (only M3 measured); M12 pulled more than 3 prior widths from its prior 3 (model trouble, left out of the figure: TIC33862174.01 (8.03 Msun), TIC435715608.01 (0.39 Msun), TIC99013269.01 (0.11 Msun)). Both masses measured:

| eb_id | mass class | M12 source | P2 (d) | M12 (Msun) | M3 (Msun) | M3/M12 | converged |
|---|---|---|---|---|---|---|---|
| TIC140212820.01 | dynamical | Teff guess | 433.9 | 1.80 [1.70, 1.93] | 2.03 [1.95, 2.15] | 1.13 | True |
| TIC193822785.01 | dynamical | Teff guess | 545.7 | 1.09 [1.02, 1.18] | 0.91 [0.87, 0.96] | 0.84 | True |
| TIC197886566.01 | dynamical | Teff guess | 2370.1 | 1.50 [1.45, 1.54] | 1.16 [1.13, 1.18] | 0.77 | True |
| TIC231922417.01 | dynamical | Teff guess | 66.9 | 2.96 [2.77, 3.21] | 2.23 [2.08, 2.41] | 0.75 | True |
| TIC264508409.01 | dynamical | Teff guess | 547.6 | 0.91 [0.87, 0.94] | 1.19 [1.18, 1.20] | 1.32 | True |
| TIC270507305.01 | dynamical | Teff guess | 1369.8 | 1.35 [1.28, 1.39] | 1.18 [1.15, 1.20] | 0.88 | True |
| TIC332488398.01 | dynamical | Teff guess | 1359.9 | 0.70 [0.62, 0.78] | 0.50 [0.45, 0.55] | 0.72 | True |
| TIC365301387.01 | dynamical | Teff guess | 212.0 | 1.20 [1.09, 1.31] | 0.78 [0.74, 0.83] | 0.66 | True |
| TIC438071843.01 | dynamical | Teff guess | 1346.0 | 1.58 [1.42, 1.75] | 1.11 [1.02, 1.19] | 0.70 | True |
| TIC76989773.01 | dynamical | Teff guess | 1195.9 | 0.85 [0.82, 0.89] | 0.85 [0.80, 0.88] | 0.99 | True |
| TIC178858648.01 | sb2 | Gaia inner SB2 | 2556.1 | 2.79 [2.53, 3.06] | 0.53 [0.49, 0.60] | 0.19 | True |
| TIC219222201.01 | sb2 | Gaia inner SB2 | 2473.8 | 3.28 [2.97, 3.60] | 0.74 [0.66, 0.85] | 0.23 | True |
| TIC219843981.01 | sb2 | Gaia inner SB2 | 636.8 | 1.31 [1.18, 1.46] | 1.29 [0.96, 1.48] | 0.98 | True |
| TIC229910746.01 | sb2 | our RV fit | 1788.2 | 2.11 [2.01, 2.20] | 0.57 [0.55, 0.60] | 0.27 | True |
| TIC231010756.01 | sb2 | Gaia inner SB2 | 2286.5 | 1.31 [1.18, 1.44] | 0.36 [0.34, 0.39] | 0.28 | True |
| TIC255802749.01 | sb2 | Gaia inner SB2 | 173.8 | 4.00 [3.62, 4.40] | 1.01 [0.93, 1.08] | 0.25 | True |
| TIC27654882.01 | sb2 | Gaia inner SB2 | 2381.4 | 1.63 [1.49, 1.80] | 0.83 [0.79, 0.88] | 0.51 | True |
| TIC292013448.01 | sb2 | Gaia inner SB2 | 1601.9 | 4.20 [3.78, 4.58] | 1.11 [0.86, 1.50] | 0.26 | True |
| TIC294197236.01 | sb2 | our RV fit | 1694.4 | 2.34 [2.21, 2.47] | 0.68 [0.61, 0.77] | 0.29 | True |
| TIC298246821.01 | sb2 | Gaia inner SB2 | 469.4 | 1.55 [1.37, 1.72] | 0.23 [0.19, 0.28] | 0.15 | False |
| TIC353650675.01 | sb2 | Gaia inner SB2 | 1214.1 | 1.34 [1.22, 1.48] | 0.50 [0.47, 0.53] | 0.37 | True |
| TIC366972961.01 | sb2 | Gaia inner SB2 | 1445.6 | 2.51 [2.28, 2.77] | 0.91 [0.86, 0.96] | 0.36 | True |
| TIC38699825.01 | sb2 | Gaia inner SB2 | 1471.0 | 3.19 [2.86, 3.48] | 0.73 [0.69, 0.77] | 0.23 | True |
| TIC461662516.01 | sb2 | Gaia inner SB2 | 21.6 | 1.68 [1.53, 1.88] | 0.49 [0.32, 1.98] | 0.29 | False |
| TIC7849727.01 | sb2 | our RV fit | 245.3 | 2.77 [2.63, 2.92] | 0.34 [0.32, 0.35] | 0.12 | True |

## Outer inclinations (good fits that measure i)

The eclipsing pairs are edge-on, so |cos i_out| near 0 means a nearly coplanar outer orbit; random orientations give |cos i| uniform (20% below 0.2). The eclipse times favour edge-on outer orbits (their light-time amplitude goes as sin i), so the subset found without them is shown too.

| sample | n | median \|cos i\| | \|cos i\| < 0.2 | KS D | KS p (against random) |
|---|---|---|---|---|---|
| all | 307 | 0.27 | 43% | 0.26 | 4.9e-18 |
| found without eclipse times | 81 | 0.32 | 41% | 0.22 | 4.5e-04 |

## Mutual inclinations (one per EB)

33 EBs (26 from step 20's joint fits, 7 from step 18); median 25 deg; below 10 deg 9% (random 1.5%), below 20 deg 36% (random 6%), 40-60 deg 9% (random 27%); KS against random (cos i_m uniform): D = 0.62, p = 7.9e-12. Folded to 0-90 deg: prograde and retrograde are not told apart. Where both steps measured it (2 EBs) they differ by a median 10 deg.

| eb_id | source | method | i_m (deg) | P2 (d) | verdict |
|---|---|---|---|---|---|
| TIC426541180.01 | step 18 | multiple | 3 (3-3) | 365 | good |
| TIC418292424.01 | step 20 | joint fit | 6 (3-11) | 1357 | good |
| TIC265613590.01 | step 20 | joint fit | 8 (6-10) | 794 | good |
| TIC382069435.01 | step 20 | joint fit | 11 (6-16) | 985 | good |
| TIC455769191.01 | step 18 | epoch_fit | 11 (5-17) | 117 | unsure |
| TIC309434176.01 | step 20 | joint fit | 12 (7-16) | 1082 | good |
| TIC370678161.01 | step 20 | joint fit | 12 (7-19) | 491 | good |
| TIC140659978.01 | step 20 | joint fit | 13 (6-21) | 952 | good |
| TIC371839073.01 | step 18 | gaia_pair | 13 (7-20) | 131 | not vetted |
| TIC357979050.01 | step 20 | joint fit | 14 (7-23) | 2296 | good |
| TIC167756615.01 | step 18 | epoch_fit | 15 (9-22) | 935 | unsure |
| TIC166624433.01 | step 20 | joint fit | 19 (11-26) | 174 | good |
| TIC121420805.01 | step 20 | joint fit | 20 (14-25) | 452 | good |
| TIC258837989.01 | step 20 | joint fit | 20 (13-28) | 382 | good |
| TIC333868181.01 | step 20 | joint fit | 24 (17-29) | 2277 | good |
| TIC164557531.01 | step 20 | joint fit | 24 (19-31) | 1171 | good |
| TIC5981829.01 | step 20 | joint fit | 25 (12-53) | 1169 | good |
| TIC167208380.01 | step 20 | joint fit | 27 (21-34) | 909 | good |
| TIC417175621.01 | step 20 | joint fit | 29 (15-46) | 544 | good |
| TIC468754960.01 | step 20 | joint fit | 30 (22-37) | 919 | good |
| TIC116417661.01 | step 18 | epoch_fit | 33 (26-40) | 352 | good |
| TIC409934687.01 | step 18 | epoch_fit | 34 (27-41) | 662 | good |
| TIC166773165.01 | step 20 | joint fit | 35 (31-39) | 2280 | good |
| TIC231010756.01 | step 20 | joint fit | 38 (34-42) | 2286 | good |
| TIC237069277.01 | step 20 | joint fit | 39 (35-43) | 2315 | good |
| TIC452563490.01 | step 20 | joint fit | 39 (31-49) | 598 | good |
| TIC470208013.01 | step 20 | joint fit | 40 (33-45) | 2220 | good |
| TIC337470211.01 | step 20 | joint fit | 40 (33-47) | 1563 | good |
| TIC333127661.01 | step 20 | joint fit | 44 (41-47) | 1973 | good |
| TIC415469752.01 | step 18 | multiple | 51 (51-51) | 1784 | unsure |
| TIC120251815.01 | step 20 | joint fit | 51 (24-75) | 570 | good |
| TIC291145873.01 | step 20 | joint fit | 63 (58-68) | 2364 | good |
| TIC343757299.01 | step 20 | joint fit | 67 (61-73) | 1677 | good |
