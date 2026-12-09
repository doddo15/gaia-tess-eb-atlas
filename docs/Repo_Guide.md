# ebatlas: Repository Guide

Updated Dec 9, 2026 (steps 11–12, M&M catalog)

What every file in the repo is for and how to use it. For the step-by-step plan (refit, DR4
atlas, moving to another computer) see [RUNBOOK.md](RUNBOOK.md); for what changed when, see
[RELAY_LOG.md](RELAY_LOG.md).

## The big picture

One pipeline, run in numbered steps. Each catalog EB gets a Gaia ID, its ephemeris is refit
from every TESS sector and graded, and Gaia epoch photometry is folded on that ephemeris
(first DR3 as a check, then DR4). The output is one atlas page and one summary row per EB.

```
TEBC.csv ──01──> tebc_dr3_xmatch.ecsv ─────────────06 (step 1)──> tebc_dr4_xmatch.ecsv
    │                                                                    │
    ├──04 --download-only──> cache/tess/  (desktop, needs internet)      │
    │                            │                                       │
    │            04 --offline on SLURM, 50 shards ──05 merge──>          │
    │                 tebc_refit.csv + _timings.csv + _sectors.csv       │
    │                            │                                       │
    │                    07 grade──> tebc_refit_graded.csv               │
    │                    08 diagnostics──> runs/refit_diagnostics/       │
    │                            │                                       │
    ├──03 DR3 verification <─────┤                                       │
    └──────────────────────────06 DR4 subset atlas <─────────────────────┘
                               02 full DR4 atlas (ebatlas-build)
```

**Other catalogs.** The same steps run on any catalog with a reader in `catalogs.py`: TEBC (the
default) and the TESS M&M catalog (Oddo et al. 2026, `tess_mms`). The pipeline scripts take
`--name tebc|tess_mms`, and `paths.py` turns the name into default file names: TEBC keeps the
names in the diagram; another catalog gets data/<name>_dr3_xmatch.ecsv, data/<name>_refit*.csv,
runs/<name>_refit_diagnostics/, atlas_<name>_dr4/ and so on. Paths given on the command line
still win. The TESS and Gaia epoch caches are keyed by TIC or Gaia ID and shared between
catalogs. In the tables below, `<name>` is that catalog name (default `tebc`).

Two standard tables let the pieces swap in and out:

- **Catalog table** (`catalogs.UNIFIED_COLUMNS`): eb_id, tic_id, period, t0 in BTJD, their
  errors, eclipse widths and secondary phase. Rows key on eb_id (e.g. TIC441794509.02)
  because a few TICs host two signals. `apply_refit` adds `ephem_source` (refit/catalog) and
  `refit_grade`.
- **Epoch table** (`gaia_epochs.STANDARD_COLUMNS`): one row per band per transit with band,
  time_gaia, btjd, flux, flux_err, mag, rejected. DR4 adds transit_id, fov, n_ccd,
  n_ccd_outlier and suspect.

Every reader converts into these, and everything downstream reads only these. A new catalog or
data release needs one converter, not changes to the plotting.

Time conventions used everywhere: Gaia time = BJD_TCB − 2455197.5; TESS BTJD = BJD_TDB −
2457000; the ~19 s TCB−TDB offset is handled in `ephemeris.py`. DR4 epoch times are barycentric.

## Scripts, in the order you run them

All scripts run from the repo root. "Network" means the Gaia archive or MAST. Scripts that start worker
processes (04, 09) keep their code in `main()` under `if __name__ == "__main__":`; on macOS workers re-import
the script, and without the guard it would start itself again. Scripts 01–09, prefetch_dr4, dr4_census,
check_tess_cache, audit_tess_coverage and export_dr4_targets take `--name` (default `tebc`), which sets
their default files; `--help` shows them.

| Script | What it does | Reads → writes | Network? |
| --- | --- | --- | --- |
| scripts/01_prepare_dr3_xmatch.py | Stage 1: catalog → Gaia DR3 IDs plus DR3 context (RUWE, epoch-photometry flag, DR3 EB class). A catalog that publishes DR3 IDs (the M&Ms) uses them directly (`match_method` 'catalog'). Add `--tic-dr3 <file>` to use the Hardegree-Ullman et al. table first for the rest. | catalog (data/TEBC.csv, or data/tess_mms/) → data/<name>_dr3_xmatch.ecsv | Yes |
| scripts/04_refit_tebc.py | Refits every ephemeris from all TESS sectors (any catalog, despite the name). `--download-only` fills the TESS cache (desktop); `--offline --shard i --nshards N` refits from the cache (cluster). Resumable: finished targets are skipped. `--sample 100` for a trial. | catalog, cache/tess/ → data/<name>_refit_part*.csv, runs/refit_oc/ | Download step only |
| scripts/05_merge_refit.py | Merges the shard files and prints a summary. | parts → data/<name>_refit.csv, _timings.csv, _sectors.csv, _summary.png | No |
| scripts/07_grade_refit.py | Re-fits each ephemeris robustly from its sector timings and grades it A/B/C/– (see refit_grade.py). Takes seconds. | data/<name>_refit*.csv → data/<name>_refit_graded.csv | No |
| scripts/08_refit_diagnostics.py | Fit-quality checks beyond the grade (see refit_diagnostics.py): χ²ν and jitter vs formal timing errors, drift and DR4 phase σ in units of the eclipse width, dof-corrected regrade, curvature, width plausibility, look-by-eye flags, the clean-core count. Run after 07, before 06/02. Takes seconds. | data/<name>_refit_graded.csv, _timings.csv, _sectors.csv → runs/refit_diagnostics/ (TEBC) or runs/<name>_refit_diagnostics/ (refit_diagnostics.csv, diag_report.md, two figures) | No |
| scripts/03_verify_dr3.py | DR3 verification: folds DR3 epoch photometry on the refit ephemerides, scans for a phase offset, writes pages and verification.csv. `--limit`, `--sample`, `--min/max-period`, `--no-refit`. | catalog, xmatch → verify_dr3/ (TEBC) or verify_dr3_<name>/ | Gaia only (TESS from cache) |
| scripts/06_dr4_subset.py | DR4 day-one: cross-matches the whole catalog DR3 → DR4 (cached), prints day-one counts, then folds DR4 epoch photometry for a subset. Defaults: grade-A, detached EBs, new-in-DR4 first, `--limit 20`. Widen with `--grades AB`, `--all-morphologies`. `--xmatch-only` stops after the cross-match. | catalog, both xmatches, graded refit, cache/tess → data/<name>_dr4_xmatch.ecsv, cache/dr4_epoch_photometry/, runs/dr4_prelim/ (TEBC) or runs/<name>_dr4_prelim/ | Gaia only |
| scripts/02_release_day.sh | Full DR4 atlas via `ebatlas-build --release dr4`, using the graded refit. Extra flags pass through, e.g. `--limit 10`; `--cached-only --dr4-xmatch data/tebc_dr4_xmatch.ecsv --out runs/<name>/` makes an early atlas from whatever is already cached, with no archive calls. Another catalog: `CATALOG=tess_mms bash scripts/02_release_day.sh`. | → atlas_dr4/ (TEBC) or atlas_<name>_dr4/ | Gaia only (none with `--cached-only --dr4-xmatch`) |
| scripts/09_atlas_triage.py | Triage of an atlas run: for each EB, Gaia eclipse depth relative to TESS (≈1 agrees, ≈0 flat/off target, >1 TESS diluted), the S/N Gaia would see the TESS eclipse at, a full-phase offset scan and Gaia scatter; one class per EB (consistent, deeper/shallower in Gaia, off target, phase offset, not covered, ephemeris unreliable, TESS fold bad) plus flags (not in Gaia's EB table, tentative off target, Gaia scatter high for its morphology, fragile phase offset, drift candidate, odd/even eclipses differ, no secondary, ...); deeper/shallower are judged in RP (closest to TESS) and half-orbit shifts with matching depths are not offsets (both from the first vetting round); class shares and Gaia EB-table recall against G, period, distance, Teff, morphology, latitude. Cheap steps run first; per-EB measurements are saved every 100 EBs to <atlas>/triage/triage_measurements.ecsv, so a rerun resumes or, with nothing left to measure, only reclassifies (seconds); `--remeasure` starts over. `--workers` (default 2; see pool.py: a fresh pool every 50 EBs per worker, one math thread each); an EB that gives no result for `--stall-minutes` (15) is saved as an error and `--retry-errors` measures those again. M&M catalog: `09_atlas_triage.py atlas_tess_mms_dr4 --name tess_mms` (no morphology coefficient, so that population panel stays empty). | atlas summary.csv, DR4 + TESS caches, graded refit, stage-1 file → <atlas>/triage/ (triage_measurements.ecsv, triage.csv, triage_report.md, 3 figures); data/<name>_dr3_properties.ecsv | One DR3 query, cached (none with `--offline`) |
| scripts/10_vetting.py | Looking by eye, tracked. `queue`: blind shuffled queue of the triage classes worth a look plus random 'consistent' controls, and a local labelling page (buttons or keys, fixed label vocabulary, download/load CSV). `summary`: merges vetting/labels_*.csv and compares labels with the triage classes (controls measure what the triage misses). | <atlas>/triage/triage.csv, atlas pages → runs/vetting/ (queue.csv, vetting.html); vetting/labels_<name>.csv → vetting/vetting_report.md | No |
| scripts/11_orbits.py | Gaia DR4 orbit solutions against TESS. Fetches every column of nss_two_body_orbit and rvs_two_body_orbit for the triaged DR4 IDs (cached; `--refresh` queries again; a failed query is never cached and an empty cache is asked again; if astropy refuses the archive's VOTable, as it does for nss_two_body_orbit's `original_solution_types`, the query is repeated as ECSV, then CSV). Per solution: Gaia/TESS period relation (match, within 1% or 3σ, to TESS or a simple multiple; outer, Gaia > 5× TESS, a third-body candidate; other), Gaia e cos ω against the TESS secondary phase, M1 sin³i and M2 sin³i when both semi-amplitudes are given, else the mass function, and the host status from the triage (confirmed, unknown, wrong star). The report compares source counts with the cross-match memberships and lists every column DR4 returned. TEBC files only so far (no `--name` yet). | <atlas>/triage/triage.csv, TEBC.csv, graded refit, data/tebc_dr4_xmatch.ecsv (counts) → data/dr4_nss_two_body_orbit.ecsv, data/dr4_rvs_two_body_orbit.ecsv; <atlas>/orbits/ (orbits.csv, orbits_report.md, orbits.png, rv_targets.txt) | Two queries, cached |
| scripts/12_rv_fit.py | Fits Gaia DR4 epoch RVs on the TESS ephemerides (period and primary-eclipse time fixed). Targets from 11 (spectroscopic solution, period matches TESS, not off target; double-lined first; `--only sb2`, `--limit`). Fetches EPOCH_PARAMETERS_RVS_DOUBLE / _SINGLE per source (cached, resumable; `--cached-only` for no archive calls). Per EB: circular unless eccentric wins by ΔBIC > 10, 5σ clipping, per-transit primary/secondary swaps, star 1 = eclipsed at primary eclipse, 2 × P_TESS tried where Gaia's SB2 period is double. `--bary auto` (default) decides from the data whether obs_time_bary_corr must be added to obs_time_rv. M sin³i (and M with Gaia's eclipsing-binary inclination), K compared with Gaia's. TEBC files only so far (no `--name` yet). | <atlas>/orbits/orbits.csv, TEBC.csv, graded refit → cache/dr4_epoch_rvs/; <atlas>/rv/ (rv_fits.csv, rv_report.md, rv_summary.png, pages/<eb_id>.png) | DataLink (none with `--cached-only`) |

Helper scripts (run as needed):

| Script | Purpose |
| --- | --- |
| scripts/check_data.py | Lists the gitignored data files that `git clone` does not bring (essential / useful / private / other), writes a checksum manifest, and checks a copy against it. Use it when moving computers (RUNBOOK Part 4). Lists data/tess_mms/ (the M&M tables) as useful; other catalogs' derived files show under "other". |
| scripts/check_tess_cache.py | Is every catalog target in the TESS cache (`--name`, default TEBC)? Run before and after copying the cache to the cluster. |
| scripts/diagnose_errors.py | Where the Gaia-vs-TESS misfit comes from (in vs out of eclipse, by magnitude). `--noise-curve` builds data/dr3_noise_curve.ecsv from DR3 constant stars the first time. |
| scripts/audit_tess_coverage.py | Which sectors each star fell on (tess-point) vs what MAST has vs what the refit used. `--name` for a catalog other than TEBC. |
| scripts/inspect_datalink.py | Downloads a few DataLink products and prints their real layout (columns, types, units). Saves the zips to data/datalink_samples/; retries dropped connections (`--retries`). `--zip <files>` describes downloaded zips offline, including the FIELDs declared in a VOTable astropy refuses to parse. |
| scripts/export_examples.py | Picks example pages from an atlas run (caught, both eclipses, missed, not in Gaia's EB table, Gaia outliers), copies them to docs/dr4_examples/ with a README of counts and acknowledgements, and prints the headline counts. Public DR4 only. TEBC only (its README text is about TEBC). |
| export_dr4_targets.py (repo root) | One-off: writes dr4_targets.csv (dr4_targets_<name>.csv for another catalog), the catalog's DR4 source IDs with RA/Dec (DR3 J2016.0, else TIC J2000), tier and whether already cached, for fetching epoch photometry from a local Gaia copy. `--all` includes cached sources; `--name` picks the catalog. |
| scripts/dr4_census.py | What DR4 has for the catalog's sources (`--name`, default TEBC): adds missing table memberships to the cached DR3→DR4 match (e.g. rvs_two_body_orbit, nss_multiple_orbits; keeps a .bak), then counts every all_source_flags has_* flag (epoch RVs, epoch astrometry, ...) and membership, overall and by tier. |
| scripts/prefetch_dr4.py | Fills cache/dr4_epoch_photometry/ before 02, best targets first (clean core from 08, then other A/B, then the rest), split into shards for 2–3 terminals: `--shard i --nshards 3`, `--tiers core`, `--dry-run` for counts, `--name tess_mms` for the M&Ms (same cache). The archive is latency-bound (minutes per 10 sources in Dec 2026), so shards scale almost linearly. Ctrl-C safe; rerun fetches only what is missing. |

## Cluster files (slurm/)

| File | Purpose |
| --- | --- |
| slurm/_env.sh | Sourced by every job: `module load miniconda3; source activate ebatlas`, `cd` to the submit directory, one BLAS thread per process, `TESS_CACHE` (default cache/tess), `CATALOG` (default tebc). |
| slurm/submit_all.sh | `bash slurm/submit_all.sh`: checks the catalog and the cache are present, submits the refit array and a merge job that runs after it. `CATALOG=tess_mms bash slurm/submit_all.sh` refits the M&Ms (the name is passed to every job with `--export`). |
| slurm/refit_array.sbatch | 50-shard offline refit (4 cores, 8 GB, 2 h each; at most 25 running). O−C figures in runs/refit_oc/ (TEBC) or runs/<name>_refit_oc/. |
| slurm/merge.sbatch | Runs 05_merge_refit.py after the array. |
| slurm/download.sbatch | Optional: download on the cluster instead of the desktop. |
| slurm/test.sbatch | 20-EB offline test (~10 min). |
| slurm/README.md | Short version of the above. |

Always submit with `sbatch` from the repo root; logs go to slurm_logs/.

## Package modules (src/ebatlas/)

**Time and ephemerides**

| File | What it does | Main calls |
| --- | --- | --- |
| ephemeris.py | Gaia time ↔ BTJD (with the TCB/TDB offset). `Ephemeris` gives phase, propagated phase uncertainty and in-eclipse tests (nominal, secure, possible). | `Ephemeris(...)`, `.phase(t)`, `.phase_sigma(t)`, `.in_primary(t, mode)`, `gaia_time_to_btjd()` |
| eclipses.py | Measures eclipse widths, depths and secondary phase from a folded TESS light curve (TEBC lacks these). | `measure_eclipses(ephem, t, flux)` |
| planning.py | Phase uncertainty of each ephemeris at DR4 start, middle and end. | `phase_sigma_table(cat)` |

**Catalogs and cross-matching**

| File | What it does | Main calls |
| --- | --- | --- |
| catalogs.py | Loads EB catalogs into the catalog table; `read_tebc` handles TEBC's quirks, `read_tess_mms` the M&M catalog's (Oddo et al. 2026: point it at the folder with Tables 1–3, found by their titles; widths converted from days to phase; widths pinned at 0.6000 d dropped; no published period/epoch errors, so half the last digit is used; neighbouring TICs sharing one signal flagged `shared_signal`; flags in `mms_flags`; Gaia DR3 ID kept as `dr3_source_id`). `apply_refit` swaps in refit ephemerides (status ok and grade A/B only; catalog values elsewhere). | `load_catalog(path, "tebc")`, `load_catalog("data/tess_mms", "tess_mms")`, `row_to_ephemeris(row)`, `apply_refit(cat, refit)` |
| paths.py | Default file names per catalog name, used by every script's `--name`. TEBC keeps its historic names. | `catalog_paths(name)`, `add_name_argument(parser)`, `fill_defaults(args, attr="field", ...)` |
| crossmatch.py | ADQL goes through `_adql` (retries on 429/5xx; `output_format=` 'votable', 'ecsv' or 'csv'). Stage 1 catalog → DR3 (the catalog's own DR3 ID, else published table, else TIC → DR2 → DR3 queries, else position) with DR3 context. Stage 2 DR3 → DR4 through `gaiadr4.dr3_neighbourhood` plus flags and memberships (vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, rvs_two_body_orbit, nss_multiple_orbits); `add_dr4_memberships` adds missing ones to a cached match; `dr3_properties` fetches G, BP−RP, parallax and GSP-Phot Teff/distance. ADQL calls retry on 429. | `prepare_dr3_crossmatch(cat)`, `dr3_to_dr4(ids)`, `add_dr4_memberships(xm4)`, `dr3_properties(ids)`, `dr4_day_one_summary(xm)`, `gaia_neighbours(ra, dec)` |
| dr4_subset.py | DR4 cross-match for the whole catalog (cached) and the subset choice for 06 (grade, detached width 0.003–0.2, new-in-DR4 first); fetch order and shards for prefetch_dr4. | `dr4_crossmatch_all(...)`, `select_subset(...)`, `prefetch_order(xm3, xm4, graded, diagnostics)`, `shard(order, i, n)` |
| dr4_tables.py | Reference list of DR4 archive tables used by the project. Nothing to run. | `qualified(name)` |

**Gaia data access**

| File | What it does | Main calls |
| --- | --- | --- |
| datalink.py | Shared DataLink access: falls back between data structures, retries only transient errors, parses multi-source tables (`iter_tables` also takes the (tables, zip path) pair astroquery ≥ 0.4.12 returns with `dump_to_file=True`). | `load(...)`, `iter_tables(...)`, `split_by_source(...)` |
| gaia_epochs.py | DR3 epoch photometry fetch (cached per source) and conversion to the epoch table; applies DR3 photometry flags. | `fetch_dr3_epoch_photometry(ids, cache_dir=...)` |
| dr4_photometry.py | DR4 epoch photometry: converts the data-model columns and flags, reads files, downloads in batches of 10 with waits and a per-source cache (failed batches are retried next run, not marked empty; `_empty.txt` is merged on write, so parallel fetchers are safe), PyGaia noise forecast. | `read_epoch_photometry(file)`, `fetch_dr4_epoch_photometry(ids, cache_dir)` |
| noise.py | Empirical per-transit G noise from DR3 constant stars (the instrumental floor). | `fetch_constant_stars()`, `noise_curve(stars)`, `interp_curve(curve, G)` |

**TESS data and the refit**

| File | What it does | Main calls |
| --- | --- | --- |
| tess.py | One light curve per sector from SPOC, TESS-SPOC or QLP (in that order); compact .npz cache (~0.5 MB a target); `offline=True` reads only the cache. | `fetch_tess_lc(tic, cache_dir, offline)`, `save_compact`, `load_compact` |
| templates.py | Light-curve templates from folded TESS data, shared by refit and verification. | `tess_template(...)`, `GriddedTemplate` |
| ephemeris_fit.py | Per-sector eclipse timings against the template (depth-aligned, with a whole-orbit retry), sector quality control, linear fit with ML jitter and outlier clipping, O−C figure. | `refit_ephemeris(...)`, `sector_timing(...)`, `linear_fit(...)`, `oc_figure(...)` |
| errors.py | Error model shared by refit and Gaia fits: ML jitter (global maximum of the likelihood; before Dec 7, 2026 it could return 0 with mixed timing errors) and the instrumental floor. | `jitter_ml(...)`, `instrumental_floor(...)` |
| refit_catalog.py | Runs the refit over a catalog: parallel processes, resumable, sharded, per-target error capture; also the download-only pass and the shard merge. | `refit_catalog(...)`, `download_catalog(...)`, `merge_parts(...)` |
| refit_summary.py | Summary numbers and figure for a merged refit. | `summarize_refit(path)` |
| refit_grade.py | Robust re-fit from the sector timings (Theil–Sen start, 4σ clipping with a 1%-of-orbit floor, none below 4 timings) and grades: A rms O−C ≤ 0.005 of the orbit, B ≤ 0.02, C timings disagree, – fewer than 2 timings. | `grade_refit(summary, timings)`, `robust_ephemeris(E, T, err)` |
| refit_diagnostics.py | Diagnostics for 08: recomputes the robust fit 07 grades on and adds χ²ν, jitter ratio, rms and DR4 phase σ over the eclipse width, quadratic ΔBIC, sector success, dof-corrected regrade and flags (`FLAGS`, thresholds in `TH`). | `diagnose(graded, timings, sectors)`, `report(t)`, `figures(t, out)`, `clean_core(t)`, `disagreements(t)` |
| coverage.py | Which sectors a star fell on vs what MAST has vs what was used. | `audit_target(...)`, `coverage_figure(...)` |

**Verification, plots and the atlas**

| File | What it does | Main calls |
| --- | --- | --- |
| verify.py | Folds Gaia epochs on TESS ephemerides and checks the eclipses land where TESS says: period agreement, phase-offset scan against the TESS template (returns unconstrained instead of failing when no shift gives a positive eclipse scale), χ² split in/out of eclipse. Works for DR3 and DR4 (`release=`, `id_col=`). | `verify_dr3(cat, xmatch, out_dir, ...)`, `phase_offset_scan(...)` |
| plotting.py | `summarize` gives per-target statistics; `atlas_page` draws the page (full fold, primary and secondary zooms, G vs time). Y-limits come from the phase-binned TESS curve (or G), never one wild point or a bad TESS sector; off-scale points are edge triangles; the title shows the ephemeris phase uncertainty at Gaia epochs and warns above 0.05. | `summarize(ephem, epochs)`, `atlas_page(ephem, tab, tess=...)` |
| atlas.py | `build_pages` does the per-target work (one page at a time, progress every 100 EBs; each TESS light curve is released after its TIC's last EB, so memory stays flat); `build_atlas_dr3`/`build_atlas_dr4` are the full flows; `main` is the `ebatlas-build` command (`--catalog`/`--name` picks the catalog; the catalog path and `--xmatch` default to its files; `--refit` takes the graded file; DR4: `--dr4-xmatch` reuses the cached DR3→DR4 match, `--cached-only` pages only what is cached, reading each epoch file when its page is drawn (`CachedEpochs`), and skips unreadable files). | `ebatlas-build ...` |
| triage.py | Gaia-vs-TESS comparison per EB (depth ratio, expected S/N, full-phase offset, Gaia scatter), classes (`CLASSES`, rules in `classify`, thresholds in `TH`; accepts booleans read back from CSV) and flags (`FLAGS`; Gaia scatter judged against EBs of similar morphology by `relative_scatter`), system properties, population figures and report for 09. | `compare_gaia_tess(eph, tab, template)` (G and RP depth ratios), `odd_even(eph, t, f)`, `classify(rec)`, `run_triage(tasks, workers, on_result, stall_timeout)`, `save_measurements` / `load_measurements` (checkpoint), `system_properties(cat, dr3_props, xm3)` |
| vetting.py | Vetting scheme for 10: label vocabulary (`LABELS`), the labels that confirm each class (`EXPECTED`, sets), blind queue with controls, the local labelling page, merging labels files and the class-vs-label table with agreement and 'problem found' rates. | `make_queue(triage)`, `vetting_page(queue, atlas_dir, out)`, `read_labels(paths)`, `vetting_summary(triage, labels)` |
| pool.py | Runs a function over many tasks in worker processes for 09: a fresh pool per batch (Python 3.12's `max_tasks_per_child` deadlocks), spawn on every platform, one math-library thread per worker, a stall guard (tasks with no result in time are reported, the rest requeued), and tasks from a pool whose worker died re-run alone so only the culprit is reported. | `run_pool(fn, tasks, workers, batch, stall_timeout, on_result, on_failure)` |
| orbits.py | Gaia orbit solutions against TESS for 11 (column names read through `ORBIT_COLUMNS`, DR3 names first; add DR4's if the report says one is missing; `host_status` and `period_relation` label each solution; `rv_targets` picks period matches not on off-target EBs; for combined eclipsing+spectroscopic SB2 solutions K2 = K1 / mass_ratio and true masses use their inclination; reports cap each EB list at 60 rows), mass formulas, and an RV fitter with the period and primary-eclipse time fixed from TESS: γ and the semi-amplitudes are solved exactly for each (e, ω), which are searched on a refined grid or fixed (e=0 for circular); errors scale up when χ²ν > 1. Numpy only. Convention: phase 0 is the primary eclipse, RV1 = γ − K1 sin 2πφ for a circular orbit. Epoch RVs are read by dr4_rvs.py. | `fit_epochs(t, rv1, err1, ok1, P, t0, rv2, err2, ok2)` (robust wrapper for 12: e choice, clipping, swaps, labels), `rv_page`, `rv_summary_figure`, `fetch_orbit_solutions(ids, table)` → (table or None, format or error), `compare_solutions(sol, ebs, table)`, `fit_rv(t1, rv1, err1, P, t0, t2, rv2, err2, e=None)`, `msini3(P, K1, K2, e)`, `mass_function(P, K1, e)`, `ecosw_from_secondary(phase)` |
| dr4_rvs.py | DR4 epoch radial velocities: SINGLE and DOUBLE DataLink layouts (confirmed Dec 9, 2026) → one standard table per source (rv1/rv2 with errors and validity, times, barycentric time correction, reordered/assumed-SB2 flags), per-source cache with an empty list per kind, BTJD with or without obs_time_bary_corr. | `standardize(tab, kind)`, `fetch_epoch_rvs(ids, kind, cache_dir)`, `btjd(tab, add_bary)` |
| synthetic.py | Simulated EB light curves, Gaia-like sampling and DR4-format files, for tests and rehearsals. | `eb_model(...)`, `make_dr4_epoch_photometry(...)` |

**DR4 epoch astrometry (the tertiary-companion extension)**

| File | What it does | Main calls |
| --- | --- | --- |
| dr4_astrometry.py | Reads EPOCH_ASTROMETRY files, builds barycentric times, flattens to along-scan CCD measurements, fits a single-star model, a circular-orbit periodogram and an eccentric orbit grid. Use `include_excess_noise=False` when hunting binarity. | `read_epoch_astrometry`, `al_observations`, `fit_five_parameter_al`, `orbit_grid_fit` |

## Examples and tests

| File | Purpose | Network? |
| --- | --- | --- |
| examples/synthetic_demo.py | Quickest install check; makes docs/synthetic_demo.png. | No |
| examples/tebc_ephemeris_precision.py | Phase precision of the catalog ephemerides at DR4 epochs; makes docs/tebc_phase_precision.png. | No |
| examples/release_day_rehearsal.py | DR4 dress rehearsal on synthetic data-model files; writes docs/release_rehearsal/. | No |
| examples/dr4_astrometry_sample.py | Diagnostics on a DR4 epoch-astrometry file; writes to private_figures/. | No |

`pytest -q` runs everything offline (149 pass: 113 before the M&M catalog, 27 in test_tess_mms.py, 9 in test_dr4_rvs.py; 1 skipped without the private sample; checked on Python 3.12 and 3.13, the M&M tests on 3.13):

| Test file | Covers |
| --- | --- |
| test_ephemeris.py | Time conversion, phase wrapping, phase-uncertainty growth, eclipse masks |
| test_catalogs.py, test_tebc_and_eclipses.py | Catalog mapping, TEBC quirks (fixture in tests/data/), eclipse measurement |
| test_tess_mms.py | M&M reader on the published tables cut to eight systems (tests/data/tess_mms/): days → phase widths, capped widths, coarse epoch, duplicated TIC, shared signals, repeated sectors, missing values, tables found by title, Table 3 optional; stage 1 uses catalog DR3 IDs without TIC queries; per-catalog file names (TEBC's unchanged); `ebatlas-build --name`; every pipeline script takes `--name` |
| test_gaia_epochs.py, test_datalink.py | DR3 conversion; DataLink fallbacks, retries and parsing |
| test_dr4_photometry.py, test_dr4_release.py | DR4 reader and flags; DR3→DR4 match, day-one summary, subset run, 429 retries, dropped connections, prefetch tiers and shards, parallel fetchers' empty lists, cached-only atlas without network, light curves released during the page build |
| test_outliers_and_periods.py | Gaia flags, file-name source IDs, plot limits, double-period refold, shared normalisation |
| test_ephemeris_fit.py, test_refit_hardening.py | Refit recovers periods, sector QC, wide retry, diluted sectors, jitter (incl. the mixed-error global maximum), outlier sectors |
| test_refit_catalog.py | Resume, shards, offline retry, merge, cache safety under parallel downloads |
| test_refit_grade.py | Grades, robust clipping, `apply_refit` grade filter, plot limits with one wild point, refit diagnostics flags |
| test_verify.py, test_diagnostics.py | Phase-offset recovery, verification offline, error diagnostics, coverage audit |
| test_triage.py | Depth ratio (agreeing, flat, diluted), full-phase offset, class rules, vetting queue/page/labels/summary, adding memberships to a cached match, offset scan with no positive fit, triage in spawned worker processes, main guards in scripts that start processes, measurement checkpoint round trip, Teff from the TEBC-format catalog, tentative off-target and morphology-relative scatter, odd/even depths, RP depth ratio, half-orbit and drift rules, page limits with a bad TESS sector |
| test_orbits.py | Mass formulas, RV sign convention (circular and eccentric), secondary-eclipse phase vs e cos ω, RV fits recovering an eccentric double-lined orbit and a circular single-lined one, error scaling, tolerant column names, period aliases and trusted hosts in the solution comparison; ECSV fallback when the VOTable is unparseable, a failed query is not an empty result, host status and period relation, RV targets keep hosts the photometry can't judge, DataLink tuple results, inspect_datalink `--zip` offline |
| test_dr4_rvs.py | Epoch-RV reader for both layouts and both kinds, invalid points, barycentric time correction, cached fetch with the empty list, double-lined fit with swapped transits, outliers and exchanged labels, eccentricity only when needed, single-lined phase-reversal flag, the bary test picking the right convention, script 12 offline end to end |
| test_pool.py | Worker pool: many tasks across several pools finish (the 3.12 deadlock), a stuck task is reported while the rest finish, a worker that dies and a task that raises are reported without failing the others |
| test_dr4_astrometry.py | Synthetic fits; one test runs only when the private sample is in tests/private/ |

## Docs and configuration

| Path | What it is |
| --- | --- |
| README.md | Public face: what the pipeline does, an example DR4 page, quick start, ideas for what's next, feedback contact |
| docs/RUNBOOK.md | The plan as numbered steps, including moving to another computer |
| docs/Repo_Guide.md | This file |
| docs/RELAY_LOG.md | Dated notes for the next person in the relay |
| docs/DR4_NOTES.md | What we learned from the draft data model and the pre-release sample |
| docs/release_rehearsal/, docs/*.png | Synthetic outputs (fake source IDs 9000…), safe to publish |
| atlas_dr4/summary.csv | Summary of the full DR4 atlas run (one row per EB). The pages (atlas_dr4/TIC*.png) and atlas_dr4/triage/ are gitignored; the pages were removed from the tree on Dec 8, 2026 but remain in git history (~1 GB). Other catalogs' atlases (atlas_<name>_dr4/) follow the same rules. |
| docs/dr4_examples/ | Example atlas pages from public DR4 with a README of counts (scripts/export_examples.py) |
| dr4_targets.csv | Target list from export_dr4_targets.py (dr4_source_id, ra, dec, eb_id, tier, cached) |
| vetting/ | labels_<name>.csv from 10_vetting.py (IDs and labels only; commit them) and vetting_report.md |
| CONTRIBUTING.md, CONTRIBUTORS.md | How to join in, pre-release data rules, contributor list |
| environment.yml | Conda environment `ebatlas` (Python 3.12, astroquery ≥ 0.4.11, lightkurve, PyGaia, tess-point, the repo itself in editable mode) |
| pyproject.toml | Package definition and the `ebatlas-build` command |
| .gitignore | Keeps data, caches, run outputs and pre-release material out of git (including data/tess_mms/ and every atlas_*/ page, triage, orbits and rv folder; check that atlas_*/rv/ is covered) |

## Data files (gitignored)

None of these are in git, so a fresh clone has none of them. `python scripts/check_data.py`
lists what is present; RUNBOOK Part 4 shows how to carry them to another computer.

| Path | Made by | Used by | If lost |
| --- | --- | --- | --- |
| data/TEBC.csv | Download (Prša et al. 2022) | everything | Re-download |
| data/tess_mms/ | Download: the M&M paper's machine-readable Tables 1–3 (Oddo et al. 2026, ApJ 996, 82; Table 1 from the erratum), any file names | everything with `--name tess_mms` | Re-download |
| data/tebc_dr3_xmatch.ecsv | 01 | 03, 06, 02 | ~4,600 archive queries |
| data/tebc_dr4_xmatch.ecsv | 06 (step 1), or prefetch_dr4 if missing | 06, prefetch_dr4, inspect_datalink | Rerun 06 `--refresh-xmatch` (archive may 429) |
| data/tebc_refit.csv, _timings.csv, _sectors.csv | 05 (cluster) | 07, 08, 03, apply_refit | Full cluster refit |
| data/tebc_refit_graded.csv | 07 | 08, 06, 02 | Seconds |
| data/<name>_* for another catalog (dr3_xmatch, dr4_xmatch, refit*, refit_graded, dr3_properties) | same steps with `--name` | same | as for TEBC; the M&M stage 1 needs only the DR3 context query (the IDs come with the catalog) |
| data/dr3_noise_curve.ecsv | diagnose_errors `--noise-curve` | 03, 06, 09 | One archive query set |
| data/tebc_dr3_properties.ecsv | 09 (first run) | 09 | One archive query |
| data/dr4_nss_two_body_orbit.ecsv, data/dr4_rvs_two_body_orbit.ecsv | 11 (first run) | 11 | Two archive queries |
| <atlas>/triage/triage_measurements.ecsv | 09 | 09 (resume, reclassify) | The slow part of 09 (an hour or more for the full atlas) |
| cache/tess/ | 04 `--download-only` | 04, 03, 06, 02 | Days of MAST downloads (3–6 GB) |
| cache/dr3_epoch_photometry/, cache/dr4_epoch_photometry/ | 03, 06, prefetch_dr4 | 03, 06, 02 | Slow DataLink fetches |
| cache/dr4_epoch_rvs/ (<id>_single.ecsv, <id>_double.ecsv, _empty_*.txt) | 12 | 12 | DataLink fetches (about 1,300 sources) |
| runs/refit_oc/ | 04 (cluster) | looking by eye | Full cluster refit |
| runs/refit_diagnostics/ | 08 | deciding the DR4 subset, looking by eye | Seconds |
| runs/, verify_dr3*/, atlas_dr4/TIC*.png, atlas_dr4/triage/, atlas_dr4/orbits/, atlas_dr4/rv/, runs/vetting/ | 03, 06, 02, 09, 10, 11, 12 | your notes | Rerun the script |
| tests/private/, private_figures/ | You (pre-release sample) | test_dr4_astrometry, astrometry example | Not replaceable |

**Pre-release data rule:** files go only in tests/private/ and figures from them only in
private_figures/. Never commit or post either.

## Working in a notebook

```python
from ebatlas.catalogs import load_catalog, apply_refit, row_to_ephemeris
from ebatlas.dr4_photometry import read_epoch_photometry
from ebatlas.tess import load_compact
from ebatlas.plotting import summarize, atlas_page

cat = apply_refit(load_catalog("data/TEBC.csv", "tebc"), "data/tebc_refit_graded.csv")
# M&Ms: load_catalog("data/tess_mms", "tess_mms"), refit "data/tess_mms_refit_graded.csv"
row = cat[cat["refit_grade"] == "A"][0]
eph = row_to_ephemeris(row)
epochs = read_epoch_photometry("cache/dr4_epoch_photometry/<file>")   # {source_id: table}
sid, tab = next(iter(epochs.items()))
print(summarize(eph, tab))
atlas_page(eph, tab, out="page.png")
```

For the astrometry extension: `read_epoch_astrometry` → `al_observations(tab,
include_excess_noise=False)` → `fit_five_parameter_al` per source; a UWE well above 1 is a cue
to run `orbit_grid_fit`.

## Background: TIC → Gaia DR3 cross-matching

A catalog that publishes its own Gaia DR3 IDs (the M&M catalog's Table 1) is matched by those
IDs first (`match_method` 'catalog'); only the DR3 context is queried.

The published TIC/Gaia DR3 table (Hardegree-Ullman et al. 2026, RNAAS 10, 77;
doi:10.3847/2515-5172/ae5b91, table doi:10.26134/exofop6) follows the same route as stage 1
(TIC v8.2 → DR2 → dr2_neighbourhood → DR3) but keeps only matches within 100 mas and |ΔG| ≤
0.2 mag. With `--tic-dr3`, stage 1 uses that table first (read lazily with Polars, so only
TEBC rows load), falls back to our queries for TICs it lacks and to a 2″ position match for
TICs without a DR2 ID, and flags every match with `passes_hu26_cuts` and `shared_dr3_id`.
The ΔG cut can drop deep EBs whose mean magnitude changed between releases; the fallback
recovers them and the flag marks them for a look by eye. Cite the paper and table if you use it.

## DR4 settings (confirmed Dec 2–4, 2026)

| Setting | Where | Value |
| --- | --- | --- |
| TAP schema | `DR4_XMATCH` in crossmatch.py, `DR4_SCHEMA` in dr4_tables.py | gaiadr4 |
| DR3 → DR4 table | `DR4_XMATCH` | dr3_neighbourhood (DR4 ID column `source_id`, plus `probable_match`) |
| Epoch-photometry flag | crossmatch.py | all_source_flags.has_epoch_photometry |
| DataLink release string | `DR4_DATALINK` in dr4_photometry.py, `--data-release` in 06 | "Gaia DR4" |