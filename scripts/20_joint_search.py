"""Third bodies from TESS eclipse times, Gaia epoch astrometry and Gaia epoch RVs fitted together (step 20).

    python scripts/20_joint_search.py                          # search every EB with >= 2 data sets, then fit the candidates
    python scripts/20_joint_search.py --name tess_mms --refit none
    python scripts/20_joint_search.py --stage search --workers 4
    python scripts/20_joint_search.py --stage fit --with-gaia-orbits      # also fit every Gaia outer orbit (step 13)
    python scripts/20_joint_search.py --eb TIC231922417.01 --redo
    python scripts/20_joint_search.py --stage search --redo-morph overcontact ellipsoidal   # redo only these pairs
    python scripts/20_joint_search.py --stage fit --redo                   # refit after a model change

Steps 13 and 16 test a Gaia outer orbit one data set at a time, at Gaia's elements. Here the three data
sets share one outer orbit, and no Gaia orbit is needed (src/ebatlas/joint_fit.py has the model):

1. Search (every EB with at least --min-datasets of the three; each data set needs 20 eclipses, 20
   astrometric transits or 8 RVs): the joint periodogram, Delta chi^2 of an outer orbit with free
   amplitudes per data set, summed, from P_min = max(--p-min-ratio x P1, --p-min-days) to --p-max;
   circular over the whole grid, the three best peaks refined in e and periastron time. Analytic
   false-alarm probability (FAP) of the joint peak and of each data set alone at that period; for
   peaks passing --fap, an empirical FAP from --n-null data sets of permuted residuals (eclipse-time
   residuals kept within their TESS sector). Peaks at Gaia scanning-law aliases (astrometry dominant),
   TESS's 13.7 / 27.4 d (eclipse times dominant) or low harmonics of P1 (within 0.5% of n P1, n <= 10)
   are flagged and not fitted; e at the grid edge (0.8) and periods longer than the data are flagged only.
   Flags and tiers are worked out again from periodogram.csv every run, so a rule change needs no new search.
   Tiers (ebatlas.joint_tasks.tier): A, two or more data sets each reach p < 0.05 alone at the joint
   period; B, one data set, Gaia astrometry or RVs; T, TESS eclipse times alone (spots, period changes and
   apsidal motion also move eclipses: fitted only with --tiers A B T).
   Flags that do not block (since Dec 15, 2026): beyond_gaia_baseline (P2 > 1900 d), gaia_acceleration
   (in nss_acceleration_astro, from the cross-match), alias_ambiguous (a distinct second peak, at least a
   peak width 1/span away, within Delta chi^2 10 of the best; the stored peaks are a peak width apart
   since a Dec 15 search, 3 grid steps before).
2. Fit (candidates: log10 FAP <= --fap, empirical FAP <= --null-max, no blocking flag, a tier in --tiers
   (default A B); with --with-gaia-orbits also every Gaia outer orbit from step 13, started at Gaia's
   elements, tier G): the
   physical model (P, e, w, periastron, i, Omega, M3, the third body's light share beta, the EB mass
   M12 with a prior), optimised and sampled; posterior medians and 16-84% ranges; Delta BIC against no
   outer orbit; each data set's Delta chi^2; the mutual inclination where the EB's own wobble gives
   its node (as step 18). Which model (--model auto; joint_tasks.choose_model, revised Dec 15, 2026): the
   physical one, with --steps-a (10000) steps, only when the astrometry and a line-of-sight scale (the
   eclipse times, or RVs of a star step 13 identified) both reach Delta chi^2 25 at the start period (the
   periodogram row; for Gaia starts the saved periodogram near Gaia's period), because only then do the
   data fix M3; every other fit gets the Keplerian model with free amplitudes (only what is measured: a0,
   i, node; the light-time amplitude; K; M3 only as a bound), with --steps; its Delta BIC counts the data
   sets with the signal, and it records e_at_limit and the largest share of a data set's Delta chi^2 from
   one TESS sector or tenth of the Gaia span (max_group_share). One definition of a clean orbit
   (fit_quality) is used for every count in the report. The period
   window is +-1.5 periodogram-peak widths (dP/P = 1.5 P/span; at least 1%, at most --p-window).
   Converged: >= 20 autocorrelation times of production and >= 400 effective samples, judged on the
   measured quantities only (in the physical model i and M3 count only when their posterior is narrower
   than half the prior's).
   The light prior defaults to 'ms' since Dec 14, 2026 (a free beta let the light centre stand still, so
   the astrometry could not rule out heavy companions: 91 of 860 fits had M3 > 5 Msun); since Dec 15 'ms'
   also makes a heavy companion luminous (82 of 1,291 fits still had M3 > 5 Msun with only the upper
   bound, which is kept as --light ms-upper): above 1.6 Msun, with a floor rising linearly from 1.2 Msun
   (a step at 1.4 Msun piled posteriors against it).

EB masses (the M12 prior): step 13's m_eb where it has one, else our step-12 RV fit, else the catalog's
m1 + m2 (M&Ms: SED masses), else a Teff guess, else 2 Msun; log-normal widths 5% (RV fit), 10% (Gaia
SB2), 15% (catalog), 30% (Teff guess), 50% (assumed). Whose lines the RVs are: step 13's rv_star where
it decided ('eb' or 'tertiary'), else free (rv_kappa: a free signed multiple of the EB's velocity; such
RVs give the orbit's shape but no scale, so they do not qualify a fit for the physical model).

Inputs (all local): catalog and graded refit (--refit none: catalog ephemerides, as the M&Ms need),
data/<name>/dr4_xmatch.ecsv (EB -> DR4 source), data/<name>/mirror/epoch_astrometry.parquet and
gaia_source.parquet (G, BP-RP for the error scale), cache/dr4_epoch_rvs/, cache/tess/ (eclipse times
are measured and cached when step 16 has not), and optionally atlas/<name>/triples/triples.csv
(Gaia outer orbits, EB masses, rv_star), tertiary_vetting/vetting.csv (step 16 verdicts), triage.csv
(off-target hosts left out, Teff), rv/rv_fits.csv.

Eclipse times: overcontact pairs on primary-secondary means; semi-detached, overcontact and ellipsoidal
pairs with a quadratic term (overcontact and ellipsoidal since Dec 14, 2026: --redo-morph them once).

Writes atlas/<name>/joint/: periodogram.csv (one row per EB), peaks.csv, fits.csv, joint_report.md,
figures/ (png + pdf: fap_vs_gmag, contributions, gaia_period_recovery, m3_vs_p2, mutual_inclination_cdf),
pages/<eb>_<start>.png and _posterior.png, periodograms/<eb>.npz, chains/<eb>_<start>.npz, timings/
(eclipse times measured here). Resumable: EBs already in periodogram.csv / fits.csv are skipped (--redo).
"""
import argparse
import importlib.util
import math
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas import joint_fit as J
from ebatlas.paths import SHARED, add_name_argument, fill_defaults

MASS_SIG = {"our RV fit": 0.05, "Gaia inner SB2": 0.10, "catalog": 0.15, "Teff guess": 0.30, "assumed 2 Msun": 0.50}
PREFER = ("AstroSpectroSB1", "Orbital", "OrbitalTargetedSearchValidated", "OrbitalTargetedSearch", "SB1", "SB2",
          "OrbitalAlternative", "OrbitalAlternativeValidated", "OrbitalPoorlyConstrained")


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return np.nan
    return v


def _true(x):
    """A boolean read back from CSV in any of the forms it has been written in."""
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    return str(x).strip().lower() in ("true", "1", "1.0", "yes")


def _txt(x):
    """Text read back from CSV, with empty cells (read as NaN or masked) as ''."""
    if x is None:
        return ""
    t = str(x).strip()
    return "" if t.lower() in ("nan", "none", "--", "masked") else t


def _fmt(x, f="{:.1f}"):
    """A number formatted, or a dash when it is missing."""
    v = _f(x)
    return f.format(v) if np.isfinite(v) else "–"


E_CLEAN_MAX = 0.85                  # fits with a median e at or above this are not counted as clean orbits


def fit_quality(r):
    """Why a fit row is not a clean orbit ([] if it is): not converged, Delta BIC <= 10, e >= E_CLEAN_MAX or
    the e posterior at the E_MAX wall, and for the physical model M3 >= 5 Msun or M3 set by the prior, for
    the Keplerian one more than half a data set's Delta chi^2 from one TESS sector or tenth of the Gaia span."""
    import ebatlas.joint_fit as J
    why = []
    if not _true(r.get("converged")):
        why.append("not_converged")
    if not _f(r.get("dBIC")) > 10:
        why.append("dBIC<=10")
    if _f(r.get("e")) >= E_CLEAN_MAX or _true(r.get("e_at_limit")):
        why.append("e_at_limit")
    if str(r.get("model", "physical")) == "kepler":
        if _f(r.get("max_group_share")) > J.GROUP_SHARE_FLAG:
            why.append("one_group")
        if not any(_f(r.get(f"{k}_dchi2")) >= J.SIGNAL_DCHI2 for k in J.KINDS):
            why.append("no_signal")
    else:
        if _f(r.get("M3")) >= 5:
            why.append("M3>=5")
        if "M3" in _txt(r.get("prior_dominated")):
            why.append("M3_prior")
    return why


def _s16():
    spec = importlib.util.spec_from_file_location("s16", Path(__file__).with_name("16_vet_tertiaries.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def write_rows(rows, path):
    """List of dicts -> CSV with the union of the keys (missing: NaN or '')."""
    if not rows:
        Table().write(path, format="ascii.csv", overwrite=True)
        return
    keys = []
    for r in rows:
        for k in r:
            if k not in keys and k != "traceback":
                keys.append(k)
    cols = {}
    for k in keys:
        vals = [r.get(k) for r in rows]
        # booleans are written as True/False text: written as numbers they came back as 1.0/0.0 and were
        # miscounted (the Dec 14 report said 10 of 1,291 fits converged; 182 had)
        vals = [str(bool(v)) if isinstance(v, (bool, np.bool_)) else v for v in vals]
        num = all(v is None or isinstance(v, (int, float, np.integer, np.floating)) for v in vals)
        if num:
            cols[k] = np.array([np.nan if v is None else float(v) for v in vals])
        else:
            cols[k] = np.array(["" if v is None or (isinstance(v, float) and not np.isfinite(v)) else str(v) for v in vals])
    Table(cols).write(path, format="ascii.csv", overwrite=True)


def read_rows(path):
    if not Path(path).exists():
        return []
    t = Table.read(path, format="ascii.csv")
    if not len(t):
        return []
    out = []
    for r in t:
        d = {}
        for k in t.colnames:
            v = r[k]
            d[k] = v.item() if hasattr(v, "item") else v
            if np.ma.is_masked(v):
                d[k] = np.nan
        out.append(d)
    return out


# ------------------------------------------------------------------ inputs

def eb_masses(atlas, cat, triples):
    """{eb_id: (M12, source)} in step 13's order (see the module docstring)."""
    from ebatlas.triples import eb_mass_from_teff
    out = {}
    if triples is not None and "m_eb" in triples.colnames:
        for r in triples:
            m = _f(r["m_eb"])
            if np.isfinite(m) and m > 0:
                out.setdefault(str(r["eb_id"]), (m, str(r["m_eb_source"]) if "m_eb_source" in triples.colnames else "step 13"))
    rvf = Path(atlas) / "rv" / "rv_fits.csv"
    if rvf.exists():
        for r in Table.read(rvf, format="ascii.csv"):
            if str(r["good"]) in ("True", "1") if "good" in r.colnames else True:
                m = _f(r["m1"]) + _f(r["m2"]) if "m1" in r.colnames and np.isfinite(_f(r["m1"])) else \
                    _f(r["m1_sin3i"]) + _f(r["m2_sin3i"]) if "m1_sin3i" in r.colnames else np.nan
                if np.isfinite(m) and m > 0:
                    out.setdefault(str(r["eb_id"]), (m, "our RV fit"))
    if "m1" in cat.colnames and "m2" in cat.colnames:
        for r in cat:
            m = _f(r["m1"]) + _f(r["m2"])
            if np.isfinite(m) and m > 0:
                out.setdefault(str(r["eb_id"]), (m, "catalog"))
    teff = {}
    tri = Path(atlas) / "triage" / "triage.csv"
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        if "teff" in tt.colnames:
            teff = {str(r["eb_id"]): _f(r["teff"]) for r in tt}
    if "teff" in cat.colnames:
        for r in cat:
            teff.setdefault(str(r["eb_id"]), _f(r["teff"]))
    for eb, t in teff.items():
        if eb not in out and np.isfinite(eb_mass_from_teff(t)):
            out[eb] = (eb_mass_from_teff(t), "Teff guess")
    return out


def gaia_outer_orbits(atlas):
    """{eb_id: dict} one Gaia outer orbit per EB from step 13 (confirmed before candidate, astrometric first),
    with step 16's verdict where it exists."""
    tf = Path(atlas) / "triples" / "triples.csv"
    if not tf.exists():
        return {}, None
    t = Table.read(tf, format="ascii.csv")
    verdicts = {}
    vf = Path(atlas) / "tertiary_vetting" / "vetting.csv"
    if vf.exists():
        v = Table.read(vf, format="ascii.csv")
        if len(v):
            verdicts = {(str(r["eb_id"]), str(r["solution_type"])): str(r["verdict"]) for r in v}
    rank_cls = ("outer_confirmed", "outer_candidate", "outer_suspect", "outer_contradicted", "outer_unstable")
    best = {}
    for r in t:
        if str(r["period_relation"]) != "outer":
            continue
        eb, st, cls = str(r["eb_id"]), str(r["solution_type"]), str(r["triple_class"])
        key = (rank_cls.index(cls) if cls in rank_cls else 9, PREFER.index(st) if st in PREFER else 99)
        if eb in best and best[eb][0] <= key:
            continue
        g = lambda c: _f(r[c]) if c in t.colnames else np.nan
        best[eb] = (key, dict(P=g("gaia_period"), e=g("eccentricity") if np.isfinite(g("eccentricity")) else 0.0,
                              omega_deg=g("omega_deg"), tp=g("t_periastron_btjd"), inc_deg=g("inclination"),
                              node_deg=g("node_deg"), solution_type=st, triple_class=cls,
                              rv_star=str(r["rv_star"]) if "rv_star" in t.colnames else "",
                              verdict=verdicts.get((eb, st), "")))
    return {eb: d for eb, (k, d) in best.items()}, t


def build_tasks(a, paths, ebs_wanted=None):
    """One task per EB with a DR4 source; also returns counts for the report."""
    from ebatlas.catalogs import apply_refit, load_catalog, row_to_ephemeris
    from ebatlas.dr4_astrometry import EpochAstrometry
    from ebatlas.dr4_subset import dr4_ids_by_eb
    from ebatlas.morphology import lookup
    cat = load_catalog(a.catalog, a.name)
    refit_note = "catalog ephemerides"
    if a.refit and a.refit != "none" and Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
        refit_note = f"refit where graded A/B ({a.refit}), catalog elsewhere"
    morph = lookup(cat)
    atlas = Path(a.atlas)
    gaia, triples = gaia_outer_orbits(atlas)
    ids, accel = {}, set()
    if Path(a.dr4_xmatch).exists():
        xm4 = Table.read(a.dr4_xmatch)
        if "in_nss_acceleration_astro" in xm4.colnames and "dr4_source_id" in xm4.colnames:
            flag = np.ma.filled(np.ma.asarray(xm4["in_nss_acceleration_astro"]), False).astype(bool)
            accel = {int(x) for x in np.asarray(xm4["dr4_source_id"])[flag]}
        xm3 = Table.read(a.dr3_xmatch) if a.dr3_xmatch and Path(a.dr3_xmatch).exists() else None
        ids = dr4_ids_by_eb(cat, xm4, xm3)
    if triples is not None:
        for r in triples:
            ids.setdefault(str(r["eb_id"]), int(r["dr4_source_id"]))
    off = set()
    tri = atlas / "triage" / "triage.csv"
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        off = {str(e) for e, c in zip(tt["eb_id"], tt["class"]) if str(c) == "off_target"}
    masses = eb_masses(atlas, cat, triples)
    ast = EpochAstrometry(a.astrometry, level=a.astrometry_level, use_k=not a.no_k)
    ast_ids = ast.source_ids()
    s16 = _s16()
    out = atlas / "joint"
    timing_dirs = [atlas / "tertiary_vetting" / "timings", out / "timings"]
    counts = dict(catalog=len(cat), with_dr4=0, off_target=0, astrometry=0, rv=0, tess=0, refit=refit_note)
    tasks = []
    for r in cat:
        eb = str(r["eb_id"])
        if ebs_wanted and eb not in ebs_wanted:
            continue
        sid = ids.get(eb)
        if not sid:
            continue
        counts["with_dr4"] += 1
        if eb in off:
            counts["off_target"] += 1
            continue
        tic = int(r["tic_id"])
        eph = row_to_ephemeris(r)
        if not (np.isfinite(eph.period) and eph.period > 0 and np.isfinite(eph.t0)):
            continue
        has_t = (Path(a.tess_cache) / f"TIC{tic}.npz").exists() or any((d / f"{eb}_eclipse_timings.csv").exists()
                                                                     for d in timing_dirs)
        has_a = int(sid) in ast_ids
        has_r = any((Path(a.rv_cache) / f"{sid}_{k}.ecsv").exists() for k in ("single", "double"))
        counts["tess"] += has_t; counts["astrometry"] += has_a; counts["rv"] += has_r
        if has_t + has_a + has_r < 1:
            continue
        obs = None
        if has_a and "astrometry" in a.use:
            o = ast.obs(sid)
            if o is not None:
                obs = {k: np.asarray(o[k]) for k in ("btjd", "t_years", "psi", "f_al", "w", "w_err", "transit_id")
                       if k in o.colnames}
        rv = None
        if has_r and "rv" in a.use:
            d = s16.load_rvs(a.rv_cache, sid, a.bary == "add")
            if d is not None:
                rv = dict(t=d["t"], rv=d["rv"], err=d["err"])
        m12, msrc = masses.get(eb, (2.0, "assumed 2 Msun"))
        g = gaia.get(eb)
        rv_star = g["rv_star"] if g and g.get("rv_star") in ("eb", "tertiary") else "free"
        tasks.append(dict(
            eb_id=eb, tic_id=tic, dr4_source_id=int(sid), gmag=ast.gmag(sid), morph_class=morph.get(eb, (0, "unknown"))[1],
            eph=dict(period=eph.period, t0=eph.t0, period_err=eph.period_err, t0_err=eph.t0_err,
                     primary_width=eph.primary_width, secondary_phase=eph.secondary_phase,
                     secondary_width=eph.secondary_width),
            obs=obs, rv=rv, gaia=g, m12=m12, m12_sig=MASS_SIG.get(msrc, 0.2), m12_source=msrc, rv_star=rv_star,
            gaia_acceleration=int(sid) in accel,
            paths=dict(tess_cache=str(a.tess_cache), timing_dirs=[str(d) for d in timing_dirs],
                       timing_save_dir=str(out / "timings"), out=str(out))))
    return tasks, counts, ast, gaia


# ------------------------------------------------------------------ stages

def run_search(a, tasks, out):
    from ebatlas.joint_tasks import search_task
    from ebatlas.pool import run_pool
    rows = [] if a.redo else read_rows(out / "periodogram.csv")
    peaks = [] if a.redo else read_rows(out / "peaks.csv")
    forced = set(a.eb or [])
    done = {str(r["eb_id"]) for r in rows if str(r.get("status")) in ("ok", "too_few_datasets") and str(r["eb_id"]) not in forced}
    if a.redo_morph:
        done -= {t["eb_id"] for t in tasks if t.get("morph_class") in a.redo_morph}
    rows = [r for r in rows if str(r["eb_id"]) in done]
    peaks = [p for p in peaks if str(p["eb_id"]) in done]
    todo = [t for t in tasks if t["eb_id"] not in done]
    if a.limit:
        todo = todo[:a.limit]
    settings = dict(p_min_ratio=a.p_min_ratio, p_min_days=a.p_min_days, p_max=a.p_max, oversample=a.oversample,
                    fap=a.fap, n_null=a.n_null, min_datasets=a.min_datasets, use=tuple(a.use),
                    keep_eclipse_points=a.keep_eclipse_points, seed=0)
    for t in todo:
        t["settings"] = settings
    print(f"search: {len(todo)} EBs to do ({len(done)} done before)")
    n = [0]

    def on_result(task, res):
        rows.append(res["row"]); peaks.extend(res["peaks"])
        r = res["row"]
        if r["status"] == "failed":
            print(f"  {r['eb_id']}: failed ({r['note']})")
        elif r["status"] == "ok" and _f(r.get("log10_fap")) <= a.fap:
            print(f"  {r['eb_id']}: P2 {r['P']:.1f} d, log10 FAP {r['log10_fap']:.1f} ({r['datasets']})")
        n[0] += 1
        if n[0] % 50 == 0:
            write_rows(rows, out / "periodogram.csv"); write_rows(peaks, out / "peaks.csv")

    def on_failure(task, why):
        rows.append(dict(eb_id=task["eb_id"], tic_id=task["tic_id"], status="failed", note=str(why)))

    if a.workers > 1 and len(todo) > 1:
        run_pool(search_task, todo, workers=a.workers, stall_timeout=a.stall_minutes * 60, on_result=on_result,
                 on_failure=on_failure)
    else:
        for t in todo:
            on_result(t, search_task(t))
    write_rows(rows, out / "periodogram.csv"); write_rows(peaks, out / "peaks.csv")
    return rows


def alias_dj(peaks_of_eb, span_d):
    """Joint power (Delta chi^2) of the best peak minus that of the best other peak at least one peak width
    (1/span in frequency) away; NaN when the stored peaks hold no such peak. peaks_of_eb: {rank: (P, J)}."""
    if 1 not in peaks_of_eb or not (np.isfinite(span_d) and span_d > 0):
        return np.nan
    P1_, J1 = peaks_of_eb[1]
    others = [J for r, (P, J) in peaks_of_eb.items()
              if r != 1 and np.isfinite(P) and P > 0 and abs(1 / P - 1 / P1_) >= 1 / span_d and np.isfinite(J)]
    return float(J1 - max(others)) if others else np.nan


def classify_rows(rows, peaks=(), tasks=()):
    """Work out each searched row's flags and tier again with the current rules (in place): the alias test
    (from peaks.csv) and Gaia acceleration solutions (from the cross-match, through the tasks) need no new
    search. Searches before Dec 15, 2026 stored peaks only 3 grid steps apart, so the second and third are
    often the best one's shoulders; those are skipped, and such an EB may have no distinct second peak."""
    from ebatlas.joint_tasks import peak_flags, tier
    pk = {}
    for p_ in peaks:
        pk.setdefault(str(p_["eb_id"]), {})[int(_f(p_.get("rank")) or 0)] = (_f(p_.get("P_circ")), _f(p_.get("J_circ")))
    accel = {t["eb_id"] for t in tasks if t.get("gaia_acceleration")}
    for r in rows:
        if str(r.get("status")) != "ok" or not np.isfinite(_f(r.get("P"))):
            continue
        r["alias_dJ"] = alias_dj(pk.get(str(r["eb_id"]), {}), _f(r.get("span_d")))
        r.pop("alias_ratio", None)
        r["gaia_acceleration"] = str(r["eb_id"]) in accel
        r["flags"] = ";".join(peak_flags(_f(r["P"]), _f(r["P1"]), str(r.get("dominant", "")), _f(r.get("span_d")),
                                         _f(r.get("e")), r["gaia_acceleration"], r["alias_dJ"]))
        r["tier"] = tier(r)
    return rows


def significant(rows, a):
    """Rows whose joint peak passes the analytic and the empirical false-alarm tests (any tier, any flag)."""
    c = []
    for r in rows:
        if str(r.get("status")) != "ok" or not _f(r.get("log10_fap")) <= a.fap:
            continue
        nn = _f(r.get("n_null"))
        # the empirical FAP cannot go below 1 / (n + 1): no null data set as high passes whatever n is
        if np.isfinite(nn) and nn > 0 and not _f(r.get("null_fap")) <= max(a.null_max, 1.0 / (nn + 1) + 1e-12):
            continue
        c.append(r)
    return c


def blocked(r):
    from ebatlas.joint_tasks import BLOCKING
    return any(f in str(r.get("flags", "") or "").split(";") for f in BLOCKING)


def candidates(rows, a, tiers=None):
    """Significant, not blocked, and in one of the tiers (default --tiers)."""
    tiers = set(tiers if tiers is not None else a.tiers)
    return [r for r in significant(rows, a) if not blocked(r) and r.get("tier") in tiers]


def assign_models(todo, rows, out, choice="auto"):
    """Each fit task's model (in place). 'auto': `joint_tasks.choose_model` on each data set's Delta chi^2
    at the start period: the periodogram row's values for periodogram starts, the saved periodogram near
    Gaia's period for Gaia starts (no saved periodogram: the Keplerian model)."""
    from ebatlas.joint_tasks import choose_model, dchi2_at
    by_row = {str(r["eb_id"]): r for r in rows}
    for t in todo:
        r = by_row.get(t["eb_id"], {})
        if t["start"]["kind"] == "periodogram":
            d = {k: _f(r.get(f"dchi2_{k}")) for k in ("timing", "astrometry", "rv")}
        else:
            d = dchi2_at(out / "periodograms" / f"{t['eb_id']}.npz", t["start"]["P"], _f(r.get("span_d")))
        model, basis = choose_model(d, t.get("rv_star", "free"))
        t["model"] = model if choice == "auto" else choice
        t["model_basis"] = basis


def run_fits(a, tasks, rows, out):
    from ebatlas.joint_tasks import fit_task
    from ebatlas.pool import run_pool
    by = {t["eb_id"]: t for t in tasks}
    fits = [] if a.redo else read_rows(out / "fits.csv")
    forced = set(a.eb or [])
    done = {str(r["key"]) for r in fits if str(r.get("status")) == "ok" and str(r["eb_id"]) not in forced}
    fits = [r for r in fits if str(r["key"]) in done]
    todo = []
    cand = candidates(rows, a)
    cand_ebs = {str(r["eb_id"]): r for r in cand}
    for r in cand:
        eb = str(r["eb_id"])
        if eb in by:
            todo.append(dict(by[eb], key=f"{eb}_pg", tier=r.get("tier", ""),
                             start=dict(kind="periodogram", P=_f(r["P"]), e=_f(r["e"]), tp=_f(r["tp"]))))
    if a.with_gaia_orbits:
        for eb, t in by.items():
            g = t.get("gaia")
            if not g or not all(np.isfinite([g["P"], g["tp"]])):
                continue
            if eb in cand_ebs and abs(_f(cand_ebs[eb]["P"]) / g["P"] - 1) < 0.05:
                continue                                         # the periodogram fit starts there already
            todo.append(dict(t, key=f"{eb}_gaia", tier="G", start=dict(kind="gaia", P=g["P"], e=g["e"], tp=g["tp"],
                                                             inc_deg=g["inc_deg"], node_deg=g["node_deg"],
                                                             omega_deg=g["omega_deg"])))
    todo = [t for t in todo if t["key"] not in done]
    assign_models(todo, rows, out, a.model)
    for t in todo:
        t["steps"] = a.steps_a if t["model"] == "physical" else a.steps
    settings = dict(p_min_ratio=a.p_min_ratio, p_min_days=a.p_min_days, p_max=a.p_max, oversample=a.oversample, fap=a.fap,
                    use=tuple(a.use), keep_eclipse_points=a.keep_eclipse_points, light=a.light, steps=a.steps,
                    walkers=a.walkers, p_window=a.p_window, no_pages=a.no_pages, seed=0, measure_timings=True)
    for t in todo:
        t["settings"] = settings
    print(f"fits: {len(todo)} to do ({len(done)} done before; {len(cand)} periodogram candidates; "
          f"{sum(t['model'] == 'physical' for t in todo)} physical, {sum(t['model'] == 'kepler' for t in todo)} Keplerian)")

    def on_result(task, res):
        r = res["row"]
        fits.append(r)
        if r["status"] == "ok" and r.get("model") == "kepler":
            print(f"  {r['key']}: Keplerian, P2 {r['P']:.1f} d, e {r['e']:.2f}, "
                  f"ΔBIC {r['dBIC']:.0f}{'' if r['converged'] else ' (not converged)'}")
        elif r["status"] == "ok":
            print(f"  {r['key']}: P2 {r['P']:.1f} d, e {r['e']:.2f}, i {r['i_deg']:.0f}, M3 {r['M3']:.2f} Msun, "
                  f"ΔBIC {r['dBIC']:.0f}{'' if r['converged'] else ' (not converged)'}")
        else:
            print(f"  {r['key']}: failed ({r['note']})")
        write_rows(fits, out / "fits.csv")

    def on_failure(task, why):
        fits.append(dict(key=task["key"], eb_id=task["eb_id"], status="failed", note=str(why)))

    if a.workers > 1 and len(todo) > 1:
        run_pool(fit_task, todo, workers=a.workers, stall_timeout=a.stall_minutes * 60, on_result=on_result,
                 on_failure=on_failure)
    else:
        for t in todo:
            on_result(t, fit_task(t))
    write_rows(fits, out / "fits.csv")
    return fits


# ------------------------------------------------------------------ figures and report

def figures(rows, fits, a, out):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    figs = []
    ok = [r for r in rows if str(r.get("status")) == "ok"]
    cand = {str(r["eb_id"]) for r in candidates(rows, a)}
    sig = {str(r["eb_id"]) for r in significant(rows, a)}
    if ok:
        g = np.array([_f(r.get("gmag")) for r in ok]); f = np.array([_f(r.get("log10_fap")) for r in ok])
        c = np.array([str(r["eb_id"]) in cand for r in ok])
        s_ = np.array([str(r["eb_id"]) in sig for r in ok]) & ~c
        m = np.isfinite(g) & np.isfinite(f)
        if m.sum() >= 2:
            fig, ax = new_figure()
            n_ = m & ~c & ~s_
            ax.scatter(g[n_], np.clip(f[n_], -30, 0), s=5, color=LIGHT, lw=0, label="Not significant")
            ax.scatter(g[m & s_], np.clip(f[m & s_], -30, 0), s=6, color=MUTED, lw=0,
                       label="Significant, not fitted (flag or tier)")
            ax.scatter(g[m & c], np.clip(f[m & c], -30, 0), s=10, color=ACCENT, lw=0, label="Candidate")
            ax.axhline(a.fap, color=LIGHT, lw=0.8, ls="--")
            ax.set_xlabel(r"$G$ (mag)"); ax.set_ylabel(r"log$_{10}$ FAP of the best joint peak")
            ax.legend(loc="lower left")
            figs.append(save(fig, out / "figures" / "fap_vs_gmag"))
        # what each data set contributes at the best peak: detections only one data set could not make
        dt = np.array([_f(r.get("dchi2_timing")) for r in ok]); da = np.array([_f(r.get("dchi2_astrometry")) for r in ok])
        m = np.isfinite(dt) & np.isfinite(da)
        if m.sum() >= 2:
            fig, ax = new_figure()
            ax.scatter(np.clip(da[m & ~c], 0.1, None), np.clip(dt[m & ~c], 0.1, None), s=5, color=MUTED, lw=0)
            tA = np.array([r.get("tier") == "A" for r in ok])
            ax.scatter(np.clip(da[m & c & ~tA], 0.1, None), np.clip(dt[m & c & ~tA], 0.1, None), s=10, color=ACCENT2,
                       lw=0, label="Candidate, one data set")
            ax.scatter(np.clip(da[m & c & tA], 0.1, None), np.clip(dt[m & c & tA], 0.1, None), s=10, color=ACCENT, lw=0,
                       label="Candidate, tier A")
            ax.set_xscale("log"); ax.set_yscale("log")
            ax.set_xlabel(r"$\Delta\chi^2$ from Gaia astrometry"); ax.set_ylabel(r"$\Delta\chi^2$ from TESS eclipse times")
            ax.legend(loc="upper left")
            figs.append(save(fig, out / "figures" / "contributions"))
        gp = np.array([_f(r.get("gaia_P2")) for r in ok]); bp = np.array([_f(r.get("P")) for r in ok])
        m = np.isfinite(gp) & np.isfinite(bp)
        if m.sum() >= 1:
            fig, ax = new_figure()
            lo, hi = np.nanmin(np.r_[gp[m], bp[m]]) / 1.5, np.nanmax(np.r_[gp[m], bp[m]]) * 1.5
            ax.plot([lo, hi], [lo, hi], color=LIGHT, lw=0.8)
            rec = np.array([_f(r.get("gaia_peak_rank")) > 0 for r in ok])
            ax.scatter(gp[m & ~rec], bp[m & ~rec], s=8, color=MUTED, lw=0, label="Not among the top peaks")
            ax.scatter(gp[m & rec], bp[m & rec], s=10, color=ACCENT, lw=0, label="Recovered (top 3, 5%)")
            ax.set_xscale("log"); ax.set_yscale("log")
            ax.set_xlabel(r"Gaia outer period (d)"); ax.set_ylabel(r"Best joint period (d)")
            ax.legend(loc="upper left")
            figs.append(save(fig, out / "figures" / "gaia_period_recovery"))
    # only physical fits that detect an orbit (Delta BIC > 10) and measure M3 (not prior-dominated)
    fo = [r for r in fits if str(r.get("status")) == "ok" and np.isfinite(_f(r.get("M3"))) and _f(r.get("dBIC")) > 10
          and str(r.get("model", "physical")) == "physical" and "M3" not in str(r.get("prior_dominated", "") or "")]
    if fo:
        P = np.array([_f(r["P"]) for r in fo]); M = np.array([_f(r["M3"]) for r in fo])
        lo = np.array([_f(r["M3_lo"]) for r in fo]); hi = np.array([_f(r["M3_hi"]) for r in fo])
        gstart = np.array([str(r.get("start")) == "gaia" for r in fo])
        fig, ax = new_figure()
        for m, col, lab in ((~gstart, ACCENT, "Joint search"), (gstart, INK, "Gaia orbit")):
            if m.any():
                ax.errorbar(P[m], M[m], [M[m] - lo[m], hi[m] - M[m]], fmt="o", ms=3, color=col, elinewidth=0.6,
                            capsize=0, label=lab)
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlabel(r"$P_2$ (d)"); ax.set_ylabel(r"$M_3$ (M$_\odot$)")
        ax.legend(loc="upper left")
        figs.append(save(fig, out / "figures" / "m3_vs_p2"))
        im = np.array([_f(r.get("i_m_deg")) for r in fo])
        im = np.sort(im[np.isfinite(im)])
        if len(im) >= 2:
            fig, ax = new_figure()
            ax.step(im, np.arange(1, len(im) + 1) / len(im), where="post", color=INK)
            x = np.linspace(0, 90, 200)
            ax.plot(x, 1 - np.cos(np.radians(x)), color=MUTED, lw=0.8, ls="--", label="Isotropic")
            ax.set_xlabel(r"Mutual inclination (°)"); ax.set_ylabel("Cumulative fraction")
            ax.legend(loc="upper left")
            figs.append(save(fig, out / "figures" / "mutual_inclination_cdf"))
    return figs


def report(rows, fits, counts, ast_lines, gaia, a):
    ok = [r for r in rows if str(r.get("status")) == "ok"]
    few = [r for r in rows if str(r.get("status")) == "too_few_datasets"]
    failed = [r for r in rows if str(r.get("status")) == "failed"]
    cand = candidates(rows, a)
    sig = significant(rows, a)
    L = [f"# Joint search for outer orbits: TESS eclipse times + Gaia epoch astrometry + Gaia epoch RVs ({a.name})", "",
         "Step 20 (scripts/20_joint_search.py; model in src/ebatlas/joint_fit.py). The three data sets share one outer "
         "orbit; no Gaia orbit is needed to find one.", "",
         "## Inputs", "",
         f"- Catalog EBs: {counts.get('catalog', '–')}; with a DR4 source: {counts.get('with_dr4', '–')}; "
         f"off-target hosts left out: {counts.get('off_target', '–')}; ephemerides: {counts.get('refit', '–')}",
         f"- With TESS light curves or eclipse times: {counts.get('tess', '–')}; with epoch astrometry: "
         f"{counts.get('astrometry', '–')}; with epoch RVs: {counts.get('rv', '–')}",
         f"- Searched (at least {a.min_datasets} usable data sets): {len(ok)}; too few data sets: {len(few)}; failed: {len(failed)}",
         f"- Settings: P2 from max({a.p_min_ratio:g} P1, {a.p_min_days:g} d) to {a.p_max:g} d, oversampling {a.oversample:g}; "
         f"candidates at log10 FAP <= {a.fap:g} and empirical FAP <= {a.null_max:g} ({a.n_null} null data sets); "
         f"light prior '{a.light}'; model '{a.model}'; sampler {a.walkers} walkers x {a.steps_a} steps (physical) / "
         f"{a.steps} steps (Keplerian); tiers fitted: {' '.join(a.tiers)}", ""]
    L += list(ast_lines) + [""]
    if ok:
        dsets = {}
        for r in ok:
            dsets[r.get("datasets", "")] = dsets.get(r.get("datasets", ""), 0) + 1
        L.append("Data-set combinations searched: " + "; ".join(f"{k} {v}" for k, v in sorted(dsets.items(), key=lambda x: -x[1])))
        src = {}
        for r in ok:
            s_ = str(r.get("timing_source", "") or "none")
            src[s_] = src.get(s_, 0) + 1
        L.append("Eclipse times from: " + "; ".join(f"{k} {v}" for k, v in src.items()))
        L.append("")
    from ebatlas.joint_tasks import TIERS
    unblocked = [r for r in sig if not blocked(r)]
    L += ["## Search", "",
          f"Significant joint peaks: {len(sig)} EBs; {len(sig) - len(unblocked)} blocked by a flag; by tier (all "
          f"unblocked, fitted: {' '.join(a.tiers)}):", "",
          "| tier | meaning | EBs | with a Gaia outer orbit | P1 < 0.5 d | e at the grid edge |", "|---|---|---|---|---|---|"]
    for t_, meaning in TIERS.items():
        rr = [r for r in unblocked if r.get("tier") == t_]
        L.append(f"| {t_} | {meaning} | {len(rr)} | {sum(np.isfinite(_f(r.get('gaia_P2'))) for r in rr)} | "
                 f"{sum(_f(r.get('P1')) < 0.5 for r in rr)} | {sum('e_grid_edge' in str(r.get('flags', '')) for r in rr)} |")
    L += ["", f"Candidates (fitted tiers): {len(cand)} EBs. 'Alone' is each data set's own false-alarm probability at the "
          "joint period (same number of trials); a candidate that no data set finds alone is one only the joint search "
          "could make. Tier-T rows are listed too, marked, though not fitted unless asked.", ""]
    listed = [r for r in unblocked if r.get("tier") in TIERS]
    if listed:
        L += ["| eb_id | tier | P1 (d) | P2 (d) | e | data sets | log10 FAP | alone: timing / astrometry / RV | empirical FAP | flags | Gaia P2 (d) |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(listed, key=lambda r: (r.get("tier"), _f(r["log10_fap"]))):
            al = " / ".join(f"{_f(r.get(f'log10_fap_{k}')):.1f}" if np.isfinite(_f(r.get(f'log10_fap_{k}'))) else "–" for k in J.KINDS)
            L.append(f"| {r['eb_id']} | {r.get('tier')} | {_f(r['P1']):.4f} | {_f(r['P']):.1f} | {_f(r['e']):.1f} | "
                     f"{r.get('datasets', '')} | {_f(r['log10_fap']):.1f} | {al} | {_f(r.get('null_fap')):.3f} | "
                     f"{_txt(r.get('flags'))} | {_fmt(r.get('gaia_P2'), '{:.1f}')} |")
        joint_only = [r for r in cand if all(not _f(r.get(f"log10_fap_{k}")) <= a.fap for k in J.KINDS)]
        L += ["", f"Found only jointly (no data set alone reaches log10 FAP {a.fap:g}): {len(joint_only)}"
              + (": " + ", ".join(str(r["eb_id"]) for r in joint_only) if joint_only else ""), ""]
    flagged = [r for r in sig if str(r.get("flags", "") or "")]
    if flagged:
        fl = {}
        for r in flagged:
            for f in str(r["flags"]).split(";"):
                fl[f] = fl.get(f, 0) + 1
        L += ["Significant peaks with flags (blocking ones are not fitted): " + "; ".join(f"{k} {v}" for k, v in fl.items()), ""]
    wg = [r for r in ok if np.isfinite(_f(r.get("gaia_P2")))]
    if wg:
        rec = [r for r in wg if _f(r.get("gaia_peak_rank")) > 0]
        L += ["### Gaia outer orbits (step 13) in the search", "",
              f"{len(wg)} searched EBs have a Gaia outer orbit; for {len(rec)} one of the three best joint peaks is within 5% "
              "of Gaia's period. By step 13 class and step 16 verdict:", "",
              "| class / verdict | EBs | recovered |", "|---|---|---|"]
        groups = {}
        for r in wg:
            g = gaia.get(str(r["eb_id"]), {})
            k = f"{g.get('triple_class', '?')} / {g.get('verdict', '') or 'not vetted'}"
            groups.setdefault(k, [0, 0])
            groups[k][0] += 1
            groups[k][1] += int(_f(r.get("gaia_peak_rank")) > 0)
        for k, (n, m) in sorted(groups.items(), key=lambda x: -x[1][0]):
            L.append(f"| {k} | {n} | {m} |")
        L.append("")
    fo_all = [r for r in fits if str(r.get("status")) == "ok"]
    ff = [r for r in fits if str(r.get("status")) == "failed"]
    fk = [r for r in fo_all if str(r.get("model", "")) == "kepler"]
    fo = [r for r in fo_all if str(r.get("model", "physical")) != "kepler"]
    L += ["## Full fits", "",
          "Two models (`--model auto`): the physical one (one orbit, M3 and the light share) when the Gaia astrometry and "
          "a line-of-sight scale (the eclipse times, or RVs of a star step 13 identified) both reach Delta chi^2 25 at the "
          "start period, since only then do the data fix M3; otherwise a Keplerian one with free amplitudes per data set, "
          "which reports only what is measured.", "",
          "| model | fits | converged (>= 20 tau, >= %d effective samples) | Delta BIC < 10 | M3 > 5 Msun | M3 prior-dominated | i prior-dominated |"
          % J.MIN_ESS, "|---|---|---|---|---|---|---|"]
    for lab, rr in (("physical", fo), ("Keplerian", fk)):
        L.append(f"| {lab} | {len(rr)} | {sum(_true(r.get('converged')) for r in rr)} | {sum(_f(r.get('dBIC')) < 10 for r in rr)} | "
                 f"{sum(_f(r.get('M3')) > 5 for r in rr) if lab == 'physical' else '–'} | "
                 f"{sum('M3' in str(r.get('prior_dominated', '') or '') for r in rr) if lab == 'physical' else '–'} | "
                 f"{sum('i' in str(r.get('prior_dominated', '') or '').split(';') for r in rr) if lab == 'physical' else '–'} |")
    L += ["", "By tier: " + "; ".join(f"{t_} {sum(1 for r in fo_all if r.get('tier') == t_)}" for t_ in ("A", "B", "T", "G")) + ".", ""]
    # clean orbits: one definition (fit_quality), counted per model, tier and whether Gaia has an outer orbit
    # an EB has a Gaia outer orbit if its periodogram row says so or a fit started at one (EBs with one data
    # set are never searched, so their rows carry no gaia_P2; the Dec 17 report counted 5 such fits as new)
    gaia_eb = ({str(r["eb_id"]) for r in rows if np.isfinite(_f(r.get("gaia_P2")))}
               | {str(r["eb_id"]) for r in fits if str(r.get("start")) == "gaia"})
    L += ["Clean orbits (`fit_quality`: converged, Delta BIC > 10, e < %.2f and not at the eccentricity limit; physical: "
          "M3 < 5 Msun and not set by the prior; Keplerian: no more than half of a data set's Delta chi^2 from one TESS "
          "sector or tenth of the Gaia span):" % E_CLEAN_MAX, "",
          "| model | tier | fits | clean | clean, EB without a Gaia outer orbit | most common reasons not clean |",
          "|---|---|---|---|---|---|"]
    for lab, rr in (("physical", fo), ("Keplerian", fk)):
        for t_ in ("A", "B", "T", "G"):
            sub = [r for r in rr if r.get("tier") == t_]
            if not sub:
                continue
            q = [fit_quality(r) for r in sub]
            cl = [r for r, w in zip(sub, q) if not w]
            reasons = {}
            for w in q:
                for x in w:
                    reasons[x] = reasons.get(x, 0) + 1
            top = ", ".join(f"{k} {v}" for k, v in sorted(reasons.items(), key=lambda x: -x[1])[:4])
            L.append(f"| {lab} | {t_} | {len(sub)} | {len(cl)} | {sum(str(r['eb_id']) not in gaia_eb for r in cl)} | {top} |")
    L.append("")
    if ff:
        why = {}
        for r in ff:
            k_ = str(r.get("note", "") or "no note")[:120]
            why.setdefault(k_, []).append(str(r.get("key", r.get("eb_id"))))
        L += ["Failed fits, by reason:", "", "| reason | fits | examples |", "|---|---|---|"]
        for k_, v in sorted(why.items(), key=lambda x: -len(x[1])):
            L.append(f"| {k_.replace('|', '/')} | {len(v)} | {', '.join(v[:4])} |")
        L.append("")
    pn = [r for r in fo if str(r.get("note", "") or "").startswith("page not drawn")]
    if pn:
        L += [f"Fits without a page (drawing failed): {len(pn)}, e.g. {pn[0]['key']}: {pn[0]['note'][:100]}", ""]
    L += ["## Fit table: physical model", "",
          f"{len(fo)} fitted ({len(ff)} failed in all). Medians with 16-84% ranges; quantities in 'prior-dominated' are the "
          "prior handed back (posterior at least half as wide as the prior), not measurements. "
          "Omega is the light centre's ascending node (0-360 deg when eclipse times or RVs fix the line of sight; "
          "'node resolved' is the share of samples on the preferred side). 'follows third' is the share of samples in "
          "which the light centre follows the third star (beta > M3/M): no data here decide it, the prior does. "
          "Delta chi^2 per data set is the improvement over no outer orbit, in units of its fitted error scale.", ""]
    if fo:
        L += ["| fit | tier | P2 (d) | e | i (°) | Omega (°) | node resolved | M3 (Msun) | beta | follows third | light time (s) | "
              "a0 (mas) | K12 (km/s) | ΔBIC | Δχ² timing / astrometry / RV | i_m (°) | prior-dominated | flags | ESS | converged | quality |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        flags_of = {str(r["eb_id"]): str(r.get("flags", "") or "") for r in rows}
        rng = lambda r, k, f="{:.2f}": (f"{f.format(_f(r[k]))} [{f.format(_f(r[k + '_lo']))}, {f.format(_f(r[k + '_hi']))}]"
                                        if np.isfinite(_f(r.get(k))) else "–")
        for r in sorted(fo, key=lambda r: -_f(r.get("dBIC"))):
            dd = " / ".join(f"{_f(r.get(f'{k}_dchi2')):.0f}" if np.isfinite(_f(r.get(f'{k}_dchi2'))) else "–" for k in J.KINDS)
            L.append(f"| {r['key']} | {r.get('tier', '')} | {rng(r, 'P', '{:.1f}')} | {rng(r, 'e')} | {rng(r, 'i_deg', '{:.0f}')} | "
                     f"{rng(r, 'Omega_deg', '{:.0f}')} | {_f(r.get('node_resolved_frac')):.2f} | {rng(r, 'M3')} | {rng(r, 'beta')} | "
                     f"{_f(r.get('branch_B_frac')):.2f} | {rng(r, 'ltte_s', '{:.0f}')} | {rng(r, 'a0_mas')} | {rng(r, 'K12', '{:.1f}')} | "
                     f"{_f(r['dBIC']):.0f} | {dd} | {rng(r, 'i_m_deg', '{:.0f}')} | {_txt(r.get('prior_dominated'))} | "
                     f"{flags_of.get(str(r['eb_id']), '')} | {_f(r.get('ess')):.0f} | {_true(r.get('converged'))} | "
                     f"{';'.join(fit_quality(r)) or 'clean'} |")
        gg = [r for r in fo if np.isfinite(_f(r.get("gaia_P2")))]
        if gg:
            L += ["", "Against Gaia's own outer orbit (where step 13 has one):", "",
                  "| fit | Gaia solution | P2 Gaia / joint (d) | e Gaia / joint | i Gaia / joint (°) | node mod 180 Gaia / joint (°) |",
                  "|---|---|---|---|---|---|"]
            for r in gg:
                L.append(f"| {r['key']} | {r.get('gaia_solution', '')} | {_f(r['gaia_P2']):.1f} / {_f(r['P']):.1f} | "
                         f"{_f(r.get('gaia_e')):.2f} / {_f(r['e']):.2f} | {_f(r.get('gaia_inc')):.0f} / {_f(r['i_deg']):.0f} | "
                         f"{_f(r.get('gaia_node')):.0f} / {_f(r.get('node_mod180_deg')):.0f} |")
    if fk:
        L += ["", "## Fit table: Keplerian model (what one data set measures)", "",
              "Only a data set with the signal (Delta chi^2 >= 25 in the fit) gives quantities: astrometry a0, i, node "
              "(mod 180) and M3 if the companion is dark (a luminous one is heavier); eclipse times the light-time "
              "amplitude and the minimum M3 (sin i = 1); RVs K and the minimum M3. M3 assumes the EB mass prior's median. "
              "Delta BIC counts the data sets with the signal (their points and amplitudes). 'one group' is the largest share "
              "of a data set's Delta chi^2 from one TESS sector or one tenth of the Gaia time span.", "",
              "| fit | tier | P2 (d) | e | a0 (mas) | i (°) | node mod 180 (°) | M3 dark (Msun) | light time (s) | M3 min (Msun) | "
              "K (km/s) | ΔBIC | Δχ² timing / astrometry / RV | one group | flags | ESS | converged | quality |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        rng = lambda r, k, f="{:.2f}": (f"{f.format(_f(r[k]))} [{f.format(_f(r[k + '_lo']))}, {f.format(_f(r[k + '_hi']))}]"
                                        if np.isfinite(_f(r.get(k))) else "–")
        flags_of = {str(r["eb_id"]): str(r.get("flags", "") or "") for r in rows}
        for r in sorted(fk, key=lambda r: -np.nan_to_num(_f(r.get("dBIC")), nan=-1e300)):
            dd = " / ".join(f"{_f(r.get(f'{k}_dchi2')):.0f}" if np.isfinite(_f(r.get(f'{k}_dchi2'))) else "–" for k in J.KINDS)
            m3min = r.get("M3_min") if np.isfinite(_f(r.get("M3_min"))) else r.get("M3_min_rv")
            L.append(f"| {r['key']} | {r.get('tier', '')} | {rng(r, 'P', '{:.1f}')} | {rng(r, 'e')} | {rng(r, 'a0_mas')} | "
                     f"{rng(r, 'i_deg', '{:.0f}')} | {rng(r, 'node_mod180_deg', '{:.0f}')} | {rng(r, 'M3_dark')} | "
                     f"{rng(r, 'ltte_s', '{:.0f}')} | {(f'{_f(m3min):.2f}' if np.isfinite(_f(m3min)) else '–')} | "
                     f"{rng(r, 'K_kms', '{:.1f}')} | {_f(r['dBIC']):.0f} | {dd} | {_f(r.get('max_group_share')):.2f} | "
                     f"{flags_of.get(str(r['eb_id']), '')} | {_f(r.get('ess')):.0f} | {_true(r.get('converged'))} | "
                     f"{';'.join(fit_quality(r)) or 'clean'} |")
    L += ["", "## Notes", "",
          "- The analytic FAP assumes each data set's scaled residuals are white; TESS eclipse times carry spot noise, so the "
          "empirical FAP (residuals permuted, eclipse-time residuals kept within their sector) is the check on it.",
          "- Not modelled: the third body's dynamical pull on the eclipse times (compare step 13's dyn_etv_s with the "
          "light-time amplitude), apsidal motion, period changes beyond the quadratic term of semi-detached pairs.",
          "- Astrometric transits and RVs inside the TESS eclipses are left out (--keep-eclipse-points keeps them).",
          "- beta and the branch it picks (light centre following the EB or the third star) are set by the prior "
          "(--light ms / ms-upper / free / dark), not by these data; M3 is not affected when the eclipse times or RVs measure "
          "the EB's motion. Under 'ms' a companion above 1.6 Msun must shine like a main-sequence star (within a factor 3), "
          "one below 1.2 Msun may be dark, and the floor on its light share rises linearly in between.",
          "- Flags not blocking a fit: beyond_gaia_baseline (P2 > 1900 d: Gaia sees an arc, slow period changes mimic "
          "such orbits), gaia_acceleration (Gaia gave the source an acceleration solution), alias_ambiguous (a distinct "
          "second joint peak, at least a peak width away, within Delta chi^2 10 of the best), e_grid_edge, longer_than_data.",
          ""]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--catalog"); ap.add_argument("--refit", help="graded refit (default data/<name>/refit_graded.csv); 'none': catalog")
    ap.add_argument("--dr4-xmatch"); ap.add_argument("--dr3-xmatch")
    ap.add_argument("--astrometry", help="default data/<name>/mirror/epoch_astrometry.parquet")
    ap.add_argument("--astrometry-level", choices=("transit", "ccd"), default="transit")
    ap.add_argument("--no-k", action="store_true", help="do not scale the per-transit errors by k(G, BP-RP)")
    ap.add_argument("--tess-cache", default=SHARED["tess_cache"])
    ap.add_argument("--rv-cache", default=SHARED["rv_cache"])
    ap.add_argument("--bary", choices=("add", "none"), default="add", help="RV times (as step 12 decided)")
    ap.add_argument("--stage", choices=("all", "search", "fit", "report"), default="all")
    ap.add_argument("--eb", nargs="*", help="these EBs only (and redo them)")
    ap.add_argument("--limit", type=int, help="search at most this many new EBs")
    ap.add_argument("--use", nargs="+", choices=J.KINDS, default=list(J.KINDS), help="data sets to use")
    ap.add_argument("--min-datasets", type=int, default=2, help="EBs with fewer usable data sets are not searched")
    ap.add_argument("--p-min-ratio", type=float, default=5.0)
    ap.add_argument("--p-min-days", type=float, default=1.0)
    ap.add_argument("--p-max", type=float, default=3000.0)
    ap.add_argument("--oversample", type=float, default=5.0)
    ap.add_argument("--fap", type=float, default=-3.0, help="log10 FAP a joint peak must reach to be fitted")
    ap.add_argument("--n-null", type=int, default=50, help="null data sets for the empirical FAP of passing peaks (0: off)")
    ap.add_argument("--null-max", type=float, default=0.05, help="largest empirical FAP for a candidate")
    ap.add_argument("--with-gaia-orbits", action="store_true", help="also fit every Gaia outer orbit (step 13)")
    ap.add_argument("--light", choices=("ms", "ms-upper", "free", "dark"), default="ms",
                    help="third body's share of the G light: main-sequence bounds, a companion > 1.6 Msun luminous "
                         "(default); ms-upper: the upper bound only (dark companions of any mass); free: 0-1; dark: 0")
    ap.add_argument("--model", choices=("auto", "physical", "kepler"), default="auto",
                    help="auto: the physical model when the astrometry and a line-of-sight scale (eclipse times, or "
                         "RVs of a known star) both reach Delta chi^2 25 at the start period; else the Keplerian one")
    ap.add_argument("--steps-a", type=int, default=10000, help="sampler steps for physical fits")
    ap.add_argument("--tiers", nargs="+", choices=("A", "B", "T"), default=["A", "B"],
                    help="candidate tiers to fit (T: eclipse times alone)")
    ap.add_argument("--redo-morph", nargs="+", help="redo the search for EBs of these morphology classes "
                    "(e.g. overcontact ellipsoidal after the Dec 14 timing-model change)")
    ap.add_argument("--steps", type=int, default=5000)
    ap.add_argument("--walkers", type=int, default=32)
    ap.add_argument("--p-window", type=float, default=1.3,
                    help="largest period window (start P / w to start P x w); the window is +-1.5 periodogram-peak widths "
                         "(dP/P = 1.5 P/span), at least 1%%, at most this")
    ap.add_argument("--keep-eclipse-points", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--stall-minutes", type=float, default=30.0)
    ap.add_argument("--redo", action="store_true")
    ap.add_argument("--no-pages", action="store_true")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded", dr4_xmatch="dr4_xmatch",
                          dr3_xmatch="dr3_xmatch")
    if a.astrometry is None:
        a.astrometry = str(Path(paths.data_dir) / "mirror" / "epoch_astrometry.parquet")
    out = Path(a.atlas) / "joint"
    out.mkdir(parents=True, exist_ok=True)
    tasks, counts, ast, gaia = build_tasks(a, paths, set(a.eb) if a.eb else None)
    print(f"{len(tasks)} EBs with at least one data set ({counts['astrometry']} with epoch astrometry, {counts['rv']} with "
          f"epoch RVs, {counts['tess']} with TESS data); epoch astrometry: "
          f"{'level ' + a.astrometry_level if ast.available else 'not found (' + a.astrometry + ')'}")
    rows = read_rows(out / "periodogram.csv")
    if a.stage in ("all", "search"):
        rows = run_search(a, tasks, out)
    classify_rows(rows, read_rows(out / "peaks.csv"), tasks)
    if rows:          # the current flags, tiers, alias ratio and acceleration flag, for anyone reading the CSV
        write_rows(rows, out / "periodogram.csv")
    fits = read_rows(out / "fits.csv")
    if a.stage in ("all", "fit"):
        fits = run_fits(a, tasks, rows, out)
    figures(rows, fits, a, out)
    rep = report(rows, fits, counts, ast.summary(), gaia, a)
    (out / "joint_report.md").write_text(rep)
    print(rep)
    print(f"-> {out}/")


if __name__ == "__main__":
    main()
