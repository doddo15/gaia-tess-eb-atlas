# Relay log

Short, dated entries: what you did, what's broken, what the next person should do.

## Pre-relay (setup)
- Package skeleton, ephemeris/time handling with tests, atlas plotting, synthetic demo.
- DR3 fetch and cross-match code written but not yet run against the live archive.
- **Next:** catalog mappings; live DR3 validation; scanning-law predictions.

## Pre-relay: TEBC
- Added `read_tebc` for the TEBC export (4584 rows; 4574 with usable ephemerides; 6 TICs with two entries, keyed by `eb_id`).
- Added `eclipses.measure_eclipses` (widths, depths, secondary phase from TESS; handles eccentric systems).
- Added `planning.phase_sigma_table` and `examples/tebc_ephemeris_precision.py`. Median sigma_phase at DR4 start is 0.013; only 34% < 0.005.
- **Next:** refit ephemerides with all TESS sectors; live-test DR3 fetch on a few TEBC targets; learn the DR4 epoch data model.

## Pre-relay: DR4 epoch astrometry
- Added `dr4_astrometry` (reader, transit_id decoding, barycentric times with NaN fill, AF-only AL observations,
  5-param fit, circular astrometric periodogram, Keplerian grid fit) and `dr4_tables` (relevant DR4 products).
- Validated on a 12-source DR4_RC3 sample (private, gitignored): UWE ≈ 1 for well-behaved sources; time-system findings in docs/DR4_NOTES.md.
- **Next:** epoch_photometry data model + sample; fill `fetch_dr4_epoch_photometry`.

## Pre-relay: DR4 epoch photometry + staged cross-match
- `dr4_photometry`: reader for the DR4 data model (wide format, barycentric times, g_n_obs, phot_ccd_proc_flags), cached/resumable fetch, PyGaia-based noise forecast.
- `synthetic.make_dr4_epoch_photometry` + `examples/release_day_rehearsal.py`: offline end-to-end rehearsal; recovered eclipse widths within ~5% and an eccentric secondary phase.
- `crossmatch`: stage 1 `prepare_dr3_crossmatch` (run now), stage 2 `dr3_to_dr4` (one uploaded-table query).
- **Next:** run stage 1 with network access; confirm DR4 schema names on release day.

## Pre-relay: published TIC/DR3 table
- `crossmatch.load_tic_dr3_table` reads the Hardegree-Ullman et al. (2026) TIC/Gaia DR3 table lazily (Polars); `prepare_dr3_crossmatch(tic_dr3=...)` uses it first, then queries, then position.
- New columns: `match_method`, `angular_distance_mas`, `g_mag_difference`, `passes_hu26_cuts`, `shared_dr3_id`.
- **Next:** download the table (or a TEBC-only extract) and run stage 1 with `--tic-dr3`.

## Pre-relay: DR3 verification
- `verify.py` + `scripts/03_verify_dr3.py`: period check vs. DR3 vari_eclipsing_binary, phase-offset scan of a TESS template
  against Gaia G (Fourier outside eclipses, running mean inside, bootstrap template errors), eclipse recovery.
- Error calibration on synthetics: pull widths 0.92–1.15 (2-min and 10-min TESS cadence, eclipse widths 0.02–0.06).
- DR3 reader change: `rejected_by_variability` no longer removes points; it is a separate column, ringed on pages and counted.
- DR3 fetch is now cached per source (cache/dr3_epoch_photometry/).
- **Next:** run stage 1, then `03_verify_dr3.py --limit 20`; inspect pages before the full run.

## 2026-11-04: first live runs
- Stage 1 on TEBC: 4564/4574 matched (24 positional, 291 with >1 DR3 candidate); 1966 have DR3 epoch photometry,
  1454 classified EB by DR3; 2598 matched systems have no DR3 epoch photometry (new in DR4, if published).
- `03_verify_dr3.py` failed: Gaia archive release 3.15 retired data_structure='INDIVIDUAL'.
  Fix: new `datalink.py` (DATAMODEL_GAIA then DATAMODEL_STANDARD, remembers the working one, no retries on
  permanent errors, parses multi-source/multi-table responses); DR3 reader accepts column-name aliases and saves
  unparseable tables to cache/.../_unparsed/; `scripts/inspect_datalink.py` dumps real responses.
- **Next:** run `inspect_datalink.py --xmatch data/tebc_dr3_xmatch.ecsv`, then rerun verification with --limit 20.

## 2026-11-04: first verification run (20 shortest-period TEBC systems)
- `inspect_datalink.py`: DATAMODEL_GAIA accepted and parsed (wide, per-source arrays); DATAMODEL_STANDARD is one
  file per source, one row per transit, with the source ID only in the file name.
- Result: 18/20 offsets constrained, |z|<3 for 72%; DR3 period 'double' for 6, not a DR3 EB for 14.
  These are P = 0.13-0.17 d, below the ~0.22 d contact-binary limit: likely TEBC half-period aliases.
- Fixes: (1) DATAMODEL_GAIA photometry_flag_*_reject / *_unavailable now set `rejected` (they were ignored, which
  is where the 10-35x BP/RP points came from); (2) DATAMODEL_STANDARD parsed, ID from file name; (3) normalised
  flux > 2 flagged as rejected (MAX_NORM_FLUX); (4) TESS normalised by its out-of-eclipse median like Gaia
  (it used the all-points median, so it floated above Gaia for deep/contact systems); (5) robust y-limits with
  off-scale triangles; zoom panels capped at ±0.5 phase; (6) TESS upward outliers clipped at 5σ (no lower clip);
  (7) verification tries 2P when DR3 says 'double' and adopts it if chi2_red improves by >10%;
  (8) `03_verify_dr3.py --sample/--seed/--min-period/--max-period`.
- **Next:** rerun with `--sample 50 --seed 1 --min-period 0.25` for a representative check; refine ephemerides
  from all TESS sectors (multiple tracks in folded TESS = period error across sectors).

## 2026-11-04: random-sample verification (50, P > 0.25 d) and ephemeris refits
- Sample result: 31/49 offsets constrained, but median chi2_red of the offset fits was 107 and the TESS-template
  bootstrap dominated every error: the multi-year TESS fold was smeared by the catalog (PM) period, so the
  |z|>=3 list from that run is not evidence of period changes yet. 10 period "mismatches" were mostly long-period
  detached systems with odd ratios (DR3 aliases, not our problem).
- `tess.fetch_tess_lc` now uses SPOC, TESS-SPOC and QLP, one product per sector (SPOC 120 s > SPOC 20 s >
  TESS-SPOC > QLP), returning a `TessLC` with sector, exposure time and pipeline per point.
- New `ephemeris_fit.refit_ephemeris`: per-sector timings (template smeared to each sector's exposure),
  progressive fitting outward from the catalog epoch, shift-and-stack templates, 5 s timing floor, chi2
  inflation, quadratic (period-change) test. On synthetics: constant P recovered to <0.5 s per sector;
  a 2e-9 d/cycle period change detected at ~190 sigma (stacking on a linear fold had biased timings by ~100 s).
- Verification refits by default (`--no-refit` to skip), records refit_* columns and catalog_drift_at_gaia,
  writes <eb_id>_oc.png (TESS sector O-C + the Gaia-era point), and flags offset_fit_ok
  (constrained, depth scale 0.2-5, chi2_red < 20); summary statistics use good fits only.
- New `templates.py` (shared template code, gridded for speed); layout-fallback warning names the page.
- **Next:** rerun the same sample (`--sample 50 --seed 1 --min-period 0.25`) and compare.

## 2026-11-05: diagnostics for the Gaia misfit and TESS coverage
- Post-refit sample: median |Gaia offset| 0.026 -> 0.0045 (refit works), but offset-fit chi2_red barely moved
  (111 -> 92), worse for fainter targets (rho = +0.41 with Tmag). Refit timings: median chi2_red 50, one
  catastrophic (TIC441808796, likely cycle slip / primary-secondary confusion), one zero-centred sector.
- Added `verify.chi2_breakdown` (diag_* columns): in- vs out-of-eclipse chi2, with/without TESS template
  noise, out-of-eclipse scatter/formal error, G mag and formal per-transit error. Synthetic check: a 10%
  difference between the Gaia and TESS primary/secondary depth ratios already gives in-eclipse chi2_red ~5.
- Added `noise.py`: per-transit G noise bounds from DR3 constant stars (phot_g_n_obs counts CCDs, so the
  per-transit noise is bracketed: upper = mean-flux error * sqrt(n_obs), lower = upper / sqrt(n_obs/transits)).
- Added `coverage.py` + `scripts/audit_tess_coverage.py`: observed sectors (tess-point, cut at the latest
  sector with data), products at MAST per pipeline, refit status per sector (new `sector_status.csv`
  from verification, with reasons: ok / no_eclipse / unconstrained / too_few_points / ...).
- `scripts/diagnose_errors.py` summarises the chi2 split and (optionally) the noise-curve comparison.
- **Next:** rerun verification on the same sample, then both diagnostics; decide the error model and the
  refit hardening from what they show.

## 2026-11-05: diagnostics results, error model, refit hardening, catalog refit
- Diagnostics (29 constrained fits; `diagnose_errors.py` had counted all 50 because CSV booleans were read
  as text): chi2 excess is spread evenly (in-eclipse 22% of chi2, 24% of points) -> noise, not bandpass
  mismatch. Out-of-eclipse scatter 7.7x formal errors (contact 9.0x, detached 6.5x); constant-star curve
  says 1.7-5x is instrumental. Template noise 2.2x Gaia error in eclipse. Noise curve only covered G > 10.7.
- Coverage: sectors 1-107; last product = last observed for 45/50 (others lack only sectors 104-107, not yet
  at MAST). Short baselines = TESS pointing, not missing data. 500/558 sectors timed; failures concentrated
  in 4 targets (TIC441808796: 11 negative-scale sectors).
- New error model (`errors.py`): formal (+) instrumental floor at G (+) template noise (+) ML jitter from
  out-of-eclipse residuals; offset error = max(profile, jackknife); leverage flag. Calibrated to ~30%.
  `offset_fit_ok` now = constrained, depth scale 0.2-5, >=2 in-eclipse transits, leverage <= 2.
- Refit hardening: positive-depth constraint in all scans; statuses flat/edge/no_fit; whole-orbit retry for
  edge/no_fit; sector QC (bad_normalisation, noisy); depth-aligned shift-and-stack (per-sector a, b);
  ML timing jitter instead of chi2 inflation; leave-one-out outlier clipping (>5 sigma); n_wide counts
  first-pass whole-orbit retries; depth_scale_spread within a pipeline (variable eclipse depth).
- Catalog refit: `scripts/04_refit_tebc.py` (`refit_catalog.py`, `refit_summary.py`): parallel, resumable,
  per-target error capture; compact TESS cache (`tess.save_compact`, temp downloads deleted);
  `catalogs.apply_refit` + `ebatlas-build --refit` so DR4 starts from refit ephemerides.
- Fixes: diagnose_errors booleans; audit compares last product with last observed; noise curve sampled per
  G bin; 2P adoption compares chi2 under formal errors.
- **Next:** `04_refit_tebc.py --sample 100`, check timing/disk, then the full catalog; then DR3 verification
  of all 1966 with the noise curve.

## 2026-11-06 to 2026-12-11 (catch-up: this log was not kept up in this period)
Summarised from the Repo Guide's change notes; see docs/Repo_Guide.md for each step's details.
- Refit and grading finished (steps 04–08); DR4 day one (06), the full atlas (02) and its cached-only mode;
  prefetch_dr4 for the slow archive. Dec 7: `errors.jitter_ml` takes the global maximum (it could return 0
  with mixed timing errors). Dec 8: atlas pages removed from git (they remain in its history).
- Triage (09) and the vetting scheme (10), with rule changes from the first vetting round (deeper/shallower
  judged in RP, half-orbit shifts with matching depths are not offsets).
- Dec 9: one layout for every catalog (`paths.py`, `--name`; `scripts/migrate_layout.py`), the TESS M&M
  catalog (Oddo et al. 2026) as a second catalog, the local DR4 copy (mirror_extract.py on the Flatiron
  mirror, gaia_mirror.py import here), steps 11–12 (Gaia orbit solutions, epoch-RV fits).
- Dec 10: steps 13–15 (third bodies and the alignment test, inner orbits, masses), one-panel figures in one
  style (figstyle.py), whose RVs Gaia measured (rv_star), one orbit per EB for the alignment test.
- Dec 11: step 16 (Gaia outer orbits checked against TESS eclipse times and Gaia epoch data; verdict rules
  fixed after the first full TEBC run), step 17 (Gaia SB2 masses against catalog masses; step 11
  `--no-triage`), step 18 (mutual inclinations from the inner pair's wobble; Gaia's two-orbit rows; unphysical
  wobble fits set aside), morphology classes in steps 13–16, step 19 (velocities from the RVS epoch spectra),
  step 12 `--all-epoch-rv`, step 13 using catalog masses, scripts/showcase_triple.py and
  scripts/sample_mirror_table.py.

## 2026-12-12: joint outer-orbit fits (step 20), per-transit epoch astrometry, runbook
- **Step 20** (`scripts/20_joint_search.py`, `src/ebatlas/joint_fit.py`, `src/ebatlas/joint_tasks.py`): TESS
  eclipse times, Gaia epoch astrometry and Gaia epoch RVs fitted with one outer orbit instead of tested one at
  a time at Gaia's elements. First a joint periodogram for every EB with at least two of the three (no Gaia
  orbit needed; analytic and empirical false-alarm probabilities; scanning-law, TESS-systematics and P1
  harmonics flagged), then a physical fit (P, e, ω, T_peri, i, Ω, M3, the third body's light share β, the EB
  mass with a prior) for the candidates and, with `--with-gaia-orbits`, for every Gaia outer orbit of step 13.
  The line of sight (eclipse times, RVs) fixes the outer node over 360°; whether the light centre follows the
  EB or the third star is not decided by these data and is reported as such (branch_B_frac). On synthetic
  data a brown-dwarf companion of a nearby M-dwarf pair that TESS and Gaia each find at FAP ~0.1 is found
  jointly below 1e-3. Not yet run on real data.
- **Epoch astrometry per transit** (`dr4_astrometry.transit_observations`, `EpochAstrometry`): the DR4
  orbit catalog's cuts (gaiamock.dr4.epochs recipe: blended/multipeak transits, used_by_agis_al AF CCDs,
  ccd_proc_flags & 0x50, gate-4 rule below G = 6, 5σ CCD clip) and inverse-variance means; errors times
  k(G, BP−RP) when gaiamock is installed (`pip install -e ".[gaiamock]"`; not installed in the session that
  wrote this, so that path is untested). Now the default in steps 16, 18, 20 and showcase_triple.py
  (`--astrometry-level ccd` for the old per-CCD fits, which overstate Δχ² because a transit's CCDs share the
  attitude errors). The committed step 16 and 18 reports are from per-CCD fits.
- docs/RUNBOOK.md written as a full run-through (it had never been committed); the paper drafts, which are not
  in the repo, removed from the Repo Guide.
- **Next:** check that the mirror's epoch_astrometry.parquet has the blended, multipeak, ccd_proc_flags and
  gates columns (the step 16/18/20 reports list any cut skipped for a missing column); rerun 16 and 18 and
  compare with the committed reports; run step 20 on TEBC with `--with-gaia-orbits` and look at how many
  Gaia outer orbits it recovers by step 16 verdict; then the M&Ms once their light curves are sorted out.

## 2026-12-14: step 20 after its first TEBC run
- **The first run (pushed Dec 13).** 3,836 EBs searched, 1,040 candidates, 860 fits (180 failed). What held up:
  the search recovers Gaia's outer orbits as it should (24/25 confirmed+supported, 17/17 confirmed+gaia_only,
  163/194 candidates, but only 35/144 suspect ones), and where a fit lands on Gaia's period its elements match
  Gaia's (e.g. TIC437230910: P 294.1 vs 294.2 d, i 100 vs 100°, node 100 vs 100°). 400 candidates are seen by two
  or more data sets independently (257 with a Gaia orbit, 143 without). Step 16's verdicts barely moved with
  the per-transit astrometry; step 18's sample halved (50 → 24 EBs; statistics 17 → 9), as expected once the
  per-CCD overstatement of the wobble's S/N was gone, and the alignment signal stayed (median 15°, KS p 0.0007).
- **What was wrong, and the fixes** (`joint_fit.py`, `joint_tasks.py`, `scripts/20_joint_search.py`):
  - the P1-harmonic flag's tolerance grew with n (1% of n): it covered 35% of trial periods at P2/P1 = 10-25 and
    75% at 25-50 and blocked 300 significant peaks, mostly compact triples. Now n <= 10, within 0.5%.
  - 385 candidates came from the TESS eclipse times alone, 55% with P1 < 0.5 d and 41% at e = 0.8 (the edge of
    the search grid): spot noise and period changes, not light time. Now tiers A/B/T; T (eclipse times alone)
    is not fitted unless asked; e at the grid edge is flagged; overcontact and ellipsoidal pairs get the
    quadratic eclipse-time term semi-detached ones had.
  - with beta free the light centre could stand still, so astrometry never ruled out heavy companions: 91 fits
    had M3 > 5 Msun, 26 at the 20 Msun prior edge, 38% had the light centre on the third star. `--light ms` is
    now the default.
  - all 860 fits said `converged = False`: even a clean synthetic triple needs ~65-75 steps per independent
    sample (~150 near-circular) and the rule wanted 30 τ in 1,500 steps. The sampler now uses the mean
    longitude (near-circular τ ~150 → ~90, acceptance 0.15 → 0.43), runs 5,000 steps, and calls a fit
    converged at >= 20 τ and >= 400 effective samples (`ess`).
  - fits with no start inside the prior now try starts across the period window; a page that fails to draw no
    longer fails its fit; the report lists failed fits by reason; the FAP figure tells 'significant but
    blocked or not in a fitted tier' from 'not significant'.
- Also noticed: rv_report.md / rv_fits.csv now hold only the 237 double-lined EBs (a `12_rv_fit.py --only sb2`
  run replaced the full one; the inner-orbit report now counts 85 step-12 fits instead of 760); gaiamock is not
  installed on the run machine (k = 1); the largest astrometry cut is 'fewer than 3 AGIS CCDs' (56k of 408k
  transits), worth comparing with gaiamock's own numbers.
- **Next:** the run order in RUNBOOK Part 11.
