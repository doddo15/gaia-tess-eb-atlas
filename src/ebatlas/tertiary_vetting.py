"""Independent checks of a Gaia outer orbit on a TESS EB (step 16).

Step 13 tests outer orbits with one TESS timing per sector and light travel time only. That is
blind for compact candidates: a 27-day sector averages over several outer orbits when P2 < ~30 d,
and there the third body's gravitational pull on the inner orbit (dynamical ETVs, hundreds of
seconds) dwarfs the light-time effect (seconds). This module tests each candidate from both sides.

TESS (does the EB feel the third body?)
  eclipse_timings     one time per eclipse (primary and secondary), template fit in a window
  etv_tests           linear ephemeris removed, then: sinusoids at P2 and P2/2 (dynamical and
                      light-time terms) with an empirical false-alarm probability from the same fit
                      at random periods (robust to spots and red noise); the light-time curve at
                      Gaia's phase; primary vs secondary (a third body moves both the same way,
                      apsidal motion in opposite directions); the 3-sigma upper limit against the
                      predicted dynamical amplitude
  depth_by_sector     eclipse depth per sector (a close third body precesses the inner orbit and
                      changes the depth within months; sector-to-sector contamination differences
                      also do, so this is supporting evidence only)
  residual_signal     the light curve minus the EB model, folded on P2: eclipses or variability of
                      a second pair (a 2+2 quadruple or a blend) show up here

Gaia (is the outer period really in the epoch data?)
  rv_tests            epoch RVs: inner orbit at P1 (phase fixed by TESS), Gaia's outer orbit, both;
                      Delta-BIC of adding the outer orbit to the inner one; the residual
                      periodogram; and the alias test: the inner orbit alone, sampled at Gaia's
                      times, put through the same periodogram - if that already gives power at P2,
                      Gaia's P2 can be the inner orbit seen through its sampling
  astrometry_tests    along-scan residuals after a 5-parameter fit: orbit at P2 (Gaia's e and
                      periastron, free Thiele-Innes) with an empirical false-alarm probability from
                      random periods; and the variability-induced-mover test (residuals following
                      the epoch G flux along the scan direction: a blended neighbour moving the
                      photocentre during eclipses)

verdict combines them (VERDICTS). Everything here is numpy; inputs are plain arrays.
"""
from __future__ import annotations

import numpy as np

DAY_S = 86400.0
TIMING_FLOOR_S = 2.0
MIN_AL = 20               # fewest along-scan points for an astrometric test (per transit since Dec 12, 2026; was 30 per CCD)

VERDICTS = {
    "supported": "the outer period survives in Gaia's epoch data and the TESS eclipse times respond at P2",
    "gaia_only": "the outer period survives in Gaia's epoch data, TESS shows no response yet (not excluded)",
    "excluded_by_timing": "TESS eclipse times exclude the gravitational pull a third body at P2 would exert",
    "alias": "the inner orbit sampled at Gaia's times reproduces the P2 signal: Gaia's period is an alias",
    "not_in_epoch_data": "Gaia's own epoch data do not single out P2 (a spurious solution)",
    "second_pair": "a second set of lines or a second signal at P2 with no response of the EB: a 2+2 system or a blend",
    "blend": "Gaia's photocentre moves with the eclipses: a blended neighbour, not an orbit",
    "undecided": "not enough data for a verdict",
}


# ----------------------------------------------------------------------------- generic fits

def _lstsq(A, y, e):
    Aw = A / e[:, None]
    p, *_ = np.linalg.lstsq(Aw, y / e, rcond=None)
    r = (y - A @ p) / e
    return p, float(np.sum(r * r))


def sine_dchi2(t, y, e, periods, base, harmonics=(1,)):
    """Delta-chi^2 of adding sinusoids at each period (and the given harmonics) to the base columns."""
    t, y, e = (np.asarray(x, float) for x in (t, y, e))
    _, c0 = _lstsq(base, y, e)
    out = np.empty(len(periods))
    for i, P in enumerate(np.atleast_1d(periods)):
        cols = [base]
        for h in harmonics:
            ph = 2 * np.pi * h * t / P
            cols.append(np.column_stack([np.cos(ph), np.sin(ph)]))
        out[i] = c0 - _lstsq(np.hstack(cols), y, e)[1]
    return out


def random_periods(P, n=200, lo=0.5, hi=2.0, avoid=0.05, seed=0, exclude=()):
    """n periods log-uniform in [lo P, hi P], none within `avoid` (fractional) of P or of `exclude`."""
    rng = np.random.default_rng(seed)
    out = []
    bad = [P] + [x for x in exclude if np.isfinite(x)]
    while len(out) < n:
        x = np.exp(rng.uniform(np.log(lo * P), np.log(hi * P), 4 * n))
        ok = np.all([np.abs(x / b - 1) > avoid for b in bad], axis=0)
        out.extend(x[ok].tolist())
    return np.array(out[:n])


def empirical_p(value, random_values):
    """Share of random trials at least as large (with the +1 correction)."""
    r = np.asarray(random_values, float)
    r = r[np.isfinite(r)]
    if not len(r) or not np.isfinite(value):
        return np.nan
    return float((np.sum(r >= value) + 1) / (len(r) + 1))


def kepler_shape(t, P, tp, e, w):
    """cos(nu + w) + e cos w (RV shape, K = 1) and the light-time shape at times t."""
    from .triples import ltte_shape
    M = 2 * np.pi * (np.asarray(t, float) - tp) / P
    E = M.copy()
    e = min(max(e if np.isfinite(e) else 0.0, 0.0), 0.95)
    for _ in range(40):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return np.cos(nu + w) + e * np.cos(w), ltte_shape(t, P, tp, e, w)


# ----------------------------------------------------------------------------- TESS timings

def eclipse_timings(ephem, t, flux, sector, exptime, template=None, which=("primary", "secondary"),
                    window=1.0, n_shift=121, min_points=10):
    """One mid-eclipse time per eclipse, from a template fit in a window of +-window x width.

    Model per eclipse: flux = a + b (template(phase - s) - 1), b > 0, scanned in s over
    +-0.25 width, refined with a parabola; error from the chi^2 curvature scaled by chi^2_nu,
    with a TIMING_FLOOR_S floor. Needs points on both sides of mid-eclipse. Returns a dict of
    arrays: E (cycle; secondary at E + secondary phase), T (BTJD), err (d), kind, sector, n.
    """
    from .templates import smeared, tess_template
    t, flux, sector, exptime = (np.asarray(x) for x in (t, flux, sector, exptime))
    ok = np.isfinite(t) & np.isfinite(flux)
    t, flux, sector, exptime = t[ok].astype(float), flux[ok].astype(float), sector[ok], exptime[ok].astype(float)
    flux = flux / np.nanmedian(flux)
    P = ephem.period
    if template is None:
        template = tess_template(ephem, t, flux)
    out = {k: [] for k in ("E", "T", "err", "kind", "sector", "n")}
    centres = {"primary": (0.0, ephem.primary_width), "secondary": (ephem.secondary_phase, ephem.secondary_width)}
    for sec in np.unique(sector):
        ms = sector == sec
        ts, fs = t[ms], flux[ms]
        exp = np.nanmedian(exptime[ms]) if np.isfinite(exptime[ms]).any() else 120.0
        tm = smeared(template, exp / DAY_S / P)
        d = np.diff(fs)
        sig = 1.4826 * np.median(np.abs(d - np.median(d))) / np.sqrt(2) if len(d) > 3 else np.nan
        if not np.isfinite(sig) or sig <= 0:
            continue
        for kind in which:
            c, w = centres[kind]
            if not w or not np.isfinite(w):
                continue
            half = window * w
            cyc = (ts - ephem.t0) / P - c
            Ec = np.round(cyc)
            dph = cyc - Ec                                   # phase from this eclipse's centre
            near = np.abs(dph) < half
            for E in np.unique(Ec[near]):
                m = near & (Ec == E)
                x = dph[m]
                if m.sum() < min_points or np.sum((x < 0) & (x > -w / 2)) < 3 or np.sum((x > 0) & (x < w / 2)) < 3:
                    continue
                y = fs[m]
                shifts = np.linspace(-0.25 * w, 0.25 * w, n_shift)
                M = tm((x + c)[None, :] - shifts[:, None]) - 1.0
                # per shift: y = a + b M; closed-form least squares
                n = x.size
                sm, sy = M.sum(1), y.sum()
                smm, smy = (M * M).sum(1), (M * y[None, :]).sum(1)
                den = n * smm - sm * sm
                b = np.where(den > 0, (n * smy - sm * sy) / np.where(den > 0, den, 1), np.nan)
                a = (sy - b * sm) / n
                chi2 = ((y[None, :] - a[:, None] - b[:, None] * M) ** 2).sum(1) / sig ** 2
                chi2 = np.where(b > 0, chi2, np.inf)
                k = int(np.argmin(chi2))
                if not (0 < k < n_shift - 1) or not np.isfinite(chi2[k - 1:k + 2]).all():
                    continue
                c0, c1, c2 = chi2[k - 1], chi2[k], chi2[k + 1]
                step = shifts[1] - shifts[0]
                curv = (c0 - 2 * c1 + c2) / step ** 2
                if curv <= 0:
                    continue
                best = shifts[k] + 0.5 * step * (c0 - c2) / (c0 - 2 * c1 + c2)
                infl = max(1.0, c1 / max(n - 3, 1))
                err_ph = np.sqrt(2 * infl / curv)
                out["E"].append(E + c)
                out["T"].append(ephem.t0 + P * (E + c + best))
                out["err"].append(np.hypot(err_ph * P, TIMING_FLOOR_S / DAY_S))
                out["kind"].append(kind)
                out["sector"].append(int(sec))
                out["n"].append(int(n))
    for k in out:
        out[k] = np.asarray(out[k])
    return out


def mean_pairs(E, T, err, kind, secondary_phase=0.5):
    """Average each primary with the secondary of the same cycle (contact binaries: starspots shift
    the two in opposite directions, the mean cancels that). Returns E, T, err, kind of the means
    (kind 'mean'; T is the mean time minus the secondary's phase offset, on the primary's grid)."""
    E, T, err = (np.asarray(x, float) for x in (E, T, err))
    kind = np.asarray(kind).astype(str)
    cyc = np.floor(E + 1e-9)
    sec = (kind == "secondary").astype(float)
    ok = np.isfinite(T) & np.isfinite(err) & (err > 0)
    if ok.sum() < 4 or not sec.any():
        return E[:0], T[:0], err[:0], kind[:0]
    A = np.column_stack([np.ones(ok.sum()), E[ok] - np.median(E[ok]), sec[ok]])
    P = _lstsq(A, T[ok], err[ok])[0][1]                   # one period for every pair
    outE, outT, outS = [], [], []
    prim = {c: i for i, c in enumerate(cyc) if kind[i] == "primary" and ok[i]}
    for i in np.where((kind == "secondary") & ok)[0]:
        j = prim.get(cyc[i])
        if j is None:
            continue
        d = E[i] - E[j]                                   # the secondary's phase in cycles
        outE.append(E[j]); outT.append(0.5 * (T[j] + T[i] - d * P))
        outS.append(0.5 * np.hypot(err[i], err[j]))
    # (T_p + T_s - d P) / 2: spot shifts of opposite sign cancel; the secondary's constant offset
    # (e cos w) only moves T0
    return np.array(outE), np.array(outT), np.array(outS), np.full(len(outE), "mean")


def etv_tests(E, T, err, kind, P1, P2, gaia=None, dyn_pred_s=np.nan, n_random=200, clip=5.0, seed=0,
              mode="all", quadratic=False):
    """Tests of per-eclipse timings against an outer period P2.

    Base model: T = T0 + P E + offset(secondary). Then:
      dchi2_p2: sinusoids at P2 and P2/2 added (dynamical ETVs have both); p_p2 its empirical
        false-alarm probability from the same fit at n_random random periods in [P2/2, 2 P2];
      amp_p2_s, amp_limit_s: amplitude of the best combined sinusoid and its 3-sigma upper limit
        (from the random-period distribution of amplitudes, which carries the real noise);
      ltte_amp_s / _err_s / dchi2: Gaia's light-time shape at Gaia's phase (if `gaia` holds
        P, tp, e, w);
      amp_primary_s, amp_secondary_s, same_sign: the P2 sinusoid fitted to each eclipse kind
        alone; a third body shifts both together (projection of the P2 term on the common one > 0);
      dyn_ratio: amp_limit_s / dyn_pred_s (below ~0.1 the predicted pull is excluded).
    mode 'mean_pairs' (contact binaries) averages each primary with its secondary first;
    quadratic=True (semi-detached: mass transfer) adds a (E - E_mid)^2 term to the base model.
    """
    E, T, err = (np.asarray(x, float) for x in (E, T, err))
    kind = np.asarray(kind).astype(str)
    if mode == "mean_pairs" and len(E):
        # a provisional period is needed only inside mean_pairs (from the pair spacing)
        E, T, err, kind = mean_pairs(E, T, err, kind)
    out = dict(mode=mode, quadratic=bool(quadratic), n_eclipses=int(len(E)), span_d=np.nan, rms_s=np.nan, dchi2_p2=np.nan, p_p2=np.nan,
               amp_p2_s=np.nan, amp_limit_s=np.nan, best_period_d=np.nan, best_dchi2=np.nan,
               ltte_amp_s=np.nan, ltte_amp_err_s=np.nan, ltte_dchi2=np.nan,
               amp_primary_s=np.nan, amp_secondary_s=np.nan, same_sign=np.nan, dyn_ratio=np.nan)
    if len(E) < 12:
        return out
    sec = (kind == "secondary").astype(float)
    cols0 = [np.ones_like(E), E - np.median(E)]
    if sec.any():
        cols0.append(sec)
    if quadratic:
        x = (E - np.median(E)) / max(np.ptp(E), 1.0)
        cols0.append(x * x)
    base = np.column_stack(cols0)
    keep = np.isfinite(T) & np.isfinite(err) & (err > 0)
    for _ in range(4):
        p, _ = _lstsq(base[keep], T[keep], err[keep])
        r = (T - base @ p) / err
        mad = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep])))
        new = keep & (np.abs(r) < clip * max(mad, 1.0))
        if new.sum() == keep.sum():
            break
        keep = new
    E, T, err, kind, sec, base = E[keep], T[keep], err[keep], kind[keep], sec[keep], base[keep]
    resid = T - base @ _lstsq(base, T, err)[0]
    # timings scatter more than their formal errors: scale them by the chi^2_nu of the better of the
    # base model and the model with the P2 terms (scaling by the base alone would let a real signal
    # inflate the errors and hide itself)
    cols = [base]
    for h in (1, 2):
        ph = 2 * np.pi * h * T / P2
        cols.append(np.column_stack([np.cos(ph), np.sin(ph)]))
    c_p2 = _lstsq(np.hstack(cols), T, err)[1]
    nb = base.shape[1]
    chi2nu = max(1.0, min(float(np.sum((resid / err) ** 2)) / max(len(T) - nb, 1), c_p2 / max(len(T) - nb - 4, 1)))
    e = err * np.sqrt(chi2nu)
    out.update(n_eclipses=int(len(E)), span_d=float(T.max() - T.min()), rms_s=float(np.std(resid) * DAY_S))
    t = T

    def amp_at(P):
        cols = [base]
        for h in (1, 2):
            ph = 2 * np.pi * h * t / P
            cols.append(np.column_stack([np.cos(ph), np.sin(ph)]))
        p, _ = _lstsq(np.hstack(cols), T, e)
        return float(np.hypot(*p[nb:nb + 2]) + np.hypot(*p[nb + 2:nb + 4])) * DAY_S

    d0 = sine_dchi2(t, T, e, [P2], base, harmonics=(1, 2))[0]
    rnd = random_periods(P2, n_random, seed=seed, exclude=(P1, 2 * P1))
    dr = sine_dchi2(t, T, e, rnd, base, harmonics=(1, 2))
    ar = np.array([amp_at(P) for P in rnd])
    out.update(dchi2_p2=float(d0), p_p2=empirical_p(d0, dr), amp_p2_s=amp_at(P2),
               amp_limit_s=float(np.percentile(ar, 99.7)))
    grid = np.exp(np.linspace(np.log(max(4 * P1, 1.0)), np.log(max(out["span_d"] / 1.5, 8 * P1)), 600))
    dg = sine_dchi2(t, T, e, grid, base)
    k = int(np.argmax(dg))
    out.update(best_period_d=float(grid[k]), best_dchi2=float(dg[k]))
    if gaia is not None and all(np.isfinite([gaia.get("P", np.nan), gaia.get("tp", np.nan)])):
        _, g = kepler_shape(t, gaia["P"], gaia["tp"], gaia.get("e", 0.0), gaia.get("w", 0.0))
        A = np.column_stack([base, g / DAY_S])
        p, c1 = _lstsq(A, T, e)
        # pinv: Gaia's light-time shape can be (nearly) a straight line over the TESS span, i.e.
        # degenerate with the linear ephemeris; then the amplitude error is huge, not an exception
        cov = np.linalg.pinv((A / e[:, None]).T @ (A / e[:, None]))
        amp_err = np.sqrt(cov[nb, nb]) if cov[nb, nb] > 0 else np.inf
        out.update(ltte_amp_s=float(p[nb]), ltte_amp_err_s=float(amp_err),
                   ltte_dchi2=float(_lstsq(base, T, e)[1] - c1))
    amps = {}
    for kd in ("primary", "secondary"):
        m = kind == kd
        if m.sum() >= 8:
            ph = 2 * np.pi * t[m] / P2
            A = np.column_stack([np.ones(m.sum()), E[m] - np.median(E), np.cos(ph), np.sin(ph)])
            p, _ = _lstsq(A, T[m], e[m])
            amps[kd] = p[2:4]
    if "primary" in amps:
        out["amp_primary_s"] = float(np.hypot(*amps["primary"]) * DAY_S)
    if "secondary" in amps:
        out["amp_secondary_s"] = float(np.hypot(*amps["secondary"]) * DAY_S)
    if len(amps) == 2:
        out["same_sign"] = float(np.dot(amps["primary"], amps["secondary"]) > 0)
    if np.isfinite(dyn_pred_s) and dyn_pred_s > 0:
        out["dyn_ratio"] = out["amp_limit_s"] / dyn_pred_s
    return out


def depth_by_sector(ephem, t, flux, sector, template=None, floor=0.03):
    """Relative eclipse depth per sector (template scale b at the fitted offset, b = 1 for the
    template itself). Returns (sectors, depth, depth_err, chi2_nu of a constant) with a fractional
    systematic floor for sector-to-sector contamination differences."""
    from .templates import tess_template
    t, flux, sector = np.asarray(t, float), np.asarray(flux, float), np.asarray(sector)
    ok = np.isfinite(t) & np.isfinite(flux)
    t, flux, sector = t[ok], flux[ok] / np.nanmedian(flux[ok]), sector[ok]
    if template is None:
        template = tess_template(ephem, t, flux)
    ph = ephem.phase(t)
    w = ephem.primary_width or 0.05
    secs, dep, derr = [], [], []
    for s in np.unique(sector):
        m = (sector == s) & (np.abs(ph) < 1.5 * w)
        if m.sum() < 20:
            continue
        M = template(ph[m]) - 1.0
        A = np.column_stack([np.ones(m.sum()), M])
        p, *_ = np.linalg.lstsq(A, flux[m], rcond=None)
        r = flux[m] - A @ p
        cov = np.linalg.pinv(A.T @ A) * np.var(r)
        if not cov[1, 1] > 0:
            continue                                     # no eclipse shape in this sector's window
        secs.append(int(s)); dep.append(p[1]); derr.append(np.hypot(np.sqrt(cov[1, 1]), floor * abs(p[1])))
    secs, dep, derr = np.array(secs), np.array(dep), np.array(derr)
    if len(dep) < 2:
        return secs, dep, derr, np.nan
    mu = np.sum(dep / derr ** 2) / np.sum(1 / derr ** 2)
    return secs, dep, derr, float(np.sum(((dep - mu) / derr) ** 2) / (len(dep) - 1))


def residual_signal(ephem, t, flux, P2, template=None, bin_d=0.02, durations=(0.02, 0.05, 0.1)):
    """Light curve minus the EB template, binned, folded on P2: the deepest box dip (S/N) and a
    sinusoid at P2 and P2/2 (Delta-chi^2). Large values: something else varies at P2."""
    from .templates import tess_template
    t, flux = np.asarray(t, float), np.asarray(flux, float)
    ok = np.isfinite(t) & np.isfinite(flux)
    t, flux = t[ok], flux[ok] / np.nanmedian(flux[ok])
    if template is None:
        template = tess_template(ephem, t, flux)
    r = flux - template(ephem.phase(t))
    edges = np.arange(t.min(), t.max() + bin_d, bin_d)
    idx = np.digitize(t, edges)
    cnt = np.bincount(idx, minlength=len(edges) + 1)
    sm = np.bincount(idx, weights=r, minlength=len(edges) + 1)
    have = cnt > 0
    tb = (edges[np.clip(np.arange(len(cnt)) - 1, 0, len(edges) - 1)] + bin_d / 2)[have]
    rb = sm[have] / cnt[have]
    rb = rb - np.median(rb)
    s = 1.4826 * np.median(np.abs(rb)) or np.std(rb)
    eb = np.full(len(rb), s)
    best_snr = 0.0
    ph = ((tb - tb.min()) / P2) % 1.0
    for dur in durations:
        dphase = dur
        for c in np.arange(0, 1, dphase / 3):
            m = np.abs(((ph - c + 0.5) % 1.0) - 0.5) < dphase / 2
            if m.sum() >= 3:
                snr = -np.mean(rb[m]) / (s / np.sqrt(m.sum()))
                best_snr = max(best_snr, snr)
    d = sine_dchi2(tb, rb, eb, [P2], np.ones((len(tb), 1)), harmonics=(1, 2))[0]
    return dict(dip_snr=float(best_snr), sine_dchi2=float(d), n_bins=int(len(tb)))


# ----------------------------------------------------------------------------- Gaia epoch data

def rv_tests(t, rv, err, P1, t0, P2, tp=np.nan, e2=0.0, w2=0.0, n_random=200, seed=0):
    """Epoch RVs (BTJD, km/s) against inner (P1, TESS phase) and outer (Gaia P2, tp, e, w) orbits.

    Models (gamma always free, amplitudes linear): inner only (circular, rv = g - K1 sin 2 pi phase,
    plus the cosine term for a small phase/eccentricity slack), outer only (Gaia's Keplerian shape,
    K free), both. Returns chi^2 values with errors scaled so the joint model has chi^2_nu = 1,
    dbic_outer (inner -> both; > 10: the outer orbit is needed), dbic_inner (outer -> both),
    k_inner, k_outer, p_p2 (empirical: a sinusoid at P2 in the residuals of the inner model vs
    random periods), and alias_ratio: the periodogram power at P2 of the fitted inner orbit alone
    sampled at the same times, over the power at P2 in the data (near or above 1: the inner orbit
    explains Gaia's P2 through aliasing).
    """
    t, rv, err = (np.asarray(x, float) for x in (t, rv, err))
    ok = np.isfinite(t) & np.isfinite(rv) & np.isfinite(err) & (err > 0)
    t, rv, err = t[ok], rv[ok], err[ok]
    out = dict(n_rv=int(len(t)), chi2_inner=np.nan, chi2_outer=np.nan, chi2_both=np.nan, dbic_outer=np.nan,
               dbic_inner=np.nan, k_inner=np.nan, k_outer=np.nan, p_p2=np.nan, alias_ratio=np.nan)
    if len(t) < 8:
        return out
    ph = 2 * np.pi * (t - t0) / P1
    inner = np.column_stack([np.sin(ph), np.cos(ph)])
    if np.isfinite(tp):
        shape, _ = kepler_shape(t, P2, tp, e2, w2)
        outer = shape[:, None]
    else:
        p2 = 2 * np.pi * t / P2
        outer = np.column_stack([np.sin(p2), np.cos(p2)])
    one = np.ones((len(t), 1))
    A_in, A_out, A_both = np.hstack([one, inner]), np.hstack([one, outer]), np.hstack([one, inner, outer])
    _, c_both0 = _lstsq(A_both, rv, err)
    s = np.sqrt(max(1.0, c_both0 / max(len(t) - A_both.shape[1], 1)))
    e = err * s
    p_in, c_in = _lstsq(A_in, rv, e)
    p_out, c_out = _lstsq(A_out, rv, e)
    p_b, c_b = _lstsq(A_both, rv, e)
    n = len(t)
    out.update(chi2_inner=c_in, chi2_outer=c_out, chi2_both=c_b,
               dbic_outer=float(c_in - c_b - outer.shape[1] * np.log(n)),
               dbic_inner=float(c_out - c_b - 2 * np.log(n)),
               k_inner=float(np.hypot(*p_in[1:3])),
               k_outer=float(abs(p_out[1]) if outer.shape[1] == 1 else np.hypot(*p_out[1:3])))
    r_in = rv - A_in @ p_in
    d0 = sine_dchi2(t, r_in, e, [P2], one)[0]
    rnd = random_periods(P2, n_random, seed=seed, exclude=(P1, P1 / 2))
    out["p_p2"] = empirical_p(d0, sine_dchi2(t, r_in, e, rnd, one))
    # alias: the fitted inner orbit alone, through the same single-sinusoid periodogram at P2
    model_in = A_in @ p_in
    d_data = sine_dchi2(t, rv, e, [P2], one)[0]
    d_model = sine_dchi2(t, model_in, e, [P2], one)[0]
    out["alias_ratio"] = float(d_model / d_data) if d_data > 0 else np.nan
    return out


J2016_BTJD = 2457389.0 - 2457000.0


def btjd_of_obs(obs):
    """BTJD of each along-scan observation: the 'btjd' column of per-transit data (barycentric, TDB;
    dr4_astrometry.transit_observations), else from t_years (per-CCD data: TCB at Gaia since J2016.0;
    the light-travel difference to the barycentre, < 500 s, is then ignored: it matters only for P1
    below ~1 d)."""
    names = obs.colnames if hasattr(obs, "colnames") else (list(obs) if isinstance(obs, dict) else [])
    if "btjd" in names:
        return np.asarray(obs["btjd"], float)
    return np.asarray(obs["t_years"], float) * 365.25 + J2016_BTJD


def inner_columns(obs, P1, t0_btjd, free_phase=False):
    """Design columns for the eclipsing pair's photocentre wobble.

    Edge-on (eclipsing) orbit: the light centre moves along one line on the sky, through the
    system's centre at every conjunction (eclipse), so its offset along the line is
    alpha sin(2 pi phase), phase 0 at primary eclipse from TESS. Along-scan: alpha sin(2 pi phase)
    cos(psi - Omega1) = [s sin psi, s cos psi] . [alpha sin Omega1, alpha cos Omega1]; two linear
    parameters, Omega1 the position angle of the line (the inner orbit's node). free_phase adds
    the cosine terms (a general circular orbit), as a check that TESS's phase is right."""
    ph = 2 * np.pi * (btjd_of_obs(obs) - t0_btjd) / P1
    sp, cp = np.sin(obs["psi"]), np.cos(obs["psi"])
    cols = [np.sin(ph) * sp, np.sin(ph) * cp]
    if free_phase:
        cols += [np.cos(ph) * sp, np.cos(ph) * cp]
    return np.column_stack(cols)


def campbell(A, B, F, G):
    """Thiele-Innes (dra* = B X + G Y, ddec = A X + F Y) -> (a, i deg, omega deg, Omega deg in [0, 180))."""
    u = (A * A + B * B + F * F + G * G) / 2
    v = A * G - B * F
    a = np.sqrt(u + np.sqrt(max(u * u - v * v, 0.0)))
    i = np.degrees(np.arccos(np.clip(v / a ** 2, -1, 1)))
    wpO = np.arctan2(B - F, A + G)
    wmO = np.arctan2(-B - F, A - G)
    O, w = 0.5 * (wpO - wmO), 0.5 * (wpO + wmO)
    k = np.floor(O / np.pi)                              # (omega, Omega) -> (omega + k pi, Omega + k pi)
    O, w = O - k * np.pi, w - k * np.pi
    return float(a), float(i), float(np.degrees(w) % 360.0), float(np.degrees(O) % 180.0)


def mutual_inclination(i1, Om1, i2, Om2):
    """Angle between two orbital planes (deg, folded to [0, 90]: prograde and retrograde, and the
    180-deg node ambiguity of astrometry, are not told apart)."""
    i1, Om1, i2, Om2 = (np.radians(np.asarray(x, float)) for x in (i1, Om1, i2, Om2))
    c = np.cos(i1) * np.cos(i2) + np.sin(i1) * np.sin(i2) * np.cos(Om2 - Om1)
    return np.degrees(np.arccos(np.clip(np.abs(c), 0, 1)))


def mutual_inclination_mc(Om1, Om1_err, i2, i2_err, Om2, Om2_err, i1_range=(80.0, 90.0), n=4000, seed=0,
                          i1=None, i1_err=None):
    """Median and 16-84% of the mutual inclination, drawing Omega1, i2, Omega2 from Gaussians and
    i1 uniform in i1_range with either sign of cos i1 (an eclipse fixes i1 near 90 deg, not its sense),
    or from a Gaussian when i1 is given (a Gaia astrometric inner orbit)."""
    rng = np.random.default_rng(seed)
    g = lambda m, s: m + (s if s is not None and np.isfinite(s) else 0.0) * rng.standard_normal(n)
    if i1 is not None and np.isfinite(i1):
        i1 = g(i1, i1_err)
    else:
        i1 = rng.uniform(*i1_range, n)
        i1 = np.where(rng.uniform(size=n) < 0.5, i1, 180 - i1)
    im = mutual_inclination(i1, g(Om1, Om1_err), g(i2, i2_err), g(Om2, Om2_err))
    return float(np.median(im)), float(np.percentile(im, 16)), float(np.percentile(im, 84))


def joint_astrometric_fit(obs, P1, t0_btjd, P2=np.nan, tp_years=np.nan, e2=0.0):
    """Five parameters + the inner edge-on wobble (TESS phase) + the outer orbit at Gaia's P2, e and
    periastron (free Thiele-Innes), fitted together to the along-scan data of one source.

    Returns alpha1_mas, alpha1_err_mas, omega1_deg (node of the inner orbit, [0, 180)),
    omega1_err_deg, dchi2_inner (with vs without the wobble, outer orbit in both), inner_cos_ratio
    (the cosine-phase amplitude of a free-phase circular fit over the sine one: ~0 when TESS's phase
    is right and the orbit edge-on), outer a/i/omega/Omega from the fitted Thiele-Innes constants
    (a check against Gaia's), dchi2_outer, uwe. Errors scaled to chi^2_nu = 1."""
    from .dr4_astrometry import _design, _kepler_XY
    y = np.asarray(obs["w"], float); err = np.asarray(obs["w_err"], float)
    out = dict(n_al=int(len(y)), alpha1_mas=np.nan, alpha1_err_mas=np.nan, omega1_deg=np.nan, omega1_err_deg=np.nan,
               dchi2_inner=np.nan, inner_cos_ratio=np.nan, a2_fit_mas=np.nan, i2_fit_deg=np.nan, omega2_fit_deg=np.nan,
               Omega2_fit_deg=np.nan, dchi2_outer=np.nan, uwe=np.nan)
    if len(y) < MIN_AL or not (np.isfinite(P1) and np.isfinite(t0_btjd)):
        return out
    base = _design(obs)
    inner = inner_columns(obs, P1, t0_btjd)
    blocks = [base, inner]
    have_outer = np.isfinite(P2) and np.isfinite(tp_years)
    if have_outer:
        sp, cp = np.sin(obs["psi"]), np.cos(obs["psi"])
        T0 = ((0.0 - tp_years) * 365.25 / P2) % 1.0
        X, Y = _kepler_XY(np.asarray(obs["t_years"], float), P2, e2 if np.isfinite(e2) else 0.0, T0)
        outer = np.column_stack([sp * X, sp * Y, cp * X, cp * Y])          # B, G, A, F
        blocks.append(outer)
    A = np.hstack(blocks)
    p, c_all = _lstsq(A, y, err)
    s = np.sqrt(max(1.0, c_all / max(len(y) - A.shape[1], 1)))
    e = err * s
    p, c_all = _lstsq(A, y, e)
    Aw = A / e[:, None]
    cov = np.linalg.pinv(Aw.T @ Aw)
    a_s, a_c = p[5], p[6]                                   # alpha sin Om1, alpha cos Om1
    alpha = np.hypot(a_s, a_c)
    J = np.array([a_s, a_c]) / max(alpha, 1e-12)
    C = cov[5:7, 5:7]
    alpha_err = float(np.sqrt(J @ C @ J))
    Jo = np.array([a_c, -a_s]) / max(alpha ** 2, 1e-24)    # d(atan2(a_s, a_c))
    om_err = float(np.degrees(np.sqrt(Jo @ C @ Jo)))
    out.update(alpha1_mas=float(alpha), alpha1_err_mas=alpha_err, omega1_deg=float(np.degrees(np.arctan2(a_s, a_c)) % 180.0),
               omega1_err_deg=om_err, uwe=float(np.sqrt(c_all / max(len(y) - A.shape[1], 1))))
    no_inner = np.hstack([base] + blocks[2:])
    out["dchi2_inner"] = float(_lstsq(no_inner, y, e)[1] - c_all)
    pf, _ = _lstsq(np.hstack([base, inner_columns(obs, P1, t0_btjd, free_phase=True)] + blocks[2:]), y, e)
    out["inner_cos_ratio"] = float(np.hypot(pf[7], pf[8]) / max(np.hypot(pf[5], pf[6]), 1e-12))
    if have_outer:
        Bc, Gc, Ac, Fc = p[7:11]
        a2, i2, w2, O2 = campbell(Ac, Bc, Fc, Gc)
        out.update(a2_fit_mas=a2, i2_fit_deg=i2, omega2_fit_deg=w2, Omega2_fit_deg=O2,
                   dchi2_outer=float(_lstsq(np.hstack([base, inner]), y, e)[1] - c_all))
    return out


def astrometry_tests(obs, P2, tp_years=np.nan, e2=0.0, flux_by_transit=None, n_random=200, seed=0,
                     P1=np.nan, t0_btjd=np.nan):
    """Along-scan epoch astrometry of one source (ebatlas.dr4_astrometry.observations: per transit
    with the DR4 orbit catalog's cuts by default, or per CCD).

    dchi2_p2: Gaia's Keplerian shape at P2 (e, periastron in years since J2016 as in t_years)
    with free Thiele-Innes constants, against the 5-parameter fit; p_p2 the share of random
    periods (circular) doing as well; dchi2_p1: a circular orbit at P1 (a blend wobbling with the
    eclipses); vim_dchi2 / vim_p: residuals = (flux - 1)(a sin psi + b cos psi), the
    variability-induced mover model, if per-transit fluxes are given ({transit_id: relative flux}).
    With t0_btjd (TESS's primary-eclipse time) the eclipsing pair's own photocentre wobble at P1
    (edge-on, TESS phase: inner_columns) is part of the base model, so it cannot pass for P2.
    """
    from .dr4_astrometry import _design, _kepler_XY
    y = np.asarray(obs["w"], float); err = np.asarray(obs["w_err"], float)
    out = dict(n_al=int(len(y)), uwe=np.nan, dchi2_p2=np.nan, p_p2=np.nan, dchi2_p1=np.nan,
               vim_dchi2=np.nan, vim_p=np.nan)
    if len(y) < MIN_AL:
        return out
    base = _design(obs)
    if np.isfinite(P1) and np.isfinite(t0_btjd):
        base = np.hstack([base, inner_columns(obs, P1, t0_btjd)])
    nb = base.shape[1]
    _, c5 = _lstsq(base, y, err)
    s = np.sqrt(max(1.0, c5 / (len(y) - nb)))
    out["uwe"] = float(np.sqrt(c5 / (len(y) - nb)))
    e = err * s
    _, c5 = _lstsq(base, y, e)
    sp, cp = np.sin(obs["psi"]), np.cos(obs["psi"])
    ty = np.asarray(obs["t_years"], float)

    def dchi(P, ecc=0.0, T0=0.0):
        X, Y = _kepler_XY(ty, P, ecc, T0)
        A = np.column_stack([base, sp * X, sp * Y, cp * X, cp * Y])
        return c5 - _lstsq(A, y, e)[1]

    T0 = ((0.0 - tp_years) * 365.25 / P2) % 1.0 if np.isfinite(tp_years) else 0.0
    d0 = dchi(P2, e2 if np.isfinite(e2) else 0.0, T0) if np.isfinite(tp_years) else \
        max(dchi(P2, 0.0, x) for x in np.linspace(0, 1, 12, endpoint=False))
    rnd = random_periods(P2, n_random, seed=seed, exclude=(P1,))
    dr = np.array([dchi(P) for P in rnd])
    out.update(dchi2_p2=float(d0), p_p2=empirical_p(d0, dr))
    if np.isfinite(P1):
        out["dchi2_p1"] = float(dchi(P1))
    if flux_by_transit:
        tid = np.asarray(obs["transit_id"])
        df = np.array([flux_by_transit.get(int(x), np.nan) - 1.0 for x in tid])
        m = np.isfinite(df)
        if m.sum() >= 30 and np.nanstd(df[m]) > 0:
            A0 = base[m]
            A1 = np.column_stack([A0, df[m] * sp[m], df[m] * cp[m]])
            dv = _lstsq(A0, y[m], e[m])[1] - _lstsq(A1, y[m], e[m])[1]
            out["vim_dchi2"] = float(dv)
            out["vim_p"] = float(np.exp(-dv / 2))          # chi^2 with 2 dof
    return out


# ----------------------------------------------------------------------------- verdict

SPECTROSCOPIC = ("SB1", "SB2", "RVS", "AstroSpectroSB1", "AstroSpectroSB2", "SB1ScanAngleK1", "SB2ScanAngleK1",
                 "EclipsingSpectroSB1", "EclipsingSpectroSB2")
AST_MAX_P2_D = 700.0      # above ~1/3 of the DR4 baseline every long trial period fits the astrometry alike
RESID_MAX_P2_D = 27.0     # a second pair's eclipses can be folded on P2 only within a sector or so


def verdict(gaia_type, etv=None, rv=None, ast=None, resid=None, p_thresh=0.01, dyn_exclude=0.1, P2=np.nan):
    """(verdict, reasons) from the test dictionaries (any may be None).

    Which tests can speak against an orbit (fixed Dec 11 after the first full run):
    - the epoch RVs (outer orbit not needed, the alias test) only for solutions Gaia made from RVs
      (SPECTROSCOPIC): an astrometric orbit's K is usually below the RV noise, so RVs that do not
      need it say nothing;
    - an alias verdict only if neither the epoch astrometry nor the eclipse times support P2;
    - the epoch astrometry only for P2 < AST_MAX_P2_D (longer trial periods are all alike);
    - the residual light curve (a second pair's eclipses) only for P2 < RESID_MAX_P2_D, and only
      eclipse-like dips, not slow variability (spots and sector-to-sector systematics).
    """
    why = []
    st = str(gaia_type)
    spec = st in SPECTROSCOPIC
    gaia_ok = gaia_bad = False
    if ast is not None and np.isfinite(ast.get("vim_dchi2", np.nan)) and ast.get("vim_p", 1) < 1e-4 \
            and ast["vim_dchi2"] > ast.get("dchi2_p2", 0):
        return "blend", ["epoch astrometry follows the eclipses (variability-induced mover)"]
    ast_usable = ast is not None and np.isfinite(ast.get("p_p2", np.nan)) and \
        not (np.isfinite(P2) and P2 > AST_MAX_P2_D)
    ast_ok = ast_usable and ast["p_p2"] < p_thresh
    timing = None
    if etv is not None and etv.get("n_eclipses", 0) >= 12:
        if etv.get("p_p2", 1) < p_thresh:
            timing = "detected"
        elif np.isfinite(etv.get("dyn_ratio", np.nan)) and etv["dyn_ratio"] < dyn_exclude:
            timing = "excluded"
    alias = False
    if rv is not None and np.isfinite(rv.get("dbic_outer", np.nan)):
        if rv.get("dbic_outer", -1) > 10 and rv.get("p_p2", 1) < p_thresh:
            gaia_ok = True; why.append(f"epoch RVs need the outer orbit (ΔBIC {rv['dbic_outer']:.0f}, p {rv['p_p2']:.3f})")
        elif spec and rv.get("dbic_outer", 99) < 0:
            gaia_bad = True; why.append(f"epoch RVs do not need the outer orbit (ΔBIC {rv['dbic_outer']:.0f})")
            alias = rv.get("alias_ratio", 0) > 0.5
    if ast_usable:
        if ast_ok:
            gaia_ok = True; why.append(f"epoch astrometry shows P2 (p {ast['p_p2']:.3f})")
        elif ast["p_p2"] > 0.1:
            gaia_bad = True; why.append(f"epoch astrometry does not single out P2 (p {ast['p_p2']:.2f})")
    elif ast is not None and np.isfinite(P2) and P2 > AST_MAX_P2_D:
        why.append("epoch astrometry not used (P2 too long to single out)")
    if timing == "detected":
        why.append(f"eclipse times vary at P2 (p {etv['p_p2']:.3f}, {etv['amp_p2_s']:.0f} s)")
    elif timing == "excluded":
        why.append(f"eclipse times flat to {etv['amp_limit_s']:.0f} s, {1 / etv['dyn_ratio']:.0f}× below the predicted pull")
    elif etv is not None and etv.get("n_eclipses", 0) >= 12:
        why.append(f"eclipse times: no signal at P2, limit {etv.get('amp_limit_s', np.nan):.0f} s")
    if alias and not ast_ok and timing != "detected":
        return "alias", why + [f"the inner orbit sampled at Gaia's times gives {rv['alias_ratio']:.0%} of the P2 power"]
    second = (st.startswith("SB2") or st == "EclipsingSpectroSB2") or \
        (resid is not None and np.isfinite(P2) and P2 < RESID_MAX_P2_D and resid.get("dip_snr", 0) > 7)
    if timing == "excluded":
        if second:
            return "second_pair", why + ["two stars move at P2 but the EB does not respond"]
        return "excluded_by_timing", why
    if timing == "detected":
        # the eclipse times vary at Gaia's own period: independent of Gaia's data, so it stands even
        # when one of Gaia's epoch-data tests disagrees (said in the reasons)
        return "supported", why + (["(a Gaia epoch-data test disagrees)"] if gaia_bad and not gaia_ok else [])
    if gaia_bad and not gaia_ok:
        return ("second_pair" if second else "not_in_epoch_data"), why
    if gaia_ok:
        return "gaia_only", why
    return "undecided", why or ["no usable test"]
