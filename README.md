# Gaia × TESS Eclipsing Binary Atlas (`ebatlas`)

This project folds Gaia DR4 epoch photometry on TESS eclipsing-binary (EB) ephemerides to see when Gaia caught the eclipses, when it got unlucky and missed them, and what Gaia's few dozen visits add to what TESS already knows.

![example atlas page](docs/dr4_examples/both__TIC158713903.01.png)
*TIC 158713903, P = 3.59 d. Top: TESS light curve (grey) folded on the refit ephemeris, with Gaia DR4 G/BP/RP epochs on top. Middle: zooms on the primary and secondary eclipse. Bottom: Gaia G against time, coloured by phase. Gaia's eclipses run deeper than TESS's, a hint of light from a neighbour blended into the TESS pixels.*

## What this code does

1. **Cross-match** each TESS EB (currently the TEBC, Prša et al. 2022) to Gaia DR3 and DR4, including whether the source is listed in the DR4 EB catalog.
2. **Refit and grade** every ephemeris from all TESS sectors to date, with diagnostics for how far each one can be trusted at Gaia's 2014–2020 epochs.
3. **Fold Gaia epochs** on those ephemerides and count the transits that land in each eclipse, the depth signal-to-noise, and in-eclipse points Gaia flagged as outliers.
4. **Write an atlas** including one page per EB plus a `summary.csv` row.

First look, from the 525 EBs downloaded so far ([examples and counts](docs/dr4_examples/README.md)): Gaia clearly caught the primary eclipse in 58% of those with a reliable ephemeris, about a third of those are not in Gaia's EB table, and 24 well-sampled systems never had a Gaia visit during primary eclipse.

## Quick start

```bash
git clone https://github.com/doddo15/gaia-tess-eb-atlas.git && cd gaia-tess-eb-atlas
pip install -e ".[dev,online]"
pytest -q                                          # offline tests
```

A full run, step by step for both catalogs, is in [docs/RUNBOOK.md](docs/RUNBOOK.md); what every file does is in [docs/Repo_Guide.md](docs/Repo_Guide.md). In short though, the first major stage was to refit and grade the TESS ephemerides (since TEBC is from the TESS PM, which is only the first 2 years of data). Then, since DR4 queries are taking longer than I though, the next step is to fill the cache (happening now), then build the atlas entirely.

## What's next (ideas, open to suggestions)

- **Finish the full atlas** and measure how often Gaia catches eclipses as a function of period, depth, eclipse width and magnitude.
- **Which star is the EB?** Fold Gaia photometry of every neighbour to find the true eclipsing source and measure TESS contamination.
- **A longer timing baseline.** Gaia's eclipse phases add a 2014–2020 point to the TESS O−C: period changes, apsidal motion and third bodies, checked against DR4 epoch astrometry.
- **Colours and masses.** BP/RP eclipse depths give temperature ratios; DR4 radial velocities could give dynamical masses for the brighter systems.
- **More catalogs.** Kepler EBs (a ~15-year baseline with TESS and Gaia), TESS full-frame-image catalogs, ASAS-SN, OGLE, and well-characterised detached EBs as a validation set. Your favorite EB catalog here?

## Feedback

This is an early look, and feedback is very welcome, from what to look at next to what seems off.

**Contact:** Dominic Oddo (aka Dominic Dominic aka other Dom) · doddo@unm.edu or find me on slack