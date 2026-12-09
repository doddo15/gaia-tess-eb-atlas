# Atlas triage: 4526 EBs

| class | N | share | meaning |
|---|---|---|---|
| consistent | 2174 | 48% | Gaia sees the TESS eclipse at the expected phase and depth |
| deeper_in_gaia | 57 | 1% | Gaia eclipse deeper than TESS: light from neighbours dilutes TESS |
| shallower_in_gaia | 99 | 2% | Gaia eclipse clearly shallower than TESS, but present (depth ratio 0.3-0.7: partial blend, band difference, or a poor template) |
| off_target | 487 | 11% | Gaia (nearly) flat where TESS shows eclipses: the eclipse is probably on another source (flag 'tentative' if not confidently flat) |
| phase_offset | 29 | 1% | Gaia eclipses at a different phase: the ephemeris is off at the Gaia epochs |
| not_covered | 1217 | 27% | too few Gaia points where the eclipse would be (< 3, or expected S/N < 5) to tell |
| ephemeris_unreliable | 226 | 5% | refit grade C/- or phase uncertainty at Gaia epochs too large |
| tess_fold_bad | 224 | 5% | the TESS light curve shows no clear primary eclipse on this ephemeris |
| no_gaia | 13 | 0% | fewer than 10 usable Gaia G epochs |

## Flags (any class)

- not_in_gaia_eb: 2817 (not among Gaia DR4 vari_eclipsing_binary solutions)
- gaia_outliers_in_eclipse: 2248 (Gaia flagged in-eclipse transits as outliers for its mean photometry)
- gaia_scatter_high: 674 (Gaia out-of-eclipse scatter about the TESS template > 5x the median for EBs of similar morphology)
- no_secondary: 467 (the TESS fold shows no secondary eclipse (true; or the period is half the true one with equal eclipses))
- odd_even_differ: 188 (alternate TESS eclipses differ in depth (> 10%, > 5 sigma): the true period is probably twice the catalog period)
- tentative: 123 (off_target, but Gaia is not confidently flat (depth ratio + 3 sigma >= 0.3))
- drift_candidate: 50 (Gaia eclipses shifted by 10-25% of the eclipse width from the TESS ephemeris: period change or third-body candidate)
- fragile_offset: 20 (phase_offset that a single Gaia transit can move (jackknife leverage > 2))

## In Gaia's DR4 EB table, by class

| class | in table | not | unknown |
|---|---|---|---|
| consistent | 1513 | 661 | 0 |
| deeper_in_gaia | 26 | 31 | 0 |
| shallower_in_gaia | 31 | 68 | 0 |
| off_target | 40 | 447 | 0 |
| phase_offset | 7 | 22 | 0 |
| not_covered | 55 | 1162 | 0 |
| ephemeris_unreliable | 26 | 200 | 0 |
| tess_fold_bad | 11 | 213 | 0 |

Thresholds: min_points=10, min_expected_snr=5.0, min_in_eclipse=3, flat_max=0.3, shallow_max=0.7, deep_min=1.15, nsig=3.0, offset_z=5.0, offset_width_frac=0.25, offset_scale=(0.5, 2.0), drift_width_frac=0.1, odd_even_tol=0.1, odd_even_z=5.0, sigma_max=0.05, sigma_width_frac=0.5, scatter_rel=5.0, in_frac=0.2
