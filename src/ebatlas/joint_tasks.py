"""The per-EB work of step 20 (scripts/20_joint_search.py), run in worker processes (ebatlas.pool).

search_task(task)   one EB: its three data sets (TESS eclipse times, Gaia epoch astrometry, Gaia epoch RVs),
                    the joint periodogram, its best peaks, flags, the empirical false-alarm test for peaks
                    that pass the analytic one; saves the periodogram (periodograms/<eb_id>.npz) when it
                    is worth a page.
fit_task(task)      one candidate: the physical model (ebatlas.joint_fit.JointModel) from the periodogram's
                    or Gaia's orbit, optimised and sampled; saves chains/<key>.npz and draws
                    pages/<key>.png (six panels) and pages/<key>_posterior.png.

A task is a plain dict (picklable; built by the script): eb_id, tic_id, dr4_source_id, gmag, morph_class,
eph (Ephemeris fields), obs (along-scan data as a dict of arrays, or None), rv (dict t, rv, err, or None),
paths (tess_cache, timing_dirs, timing_save_dir, out), settings, gaia (the Gaia outer orbit, or None),
m12, m12_sig, m12_source; fit tasks also start (dict P, e, tp, kind 'periodogram' or 'gaia') and key.

Eclipse times: step 16's per-eclipse file if there is one (atlas/<name>/tertiary_vetting/timings/), else
step 20's own (atlas/<name>/joint/timings/), else measured here from cache/tess with step 16's code
(ebatlas.tertiary_vetting.eclipse_timings) and saved for the next run. Overcontact pairs are timed on the
mean of each primary and secondary; semi-detached, overcontact and ellipsoidal pairs get a quadratic term
in their eclipse times (mass transfer and slow period changes; overcontact and ellipsoidal since Dec 14,
2026, after the first TEBC run found hundreds of timing-only 'orbits' among short-period pairs); ellipsoidal
pairs get a free-phase inner wobble.

Candidate tiers (`tier`), from each data set's own false-alarm probability at the joint period:
  A  at least two data sets each reach log10 FAP <= -1.3 (p < 0.05) on their own: independent agreement;
  B  one data set, Gaia astrometry or Gaia RVs (white-noise-like data: what Gaia's own orbit search uses);
  T  one data set, TESS eclipse times alone: spot noise, period changes and apsidal motion also make
     long-period eclipse-time variations, so these are not fitted unless asked (--tiers A B T). Astrometric transits and RVs inside the TESS eclipses are left out
(the light centre jumps there if a neighbour adds light; line profiles are distorted).
"""
from __future__ import annotations

import math
import traceback
from pathlib import Path

import numpy as np

from . import joint_fit as J

STATUS = ("ok", "too_few_datasets", "failed")


def _ephemeris(d):
    from .ephemeris import Ephemeris
    return Ephemeris(**d)


def _finite(x):
    return x is not None and np.isfinite(x)


def load_timings(eb, tic, eph, tess_cache, search_dirs, save_dir, measure=True):
    """Per-eclipse times of one EB. Returns (dict E, T, err, kind, sector or None, source, eph, lc)."""
    from astropy.table import Table
    lc = None
    need_lc = not (_finite(eph.primary_width))
    for d in search_dirs:
        f = Path(d) / f"{eb}_eclipse_timings.csv"
        if f.exists():
            t = Table.read(f, format="ascii.csv")
            tim = {k: np.asarray(t[k]) for k in t.colnames}
            if need_lc:
                eph, lc = _with_widths(eph, tic, tess_cache)
            return tim, f"file {f.parent.parent.name}/{f.parent.name}", eph, lc
    if not measure:
        return None, "none", eph, None
    from .tess import NotDownloaded, fetch_tess_lc
    try:
        lc = fetch_tess_lc(tic, cache_dir=tess_cache, offline=True)
    except (NotDownloaded, FileNotFoundError, OSError):
        return None, "no TESS light curve in the cache", eph, None
    tt, ff = np.asarray(lc.t, float), np.asarray(lc.flux, float)
    if not _finite(eph.primary_width):
        eph = _measure_widths(eph, tt, ff)
    if not _finite(eph.primary_width):
        return None, "eclipse widths unknown", eph, lc
    from .templates import tess_template
    from .tertiary_vetting import eclipse_timings
    tim = eclipse_timings(eph, tt, ff, lc.sector, lc.exptime, template=tess_template(eph, tt, ff))
    if save_dir and len(tim["T"]):
        Path(save_dir).mkdir(parents=True, exist_ok=True)
        Table({k: tim[k] for k in tim}).write(Path(save_dir) / f"{eb}_eclipse_timings.csv", format="ascii.csv",
                                             overwrite=True)
    return tim, "measured", eph, lc


def _measure_widths(eph, t, f):
    from .eclipses import measure_eclipses
    from .ephemeris_fit import _with_geometry
    try:
        return _with_geometry(eph, measure_eclipses(eph, t, f))
    except Exception:
        return eph


def _with_widths(eph, tic, tess_cache):
    from .tess import NotDownloaded, fetch_tess_lc
    try:
        lc = fetch_tess_lc(tic, cache_dir=tess_cache, offline=True)
    except (NotDownloaded, FileNotFoundError, OSError):
        return eph, None
    return _measure_widths(eph, np.asarray(lc.t, float), np.asarray(lc.flux, float)), lc


def assemble(task):
    """(blocks, eph, info): the data sets of one EB, ready for ebatlas.joint_fit."""
    from .orbits import in_eclipse
    from .tertiary_vetting import mean_pairs
    s, paths = task["settings"], task["paths"]
    use = s.get("use", J.KINDS)
    eph = _ephemeris(task["eph"])
    morph = task.get("morph_class", "unknown")
    info = dict(timing_source="", n_eclipses=0, n_ast_in_eclipse=0, n_rv_in_eclipse=0)
    timing = None
    if "timing" in use:
        timing, info["timing_source"], eph, _ = load_timings(task["eb_id"], task["tic_id"], eph, paths["tess_cache"],
                                                             paths["timing_dirs"], paths["timing_save_dir"],
                                                             measure=s.get("measure_timings", True))
        if timing is not None and len(timing.get("T", [])):
            info["n_eclipses"] = int(len(timing["T"]))
            if morph == "overcontact":
                E, T, err, kind = mean_pairs(timing["E"], timing["T"], timing["err"], timing["kind"],
                                             secondary_phase=eph.secondary_phase)
                timing = dict(E=E, T=T, err=err, kind=kind)
    widths = (eph.primary_width, eph.secondary_phase, eph.secondary_width)
    have_w = _finite(eph.primary_width)
    pw = lambda x: x if _finite(x) else np.nan
    obs = None
    if task.get("obs") is not None and "astrometry" in use:
        obs = {k: np.asarray(v) for k, v in task["obs"].items()}
        if have_w and not s.get("keep_eclipse_points", False):
            from .tertiary_vetting import btjd_of_obs
            m = in_eclipse(btjd_of_obs(obs), eph.period, eph.t0, pw(widths[0]), widths[1], pw(widths[2]))
            info["n_ast_in_eclipse"] = int(m.sum())
            obs = {k: v[~m] for k, v in obs.items()}
    rv = None
    if task.get("rv") is not None and "rv" in use:
        rv = {k: np.asarray(v) for k, v in task["rv"].items()}
        if have_w and not s.get("keep_eclipse_points", False):
            m = in_eclipse(rv["t"], eph.period, eph.t0, pw(widths[0]), widths[1], pw(widths[2]))
            info["n_rv_in_eclipse"] = int(m.sum())
            rv = {k: v[~m] for k, v in rv.items()}
    blocks = J.make_blocks(timing, obs, rv, eph.period, eph.t0,
                           quadratic=morph in ("semidetached", "overcontact", "ellipsoidal"),
                           free_phase=morph == "ellipsoidal", use=use)
    return blocks, eph, info


E_GRID_MAX = 0.8                      # the largest eccentricity of refine_peak's grid
P1_HARMONIC_MAX_N = 10                # P2 within P1_HARMONIC_TOL of n P1 for n <= this
P1_HARMONIC_TOL = 0.005


GAIA_BASELINE_D = 1900.0               # DR4 epoch astrometry spans ~5.3 yr: longer orbits are arcs
ALIAS_DJ = 10.0                       # a distinct second joint peak within this Delta chi^2 of the best: ambiguous
                                      # (Dec 15, 2026: a height ratio >= 0.8 flagged 836 of 1,296 peaks, strong signals
                                      # whose sidelobes were thousands of Delta chi^2 lower)


def peak_flags(P, P1, dominant, span_d, e=np.nan, gaia_acceleration=False, alias_dJ=np.nan):
    """Reasons to distrust a peak: Gaia scanning-law aliases (when astrometry dominates), TESS orbit /
    sector periods (when eclipse times dominate), a low harmonic of P1 (P2 within 0.5% of n P1, n <= 10),
    longer than the data, e at the edge of the search grid (often a sign that no Keplerian orbit fits),
    longer than the DR4 astrometric baseline (Gaia sees an arc; slow period changes mimic such orbits), a
    source Gaia solved with an acceleration solution (nss_acceleration_astro: a long-period companion Gaia
    saw as curvature), a distinct second joint peak (at least a peak width away) within
    ALIAS_DJ of the best in Delta chi^2 (alias_ambiguous). Only the first three block.
    Before Dec 14, 2026 the harmonic test's tolerance grew with n (1% of n), so it flagged 35% of all trial
    periods at P2/P1 = 10-25 and 75% at 25-50, blocking compact triples."""
    from .triples import near_alias
    f = []
    if dominant == "astrometry" and near_alias(P):
        f.append("gaia_scan_alias")
    if dominant == "timing" and any(abs(P / x - 1) < 0.03 or abs(P / (2 * x) - 1) < 0.03 for x in J.TESS_SYSTEMATICS_D):
        f.append("tess_systematics")
    n = round(P / P1)
    if 1 <= n <= P1_HARMONIC_MAX_N and abs(P / (n * P1) - 1) < P1_HARMONIC_TOL:
        f.append("p1_harmonic")
    if P > span_d:
        f.append("longer_than_data")
    if np.isfinite(e) and e >= E_GRID_MAX - 1e-9:
        f.append("e_grid_edge")
    if P > GAIA_BASELINE_D:
        f.append("beyond_gaia_baseline")
    if gaia_acceleration:
        f.append("gaia_acceleration")
    if np.isfinite(alias_dJ) and alias_dJ < ALIAS_DJ:
        f.append("alias_ambiguous")
    return f


BLOCKING = ("gaia_scan_alias", "tess_systematics", "p1_harmonic")
TIERS = {"A": "two or more data sets each significant alone (p < 0.05)",
         "B": "one data set: Gaia astrometry or Gaia RVs",
         "T": "one data set: TESS eclipse times"}
ALONE_P = -1.3                        # log10 FAP a data set must reach on its own to count for tier A


def tier(row):
    """Candidate tier of a periodogram row (dict with log10_fap_timing / _astrometry / _rv)."""
    sig = [k for k in J.KINDS if _finite(_num(row.get(f"log10_fap_{k}"))) and _num(row.get(f"log10_fap_{k}")) <= ALONE_P]
    if len(sig) >= 2:
        return "A"
    if sig == ["timing"]:
        return "T"
    if sig:
        return "B"
    dom = str(row.get("dominant", ""))                      # none alone at p < 0.05: go by the dominant set
    return "T" if dom == "timing" else "B"


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def search_task(task):
    """Joint periodogram of one EB. Returns dict(row, peaks)."""
    eb = task["eb_id"]
    s = task["settings"]
    row = dict(eb_id=eb, tic_id=task["tic_id"], dr4_source_id=task.get("dr4_source_id", 0), gmag=task.get("gmag", np.nan),
               morph_class=task.get("morph_class", ""), P1=task["eph"]["period"], status="failed", note="")
    try:
        blocks, eph, info = assemble(task)
        row.update(info)
        for k in J.KINDS:
            row[f"n_{k}"] = blocks[k].n if k in blocks else 0
        row["datasets"] = "+".join(k for k in J.KINDS if k in blocks)
        if len(blocks) < s.get("min_datasets", 2):
            row.update(status="too_few_datasets", note=f"usable data sets: {row['datasets'] or 'none'}")
            return dict(row=row, peaks=[])
        P1 = eph.period
        p_min = max(s["p_min_ratio"] * P1, s["p_min_days"])
        res = J.search(blocks, p_min, s["p_max"], oversample=s["oversample"], n_peaks=s.get("n_peaks", 3))
        row.update(status="ok", p_min=p_min, p_max=s["p_max"], n_freq=len(res["freqs"]), span_d=res["span"])
        for k in J.KINDS:
            row[f"scale_{k}"] = res["scales"].get(k, np.nan)
        peaks = []
        for r, pk in enumerate(res["peaks"]):
            ref = pk["refined"]
            dom = max(pk["dchi2_circ"], key=pk["dchi2_circ"].get)
            fl = peak_flags(ref["P"], P1, dom, res["span"], ref["e"])
            d = dict(eb_id=eb, rank=r + 1, P_circ=pk["P_circ"], J_circ=pk["J_circ"], log10_fap=pk["log10_fap"],
                     P=ref["P"], e=ref["e"], tp=ref["tp"], J=ref["J"], dominant=dom, flags=";".join(fl))
            for k in J.KINDS:
                d[f"dchi2_{k}"] = pk["dchi2_circ"].get(k, np.nan)
                d[f"log10_fap_{k}"] = pk["log10_fap_alone"].get(k, np.nan)
            peaks.append(d)
        best = peaks[0] if peaks else {}
        for k in ("P", "e", "tp", "P_circ", "J_circ", "log10_fap", "dominant", "flags"):
            row[k] = best.get(k, np.nan)
        for k in J.KINDS:
            row[f"dchi2_{k}"] = best.get(f"dchi2_{k}", np.nan)
            row[f"log10_fap_{k}"] = best.get(f"log10_fap_{k}", np.nan)
        row["n_null"], row["null_fap"] = 0, np.nan
        passes = peaks and best["log10_fap"] <= s["fap"]
        if passes and s.get("n_null", 0) > 0:
            fap, n = J.null_fap(blocks, p_min, s["p_max"], res["scales"], n=s["n_null"], seed=s.get("seed", 0))
            row["null_fap"], row["n_null"] = fap, n
        gaia = task.get("gaia")
        row["gaia_P2"] = gaia["P"] if gaia else np.nan
        if gaia and peaks:
            near = [p for p in peaks if abs(p["P"] / gaia["P"] - 1) < 0.05]
            row["gaia_peak_rank"] = near[0]["rank"] if near else 0
        else:
            row["gaia_peak_rank"] = np.nan
        save = passes or gaia is not None or s.get("save_all_periodograms", False)
        if save:
            out = Path(task["paths"]["out"]) / "periodograms"
            out.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(out / f"{eb}.npz", freqs=res["freqs"].astype(np.float64),
                                **{f"d_{k}": (res["dchi2"][k] / res["scales"][k] ** 2).astype(np.float32) for k in blocks},
                                J=res["J"].astype(np.float32), fap_threshold=s["fap"], n_eff=res["n_eff"], dof=res["dof"])
        return dict(row=row, peaks=peaks)
    except Exception as ex:
        row.update(status="failed", note=f"{type(ex).__name__}: {ex}")
        row["traceback"] = traceback.format_exc(limit=3)
        return dict(row=row, peaks=[])


# ------------------------------------------------------------------ the full fit

def fit_task(task):
    """Physical fit of one candidate. Returns dict(row)."""
    eb, key = task["eb_id"], task["key"]
    s, st = task["settings"], task["start"]
    row = dict(key=key, eb_id=eb, start=st["kind"], dr4_source_id=task.get("dr4_source_id", 0), gmag=task.get("gmag", np.nan),
               morph_class=task.get("morph_class", ""), P1=task["eph"]["period"], m12_prior=task["m12"],
               m12_source=task.get("m12_source", ""), rv_star=task.get("rv_star", "free"), light=s["light"],
               tier=task.get("tier", ""), model_basis=task.get("model_basis", ""), status="failed", note="")
    try:
        blocks, eph, info = assemble(task)
        row["datasets"] = "+".join(k for k in J.KINDS if k in blocks)
        if not blocks:
            row["note"] = "no usable data"
            return dict(row=row)
        P0 = st["P"]
        t_lo, t_hi = J.time_span(blocks)
        fac = window_factor(P0, t_hi - t_lo, s.get("p_window", 1.3))
        row["p_window"] = fac
        steps = task.get("steps", s["steps"])
        ref = dict(P=P0, e=st.get("e", 0.0), tp=st["tp"], inc_deg=st.get("inc_deg", np.nan),
                   node_deg=st.get("node_deg", np.nan), omega_deg=st.get("omega_deg", np.nan))
        if task.get("model", "physical") == "kepler":
            model = J.KeplerModel(blocks, task["m12"], P_range=(P0 / fac, P0 * fac))
            r, der, post, best = J.fit_kepler(model, J.kepler_starts(model, ref), n_walkers=s["walkers"],
                                              n_steps=steps, seed=s.get("seed", 0))
        else:
            model = J.JointModel(blocks, task["m12"], task.get("m12_sig", 0.2), P_range=(P0 / fac, P0 * fac),
                                 rv_star=task.get("rv_star", "free"), light=s["light"], P1=eph.period)
            ref["amps"], _ = J.amplitudes_at(blocks, P0, st.get("e", 0.0), st["tp"])
            starts = J.starts_from_peak(model, ref, parallax=J.five_parameter_parallax(blocks))
            r, der, post, best = J.fit(model, starts, n_walkers=s["walkers"], n_steps=steps, seed=s.get("seed", 0))
        row.update(r)
        row["status"] = "ok"
        gaia = task.get("gaia")
        if gaia:
            row.update(gaia_P2=gaia["P"], gaia_e=gaia.get("e", np.nan), gaia_inc=gaia.get("inc_deg", np.nan),
                       gaia_node=gaia.get("node_deg", np.nan), gaia_solution=gaia.get("solution_type", ""))
        out = Path(task["paths"]["out"])
        (out / "chains").mkdir(parents=True, exist_ok=True)
        keep = post[np.random.default_rng(0).choice(len(post), size=min(5000, len(post)), replace=False)]
        np.savez_compressed(out / "chains" / f"{key}.npz", post=keep.astype(np.float32), best=best,
                            params=np.array(J.KPARAMS if r.get("model") == "kepler" else J.PARAMS),
                            **{f"der_{k}": v for k, v in der.items()})
        if r.get("model") == "kepler" and not s.get("no_pages", False):
            try:
                kepler_page(model, best, post, eb, out / "pages" / f"{key}.png")
            except Exception as ex:
                row["note"] = f"page not drawn: {type(ex).__name__}: {ex}"
        elif not s.get("no_pages", False):
            pg = out / "periodograms" / f"{eb}.npz"
            try:                                            # a page that cannot be drawn does not fail the fit
                fit_page(model, best, post, der, pg if pg.exists() else None, gaia, eb, out / "pages" / f"{key}.png")
                posterior_page(der, out / "pages" / f"{key}_posterior.png")
            except Exception as ex:
                row["note"] = f"page not drawn: {type(ex).__name__}: {ex}"
        return dict(row=row)
    except Exception as ex:
        row.update(status="failed", note=f"{type(ex).__name__}: {ex}")
        row["traceback"] = traceback.format_exc(limit=3)
        return dict(row=row)


def choose_model(dchi2, rv_star="free"):
    """Which model a candidate gets, from each data set's Delta chi^2 at its period (scaled, circular).

    'physical' only when the Gaia astrometry sees the orbit (it gives i and the sky orbit) and so does a
    line-of-sight measurement whose scale is known: the eclipse times (a12 sin i), or RVs whose star step 13
    decided ('eb' or 'tertiary'). Only then do the data fix M3 and the light share; otherwise M3 would come
    from the light prior (Dec 15, 2026: astrometry + RVs of unknown star converged 11 of 104 times, fits with
    one data set at Delta chi^2 >= 25 14 of 115). Everything else gets the Keplerian model, which reports only
    what is measured. Returns (model, basis): basis names the data sets at >= SIGNAL_DCHI2."""
    sig = [k for k in J.KINDS if _finite(_num(dchi2.get(k))) and _num(dchi2.get(k)) >= J.SIGNAL_DCHI2]
    basis = "+".join(sig) or "none"
    if "astrometry" in sig and ("timing" in sig or ("rv" in sig and rv_star in ("eb", "tertiary"))):
        return "physical", basis
    return "kepler", basis


def dchi2_at(npz_path, P, span_d):
    """Each data set's Delta chi^2 (scaled) in a saved joint periodogram, at its highest joint point within
    one peak width (1/span in frequency) of period P; {} if the file is missing or P is outside the grid."""
    path = Path(npz_path)
    if not path.exists() or not (_finite(P) and P > 0):
        return {}
    z = np.load(path)
    f = z["freqs"]
    w = 1.0 / span_d if _finite(span_d) and span_d > 0 else 0.0
    m = np.abs(f - 1.0 / P) <= w
    if not m.any():
        if 1.0 / P < f.min() - w or 1.0 / P > f.max() + w:
            return {}
        m = np.zeros(len(f), bool)
        m[int(np.argmin(np.abs(f - 1.0 / P)))] = True
    idx = np.flatnonzero(m)
    i = int(idx[np.argmax(z["J"][idx])])
    return {k: float(z[f"d_{k}"][i]) for k in J.KINDS if f"d_{k}" in z.files}


def window_factor(P0, span_d, cap=1.3, n_widths=1.5, floor=0.01):
    """The fit's period window P0 / f ... P0 x f: +- n_widths full widths of the periodogram peak (1/span in
    frequency, so dP/P = P/span), at least 1%, at most `cap`. The window was a flat +-30% before Dec 15, 2026, which let walkers sit on
    neighbouring aliases (382 of 1,291 fits spanned more than 5% in P)."""
    return float(min(cap, 1 + max(n_widths * P0 / max(span_d, 1.0), floor)))


# ------------------------------------------------------------------ pages

def model_pieces(model, th):
    """What the page draws, for one parameter vector: per data set the data with the fitted linear part
    removed (what the outer orbit must explain) and the outer orbit's model at the data."""
    p = model.unpack(th)
    sig = model.signals(p)
    out = {}
    for kind, b in model.blocks.items():
        if kind == "timing":
            lin, *_ = np.linalg.lstsq(b.base / b.err[:, None], (b.y - sig[kind]) / b.err, rcond=None)
            out[kind] = dict(t=b.t, y=b.y - b.base @ lin, model=sig[kind], err=b.err,
                             scale=math.sqrt(model.block_fit(kind, p, sig[kind])[0] / max(b.n - b.k, 1)))
        elif kind == "astrometry":
            chi2, k, ld, lin = model.block_fit(kind, p, sig[kind])
            plx = lin[2]
            base = np.delete(b.base, 2, axis=1) @ np.delete(lin, 2) + plx * b.f_al
            out[kind] = dict(t=b.t, y=b.y - base, model=plx * sig[kind], err=b.err, psi=b.psi, parallax=plx,
                             scale=math.sqrt(chi2 / max(b.n - k, 1)))
        else:
            chi2, k, ld, lin = model.block_fit(kind, p, sig[kind])
            if lin is None:
                v = sig[kind] if model.rv_star == "eb" else -(p["M12"] / p["M3"]) * sig[kind]
                lin_b, *_ = np.linalg.lstsq(b.base / b.err[:, None], (b.y - v) / b.err, rcond=None)
                out[kind] = dict(t=b.t, y=b.y - b.base @ lin_b, model=v, err=b.err, factor=1.0 if model.rv_star == "eb"
                                 else -(p["M12"] / p["M3"]), scale=math.sqrt(chi2 / max(b.n - k, 1)))
            else:
                out[kind] = dict(t=b.t, y=b.y - b.base @ lin[:-1], model=lin[-1] * sig[kind], err=b.err, factor=lin[-1],
                                 scale=math.sqrt(chi2 / max(b.n - k, 1)))
    return p, out


def fit_page(model, best, post, der, periodogram_npz, gaia, eb, out):
    """Six panels: joint periodogram; eclipse O-C against time and folded; the light centre's orbit on the
    sky with every Gaia transit (model position plus its along-scan residual, error bar along the scan:
    the convention of pystrometry and gaiamock); along-scan offsets against time; RVs folded."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from .figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, RC
    plt.rcParams.update(RC)
    fig, ax = plt.subplots(2, 3, figsize=(10.5, 6.4))
    p, pieces = model_pieces(model, best)
    P, tp = p["P"], p["tp"]
    rng = np.random.default_rng(3)
    draws = post[rng.choice(len(post), size=min(30, len(post)), replace=False)]
    colors = dict(timing=ACCENT2, astrometry=ACCENT, rv=MUTED)

    a = ax[0, 0]
    if periodogram_npz is not None:
        z = np.load(periodogram_npz)
        per = 1 / z["freqs"]
        a.plot(per, z["J"], color=INK, lw=0.7, label="Joint")
        for k in J.KINDS:
            if f"d_{k}" in z.files:
                a.plot(per, z[f"d_{k}"], color=colors[k], lw=0.5, alpha=0.8, label=J.LABELS[k])
        a.set_xscale("log")
        a.axvline(P, color=LIGHT, lw=0.8, ls="--")
        if gaia:
            a.axvline(gaia["P"], color=MUTED, lw=0.8, ls=":", label="Gaia $P_2$")
        a.legend(loc="upper left", fontsize=6)
    else:
        a.text(0.5, 0.5, "no periodogram saved", ha="center", va="center", transform=a.transAxes, color=MUTED)
    a.set_xlabel("Trial outer period (d)"); a.set_ylabel(r"$\Delta\chi^2$ (scaled)")

    if "timing" in pieces:
        d = pieces["timing"]                       # data minus the fitted ephemeris: what the light time must explain
        y, e_ = d["y"] * J.DAY_S, d["err"] * d["scale"] * J.DAY_S
        tt = np.linspace(d["t"].min(), d["t"].max(), 800)
        ax[0, 1].errorbar(d["t"], y, e_, fmt="o", ms=1.6, color=INK, elinewidth=0.3, capsize=0, alpha=0.6, zorder=2)
        ax[0, 2].errorbar(((d["t"] - tp) / P) % 1, y, e_, fmt="o", ms=1.6, color=INK, elinewidth=0.3, capsize=0,
                          alpha=0.6, zorder=2)
        for th in draws:
            ax[0, 1].plot(tt, model.signals(model.unpack(th), t=tt, kind="timing")["timing"] * J.DAY_S,
                          color=ACCENT, lw=0.4, alpha=0.25, zorder=3)
        ph = np.linspace(0, 1, 400)
        ax[0, 2].plot(ph, model.signals(p, t=tp + ph * P, kind="timing")["timing"] * J.DAY_S, color=ACCENT, lw=1.2, zorder=3)
        lo, hi = np.nanpercentile(y, [1, 99])
        pad = 0.3 * (hi - lo) if hi > lo else 1.0
        for axx in (ax[0, 1], ax[0, 2]):
            axx.set_ylim(lo - pad, hi + pad)
        ax[0, 1].set_xlabel("BTJD"); ax[0, 2].set_xlabel(rf"Outer phase ($P_2$ = {P:.1f} d)")
        ax[0, 1].set_ylabel(r"Eclipse $O-C$ (s)"); ax[0, 2].set_ylabel(r"Eclipse $O-C$ (s)")
    else:
        for axx in (ax[0, 1], ax[0, 2]):
            axx.text(0.5, 0.5, "no TESS eclipse times", ha="center", va="center", transform=axx.transAxes, color=MUTED)
            axx.set_axis_off()

    if "astrometry" in pieces:
        d = pieces["astrometry"]
        plx = d["parallax"]
        ph = np.linspace(0, 1, 600)
        dra, dde = model.signals(p, t=tp + ph * P, kind="astrometry")["astrometry"]
        a = ax[1, 0]
        a.plot(plx * dra, plx * dde, color=ACCENT, lw=1.2, zorder=2)
        dra_e, dde_e = model.signals(p, t=d["t"], kind="astrometry")["astrometry"]
        xe, ye = plx * dra_e, plx * dde_e
        r = d["y"] - d["model"]
        sp, cp = np.sin(d["psi"]), np.cos(d["psi"])
        er = d["err"] * d["scale"]
        for j in range(len(r)):
            a.plot([xe[j] + sp[j] * (r[j] - er[j]), xe[j] + sp[j] * (r[j] + er[j])],
                   [ye[j] + cp[j] * (r[j] - er[j]), ye[j] + cp[j] * (r[j] + er[j])], color=INK, lw=0.5, alpha=0.6)
        a.plot(xe + sp * r, ye + cp * r, "o", ms=2.2, color=INK, zorder=3)
        a.plot([0], [0], "+", color=MUTED, ms=7)
        X0, Y0 = model.signals(p, t=np.array([tp]), kind="astrometry")["astrometry"]
        a.plot(plx * X0, plx * Y0, "s", ms=3.5, color=ACCENT2, zorder=4)
        lim = 1.15 * max(np.max(np.abs(plx * np.r_[dra, dde])), np.percentile(np.abs(np.r_[xe + sp * r, ye + cp * r]), 95))
        a.set_xlim(lim, -lim); a.set_ylim(-lim, lim); a.set_aspect("equal", adjustable="box")
        a.set_xlabel(r"$\Delta\alpha^*$ (mas)"); a.set_ylabel(r"$\Delta\delta$ (mas)")
        b = ax[1, 1]
        b.errorbar(d["t"], d["y"], er, fmt="o", ms=2.2, color=INK, elinewidth=0.4, capsize=0, label="Data − 5 par. − inner")
        b.plot(d["t"], d["model"], "o", ms=3.0, mfc="none", color=ACCENT, mew=0.7, label="Outer orbit")
        b.axhline(0, color=LIGHT, lw=0.6, zorder=0)
        b.set_xlabel("BTJD"); b.set_ylabel("Along-scan offset (mas)")
        b.legend(loc="upper right", fontsize=6)
    else:
        for axx in (ax[1, 0], ax[1, 1]):
            axx.text(0.5, 0.5, "no Gaia epoch astrometry", ha="center", va="center", transform=axx.transAxes, color=MUTED)
            axx.set_axis_off()

    a = ax[1, 2]
    if "rv" in pieces:
        d = pieces["rv"]
        a.errorbar(((d["t"] - tp) / P) % 1, d["y"], d["err"] * d["scale"], fmt="o", ms=2.4, color=INK, elinewidth=0.4,
                   capsize=0)
        ph = np.linspace(0, 1, 400)
        v = model.signals(p, t=tp + ph * P, kind="rv")["rv"] * d["factor"]
        a.plot(ph, v, color=ACCENT, lw=1.2)
        a.set_xlabel("Outer phase"); a.set_ylabel(r"RV $-\ \gamma -$ inner orbit (km s$^{-1}$)")
    else:
        a.text(0.5, 0.5, "no Gaia epoch RVs", ha="center", va="center", transform=a.transAxes, color=MUTED)
        a.set_axis_off()
    pm = lambda k, f="{:.2f}": (f.format(np.nanmedian(der[k])) if np.isfinite(der[k]).any() else "–")
    fig.text(0.01, 0.995, f"{eb.replace('TIC', 'TIC ')}   $P_2$ = {pm('P', '{:.1f}')} d   e = {pm('e')}   "
             f"i = {pm('i_deg', '{:.0f}')}°   $M_3$ = {pm('M3')} M$_\\odot$   light-time {pm('ltte_s', '{:.0f}')} s   "
             f"$a_0$ = {pm('a0_mas')} mas", fontsize=9, va="top")
    fig.tight_layout(rect=(0, 0, 1, 0.965))
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out); plt.close(fig)


def posterior_page(der, out, keys=("P", "e", "i_deg", "M3", "beta", "Omega_deg")):
    """Pairwise posterior scatter of the main quantities (lower triangle) with histograms."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from .figstyle import ACCENT, INK, RC
    plt.rcParams.update(RC)
    lab = dict(P=r"$P_2$ (d)", e="$e_2$", i_deg=r"$i_2$ (°)", M3=r"$M_3$ (M$_\odot$)", beta=r"$\beta$",
               Omega_deg=r"$\Omega_2$ (°)")
    keys = [k for k in keys if np.isfinite(der[k]).sum() > 5]
    n = len(keys)
    fig, ax = plt.subplots(n, n, figsize=(1.35 * n, 1.35 * n))
    ax = np.atleast_2d(ax)
    for i, ki in enumerate(keys):
        for j, kj in enumerate(keys):
            a = ax[i, j]
            if j > i:
                a.set_axis_off(); continue
            if i == j:
                a.hist(der[ki][np.isfinite(der[ki])], bins=30, color=INK, histtype="step", lw=0.8)
                a.set_yticks([])
            else:
                a.plot(der[kj], der[ki], ".", ms=1.0, color=ACCENT, alpha=0.4)
            if i == n - 1:
                a.set_xlabel(lab.get(kj, kj), fontsize=7)
            else:
                a.set_xticklabels([])
            if j == 0 and i > 0:
                a.set_ylabel(lab.get(ki, ki), fontsize=7)
            elif j > 0:
                a.set_yticklabels([])
            a.tick_params(labelsize=6)
    fig.tight_layout(pad=0.3)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out); plt.close(fig)


def kepler_page(model, best, post, eb, out):
    """Reduced-model page: for each data set, the data with the base model removed against the fitted
    Keplerian (eclipse O-C and RVs folded on P2; along-scan offsets against time), and the period posterior."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from .figstyle import ACCENT, INK, LIGHT, MUTED, RC
    plt.rcParams.update(RC)
    p = model.unpack(best)
    _, info = model.log_like(best, parts=True)
    kinds = [k for k in J.KINDS if k in model.blocks]
    fig, ax = plt.subplots(1, len(kinds) + 1, figsize=(3.4 * (len(kinds) + 1), 3.0))
    ylab = dict(timing="Eclipse $O-C$ (s)", astrometry="Along-scan offset (mas)", rv="RV $-$ base (km s$^{-1}$)")
    for a, kind in zip(ax, kinds):
        b, d = model.blocks[kind], info[kind]
        sig = d["A"][:, b.k:] @ d["lin"][b.k:]
        y = b.y - b.base @ d["lin"][:b.k]
        sc = J.DAY_S if kind == "timing" else 1.0
        if kind == "astrometry":
            x = b.t
            a.errorbar(x, y, b.err * d["scale"], fmt="o", ms=2.2, color=INK, elinewidth=0.4, capsize=0)
            a.plot(x, sig, "o", ms=3, mfc="none", color=ACCENT, mew=0.7)
            a.set_xlabel("BTJD")
        else:
            ph = ((b.t - p["tp"]) / p["P"]) % 1
            a.errorbar(ph, y * sc, b.err * d["scale"] * sc, fmt="o", ms=1.8, color=INK, elinewidth=0.3, capsize=0, alpha=0.6)
            o = np.argsort(ph)
            a.plot(ph[o], sig[o] * sc, color=ACCENT, lw=1.2)
            a.set_xlabel("Outer phase")
        a.axhline(0, color=LIGHT, lw=0.6, zorder=0)
        a.set_ylabel(ylab[kind])
        a.set_title(f"{J.LABELS[kind]}: $\\Delta\\chi^2$ {(b.chi2_base - d['chi2']) / d['scale'] ** 2:.0f}", fontsize=7)
    a = ax[-1]
    a.hist(10 ** post[:, 0], bins=40, color=INK, histtype="step", lw=0.8)
    a.set_xlabel("$P_2$ (d)"); a.set_yticks([])
    fig.text(0.01, 0.99, f"{eb.replace('TIC', 'TIC ')}   Keplerian fit, free amplitudes per data set   $P_2$ = {p['P']:.1f} d   e = {p['e']:.2f}",
             fontsize=8, va="top")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out); plt.close(fig)
