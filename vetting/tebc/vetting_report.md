# Vetting: 160 labels from 1 vetter(s)

## Labels

- good: 66
- off_target: 35
- diluted_in_tess: 4
- ephemeris_wrong: 13
- period_wrong: 11
- gaia_noisy: 6
- tess_problem: 9
- not_an_eb: 8
- interesting: 3
- unsure: 5

## Auto class (rows) against vetted label (columns)

| class | good | off_target | diluted_in_tess | ephemeris_wrong | period_wrong | gaia_noisy | tess_problem | not_an_eb | interesting | unsure | N | agrees | problem found |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| consistent | 48 | 0 | 1 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 53 | 91% | 9% |
| deeper_in_gaia | 9 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 25% | 25% |
| ephemeris_unreliable | 1 | 4 | 0 | 5 | 4 | 1 | 3 | 1 | 0 | 1 | 20 | 89% | 95% |
| off_target | 1 | 21 | 0 | 1 | 3 | 2 | 2 | 1 | 1 | 1 | 33 | 66% | 97% |
| phase_offset | 2 | 2 | 0 | 4 | 1 | 0 | 0 | 3 | 1 | 1 | 14 | 46% | 85% |
| shallower_in_gaia | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 8 | 14% | 29% |
| tess_fold_bad | 0 | 7 | 0 | 2 | 0 | 3 | 4 | 3 | 0 | 1 | 20 | 84% | 100% |

'agrees' = share of decided labels (not 'unsure') among those the class predicts (vetting.EXPECTED); 'problem found' = share not labelled good. For 'consistent' (the controls) 'problem found' estimates how often the automatic triage misses a problem; for the problem classes it is the triage's hit rate.
