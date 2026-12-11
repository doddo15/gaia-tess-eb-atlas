# Gaia orbits on TESS EBs: inner pairs, third bodies, alignment (2925 solution–EB pairs, 2156 EBs)

- t_periastron zero point: gaia_source.ref_epoch = J2017.5. Astrometric semi_major_axis taken as the photocentre a0 in mas.
- Predicted light time: from K where Gaia measured one (exact for the star whose lines Gaia measured), else from the photocentre orbit (a lower limit if the EB gives most of the light; sign arbitrary, Gaia gives the node in [0°, 180°)).
- One Gaia source often has several solutions (Orbital, OrbitalAlternative, AstroSpectroSB1, RVS): counts below are per solution *and* per EB; the alignment test uses one orbit per EB.

| class | solutions | EBs | meaning |
|---|---|---|---|
| inner | 1990 | 1707 | the eclipsing pair's own orbit (P = TESS P or a simple multiple) |
| outer_confirmed | 114 | 85 | third body; TESS eclipse times follow Gaia's orbit |
| outer_candidate | 341 | 219 | third body: stable, not an alias, timing test not decisive |
| outer_suspect | 203 | 148 | near a scanning alias, beyond the baseline, low significance, or timing amplitude no orbit allows |
| outer_unstable | 33 | 28 | too close to the inner pair to be a stable third body: not this EB's companion |
| outer_contradicted | 11 | 9 | TESS timings rule out the predicted light-time effect |
| other_star | 128 | 80 | the triage says Gaia does not see the eclipsing star |
| unrelated | 105 | 87 | period neither a TESS multiple nor long enough for a third body |

17 solutions (12 EBs) are suspect because the timing amplitude is larger than any third body allows at that period (a degenerate fit over a short span, apsidal motion or a bad ephemeris).

## Outer vs inner orbits (confirmed + candidates, per solution)

- P_out / P_in: median 498, 16–84% 112–1302
- P_out: median 767 d; e_out median 0.34
- third-body mass (astrometric, dark-companion; wrong where the third star gives most of the light): median 0.53 M☉ (EB masses: Gaia inner SB2 20, Teff guess 430, assumed 2 Msun 1, our RV fit 4)
- Confirmed but with dynamical timing variations ≳ 30% of the light time (P_out/P_in small): TIC220318793.01, TIC237234024.01, TIC255802749.01, TIC265274458.01, TIC276162169.01, TIC278068108.01, TIC373844472.01, TIC63192395.01; their amplitudes are not pure light time.

## Whose velocities does Gaia measure on the outer orbit?

A spectroscopic outer orbit fixes the sign of the light-time curve. In phase: Gaia's RVs are the EB's and fitted/predicted should be ~1. In antiphase: they are the third star's, and |fitted/predicted| = M3/M12 (the outer orbit becomes double-lined: both masses, and with Gaia's inclination true masses). β_G: the third star's share of the G light, from the photocentre orbit.

- RVs of the EB: 6 EBs; of the third star: 19 EBs
- Gaia eclipse shallower than TESS (third light) among them: EB 0, third star 4

| eb_id | Gaia solution | class | P_in (d) | P_out (d) | i_out | fit / predicted (s) | RVs of | q_out = M3/M12 | M12 (M☉) | M3 (M☉) | β_G | triage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC140212820.01 | AstroSpectroSB1 | confirmed | 0.778 | 434 | 97° | -274 ± 53 / 396 | third star | 0.69 | 1.04 | 0.72 | 0.94 | not_covered |
| TIC193822785.01 | AstroSpectroSB1 | confirmed | 0.967 | 546 | 80° | -345 ± 22 / 452 | third star | 0.76 | 1.09 | 0.83 | 0.88 | shallower_in_gaia |
| TIC231922417.01 | AstroSpectroSB1 | candidate | 0.687 | 67 | 84° | -104 ± 30 / 154 | third star | 0.67 | 2.51 | 1.68 | 0.81 | consistent |
| TIC264508409.01 | AstroSpectroSB1 | confirmed | 0.974 | 548 | 155° | -187 ± 20 / 190 | third star | 0.99 | 1.29 | 1.27 | 1.03 | consistent |
| TIC270507305.01 | AstroSpectroSB1 | confirmed | 1.228 | 1366 | 84° | -508 ± 21 / 923 | third star | 0.55 | 1.11 | 0.61 | 0.88 | shallower_in_gaia |
| TIC332488398.01 | AstroSpectroSB1 | confirmed | 2.084 | 1292 | 88° | -953 ± 33 / 813 | third star | 1.17 | 1.64 | 1.92 | 0.94 | shallower_in_gaia |
| TIC373844472.01 | AstroSpectroSB1 | confirmed | 1.839 | 176 | 95° | -401 ± 17 / 178 | third star | 2.25 | 2.11 | 4.75 | 0.97 | shallower_in_gaia |
| TIC417497545.01 | AstroSpectroSB1 | candidate | 4.758 | 924 | 108° | -719 ± 21 / 1079 | third star | 0.67 | 5.10 | 3.40 | 0.80 | consistent |
| TIC438071843.01 | AstroSpectroSB1 | confirmed | 5.242 | 1348 | 95° | -697 ± 8 / 941 | third star | 0.74 | 1.51 | 1.12 | 0.82 | not_covered |
| TIC76989773.01 | AstroSpectroSB1 | confirmed | 3.538 | 1195 | 94° | -658 ± 26 / 644 | third star | 1.02 | 0.83 | 0.85 | 0.98 | not_covered |
| TIC229751802.01 | SB1 | confirmed | 0.516 | 217 | nan° | -218 ± 8 / 286 | third star | 0.76 | 1.65 sin³i | 1.26 sin³i | nan | consistent |
| TIC365301387.01 | SB1 | candidate | 0.275 | 212 | nan° | -211 ± 44 / 239 | third star | 0.88 | 1.16 sin³i | 1.03 sin³i | nan | consistent |
| TIC394452884.01 | SB1 | confirmed | 0.303 | 488 | nan° | -373 ± 4 / 461 | third star | 0.81 | 1.44 sin³i | 1.17 sin³i | nan | consistent |
| TIC103566595.01 | RVS | candidate | 4.195 | 67 | 51° | -175 ± 52 / 17 | third star | 10.52 | 0.31 | 3.23 | nan | consistent |
| TIC138971570.01 | RVS | confirmed | 1.502 | 1354 | 108° | -624 ± 8 / 1075 | third star | 0.58 | 2.12 | 1.23 | nan | consistent |
| TIC140212820.01 | RVS | candidate | 0.778 | 434 | 97° | -276 ± 56 / 393 | third star | 0.70 | 1.03 | 0.72 | nan | not_covered |
| TIC193822785.01 | RVS | confirmed | 0.967 | 546 | 80° | -348 ± 22 / 448 | third star | 0.78 | 1.07 | 0.83 | nan | shallower_in_gaia |
| TIC237130278.01 | RVS | candidate | 0.413 | 509 | 76° | +512 ± 108 / 268 | EB | nan | nan sin³i | nan sin³i | nan | consistent |
| TIC245950209.01 | RVS | confirmed | 0.993 | 543 | 104° | +330 ± 4 / 207 | EB | nan | nan sin³i | nan sin³i | nan | deeper_in_gaia |
| TIC261746657.01 | RVS | confirmed | 1.317 | 397 | 128° | -152 ± 9 / 228 | third star | 0.67 | 0.47 | 0.31 | nan | consistent |
| TIC264508409.01 | RVS | confirmed | 0.974 | 549 | 155° | -180 ± 19 / 188 | third star | 0.96 | 1.16 | 1.11 | nan | consistent |
| TIC269762258.01 | RVS | confirmed | 1.325 | 434 | 154° | -111 ± 11 / 117 | third star | 0.95 | 0.41 | 0.38 | nan | not_covered |
| TIC270507305.01 | RVS | confirmed | 1.228 | 1366 | 84° | -508 ± 21 / 934 | third star | 0.54 | 1.14 | 0.62 | nan | shallower_in_gaia |
| TIC303441920.01 | RVS | candidate | 0.918 | 489 | 152° | +184 ± 28 / 236 | EB | nan | nan sin³i | nan sin³i | nan | consistent |
| TIC308751185.01 | RVS | confirmed | 1.362 | 3510 | 42° | +769 ± 20 / 739 | EB | nan | nan sin³i | nan sin³i | nan | consistent |
| TIC320536498.01 | RVS | confirmed | 0.411 | 1082 | 123° | +270 ± 39 / 254 | EB | nan | nan sin³i | nan sin³i | nan | consistent |
| TIC332488398.01 | RVS | candidate | 2.084 | 1307 | 88° | -1236 ± 29 / 801 | third star | 1.54 | 2.09 | 3.23 | nan | shallower_in_gaia |
| TIC335720078.01 | RVS | candidate | 0.378 | 992 | 160° | -294 ± 29 / 132 | third star | 2.22 | 0.66 | 1.47 | nan | not_covered |
| TIC373844472.01 | RVS | confirmed | 1.839 | 176 | 95° | -409 ± 18 / 178 | third star | 2.30 | 2.16 | 4.97 | nan | shallower_in_gaia |
| TIC409934687.01 | RVS | candidate | 5.873 | 667 | 106° | +59 ± 19 / 115 | EB | nan | nan sin³i | nan sin³i | nan | consistent |
| TIC418292424.01 | RVS | confirmed | 3.364 | 1349 | 87° | -492 ± 20 / 562 | third star | 0.88 | 0.37 | 0.32 | nan | consistent |
| TIC438071843.01 | RVS | confirmed | 5.242 | 1352 | 95° | -694 ± 9 / 931 | third star | 0.75 | 1.46 | 1.09 | nan | not_covered |
| TIC76989773.01 | RVS | confirmed | 3.538 | 1195 | 94° | -659 ± 26 / 648 | third star | 1.02 | 0.84 | 0.85 | nan | not_covered |

## How often does a tight binary have a Gaia outer orbit?

EBs with a confirmed or candidate outer orbit, out of every EB Gaia observed (triage, off-target ones removed). Gaia finds outer orbits of roughly 100-2000 d around stars bright and near enough, so these are lower limits on the tertiary fraction; the trend with P1 is the result.

| P1 (d) | EBs | with an outer orbit | % |
|---|---|---|---|
| 0.2–0.6 | 685 | 57 | 8.3 ± 1.1 |
| 0.6–1 | 386 | 47 | 12.2 ± 1.7 |
| 1–2 | 707 | 79 | 11.2 ± 1.2 |
| 2–3 | 538 | 47 | 8.7 ± 1.2 |
| 3–5 | 644 | 39 | 6.1 ± 0.9 |
| 5–10 | 558 | 19 | 3.4 ± 0.8 |
| 10–30 | 426 | 11 | 2.6 ± 0.8 |

By the inner pair's morphology (TEBC morph_coeff; Matijevič et al. 2012 classes): where the classes overlap in period, a difference is the morphology, not the period.

| P1 (d) | detached | semidetached | overcontact |
|---|---|---|---|
| 0.2–0.6 | 6.7 ± 4.6 (30) | 7.7 ± 2.2 (143) | 7.8 ± 1.6 (269) |
| 0.6–1 | 13.7 ± 4.8 (51) | 13.5 ± 2.4 (207) | 11.7 ± 4.1 (60) |
| 1–2 | 12.3 ± 2.3 (204) | 10.0 ± 1.5 (389) | 9.8 ± 4.2 (51) |
| 2–3 | 9.9 ± 1.7 (302) | 7.7 ± 1.9 (194) | 11.1 ± 7.4 (18) |
| 3–5 | 5.4 ± 1.0 (467) | 7.9 ± 2.3 (139) | 0.0 ± 4.8 (21) |
| 5–10 | 3.5 ± 0.8 (490) | 3.4 ± 2.4 (58) | – |
| 10–30 | 2.5 ± 0.8 (401) | 4.8 ± 4.8 (21) | – |

## Alignment of outer orbits with the eclipsing pairs (one astrometric orbit per EB)

- Ellipsoidal inner pairs (morph_coeff > 0.8) left out: they need not be edge-on (41 EBs).
- 241 EBs (from 358 solutions); median |cos i_out| 0.26 (isotropic 0.50); within ~12° of edge-on: 44% (isotropic 20%)
- KS against isotropic: D = 0.27, p = 7.9e-16
- KS against isotropic orbits through Gaia's fit noise at each orbit's significance (noise favours edge-on; this null has median 0.49, 20% edge-on): D = 0.26, p = 2.7e-15
- KS against the control sample (30000 orbits, median |cos i| 0.50): D = 0.28, p = 4.9e-17. This is the comparison that counts: it includes Gaia's own inclination selection.
- Mixture fit (aligned + isotropic): 40% (36%–46%) nearly coplanar, spread σ ≈ 12° (10–14°); with the noisy-isotropic null: 40% (34%–44%) nearly coplanar, spread σ ≈ 12° (10–14°); with the control as null: 42% (36%–46%) nearly coplanar, spread σ ≈ 12° (10–14°)
- P_out < 1000 d: 145 EBs, median |cos i_out| 0.21, edge-on 49%, p(isotropic) = 1.5e-13, p(control) = 1.7e-14; 48% (42%–52%) nearly coplanar, spread σ ≈ 10° (8–12°)
- P_out >= 1000 d: 96 EBs, median |cos i_out| 0.31, edge-on 35%, p(isotropic) = 0.00019, p(control) = 6.5e-05; 32% (24%–44%) nearly coplanar, spread σ ≈ 14° (10–26°)
- P_out / P_in < 300: 88 EBs, median |cos i_out| 0.17, edge-on 55%, p(isotropic) = 2.1e-12, p(control) = 4.5e-13; 58% (50%–64%) nearly coplanar, spread σ ≈ 10° (8–12°)
- P_out / P_in >= 300: 153 EBs, median |cos i_out| 0.31, edge-on 37%, p(isotropic) = 2.1e-06, p(control) = 4.3e-07; 32% (26%–38%) nearly coplanar, spread σ ≈ 14° (10–20°)
- e_out < 0.3: 104 EBs, median |cos i_out| 0.18, edge-on 55%, p(isotropic) = 1.7e-12, p(control) = 3e-13; 56% (48%–62%) nearly coplanar, spread σ ≈ 10° (8–14°)
- e_out >= 0.3: 137 EBs, median |cos i_out| 0.31, edge-on 35%, p(isotropic) = 1.9e-05, p(control) = 5.1e-06; 30% (24%–36%) nearly coplanar, spread σ ≈ 12° (10–18°)
- significance >= 20: 175 EBs, median |cos i_out| 0.25, edge-on 43%, p(isotropic) = 1.8e-11, p(control) = 2e-12; 40% (36%–46%) nearly coplanar, spread σ ≈ 10° (8–14°)
- inner pair detached: 108 EBs, median |cos i_out| 0.20, edge-on 50%, p(isotropic) = 2.1e-09, p(control) = 5.6e-10; 42% (36%–48%) nearly coplanar, spread σ ≈ 6° (4–8°)
- inner pair semidetached: 100 EBs, median |cos i_out| 0.30, edge-on 37%, p(isotropic) = 2.5e-05, p(control) = 7.8e-06; 36% (28%–44%) nearly coplanar, spread σ ≈ 14° (10–22°)
- inner pair overcontact: 33 EBs, median |cos i_out| 0.25, edge-on 42%, p(isotropic) = 0.00021, p(control) = 0.00013; 58% (42%–78%) nearly coplanar, spread σ ≈ 18° (12–32°)
- Confirmed only (77 EBs): median |cos i_out| 0.21, p(isotropic) = 9e-10. Biased towards edge-on: sin i_out sets the light-time amplitude, so edge-on orbits are easier to confirm.
- Per system only a lower limit exists: |90° − i_out| (column min_mutual_inc), since the inner orbit's orientation on the sky is unknown.

## Confirmed third bodies: 114 solutions on 85 EBs

| eb_id | Gaia solution | P_in (d) | P_out (d) | e_out | i_out | min mutual inc | light time: fit / predicted (s) | M3 (M☉) | stability |
|---|---|---|---|---|---|---|---|---|---|
| TIC140212820.01 | AstroSpectroSB1 | 0.778 | 434 | 0.37 | 97° | 7° | -274 ± 53 / 396 | 1.56 | 11.8 |
| TIC193822785.01 | AstroSpectroSB1 | 0.967 | 546 | 0.33 | 80° | 10° | -345 ± 22 / 452 | 0.97 | 12.9 |
| TIC264508409.01 | AstroSpectroSB1 | 0.974 | 548 | 0.25 | 155° | 65° | -187 ± 20 / 190 | 1.46 | 15.1 |
| TIC270507305.01 | AstroSpectroSB1 | 1.228 | 1366 | 0.38 | 84° | 6° | -508 ± 21 / 923 | 1.40 | 18.2 |
| TIC332488398.01 | AstroSpectroSB1 | 2.084 | 1292 | 0.68 | 88° | 2° | -953 ± 33 / 813 | 1.22 | 5.2 |
| TIC373844472.01 | AstroSpectroSB1 | 1.839 | 176 | 0.51 | 95° | 5° | -401 ± 17 / 178 | 1.06 | 2.6 |
| TIC438071843.01 | AstroSpectroSB1 | 5.242 | 1348 | 0.08 | 95° | 5° | -697 ± 8 / 941 | 1.18 | 12.4 |
| TIC76989773.01 | AstroSpectroSB1 | 3.538 | 1195 | 0.19 | 94° | 4° | -658 ± 26 / 644 | 1.09 | 12.2 |
| TIC120251815.01 | Orbital | 1.510 | 1938 | 0.18 | 93° | 3° | +390 ± 22 / ≥ 387 | 0.50 | 30.7 |
| TIC122070918.01 | Orbital | 1.065 | 754 | 0.29 | 104° | 14° | +221 ± 11 / ≥ 255 | 0.67 | 16.6 |
| TIC123042728.01 | Orbital | 1.313 | 106 | 0.57 | 76° | 14° | -288 ± 11 / ≥ 55 | 0.58 | 2.0 |
| TIC138971570.01 | Orbital | 1.502 | 1361 | 0.08 | 109° | 19° | -618 ± 7 / ≥ 427 | 0.75 | 28.6 |
| TIC150326668.01 | Orbital | 2.958 | 2928 | 0.31 | 92° | 2° | -1146 ± 92 / ≥ 599 | 0.56 | 20.2 |
| TIC150361911.01 | Orbital | 2.494 | 2438 | 0.41 | 24° | 66° | +329 ± 9 / ≥ 373 | 1.14 | 15.8 |
| TIC159723646.01 | Orbital | 1.073 | 1469 | 0.79 | 111° | 21° | -414 ± 5 / ≥ 352 | 0.60 | 5.1 |
| TIC164557531.01 | Orbital | 2.696 | 1176 | 0.09 | 113° | 23° | -358 ± 4 / ≥ 324 | 0.57 | 17.5 |
| TIC164677806.01 | Orbital | 2.224 | 1741 | 0.49 | 94° | 4° | -603 ± 113 / ≥ 339 | 0.34 | 11.4 |
| TIC170937974.01 | Orbital | 0.806 | 410 | 0.35 | 130° | 40° | -50 ± 9 / ≥ 62 | 0.30 | 11.8 |
| TIC177118177.01 | Orbital | 2.504 | 1338 | 0.17 | 83° | 7° | +494 ± 57 / ≥ 370 | 0.74 | 17.3 |
| TIC198280388.01 | Orbital | 0.488 | 632 | 0.08 | 83° | 7° | -224 ± 4 / ≥ 210 | 0.55 | 36.8 |
| TIC202490797.01 | Orbital | 3.393 | 3283 | 0.65 | 72° | 18° | -2020 ± 48 / ≥ 804 | 0.94 | 8.0 |
| TIC219900027.01 | Orbital | 0.515 | 1977 | 0.51 | 37° | 53° | +142 ± 6 / ≥ 177 | 0.36 | 31.0 |
| TIC220318793.01 | Orbital | 2.777 | 122 | 0.52 | 81° | 9° | -287 ± 18 / ≥ 38 | 0.17 | 1.5 |
| TIC229751802.01 | Orbital | 0.516 | 217 | 0.53 | 100° | 10° | +228 ± 8 / ≥ 231 | 1.67 | 6.6 |
| TIC229804573.01 | Orbital | 1.464 | 724 | 0.21 | 70° | 20° | -316 ± 51 / ≥ 373 | 1.11 | 15.3 |
| TIC229910746.01 | Orbital | 2.506 | 1827 | 0.30 | 26° | 64° | -176 ± 7 / ≥ 177 | 0.53 | 16.6 |
| TIC237069277.01 | Orbital | 2.900 | 2270 | 0.72 | 71° | 19° | -587 ± 10 / ≥ 600 | 0.91 | 5.3 |
| TIC237234024.01 | Orbital | 1.896 | 172 | 0.27 | 92° | 2° | +160 ± 11 / ≥ 65 | 0.28 | 4.5 |
| TIC237290473.01 | Orbital | 0.832 | 1371 | 0.50 | 84° | 6° | -487 ± 16 / ≥ 193 | 0.19 | 18.2 |
| TIC245950209.01 | Orbital | 0.993 | 544 | 0.28 | 104° | 14° | -331 ± 6 / ≥ 242 | 0.81 | 14.2 |
| TIC24972851.01 | Orbital | 4.022 | 1357 | 0.26 | 51° | 39° | +321 ± 20 / ≥ 264 | 0.59 | 10.8 |
| TIC255802749.01 | Orbital | 2.398 | 174 | 0.17 | 84° | 6° | -111 ± 11 / ≥ 93 | 0.88 | 4.6 |
| TIC255921197.01 | Orbital | 0.889 | 1047 | 0.38 | 87° | 3° | +664 ± 55 / ≥ 227 | 0.43 | 19.6 |
| TIC258351350.01 | Orbital | 0.773 | 385 | 0.25 | 112° | 22° | -271 ± 7 / ≥ 88 | 0.43 | 14.4 |
| TIC259671983.01 | Orbital | 1.874 | 1444 | 0.86 | 125° | 35° | +1654 ± 121 / ≥ 507 | 1.38 | 2.2 |
| TIC260161144.01 | Orbital | 2.234 | 2051 | 0.67 | 101° | 11° | +638 ± 6 / ≥ 200 | 0.22 | 7.3 |
| TIC261746657.01 | Orbital | 1.317 | 396 | 0.63 | 128° | 38° | -137 ± 8 / ≥ 128 | 0.62 | 4.0 |
| TIC265274458.01 | Orbital | 2.998 | 57 | 0.24 | 85° | 5° | -58 ± 8 / ≥ 55 | 0.98 | 1.7 |
| TIC269762258.01 | Orbital | 1.325 | 434 | 0.43 | 154° | 64° | -111 ± 12 / ≥ 63 | 0.25 | 7.4 |
| TIC272609309.01 | Orbital | 1.559 | 480 | 0.13 | 124° | 34° | +167 ± 6 / ≥ 160 | 0.68 | 13.0 |
| TIC273872891.01 | Orbital | 0.661 | 938 | 0.22 | 98° | 8° | +483 ± 19 / ≥ 183 | 0.43 | 30.8 |
| TIC276162169.01 | Orbital | 2.550 | 117 | 0.33 | 90° | 0° | -186 ± 23 / ≥ 63 | 0.81 | 2.5 |
| TIC27654882.01 | Orbital | 2.231 | 2570 | 0.44 | 74° | 16° | -1028 ± 45 / ≥ 403 | 0.36 | 16.7 |
| TIC278068108.01 | Orbital | 1.626 | 224 | 0.73 | 67° | 23° | +343 ± 11 / ≥ 152 | 1.42 | 1.5 |
| TIC278956474.01 | Orbital | 5.488 | 1205 | 0.22 | 89° | 1° | +648 ± 16 / ≥ 645 | 1.24 | 8.6 |
| TIC294206429.01 | Orbital | 1.055 | 1187 | 0.42 | 82° | 8° | -559 ± 13 / ≥ 511 | 1.84 | 17.2 |
| TIC306272819.01 | Orbital | 2.546 | 910 | 0.47 | 87° | 3° | -224 ± 18 / ≥ 246 | 0.48 | 7.2 |
| TIC308751185.01 | Orbital | 1.362 | 2739 | 0.51 | 39° | 51° | +511 ± 14 / ≥ 482 | 0.94 | 19.8 |
| TIC320536498.01 | Orbital | 0.411 | 1083 | 0.68 | 123° | 33° | -274 ± 39 / ≥ 259 | 0.59 | 13.8 |
| TIC330234754.01 | Orbital | 2.753 | 401 | 0.50 | 75° | 15° | -308 ± 41 / ≥ 186 | 1.49 | 3.6 |
| TIC333868181.01 | Orbital | 15.616 | 2564 | 0.25 | 72° | 18° | -732 ± 80 / ≥ 270 | 0.22 | 6.8 |
| TIC343757299.01 | Orbital | 5.819 | 3013 | 0.66 | 119° | 29° | -340 ± 48 / ≥ 183 | 0.29 | 5.1 |
| TIC353871287.01 | Orbital | 3.176 | 2425 | 0.60 | 63° | 27° | -763 ± 89 / ≥ 475 | 0.57 | 8.1 |
| TIC356150515.01 | Orbital | 0.612 | 2086 | 0.35 | 101° | 11° | +323 ± 8 / ≥ 421 | 0.52 | 42.5 |
| TIC364186087.01 | Orbital | 2.452 | 1019 | 0.16 | 95° | 5° | -319 ± 33 / ≥ 273 | 0.33 | 15.0 |
| TIC366972961.01 | Orbital | 2.513 | 1445 | 0.21 | 143° | 53° | -272 ± 15 / ≥ 292 | 0.88 | 16.9 |
| TIC377251803.01 | Orbital | 0.571 | 1309 | 0.23 | 13° | 77° | -159 ± 6 / ≥ 116 | 1.12 | 40.7 |
| TIC377296926.01 | Orbital | 0.431 | 2343 | 0.45 | 94° | 4° | -354 ± 6 / ≥ 481 | 0.55 | 46.1 |
| TIC38699825.01 | Orbital | 2.085 | 1472 | 0.60 | 126° | 36° | -280 ± 12 / ≥ 272 | 0.65 | 7.8 |
| TIC387107961.01 | Orbital | 2.715 | 443 | 0.30 | 88° | 2° | +373 ± 35 / ≥ 165 | 0.56 | 6.1 |
| TIC388602832.01 | Orbital | 1.479 | 2039 | 0.83 | 152° | 62° | -590 ± 26 / ≥ 192 | 0.52 | 4.0 |
| TIC394179296.01 | Orbital | 0.731 | 657 | 0.07 | 76° | 14° | -188 ± 19 / ≥ 187 | 0.53 | 29.1 |
| TIC394340319.01 | Orbital | 3.037 | 461 | 0.19 | 81° | 9° | -478 ± 82 / ≥ 154 | 0.49 | 7.3 |
| TIC412063998.01 | Orbital | 0.327 | 722 | 0.34 | 107° | 17° | +194 ± 18 / ≥ 212 | 0.47 | 31.9 |
| TIC416264037.01 | Orbital | 1.160 | 691 | 0.11 | 96° | 6° | -269 ± 36 / ≥ 350 | 1.14 | 20.8 |
| TIC418292424.01 | Orbital | 3.364 | 1348 | 0.50 | 87° | 3° | -501 ± 21 / ≥ 401 | 0.93 | 7.0 |
| TIC427240420.01 | Orbital | 1.388 | 323 | 0.28 | 89° | 1° | +95 ± 4 / ≥ 48 | 0.09 | 8.2 |
| TIC434437489.01 | Orbital | 1.852 | 710 | 0.12 | 74° | 16° | -337 ± 24 / ≥ 203 | 0.50 | 15.3 |
| TIC469979014.01 | Orbital | 1.163 | 2075 | 0.33 | 78° | 12° | +575 ± 20 / ≥ 633 | 1.02 | 28.4 |
| TIC470124714.01 | Orbital | 5.519 | 774 | 0.14 | 88° | 2° | +349 ± 13 / ≥ 57 | 0.11 | 7.6 |
| TIC470208013.01 | Orbital | 5.543 | 2127 | 0.41 | 119° | 29° | +237 ± 10 / ≥ 133 | 0.16 | 8.7 |
| TIC55369219.01 | Orbital | 1.980 | 622 | 0.27 | 82° | 8° | -271 ± 23 / ≥ 175 | 0.50 | 10.1 |
| TIC63192395.01 | Orbital | 3.065 | 183 | 0.23 | 86° | 4° | +181 ± 10 / ≥ 64 | 0.36 | 3.6 |
| TIC64366964.01 | Orbital | 4.459 | 1603 | 0.14 | 99° | 9° | -176 ± 24 / ≥ 50 | 0.08 | 14.3 |
| TIC7849727.01 | Orbital | 0.993 | 246 | 0.18 | 77° | 13° | -54 ± 5 / ≥ 57 | 0.32 | 10.4 |
| TIC123042728.01 | OrbitalAlternative | 1.313 | 106 | 0.57 | 76° | 14° | -289 ± 11 / ≥ 55 | 0.58 | 2.0 |
| TIC229804573.01 | OrbitalAlternative | 1.464 | 724 | 0.21 | 70° | 20° | -316 ± 51 / ≥ 373 | 1.11 | 15.3 |
| TIC245950209.01 | OrbitalAlternative | 0.993 | 544 | 0.28 | 104° | 14° | -331 ± 6 / ≥ 242 | 0.81 | 14.2 |
| TIC258351350.01 | OrbitalAlternative | 0.773 | 385 | 0.25 | 113° | 23° | -270 ± 7 / ≥ 88 | 0.43 | 14.4 |
| TIC269762258.01 | OrbitalAlternative | 1.325 | 434 | 0.43 | 154° | 64° | -111 ± 12 / ≥ 63 | 0.25 | 7.4 |
| TIC270507305.01 | OrbitalAlternative | 1.228 | 1366 | 0.38 | 84° | 6° | -508 ± 21 / ≥ 756 | 1.40 | 18.2 |
| TIC320536498.01 | OrbitalAlternative | 0.411 | 1083 | 0.68 | 123° | 33° | -274 ± 39 / ≥ 259 | 0.59 | 13.8 |
| TIC333868181.01 | OrbitalAlternative | 15.616 | 2559 | 0.25 | 72° | 18° | -736 ± 81 / ≥ 269 | 0.22 | 6.8 |
| TIC337470211.01 | OrbitalAlternative | 1.324 | 1547 | 0.23 | 129° | 39° | +482 ± 4 / ≥ 319 | 0.34 | 25.8 |
| TIC359676320.01 | OrbitalAlternative | 0.498 | 1699 | 0.36 | 107° | 17° | +480 ± 34 / ≥ 628 | 0.84 | 40.6 |
| TIC38699825.01 | OrbitalAlternative | 2.085 | 1472 | 0.60 | 126° | 36° | -280 ± 12 / ≥ 271 | 0.65 | 7.8 |
| TIC388602832.01 | OrbitalAlternative | 1.479 | 2039 | 0.83 | 152° | 62° | -590 ± 26 / ≥ 192 | 0.52 | 4.0 |
| TIC394452884.01 | OrbitalAlternative | 0.303 | 487 | 0.32 | 83° | 7° | +385 ± 7 / ≥ 324 | 1.24 | 26.7 |
| TIC412063998.01 | OrbitalAlternative | 0.327 | 722 | 0.34 | 107° | 17° | +194 ± 18 / ≥ 212 | 0.47 | 31.9 |
| TIC418292424.01 | OrbitalAlternative | 3.364 | 1348 | 0.50 | 87° | 3° | -501 ± 21 / ≥ 401 | 0.93 | 7.0 |
| TIC427240420.01 | OrbitalAlternative | 1.388 | 323 | 0.28 | 89° | 1° | +95 ± 4 / ≥ 48 | 0.09 | 8.2 |
| TIC76989773.01 | OrbitalAlternative | 3.538 | 1195 | 0.19 | 94° | 4° | -657 ± 26 / ≥ 616 | 1.09 | 12.2 |
| TIC77557473.01 | OrbitalAlternative | 0.582 | 2147 | 0.50 | 28° | 62° | -342 ± 49 / ≥ 223 | 0.40 | 30.9 |
| TIC79403459.01 | OrbitalAlternative | 0.435 | 1247 | 0.58 | 41° | 49° | -484 ± 62 / ≥ 227 | 0.46 | 20.5 |
| TIC8673277.01 | OrbitalAlternative | 0.421 | 457 | 0.28 | 106° | 16° | -276 ± 27 / ≥ 139 | 0.48 | 22.8 |
| TIC193580427.01 | OrbitalPoorlyConstrained | 0.394 | 1611 | 0.87 | 95° | 5° | +58 ± 8 / ≥ 38 | 0.05 | 6.2 |
| TIC256640561.01 | OrbitalPoorlyConstrained | 1.720 | 5673 | 0.55 | 108° | 18° | +3053 ± 371 / ≥ 1095 | 0.93 | 24.7 |
| TIC278296621.01 | OrbitalPoorlyConstrained | 2.501 | 4359 | 0.35 | 53° | 37° | -548 ± 6 / ≥ 872 | 1.10 | 26.9 |
| TIC229751802.01 | SB1 | 0.516 | 217 | 0.47 | nan° | nan° | -218 ± 8 / 286 | nan | 7.9 |
| TIC394452884.01 | SB1 | 0.303 | 488 | 0.30 | nan° | nan° | -373 ± 4 / 461 | nan | 27.9 |
| TIC424461577.01 | VIMO | 0.745 | 1013 | 0.42 | 96° | nan° | -403 ± 13 / ≥ nan | nan | 19.3 |
| TIC138971570.01 | RVS | 1.502 | 1354 | 0.07 | 108° | nan° | -624 ± 8 / 1075 | nan | 28.8 |
| TIC193822785.01 | RVS | 0.967 | 546 | 0.32 | 80° | nan° | -348 ± 22 / 448 | nan | 13.3 |
| TIC245950209.01 | RVS | 0.993 | 543 | 0.32 | 104° | nan° | +330 ± 4 / 207 | nan | 13.1 |
| TIC261746657.01 | RVS | 1.317 | 397 | 0.63 | 128° | nan° | -152 ± 9 / 228 | nan | 3.9 |
| TIC264508409.01 | RVS | 0.974 | 549 | 0.23 | 155° | nan° | -180 ± 19 / 188 | nan | 15.8 |
| TIC269762258.01 | RVS | 1.325 | 434 | 0.42 | 154° | nan° | -111 ± 11 / 117 | nan | 7.5 |
| TIC270507305.01 | RVS | 1.228 | 1366 | 0.38 | 84° | nan° | -508 ± 21 / 934 | nan | 18.3 |
| TIC308751185.01 | RVS | 1.362 | 3510 | 0.55 | 42° | nan° | +769 ± 20 / 739 | nan | 20.8 |
| TIC320536498.01 | RVS | 0.411 | 1082 | 0.69 | 123° | nan° | +270 ± 39 / 254 | nan | 13.4 |
| TIC373844472.01 | RVS | 1.839 | 176 | 0.53 | 95° | nan° | -409 ± 18 / 178 | nan | 2.5 |
| TIC418292424.01 | RVS | 3.364 | 1349 | 0.48 | 87° | nan° | -492 ± 20 / 562 | nan | 7.4 |
| TIC438071843.01 | RVS | 5.242 | 1352 | 0.09 | 95° | nan° | -694 ± 9 / 931 | nan | 12.1 |
| TIC76989773.01 | RVS | 3.538 | 1195 | 0.19 | 94° | nan° | -659 ± 26 / 648 | nan | 12.3 |

## Contradicted by TESS timings: 11 solutions on 9 EBs

| eb_id | Gaia solution | P_out (d) | predicted (s) | fitted (s) | coverage |
|---|---|---|---|---|---|
| TIC159803421.01 | AstroSpectroSB1 | 1889 | 433 | +39 ± 19 | 1.2 |
| TIC306723230.01 | Orbital | 2520 | ≥ 458 | -29 ± 5 | 1.0 |
| TIC159803421.01 | OrbitalAlternative | 1893 | ≥ 447 | +38 ± 19 | 1.2 |
| TIC199688472.01 | SB1 | 1466 | 421 | -6 ± 9 | 1.3 |
| TIC219403686.01 | SB1 | 1122 | 271 | -7 ± 24 | 2.3 |
| TIC380117288.01 | SB1 | 98 | 394 | +60 ± 16 | 25.7 |
| TIC159803421.01 | RVS | 1852 | 432 | +46 ± 24 | 1.2 |
| TIC161287859.01 | RVS | 3292 | 1292 | +49 ± 8 | 0.6 |
| TIC167795859.01 | RVS | 1361 | 450 | -7 ± 47 | 2.0 |
| TIC170937974.01 | RVS | 413 | 289 | +53 ± 9 | 4.4 |
| TIC219900027.01 | RVS | 1983 | 1119 | +144 ± 6 | 1.0 |

O−C pages: 442 (pages/). Every row and reason: triples.csv.

