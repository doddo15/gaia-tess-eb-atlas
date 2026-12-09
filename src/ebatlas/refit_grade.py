"""Grade refit ephemerides by how well their sector timings agree, and re-fit them robustly.

Works on the merged refit outputs (no TESS data needed), in seconds:
  summary  data/<name>/refit.csv          one row per EB
  timings  data/<name>/refit_timings.csv  one row per timed sector

For each EB with >= 2 timings: iteratively clip timings more than 4 robust sigma from the
linear ephemeris (keeping at least half), refit the linear ephemeris with a fitted timing
jitter, and measure the rms O-C of the kept timings as a fraction of the orbit.

  grade A  rms <= 0.005 of the orbit, >= 70% of timings kept, >= 3 timings kept
  grade B  rms <= 0.02,               >= 50% kept,            >= 2 kept
  grade C  anything else: the timings disagree; do not trust this ephemeris
  grade -  fewer than 2 timings (no refit)

Why it matters: a fold over 7 years of TESS smears visibly once the rms O-C exceeds about
0.01 of the orbit, and the Gaia comparison is meaningless for grade C.
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table

GRADE_A = (0.005, 0.7, 3)
GRADE_B = (0.02, 0.5, 2)


def robust_ephemeris(E, T, err, nsig=4.0, min_keep=0.5, max_iter=10, phase_floor=0.0025, min_clip_n=4):
    """Clipped linear fit. Returns dict(period, t0, period_err, t0_err, rms_phase, n, n_kept, keep).

    Clipping is meant to catch sectors timed on the wrong feature (offsets ~0.1-0.5 of the
    orbit), not to trim ordinary scatter: the clip scale is never below phase_floor * P
    (so nothing within nsig * phase_floor = 1% of the orbit is clipped), and nothing is
    clipped with fewer than min_clip_n timings (with 2-3 points you cannot tell which is wrong)."""
    from .ephemeris_fit import linear_fit
    E = np.asarray(E, float); T = np.asarray(T, float); err = np.asarray(err, float)
    n = len(T)
    keep = np.ones(n, bool)
    # Robust start (Theil-Sen): a plain least-squares line is tilted by a few bad timings at
    # the ends of the baseline, which inflates every residual so that nothing gets clipped.
    i, j = np.triu_indices(n, 1)
    ok = E[j] != E[i]
    P = np.median((T[j] - T[i])[ok] / (E[j] - E[i])[ok])
    T0 = np.median(T - P * E)
    for _ in range(max_iter if n >= min_clip_n else 0):
        r = T - (T0 + P * E)
        scale = max(1.4826 * np.median(np.abs(r[keep] - np.median(r[keep]))), np.median(err[keep]), phase_floor * abs(P))
        new = np.abs(r) <= nsig * scale
        if new.sum() < max(2, int(np.ceil(min_keep * n))):
            break
        changed = not (new == keep).all()
        keep = new
        A = np.column_stack([np.ones(keep.sum()), E[keep]])
        w = 1.0 / err[keep] ** 2
        T0, P = np.linalg.lstsq(A * np.sqrt(w)[:, None], T[keep] * np.sqrt(w), rcond=None)[0]
        if not changed:
            break
    fit = linear_fit(E[keep], T[keep], err[keep], jitter=keep.sum() >= 4)
    P, T0 = float(fit["p"][1]), float(fit["p"][0])
    rms = float(np.sqrt(np.mean((fit["resid"] / P) ** 2)))
    return {"period": P, "t0": T0, "period_err": float(np.sqrt(fit["cov"][1, 1])),
            "t0_err": float(np.sqrt(fit["cov"][0, 0])), "rms_phase": rms, "n": n,
            "n_kept": int(keep.sum()), "keep": keep}


def grade(rms, frac_kept, n_kept):
    for g, (r, f, k) in (("A", GRADE_A), ("B", GRADE_B)):
        if rms <= r and frac_kept >= f and n_kept >= k:
            return g
    return "C"


def grade_refit(summary, timings):
    """Copy of `summary` with refit_* ephemerides replaced by the robust fit, plus
    refit_grade, rms_oc_phase, n_timings, n_timings_kept."""
    out = summary.copy()
    by = {}
    eb = np.asarray(timings["eb_id"]).astype(str)
    for k in np.unique(eb):
        by[k] = timings[eb == k]
    n = len(out)
    gcol, rms, nt, nk = ["-"] * n, np.full(n, np.nan), np.zeros(n, int), np.zeros(n, int)
    for col in ("refit_period", "refit_period_err", "refit_t0", "refit_t0_err"):
        out[col] = np.asarray(out[col], float) if col in out.colnames else np.full(n, np.nan)
    for i, row in enumerate(out):
        g = by.get(str(row["eb_id"]))
        if g is None or len(g) < 2 or np.ptp(np.asarray(g["E"], float)) == 0:
            nt[i] = 0 if g is None else len(g)
            continue
        r = robust_ephemeris(g["E"], g["T"], g["T_err"])
        out["refit_period"][i], out["refit_t0"][i] = r["period"], r["t0"]
        out["refit_period_err"][i], out["refit_t0_err"][i] = r["period_err"], r["t0_err"]
        rms[i], nt[i], nk[i] = r["rms_phase"], r["n"], r["n_kept"]
        gcol[i] = grade(r["rms_phase"], r["n_kept"] / r["n"], r["n_kept"])
    out["refit_grade"] = gcol
    out["rms_oc_phase"] = rms
    out["n_timings"] = nt
    out["n_timings_kept"] = nk
    return out
