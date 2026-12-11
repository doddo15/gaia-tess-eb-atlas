# ebatlas: Repository Guide

Updated Dec 11, 2026 (step 18: true mutual inclinations from the inner pair's photocentre wobble; morphology classes in steps 13–16; step 17: Gaia SB2 masses against catalog masses, e.g. the M&M SED masses, and step 11 without a triage; step 16: checking compact and other outer orbits from TESS eclipse times and Gaia epoch data; Dec 10, steps 13–15: third bodies, inner orbits, masses; one-panel paper-style figures; whose RVs Gaia measured, alignment one orbit per EB; local DR4 copy; earlier: steps 11–12, M&M catalog, one layout for every catalog)

What every file in the repo is for and how to use it. For the step-by-step plan (refit, DR4
atlas, moving to another computer) see [RUNBOOK.md](RUNBOOK.md); for what changed when, see
[RELAY_LOG.md](RELAY_LOG.md).

## The big picture

One pipeline, run in numbered steps. Each catalog EB gets a Gaia ID, its ephemeris is refit
from every TESS sector and graded, and Gaia epoch photometry is folded on that ephemeris
(first DR3 as a check, then DR4). The output is one atlas page and one summary row per EB.

```
data/<name>/catalog ──01──> dr3_xmatch.ecsv ──────────06 (step 1)──> dr4_xmatch.ecsv
    │                                                                    │
    ├──04 --download-only──> cache/tess/  (desktop, needs internet)      │
    │                            │                                       │
    │            04 --offline on SLURM, 50 shards ──05 merge──>          │
    │                 refit.csv + refit_timings.csv + refit_sectors.csv  │
    │                            │                                       │
    │                    07 grade──> refit_graded.csv                    │
    │                    08 diagnostics──> runs/<name>/refit_diagnostics/│
    │                            │                                       │
    ├──03 DR3 verification <─────┤                                       │
    └──────────────────────────06 DR4 subset atlas <─────────────────────┘
                               02 full DR4 atlas (ebatlas-build) ──> atlas/<name>/
                               09 triage ──> 10 vetting, 11 orbits ──> 12 RV fits ──> 15 masses
                                                          11 orbits ──> 13 third bodies ──> 16 vetting, 18 mutual inclinations; 14 inner orbits
dr4_xmatch.ecsv + catalog masses ──17 mass check (Gaia SB2 masses vs catalog; no refit, atlas or triage needed)
```

**One layout for every catalog.** Every script takes `--name` (default `tebc`; also `tess_mms`, the
TESS M&M catalog of Oddo et al. 2026), and `src/ebatlas/paths.py` turns the name into every default
file, with no special case for any catalog:

```
data/<name>/catalog.csv (TEBC) or catalog/ (M&Ms: the published Tables 1-3)
data/<name>/dr3_xmatch.ecsv, dr4_xmatch.ecsv, refit.csv, refit_timings.csv, refit_sectors.csv,
            refit_graded.csv, refit_summary.png, dr3_properties.ecsv, dr4_<orbit table>.ecsv, dr4_targets.csv
atlas/<name>/       pages, summary.csv, triage/, orbits/, rv/
runs/<name>/        refit_diagnostics/, refit_oc/, verify_dr3/, dr4_prelim/, vetting/
vetting/<name>/     labels_<vetter>.csv, vetting_report.md (committed)
```

DR4 data can come from the archive or from a local copy (the Flatiron mirror: scripts/mirror_extract.py there, scripts/gaia_mirror.py import here); both fill the same caches. Shared by every catalog (keyed by TIC or Gaia ID): cache/tess/, cache/dr3_epoch_photometry/,
cache/dr4_epoch_photometry/, cache/dr4_epoch_rvs/ and data/dr3_noise_curve.ecsv. Paths given on the
command line still win. `python -m ebatlas.paths <name> [field]` prints them (the shell and SLURM
scripts use it). Adding a catalog: a reader in `catalogs.READERS` and one entry in `paths.CATALOGS`.
Files from before Dec 9, 2026 (data/TEBC.csv, data/tebc_*, atlas_dr4/, ...) are moved by
`scripts/migrate_layout.py`.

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
the script, and without the guard it would start itself again. Scripts 01–18, prefetch_dr4,
dr4_census, check_tess_cache, audit_tess_coverage, export_dr4_targets, export_examples, check_data and 10 take `--name` (default `tebc`),
which sets their default files; `--help` shows them.

| Script | What it does | Reads → writes | Network? |
| --- | --- | --- | --- |
| scripts/01_prepare_dr3_xmatch.py | Stage 1: catalog → Gaia DR3 IDs plus DR3 context (RUWE, epoch-photometry flag, DR3 EB class). A catalog that publishes DR3 IDs (the M&Ms) uses them directly (`match_method` 'catalog'). Add `--tic-dr3 <file>` to use the Hardegree-Ullman et al. table first for the rest. | catalog (data/tebc/catalog.csv, or data/tess_mms/) → data/<name>/dr3_xmatch.ecsv | Yes |
| scripts/04_refit.py | Refits every ephemeris from all TESS sectors. `--download-only` fills the TESS cache (desktop); `--offline --shard i --nshards N` refits from the cache (cluster). Resumable: finished targets are skipped. `--sample 100` for a trial. | catalog, cache/tess/ → data/<name>/refit_part*.csv, runs/<name>/refit_oc/ | Download step only |
| scripts/05_merge_refit.py | Merges the shard files and prints a summary. | parts → data/<name>/refit.csv, _timings.csv, _sectors.csv, _summary.png | No |
| scripts/07_grade_refit.py | Re-fits each ephemeris robustly from its sector timings and grades it A/B/C/– (see refit_grade.py). Takes seconds. | data/<name>/refit*.csv → data/<name>/refit_graded.csv | No |
| scripts/08_refit_diagnostics.py | Fit-quality checks beyond the grade (see refit_diagnostics.py): χ²ν and jitter vs formal timing errors, drift and DR4 phase σ in units of the eclipse width, dof-corrected regrade, curvature, width plausibility, look-by-eye flags, the clean-core count. Run after 07, before 06/02. Takes seconds. | data/<name>/refit_graded.csv, _timings.csv, _sectors.csv → runs/<name>/refit_diagnostics/ (refit_diagnostics.csv, diag_report.md, two figures) | No |
| scripts/03_verify_dr3.py | DR3 verification: folds DR3 epoch photometry on the refit ephemerides, scans for a phase offset, writes pages and verification.csv. `--limit`, `--sample`, `--min/max-period`, `--no-refit`. | catalog, xmatch → runs/<name>/verify_dr3/ | Gaia only (TESS from cache) |
| scripts/06_dr4_subset.py | DR4 day-one: cross-matches the whole catalog DR3 → DR4 (cached), prints day-one counts, then folds DR4 epoch photometry for a subset. Defaults: grade-A, detached EBs, new-in-DR4 first, `--limit 20`. Widen with `--grades AB`, `--all-morphologies`. `--xmatch-only` stops after the cross-match. | catalog, both xmatches, graded refit, cache/tess → data/<name>/dr4_xmatch.ecsv, cache/dr4_epoch_photometry/, runs/<name>/dr4_prelim/ | Gaia only |
| scripts/02_release_day.sh | Full DR4 atlas via `ebatlas-build --release dr4`, using the graded refit. Extra flags pass through, e.g. `--limit 10`; `--cached-only --dr4-xmatch data/tebc/dr4_xmatch.ecsv --out runs/tebc/early_atlas/` makes an early atlas from whatever is already cached, with no archive calls. Another catalog: `CATALOG=tess_mms bash scripts/02_release_day.sh`. | → atlas/<name>/ | Gaia only (none with `--cached-only --dr4-xmatch`) |
| scripts/09_atlas_triage.py | Triage of an atlas run: for each EB, Gaia eclipse depth relative to TESS (≈1 agrees, ≈0 flat/off target, >1 TESS diluted), the S/N Gaia would see the TESS eclipse at, a full-phase offset scan and Gaia scatter; one class per EB (consistent, deeper/shallower in Gaia, off target, phase offset, not covered, ephemeris unreliable, TESS fold bad) plus flags (not in Gaia's EB table, tentative off target, Gaia scatter high for its morphology, fragile phase offset, drift candidate, odd/even eclipses differ, no secondary, ...); deeper/shallower are judged in RP (closest to TESS) and half-orbit shifts with matching depths are not offsets (both from the first vetting round); class shares and Gaia EB-table recall against G, period, distance, Teff, morphology, latitude. Cheap steps run first; per-EB measurements are saved every 100 EBs to atlas/<name>/triage/triage_measurements.ecsv, so a rerun resumes or, with nothing left to measure, only reclassifies (seconds); `--remeasure` starts over. `--workers` (default 2; see pool.py: a fresh pool every 50 EBs per worker, one math thread each); an EB that gives no result for `--stall-minutes` (15) is saved as an error and `--retry-errors` measures those again. M&M catalog: `09_atlas_triage.py --name tess_mms` (no morphology coefficient, so that population panel stays empty). | atlas summary.csv, DR4 + TESS caches, graded refit, stage-1 file → atlas/<name>/triage/ (triage_measurements.ecsv, triage.csv, triage_report.md, 3 figures); data/<name>/dr3_properties.ecsv | One DR3 query, cached (none with `--offline`) |
| scripts/10_vetting.py | Looking by eye, tracked. `queue`: blind shuffled queue of the triage classes worth a look plus random 'consistent' controls, and a local labelling page (buttons or keys, fixed label vocabulary, download/load CSV). `summary`: merges vetting/<name>/labels_*.csv and compares labels with the triage classes (controls measure what the triage misses). | atlas/<name>/triage/triage.csv, atlas pages → runs/<name>/vetting/ (queue.csv, vetting.html); vetting/<name>/labels_<vetter>.csv → vetting/<name>/vetting_report.md | No |
| scripts/11_orbits.py | Gaia DR4 orbit solutions against TESS. Fetches every column of nss_two_body_orbit and rvs_two_body_orbit for the triaged DR4 IDs (cached; `--refresh` queries again; a failed query is never cached and an empty cache is asked again; if astropy refuses the archive's VOTable, as it does for nss_two_body_orbit's `original_solution_types`, the query is repeated as ECSV, then CSV). Per solution: Gaia/TESS period relation (match, within 1% or 3σ, to TESS or a simple multiple; outer, Gaia > 5× TESS, a third-body candidate; other), Gaia e cos ω against the TESS secondary phase, M1 sin³i and M2 sin³i when both semi-amplitudes are given, else the mass function, and the host status from the triage (confirmed, unknown, wrong star). The report compares source counts with the cross-match memberships and lists every column DR4 returned. Another catalog with `--name`; its solutions are cached in their own files, and a cache does not record which IDs it was asked for, so use `--refresh` after triaging more EBs. `--no-triage`: DR4 IDs from the DR3→DR4 cross-match instead of the triage (through the catalog's own DR3 IDs, else the stage-1 file `--dr3-xmatch`), every host 'unknown' (class not_triaged), so rv_targets.txt keeps every period match and step 12 can run on a catalog with no atlas yet (the M&Ms); without a triage file and without the flag it stops and says so. | atlas/<name>/triage/triage.csv (or, with `--no-triage`, data/<name>/dr4_xmatch.ecsv), catalog, graded refit, data/<name>/dr4_xmatch.ecsv (counts) → data/<name>/dr4_nss_two_body_orbit.ecsv, data/<name>/dr4_rvs_two_body_orbit.ecsv; atlas/<name>/orbits/ (orbits.csv, orbits_report.md, orbits.png, rv_targets.txt) | Two queries, cached |
| scripts/12_rv_fit.py | Fits Gaia DR4 epoch RVs on the TESS ephemerides (period and primary-eclipse time fixed). Targets from 11 (spectroscopic solution, period matches TESS, not off target; double-lined first; `--only sb2`, `--limit`). Fetches EPOCH_PARAMETERS_RVS_DOUBLE / _SINGLE per source (cached, resumable; `--cached-only` for no archive calls). Per EB: transits inside the TESS eclipses left out (`--keep-eclipse-points` keeps them) and, double-lined, transits where the two velocities differ by less than `--min-sep` (50 km/s: blended lines); circular fit first with per-transit primary/secondary swaps and clipping at 5× the robust scatter; errors rescaled so that fit has χ²ν ≥ 1; eccentric only if it wins by ΔBIC > 10 with TESS priors (e cos ω from the secondary phase, e sin ω from the eclipse widths, e below the limit from the primary width); star 1 = eclipsed at primary eclipse; 2 × P_TESS tried where Gaia's SB2 period is double; a free-shift scan says whether the RV curve sits off the TESS ephemeris. Fits are flagged (kept out of the mass table) for raw χ²ν ≥ 10, K sign problems, e at its limit or a shifted RV curve; the report also lists unflagged fits whose K differs from Gaia's by > 10%. `--bary auto` (default) decides from the data whether obs_time_bary_corr must be added to obs_time_rv. M sin³i (and M with Gaia's eclipsing-binary inclination), K compared with Gaia's. Another catalog with `--name` (the epoch-RV cache is per source, shared). | atlas/<name>/orbits/orbits.csv, catalog, graded refit → cache/dr4_epoch_rvs/; atlas/<name>/rv/ (rv_fits.csv, rv_report.md, rv_summary.png, pages/<eb_id>.png) | DataLink (none with `--cached-only`) |
| scripts/13_triples.py | Third bodies. For every Gaia orbit on an EB (11's orbits.csv): inner pair, third body or other star (`triples.classify`); outer orbits tested for dynamical stability (Mardling & Aarseth, coplanar), scanning-law aliases (63 d, 1 yr and harmonics, beats), the DR4 baseline and astrometric significance, and against the TESS eclipse timings: Gaia's orbit predicts the light-time curve (spectroscopic, where Gaia has K: K P √(1−e²)/2π, exact for the star whose lines were measured; else astrometric: a0/parallax · sin i, sign arbitrary since Gaia gives the node in [0°, 180°)), fitted to refit_timings.csv with a free linear ephemeris and a signed amplitude, plus a free-phase scan that exposes a wrong t_periastron zero point (J2017.5 confirmed Dec 10). Confirmed needs Δχ² > 25 at Gaia's phase and ≥ 0.3× the prediction; contradicted, |A| + 2σ below that; amplitudes beyond what any third body can give at that period (`max_ltte_amplitude`) make the orbit suspect; the dynamical timing term is estimated (`dyn_etv_s`). For spectroscopic outer orbits, whose velocities they are (`rv_star`): in phase → the EB's; in antiphase → the third star's, and then the amplitude ratio is M3/M12, giving both outer masses (true masses with Gaia's inclination) and the third star's share of the G light (β_G). Third-body masses (dark-companion), EB masses (our RV fits, Gaia SB2, or a Teff guess), lower limits on the mutual inclination, and the alignment test on one astrometric orbit per EB: |cos i_out| against isotropy, against isotropy seen through Thiele–Innes noise at each orbit's significance, and against a control sample (`--control`, from mirror_extract `--nss-control`), plus a fit of the nearly coplanar fraction and splits by P_out, P_out/P_in, e_out and significance; and how often an EB has a Gaia outer orbit against P_in (out of every EB the triage observed, off-target ones removed; `--catalog` for the periods), also by the inner pair's morphology class (detached, semi-detached, overcontact, where their periods overlap); triples.csv carries morph_coeff and morph_class, ellipsoidal inner pairs are left out of the alignment test (not necessarily edge-on), and the alignment is split by inner morphology too. | atlas/<name>/orbits/orbits.csv (11 rerun on Dec 10 for t_periastron, node, a0, parallax), data/<name>/refit_timings.csv, refit_graded.csv, catalog, triage.csv, data/<name>/mirror/gaia_source.parquet (ref_epoch; else `--ref-epoch`) → atlas/<name>/triples/ (triples.csv, triples_report.md, alignment.json, figures/ one panel per file as png + pdf: p1_p2, p2_e2, cos_i2, cos_i2_by_period_ratio, cos_i2_by_e2, etv_over_rv, outer_fraction_vs_p1, outer_fraction_vs_p1_by_morphology; pages/<eb_id>_<solution>_<P>d.png O−C with the predicted light-time curve) | No |
| scripts/14_inner_orbits.py | The eclipsing pairs' own orbits: one Gaia solution per EB on the TESS period (EclipsingSpectroSB2 > SB2 > … > EclipsingBinary); Gaia vs TESS e cos ω per solution kind, double-lined solutions compared allowing Gaia to label the stars the other way (`ecosw_swapped`: both \|e cos ω\| > 0.02, opposite signs); e vs P and the tidal circularization period (where half the EBs are eccentric) from Gaia e (eclipsing and double-lined solutions only: SB1 eccentricities are noise-dominated) and from TESS \|e cos ω\| > 0.03 (`--ecosw-min`; 0.01 shown as the noise floor) for every EB, with bootstrap ranges and split at Teff 6250 K; SB2 mass ratios (twin fraction, with the selection caveat), M sin³i or true masses; our step-12 fits vs Gaia's. Morphology (`morphology.USE`): circularization uses detached and unclassified EBs only (semi-detached ones are shown separately: mass transfer keeps them circular), the e cos ω comparison leaves out overcontact and ellipsoidal ones; inner_orbits.csv carries morph_coeff and morph_class. | orbits.csv, catalog, graded refit, triage.csv (Teff), rv/rv_fits.csv (optional) → atlas/<name>/inner_orbits/ (inner_orbits.csv, inner_orbits_report.md, figures/: e_vs_p, eccentric_fraction, ecosw_gaia_vs_tess, mass_ratio, png + pdf) | No |
| scripts/15_masses.py | Stellar masses from Gaia epoch RVs ("how precisely can Gaia alone weigh stars?"): step 12's double-lined fits that are not flagged; M sin³i of both stars (RVs from Gaia; TESS fixes only P and the eclipse time; the eclipses make sin³i ≥ 0.955 for i > 80°), true masses where Gaia's eclipsing solution gives i; fractional precision σM/M for FGK stars (`--teff-min`/`--teff-max`, default 3900–7300 K from the triage Teff; EBs with a Gaia RVS template below 4000 K left out, so M dwarfs never enter: step 17 covers them; overcontact and ellipsoidal inner pairs left out, see morphology.py), by F/G/K and by number of RV epochs; our M1 sin³i against Gaia's own orbit solutions; the report counts the fits by morphology class. `--catalog` (default from `--name`) for the classes. | atlas/<name>/rv/rv_fits.csv, triage.csv, catalog → atlas/<name>/masses/ (masses.csv, masses_report.md, figures/: m1_m2, mass_precision, mass_precision_cdf, mass_vs_teff, ours_vs_gaia) | No |
| scripts/16_vet_tertiaries.py | Checks Gaia outer orbits before they count as triples, from both sides (`tertiary_vetting`). TESS: one time per eclipse (a sector-averaged timing smears any outer period shorter than a sector), sinusoids at P2 and P2/2 with an empirical false-alarm probability from the same fit at random periods (robust to spots and red noise), Gaia's light-time curve at Gaia's phase, primary vs secondary, the 3σ amplitude limit against step 13's predicted dynamical pull, eclipse depth per sector, and the light curve minus the EB model folded on P2. Gaia: epoch RVs against inner, outer and both orbits (ΔBIC), the residual periodogram at P2 and the alias test (the inner orbit alone at Gaia's epochs giving the P2 power); epoch astrometry, when the mirror extract has it: an orbit at P2 against random periods and the blend test (residuals following the eclipses). One verdict per solution: supported, gaia_only, excluded_by_timing, alias, not_in_epoch_data, second_pair, blend, undecided. Default selection: confirmed and candidate outer orbits with P2 < 100 d or P2/P1 < 30 (`--max-p2`, `--max-ratio`); `--all-confirmed` adds every timing-confirmed one, `--eb` picks EBs. `--bary add/none` for the RV times (as step 12 decided). By morphology: overcontact EBs are timed on the mean of each primary and secondary (starspots shift them oppositely), semi-detached ones with a quadratic term (mass transfer); the eclipsing pair's own photocentre wobble at P1 (edge-on, TESS phase) is part of the astrometric base model, so it cannot pass for an outer orbit. An EB whose tests fail is recorded as undecided with the error in its reasons, and the run goes on (before Dec 11, an EB with no secondary-eclipse timings stopped it: singular matrix). | atlas/<name>/triples/triples.csv, catalog, refit_graded.csv, cache/tess, cache/dr4_epoch_rvs, cache/dr4_epoch_photometry, data/<name>/mirror/epoch_astrometry.parquet (optional) → atlas/<name>/tertiary_vetting/ (vetting.csv, vetting_report.md, figures/etv_limits png + pdf, pages/<eb_id>.png, timings/<eb_id>_eclipse_timings.csv) | No |
| scripts/17_mass_check.py | Are Gaia's double-lined orbits good enough to weigh these stars? Gaia DR4 orbit masses against the catalog's own masses (the M&M SED masses, Table 3; any catalog with m1, m2, or `--masses` CSV with eb_id or tic_id, m1, m2, optional m1_err, m2_err; `--mass-err` fractional error where none is given, default 0.10, since Table 3 has none). Needs only the DR3→DR4 cross-match; refit (TESS periods), triage (wrong-star hosts left out) and step 12's rv_fits.csv are used if present. Gaia solutions from the per-catalog orbit cache that step 11 and the mirror import write (missing ones fetched for every DR4 ID of the catalog; `--refresh`; `--cached-only`), gaiadr4.nss_masses from the mirror or data/<name>/dr4_nss_masses.ecsv (else fetched; a failure only skips that part). Per solution with a semi-amplitude: masses by Monte Carlo over Gaia's K1, K2 (or K1 and q), e, i errors; inclination from Gaia's eclipsing solution, `--inclinations` CSV (eb_id or tic_id, inc, inc_err), or the eclipse prior (cos i uniform below (R1+R2)/a, radii from the catalog, else π × primary width); label-free comparison (M1+M2, heavier vs heavier, q ≤ 1), because Gaia's primary need not be TESS's; Gaia K against the K the catalog masses predict (single-lined solutions too: blended twin lines show as K well below 1); usable = period matches TESS at 1× or 2×, not a shared TESS signal, not a wrong-star host; one solution per EB in the statistics (eclipsing first, then the most significant). Report: funnel from catalog to usable SB2 orbits, precision table, Gaia/catalog median with bootstrap error, robust scatter, χ²ν with Gaia's errors alone and the scatter they leave unexplained, splits by Teff, Gaia RVS template Teff (epoch-RV cache or mirror gaia_source), G, period, RV epochs and significance; nss_masses and our step-12 fits (TESS labels, star 1 vs catalog m1) compared the same way; the DR4 column names found. `--precise` (0.10) sets the σM/M counted as precise. | catalog, data/<name>/dr4_xmatch.ecsv, orbit caches; optional: refit_graded.csv, triage.csv, rv/rv_fits.csv, data/<name>/mirror/ (nss_masses, gaia_source), cache/dr4_epoch_rvs/ → atlas/<name>/mass_check/ (mass_check.csv, nss_masses_vs_catalog.csv, mass_check_report.md, figures/: mtot_gaia_vs_catalog, masses_gaia_vs_catalog, q_gaia_vs_catalog, ratio_vs_teff, ratio_vs_gmag, ratio_vs_period, precision_cdf, k_ratio, ours_vs_catalog; png + pdf) | Up to three queries, cached (none with `--cached-only`) |
| scripts/18_mutual_inclinations.py | True mutual inclinations (`tertiary_vetting.joint_astrometric_fit`, `mutual_inclination_mc`). Step 13's alignment test has only i_out; the inner node Ω1 comes from Gaia, because the eclipsing pair's light centre wobbles at P1 (265 published inner photocentre orbits on 213 TEBC EBs, 86–100% within 12° of edge-on). Three routes, one value per EB (first that applies): gaia_pair (Gaia's own inner astrometric orbit at P1 plus the outer one), multiple (gaiadr4.nss_multiple_orbits when its layout is one row per orbit; otherwise its columns are listed in the report), epoch_fit (epoch astrometry: five parameters + the edge-on inner wobble α1 sin 2πφ at TESS's phase, two linear parameters giving Ω1, + the outer orbit at Gaia's P2, e, periastron with free Thiele–Innes; kept for α1/σ ≥ `--min-snr` (4) and a free-phase fit agreeing with TESS's phase). i_m folded to [0°, 90°] (prograde and retrograde not told apart); errors by Monte Carlo with Gaia's inclination and node errors from the orbit cache, i1 between 80° and 90° either sense for epoch fits. Ellipsoidal inner pairs left out of epoch fits. Check: epoch-fit Ω1 against Gaia's published inner node. Implied \|B−β\| = α1/(a1·parallax) as a sanity check. | atlas/<name>/triples/triples.csv, catalog, refit_graded.csv, data/<name>/dr4_nss_two_body_orbit.ecsv (errors), data/<name>/mirror/epoch_astrometry.parquet and nss_multiple_orbits.parquet (optional) → atlas/<name>/mutual_inclinations/ (mutual.csv, mutual_report.md, figures/: mutual_inclination_cdf, mutual_inclination_vs_ratio, omega1_check; png + pdf) | No |

Helper scripts (run as needed):

| Script | Purpose |
| --- | --- |
| scripts/gaia_mirror.py | Use a local DR4 copy (the Flatiron mirror) instead of the archive. `targets --name <cat>` writes data/<name>/mirror_targets.csv (DR3 and known DR4 IDs) for mirror_extract.py; `import --name <cat> --extract <folder>` turns the downloaded extract into the same files the archive route makes: cache/dr4_epoch_photometry/, cache/dr4_epoch_rvs/ (with the no-data lists), data/<name>/dr4_<orbit table>.ecsv for 11, data/<name>/dr4_xmatch.ecsv (or dr4_xmatch_mirror.ecsv next to an existing one, to compare), and data/<name>/mirror/ with every extracted table (RVS epoch spectra, epoch astrometry, flags, ...). Cached sources are kept unless `--overwrite`. Needs pyarrow (`pip install -e ".[mirror]"`). |
| scripts/mirror_extract.py | Runs **on the mirror** (stand-alone: numpy + pyarrow, no ebatlas install). Reads only the region cells holding our sources (source_id → level-8 HEALPix → cell, from metadata/healpix_distribution) and, inside each parquet file, only the row groups whose source_id range holds one; DR3-only targets get their DR4 ID through Dr3Neighbourhood. Default tables: all_source_flags, gaia_source, vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, nss_multiple_orbits, nss_masses, rvs_two_body_orbit, epoch_photometry, rvs_epoch_single/double, ap_rvs; `--heavy` adds RVS epoch spectra, epoch astrometry and ap_rvs_epoch; `--nss-control N` writes nss_control.parquet, N random astrometric orbits of other stars (a few columns from every NssTwoBodyOrbit file) for step 13's alignment control. `--sample N` to time a run; resumable; writes <out>/<table>.parquet, dr4_ids.txt and manifest.json. |
| scripts/migrate_layout.py | One-off (Dec 9, 2026): moves files from the old TEBC-centred names (data/TEBC.csv, data/tebc_*, data/<name>_*, data/dr4_<table>.ecsv, dr4_targets*.csv, atlas_dr4/, atlas_<name>_dr4/, verify_dr3*/, runs/refit_*, vetting/labels_*) to the per-catalog layout. Dry run by default; `--apply` moves (never copies, deletes or overwrites; existing destinations are reported and skipped) and logs to migrate_layout.log. Old run folders it does not know are listed, not moved. |
| scripts/check_data.py | Lists the gitignored data files that `git clone` does not bring (essential / useful / private / other), writes a checksum manifest, and checks a copy against it. Use it when moving computers (RUNBOOK Part 4). `--name` picks which catalog's files count as essential; other catalogs' data/<name>/ folders are listed as useful. |
| scripts/check_tess_cache.py | Is every catalog target in the TESS cache (`--name`, default TEBC)? Run before and after copying the cache to the cluster. |
| scripts/diagnose_errors.py | Where the Gaia-vs-TESS misfit comes from (in vs out of eclipse, by magnitude). `--noise-curve` builds data/dr3_noise_curve.ecsv from DR3 constant stars the first time. |
| scripts/audit_tess_coverage.py | Which sectors each star fell on (tess-point) vs what MAST has vs what the refit used. `--name` for a catalog other than TEBC. |
| scripts/inspect_datalink.py | Downloads a few DataLink products and prints their real layout (columns, types, units). Saves the zips to data/datalink_samples/; retries dropped connections (`--retries`). `--zip <files>` describes downloaded zips offline, including the FIELDs declared in a VOTable astropy refuses to parse. |
| scripts/export_examples.py | Picks example pages from an atlas run (caught, both eclipses, missed, not in Gaia's EB table, Gaia outliers), copies them to docs/dr4_examples/ with a README of counts and acknowledgements, and prints the headline counts. Public DR4 only. TEBC only (its README text is about TEBC). |
| scripts/export_dr4_targets.py | One-off: writes data/<name>/dr4_targets.csv, the catalog's DR4 source IDs with RA/Dec (DR3 J2016.0, else TIC J2000), tier and whether already cached, for fetching epoch photometry from a local Gaia copy. `--all` includes cached sources; `--name` picks the catalog. |
| scripts/dr4_census.py | What DR4 has for the catalog's sources (`--name`, default TEBC): adds missing table memberships to the cached DR3→DR4 match (e.g. rvs_two_body_orbit, nss_multiple_orbits; keeps a .bak), then counts every all_source_flags has_* flag (epoch RVs, epoch astrometry, ...) and membership, overall and by tier. |
| scripts/prefetch_dr4.py | Fills cache/dr4_epoch_photometry/ before 02, best targets first (clean core from 08, then other A/B, then the rest), split into shards for 2–3 terminals: `--shard i --nshards 3`, `--tiers core`, `--dry-run` for counts, `--name tess_mms` for the M&Ms (same cache). The archive is latency-bound (minutes per 10 sources in Dec 2026), so shards scale almost linearly. Ctrl-C safe; rerun fetches only what is missing. |

## Cluster files (slurm/)

| File | Purpose |
| --- | --- |
| slurm/_env.sh | Sourced by every job (file names come from `python -m ebatlas.paths`): `module load miniconda3; source activate ebatlas`, `cd` to the submit directory, one BLAS thread per process, `TESS_CACHE` (default cache/tess), `CATALOG` (default tebc). |
| slurm/submit_all.sh | `bash slurm/submit_all.sh`: checks the catalog and the cache are present, submits the refit array and a merge job that runs after it. `CATALOG=tess_mms bash slurm/submit_all.sh` refits the M&Ms (the name is passed to every job with `--export`). |
| slurm/refit_array.sbatch | 50-shard offline refit (4 cores, 8 GB, 2 h each; at most 25 running). O−C figures in runs/<name>/refit_oc/. |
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
| catalogs.py | Loads EB catalogs into the catalog table; `read_tebc` handles TEBC's quirks, `read_tess_mms` the M&M catalog's (Oddo et al. 2026: point it at the folder with Tables 1–3, found by their titles; widths converted from days to phase; widths pinned at 0.6000 d dropped; no published period/epoch errors, so half the last digit is used; neighbouring TICs sharing one signal flagged `shared_signal`; flags in `mms_flags`; Gaia DR3 ID kept as `dr3_source_id`). `apply_refit` swaps in refit ephemerides (status ok and grade A/B only; catalog values elsewhere). | `load_catalog(path, "tebc")`, `load_catalog("data/tess_mms/catalog", "tess_mms")`, `row_to_ephemeris(row)`, `apply_refit(cat, refit)` |
| paths.py | The layout: every default file per catalog name (`catalog_paths(name)` fields: catalog, dr3_xmatch, dr4_xmatch, refit*, refit_graded, dr3_properties, orbit_cache_dir, dr4_targets, atlas_dir, runs_dir, diagnostics, refit_oc_dir, verify_dr3_dir, dr4_prelim_dir, vetting_queue_dir, vetting_dir), the catalog registry (`CATALOGS`: input, title, has a morphology coefficient), shared caches (`SHARED`), `--name` for scripts and `python -m ebatlas.paths <name> [field]` for shell scripts. | `catalog_paths(name)`, `add_name_argument(parser)`, `fill_defaults(args, attr="field", ...)` |
| crossmatch.py | ADQL goes through `_adql` (retries on 429/5xx; `output_format=` 'votable', 'ecsv' or 'csv'). Stage 1 catalog → DR3 (the catalog's own DR3 ID, else published table, else TIC → DR2 → DR3 queries, else position) with DR3 context. Stage 2 DR3 → DR4 through `gaiadr4.dr3_neighbourhood` plus flags and memberships (vari_eclipsing_binary, nss_two_body_orbit, nss_acceleration_astro, rvs_two_body_orbit, nss_multiple_orbits); `assemble_dr4_xmatch` builds the stage-2 table from its pieces (archive queries or the local copy); `add_dr4_memberships` adds missing ones to a cached match; `dr3_properties` fetches G, BP−RP, parallax and GSP-Phot Teff/distance. ADQL calls retry on 429. | `prepare_dr3_crossmatch(cat)`, `dr3_to_dr4(ids)`, `add_dr4_memberships(xm4)`, `dr3_properties(ids)`, `dr4_day_one_summary(xm)`, `gaia_neighbours(ra, dec)` |
| dr4_subset.py | DR4 cross-match for the whole catalog (cached) and the subset choice for 06 (grade, detached width 0.003–0.2, new-in-DR4 first); fetch order and shards for prefetch_dr4; `dr4_ids_by_eb` maps each EB to its DR4 source through the catalog's own DR3 ID or the stage-1 file, with no triage (11 `--no-triage`, 17). | `dr4_crossmatch_all(...)`, `select_subset(...)`, `prefetch_order(xm3, xm4, graded, diagnostics)`, `shard(order, i, n)`, `dr4_ids_by_eb(cat, xm4, xm3)` |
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
| refit_catalog.py | Runs the refit over a catalog: parallel processes, resumable, sharded, per-target error capture; also the download-only pass and the shard merge (`download_catalog(..., fetch=)` takes a stand-in fetcher, which tests use: spawned workers do not see monkeypatches). | `refit_catalog(...)`, `download_catalog(...)`, `merge_parts(...)` |
| refit_summary.py | Summary numbers and figure for a merged refit. | `summarize_refit(path)` |
| refit_grade.py | Robust re-fit from the sector timings (Theil–Sen start, 4σ clipping with a 1%-of-orbit floor, none below 4 timings) and grades: A rms O−C ≤ 0.005 of the orbit, B ≤ 0.02, C timings disagree, – fewer than 2 timings. | `grade_refit(summary, timings)`, `robust_ephemeris(E, T, err)` |
| refit_diagnostics.py | Diagnostics for 08: recomputes the robust fit 07 grades on and adds χ²ν, jitter ratio, rms and DR4 phase σ over the eclipse width, quadratic ΔBIC, sector success, dof-corrected regrade and flags (`FLAGS`, thresholds in `TH`). | `diagnose(graded, timings, sectors)`, `report(t)`, `figures(t, out)`, `clean_core(t)`, `disagreements(t)` |
| coverage.py | Which sectors a star fell on vs what MAST has vs what was used. | `audit_target(...)`, `coverage_figure(...)` |

**Verification, plots and the atlas**

| File | What it does | Main calls |
| --- | --- | --- |
| verify.py | Folds Gaia epochs on TESS ephemerides and checks the eclipses land where TESS says: period agreement, phase-offset scan against the TESS template (returns unconstrained instead of failing when no shift gives a positive eclipse scale), χ² split in/out of eclipse. Works for DR3 and DR4 (`release=`, `id_col=`). | `verify_dr3(cat, xmatch, out_dir, ...)`, `phase_offset_scan(...)` |
| plotting.py | `summarize` gives per-target statistics; `atlas_page` draws the page (full fold, primary and secondary zooms, G vs time). Y-limits come from the phase-binned TESS curve (or G), never one wild point or a bad TESS sector; off-scale points are edge triangles; the title shows the ephemeris phase uncertainty at Gaia epochs and warns above 0.05. | `summarize(ephem, epochs)`, `atlas_page(ephem, tab, tess=...)` |
| atlas.py | `build_pages` does the per-target work (one page at a time, progress every 100 EBs; each TESS light curve is released after its TIC's last EB, so memory stays flat); `build_atlas_dr3`/`build_atlas_dr4` are the full flows; `main` is the `ebatlas-build` command (`--catalog`/`--name` picks the catalog; the catalog path, `--xmatch` and `--out` (atlas/<name>, or runs/<name>/atlas_dr3 for DR3) default to its files; `--refit` takes the graded file; DR4: `--dr4-xmatch` reuses the cached DR3→DR4 match, `--cached-only` pages only what is cached, reading each epoch file when its page is drawn (`CachedEpochs`), and skips unreadable files). | `ebatlas-build ...` |
| triage.py | Gaia-vs-TESS comparison per EB (catalog-neutral: `system_properties(cat, catalog_raw=...)`) (depth ratio, expected S/N, full-phase offset, Gaia scatter), classes (`CLASSES`, rules in `classify`, thresholds in `TH`; accepts booleans read back from CSV) and flags (`FLAGS`; Gaia scatter judged against EBs of similar morphology by `relative_scatter`), system properties, population figures and report for 09. | `compare_gaia_tess(eph, tab, template)` (G and RP depth ratios), `odd_even(eph, t, f)`, `classify(rec)`, `run_triage(tasks, workers, on_result, stall_timeout)`, `save_measurements` / `load_measurements` (checkpoint), `system_properties(cat, dr3_props, xm3)` |
| vetting.py | Vetting scheme for 10: label vocabulary (`LABELS`), the labels that confirm each class (`EXPECTED`, sets), blind queue with controls, the local labelling page, merging labels files and the class-vs-label table with agreement and 'problem found' rates. | `make_queue(triage)`, `vetting_page(queue, atlas_dir, out)`, `read_labels(paths)`, `vetting_summary(triage, labels)` |
| pool.py | Runs a function over many tasks in worker processes for 09: a fresh pool per batch (Python 3.12's `max_tasks_per_child` deadlocks), spawn on every platform, one math-library thread per worker, a stall guard (tasks with no result in time are reported, the rest requeued), and tasks from a pool whose worker died re-run alone so only the culprit is reported. | `run_pool(fn, tasks, workers, batch, stall_timeout, on_result, on_failure)` |
| orbits.py | Gaia orbit solutions against TESS for 11 (column names read through `ORBIT_COLUMNS`, DR3 names first; add DR4's if the report says one is missing; `host_status` and `period_relation` label each solution; `rv_targets` picks period matches not on off-target EBs; for combined eclipsing+spectroscopic SB2 solutions K2 = K1 / mass_ratio and true masses use their inclination; reports cap each EB list at 60 rows; orbits.csv also carries period_error, t_periastron, node_deg, a0, parallax and flags for step 13), mass formulas, and an RV fitter with the period and primary-eclipse time fixed from TESS: γ and the semi-amplitudes are solved exactly for each (e, ω), which are searched on a refined grid or fixed (e=0 for circular); errors scale up when χ²ν > 1. Numpy only. Convention: phase 0 is the primary eclipse, RV1 = γ − K1 sin 2πφ for a circular orbit. Epoch RVs are read by dr4_rvs.py. | `fit_epochs(t, rv1, err1, ok1, P, t0, rv2, err2, ok2, exclude, min_sep, e_max, ecosw_prior, esinw_prior)` (robust wrapper for 12: eclipse and blend masks, swaps, clipping, error rescaling, e choice with TESS priors, labels), `eclipse_priors(phase2, w1, w2)`, `in_eclipse(t, P, t0, w1, phase2, w2)`, `phase_shift_scan(...)`, `rv_page`, `rv_summary_figure`, `fetch_orbit_solutions(ids, table)` → (table or None, format or error), `compare_solutions(sol, ebs, table)`, `fit_rv(t1, rv1, err1, P, t0, t2, rv2, err2, e=None)`, `msini3(P, K1, K2, e)`, `mass_function(P, K1, e)`, `ecosw_from_secondary(phase)` |
| gaia_mirror.py | Local DR4 copy → pipeline files (see scripts/gaia_mirror.py): parquet reader that keeps list columns and nulls, per-source caches for epoch photometry and RVs, orbit caches, the DR3→DR4 cross-match rebuilt from Dr3Neighbourhood + all_source_flags + the membership tables. | `import_extract(folder, paths)`, `make_targets(paths)`, `read_parquet(f)`, `build_dr4_xmatch(folder, dr3_ids)` |
| triples.py | Step 13's physics and tests: light-time curve shape, both amplitudes Gaia's orbit predicts (photocentre and K), the largest any third body allows, the dynamical timing term, a weighted fit of TESS eclipse times with a free-phase scan, third-body mass from the EB's orbit, Mardling–Aarseth stability, scanning-law aliases, the classifier (`CLASSES`), whose RVs (`rv_star`: EB, third star with outer mass ratio, dynamical masses and β_G, neither, undetermined), one orbit per EB for alignment, the Thiele–Innes noise null, KS tests (numpy only), alignment statistics, the aligned-fraction mixture fit, minimum mutual inclination. | `ltte_shape`, `predicted_ltte_amplitudes(row)`, `predicted_ltte_amplitude(row)`, `max_ltte_amplitude(P, M_eb)`, `dynamical_etv_amplitude(...)`, `fit_ltte(E, T, T_err, P_out, tp, e, w)`, `tertiary_mass`, `stability_margin`, `classify(row, ltte)`, `rv_star(row, ltte)`, `one_orbit_per_eb(...)`, `ti_noise_null(significance)`, `alignment_stats(inc, control, significance)`, `aligned_fraction(abs_cos, null)`, `min_mutual_inclination` |
| tertiary_vetting.py | Steps 16 and 18, numpy only: per-eclipse template timings, ETV tests (P2 and P2/2 sinusoids, empirical p from random periods, error scaling by the better model so a signal cannot hide itself, light time at Gaia's phase, primary vs secondary, upper limit vs predicted pull), depth per sector, residual light curve at P2, epoch-RV inner/outer/joint fits with the alias test, epoch-astrometry orbit and variability-induced-mover tests, and the verdict (`VERDICTS`). | `eclipse_timings(eph, t, f, sector, exptime)`, `etv_tests(E, T, err, kind, P1, P2, gaia, dyn_pred_s)`, `depth_by_sector`, `residual_signal`, `rv_tests(t, rv, err, P1, t0, P2, tp, e, w)`, `astrometry_tests(obs, P2, tp_years, e, flux_by_transit, P1, t0_btjd)`, `verdict(type, etv, rv, ast, resid)`, `sine_dchi2`, `empirical_p`; for step 18 and contact binaries: `mean_pairs`, `inner_columns(obs, P1, t0)` (edge-on wobble), `joint_astrometric_fit(obs, P1, t0, P2, tp_years, e2)`, `campbell(A, B, F, G)`, `mutual_inclination(i1, Ω1, i2, Ω2)`, `mutual_inclination_mc(...)`, `btjd_of_obs` |
| mass_check.py | Step 17's physics and statistics, numpy only: K predicted from masses, the relative orbit a, the largest cos i that still eclipses ((R1+R2)/a, else π × width), Monte Carlo masses from a double-lined orbit (K2 from q for combined solutions; Gaia, user or eclipse-prior inclination), the per-EB table (catalog masses or a `--masses` file, errors, flags, triage class), the label-free comparison per Gaia solution, which solutions are usable, ratio statistics (median with bootstrap error, robust scatter, χ²ν with Gaia's errors and with both, unexplained scatter), and gaiadr4.nss_masses rows. Error and epoch-count columns are read through `EXTRA_COLUMNS`, nss_masses through `NSS_MASS_COLUMNS` (DR3 names first; the report lists what DR4 calls them). | `predicted_k(P, m1, m2, e, sin_i)`, `semi_major_axis(P, M)`, `cos_i_max(P, M, r1, r2, width)`, `mc_masses(...)`, `eb_table(cat, dr4_ids, masses, mass_err, inclinations, triage)`, `compare(solutions, ebs, table)`, `usable(t)`, `ratio_stats(ratio, lnerr_gaia, lnerr_total)`, `nss_masses_table(t)` |
| morphology.py | Light-curve morphology from TEBC's `morph_coeff` (Matijevič et al. 2012 parameter; classes detached < 0.5, semi-detached 0.5–0.7, overcontact 0.7–0.8, ellipsoidal > 0.8, edges in `MORPH_EDGES`), else from the primary eclipse width (> 0.25 overcontact-like, < 0.12 detached-like), and which analyses each class may enter (`USE`): circularization detached only; e cos ω without overcontact and ellipsoidal; masses without overcontact and ellipsoidal; alignment and mutual inclinations without ellipsoidal (need not be edge-on); contact timings as primary–secondary means (starspots); semi-detached timings with a quadratic term (mass transfer). | `morph_class(coeff, primary_width)`, `classify_table(t)`, `lookup(catalog)`, `attach(t, lut)`, `allowed(classes, analysis)` |
| dr4_rvs.py | DR4 epoch radial velocities: SINGLE and DOUBLE DataLink layouts (confirmed Dec 9, 2026) → one standard table per source (rv1/rv2 with errors and validity, times, barycentric time correction, reordered/assumed-SB2 flags, Gaia's RVS template temperature per star from DOUBLE files), per-source cache with an empty list per kind, BTJD with or without obs_time_bary_corr. | `standardize(tab, kind)`, `fetch_epoch_rvs(ids, kind, cache_dir)`, `btjd(tab, add_bary)` |
| figstyle.py | One look for every paper figure: single-column size, STIX fonts, ticks inside on all sides with minor ticks, no titles, frameless legends, black / one accent / grey; `save` writes png and pdf. Steps 13–18 use it. | `new_figure(w, h)`, `save(fig, stem)`, `binomial_err(k, n)`, colours `INK`, `ACCENT`, `ACCENT2`, `MUTED`, `LIGHT` |
| synthetic.py | Simulated EB light curves, Gaia-like sampling and DR4-format files, for tests and rehearsals. | `eb_model(...)`, `make_dr4_epoch_photometry(...)` |

**DR4 epoch astrometry (the tertiary-companion extension)**

| File | What it does | Main calls |
| --- | --- | --- |
| dr4_astrometry.py | Reads EPOCH_ASTROMETRY files, builds barycentric times, flattens to along-scan CCD measurements, fits a single-star model, a circular-orbit periodogram and an eccentric orbit grid. Use `include_excess_noise=False` when hunting binarity. | `read_epoch_astrometry`, `al_observations`, `fit_five_parameter_al`, `orbit_grid_fit` |

## Examples and tests

| File | Purpose | Network? |
| --- | --- | --- |
| examples/synthetic_demo.py | Quickest install check; makes docs/synthetic_demo.png. | No |
| examples/ephemeris_precision.py | Phase precision of a catalog's ephemerides at DR4 epochs (`--name`); makes docs/phase_precision_<name>.png. | No |
| examples/release_day_rehearsal.py | DR4 dress rehearsal on synthetic data-model files; writes docs/release_rehearsal/. | No |
| examples/dr4_astrometry_sample.py | Diagnostics on a DR4 epoch-astrometry file; writes to private_figures/. | No |

`pytest -q` runs everything offline (200 pass, 1 skipped without the private sample; test_gaia_mirror.py needs pyarrow and is skipped without it; checked Dec 10, 2026 on Python 3.13, earlier versions also on 3.12; Dec 11: test_mass_check.py's 9 added, and test_tertiary_vetting.py's 5 for morphology, contact timings, the Thiele–Innes conversion, step 18 and the singular-matrix regression, checked on Python 3.13):

| Test file | Covers |
| --- | --- |
| test_ephemeris.py | Time conversion, phase wrapping, phase-uncertainty growth, eclipse masks |
| test_catalogs.py, test_tebc_and_eclipses.py | Catalog mapping, TEBC quirks (fixture in tests/data/), eclipse measurement |
| test_tess_mms.py | M&M reader on the published tables cut to eight systems (tests/data/tess_mms/): days → phase widths, capped widths, coarse epoch, duplicated TIC, shared signals, repeated sectors, missing values, tables found by title, Table 3 optional; stage 1 uses catalog DR3 IDs without TIC queries; the per-catalog layout (every field the same for every catalog); `ebatlas-build --name`; every pipeline script takes `--name`; 11's orbit cache kept per catalog |
| test_gaia_epochs.py, test_datalink.py | DR3 conversion; DataLink fallbacks, retries and parsing |
| test_dr4_photometry.py, test_dr4_release.py | DR4 reader and flags; DR3→DR4 match, day-one summary, subset run, 429 retries, dropped connections, prefetch tiers and shards, parallel fetchers' empty lists, cached-only atlas without network, light curves released during the page build |
| test_outliers_and_periods.py | Gaia flags, file-name source IDs, plot limits, double-period refold, shared normalisation |
| test_ephemeris_fit.py, test_refit_hardening.py | Refit recovers periods, sector QC, wide retry, diluted sectors, jitter (incl. the mixed-error global maximum), outlier sectors |
| test_refit_catalog.py | Resume, shards, offline retry, merge, cache safety under parallel downloads; downloads survive lightkurve's stdout swapping (fake fetcher passed to the workers, so no network under macOS spawn) |
| test_refit_grade.py | Grades, robust clipping, `apply_refit` grade filter, plot limits with one wild point, refit diagnostics flags |
| test_verify.py, test_diagnostics.py | Phase-offset recovery, verification offline, error diagnostics, coverage audit |
| test_triage.py | Depth ratio (agreeing, flat, diluted), full-phase offset, class rules, vetting queue/page/labels/summary, adding memberships to a cached match, offset scan with no positive fit, triage in spawned worker processes, main guards in scripts that start processes, measurement checkpoint round trip, Teff from the TEBC-format catalog, tentative off-target and morphology-relative scatter, odd/even depths, RP depth ratio, half-orbit and drift rules, page limits with a bad TESS sector |
| test_orbits.py | Mass formulas, RV sign convention (circular and eccentric), secondary-eclipse phase vs e cos ω, RV fits recovering an eccentric double-lined orbit and a circular single-lined one, error scaling, tolerant column names, period aliases and trusted hosts in the solution comparison; ECSV fallback when the VOTable is unparseable, a failed query is not an empty result, host status and period relation, RV targets keep hosts the photometry can't judge, DataLink tuple results, inspect_datalink `--zip` offline |
| test_dr4_rvs.py | Epoch-RV reader for both layouts and both kinds, invalid points, barycentric time correction, cached fetch with the empty list, double-lined fit with swapped transits, outliers and exchanged labels, eccentricity only when needed, single-lined phase-reversal flag, the bary test picking the right convention, script 12 offline end to end; blended points near conjunction do not make an eccentric orbit, eclipse mask and TESS priors, a real eccentricity survives the priors, eclipse points left out by script 12, the RV phase-shift diagnostic |
| test_layout.py | `python -m ebatlas.paths`; migrate_layout on an old-style tree: dry run changes nothing, --apply moves every known file and folder (contents untouched, unknown run folders left), never overwrites |
| test_gaia_mirror.py | mirror_extract on a fake mirror with the Flatiron layout: cells from source IDs, only our rows and row groups read, DR3-only targets matched through the neighbourhood table, missing tables skipped, reruns resumable; the import writes the standard photometry and RV caches, no-data lists, the orbit cache and the cross-match (probable match preferred, unknown memberships masked), and never replaces an existing cross-match |
| test_triples.py | Light-time shape; the fit recovers an injected amplitude and finds a shifted zero point; predicted amplitudes (astrometric, spectroscopic); whose RVs: a third star's RVs give back both outer masses and its light share, the EB's give ratio 1, too small fits neither; amplitude limits; tertiary mass round trip; stability; aliases; every classifier branch (incl. a third star's smaller amplitude still confirming and an impossible amplitude made suspect); alignment KS against isotropy, the noise null and a control, the mixture fit; one orbit per EB; SB2 label swaps; scripts 13, 14 and 15 end to end (confirmed, third-star RVs, contradicted, unstable, inner and other-star cases; every figure file written; FGK selection and precision in the masses report) |
| test_tertiary_vetting.py | Per-eclipse timings recover an injected 120 s ETV at P2 (primary and secondary together) and give a few-second limit without one; RV alias found when the inner orbit sampled at Gaia's epochs makes the P2 peak, and a real outer orbit kept; an astrometric orbit at P2 found, none without one, and a blend recognised; every verdict branch; script 16 end to end (supported; excluded by flat eclipse times); morphology classes from the coefficient and from widths, and which analyses they enter; contact-binary spot shifts (opposite in primary and secondary) average out while a common signal survives; Thiele–Innes ↔ Campbell round trip and the folded mutual inclination; script 18 end to end on a synthetic epoch-astrometry parquet (edge-on wobble Ω1 and the mutual inclination recovered; a Gaia-published inner orbit used directly); regression (Dec 11): primaries only and a light-time curve that is a straight line over the TESS span no longer stop step 16 with a singular matrix |
| test_mass_check.py | K from masses round trip, the relative orbit (1 au), the eclipse limit from radii, width or default, Monte Carlo masses (exact without errors, K2 from q the same, the eclipse prior never below M sin³i), ratio statistics spotting errors that are too small, EB → DR4 ID through catalog DR3 IDs then the stage-1 file; script 17 end to end on the M&M fixture (exact eclipsing SB2 with K2 from q; blended SB2 with swapped labels: masses 0.85³ low, q right; single-lined K; shared TESS signal and a 3× period not usable; RVS-table solution; nss_masses and step-12 fits; every figure) and stopping without the cross-match; `--name` in its help; step 11 `--no-triage` (hosts unknown, period matches kept for 12) and stopping without a triage |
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
| atlas/<name>/ | In git: summary.csv (one row per EB), every <step>/<step>_report.md (triage, orbits, rv, triples, inner_orbits, masses, tertiary_vetting, mass_check, mutual_inclinations) and the summary figures one folder down or in <step>/figures/ (png and pdf). Not in git: the per-EB pages, the per-EB tables (triage, orbits, triples, inner_orbits, masses, tertiary_vetting, mass_check, mutual_inclinations CSVs), rv/pages/, triples/pages/, tertiary_vetting/pages/ and timings/. The old atlas pages (removed Dec 8, 2026) remain in git history (~1 GB). |
| docs/dr4_examples/ | Example atlas pages from public DR4 with a README of counts (scripts/export_examples.py) |
| vetting/<name>/ | labels_<vetter>.csv from 10_vetting.py (IDs and labels only; commit them) and vetting_report.md |
| data/README.txt | The data layout, for a fresh clone (the only file under data/ in git) |
| CONTRIBUTING.md, CONTRIBUTORS.md | How to join in, pre-release data rules, contributor list |
| pyproject.toml extras | `online` (archive, MAST), `dev` (pytest), `mirror` (pyarrow, for the local DR4 copy) |
| environment.yml | Conda environment `ebatlas` (Python 3.12, astroquery ≥ 0.4.11, lightkurve, PyGaia, tess-point, the repo itself in editable mode) |
| pyproject.toml | Package definition and the `ebatlas-build` command |
| .gitignore | Nothing large or per-source: all of data/ (but data/README.txt), cache/, runs/, slurm_logs/, any *_oc/ or verify_dr3*/ folder left from the old layout, *.bak, .DS_Store, and in atlas/<name>/ everything except summary.csv, the step reports and the summary figures (including <step>/figures/). Downloaded mirror extracts (extract_*/ and their .tgz) are ignored too. The atlas rules are written for atlas/<name>/; an older copy with atlas_*/ patterns (the pre-Dec 9 layout) lets every page through. |

## Data files (gitignored)

None of these are in git, so a fresh clone has none of them. `python scripts/check_data.py`
lists what is present; RUNBOOK Part 4 shows how to carry them to another computer.

| Path | Made by | Used by | If lost |
| --- | --- | --- | --- |
| data/tebc/catalog.csv | Download (Prša et al. 2022) | everything (TEBC) | Re-download |
| data/tess_mms/catalog/ | Download: the M&M paper's machine-readable Tables 1–3 (Oddo et al. 2026, ApJ 996, 82; Table 1 from the erratum), any file names | everything with `--name tess_mms` | Re-download |
| data/<name>/dr3_xmatch.ecsv | 01 | 03, 06, 02 | ~4,600 archive queries for TEBC (M&Ms: one context query) |
| data/<name>/dr4_xmatch.ecsv | 06 (step 1), or prefetch_dr4 if missing | 06, prefetch_dr4, 11, 17, inspect_datalink | Rerun 06 `--refresh-xmatch` (archive may 429) |
| data/<name>/refit.csv, refit_timings.csv, refit_sectors.csv | 05 (cluster) | 07, 08, 03, apply_refit | Full cluster refit |
| data/<name>/refit_graded.csv | 07 | 08, 06, 02, 09, 11, 12 | Seconds |
| data/<name>/dr3_properties.ecsv | 09 (first run) | 09 | One archive query |
| data/<name>/dr4_nss_two_body_orbit.ecsv, dr4_rvs_two_body_orbit.ecsv | 11 or 17 (first run), or the mirror import | 11, 17, 18 (inclination and node errors) | Two archive queries |
| data/<name>/dr4_nss_masses.ecsv | 17 (first run, when data/<name>/mirror/ has no nss_masses.parquet) | 17 | One archive query |
| data/<name>/mirror_targets.csv, data/<name>/mirror/ | gaia_mirror.py targets / import (the import copies every extracted table here, so the downloaded extract folder and its archive can be deleted once data/<name>/mirror/import_report.json exists) | mirror_extract.py; 12 `--cached-only` (epoch RVs), 13 (ref_epoch), 16 and 18 (epoch astrometry), 18 (nss_multiple_orbits), later steps (RVS epoch spectra) | Rerun the extraction on the mirror |
| data/<name>/dr4_targets.csv | export_dr4_targets | someone with a local Gaia copy | Seconds |
| data/dr3_noise_curve.ecsv | diagnose_errors `--noise-curve` | 03, 06, 09 | One archive query set |
| atlas/<name>/triage/triage_measurements.ecsv | 09 | 09 (resume, reclassify) | The slow part of 09 (an hour or more for the full atlas) |
| cache/tess/ | 04 `--download-only` | 04, 03, 06, 02 | Days of MAST downloads (3–6 GB) |
| cache/dr3_epoch_photometry/, cache/dr4_epoch_photometry/ | 03, 06, prefetch_dr4 | 03, 06, 02 | Slow DataLink fetches |
| cache/dr4_epoch_rvs/ (<id>_single.ecsv, <id>_double.ecsv, _empty_*.txt) | 12 | 12 | DataLink fetches (about 1,300 sources) |
| runs/<name>/ (refit_oc/, refit_diagnostics/, verify_dr3/, dr4_prelim/, vetting/) | 04, 08, 03, 06, 10 | looking by eye, choosing subsets | Rerun the script (refit_oc: the cluster refit) |
| atlas/<name>/ pages, rv/pages/, triage tables | 02, 09, 12 | looking by eye | Rerun the script |
| tests/private/, private_figures/ | You (pre-release sample) | test_dr4_astrometry, astrometry example | Not replaceable |

**Pre-release data rule:** files go only in tests/private/ and figures from them only in
private_figures/. Never commit or post either.

## Working in a notebook

```python
from ebatlas.catalogs import load_catalog, apply_refit, row_to_ephemeris
from ebatlas.dr4_photometry import read_epoch_photometry
from ebatlas.tess import load_compact
from ebatlas.plotting import summarize, atlas_page

from ebatlas.paths import catalog_paths
p = catalog_paths("tebc")                                  # or "tess_mms"
cat = apply_refit(load_catalog(p.catalog, p.name), p.refit_graded)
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
