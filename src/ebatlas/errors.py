"""Error modelling shared by the Gaia offset scan and the TESS timing fits.

Effective per-point uncertainty (each term measured, none assumed):
    sigma_eff^2 = sigma_formal^2 + sigma_inst(G)^2 + sigma_template^2 + sigma_jit^2
  sigma_formal   Gaia's per-transit error (internal: scatter of ~9 CCDs in one transit)
  sigma_inst(G)  instrumental floor from constant stars at the source's magnitude
                 (noise.py; lower bound of the DR3 bracket, so it never over-inflates)
  sigma_template spread of bootstrapped TESS templates at each point's phase
  sigma_jit      per-source extra scatter, fitted by maximum likelihood to the residuals
                 (intrinsic variability, crowding, anything the other terms miss)
For TESS timings the same jitter estimator replaces chi^2 inflation.

Calibration on synthetics (pull widths, 1.0 = ideal): 0.71 with correct Gaia errors,
0.95-1.32 with Gaia errors 5x too small (narrow / wide eclipses); 95-100% of pulls
inside 3 sigma. Treat offset errors as good to ~30%.
"""
from __future__ import annotations

import numpy as np


def jitter_ml(resid, err, max_iter=60):
    """Maximum-likelihood extra scatter s: maximise -1/2 sum[r^2/(e^2+s^2) + ln(e^2+s^2)].

    Returns 0 when the residuals are consistent with the errors.

    With mixed errors (e.g. 5 s SPOC timings beside 500 s QLP timings) the likelihood can
    have two maxima: the weighted fit passes through the precise points, so the slope at
    s = 0 is negative even when the global maximum sits at a large s. The global maximum
    lies in [0, max r^2] (beyond it every term falls), so we scan that range on a log grid,
    keep the best grid point (s = 0 included), then refine by bisection on the derivative
    inside its bracket. (Until Dec 7, 2026 this returned 0 whenever the slope at 0 was
    negative, which under-estimated the jitter of some few-timing refits.)
    """
    r = np.asarray(resid, float); e = np.asarray(err, float)
    ok = np.isfinite(r) & np.isfinite(e) & (e > 0)
    r, e = r[ok], e[ok]
    if r.size < 3:
        return 0.0
    r2max = float(np.max(r**2))
    if r2max <= 0:
        return 0.0

    def lnL(s2):
        v = e[:, None] ** 2 + np.atleast_1d(s2)[None, :]
        return -0.5 * np.sum(r[:, None] ** 2 / v + np.log(v), axis=0)

    def dlnL(s2):
        v = e**2 + s2
        return np.sum(r**2 / v**2 - 1.0 / v)

    lo_grid = max(r2max * 1e-12, float(np.min(e)) ** 2 * 1e-6)
    grid = np.concatenate([[0.0], np.logspace(np.log10(lo_grid), np.log10(r2max), 400)])
    L = lnL(grid)
    k = int(np.argmax(L))
    if k == 0:
        return 0.0
    lo, hi = grid[k - 1], grid[min(k + 1, len(grid) - 1)]
    if dlnL(lo) <= 0 or dlnL(hi) >= 0:          # maximum at a grid edge: keep the grid value
        return float(np.sqrt(grid[k]))
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if dlnL(mid) > 0 else (lo, mid)
    return float(np.sqrt(0.5 * (lo + hi)))


def instrumental_floor(curve, g_mag):
    """Relative per-transit instrumental noise at G (lower bound of the constant-star bracket)."""
    if curve is None or not np.isfinite(g_mag):
        return 0.0
    from .noise import interp_curve
    lo, _ = interp_curve(curve, g_mag)
    return float(lo[0])