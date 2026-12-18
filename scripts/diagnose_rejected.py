"""Why were orbits rejected? Diagnostics for step-20 fits marked bad by eye or set aside by its own cuts.

    python scripts/diagnose_rejected.py                       # every EB with no good fit, plus flagged good ones
    python scripts/diagnose_rejected.py --eb TIC369506001.01 TIC302457456.01
    python scripts/diagnose_rejected.py --all                 # every EB step 20 fitted
    python scripts/diagnose_rejected.py --tables-only         # skip the eclipse times (seconds)

For each EB the fit its by-eye verdict was given to (the most significant one if several), else its most
significant fit, is checked two ways.

From step 20's tables alone (atlas/<name>/joint/fits.csv and periodogram.csv, vetting/<name>/joint_*_<vetter>.csv):
  - the light-time amplitude against the largest any third body can give at that P2 (triples.max_ltte_amplitude)
    and against the largest dynamical timing amplitude, (1/2 pi) q P1^2 / P2 (1 - e^2)^-3/2 with q = M3/Mtot up to
    `--q-dyn` (0.6): the third body's pull on the inner orbit, which step 20 does not model and which dominates
    over light time in compact triples (Borkovits et al. 2016);
  - dynamical stability of the fitted orbit (Mardling & Aarseth 2001, coplanar, M3/M12 = 0.5);
  - P2 against the span of the data; e at step 20's 0.85 cut or 0.95 wall; P2 at the edge of the fit's window;
  - Gaia's own outer orbit at the same period, and how strongly each data set sees the orbit.
From the eclipse times (step 16's or step 20's files) and the TESS light curves (cache/tess):
  - railing: the timing code searches only +-0.25 eclipse widths around the ephemeris' prediction, so eclipses
    measured near that edge mean the ephemeris has drifted away from the eclipses at those epochs, and their
    times are pinned to the window, not measured;
  - offsets per sector, per pipeline (SPOC, TESS-SPOC, QLP) and per exposure time against the linear (+ quadratic)
    ephemeris, and how much of the orbit's Delta chi^2 survives once sector offsets are removed (for P2 shorter
    than two sectors a real orbit shows within sectors);
  - cadence beating: O-C against where the eclipse falls within the exposure grid (sin and cos of that phase, per
    exposure time). A template fit to integrated exposures is biased by where the samples land on ingress and
    egress, and the bias repeats with the beat period P1 / |P1/dt - round(P1/dt)| (and its harmonics); also
    whether P2, 2 P2 or P2/2 is such a beat period;
  - primaries and secondaries fitted separately at the orbit's period: light time and the dynamical pull move
    both alike, apsidal motion, spots and blended light move them differently.

Each EB gets one class (CLASSES: what to do with it and why) and a sentence for the paper. Classes that keep
the system say what evidence remains. Writes runs/<name>/rejected_diagnostics/ (diagnostics.csv, pages/<eb_id>.png)
and vetting/<name>/rejected_diagnostics_report.md.
"""
import argparse
import csv
import importlib.util
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from ebatlas.paths import SHARED, add_name_argument, fill_defaults
from ebatlas.triples import max_ltte_amplitude

DAY_S = 86400.0
SIG = 25.0                      # Delta chi^2 counted as a signal (step 20's SIGNAL_DCHI2)
STRONG_GAIA = 1000.0            # Delta chi^2 of Gaia's data that no one doubts
GAIA_MATCH = 0.02               # |P2 / Gaia's P2 - 1| below this: the same orbit
LONG = 0.8                      # P2 above this fraction of the data span: orbit not covered
RAIL = 0.8                      # |offset| above this fraction of the search half-window: pinned
RAIL_FRAC = 0.2                 # EBs with more pinned eclipses than this: ephemeris drift
BEAT_TOL = 0.02
GAIA_MATCH_MIN = 100.0          # Delta chi^2 of Gaia's data enough when the period matches Gaia's own orbit
PILEUP = (97.7, 102.3)          # periods where one-data-set fits pile up (Dec 17 run; see pileup_stats)
CADENCES_S = (20, 120, 200, 600, 1800)

# class: (action, paper sentence; {fields} filled per EB)
CLASSES = {
    "triple_at_gaia_period": (
        "keep",
        "Gaia's own outer orbit has the period of the eclipse-time variations (P2 = {P2:.1f} d, Gaia {gaia_P2:.1f} d), "
        "so the third body is real; {triple_txt}"),
    "long_period_companion": (
        "keep",
        "Gaia's data see a companion strongly (Delta chi^2 {gaia_dchi2:.0f}) but the fitted period ({P2:.0f} d) is "
        "{span_frac:.1f} times the {span:.0f}-d span of the data: the orbit is not covered, so P2 is a lower limit "
        "and the other elements are not measured."),
    "gaia_orbit_recovered": (
        "keep",
        "Gaia's epoch data alone give the orbit (Delta chi^2 {gaia_dchi2:.0f}) at Gaia's period ({P2:.1f} d, Gaia "
        "{gaia_P2:.1f} d); the eclipse times neither confirm nor contradict it (Delta chi^2 {timing_dchi2:.0f}): "
        "evidence class 'gaia only', not a rejection."),
    "gaia_period_differs": (
        "check",
        "Gaia's data see a companion strongly (Delta chi^2 {gaia_dchi2:.0f}), but the fit's period ({P2:.0f} d) is not "
        "Gaia's ({gaia_P2:.0f} d): the companion is real, its period is not settled between the two."),
    "period_pileup": (
        "reject",
        "The period ({P2:.1f} d) falls where fits from one data set alone pile up ({pile_lo:.1f}-{pile_hi:.1f} d: "
        "{pile_n} such fits, {pile_excess:.0f} times the density at neighbouring periods, in Gaia-only and "
        "TESS-only fits alike), and only one data set sees it."),
    "cadence_beat": (
        "reject",
        "The eclipse-time variations follow where the eclipse falls within the {cad}-s exposures (Delta chi^2 "
        "{phase_dchi2:.0f}){beat_txt}: a sampling bias of the template fit, not an orbit."),
    "sector_offsets": (
        "reject",
        "The timing signal is offsets between TESS sectors (Delta chi^2 {sector_dchi2:.0f} for one offset per "
        "sector); within sectors the {P2:.1f}-d orbit is not seen (Delta chi^2 {within_dchi2:.0f})."),
    "ephemeris_drift": (
        "remeasure",
        "{rail_pct:.0f}% of the eclipses were measured at the edge of the timing window: the ephemeris has drifted "
        "from the eclipses at those epochs, so their times are limits, not measurements. Refit the ephemeris and "
        "remeasure before judging the orbit."),
    "not_light_time_or_dynamics": (
        "reject",
        "The fitted timing amplitude ({lt:.3g} s) is {lt_ratio:.0f} times the largest light-time amplitude any third "
        "body can give at P2 = {P2:.0f} d ({lt_max:.0f} s) and above the largest dynamical amplitude ({dyn:.0f} s): "
        "not an orbit of a third body."),
    "compact_dynamical_candidate": (
        "candidate",
        "The timing amplitude ({lt:.0f} s) is too large for light time at P2 = {P2:.1f} d ({lt_max:.0f} s at most) but "
        "within reach of the third body's dynamical pull ({dyn:.0f} s at most for P2/P1 = {ratio:.0f}): a compact "
        "triple candidate that needs a dynamical (not light-time) model."),
    "unstable_orbit": (
        "reject",
        "At the fitted eccentricity ({e:.2f}) a third body at P2/P1 = {ratio:.0f} would be dynamically unstable "
        "(Mardling & Aarseth 2001 limit {ma:.0f}): the fit is not a physical orbit."),
    "model_wall": (
        "reject",
        "The fit runs into the edge of the allowed parameter space ({walls}): the data prefer a shape the orbit "
        "cannot take (a ramp or a spike carried by a few eclipses), so no orbit is measured."),
    "mass_cut": (
        "reject",
        "The light-time model needs a third body of {M3:.1f} Msun{prior_txt}; with no Gaia orbit at this period to "
        "back it, the fit is not a measured orbit."),
    "one_stretch": (
        "reject",
        "More than half of the signal comes from one TESS sector or one tenth of the Gaia span: one stretch of "
        "data, not a repeating orbit."),
    "no_detection": (
        "reject",
        "The orbit is not significant (Delta BIC {dBIC:.0f}{conv_txt})."),
    "weak_signal": (
        "reject",
        "No data set sees the orbit strongly (largest Delta chi^2 {max_dchi2:.0f}, below {weak:.0f}; Delta BIC "
        "{dBIC:.0f}): too weak to tell an orbit from correlated noise by eye."),
    "by_eye": (
        "reject",
        "Rejected by eye; no automatic test explains it. State the reason seen on the page."),
}
ORDER = list(CLASSES)


def _f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else np.nan
    except (TypeError, ValueError):
        return np.nan


def _true(x):
    return str(x).strip() in ("True", "true", "1", "1.0")


def _s20():
    spec = importlib.util.spec_from_file_location("s20", Path(__file__).with_name("20_joint_search.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _s16():
    spec = importlib.util.spec_from_file_location("s16", Path(__file__).with_name("16_vet_tertiaries.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ------------------------------------------------------------------ physics on the table

def dynamical_max_s(P1, P2, e2, q=0.6):
    """Largest dynamical timing amplitude (s): (1/2 pi) q P1^2 / P2 (1 - e2^2)^-3/2, q = M3/Mtot (e2 capped at 0.9)."""
    e2 = min(e2 if np.isfinite(e2) else 0.0, 0.9)
    return q / (2 * np.pi) * P1 ** 2 / P2 * (1 - e2 ** 2) ** -1.5 * DAY_S


def stability_limit(e2, q_out=0.5):
    """Smallest stable P2/P1 for a coplanar prograde triple (Mardling & Aarseth 2001), q_out = M3/M12."""
    e2 = min(e2 if np.isfinite(e2) else 0.0, 0.95)
    a_ratio = 2.8 * (1 + q_out) ** 0.4 * (1 + e2) ** 0.4 / (1 - e2) ** 1.2
    return a_ratio ** 1.5 / math.sqrt(1 + q_out)


def beat_periods(P1, cadence_s, kmax=3):
    """Periods (d) over which the phase of the exposure grid at eclipse repeats (k = 1..kmax harmonics)."""
    dt = cadence_s / DAY_S
    x = (P1 / dt) % 1.0
    out = []
    for k in range(1, kmax + 1):
        d = abs(x * k - round(x * k))
        if d > 1e-9:
            out.append(P1 / d)
    return out


def beat_match(P1, P2, cadences):
    """(cadence, beat period) pairs with P2, 2 P2 or P2 / 2 within BEAT_TOL of a beat period."""
    hits = []
    for c in cadences:
        for b in beat_periods(P1, c):
            if any(abs(P2 * m / b - 1) < BEAT_TOL for m in (0.5, 1.0, 2.0)):
                hits.append((int(c), float(b)))
    return hits


SHEETS = ("new", "gaia", "disagree", "near")      # joint_vetting.py's samples ('clean' is their union)


def read_verdicts(vetting_dir, vetter):
    """{fit key: {verdict, notes}} from joint_vetting.py's sheets, vetting/<name>/joint_<sample>_<vetter>.csv.
    Only those four: joint_vetting_summary.py writes other joint_*_<vetter>.csv files there (dispositions, mutual
    inclinations) that have no fit key; before Dec 17 this read them too and stopped with a KeyError."""
    vet = {}
    for sample in SHEETS:
        fn = Path(vetting_dir) / f"joint_{sample}_{vetter}.csv"
        if not fn.exists():
            continue
        for r in csv.DictReader(open(fn)):
            k, v = (r.get("key") or "").strip(), (r.get("verdict") or "").strip()
            if k and v:
                vet[k] = dict(verdict=v.lower(), notes=r.get("notes", ""))
    return vet


def pick_fits(fits, vet, mode="default", ebs=None):
    """{eb_id: fit row}: the fit the EB's best by-eye verdict was given to (good, then unsure, then bad; the most
    significant), else the EB's most significant fit. Default selection: EBs with no good fit, and EBs whose good
    or unsure fit is flagged by the table checks (filled in later by `flagged`)."""
    by = defaultdict(list)
    for r in fits:
        by[r["eb_id"]].append(r)
    out = {}
    for eb, rs in by.items():
        if ebs and eb not in ebs:
            continue
        judged = [r for r in rs if r["key"] in vet]
        for v in ("good", "unsure", "bad"):
            cand = [r for r in judged if vet[r["key"]]["verdict"].lower() == v]
            if cand:
                out[eb] = max(cand, key=lambda r: _f(r["dBIC"]) if np.isfinite(_f(r["dBIC"])) else -1e9)
                break
        else:
            out[eb] = max(rs, key=lambda r: _f(r["dBIC"]) if np.isfinite(_f(r["dBIC"])) else -1e9)
    return out


def table_checks(r, pg, q_dyn=0.6):
    """Everything that needs only step 20's tables. r: fits.csv row; pg: periodogram.csv row (or {})."""
    P1, P2, e = _f(r["P1"]), _f(r["P"]), _f(r["e"])
    m12 = _f(r.get("m12_prior")) if np.isfinite(_f(r.get("m12_prior"))) else _f(r.get("M12"))
    lt = abs(_f(r.get("ltte_s")))
    lo, hi = _f(r.get("ltte_s_lo")), _f(r.get("ltte_s_hi"))
    lt_low = min(abs(lo), abs(hi)) if np.isfinite(lo) and np.isfinite(hi) and lo * hi > 0 else (0.0 if np.isfinite(lo) else lt)
    lt_max = max_ltte_amplitude(P2, m12)
    dyn = dynamical_max_s(P1, P2, e, q_dyn) if P2 > 0 else np.nan
    span = _f(pg.get("span_d"))
    gaia_P2 = _f(r.get("gaia_P2"))
    d = {k: _f(r.get(f"{k}_dchi2")) for k in ("timing", "astrometry", "rv")}
    gaia_dchi2 = max([x for x in (d["astrometry"], d["rv"]) if np.isfinite(x)], default=np.nan)
    max_dchi2 = max([x for x in d.values() if np.isfinite(x)], default=np.nan)
    win = _f(r.get("p_window"))
    start = str(r.get("start", ""))
    P0 = gaia_P2 if start == "gaia" else _f(pg.get("P"))          # start: 'gaia' or 'periodogram' 
    edge = bool(np.isfinite(win) and win > 1.0101 and np.isfinite(P0) and
                (abs(P2 / (P0 * win) - 1) < 0.01 or abs(P2 * win / P0 - 1) < 0.01))
    walls = []
    if e >= 0.85 or _true(r.get("e_at_limit")):
        walls.append(f"e = {e:.2f}")
    if edge:
        walls.append(f"P2 at the edge of its window ({P2:.0f} d)")
    ma = stability_limit(e)
    ratio = P2 / P1 if P1 > 0 else np.nan
    driven = max(d, key=lambda k: d[k] if np.isfinite(d[k]) else -np.inf)
    return dict(
        P1=P1, P2=P2, e=e, lt=lt, lt_low=lt_low, lt_max=lt_max, lt_ratio=lt / lt_max if lt_max else np.nan,
        lt_over=bool(lt_low > lt_max), dyn=dyn, span=span,
        span_frac=P2 / span if span else np.nan, gaia_P2=gaia_P2,
        gaia_match=bool(np.isfinite(gaia_P2) and abs(P2 / gaia_P2 - 1) < GAIA_MATCH),
        timing_dchi2=d["timing"], astrometry_dchi2=d["astrometry"], rv_dchi2=d["rv"], gaia_dchi2=gaia_dchi2,
        max_dchi2=max_dchi2, n_seen=sum(np.isfinite(x) and x >= SIG for x in d.values()),
        driven_by=driven if np.isfinite(d[driven]) else "", walls=", ".join(walls), ratio=ratio, ma=ma,
        stable=bool(np.isfinite(ratio) and ratio >= ma), dBIC=_f(r.get("dBIC")), converged=_true(r.get("converged")),
        one_group=_f(r.get("max_group_share")) > 0.5, m3_ge5=_f(r.get("M3")) >= 5, model=r.get("model", ""),
        m3_prior="M3" in str(r.get("prior_dominated", "")), M3=_f(r.get("M3")),
        no_signal=r.get("model") == "kepler" and not any(_f(r.get(f"{k}_dchi2")) >= SIG for k in ("timing", "astrometry", "rv")),
        timing_scale=_f(r.get("timing_scale")), tp=_f(r.get("tp")))


def flagged(t):
    """Table checks that make a good or unsure fit worth a look."""
    return (t["lt_over"] and t["timing_dchi2"] >= SIG) or (t["gaia_match"] and t["m3_ge5"]) or \
        (t["n_seen"] <= 1 and PILEUP[0] <= t["P2"] < PILEUP[1]) or \
        (t["gaia_dchi2"] >= STRONG_GAIA and t["span_frac"] > LONG)


# ------------------------------------------------------------------ eclipse times

def _wls(A, y, err):
    Aw, yw = A / err[:, None], y / err
    p, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
    r = yw - Aw @ p
    return float(r @ r), p


def _dummies(labels):
    u = list(dict.fromkeys(labels))
    if len(u) < 2:
        return np.zeros((len(labels), 0))
    return np.column_stack([(np.asarray(labels) == x).astype(float) for x in u[1:]])


def _sig(dchi2, dof):
    """Delta chi^2 significant for dof extra parameters (about 5 sigma, never below SIG)."""
    dchi2, dof = _f(dchi2), _f(dof)
    if not (np.isfinite(dchi2) and np.isfinite(dof)):
        return False
    return bool(dchi2 > max(SIG, dof + 5 * math.sqrt(2 * max(dof, 1))))


def sector_info(lc):
    """{sector: (exposure s, pipeline, sorted sample times)} from a TessLC."""
    out = {}
    if lc is None:
        return out
    t, sec = np.asarray(lc.t, float), np.asarray(lc.sector)
    exp, auth = np.asarray(lc.exptime, float), np.asarray(lc.author).astype(str)
    for s in np.unique(sec):
        m = sec == s
        a = Counter(auth[m]).most_common(1)[0][0] if m.any() else ""
        out[int(s)] = (float(np.nanmedian(exp[m])), a, np.sort(t[m]))
    return out


def timing_checks(tim, eph, morph, P2, e, tp, lc=None):
    """Tests on one EB's eclipse times at the orbit (P2, e, tp). tim: dict E, T, err, kind, sector."""
    import ebatlas.joint_fit as J
    E, T, err = (np.asarray(tim[k], float) for k in ("E", "T", "err"))
    kind = np.asarray(tim["kind"]).astype(str)
    sector = np.asarray(tim["sector"]).astype(int) if "sector" in tim else np.zeros(len(E), int)
    out = dict(n_eclipses=int(np.isfinite(T).sum()))
    # railing: offsets from the measuring ephemeris in units of the search half-window 0.25 w P
    w = np.where(kind == "secondary", eph.secondary_width if np.isfinite(_f(eph.secondary_width)) else eph.primary_width,
                 eph.primary_width)
    w = np.asarray(w, float)
    raw = T - (eph.t0 + eph.period * E)
    frac = raw / (0.25 * w * eph.period)
    ok = np.isfinite(frac)
    out["rail_frac"] = float(np.mean(np.abs(frac[ok]) > RAIL)) if ok.any() else np.nan
    out["_frac"] = frac
    quad = morph in ("semidetached", "overcontact", "ellipsoidal")
    b = J.timing_block(E, T, err, kind, eph.period, eph.t0, quadratic=quad, sector=sector)
    if b is None or not (np.isfinite(P2) and P2 > 0):
        return out
    t, y, base = b.t, b.y, b.base
    kind_b, sec_b = b.extra["kind"], b.extra["sector"]
    e0 = min(e if np.isfinite(e) else 0.0, 0.95)
    X, Y = J.orbit_shapes(t, P2, tp if np.isfinite(tp) else t.mean(), e0)
    orb = np.column_stack([X, Y])
    info = sector_info(lc)
    exp = np.array([info.get(int(x), (np.nan, "", None))[0] for x in sec_b])
    auth = np.array([info.get(int(x), (np.nan, "", None))[1] for x in sec_b])
    Ds = _dummies(list(sec_b))
    # where the eclipse falls in the exposure grid (fraction of an exposure, -0.5 .. 0.5)
    phi = np.full(len(t), np.nan)
    for i, (x, sct) in enumerate(zip(t, sec_b)):
        ex, _, ts = info.get(int(sct), (np.nan, "", None))
        if ts is None or not len(ts) or not np.isfinite(ex):
            continue
        j = int(np.clip(np.searchsorted(ts, x), 1, len(ts) - 1))
        near = ts[j] if abs(ts[j] - x) < abs(ts[j - 1] - x) else ts[j - 1]
        phi[i] = ((x - near) * DAY_S / ex + 0.5) % 1.0 - 0.5
    exp_lab = np.array([f"{x:.0f}" if np.isfinite(x) else "nan" for x in exp])
    ph_cols, ph_cads = [], []
    for c in sorted(set(exp_lab) - {"nan"}):
        m = (exp_lab == c) & np.isfinite(phi)
        if m.sum() < 8:
            continue
        ph_cads.append(c)
        for h in (1, 2):
            ph_cols += [m * np.sin(2 * np.pi * h * np.nan_to_num(phi)), m * np.cos(2 * np.pi * h * np.nan_to_num(phi))]
    Ph = np.column_stack(ph_cols) if ph_cols else np.zeros((len(t), 0))
    # one noise level for every comparison: what is left after all of them (sector offsets, exposure-phase bias,
    # the orbit), never below the formal errors
    full = np.column_stack([base, Ds, Ph, orb])
    c_full, _ = _wls(full, y, b.err)
    s = math.sqrt(max(1.0, c_full / max(len(y) - np.linalg.matrix_rank(full / b.err[:, None]), 1)))
    err_s = b.err * s
    chi = lambda A: _wls(A, y, err_s)[0]
    c_base = chi(base)
    c_sec = chi(np.column_stack([base, Ds]))
    out.update(n_used=len(y), n_sectors=len(set(sec_b)), timing_span_d=float(np.ptp(t)), scale=s,
               orbit_dchi2=c_base - chi(np.column_stack([base, orb])), sector_dchi2=c_base - c_sec,
               sector_dof=Ds.shape[1], within_dchi2=c_sec - chi(np.column_stack([base, Ds, orb])))
    if np.isfinite(exp).any():
        Dc = _dummies(list(exp_lab))
        out["cadence_offset_dchi2"] = c_base - chi(np.column_stack([base, Dc])) if Dc.shape[1] else 0.0
        Da = _dummies(list(auth))
        out["pipeline_dchi2"] = c_base - chi(np.column_stack([base, Da])) if Da.shape[1] else 0.0
        out["cadences"] = sorted({int(float(c)) for c in exp_lab if c != "nan"})
        out["pipelines"] = sorted(set(a for a in auth if a))
    if Ph.shape[1]:
        c_ph = chi(np.column_stack([base, Ph]))
        out["phase_dchi2"] = c_base - c_ph
        out["phase_dof"] = Ph.shape[1]
        out["orbit_after_phase_dchi2"] = c_ph - chi(np.column_stack([base, Ph, orb]))
        _, p = _wls(np.column_stack([base, Ph]), y, err_s)
        pp = p[base.shape[1]:]
        per = {c: math.hypot(*pp[4 * k:4 * k + 2]) * DAY_S for k, c in enumerate(ph_cads)}
        top = max(per, key=per.get)
        out["phase_cadence_s"] = int(float(top))
        out["phase_amp_s"] = per[top]
    out["_phi"] = phi
    # primaries and secondaries apart
    isp, iss = kind_b != "secondary", kind_b == "secondary"
    if isp.sum() >= 8 and iss.sum() >= 8:
        A = np.column_stack([base, X * isp, Y * isp, X * iss, Y * iss])
        _, p = _wls(A, y, err_s)
        vp, vs = p[-4:-2], p[-2:]
        npn, nsn = np.hypot(*vp), np.hypot(*vs)
        out["prim_sec_cos"] = float(vp @ vs / (npn * nsn)) if npn > 0 and nsn > 0 else np.nan
        out["sec_over_prim"] = float(nsn / npn) if npn > 0 else np.nan
    out["_t"], out["_y"], out["_err"], out["_kind"], out["_exp"] = t, y - base @ _wls(base, y, err_s)[1], err_s, kind_b, exp
    out["_model"] = (P2, tp if np.isfinite(tp) else t.mean(), e0)
    return out


# ------------------------------------------------------------------ classes

def pileup_stats(fits, band=PILEUP, wide=(80.0, 125.0)):
    """Fits seen by one data set only with P2 in `band`, and their density per ln P over that in the rest of
    `wide`: (n in band, excess)."""
    def one(r):
        return sum(_f(r.get(f"{k}_dchi2")) >= SIG for k in ("timing", "astrometry", "rv")) == 1
    P = np.array([_f(r["P"]) for r in fits if one(r)])
    P = P[np.isfinite(P)]
    n_in = int(np.sum((P >= band[0]) & (P < band[1])))
    n_out = int(np.sum((P >= wide[0]) & (P < wide[1]))) - n_in
    w_in = math.log(band[1] / band[0])
    w_out = math.log(wide[1] / wide[0]) - w_in
    return n_in, (n_in / w_in) / max(n_out / w_out, 0.5 / w_out)


def classify(t, tc, weak=100.0, pile=(0, np.nan)):
    """(class, filled sentence, beat periods) from table checks t and timing checks tc (may be {}); fits whose
    strongest data set is below `weak` in Delta chi^2 and that nothing else explains are 'weak_signal'."""
    f = dict(t, weak=weak, pile_lo=PILEUP[0], pile_hi=PILEUP[1], pile_n=pile[0], pile_excess=pile[1])
    f.update({k: v for k, v in tc.items() if not k.startswith("_")})
    timing_driven = t["driven_by"] == "timing" and t["timing_dchi2"] >= SIG
    gaia_strong = bool(t["gaia_dchi2"] >= STRONG_GAIA)
    beats = beat_match(t["P1"], t["P2"], tc.get("cadences") or CADENCES_S)
    f["beat_txt"] = (f", and P2 = {t['P2']:.2f} d is the beat period of P1 with the {beats[0][0]}-s exposures "
                     f"({beats[0][1]:.2f} d)") if beats else ""
    f["cad"] = tc.get("phase_cadence_s", "?")
    if t["lt_over"]:
        f["triple_txt"] = (f"the timing amplitude ({t['lt']:.0f} s) exceeds the {t['lt_max']:.0f} s any light-time orbit "
                           "allows at this period" +
                           (f", while the dynamical pull of a compact third body allows up to {t['dyn']:.0f} s"
                            if t["lt"] <= 1.5 * t["dyn"] else "") +
                           ", so step 20's light-time-only model (and its M3) does not apply.")
    else:
        f["triple_txt"] = (f"step 20's physical model needs M3 = {t['M3']:.1f} Msun to explain the eclipse times and Gaia's "
                           "data with light time alone; that mass rests on the model's light and mass assumptions, so "
                           "report Gaia's orbit and leave M3 unmeasured.")
    f["rail_pct"] = 100 * tc.get("rail_frac", np.nan)
    f["conv_txt"] = "" if t["converged"] else ", chains not converged"
    f["prior_txt"] = " (set by the prior)" if t.get("m3_prior") else ""
    f["beats"] = "; ".join(f"{c} s: {b:.2f} d" for c, b in beats)
    cls = None
    if t["gaia_match"] and t["timing_dchi2"] >= SIG and (t["lt_over"] or t["m3_ge5"]):
        cls = "triple_at_gaia_period"
    elif gaia_strong and (t["span_frac"] > LONG or t["gaia_P2"] / t["span"] > LONG):
        cls = "long_period_companion"
    elif t["gaia_match"] and t["gaia_dchi2"] >= GAIA_MATCH_MIN:
        cls = "gaia_orbit_recovered"
    elif gaia_strong and np.isfinite(t["gaia_P2"]):
        cls = "gaia_period_differs"
    elif t["n_seen"] <= 1 and PILEUP[0] <= t["P2"] < PILEUP[1]:
        cls = "period_pileup"
    elif timing_driven and _sig(tc.get("phase_dchi2"), tc.get("phase_dof", 4)) and \
            (beats or not tc.get("orbit_after_phase_dchi2", np.inf) >= SIG):
        cls = "cadence_beat"
    elif timing_driven and t["P2"] < 54 and _sig(tc.get("sector_dchi2"), tc.get("sector_dof", 1)) and \
            not tc.get("within_dchi2", np.inf) >= SIG:
        cls = "sector_offsets"
    elif timing_driven and tc.get("rail_frac", 0) > RAIL_FRAC:
        cls = "ephemeris_drift"
    elif timing_driven and t["lt_over"] and t["lt_low"] > 1.5 * t["dyn"]:
        cls = "not_light_time_or_dynamics"
    elif timing_driven and t["lt_over"] and t["stable"]:
        cls = "compact_dynamical_candidate"
    elif t["walls"]:
        cls = "model_wall"
    elif not t["stable"] and t["ratio"] < 1000:
        cls = "unstable_orbit"
    elif t["one_group"]:
        cls = "one_stretch"
    elif not (t["dBIC"] > 10) or not t["converged"] or t["no_signal"]:
        cls = "no_detection"
    elif t["m3_ge5"] or t["m3_prior"]:
        cls = "mass_cut"
    elif t["max_dchi2"] < weak:
        cls = "weak_signal"
    else:
        cls = "by_eye"
    try:
        text = CLASSES[cls][1].format(**{k: (v if v is not None else np.nan) for k, v in f.items()})
    except (KeyError, ValueError, TypeError):
        text = CLASSES[cls][1]
    return cls, text, f["beats"]


# ------------------------------------------------------------------ outputs

def page(eb, tc, out):
    """O-C (ephemeris removed) against time and against exposure-grid phase, and the railing histogram."""
    from ebatlas.figstyle import ACCENT, INK, LIGHT, MUTED, RC
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update(RC)
    t, y, err, kind, exp = tc["_t"], tc["_y"] * DAY_S, tc["_err"] * DAY_S, tc["_kind"], tc["_exp"]
    fig, (a1, a2, a3) = plt.subplots(3, 1, figsize=(7.0, 7.2), gridspec_kw=dict(height_ratios=(1.2, 1, 0.8)))
    colours = {c: col for c, col in zip(sorted({x for x in exp if np.isfinite(x)}), (INK, ACCENT, MUTED, "#8a5a00", "#5a8a00"))}
    for c, col in colours.items():
        for k, mk in (("primary", "o"), ("secondary", "s")):
            m = (exp == c) & ((kind == "secondary") == (k == "secondary"))
            if m.any():
                a1.errorbar(t[m], y[m], err[m], fmt=mk, ms=2.2, color=col, mfc=col if k == "primary" else "white",
                            elinewidth=0.4, capsize=0, label=f"{c:.0f} s {k}")
    P2, tp, e0 = tc["_model"]
    import ebatlas.joint_fit as J
    tt = np.linspace(t.min(), t.max(), 4000)
    X, Y = J.orbit_shapes(t, P2, tp, e0)
    A = np.column_stack([X, Y])
    p, *_ = np.linalg.lstsq(A / err[:, None], y / err, rcond=None)
    Xt, Yt = J.orbit_shapes(tt, P2, tp, e0)
    gaps = np.where(np.diff(np.sort(t)) > 5)[0]
    ts = np.sort(t)
    for seg in np.split(np.arange(len(ts)), gaps + 1):
        m = (tt >= ts[seg[0]] - 1) & (tt <= ts[seg[-1]] + 1)
        a1.plot(tt[m], np.column_stack([Xt, Yt])[m] @ p, "-", lw=1.0, color=ACCENT)
    lim = np.nanpercentile(np.abs(y), 98) * 1.4 if len(y) else 1
    a1.set_ylim(-lim, lim)
    a1.set_xlabel("BTJD"); a1.set_ylabel("O − C (s)")
    a1.legend(fontsize=6, ncol=3, loc="upper left")
    phi = tc.get("_phi")
    if phi is not None and np.isfinite(phi).any():
        for c, col in colours.items():
            m = (exp == c) & np.isfinite(phi)
            a2.plot(phi[m], y[m], ".", ms=2.5, color=col)
        a2.set_ylim(-lim, lim)
    a2.set_xlabel("Eclipse time within the exposure grid (fraction of an exposure)"); a2.set_ylabel("O − C (s)")
    fr = tc.get("_frac")
    if fr is not None and np.isfinite(fr).any():
        a3.hist(np.clip(fr[np.isfinite(fr)], -1.2, 1.2), bins=48, color=LIGHT, edgecolor=INK, lw=0.4)
        for x in (-1, 1):
            a3.axvline(x, color=ACCENT, lw=0.8, ls="--")
    a3.set_xlabel("Offset from the ephemeris / timing search half-window"); a3.set_ylabel("Eclipses")
    fig.tight_layout()
    Path(out).mkdir(parents=True, exist_ok=True)
    fig.savefig(Path(out) / f"{eb}.png")          # not figstyle.save: it would take '.01' of the eb_id for a suffix
    plt.close(fig)


def write_csv(rows, path):
    keys = []
    for r in rows:
        for k in r:
            if k not in keys and not k.startswith("_"):
                keys.append(k)
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items() if not k.startswith("_")})


def verdict_rates(fits, vet, weak):
    """How the by-eye verdicts fared for weak fits: (n, good, bad) below `weak` in the largest data-set Delta
    chi^2, and below Delta BIC 30."""
    out = {}
    for name, test in (("weak", lambda r: max([_f(r.get(f"{k}_dchi2")) for k in ("timing", "astrometry", "rv")
                                                 if np.isfinite(_f(r.get(f"{k}_dchi2")))], default=np.nan) < weak),
                       ("dbic30", lambda r: _f(r.get("dBIC")) < 30)):
        rs = [r for r in fits if r["key"] in vet and test(r)]
        out[name] = (len(rs), sum(vet[r["key"]]["verdict"] == "good" for r in rs),
                     sum(vet[r["key"]]["verdict"] == "bad" for r in rs))
    return out


def report(rows, path, have_timing, vetter, rates=None, weak=100.0):
    L = ["# Rejected and set-aside step-20 orbits: what went wrong", "",
         f"{len(rows)} EBs: every EB with no good fit after the by-eye vetting ({vetter}), plus good or unsure "
         "fits flagged by the table checks. One class per EB, from the fit its verdict was given to (else its most "
         "significant fit). Written by scripts/diagnose_rejected.py; the sentence column is meant for the paper.", ""]
    if not have_timing:
        L += ["**Tables only**: the eclipse-time tests (railing, sector, pipeline and cadence offsets, cadence beating, "
              "primaries vs secondaries) did not run, so classes that need them (cadence_beat, sector_offsets, "
              "ephemeris_drift) cannot appear and their EBs fall into the later classes. Run without --tables-only "
              "where the eclipse times and cache/tess are.", ""]
    c = Counter(r["class"] for r in rows)
    L += ["## Classes", "", "| class | action | EBs | of them marked bad by eye | not vetted (set aside by step 20) |",
          "|---|---|---|---|---|"]
    for k in ORDER:
        if c[k]:
            rs = [r for r in rows if r["class"] == k]
            L.append(f"| {k} | {CLASSES[k][0]} | {c[k]} | {sum(r['verdict'] == 'bad' for r in rs)} | "
                     f"{sum(r['verdict'] == '-' for r in rs)} |")
    if rates:
        n, g, b = rates["weak"]
        n2, g2, b2 = rates["dbic30"]
        L += ["", f"By-eye record behind the weak-signal criterion: of {n} vetted fits whose strongest data set is below "
              f"Delta chi^2 {weak:.0f}, {g} were judged good and {b} bad; of {n2} with Delta BIC below 30, {g2} good and "
              f"{b2} bad."]
    L += ["", "Keep: real companions whose step-20 fit failed for a known reason; report them in the class named. "
          "Check: a real companion whose period is not settled. Candidate: worth a dynamical model. Remeasure: the "
          "eclipse times are not measurements yet. Reject: the sentence is the reason to state.", ""]
    for k in ORDER:
        rs = sorted([r for r in rows if r["class"] == k], key=lambda r: -(r["gaia_dchi2"] if np.isfinite(r["gaia_dchi2"]) else 0)
                    - (r["timing_dchi2"] if np.isfinite(r["timing_dchi2"]) else 0))
        if not rs:
            continue
        L += [f"## {k} ({CLASSES[k][0]}, {len(rs)})", "", "| eb_id | verdict | model | P1 (d) | P2 (d) | e | light time (s) | "
              "max light time | max dynamical | Delta chi^2 timing / Gaia | timing scale | why |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in rs:
            L.append(f"| {r['eb_id']} | {r['verdict']} | {r['model']} | {r['P1']:.4f} | {r['P2']:.2f} | {r['e']:.2f} | "
                     f"{r['lt']:.3g} | {r['lt_max']:.0f} | {r['dyn']:.0f} | {r['timing_dchi2']:.0f} / {r['gaia_dchi2']:.0f} | "
                     f"{r['timing_scale']:.1f} | {r['sentence']} |")
        L.append("")
    Path(path).write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--eb", nargs="*")
    ap.add_argument("--all", action="store_true", help="every EB step 20 fitted")
    ap.add_argument("--tables-only", action="store_true", help="skip the eclipse-time tests")
    ap.add_argument("--vetter", default="dom")
    ap.add_argument("--q-dyn", type=float, default=0.6, help="largest M3/Mtot for the dynamical amplitude")
    ap.add_argument("--weak", type=float, default=100.0,
                    help="largest data-set Delta chi^2 below which an otherwise unexplained fit is 'weak_signal'")
    ap.add_argument("--atlas"); ap.add_argument("--catalog"); ap.add_argument("--refit")
    ap.add_argument("--vetting-dir", help="where the by-eye sheets are (default vetting/<name>)")
    ap.add_argument("--report", help="default <vetting-dir>/rejected_diagnostics_report.md")
    ap.add_argument("--out")
    ap.add_argument("--tess-cache", default=SHARED["tess_cache"])
    ap.add_argument("--no-pages", action="store_true")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded", vetting_dir="vetting_dir")
    joint = Path(a.atlas) / "joint"
    out = Path(a.out) if a.out else Path(paths.runs_dir) / "rejected_diagnostics"
    (out / "pages").mkdir(parents=True, exist_ok=True)
    fits = list(csv.DictReader(open(joint / "fits.csv")))
    pg = {r["eb_id"]: r for r in csv.DictReader(open(joint / "periodogram.csv"))} if (joint / "periodogram.csv").exists() else {}
    vet = read_verdicts(a.vetting_dir, a.vetter)
    chosen = pick_fits(fits, vet, ebs=set(a.eb) if a.eb else None)
    rows = []
    for eb, r in chosen.items():
        v = vet.get(r["key"], {}).get("verdict", "-")
        t = table_checks(r, pg.get(eb, {}), a.q_dyn)
        if not (a.all or a.eb) and v in ("good", "unsure") and not flagged(t):
            continue
        rows.append(dict(eb_id=eb, key=r["key"], verdict=v, notes=vet.get(r["key"], {}).get("notes", ""), **t))
    have_timing = False
    if not a.tables_only and Path(a.catalog).exists():
        s16 = _s16()
        eph_by, morph = s16.load_ephemerides(a.catalog, a.name, a.refit)
        from ebatlas.joint_tasks import load_timings
        from ebatlas.tess import NotDownloaded, fetch_tess_lc
        dirs = [Path(a.atlas) / "tertiary_vetting" / "timings", joint / "timings"]
        for i, row in enumerate(rows):
            eb = row["eb_id"]
            if eb not in eph_by:
                continue
            tic, eph = eph_by[eb]
            try:
                tim, src, eph, lc = load_timings(eb, tic, eph, a.tess_cache, dirs, None, measure=False)
                if tim is None:
                    continue
                if lc is None:
                    try:
                        lc = fetch_tess_lc(tic, cache_dir=a.tess_cache, offline=True)
                    except (NotDownloaded, FileNotFoundError, OSError):
                        lc = None
                tc = timing_checks(tim, eph, morph.get(eb, (0, "unknown"))[1], row["P2"], row["e"], row["tp"], lc)
            except Exception as exc:                                   # one EB must not stop the run
                row["timing_error"] = f"{type(exc).__name__}: {exc}"
                continue
            have_timing = True
            row.update({k: v for k, v in tc.items() if not k.startswith("_") and k not in ("cadences", "pipelines")})
            row["cadences"] = " ".join(map(str, tc.get("cadences", [])))
            row["pipelines"] = " ".join(tc.get("pipelines", []))
            row["_tc"] = tc
            if (i + 1) % 50 == 0:
                print(f"  eclipse times: {i + 1} / {len(rows)}")
    pile = pileup_stats(fits)
    for row in rows:
        tc = row.get("_tc", {})
        row["class"], row["sentence"], row["beats"] = classify(row, tc, a.weak, pile)
        row["action"] = CLASSES[row["class"]][0]
        if tc and "_t" in tc and not a.no_pages:
            try:
                page(row["eb_id"], tc, out / "pages")
            except Exception as exc:
                row["page_error"] = f"{type(exc).__name__}: {exc}"
    rows.sort(key=lambda r: (ORDER.index(r["class"]), r["eb_id"]))
    write_csv(rows, out / "diagnostics.csv")
    rep_path = Path(a.report) if a.report else Path(a.vetting_dir) / "rejected_diagnostics_report.md"
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    report(rows, rep_path, have_timing, a.vetter, verdict_rates(fits, vet, a.weak), a.weak)
    c = Counter(r["class"] for r in rows)
    print(f"{len(rows)} EBs: " + ", ".join(f"{k} {c[k]}" for k in ORDER if c[k]))
    print(f"wrote {out / 'diagnostics.csv'}, {rep_path}"
          + ("" if have_timing else " (tables only)"))


if __name__ == "__main__":
    main()
