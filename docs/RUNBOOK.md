# ebatlas: Runbook

A full run of the pipeline, start to finish, for either catalog. Every command runs from the repo root.
What each file does is in [Repo_Guide.md](Repo_Guide.md); what changed when is in [RELAY_LOG.md](RELAY_LOG.md).

Two catalogs share one layout (`--name`, default `tebc`):

| | TEBC (`--name tebc`) | TESS M&Ms (`--name tess_mms`) |
| --- | --- | --- |
| Input | `data/tebc/catalog.csv` (Prša et al. 2022) | `data/tess_mms/catalog/` (Oddo et al. 2026, Tables 1–3) |
| Gaia DR3 IDs | from TIC (step 01 queries, or the Hardegree-Ullman table) | published in Table 1 |
| Ephemerides | refit from every TESS sector (steps 04–08) | catalog ephemerides for now: add `--refit none` where a step takes it (the Dec 11 M&M refit periods are suspect) |
| Masses | from RVs (steps 12, 15) or a Teff guess | the catalog's SED masses (Table 3) |
| Morphology | TEBC's `morph_coeff` | from eclipse widths |

Contents: Part 0 setup · Part 1 inputs · Part 2 TESS ephemerides · Part 3 Gaia DR4 data (two routes) ·
Part 4 atlas, triage and vetting · Part 5 orbits, RVs and masses · Part 6 third bodies · Part 7 the M&M
catalog, step by step · Part 8 what to check · Part 9 moving to another computer · Part 10 re-running after
a code change · Part 11 after the Dec 14 step-20 fixes, in order · Part 12 after the Dec 15 step-20 changes, in order
· Part 13 after the second Dec 15 round, in order · the whole run at a glance.

---

## Part 0. Setup

```bash
conda env create -f environment.yml          # Python 3.12, the repo in editable mode, astroquery, lightkurve, ...
conda activate ebatlas
pip install -e ".[mirror]"                   # pyarrow: the local DR4 copy (Part 3, route B), steps 16-20
pip install -e ".[gaiamock]"                 # optional: the DR4 epoch-error scale k(G, BP-RP) for epoch astrometry
pytest -q                                    # offline; 218 pass, 1 skipped (the private pre-release sample)
```

Without gaiamock the per-transit astrometric errors keep k = 1 and every fit rescales its own errors (steps
16, 18 and 20 say which in their reports). gaiamock's binary wheels include GSL and are GPL-3.0; its Python
source is MIT. `python -m ebatlas.paths <name>` prints every default file of a catalog.

## Part 1. Inputs

- TEBC: download the catalog to `data/tebc/catalog.csv`.
- M&Ms: put the machine-readable Tables 1–3 (Table 1 from the erratum) in `data/tess_mms/catalog/`, any file
  names; the reader finds them by their titles.
- Optional for TEBC: the Hardegree-Ullman et al. (2026) TIC/Gaia DR3 table (`--tic-dr3` in step 01).

## Part 2. TESS ephemerides (TEBC; skip for the M&Ms for now)

```bash
python scripts/01_prepare_dr3_xmatch.py                  # catalog -> data/tebc/dr3_xmatch.ecsv (network; ~4,600 queries)
#   or: python scripts/01_prepare_dr3_xmatch.py data/tebc/catalog.csv data/tebc/dr3_xmatch.ecsv --tic-dr3 <table>
python scripts/04_refit.py --download-only               # desktop: fill cache/tess/ from MAST (days; 3-6 GB)
python scripts/check_tess_cache.py                       # every target cached?
```

Refit on the cluster (copy `cache/tess/` and `data/tebc/` there first, Part 9), from the repo root:

```bash
python scripts/04_refit.py --offline --sample 100       # a trial on 100 EBs first (timing, disk)
bash slurm/submit_all.sh                                 # 50 offline shards + a merge job (slurm_logs/)
```

or on one machine: `python scripts/04_refit.py --offline --shard 0 --nshards 1 --workers 4`, then
`python scripts/05_merge_refit.py`. Then, anywhere (seconds each):

```bash
python scripts/07_grade_refit.py                         # -> data/tebc/refit_graded.csv (grades A/B/C/-)
python scripts/08_refit_diagnostics.py                   # -> runs/tebc/refit_diagnostics/ (diag_report.md, figures)
```

Check: `diag_report.md` (grade counts, the clean core, flags to look at by eye). Only grade A/B refits replace
catalog ephemerides downstream (`catalogs.apply_refit`).

## Part 3. Gaia DR4 data: two routes

Everything after this reads local caches. Either route fills the same files.

### Route A: the Gaia archive

```bash
python scripts/06_dr4_subset.py --xmatch-only            # DR3 -> DR4 for the whole catalog: data/tebc/dr4_xmatch.ecsv
python scripts/prefetch_dr4.py --dry-run                 # counts per tier and shard
python scripts/prefetch_dr4.py --shard 0 --nshards 3     # in 2-3 terminals at once; Ctrl-C safe, reruns fetch what is missing
python scripts/dr4_census.py                             # what DR4 has for the catalog (epoch RVs, astrometry, ...)
```

Step 11 queries the orbit tables and step 12 the epoch RVs (DataLink) when they run (Part 5). Epoch
astrometry for steps 16, 18 and 20 comes from route B only.

### Route B: a local copy (the Flatiron mirror)

```bash
python scripts/gaia_mirror.py targets --name tebc        # -> data/tebc/mirror_targets.csv
# on the mirror machine (stand-alone: numpy + pyarrow):
python mirror_extract.py mirror_targets.csv --out ~/extract_tebc --sample 50     # time it first
python mirror_extract.py mirror_targets.csv --out ~/extract_tebc --heavy --nss-control 30000
#   --heavy: + RVS epoch spectra (step 19) and epoch astrometry (steps 16, 18, 20)
#   --nss-control: random astrometric orbits of other stars (step 13's alignment control)
# back here, after downloading the extract:
python scripts/gaia_mirror.py import --name tebc --extract path/to/extract_tebc
```

The import writes `cache/dr4_epoch_photometry/`, `cache/dr4_epoch_rvs/`, the orbit caches
`data/tebc/dr4_<table>.ecsv`, `data/tebc/dr4_xmatch.ecsv` (or `dr4_xmatch_mirror.ecsv` beside an existing one)
and every extracted table in `data/tebc/mirror/` (including `epoch_astrometry.parquet` and
`gaia_source.parquet`). Once `data/tebc/mirror/import_report.json` exists the extract folder can be deleted.
To look at a big table before writing a reader: `python scripts/sample_mirror_table.py --name tebc <table>`.

## Part 4. Atlas, triage and vetting

```bash
bash scripts/02_release_day.sh                           # full DR4 atlas: atlas/tebc/ (pages + summary.csv)
#   from the cache only, no archive calls:
bash scripts/02_release_day.sh --cached-only --dr4-xmatch data/tebc/dr4_xmatch.ecsv --out runs/tebc/early_atlas/
python scripts/03_verify_dr3.py --limit 20               # optional: the same comparison on DR3 epochs
python scripts/09_atlas_triage.py --workers 3            # atlas/tebc/triage/ (an hour or more; resumable)
python scripts/10_vetting.py queue                       # runs/tebc/vetting/vetting.html: label by eye
#   save the labels as vetting/tebc/labels_<you>.csv, then:
python scripts/10_vetting.py summary                     # vetting/tebc/vetting_report.md
```

Check: `triage_report.md` (class shares; off-target hosts are left out of every later step that reads the
triage), `vetting_report.md` (how often the classes are right). A triage that stalls: `--stall-minutes`,
`--retry-errors`; after code changes to the classes, rerunning only reclassifies (seconds).

## Part 5. Orbits, RVs and masses

```bash
python scripts/11_orbits.py                              # Gaia orbit solutions vs TESS: atlas/tebc/orbits/ (2 cached queries)
python scripts/12_rv_fit.py                              # epoch RVs on the TESS ephemerides: atlas/tebc/rv/ (DataLink; --cached-only after route B)
python scripts/14_inner_orbits.py                        # the EBs' own orbits: e cos w, circularisation, q
python scripts/15_masses.py                              # FGK masses from step 12's double-lined fits
python scripts/17_mass_check.py --masses <csv>           # Gaia SB2 masses against known masses (M&Ms: the catalog's own, no --masses)
python scripts/19_rvs_spectra.py                         # velocities from the RVS epoch spectra (route B --heavy)
```

Rerun step 11 with `--refresh` after triaging more EBs (its cache does not record which IDs it was asked for).
Step 12 decides whether to add `obs_time_bary_corr` to the RV times (`--bary auto`); steps 16 and 20 take
that decision as `--bary add|none`.

## Part 6. Third bodies

The order matters: 13 classifies Gaia's outer orbits, 16 vets them, 18 adds the inner node, 20 searches
without needing a Gaia orbit and fits everything at once, `showcase_triple.py` draws one system.

```bash
python scripts/13_triples.py --control data/tebc/mirror/nss_control.parquet      # atlas/tebc/triples/
python scripts/16_vet_tertiaries.py --all-confirmed      # atlas/tebc/tertiary_vetting/ (+ per-eclipse timings, reused by 20)
python scripts/18_mutual_inclinations.py                 # atlas/tebc/mutual_inclinations/
python scripts/20_joint_search.py --workers 4 --with-gaia-orbits                 # atlas/tebc/joint/
python scripts/showcase_triple.py TIC231922417.01        # runs/tebc/showcase/<eb_id>/
```

Step 20 in more detail (scripts/20_joint_search.py has every option):

1. Which EBs: every catalog EB with a DR4 source (not off-target) and at least two usable data sets out of
   TESS eclipse times (>= 20), Gaia epoch astrometry (>= 20 transits after the cuts) and Gaia epoch RVs (>= 8).
   `--min-datasets 1` searches single data sets too; `--use timing astrometry` drops the RVs.
2. Eclipse times: step 16's per-eclipse files where step 16 ran, else measured from `cache/tess/` and saved in
   `atlas/tebc/joint/timings/`. The first full run measures most EBs; reruns read the files.
3. The search (`--stage search`): one row per EB in `periodogram.csv`. Significant: log10 FAP <= `--fap`
   (default -3) and an empirical FAP from `--n-null` (50) permuted data sets <= `--null-max` (0.05).
   Blocking flags: Gaia scanning-law alias, TESS 13.7/27.4 d, a low harmonic of P1 (n <= 10). Tiers: A, two
   or more data sets each p < 0.05 alone; B, Gaia astrometry or RVs alone; T, TESS eclipse times alone.
   Flags and tiers are recomputed from `periodogram.csv` on every run, so a rule change needs no new search.
   Flags that do not block: e at the grid edge, longer than the data, longer than the Gaia baseline (> 1900 d),
   a Gaia acceleration solution (from `dr4_xmatch.ecsv`), a distinct second joint peak (at least a peak width,
   1/span in frequency, away) within Delta chi^2 10 of the best (alias_ambiguous). The search stores its three
   best peaks a peak width apart (since the second Dec 15 round; before, 3 grid steps, so the alias test then
   skips stored peaks that are the best one's shoulders).
4. The fits (`--stage fit`): tiers in `--tiers` (default A B; add T on purpose: spots, period changes and
   apsidal motion also move eclipses), plus every Gaia outer orbit from step 13 with `--with-gaia-orbits`.
   Two models (`--model auto`; `joint_tasks.choose_model`): the physical one (one orbit, M3, the light
   share), `--steps-a` (10000) steps, about 2-3 minutes each, only when the Gaia astrometry and a
   line-of-sight scale (the eclipse times, or RVs of a star step 13 identified) both reach Delta chi^2 25 at
   the start period (periodogram starts: the periodogram row; Gaia starts: the saved periodogram near
   Gaia's period), because only then do the data fix M3; every other fit a Keplerian one with free
   amplitudes (only what is measured: a0, i, node mod 180 from astrometry; the light-time amplitude from
   eclipse times; K from RVs; M3 only as a bound), `--steps` (5000) steps, well under a minute each. The
   fit row's `model_basis` names the data sets that decided it. The period window is +-1.5 widths of the
   periodogram peak (1-30%). `converged` needs >= 20 autocorrelation times and >= 400 effective samples
   (`ess` in `fits.csv`) on the measured quantities; in the physical model i and M3 are listed as
   `prior_dominated` when their posterior is at least half as wide as the prior, and then do not count.
   Keplerian fits also record `e_at_limit` (16th percentile of e above 0.8) and `max_group_share` (the
   largest share of a data set's Delta chi^2 from one TESS sector or one tenth of the Gaia span); their
   Delta BIC counts the data sets with the signal (`dBIC_all` counts every amplitude). One definition of a
   clean orbit (`fit_quality` in the script: converged, Delta BIC > 10, e < 0.85 and not at the limit;
   physical: M3 < 5 Msun and not prior-set; Keplerian: `max_group_share` <= 0.5) is used for every count in
   the report and shown per fit in a 'quality' column. The report lists failed fits by reason.
5. `--light ms` (the default) keeps the third body's light share below a main-sequence star's + 0.05 and,
   since Dec 15, a heavy companion luminous: above 1.6 Msun at least the share of a star 3x fainter than
   the main sequence, below 1.2 Msun no floor, rising linearly in between (a step at 1.4 Msun, the first Dec 15
   version, piled posteriors against it); `--light ms-upper` is the upper bound alone (the Dec 14 rule); `--light free` lets it run 0-1
   (then the astrometry cannot rule out heavy companions); `--light dark` sets it to 0.
6. Resumable: EBs already in `periodogram.csv` / keys in `fits.csv` are skipped; `--redo` or `--eb ...` redoes them.
   `--stage report` only redraws the figures and the report.

Check: `triples_report.md` (classes, light-time tests), `vetting_report.md` (verdicts; the astrometry lines say
how many transits the catalog cuts dropped), `mutual_report.md`, and `joint_report.md`: the tier table, the
candidate table, the 'found only jointly' line, how many Gaia outer orbits the search recovers by step 13 class
and step 16 verdict, failed fits by reason, the model table (fits, converged, prior-dominated, per model), the
physical and Keplerian fit tables (with flags), and the fits against Gaia's elements. Look at `atlas/tebc/joint/pages/<eb>_<start>.png` for every candidate.

## Part 7. The M&M catalog, step by step

```bash
python scripts/01_prepare_dr3_xmatch.py --name tess_mms               # DR3 IDs from Table 1; one context query
python scripts/06_dr4_subset.py --name tess_mms --xmatch-only          # or route B: gaia_mirror.py targets/import --name tess_mms
python scripts/04_refit.py --name tess_mms --download-only             # TESS light curves (shared cache/tess/)
python scripts/11_orbits.py --name tess_mms --no-triage                # before an atlas exists
python scripts/12_rv_fit.py --name tess_mms --all-epoch-rv --cached-only --refit none
python scripts/13_triples.py --name tess_mms
python scripts/17_mass_check.py --name tess_mms --cached-only          # Gaia masses against the SED masses
python scripts/19_rvs_spectra.py --name tess_mms --refit none          # needs route B --heavy
python scripts/20_joint_search.py --name tess_mms --refit none --with-gaia-orbits
```

The atlas and triage (`CATALOG=tess_mms bash scripts/02_release_day.sh`, `09_atlas_triage.py --name tess_mms`)
can come later; without a triage nothing is left out as off-target. For step 20 the M&Ms are the reason for
the joint search: their Gaia RVs carry little (step 19: S/N ~4 per pixel at G = 13.8) and Gaia published few
orbits for them, but they are nearby, so their light centres move a lot per au while their eclipse times move
little. When the M&M light curves are sorted out, rerun step 20 with `--redo` (or delete
`atlas/tess_mms/joint/timings/` first if the light curves themselves changed).

## Part 8. What to check after a run

| Step | Read | Look for |
| --- | --- | --- |
| 08 | runs/<name>/refit_diagnostics/diag_report.md | grade counts, flags, the clean core |
| 09 | atlas/<name>/triage/triage_report.md | class shares; EB-table recall against G, period, morphology |
| 10 | vetting/<name>/vetting_report.md | agreement of labels with classes; 'problem found' in the controls |
| 11 | atlas/<name>/orbits/orbits_report.md | the DR4 column names found; source counts vs the cross-match |
| 12, 15, 17, 19 | rv/, masses/, mass_check/, rvs_spectra/ reports | flagged fits; K against Gaia's; mass ratios against the catalog |
| 13 | triples/triples_report.md | the reference epoch used; contradicted and suspect orbits |
| 16 | tertiary_vetting/vetting_report.md | verdicts; transits dropped by the catalog cuts |
| 18 | mutual_inclinations/mutual_report.md | the Omega1 check against Gaia's published inner nodes |
| 20 | joint/joint_report.md | candidates and their pages; Gaia orbits recovered; fits not converged |

`pytest -q` after any code change (offline, about two minutes).

## Part 9. Moving to another computer

`git clone` brings the code and the committed reports, not the data. On the old machine:

```bash
python scripts/check_data.py --write-manifest data_manifest.txt     # essential / useful / private / other, with checksums
```

Copy `data/` (essential: the catalogs, cross-matches, refit files), `cache/` (TESS 3-6 GB, Gaia epoch
photometry and RVs: slow to fetch again), `atlas/<name>/triage/triage_measurements.ecsv` (the slow part of
step 09) and, for steps 16, 18 and 20, `atlas/<name>/tertiary_vetting/timings/` and `atlas/<name>/joint/timings/`
(per-eclipse times; measured again from cache/tess if lost). Then on the new machine:

```bash
python scripts/check_data.py --compare data_manifest.txt
```

`tests/private/` and `private_figures/` hold pre-release data: never commit or post them.

## Part 10. Re-running after a code change

| Change | Rerun |
| --- | --- |
| Refit or grading | 07, 08, then 02, 09 onward |
| Triage classes | 09 (reclassifies in seconds), 10 summary, 11 onward |
| Gaia orbit columns | 11 (reads its cache), 13 onward |
| Epoch astrometry reduction (Dec 12, 2026: per transit with the DR4 catalog's cuts) | 16, 18, 20, showcase_triple.py. The committed step 16 and 18 reports were made with per-CCD fits; `--astrometry-level ccd` reproduces them |
| TESS light curves | 04 (refit), then delete the per-eclipse timings (16, 20) and rerun 16 and 20 with `--redo` |
| Step 20 flag or tier rules | 20 `--stage fit` only (flags and tiers are recomputed from periodogram.csv) |
| Step 20 eclipse-time model for some morphology classes | 20 `--stage search --redo-morph <classes>`, then `--stage fit --redo` |
| Step 20 fit model or priors | 20 `--stage fit --redo` |
| Step 20 report only (e.g. the converged count) | 20 `--stage report` |
| gaiamock installed (or removed) | 16, 18, 20 `--stage search --redo`, 20 `--stage fit --redo` |

## Part 11. After the Dec 14 step-20 fixes, in order

The first TEBC run of step 20 (Dec 13) gave 1,040 candidates from 3,836 EBs. The fixes and what each needs:
the P1-harmonic flag, the tiers and the e-grid flag need only the fit stage; the quadratic eclipse-time term
for overcontact and ellipsoidal pairs needs their search redone; `--light ms`, the mean longitude and the
convergence rule need every fit redone. In order:

```bash
# 0. optional: the DR4 epoch-error scale (if you do this, use `--stage search --redo` in step 2 and also rerun 16 and 18)
pip install -e ".[gaiamock]"
# 1. the single-lined RV fits: rv_fits.csv now holds only the 237 double-lined EBs (a `--only sb2` run replaced it)
python scripts/12_rv_fit.py --cached-only
python scripts/14_inner_orbits.py
python scripts/15_masses.py
# 2. step 20's search again for the pairs whose eclipse-time model changed (eclipse times are cached: fast)
python scripts/20_joint_search.py --stage search --redo-morph overcontact ellipsoidal --workers 4
# 3. every fit again, plus Gaia's outer orbits the search did not rank first (~850 fits; ~1-1.5 min each)
python scripts/20_joint_search.py --stage fit --redo --with-gaia-orbits --workers 4
# 4. optional, afterwards: the eclipse-time-only tier, added to the fits already made
python scripts/20_joint_search.py --stage fit --tiers A B T --workers 4
```

Then read `atlas/tebc/joint/joint_report.md`: the tier table (how many candidates are A, B, T; how many T are
short-period pairs or at the e-grid edge), the failed-fit reasons, the converged count (if many are False,
rerun step 3 with `--steps 8000`), M3 > 5 Msun (should be rare with `--light ms`), and the pages of the tier-A
candidates without a Gaia orbit and of the 'found only jointly' EBs.

## Part 12. After the Dec 15 step-20 changes, in order

The second TEBC run (pushed Dec 15) fitted 1,291 candidates and Gaia orbits. The report said 10 converged; 182
had (a boolean read back from CSV as 1.0 was not counted). Convergence followed how many data sets see the
orbit: 112 of 376 fits with two data sets at Delta chi^2 > 25, 22 of 695 with one, none with none. The changes:
a Keplerian model for candidates one data set sees, a period window around the periodogram peak, alias and
baseline flags, luminous heavy companions, 10,000 steps for the physical fits. None needs a new search (eclipse
times, periodograms and peaks are kept; flags are recomputed from periodogram.csv and peaks.csv). In order:

```bash
# 1. every fit again with the new models (~600 physical at ~2-3 min, ~700 Keplerian at < 1 min; ~6-8 h with 4 workers)
python scripts/20_joint_search.py --stage fit --redo --with-gaia-orbits --workers 4
# 2. optional, afterwards: the eclipse-time-only tier, added to the fits already made (Keplerian, fast)
python scripts/20_joint_search.py --stage fit --tiers A B T --with-gaia-orbits --workers 4
```

Then read `atlas/tebc/joint/joint_report.md`: the model table (physical fits converged should be most of tier A;
M3 > 5 Msun should be few), how many physical fits have i or M3 prior-dominated, the flags column of the tier-A
candidates without a Gaia orbit (beyond_gaia_baseline, gaia_acceleration, alias_ambiguous), and their pages. If
only the report needs redoing, `--stage report` takes seconds.

## Part 13. After the second Dec 15 round of step-20 changes, in order

The third TEBC run (pushed Dec 15, "latest joint run") converged 698 of 1,291 fits (182 before), but: the alias
flag fired on 836 of 1,296 peaks (a height ratio, and stored peaks only 3 grid steps apart); 427 of 774 Keplerian
fits ran to e > 0.85 (spikes from a few points or one sector); 115 physical fits had at most one data set at Delta
chi^2 >= 25 (14 converged) and astrometry + RVs of an unknown star converged 11 of 104 times (M3 then comes from
the light prior); a step in the light prior at 1.4 Msun piled 29 M3 posteriors against it; the Keplerian Delta BIC
penalised amplitudes of data sets without the signal. The search must be redone once (peaks a peak width apart,
for the alias test), then every fit:

```bash
# 1. the search again (eclipse times are reused from joint/timings; only the stored peaks change)
python scripts/20_joint_search.py --stage search --redo --workers 4
# 2. every fit with the new model choice, light prior and Keplerian checks
python scripts/20_joint_search.py --stage fit --redo --tiers A B T --with-gaia-orbits --workers 4
```

Then commit `atlas/tebc/joint/periodogram.csv`, `peaks.csv` and `fits.csv` with the report: `.gitignore` lets them
through since this round (a few MB), so rule changes can be checked against the real run before they ship. In
`joint_report.md`, read the 'Clean orbits' table first (clean fits per model and tier, how many on EBs without a
Gaia outer orbit, and the commonest reasons the rest are not clean), then the 'quality' column of each fit table.

Physical fits still not converged after this (autocorrelation times of a few hundred steps): rerun only those
EBs with longer chains (the others are kept):

```bash
python scripts/20_joint_search.py --stage fit --steps-a 20000 --tiers A B T --with-gaia-orbits --workers 4 \
  --eb $(python -c "import pandas as p; f=p.read_csv('atlas/tebc/joint/fits.csv', low_memory=False); print(' '.join(sorted(set(f[(f.model=='physical') & (~f.converged)].eb_id))))")
```

Looking by eye (on the machine with the pages): `scripts/joint_vetting.py` lists a sample and writes a sheet to
mark, vetting/tebc/joint_<sample>_<you>.csv (commit it):

```bash
python scripts/joint_vetting.py --list                        # size of each sample
python scripts/joint_vetting.py --copy-pages                  # 'new': clean orbits on EBs without a Gaia outer orbit
python scripts/joint_vetting.py --sample disagree --copy-pages  # clean, but Gaia's outer orbit is at another period
```

Flip through runs/tebc/joint_vetting/<sample>/ (pages numbered in the sheet's order), fill 'verdict' (good / bad /
unsure) and 'notes' in a spreadsheet, save as CSV. A rerun after a new step-20 run keeps the marks. Once the
sheets are marked and committed, `python scripts/joint_vetting_summary.py` turns them into one disposition per
EB (vetting/tebc/joint_dispositions_dom.csv), a report (vetting/tebc/joint_vetting_report.md) and the outer-orbit
figures redrawn by verdict (atlas/tebc/joint/figures/vetted_*); it takes seconds and can be rerun after every
round of marking. It also gives the masses (the good physical-model fits by how the EB's mass is known: SB2 RVs,
pinned by Gaia's RVs of a known star, or assumed), the outer inclinations against random orientations, and one
mutual inclination per EB, step 20's or else step 18's (atlas/tebc/mutual_inclinations/mutual.csv, if step 18 has
run; run it first to have both), in vetting/tebc/joint_mutual_inclinations_dom.csv and the report. Mark 'CBTS' in the notes for a fit whose period may be Gaia's orbit's after all. Worth checking
on each page: the eclipse O-C follows the curve over many sectors, primary and secondary move together, the
astrometric offsets follow the orbit across the Gaia span, and for P2 > 1900 d whether a full cycle is covered.

---

## The whole run at a glance

| # | Command | Needs | Writes | Network |
| --- | --- | --- | --- | --- |
| 01 | `01_prepare_dr3_xmatch.py` | catalog | data/<name>/dr3_xmatch.ecsv | yes |
| 04 | `04_refit.py --download-only`, then the cluster (`slurm/submit_all.sh`) | catalog | cache/tess/, data/<name>/refit_part*.csv | download only |
| 05 | `05_merge_refit.py` | refit parts | data/<name>/refit*.csv | no |
| 07 | `07_grade_refit.py` | refit | data/<name>/refit_graded.csv | no |
| 08 | `08_refit_diagnostics.py` | graded refit | runs/<name>/refit_diagnostics/ | no |
| 06 | `06_dr4_subset.py --xmatch-only` (or `gaia_mirror.py import`) | DR3 match | data/<name>/dr4_xmatch.ecsv | yes (no for the mirror) |
| – | `prefetch_dr4.py` (or the mirror) | DR4 match | cache/dr4_epoch_photometry/ | yes |
| 02 | `02_release_day.sh` | everything above | atlas/<name>/ | yes (no with `--cached-only`) |
| 03 | `03_verify_dr3.py` | DR3 match | runs/<name>/verify_dr3/ | Gaia |
| 09 | `09_atlas_triage.py` | atlas | atlas/<name>/triage/ | one cached query |
| 10 | `10_vetting.py queue / summary` | triage | runs/<name>/vetting/, vetting/<name>/ | no |
| 11 | `11_orbits.py` | triage (or `--no-triage`) | atlas/<name>/orbits/, orbit caches | two cached queries |
| 12 | `12_rv_fit.py` | 11 | atlas/<name>/rv/ | DataLink (no with `--cached-only`) |
| 13 | `13_triples.py` | 11, refit timings | atlas/<name>/triples/ | no |
| 14 | `14_inner_orbits.py` | 11 | atlas/<name>/inner_orbits/ | no |
| 15 | `15_masses.py` | 12 | atlas/<name>/masses/ | no |
| 16 | `16_vet_tertiaries.py` | 13, cache/tess, RVs, epoch astrometry | atlas/<name>/tertiary_vetting/ | no |
| 17 | `17_mass_check.py` | DR4 match, catalog masses | atlas/<name>/mass_check/ | up to three cached queries |
| 18 | `18_mutual_inclinations.py` | 13, epoch astrometry | atlas/<name>/mutual_inclinations/ | no |
| 19 | `19_rvs_spectra.py` | RVS epoch spectra | atlas/<name>/rvs_spectra/ | no |
| 20 | `20_joint_search.py` | DR4 match, cache/tess, epoch astrometry, RVs; 13 and 16 if present | atlas/<name>/joint/ | no |
| – | `showcase_triple.py <eb_id>` | 13 (16, 18 if present) | runs/<name>/showcase/<eb_id>/ | no |
