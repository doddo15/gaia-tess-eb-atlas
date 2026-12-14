"""One hierarchical triple, shown from every side that sees its outer orbit: one panel per file.

    python scripts/showcase_triple.py TIC231922417.01
    python scripts/showcase_triple.py TIC231922417.01 --solution AstroSpectroSB1 --name tebc

The outer orbit is seen four independent ways, and each panel shows one of them:

lc_tess_gaia         the eclipsing pair: TESS light curve folded on P1, Gaia DR4 G epochs on top
etv_time, etv_fold   TESS eclipse times (one per eclipse) against time and folded on Gaia's P2, with the
                     light-time curve of Gaia's orbit (Gaia's period, eccentricity and periastron; the
                     amplitude fitted to TESS)
rv_two_orbits        Gaia epoch RVs folded on P2 with Gaia's orbit, and the eclipsing pair's own velocity
                     curve worked out from the eclipse times (antiphase when Gaia measured the third star)
astrometry_signal    Gaia epoch astrometry: along-scan offsets left after position, parallax, proper motion
                     and the eclipsing pair's own wobble, against what Gaia's outer orbit predicts
sky_orbit            the outer photocentre orbit on the sky from Gaia's elements; with epoch astrometry,
                     the direction of the eclipsing pair's orbit on the sky (step 18's edge-on wobble)
depth_by_sector      primary eclipse depth per TESS sector (a misaligned third star tilts the inner orbit,
                     and the eclipses change depth)

and card.md with the numbers (periods, separations, masses, amplitudes, step 16's tests, the mutual
inclination where measured).

Reads the same local files as step 16 (whose loaders it reuses): step 13's triples.csv, the catalog and
graded refit, cache/tess, cache/dr4_epoch_photometry, cache/dr4_epoch_rvs and
data/<name>/mirror/epoch_astrometry.parquet; step 16's per-eclipse timings and vetting.csv and step 18's
mutual.csv when they exist. Panels whose data are missing are skipped and say so. Writes
runs/<name>/showcase/<eb_id>/ (not in git: copy the panels you want elsewhere).
"""
import argparse
import importlib.util
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
from ebatlas.paths import SHARED, add_name_argument, fill_defaults
from ebatlas.tertiary_vetting import (DAY_S, depth_by_sector, eclipse_timings, inner_columns, joint_astrometric_fit,
                                      kepler_shape, mean_pairs, mutual_inclination_mc)
from ebatlas.triples import ltte_shape

C_KMS = 299792.458
AU_KM = 1.495978707e8
AU_RSUN = 215.032
GM_SUN_AU3_D2 = 2.9591220828559e-4          # G M_sun in au^3 / day^2
PREFER = ("AstroSpectroSB1", "Orbital", "OrbitalTargetedSearchValidated", "OrbitalTargetedSearch", "SB1", "SB2",
          "OrbitalAlternative", "OrbitalAlternativeValidated")


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def _s16():
    spec = importlib.util.spec_from_file_location("s16", Path(__file__).with_name("16_vet_tertiaries.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def thiele_innes(a, i, w, O):
    """Campbell (a, i, omega, Omega in degrees) to Thiele-Innes A, B, F, G (inverse of campbell())."""
    i, w, O = np.radians([i, w, O])
    return (a * (np.cos(w) * np.cos(O) - np.sin(w) * np.sin(O) * np.cos(i)),
            a * (np.cos(w) * np.sin(O) + np.sin(w) * np.cos(O) * np.cos(i)),
            a * (-np.sin(w) * np.cos(O) - np.cos(w) * np.sin(O) * np.cos(i)),
            a * (-np.sin(w) * np.sin(O) + np.cos(w) * np.cos(O) * np.cos(i)))


def masses_from_timing(amp_s, amp_err_s, k3, k3_err, P2, e, inc, n=20000, seed=0):
    """Both outer masses from the third star's K (Gaia) and the eclipsing pair's light-time amplitude
    (TESS, antiphase): K12 = 2 pi c |A| / (P2 sqrt(1 - e^2)), M sin^3 i = 1.0361e-7 (1 - e^2)^1.5
    (K12 + K3)^2 K_other P2 (km/s, d). Monte Carlo over A and K3; true masses with Gaia's i.
    Returns {name: (median, 16th, 84th percentile)}."""
    rng = np.random.default_rng(seed)
    ee = e if np.isfinite(e) else 0.0
    A = np.abs(rng.normal(amp_s, amp_err_s if np.isfinite(amp_err_s) else 0.0, n))
    K3 = rng.normal(k3, k3_err if np.isfinite(k3_err) else 0.0, n)
    K12 = 2 * np.pi * C_KMS * A / (P2 * 86400.0 * np.sqrt(1 - ee ** 2))
    f = 1.0361e-7 * (1 - ee ** 2) ** 1.5 * (K12 + K3) ** 2 * P2
    s3 = np.sin(np.radians(inc)) ** 3 if np.isfinite(inc) else 1.0
    out = {}
    for k, v in (("m12", f * K3 / s3), ("m3", f * K12 / s3), ("q", K12 / K3)):
        v = v[np.isfinite(v) & (K3 > 0)]
        out[k] = tuple(np.percentile(v, [50, 16, 84])) if len(v) else (np.nan,) * 3
    out["true"] = np.isfinite(inc)
    return out


def kepler_a_au(P_d, M_sun):
    return (GM_SUN_AU3_D2 * M_sun * P_d ** 2 / (4 * np.pi ** 2)) ** (1 / 3)


def pick_solution(t, eb, solution):
    rows = [r for r in t if str(r["eb_id"]) == eb and str(r["period_relation"]) == "outer"]
    if solution:
        rows = [r for r in rows if str(r["solution_type"]) == solution]
    if not rows:
        return None
    rank = lambda r: (PREFER.index(str(r["solution_type"])) if str(r["solution_type"]) in PREFER else 99,
                      -_f(r["significance"]) if "significance" in r.colnames and np.isfinite(_f(r["significance"])) else 0)
    return sorted(rows, key=rank)[0]


# ------------------------------------------------------------------ eclipse times

def load_timings(eb, eph, lc, atlas):
    f = Path(atlas) / "tertiary_vetting" / "timings" / f"{eb}_eclipse_timings.csv"
    if f.exists():
        t = Table.read(f, format="ascii.csv")
        return {k: np.asarray(t[k]) for k in t.colnames}, "step 16"
    if lc is None or not (eph.primary_width and np.isfinite(eph.primary_width)):
        return None, ""
    from ebatlas.templates import tess_template
    tt, ff = np.asarray(lc.t, float), np.asarray(lc.flux, float)
    tim = eclipse_timings(eph, tt, ff, lc.sector, lc.exptime, template=tess_template(eph, tt, ff))
    return tim, "measured here"


def fit_etv(tim, P2, tp, e, w, mode="all", quadratic=False, secondary_phase=0.5, clip=5.0):
    """Linear ephemeris (+ secondary offset, + quadratic for semi-detached) + A x light-time shape of
    Gaia's orbit; A free and signed (negative: the eclipsing pair moves opposite to the star whose
    elements Gaia gives). Errors scaled to chi^2_nu >= 1, 5-sigma clipping."""
    E, T, err = (np.asarray(tim[k], float) for k in ("E", "T", "err"))
    kind = np.asarray(tim["kind"]).astype(str)
    if mode == "mean_pairs":
        E, T, err, kind = mean_pairs(E, T, err, kind, secondary_phase=secondary_phase)
    ok = np.isfinite(T) & np.isfinite(err) & (err > 0)
    E, T, err, kind = E[ok], T[ok], err[ok], kind[ok]
    sec = kind == "secondary"
    Ec = E - np.median(E)
    cols = [np.ones(len(E)), Ec]
    if sec.any() and (~sec).any():
        cols.append(sec.astype(float))
    if quadratic:
        cols.append(Ec ** 2)
    base = np.column_stack(cols)
    sh = ltte_shape(T, P2, tp, e, w)
    A = np.column_stack([base, sh])
    keep = np.ones(len(T), bool)
    for _ in range(4):
        Aw, yw = A[keep] / err[keep, None], T[keep] / err[keep]
        p, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
        r = (T - A @ p) / err
        s = np.sqrt(max(1.0, np.sum(r[keep] ** 2) / max(keep.sum() - A.shape[1], 1)))
        new = np.abs(r) < clip * s
        if (new == keep).all():
            break
        keep = new
    cov = np.linalg.pinv(Aw.T @ Aw) * s ** 2
    amp, amp_err = p[-1] * DAY_S, np.sqrt(cov[-1, -1]) * DAY_S
    oc = (T - base @ p[:-1]) * DAY_S
    return dict(T=T, oc=oc, err=err * DAY_S * s, keep=keep, sec=sec, amp=float(amp), amp_err=float(amp_err),
                n=int(keep.sum()), chi2nu_scale=float(s))


def binned(x, y, err, edges):
    xc, yc, ec = [], [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (x >= lo) & (x < hi) & np.isfinite(y)
        if m.sum() < 3:
            continue
        w = 1 / err[m] ** 2
        mu = np.sum(w * y[m]) / np.sum(w)
        sem = max(np.sqrt(1 / np.sum(w)), np.std(y[m]) / np.sqrt(m.sum()))
        xc.append(np.mean(x[m])); yc.append(mu); ec.append(sem)
    return np.array(xc), np.array(yc), np.array(ec)


def etv_figures(fit, P2, tp, e, w, out):
    T, oc, err, keep = fit["T"], fit["oc"], fit["err"], fit["keep"]
    model = lambda t: fit["amp"] * ltte_shape(t, P2, tp, e, w)
    # folded on P2
    ph = ((T - tp) / P2) % 1.0
    xb, yb, eb = binned(ph[keep], oc[keep], err[keep], np.linspace(0, 1, 21))
    fig, ax = new_figure(3.4, 2.8)
    ax.plot(ph[keep], oc[keep], ".", ms=1.5, color=LIGHT, rasterized=True, zorder=0)
    ax.errorbar(xb, yb, eb, fmt="o", ms=3.5, color=INK, elinewidth=0.8, capsize=0, zorder=3)
    pp = np.linspace(0, 1, 400)
    ax.plot(pp, model(tp + pp * P2), "-", lw=1.4, color=ACCENT, zorder=2)
    lim = 1.6 * max(np.nanmax(np.abs(yb) + eb) if len(yb) else 0, abs(fit["amp"]) * 1.2, 1.0)
    ax.set_ylim(-lim, lim); ax.set_xlim(0, 1)
    ax.axhline(0, color=LIGHT, lw=0.6, zorder=0)
    ax.set_xlabel(rf"Phase of the outer orbit ($P_2$ = {P2:.1f} d)")
    ax.set_ylabel(r"Eclipse time $O-C$ (s)")
    save(fig, out / "etv_fold")
    # against time: binned in 4-day steps, the model drawn only where TESS observed
    fig, ax = new_figure(7.0, 2.6)
    ax.plot(T[keep], oc[keep], ".", ms=1.2, color=LIGHT, rasterized=True, zorder=0)
    edges = np.arange(T.min() - 1e-6, T.max() + 4.0, 4.0)
    xb, yb, eb = binned(T[keep], oc[keep], err[keep], edges)
    ax.errorbar(xb, yb, eb, fmt="o", ms=2.8, color=INK, elinewidth=0.7, capsize=0, zorder=3)
    order = np.sort(T)
    cuts = np.where(np.diff(order) > 5.0)[0]
    for seg in np.split(order, cuts + 1):
        tt = np.linspace(seg[0] - 1, seg[-1] + 1, max(50, int((seg[-1] - seg[0]) * 5)))
        ax.plot(tt, model(tt), "-", lw=1.2, color=ACCENT, zorder=2)
    ax.set_ylim(-lim, lim)
    ax.axhline(0, color=LIGHT, lw=0.6, zorder=0)
    ax.set_xlabel("BTJD"); ax.set_ylabel(r"Eclipse time $O-C$ (s)")
    save(fig, out / "etv_time")


# ------------------------------------------------------------------ light curve, depths

def gaia_photometry(cache, sid):
    f = Path(cache) / f"{sid}.ecsv"
    if not f.exists():
        return None
    tab = Table.read(f)
    band = np.char.lower(np.asarray(tab["band"]).astype(str))
    m = (band == "g") & np.isfinite(np.asarray(tab["flux"], float))
    if "rejected" in tab.colnames:
        m &= np.asarray(tab["rejected"]).astype(str) != "True"
    if "btjd" in tab.colnames:
        t = np.asarray(tab["btjd"], float)
    else:
        from ebatlas.ephemeris import gaia_time_to_btjd
        t = gaia_time_to_btjd(np.asarray(tab["time_gaia"], float))
    return t[m], np.asarray(tab["flux"], float)[m]


def _centred_phase(eph, t):
    return ((np.asarray(t, float) - eph.t0) / eph.period + 0.25) % 1.0 - 0.25


def _out_of_eclipse(eph, ph):
    w1 = eph.primary_width if eph.primary_width and np.isfinite(eph.primary_width) else 0.1
    w2 = eph.secondary_width if getattr(eph, "secondary_width", None) and np.isfinite(eph.secondary_width) else w1
    s = eph.secondary_phase if np.isfinite(eph.secondary_phase) else 0.5
    return (np.abs(ph) > w1) & (np.abs(ph - s) > w2)


def lc_figure(eph, lc, gaia, out):
    tt, ff = np.asarray(lc.t, float), np.asarray(lc.flux, float)
    ok = np.isfinite(tt) & np.isfinite(ff)
    tt, ff = tt[ok], ff[ok]
    ph = _centred_phase(eph, tt)
    oot = _out_of_eclipse(eph, ph)
    ff = ff / np.median(ff[oot] if oot.sum() > 100 else ff)
    fig, ax = new_figure(3.4, 2.8)
    sub = np.random.default_rng(0).permutation(len(ph))[:60000]
    ax.plot(ph[sub], ff[sub], ".", ms=0.8, color=LIGHT, rasterized=True, zorder=0, label="_")
    edges = np.linspace(-0.25, 0.75, 301)
    idx = np.digitize(ph, edges) - 1
    med = np.array([np.median(ff[idx == k]) if np.any(idx == k) else np.nan for k in range(300)])
    ax.plot(0.5 * (edges[1:] + edges[:-1]), med, "-", lw=1.0, color=INK, label="TESS")
    if gaia is not None and len(gaia[0]):
        pg = _centred_phase(eph, gaia[0])
        og = _out_of_eclipse(eph, pg)
        fg = gaia[1] / np.median(gaia[1][og] if og.sum() >= 5 else gaia[1])
        ax.plot(pg, fg, "o", ms=3.0, mfc=ACCENT, mec="white", mew=0.4, label=r"Gaia $G$", zorder=3)
    ax.set_xlim(-0.25, 0.75)
    lo = np.nanpercentile(ff, 0.5)
    ax.set_ylim(lo - 0.08 * (1.02 - lo), 1.02 + 0.08 * (1.02 - lo))
    ax.set_xlabel(rf"Phase ($P_1$ = {eph.period:.5f} d)"); ax.set_ylabel("Relative flux")
    ax.legend(loc="lower right", markerscale=1.2)
    save(fig, out / "lc_tess_gaia")


def depth_figure(depth, out):
    secs, dep, derr, chi2nu = depth
    if not len(secs):
        return False
    fig, ax = new_figure(3.4, 2.4)
    ax.axhline(1, color=LIGHT, lw=0.8, zorder=0)
    ax.errorbar(secs, dep, derr, fmt="o", ms=3.5, color=INK, elinewidth=0.8, capsize=0)
    span = max(0.03, 1.5 * np.nanmax(np.abs(dep - 1) + derr))
    ax.set_ylim(1 - span, 1 + span)
    ax.set_xlabel("TESS sector"); ax.set_ylabel("Primary depth / mean")
    save(fig, out / "depth_by_sector")
    return True


# ------------------------------------------------------------------ Gaia RVs

def rv_figure(rv, P2, tp, e, w, k_gaia, amp_etv, out):
    """Epoch RVs folded on P2 with Gaia's orbit shape (gamma and K fitted), and the eclipsing pair's
    velocity from the eclipse times: K12 = 2 pi c |A| / (P2 sqrt(1 - e^2)), sign from A."""
    t, v, err = rv["t"], rv["rv"], rv["err"]
    ok = np.isfinite(t) & np.isfinite(v) & np.isfinite(err) & (err > 0)
    t, v, err = t[ok], v[ok], err[ok]
    if len(t) < 5:
        return None
    sh, _ = kepler_shape(t, P2, tp, e, w)
    A = np.column_stack([np.ones(len(t)), sh])
    p, *_ = np.linalg.lstsq(A / err[:, None], v / err, rcond=None)
    r = (v - A @ p) / err
    s = np.sqrt(max(1.0, np.sum(r ** 2) / max(len(t) - 2, 1)))
    cov = np.linalg.pinv((A / err[:, None]).T @ (A / err[:, None])) * s ** 2
    gamma, k_fit, k_err = p[0], p[1], np.sqrt(cov[1, 1])
    ee = e if np.isfinite(e) else 0.0
    k12 = 2 * np.pi * C_KMS * abs(amp_etv) / (P2 * 86400.0 * np.sqrt(1 - ee ** 2)) if np.isfinite(amp_etv) else np.nan
    fig, ax = new_figure(3.4, 2.8)
    pp = np.linspace(0, 1, 400)
    shp, _ = kepler_shape(tp + pp * P2, P2, tp, e, w)
    ax.plot(pp, k_fit * shp, "-", lw=1.4, color=INK, zorder=2)
    ax.errorbar(((t - tp) / P2) % 1.0, v - gamma, err * s, fmt="o", ms=3.0, color=INK, elinewidth=0.6, capsize=0,
                label="Gaia RVS", zorder=3)
    if np.isfinite(k12):
        ax.plot(pp, np.sign(amp_etv) * k12 * shp, "--", lw=1.4, color=ACCENT,
                label="Eclipsing pair (from TESS timing)", zorder=2)
    ax.axhline(0, color=LIGHT, lw=0.6, zorder=0)
    ax.set_xlim(0, 1)
    ax.set_xlabel(rf"Phase of the outer orbit ($P_2$ = {P2:.1f} d)")
    ax.set_ylabel(r"Radial velocity $-\ \gamma$ (km s$^{-1}$)")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.01), ncol=2, fontsize=7, handlelength=1.8,
              columnspacing=1.0, borderaxespad=0.0)
    save(fig, out / "rv_two_orbits")
    return dict(gamma=float(gamma), k_fit=float(k_fit), k_err=float(k_err), k12=float(k12), n_rv=int(len(t)),
                k_gaia=k_gaia)


# ------------------------------------------------------------------ Gaia astrometry

def astrometry_figure(obs, P1, t0, P2, tp_btjd, e, out):
    """Along-scan offsets after position, parallax, proper motion and the inner edge-on wobble, per
    transit, against the outer orbit's prediction at the same transit (Gaia's P2, e, periastron;
    Thiele-Innes constants fitted)."""
    from ebatlas.dr4_astrometry import _design, _kepler_XY
    y, err = np.asarray(obs["w"], float), np.asarray(obs["w_err"], float)
    ty = np.asarray(obs["t_years"], float)
    tp_years = (tp_btjd - 389.0) / 365.25
    T0 = ((0.0 - tp_years) * 365.25 / P2) % 1.0
    X, Y = _kepler_XY(ty, P2, e if np.isfinite(e) else 0.0, T0)
    sp, cp = np.sin(obs["psi"]), np.cos(obs["psi"])
    base = np.hstack([_design(obs), inner_columns(obs, P1, t0)])
    outer = np.column_stack([sp * X, sp * Y, cp * X, cp * Y])
    A = np.hstack([base, outer])
    p, *_ = np.linalg.lstsq(A / err[:, None], y / err, rcond=None)
    nb = base.shape[1]
    m_out = outer @ p[nb:]
    resid = y - base @ p[:nb]
    tid = np.asarray(obs["transit_id"])
    xs, ys, es = [], [], []
    for k in np.unique(tid):
        m = tid == k
        w = 1 / err[m] ** 2
        xs.append(np.mean(m_out[m])); ys.append(np.sum(w * resid[m]) / np.sum(w)); es.append(np.sqrt(1 / np.sum(w)))
    xs, ys, es = map(np.array, (xs, ys, es))
    rr = np.sum(((ys - xs) / es) ** 2) / max(len(xs) - 4, 1)
    es = es * np.sqrt(max(rr, 1.0))
    fig, ax = new_figure(3.0, 3.0)
    lim = 1.15 * np.nanmax(np.abs(np.concatenate([xs, ys])))
    ax.plot([-lim, lim], [-lim, lim], "-", lw=0.8, color=LIGHT, zorder=0)
    ax.errorbar(xs, ys, es, fmt="o", ms=2.8, color=INK, elinewidth=0.5, capsize=0)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.set_xlabel("Outer orbit, predicted (mas)"); ax.set_ylabel("Along-scan offset, measured (mas)")
    save(fig, out / "astrometry_signal")
    return dict(n_transits=int(len(xs)))


def sky_figure(a0, inc, omega, node, e, inner_node, out):
    """Photocentre orbit on the sky from Gaia's elements (east to the left); periastron marked, the
    arrow shows the direction of motion; dashed: the eclipsing pair's orbit, edge-on, seen as a line
    at position angle Omega1 (when measured)."""
    Aa, Bb, Ff, Gg = thiele_innes(a0, inc, omega, node)
    ee = e if np.isfinite(e) else 0.0
    E = np.linspace(0, 2 * np.pi, 600)
    X, Y = np.cos(E) - ee, np.sqrt(1 - ee ** 2) * np.sin(E)
    dra, ddec = Bb * X + Gg * Y, Aa * X + Ff * Y
    fig, ax = new_figure(3.0, 3.0)
    lim = 1.25 * np.max(np.hypot(dra, ddec))
    if np.isfinite(inner_node):
        s, c = np.sin(np.radians(inner_node)), np.cos(np.radians(inner_node))
        ax.plot([-lim * s, lim * s], [-lim * c, lim * c], "--", lw=1.0, color=ACCENT,
                label="Eclipsing pair's orbit (edge-on)")
    ax.plot(dra, ddec, "-", lw=1.4, color=INK, label="Outer orbit (photocentre)")
    ax.plot([0], [0], "+", ms=8, color=MUTED, mew=1.0)
    ax.plot(dra[0], ddec[0], "o", ms=4, color=INK)
    k = 40
    ax.annotate("", xy=(dra[k + 8], ddec[k + 8]), xytext=(dra[k], ddec[k]),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=9))
    ax.set_xlim(lim, -lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ax.set_xlabel(r"$\Delta\alpha^*$ (mas)"); ax.set_ylabel(r"$\Delta\delta$ (mas)")
    ax.legend(loc="lower left", fontsize=7)
    save(fig, out / "sky_orbit")


# ------------------------------------------------------------------ card

def _pm(x, err):
    """x ± err with as many decimals as the error needs (at most two)."""
    nd = 0 if err >= 10 else (1 if err >= 1 else 2)
    return f"{x:+.{nd}f} ± {err:.{nd}f}"


WHOSE = {"tertiary": "the third star", "eb": "the eclipsing pair", "neither": "neither fits",
         "undetermined": "undetermined"}


def card(eb, r, eph, fit, rvres, inner, mutual, vet, notes, out):
    P1, P2 = _f(r["tess_period"]), _f(r["gaia_period"])
    g = lambda k: _f(r[k]) if k in r.colnames else np.nan
    plx = g("parallax")
    m12 = g("m12_dyn") if np.isfinite(g("m12_dyn")) else g("m12_sin3i")
    m3 = g("m3_dyn") if np.isfinite(g("m3_dyn")) else g("m3_sin3i")
    sfx = "" if np.isfinite(g("m12_dyn")) else " sin³i"
    L = [f"# {eb.replace('TIC', 'TIC ')}", "",
         f"Gaia DR4 {r['dr4_source_id']}, solution {r['solution_type']} (step 13 class {r['triple_class']}"
         + (f", step 16 verdict {vet['verdict']}" if vet else "") + ")", "",
         "## Architecture", "",
         f"- Inner (eclipsing) pair: P1 = {P1:.6f} d (TESS)",
         f"- Outer orbit: P2 = {P2:.2f} d, e2 = {g('eccentricity'):.3f}, i2 = {g('inclination'):.1f}°, "
         f"Ω2 = {g('node_deg'):.1f}° (Gaia); P2/P1 = {P2 / P1:.0f}"]
    if np.isfinite(plx) and plx > 0:
        L.append(f"- Parallax {plx:.3f} mas ({1000 / plx:.0f} pc); photocentre orbit a0 = {g('a0'):.3f} mas, "
                 f"Gaia significance {g('significance'):.0f}")
    if np.isfinite(m12) and np.isfinite(m3):
        a_out, a_in = kepler_a_au(P2, m12 + m3), kepler_a_au(P1, m12)
        L += [f"- Masses (Gaia K + TESS light time{', with Gaia i' if not sfx else ''}): M12 = {m12:.2f}{sfx} M☉, "
              f"M3 = {m3:.2f}{sfx} M☉, M3/M12 = {g('q_out'):.2f}; the third star gives {g('beta_g'):.0%} of the G light",
              f"- Separations (Kepler): inner {a_in * AU_RSUN:.1f} R☉ ({a_in:.4f} au), outer {a_out:.3f} au; "
              f"ratio {a_out / a_in:.0f}"]
        if np.isfinite(plx) and plx > 0:
            L.append(f"- Outer separation on the sky {a_out * plx:.2f} mas")
    if np.isfinite(g("stability_margin")):
        L.append(f"- Stability (Mardling & Aarseth): margin {g('stability_margin'):.1f}")
    L += ["", "## The outer orbit, four ways", ""]
    if fit is not None:
        L.append(f"- TESS eclipse times: light-time amplitude {_pm(fit['amp'], fit['amp_err'])} s at Gaia's "
                 f"phase from {fit['n']} eclipses (negative: the pair moves opposite to the star Gaia's elements "
                 f"describe); step 13 (sector timings) {g('ltte_amp_s'):+.0f} ± {g('ltte_amp_err_s'):.0f} s; "
                 f"Gaia's RV orbit implies {g('ltte_pred_rv_s'):.0f} s for the star it measured; predicted "
                 f"dynamical term {g('dyn_etv_s'):.0f} s")
    k3 = g("k1")
    if fit is not None and fit["amp"] < 0 and np.isfinite(k3) and str(r["rv_star"] if "rv_star" in r.colnames else "") == "tertiary":
        mm = masses_from_timing(fit["amp"], fit["amp_err"], k3, g("k1_error"), P2, g("eccentricity"), g("inclination"))
        q = lambda x: f"{x[0]:.2f} (+{x[2] - x[0]:.2f} / −{x[0] - x[1]:.2f})"
        L.append(f"- Masses from this per-eclipse amplitude and Gaia's K = {k3:.1f} km/s"
                 + (f" (± {g('k1_error'):.1f})" if np.isfinite(g("k1_error")) else "")
                 + f"{', with Gaia i' if mm['true'] else ' (× sin³i)'}: M12 = {q(mm['m12'])} M☉, "
                 f"M3 = {q(mm['m3'])} M☉, M3/M12 = {q(mm['q'])}")
    if rvres is not None:
        L.append(f"- Gaia epoch RVs: K = {rvres['k_fit']:.1f} ± {rvres['k_err']:.1f} km/s from {rvres['n_rv']} "
                 f"epochs (Gaia's solution {rvres['k_gaia']:.1f} km/s); the eclipsing pair from TESS: "
                 f"K12 = {rvres['k12']:.1f} km/s; whose lines Gaia measured (step 13): "
                 f"{WHOSE.get(str(r['rv_star']), str(r['rv_star'])) if 'rv_star' in r.colnames else 'not known'}")
    if inner is not None:
        L.append(f"- Gaia epoch astrometry: outer orbit Δχ² = {inner['dchi2_outer']:.0f} on top of the "
                 f"five-parameter model and the inner wobble; refitted a = {inner['a2_fit_mas']:.3f} mas, "
                 f"i = {inner['i2_fit_deg']:.0f}°, Ω = {inner['Omega2_fit_deg']:.0f}°")
    if vet:
        L.append(f"- Step 16: eclipse times p = {vet.get('etv_p_p2', np.nan):.3f} at P2, RV ΔBIC (outer orbit) "
                 f"{vet.get('rv_dbic_outer', np.nan):.0f}, astrometry p = {vet.get('ast_p_p2', np.nan):.3f} "
                 "(p = 0.005 is the smallest 200 random periods can give)")
    L += ["", "## Mutual inclination", ""]
    if mutual is not None:
        L.append(f"- Step 18 ({mutual['method']}): i_m = {_f(mutual['i_m_deg']):.0f}° "
                 f"(+{_f(mutual['i_m_hi']) - _f(mutual['i_m_deg']):.0f} / −{_f(mutual['i_m_deg']) - _f(mutual['i_m_lo']):.0f})"
                 if all(k in mutual.colnames for k in ("i_m_lo", "i_m_hi")) else
                 f"- Step 18 ({mutual['method']}): i_m = {_f(mutual['i_m_deg']):.0f}°")
    if inner is not None and inner.get("usable"):
        L.append(f"- Here: inner wobble α1 = {inner['alpha1_mas'] * 1000:.0f} ± {inner['alpha1_err_mas'] * 1000:.0f} µas "
                 f"along position angle Ω1 = {inner['omega1_deg']:.0f} ± {inner['omega1_err_deg']:.0f}°"
                 + (f" (implied |B−β| = {inner['bb']:.2f})" if np.isfinite(inner.get("bb", np.nan)) else "")
                 + f"; i_m = {inner['im'][0]:.0f}° ({inner['im'][1]:.0f}–{inner['im'][2]:.0f}°, i1 80–90°, "
                 "Gaia's i2 and Ω2 errors not included)")
    elif inner is not None:
        L.append(f"- The inner wobble is not measured well enough here ({inner.get('why', '')}); no mutual inclination")
    if mutual is None and inner is None:
        L.append("- Not measured (no epoch astrometry and no step-18 row)")
    if notes:
        L += ["", "## Not shown", ""] + [f"- {n}" for n in notes]
    (out / "card.md").write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("eb", help="eb_id, e.g. TIC231922417.01")
    ap.add_argument("--solution", help="Gaia solution type (default: the most informative outer one)")
    ap.add_argument("--atlas"); ap.add_argument("--catalog"); ap.add_argument("--refit")
    ap.add_argument("--tess-cache", default=SHARED["tess_cache"])
    ap.add_argument("--rv-cache", default=SHARED["rv_cache"])
    ap.add_argument("--phot-cache", default=SHARED["dr4_epoch_cache"])
    ap.add_argument("--astrometry", help="default data/<name>/mirror/epoch_astrometry.parquet")
    ap.add_argument("--bary", choices=("add", "none"), default="add")
    ap.add_argument("--out", help="default runs/<name>/showcase/<eb_id>")
    ap.add_argument("--min-snr", type=float, default=4.0)
    ap.add_argument("--max-b-minus-beta", type=float, default=0.6)
    ap.add_argument("--astrometry-level", choices=("transit", "ccd"), default="transit",
                    help="one position per transit with the DR4 catalog's cuts (default) or every AF CCD")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded")
    if a.astrometry is None:
        a.astrometry = str(Path(paths.data_dir) / "mirror" / "epoch_astrometry.parquet")
    out = Path(a.out) if a.out else Path(paths.runs_dir) / "showcase" / a.eb
    out.mkdir(parents=True, exist_ok=True)
    tf = Path(a.atlas) / "triples" / "triples.csv"
    if not tf.exists():
        raise SystemExit(f"{tf} not found: run scripts/13_triples.py first")
    r = pick_solution(Table.read(tf, format="ascii.csv"), a.eb, a.solution)
    if r is None:
        raise SystemExit(f"{a.eb}: no outer Gaia solution in {tf}")
    s16 = _s16()
    eph_by, morph = s16.load_ephemerides(a.catalog, a.name, a.refit)
    if a.eb not in eph_by:
        raise SystemExit(f"{a.eb}: not in the catalog")
    tic, eph = eph_by[a.eb]
    mclass = morph.get(a.eb, (np.nan, "unknown", "none"))[1]
    sid = int(r["dr4_source_id"])
    P1, P2 = _f(r["tess_period"]), _f(r["gaia_period"])
    tp, e = _f(r["t_periastron_btjd"]), _f(r["eccentricity"])
    e = e if np.isfinite(e) else 0.0
    w = np.radians(_f(r["omega_deg"])) if np.isfinite(_f(r["omega_deg"])) else 0.0
    print(f"{a.eb}: {r['solution_type']} P2 = {P2:.2f} d, inner pair {mclass}; writing {out}")
    notes = []

    from ebatlas.tess import NotDownloaded, fetch_tess_lc
    try:
        lc = fetch_tess_lc(tic, cache_dir=a.tess_cache, offline=True)
    except NotDownloaded:
        lc = None
    if lc is not None and not (eph.primary_width and np.isfinite(eph.primary_width)):
        from ebatlas.eclipses import measure_eclipses
        from ebatlas.ephemeris_fit import _with_geometry
        eph = _with_geometry(eph, measure_eclipses(eph, np.asarray(lc.t, float), np.asarray(lc.flux, float)))

    if lc is not None:
        lc_figure(eph, lc, gaia_photometry(a.phot_cache, sid), out)
        from ebatlas.templates import tess_template
        tt, ff = np.asarray(lc.t, float), np.asarray(lc.flux, float)
        if eph.primary_width and np.isfinite(eph.primary_width):
            if not depth_figure(depth_by_sector(eph, tt, ff, lc.sector, template=tess_template(eph, tt, ff)), out):
                notes.append("depth_by_sector: fewer than two usable sectors")
    else:
        notes.append(f"lc_tess_gaia, depth_by_sector: TIC {tic} not in {a.tess_cache}")

    fit = None
    tim, src = load_timings(a.eb, eph, lc, a.atlas)
    if tim is not None and np.isfinite(tp) and len(tim["T"]) >= 10:
        fit = fit_etv(tim, P2, tp, e, w, mode="mean_pairs" if mclass == "overcontact" else "all",
                      quadratic=mclass == "semidetached", secondary_phase=eph.secondary_phase)
        etv_figures(fit, P2, tp, e, w, out)
        print(f"  eclipse times ({src}): A = {_pm(fit['amp'], fit['amp_err'])} s from {fit['n']} eclipses")
    else:
        notes.append("etv_time, etv_fold: no eclipse timings (run step 16 for this EB) or no Gaia periastron time")

    rvres = None
    rv = s16.load_rvs(a.rv_cache, sid, a.bary == "add")
    if rv is not None and np.isfinite(tp):
        rvres = rv_figure(rv, P2, tp, e, w, _f(r["k1"]), fit["amp"] if fit else np.nan, out)
    if rvres is None:
        notes.append(f"rv_two_orbits: no epoch RVs for {sid} in {a.rv_cache}")

    inner = None
    obs = s16.Astrometry(a.astrometry, level=a.astrometry_level).obs(sid)
    if obs is not None and np.isfinite(tp):
        astrometry_figure(obs, P1, eph.t0, P2, tp, e, out)
        tp_years = (tp - 389.0) / 365.25
        inner = joint_astrometric_fit(obs, P1, eph.t0, P2, tp_years, e)
        snr = inner["alpha1_mas"] / inner["alpha1_err_mas"] if inner["alpha1_err_mas"] > 0 else 0.0
        m12 = _f(r["m12_dyn"]) if "m12_dyn" in r.colnames and np.isfinite(_f(r["m12_dyn"])) else \
            (_f(r["m_eb"]) if "m_eb" in r.colnames else np.nan)
        plx = _f(r["parallax"]) if "parallax" in r.colnames else np.nan
        inner["bb"] = inner["alpha1_mas"] / (kepler_a_au(P1, m12) * plx) if np.isfinite(m12) and plx > 0 else np.nan
        why = []
        if snr < a.min_snr:
            why.append(f"α1/σ = {snr:.1f} < {a.min_snr:g}")
        if not inner["inner_cos_ratio"] < 0.5:
            why.append("phase disagrees with TESS")
        if np.isfinite(inner["bb"]) and inner["bb"] > a.max_b_minus_beta:
            why.append(f"implied |B−β| = {inner['bb']:.2f}, more than two stars can make")
        inner["usable"] = not why
        inner["why"] = "; ".join(why)
        if inner["usable"]:
            inner["im"] = mutual_inclination_mc(inner["omega1_deg"], inner["omega1_err_deg"], _f(r["inclination"]),
                                                0.0, _f(r["node_deg"]), 0.0)
    else:
        notes.append(f"astrometry_signal: no epoch astrometry for {sid} ({a.astrometry})")

    a0, inc, node = (_f(r[k]) if k in r.colnames else np.nan for k in ("a0", "inclination", "node_deg"))
    if all(np.isfinite([a0, inc, node])):
        sky_figure(a0, inc, _f(r["omega_deg"]), node, e,
                   inner["omega1_deg"] if inner is not None and inner.get("usable") else np.nan, out)
    else:
        notes.append("sky_orbit: Gaia gives no astrometric elements for this solution")

    mutual = None
    mf = Path(a.atlas) / "mutual_inclinations" / "mutual.csv"
    if mf.exists():
        m = Table.read(mf, format="ascii.csv")
        hit = [x for x in m if str(x["eb_id"]) == a.eb and np.isfinite(_f(x["i_m_deg"]))
               and ("physical" not in m.colnames or str(x["physical"]) == "True")]
        mutual = hit[0] if hit else None
    vet = None
    vf = Path(a.atlas) / "tertiary_vetting" / "vetting.csv"
    if vf.exists():
        v = Table.read(vf, format="ascii.csv")
        hit = [x for x in v if str(x["eb_id"]) == a.eb and str(x["solution_type"]) == str(r["solution_type"])]
        vet = {k: (hit[0][k] if k == "verdict" else _f(hit[0][k])) for k in v.colnames
               if k in ("verdict", "etv_p_p2", "rv_dbic_outer", "ast_p_p2")} if hit else None
    card(a.eb, r, eph, fit, rvres, inner, mutual, vet, notes, out)
    for n in notes:
        print(f"  skipped {n}")
    print(f"  wrote {', '.join(sorted(p.stem for p in out.glob('*.png')))} and card.md")


if __name__ == "__main__":
    main()
