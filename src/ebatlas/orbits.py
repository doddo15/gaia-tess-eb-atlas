"""Gaia DR4 orbit solutions against TESS, and radial-velocity fits on TESS ephemerides.

Two jobs:
  1. Compare Gaia's own orbit solutions (nss_two_body_orbit, rvs_two_body_orbit) with the TESS
     EB: period (and aliases), eccentricity against the TESS secondary-eclipse phase, and the
     mass function (single-lined) or M sin^3 i of both stars (double-lined). DR4 column names
     are not hard-coded: solutions are fetched with SELECT * and read through `_col`, which
     tries the DR3 names and a few variants (see ORBIT_COLUMNS) and reports what it found.
  2. Fit epoch radial velocities with the period and primary-eclipse time fixed by TESS
     (`fit_rv`). For fixed eccentricity e and argument of periastron w the model is linear in
     the systemic velocity and the semi-amplitudes, so those are solved exactly; e and w are
     found on a grid that is refined twice (or fixed, e.g. circular). No scipy needed.

Conventions: w is the primary's argument of periastron; RV is positive away from us; the primary
eclipse happens when the primary is farthest (true anomaly nu = pi/2 - w), so for a circular
orbit RV1 = gamma - K1 sin(2 pi phase) and RV2 = gamma + K2 sin(2 pi phase), phase 0 at the
primary eclipse. Masses: M1 sin^3 i = C (1-e^2)^1.5 (K1+K2)^2 K2 P, M2 sin^3 i = ... K1,
f(M) = C (1-e^2)^1.5 K1^3 P, with C = 1.036149e-7 (K in km/s, P in days, masses in Msun).
An eclipsing binary has i near 90 deg, so M sin^3 i is within a few percent of M for most;
a light-curve model gives i properly.
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table

C_MASS = 1.036149e-7          # Msun per (km/s)^3 day

# candidate column names, first found wins (DR3 names first)
ORBIT_COLUMNS = {
    "solution_type": ("nss_solution_type", "solution_type", "model_type"),
    "period": ("period", "orbital_period"),
    "period_error": ("period_error", "period_err"),
    "eccentricity": ("eccentricity", "ecc"),
    "eccentricity_error": ("eccentricity_error",),
    "omega": ("arg_periastron", "omega", "argument_of_periastron"),
    "gamma": ("center_of_mass_velocity", "systemic_velocity", "gamma"),
    "k1": ("semi_amplitude_primary", "k1", "semi_amplitude_1"),
    "k1_error": ("semi_amplitude_primary_error", "k1_error"),
    "k2": ("semi_amplitude_secondary", "k2", "semi_amplitude_2"),
    "k2_error": ("semi_amplitude_secondary_error", "k2_error"),
    "mass_ratio": ("mass_ratio",),
    "inclination": ("inclination",),
    "significance": ("significance",),
    "goodness_of_fit": ("goodness_of_fit", "gof"),
    "t_periastron": ("t_periastron",),
    "node": ("pos_ascending_node", "ascending_node"),
    "a0": ("semi_major_axis", "a0"),
    "parallax": ("parallax",),
    "flags": ("flags",),
}


def _col(t, key):
    """Values of the first ORBIT_COLUMNS[key] name present in t (float, masked -> NaN), or None."""
    for name in ORBIT_COLUMNS[key]:
        if name in t.colnames:
            c = t[name]
            if key == "solution_type":
                return np.asarray(np.ma.filled(np.ma.asarray(c), "")).astype(str)
            return np.asarray(np.ma.filled(np.ma.asarray(c, dtype=float), np.nan), float)
    return None


def found_columns(t):
    """{key: column name used} for a solutions table, to report what DR4 calls things."""
    out = {}
    for key, names in ORBIT_COLUMNS.items():
        out[key] = next((n for n in names if n in t.colnames), None)
    return out


def _votable_parse_error(exc):
    """astropy refused the archive's VOTable (e.g. E01: arraysize '50x' on a char column)."""
    m = str(exc)
    return bool(__import__("re").search(r"\b[EW]\d\d:|size specifier|votable", m, __import__("re").I))


def fetch_orbit_solutions(dr4_ids, table, schema="gaiadr4", formats=("votable", "ecsv", "csv")):
    """All columns of `schema.table` for these DR4 source IDs.

    Tries the archive's output formats in turn when astropy cannot parse the VOTable (DR4's
    nss_two_body_orbit declares a column astropy rejects). Returns (Table, format used), or
    (None, error message) if every attempt fails: a failure is not an empty result, so callers
    must not cache it.
    """
    import warnings
    from .crossmatch import _in_list_query
    q = f"SELECT * FROM {schema}.{table} WHERE source_id IN ({{ids}})"
    last = ""
    for fmt in formats:
        try:
            t = _in_list_query(q, dr4_ids, output_format=None if fmt == "votable" else fmt)
            return t, fmt
        except Exception as exc:
            last = str(exc).splitlines()[0][:200]
            if fmt == "votable" and not _votable_parse_error(exc):
                break                                   # not a parsing problem: other formats won't help
            warnings.warn(f"{schema}.{table} as {fmt}: {last}; trying the next format")
    warnings.warn(f"{schema}.{table}: query failed ({last})")
    return None, last


# ------------------------------------------------------------------------------- mass formulas
def mass_function(P, K1, e=0.0):
    return C_MASS * (1 - np.asarray(e) ** 2) ** 1.5 * np.asarray(K1) ** 3 * np.asarray(P)


def msini3(P, K1, K2, e=0.0):
    """(M1 sin^3 i, M2 sin^3 i) in Msun from both semi-amplitudes."""
    P, K1, K2, e = (np.asarray(x, float) for x in (P, K1, K2, e))
    f = C_MASS * (1 - e ** 2) ** 1.5 * (K1 + K2) ** 2 * P
    return f * K2, f * K1


def sb2_masses(P, e, k1, k1_err, k2, k2_err):
    """M1 sin^3 i, M2 sin^3 i with errors (linear propagation from K1, K2; e fixed) and q = K1/K2."""
    f = C_MASS * (1 - e ** 2) ** 1.5 * P
    m1, m2 = msini3(P, k1, k2, e)
    dm1 = f * np.hypot(2 * (k1 + k2) * k2 * k1_err, ((k1 + k2) ** 2 + 2 * (k1 + k2) * k2) * k2_err)
    dm2 = f * np.hypot(((k1 + k2) ** 2 + 2 * (k1 + k2) * k1) * k1_err, 2 * (k1 + k2) * k1 * k2_err)
    return dict(m1_sin3i=float(m1), m1_sin3i_err=float(dm1), m2_sin3i=float(m2), m2_sin3i_err=float(dm2),
                q=float(k1 / k2) if k2 > 0 else np.nan)


def ecosw_from_secondary(secondary_phase):
    """e cos w from the TESS secondary-eclipse phase (i near 90 deg, small e): (pi/2)(phase - 0.5)."""
    return 0.5 * np.pi * (np.asarray(secondary_phase, float) - 0.5)


# ------------------------------------------------------------------------------------ RV model
def _true_anomaly(M, e):
    E = M.copy()
    for _ in range(50):                                   # Newton on Kepler's equation
        dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        E -= dE
        if np.max(np.abs(dE)) < 1e-12:
            break
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))


def rv_shape(t, P, t0, e=0.0, w=np.pi / 2):
    """Unit-amplitude RV curve of the primary, g(t) = cos(nu + w) + e cos w, with the primary
    eclipse (nu = pi/2 - w) at t0. RV1 = gamma + K1 g, RV2 = gamma - K2 g."""
    t = np.asarray(t, float)
    if e <= 0:
        return np.cos(0.5 * np.pi + 2 * np.pi * (t - t0) / P)
    nu_c = 0.5 * np.pi - w
    E_c = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu_c / 2), np.sqrt(1 + e) * np.cos(nu_c / 2))
    M_c = E_c - e * np.sin(E_c)
    M = M_c + 2 * np.pi * (t - t0) / P
    nu = _true_anomaly(np.mod(M + np.pi, 2 * np.pi) - np.pi, e)
    return np.cos(nu + w) + e * np.cos(w)


def _solve_linear(g1, v1, s1, g2=None, v2=None, s2=None):
    """Weighted LSQ for gamma, K1 (and K2): RV1 = gamma + K1 g1, RV2 = gamma - K2 g2."""
    rows, y, w = [], [], []
    double = g2 is not None and len(g2)
    for gi, vi, si in zip(g1, v1, s1):
        rows.append([1.0, gi] + ([0.0] if double else [])); y.append(vi); w.append(1 / si)
    if double:
        for gi, vi, si in zip(g2, v2, s2):
            rows.append([1.0, 0.0, -gi]); y.append(vi); w.append(1 / si)
    A = np.asarray(rows) * np.asarray(w)[:, None]; b = np.asarray(y) * np.asarray(w)
    p, *_ = np.linalg.lstsq(A, b, rcond=None)
    chi2 = float(np.sum((A @ p - b) ** 2))
    try:
        cov = np.linalg.inv(A.T @ A)
    except np.linalg.LinAlgError:
        cov = np.full((A.shape[1], A.shape[1]), np.nan)
    return p, cov, chi2


def fit_rv(t1, rv1, err1, P, t0, t2=None, rv2=None, err2=None, e=None, w=None, e_max=0.9, grid=41,
           ecosw_prior=None, esinw_prior=None):
    """Fit RVs with P and the primary-eclipse time t0 fixed (from TESS).

    t1, rv1, err1: primary (or the only) component; t2, rv2, err2: secondary for a double-lined
    system. e, w: fix them (e=0 for circular); otherwise searched on a grid in (sqrt(e) cos w,
    sqrt(e) sin w), refined twice, with e < e_max. ecosw_prior / esinw_prior: (mean, sigma) from
    the TESS light curve (secondary-eclipse phase, eclipse-width ratio) added to chi^2 in that
    search. Uncertainties are scaled by sqrt(chi2_red) when it exceeds 1 (errors that are too
    small), and those of gamma/K are at the best e, w. 'chi2' is the data part only; 'chi2_prior'
    the prior part.
    Returns dict: gamma, k1, k1_err, k2, k2_err, e, w, chi2_red, n, double, and masses
    (m1_sin3i, m2_sin3i with errors for double-lined; mass_function otherwise).
    """
    t1, rv1, err1 = (np.asarray(x, float) for x in (t1, rv1, err1))
    double = t2 is not None and len(t2) > 0
    if double:
        t2, rv2, err2 = (np.asarray(x, float) for x in (t2, rv2, err2))
    n = len(t1) + (len(t2) if double else 0)
    npar = 3 + int(double) + (0 if e is not None else 2)

    def chi2_at(ee, ww):
        g1 = rv_shape(t1, P, t0, ee, ww)
        g2 = rv_shape(t2, P, t0, ee, ww) if double else None
        return _solve_linear(g1, rv1, err1, g2, rv2, err2)

    def prior(ee, ww):
        c = 0.0
        if ecosw_prior is not None and np.all(np.isfinite(ecosw_prior)):
            c += ((ee * np.cos(ww) - ecosw_prior[0]) / ecosw_prior[1]) ** 2
        if esinw_prior is not None and np.all(np.isfinite(esinw_prior)):
            c += ((ee * np.sin(ww) - esinw_prior[0]) / esinw_prior[1]) ** 2
        return c

    if e is not None:
        best = (float(e), float(w if w is not None else np.pi / 2))
    else:
        r = np.sqrt(e_max)
        best, best_chi2 = (0.0, np.pi / 2), chi2_at(0.0, np.pi / 2)[2] + prior(0.0, np.pi / 2)
        lo_x, hi_x, lo_y, hi_y = -r, r, -r, r
        for _ in range(3):
            xs, ys = np.linspace(lo_x, hi_x, grid), np.linspace(lo_y, hi_y, grid)
            for x in xs:
                for y in ys:
                    ee = x * x + y * y
                    if ee >= e_max:
                        continue
                    c2 = chi2_at(ee, np.arctan2(y, x))[2] + prior(ee, np.arctan2(y, x))
                    if c2 < best_chi2:
                        best_chi2, best = c2, (ee, float(np.arctan2(y, x)))
            bx, by = np.sqrt(best[0]) * np.cos(best[1]), np.sqrt(best[0]) * np.sin(best[1])
            step = 4 * (xs[1] - xs[0])
            lo_x, hi_x, lo_y, hi_y = bx - step, bx + step, by - step, by + step
    p, cov, chi2 = chi2_at(*best)
    dof = max(n - npar, 1)
    scale = max(1.0, np.sqrt(chi2 / dof))
    err = np.sqrt(np.diag(cov)) * scale
    out = dict(gamma=float(p[0]), gamma_err=float(err[0]), k1=float(p[1]), k1_err=float(err[1]),
               k2=float(p[2]) if double else np.nan, k2_err=float(err[2]) if double else np.nan,
               e=float(best[0]), w=float(best[1]), chi2_red=float(chi2 / dof), n=int(n), double=bool(double))
    out["chi2"] = float(chi2)
    out["chi2_prior"] = float(prior(*best)) if e is None else 0.0
    k1, k2 = abs(out["k1"]), abs(out["k2"])
    if double:
        out.update(sb2_masses(P, out["e"], k1, out["k1_err"], k2, out["k2_err"]))
    else:
        out.update(mass_function=float(mass_function(P, k1, out["e"])),
                   mass_function_err=float(3 * mass_function(P, k1, out["e"]) * out["k1_err"] / k1) if k1 > 0 else np.nan)
    return out


def model_rv(t, P, t0, e, w, gamma, k1, k2=np.nan):
    g = rv_shape(t, P, t0, e, w)
    return gamma + k1 * g, gamma - k2 * g


def eclipse_priors(secondary_phase, primary_width, secondary_width):
    """What the TESS light curve says about the orbit shape (i near 90 deg, modest e):
    e cos w = (pi/2)(phase2 - 0.5) +- 0.02; e sin w = (w2 - w1)/(w2 + w1) +- 0.1 (eclipse widths,
    noisier); e_max from the primary width: periastron outside contact, a(1-e) > R1 + R2 with
    (R1 + R2)/a ~ pi w1. Returns (ecosw_prior, esinw_prior, e_max); unknown parts are None / 0.9."""
    ec = (float(ecosw_from_secondary(secondary_phase)), 0.02) if np.isfinite(secondary_phase) else None
    es = None
    if np.isfinite(primary_width) and np.isfinite(secondary_width) and primary_width > 0 and secondary_width > 0:
        es = ((secondary_width - primary_width) / (secondary_width + primary_width), 0.1)
    e_max = float(np.clip(1 - np.pi * primary_width, 0.0, 0.9)) if np.isfinite(primary_width) and primary_width > 0 else 0.9
    return ec, es, e_max


def in_eclipse(t, P, t0, primary_width, secondary_phase, secondary_width, pad=1.0):
    """True for times inside the TESS eclipses (widths in phase units, total duration; NaN -> none).
    Spectra taken there are distorted (Rossiter-McLaughlin effect, partly hidden star)."""
    ph = np.mod((np.asarray(t, float) - t0) / P + 0.5, 1.0) - 0.5
    m = np.zeros(len(ph), bool)
    if np.isfinite(primary_width):
        m |= np.abs(ph) < pad * primary_width / 2
    if np.isfinite(secondary_width):
        sp = secondary_phase if np.isfinite(secondary_phase) else 0.5
        m |= np.abs(np.mod(ph - sp + 0.5, 1.0) - 0.5) < pad * secondary_width / 2
    return m


def phase_shift_scan(t, rv1, err1, m1, P, t0, rv2=None, err2=None, m2=None, cap=25.0, step=0.002):
    """Circular orbit with the time of conjunction free: is the RV curve shifted from the TESS
    ephemeris? Scans shifts in [-0.25, 0.25) of the orbit (a half-orbit shift is the same as
    exchanging the stars) with chi^2 terms capped at `cap` so single outliers do not decide.
    Returns (best shift in phase, capped chi^2 at zero shift minus at the best shift)."""
    def c2(d):
        g1 = rv_shape(t[m1], P, t0 + d * P)
        g2 = rv_shape(t[m2], P, t0 + d * P) if m2 is not None else None
        p, _, _ = _solve_linear(g1, rv1[m1], err1[m1], g2, rv2[m2] if m2 is not None else None,
                                err2[m2] if m2 is not None else None)
        r = (rv1[m1] - p[0] - p[1] * g1) / err1[m1]
        tot = np.sum(np.minimum(r ** 2, cap))
        if m2 is not None:
            r2 = (rv2[m2] - p[0] + p[2] * g2) / err2[m2]
            tot += np.sum(np.minimum(r2 ** 2, cap))
        return tot
    if m1.sum() + (m2.sum() if m2 is not None else 0) < 6:
        return np.nan, np.nan
    ds = np.arange(-0.25, 0.25, step)
    vals = np.array([c2(d) for d in ds])
    i = int(np.argmin(vals))
    return float(ds[i]), float(c2(0.0) - vals[i])


def fit_epochs(t, rv1, err1, ok1, P, t0, rv2=None, err2=None, ok2=None, e=None, clip=5.0, swaps=True,
               min_points=6, bic_margin=10.0, max_iter=6, exclude=None, min_sep=None, e_max=0.9,
               ecosw_prior=None, esinw_prior=None):
    """Fit one source's epoch RVs (P, t0 fixed from TESS), robustly.

    t: BTJD per transit; rv1/err1/ok1 (and rv2/err2/ok2 for double-lined data) per transit.
    Order of work (after the first real run, Dec 9, 2026, where single bad points near conjunction
    pulled free-e fits to e ~ 0.9 and absurd masses):
      1. `exclude` (e.g. in_eclipse) transits are dropped: their spectra are distorted.
      2. Circular fit, repeated: per-transit primary/secondary swaps where that fits better
         (`swaps`), outliers beyond `clip` x the robust (MAD) scatter dropped, and for double-lined
         data transits where the two model velocities are closer than `min_sep` km/s dropped (the
         lines are blended there, so the two velocities are not separately measured).
      3. Errors rescaled so the circular fit has chi2_red >= 1 (`err_scale`): Gaia's epoch errors are
         often too small, and unscaled they make every extra parameter look significant.
      4. e=None: an eccentric orbit (e < e_max, with the TESS priors on e cos w and e sin w) replaces
         the circular one only if its BIC (data + prior) is lower by `bic_margin`; then step 2's
         cleaning is repeated with the chosen model.
    Labels: star 1 is the one eclipsed at the primary eclipse. If Gaia's 'primary' turns out to be
    star 2 (both K negative), the labels are exchanged (`components_exchanged`); K1 < 0 in a
    single-lined fit sets `phase_reversed`.
    Diagnostic: phase_shift / phase_shift_dchi2 (phase_shift_scan), how far a circular RV curve
    would rather sit from the TESS ephemeris, and how much better it fits there.
    Returns the fit_rv dict plus n_used, n_clipped, n_swapped, n_excluded, n_blended, err_scale,
    ecc_model ('circular'/'eccentric'/'fixed'), delta_bic, e_max, e_at_limit, phase_shift,
    phase_shift_dchi2, flags; or None with too few points.
    """
    t = np.asarray(t, float)
    n_t = len(t)
    rv1, err1, ok1 = np.asarray(rv1, float), np.asarray(err1, float), np.asarray(ok1, bool)
    double = rv2 is not None and ok2 is not None and np.sum(ok2) >= 3
    if double:
        rv2, err2, ok2 = np.asarray(rv2, float), np.asarray(err2, float), np.asarray(ok2, bool)
    ex = np.zeros(n_t, bool) if exclude is None else np.asarray(exclude, bool)
    base1 = ok1 & ~ex
    base2 = (ok2 & ~ex) if double else None
    keep1, keep2 = base1.copy(), (base2.copy() if double else None)
    a1, s1 = rv1.copy(), err1.copy()
    a2, s2 = (rv2.copy(), err2.copy()) if double else (None, None)
    swapped = np.zeros(n_t, bool)
    blended = np.zeros(n_t, bool)

    def count():
        return int(keep1.sum() + (keep2.sum() if double else 0))

    def run(ee, ww=None, priors=False):
        kw = dict(e=ee, w=ww, e_max=e_max)
        if priors:
            kw.update(ecosw_prior=ecosw_prior, esinw_prior=esinw_prior)
        if double:
            return fit_rv(t[keep1], a1[keep1], s1[keep1], P, t0, t2=t[keep2], rv2=a2[keep2], err2=s2[keep2], **kw)
        return fit_rv(t[keep1], a1[keep1], s1[keep1], P, t0, **kw)

    def clean(fit):
        """Swaps, blends, outliers against `fit`; returns True if anything changed."""
        nonlocal keep1, keep2
        changed = False
        m1, m2 = model_rv(t, P, t0, fit["e"], fit["w"], fit["gamma"], fit["k1"], fit["k2"] if double else np.nan)
        if double and swaps:
            both = ok1 & ok2
            keep_cost = ((a1 - m1) / s1) ** 2 + ((a2 - m2) / s2) ** 2
            swap_cost = ((a2 - m1) / s2) ** 2 + ((a1 - m2) / s1) ** 2
            flip = both & (swap_cost < keep_cost)
            if flip.any():
                a1[flip], a2[flip] = a2[flip].copy(), a1[flip].copy()
                s1[flip], s2[flip] = s2[flip].copy(), s1[flip].copy()
                swapped[flip] ^= True
                changed = True
        if double and min_sep:
            bl = np.abs(m1 - m2) < min_sep
            if ((keep1 | keep2) & bl).any():
                changed = True
            blended[:] = bl
            keep1 &= ~bl
            keep2 &= ~bl
        r = [((a1 - m1) / s1)[keep1]] + ([((a2 - m2) / s2)[keep2]] if double else [])
        r = np.concatenate(r)
        scale = max(1.4826 * np.median(np.abs(r)) if len(r) else 1.0, 1.0)
        bad1 = keep1 & (np.abs(a1 - m1) / s1 > clip * scale)
        if bad1.any():
            keep1 &= ~bad1; changed = True
        if double:
            bad2 = keep2 & (np.abs(a2 - m2) / s2 > clip * scale)
            if bad2.any():
                keep2 &= ~bad2; changed = True
        return changed

    # 2. circular, cleaned
    if count() < min_points:
        return None
    fit = run(0.0)
    for _ in range(max_iter):
        if not clean(fit) or count() < min_points:
            break
        fit = run(0.0)
    if count() < min_points:
        return None
    fit = run(0.0)
    # 3. error scale from the cleaned circular fit
    err_scale = float(np.sqrt(max(fit["chi2_red"], 1.0)))
    s1 *= err_scale
    if double:
        s2 *= err_scale
    circ = run(0.0)

    # 4. eccentricity
    def choose():
        c = run(0.0)
        if e is not None:
            return run(e, None), "fixed", np.nan
        if e_max < 0.03:
            return c, "circular", np.nan
        x = run(None, priors=True)
        n = c["n"]
        k = 3 + int(double)
        bic_c = c["chi2"] + k * np.log(n)
        bic_e = x["chi2"] + x["chi2_prior"] + (k + 2) * np.log(n)
        return (x, "eccentric", bic_c - bic_e) if bic_c - bic_e > bic_margin else (c, "circular", bic_c - bic_e)

    fit, mode, dbic = choose()
    for _ in range(max_iter):
        if not clean(fit) or count() < min_points:
            break
        fit, mode, dbic = choose()
    if count() < min_points:
        return None

    shift, dchi2 = phase_shift_scan(t, a1, s1 / err_scale, base1 & ~blended, P, t0,     # Gaia's own errors
                                    a2 if double else None, s2 / err_scale if double else None,
                                    (base2 & ~blended) if double else None)

    exchanged = reversed_ = False
    if double and fit["k1"] < 0 and fit["k2"] < 0:
        k1, k1e, k2, k2e = -fit["k2"], fit["k2_err"], -fit["k1"], fit["k1_err"]
        fit.update(k1=k1, k1_err=k1e, k2=k2, k2_err=k2e, **sb2_masses(P, fit["e"], k1, k1e, k2, k2e))
        exchanged = True
    elif not double and fit["k1"] < 0:
        reversed_ = True
    n_ok = int(base1.sum() + (base2.sum() if double else 0))
    n_used = count()
    n_bl = int((base1 & blended).sum() + ((base2 & blended).sum() if double else 0))
    fit.update(n_used=n_used, n_clipped=n_ok - n_used - n_bl, n_swapped=int(swapped.sum()),
               n_excluded=int((ex & (ok1 | ok2 if double else ok1)).sum()), n_blended=n_bl,
               err_scale=err_scale, ecc_model=mode, delta_bic=float(dbic), e_max=float(e_max),
               e_at_limit=bool(mode == "eccentric" and fit["e"] > 0.95 * e_max),
               phase_shift=shift, phase_shift_dchi2=dchi2,
               components_exchanged=exchanged, phase_reversed=reversed_,
               signs_disagree=bool(double and (fit["k1"] < 0) != (fit["k2"] < 0)))
    fit["_arrays"] = dict(t=t, rv1=a1, err1=s1, keep1=keep1, rv2=a2, err2=s2, keep2=keep2, excluded=ex, blended=blended)
    return fit


# ------------------------------------------------------------------------- Gaia vs TESS table
ALIASES = (0.5, 1.0, 2.0, 1 / 3, 3.0, 2 / 3, 1.5)
TRUSTED_CLASSES = ("consistent", "deeper_in_gaia", "shallower_in_gaia")
WRONG_STAR_CLASSES = ("off_target",)
OUTER_RATIO = 5.0           # Gaia period this many times the TESS one: an outer orbit (third body)?


def host_status(triage_class):
    """What the triage says about the star Gaia measures: 'confirmed' (Gaia sees the TESS eclipse),
    'wrong_star' (Gaia flat where TESS eclipses), or 'unknown' (not enough Gaia points in eclipse,
    unreliable ephemeris, ... : says nothing either way)."""
    c = str(triage_class)
    return "confirmed" if c in TRUSTED_CLASSES else "wrong_star" if c in WRONG_STAR_CLASSES else "unknown"


def period_relation(ratio, alias, rel_err=np.nan, tol=0.01):
    """'match' (Gaia P = alias x TESS P within max(1%, 3 sigma)), 'outer' (Gaia P > 5x TESS P:
    possibly the orbit of a third body), or 'other'."""
    if not np.isfinite(ratio):
        return "unknown"
    t = max(tol, 3 * rel_err) if np.isfinite(rel_err) else tol
    if np.isfinite(alias) and abs(ratio / alias - 1) < t:
        return "match"
    return "outer" if ratio > OUTER_RATIO else "other"


def compare_solutions(sol, ebs, table_name):
    """One row per (solution, EB on that source).

    sol: Gaia solutions (source_id + any columns); ebs: Table with dr4_source_id, eb_id,
    tess_period, tess_secondary_phase, triage_class. Adds period ratio and nearest alias,
    e cos w comparison, mass function / M sin^3 i, and `trusted` (Gaia looks at the eclipsing
    star according to the triage).
    """
    if not len(sol):
        return Table()
    by = {}
    for r in ebs:
        by.setdefault(int(r["dr4_source_id"]), []).append(r)
    st, P, e, w = _col(sol, "solution_type"), _col(sol, "period"), _col(sol, "eccentricity"), _col(sol, "omega")
    Perr = _col(sol, "period_error")
    K1, K2, gam, sig = _col(sol, "k1"), _col(sol, "k2"), _col(sol, "gamma"), _col(sol, "significance")
    q, inc = _col(sol, "mass_ratio"), _col(sol, "inclination")
    tp, node, a0, plx, fl = (_col(sol, k) for k in ("t_periastron", "node", "a0", "parallax", "flags"))
    nan = np.full(len(sol), np.nan)
    st = st if st is not None else np.full(len(sol), "RVS" if table_name == "rvs_two_body_orbit" else "")
    P, Perr, e, w, K1, K2, gam, sig, q, inc, tp, node, a0, plx, fl = (
        x if x is not None else nan for x in (P, Perr, e, w, K1, K2, gam, sig, q, inc, tp, node, a0, plx, fl))
    rows = []
    for i, sid in enumerate(np.asarray(sol["source_id"], np.int64)):
        for eb in by.get(int(sid), []):
            pt = float(eb["tess_period"])
            ratio = P[i] / pt if pt > 0 else np.nan
            alias = min(ALIASES, key=lambda a: abs(ratio / a - 1)) if np.isfinite(ratio) else np.nan
            ee = e[i] if np.isfinite(e[i]) else 0.0
            ecw_gaia = ee * np.cos(np.radians(w[i])) if np.isfinite(w[i]) else np.nan
            ecw_tess = float(ecosw_from_secondary(eb["tess_secondary_phase"]))
            rel = period_relation(ratio, alias, Perr[i] / P[i] if P[i] > 0 else np.nan)
            row = dict(eb_id=str(eb["eb_id"]), dr4_source_id=int(sid), table=table_name, solution_type=str(st[i]),
                       gaia_period=float(P[i]), tess_period=pt, period_ratio=float(ratio),
                       period_alias=float(alias) if np.isfinite(alias) else np.nan,
                       period_match=rel == "match", period_relation=rel,
                       eccentricity=float(e[i]), omega_deg=float(w[i]),
                       ecosw_gaia=float(ecw_gaia), ecosw_tess=ecw_tess,
                       gamma=float(gam[i]), k1=float(K1[i]), k2=float(K2[i]), significance=float(sig[i]),
                       mass_ratio=float(q[i]), inclination=float(inc[i]),
                       period_error=float(Perr[i]), t_periastron=float(tp[i]), node_deg=float(node[i]),
                       a0=float(a0[i]), parallax=float(plx[i]), flags=float(fl[i]),
                       k2_from_q=False, m1=np.nan, m2=np.nan,
                       triage_class=str(eb["triage_class"]), host=host_status(eb["triage_class"]),
                       trusted=host_status(eb["triage_class"]) == "confirmed")
            k2 = K2[i]
            if (not np.isfinite(k2) and np.isfinite(K1[i]) and "SB2" in str(st[i]) and np.isfinite(q[i]) and q[i] > 0):
                k2 = abs(K1[i]) / q[i]                       # combined solutions give K1 and q = M2/M1 = K1/K2
                row.update(k2=float(k2), k2_from_q=True)
            if np.isfinite(K1[i]) and np.isfinite(k2) and k2 > 0:
                m1, m2 = msini3(P[i], abs(K1[i]), abs(k2), ee)
                row.update(m1_sin3i=float(m1), m2_sin3i=float(m2), mass_function=np.nan)
                if str(st[i]).startswith("Eclipsing") and np.isfinite(inc[i]) and inc[i] > 0:
                    s3 = np.sin(np.radians(inc[i])) ** 3     # photometric inclination of the eclipsing orbit
                    row.update(m1=float(m1 / s3), m2=float(m2 / s3))
            elif np.isfinite(K1[i]):
                row.update(m1_sin3i=np.nan, m2_sin3i=np.nan, mass_function=float(mass_function(P[i], abs(K1[i]), ee)))
            else:
                row.update(m1_sin3i=np.nan, m2_sin3i=np.nan, mass_function=np.nan)
            rows.append(row)
    return Table(rows=rows) if rows else Table()


def rv_targets(t):
    """DR4 IDs worth an epoch-RV refit: a spectroscopic solution whose period matches TESS (or an
    alias), on a host the triage does not say is the wrong star. The period match itself says RVS
    sees the binary, so hosts the photometry cannot judge ('unknown') are kept."""
    if not len(t):
        return []
    spec = np.array([tb == "rvs_two_body_orbit" or "SB" in str(s) or np.isfinite(k)
                     for tb, s, k in zip(t["table"], t["solution_type"], np.asarray(t["k1"], float))])
    keep = spec & np.asarray(t["period_match"], bool) & (np.asarray(t["host"]).astype(str) != "wrong_star")
    return sorted(set(int(x) for x in t["dr4_source_id"][keep]))


def report(t, found, columns=None, expected=None, failed=None, catalog="tebc"):
    """Markdown report. found: {table: found_columns}; columns: {table: all column names};
    expected: {table: N sources the cross-match says are in it}; failed: {table: error}."""
    L = [f"# Gaia DR4 orbit solutions for {catalog} EBs: {len(t)} (solution, EB) pairs", ""]
    for tbl, err in (failed or {}).items():
        L.append(f"- **{tbl}: query failed** ({err}). Nothing cached; the next run asks again.")
    for tbl, cols in found.items():
        n = len(set(np.asarray(t["dr4_source_id"])[np.asarray(t["table"]) == tbl])) if len(t) else 0
        exp = (expected or {}).get(tbl)
        L.append(f"- {tbl}: {n} sources" + (f" (the cross-match memberships say {exp})" if exp is not None else ""))
        miss = [k for k, v in cols.items() if v is None]
        L.append("  - columns used: " + ", ".join(f"{k}={v}" for k, v in cols.items() if v) +
                 (f"; not found: {', '.join(miss)}" if miss else ""))
        if columns and tbl in columns:
            L.append("  - all columns: " + ", ".join(columns[tbl]))
    if not len(t):
        return "\n".join(L + ["", "No solutions."]) + "\n"
    host = np.asarray(t["host"]).astype(str); rel = np.asarray(t["period_relation"]).astype(str)
    alias = np.asarray(t["period_alias"], float)
    L += ["", "Host: *confirmed* = the triage sees the TESS eclipse in Gaia (consistent, deeper, shallower); "
          "*wrong star* = off target; *unknown* = the photometry cannot tell (mostly not_covered: too few Gaia "
          "points in eclipse, common for the long periods RV orbits favour).",
          "Period: *match* = Gaia P equals TESS P or a simple multiple (within 1% or 3σ); *outer* = Gaia P more "
          f"than {OUTER_RATIO:g}× TESS P (an outer orbit, i.e. a third body, or a spurious solution); *other* = neither.",
          "", "| table | solution type | N | host confirmed / unknown / wrong star | period match (×1 / other alias) | outer | other | both K |",
          "|---|---|---|---|---|---|---|---|"]
    for tbl in sorted(set(t["table"])):
        for stp in sorted(set(t["solution_type"][t["table"] == tbl])):
            m = (t["table"] == tbl) & (t["solution_type"] == stp)
            mt = m & (rel == "match")
            L.append(f"| {tbl} | {stp or '–'} | {m.sum()} | {np.sum(m & (host == 'confirmed'))} / "
                     f"{np.sum(m & (host == 'unknown'))} / {np.sum(m & (host == 'wrong_star'))} | "
                     f"{mt.sum()} ({np.sum(mt & (alias == 1))} / {np.sum(mt & (alias != 1))}) | "
                     f"{np.sum(m & (rel == 'outer'))} | {np.sum(m & (rel == 'other'))} | "
                     f"{np.sum(m & np.isfinite(np.asarray(t['m1_sin3i'], float)))} |")
    L += ["", "Period relation by triage class:", "", "| triage class | match | outer | other |", "|---|---|---|---|"]
    for c in sorted(set(np.asarray(t["triage_class"]).astype(str))):
        m = np.asarray(t["triage_class"]).astype(str) == c
        L.append(f"| {c} | {np.sum(m & (rel == 'match'))} | {np.sum(m & (rel == 'outer'))} | {np.sum(m & (rel == 'other'))} |")

    def table(mask, title, limit=60):
        sub = t[mask]
        L.extend(["", f"## {title}: {len(sub)}", ""])
        if not len(sub):
            return
        if len(sub) > limit:                   # most informative first: both K, then by Gaia significance
            key = np.where(np.isfinite(np.asarray(sub["m1_sin3i"], float)), 0, 1)
            sig = np.nan_to_num(np.asarray(sub["significance"], float), nan=0.0)
            sub = sub[np.lexsort((-sig, key))][:limit]
            L.append(f"First {limit} (double-lined first, then by Gaia significance); all of them are in orbits.csv.")
            L.append("")
        L.extend(["| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|"])
        for r in sub:
            L.append(f"| {r['eb_id']} | {r['dr4_source_id']} | {r['tess_period']:.4f} | {r['gaia_period']:.4f} | "
                     f"{r['period_ratio']:.3f} | {r['eccentricity']:.3f} | {r['k1']:.1f} | {r['k2']:.1f} | "
                     f"{r['m1_sin3i']:.2f} | {r['m2_sin3i']:.2f} | {r['mass_function']:.3g} | {r['triage_class']} |")

    table((rel == "match") & (host != "wrong_star"), "Period matches TESS, host not ruled out (epoch-RV refit targets)")
    table((rel == "outer") & (host != "wrong_star"), f"Gaia period > {OUTER_RATIO:g}× TESS: outer-orbit candidates")
    table(host == "wrong_star", "On EBs the triage calls off target (RVs may be of another star)")
    return "\n".join(L) + "\n"


HOST_COLORS = {"confirmed": "#257de0", "unknown": "#8f8f8f", "wrong_star": "#f47230"}


def figure(t, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
    host = np.asarray(t["host"]).astype(str)
    for h, lab in (("confirmed", "Gaia sees the eclipse"), ("unknown", "photometry can't tell"), ("wrong_star", "off target")):
        m = host == h
        if m.any():
            ax[0].scatter(np.asarray(t["tess_period"])[m], np.asarray(t["period_ratio"])[m], s=22, color=HOST_COLORS[h],
                          edgecolors="white", linewidths=0.5, label=f"{lab} ({m.sum()})")
    for a in (0.5, 1, 2):
        ax[0].axhline(a, color="0.6", lw=0.8, ls="-" if a == 1 else ":")
    ax[0].axhline(OUTER_RATIO, color="0.75", lw=0.8, ls="--")
    ax[0].set_xscale("log"); ax[0].set_yscale("log")
    r = np.asarray(t["period_ratio"], float); r = r[np.isfinite(r) & (r > 0)]
    lo, hi = (min(r.min(), 0.4) / 1.3, max(r.max(), OUTER_RATIO) * 1.3) if len(r) else (0.3, 7)
    ticks = [x for x in (0.01, 0.1, 1 / 3, 0.5, 1, 2, 3, 5, 10, 100, 1000, 1e4) if lo <= x <= hi]
    ax[0].set_ylim(lo, hi); ax[0].minorticks_off()
    ax[0].set_yticks(ticks, ["1/3" if x == 1 / 3 else f"{x:g}" for x in ticks])
    ax[0].set_xlabel("TESS period (d)"); ax[0].set_ylabel("Gaia period / TESS period")
    ax[0].legend(fontsize=8, frameon=False)
    ax[0].set_title(f"Do Gaia's orbits agree with TESS? (dashed: {OUTER_RATIO:g}×, outer orbits above)", fontsize=10, loc="left")
    m = (host != "wrong_star") & np.isfinite(np.asarray(t["m1_sin3i"], float)) & np.asarray(t["period_match"], bool)
    if m.any():
        ax[1].scatter(np.asarray(t["m1_sin3i"])[m], np.asarray(t["m2_sin3i"])[m], s=26, color="#257de0",
                      edgecolors="white", linewidths=0.5)
        hi = float(np.nanmax(np.r_[t["m1_sin3i"][m], t["m2_sin3i"][m]])) * 1.1
        ax[1].plot([0, hi], [0, hi], color="0.6", lw=0.8)
        ax[1].set_xlim(0, hi); ax[1].set_ylim(0, hi)
    else:
        ax[1].text(0.5, 0.5, "no double-lined solutions matching TESS", ha="center", transform=ax[1].transAxes, color="0.4")
    ax[1].set_xlabel("M1 sin³i (M☉)"); ax[1].set_ylabel("M2 sin³i (M☉)")
    ax[1].set_title("Double-lined: component masses (Gaia K1, K2)", fontsize=10, loc="left")
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.savefig(out, dpi=130); plt.close(fig)


# ------------------------------------------------------------------------------ RV fit figures
STAR_COLORS = ("#257de0", "#f47230")     # star 1 (eclipsed at primary eclipse), star 2


def rv_page(fit, P, t0, title, out, eclipses=()):
    """One EB: epoch RVs folded on the TESS ephemeris (phase 0 = primary eclipse), the model, residuals.
    eclipses: (centre phase, total width) pairs, shaded. Points not used in the fit are crosses."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    A = fit["_arrays"]
    t = A["t"]
    ph = np.mod((t - t0) / P + 0.25, 1.0) - 0.25          # -0.25..0.75, eclipses at 0 and ~0.5
    grid = np.linspace(-0.25, 0.75, 400)
    tg = t0 + grid * P
    m1, m2 = model_rv(tg, P, t0, fit["e"], fit["w"], fit["gamma"],
                      fit["k1"] if not fit.get("components_exchanged") else -fit["k2"],
                      (fit["k2"] if not fit.get("components_exchanged") else -fit["k1"]) if fit["double"] else np.nan)
    mp1, mp2 = model_rv(t, P, t0, fit["e"], fit["w"], fit["gamma"],
                        fit["k1"] if not fit.get("components_exchanged") else -fit["k2"],
                        (fit["k2"] if not fit.get("components_exchanged") else -fit["k1"]) if fit["double"] else np.nan)
    fig, (ax, rx) = plt.subplots(2, 1, figsize=(7.5, 5.6), sharex=True, gridspec_kw=dict(height_ratios=(3, 1)),
                                 constrained_layout=True)
    ex = bool(fit.get("components_exchanged"))
    if fit["double"]:
        rows = [("rv1", "err1", "keep1", m1, mp1, "star 2" if ex else "star 1 (eclipsed at phase 0)"),
                ("rv2", "err2", "keep2", m2, mp2, "star 1 (eclipsed at phase 0)" if ex else "star 2")]
    else:
        rows = [("rv1", "err1", "keep1", m1, mp1, "RVS single-star velocities")]
    for j, (v, ev, kp, mg, mp, lab) in enumerate(rows):
        c = STAR_COLORS[1] if lab.startswith("star 2") else STAR_COLORS[0]
        k = A[kp]
        ax.plot(grid, mg, color=c, lw=1.6)
        ax.errorbar(ph[k], A[v][k], A[ev][k], fmt="o", ms=4, color=c, mec="white", mew=0.5, elinewidth=0.8, label=lab)
        nu = ~k & np.isfinite(A[v])
        ax.plot(ph[nu], A[v][nu], "x", color=c, ms=6, alpha=0.8,
                label="not used (in eclipse, blended or outlier)" if j == len(rows) - 1 and nu.any() else None)
        rx.errorbar(ph[k], (A[v] - mp)[k], A[ev][k], fmt="o", ms=3, color=c, elinewidth=0.6)
    ax.axhline(fit["gamma"], color="0.7", lw=0.8, ls=":")
    for a in (ax, rx):
        for x in (0, 0.5):
            a.axvline(x, color="0.85", lw=0.8, zorder=0)
        for c0, wd in eclipses:
            if np.isfinite(c0) and np.isfinite(wd):
                for off in (-1, 0, 1):
                    a.axvspan(c0 + off - wd / 2, c0 + off + wd / 2, color="0.93", zorder=-1, lw=0)
        a.set_xlim(-0.25, 0.75)
        a.spines[["top", "right"]].set_visible(False)
    rx.axhline(0, color="0.6", lw=0.8)
    ax.set_ylabel("RV (km/s)"); rx.set_ylabel("O−C"); rx.set_xlabel("phase (TESS ephemeris; 0 = primary eclipse)")
    ax.legend(fontsize=8, frameon=False, loc="upper right")
    if fit["double"]:
        sub = (f"K1 {fit['k1']:.1f}±{fit['k1_err']:.1f}, K2 {fit['k2']:.1f}±{fit['k2_err']:.1f} km/s;  "
               f"M1 sin³i {fit['m1_sin3i']:.3g}±{fit['m1_sin3i_err']:.2g}, M2 sin³i {fit['m2_sin3i']:.3g}±{fit['m2_sin3i_err']:.2g} M☉")
    else:
        sub = f"K1 {fit['k1']:.1f}±{fit['k1_err']:.1f} km/s;  f(M) {fit['mass_function']:.3g} M☉"
    sub += f";  e {fit['e']:.3f} ({fit['ecc_model']}), χ²ν {fit['chi2_red']:.1f}, {fit['n_used']} pts"
    ax.set_title(f"{title}\n{sub}", fontsize=9, loc="left")
    fig.savefig(out, dpi=110); plt.close(fig)


def rv_summary_figure(t, out):
    """Our K against Gaia's, and the SB2 masses (M sin^3 i)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), constrained_layout=True)
    good = np.asarray(t["good"], bool) if "good" in t.colnames else np.ones(len(t), bool)
    for col, gcol, lab, c in (("k1", "gaia_k1", "K1", STAR_COLORS[0]), ("k2", "gaia_k2", "K2", STAR_COLORS[1])):
        x, y = np.abs(np.asarray(t[gcol], float)), np.abs(np.asarray(t[col], float))
        m = np.isfinite(x) & np.isfinite(y)
        if (m & good).any():
            ax[0].scatter(x[m & good], y[m & good], s=16, color=c, edgecolors="white", linewidths=0.4,
                          label=f"{lab} ({(m & good).sum()})")
        if (m & ~good).any():
            ax[0].scatter(x[m & ~good], y[m & ~good], s=18, color="0.6", marker="x", linewidths=0.8,
                          label=f"{lab}, fit flagged ({(m & ~good).sum()})")
    lim = ax[0].get_xlim()[1] if len(t) else 1
    ax[0].plot([0, lim], [0, lim], color="0.6", lw=0.8)
    ax[0].set_xlabel("Gaia solution K (km/s)"); ax[0].set_ylabel("this fit, TESS ephemeris (km/s)")
    ax[0].legend(fontsize=8, frameon=False); ax[0].set_title("Semi-amplitudes: ours vs Gaia's", fontsize=10, loc="left")
    d = np.asarray(t["double"], bool)
    m1, m2 = np.asarray(t["m1_sin3i"], float), np.asarray(t["m2_sin3i"], float)
    e1, e2 = np.asarray(t["m1_sin3i_err"], float), np.asarray(t["m2_sin3i_err"], float)
    m = d & np.isfinite(m1) & np.isfinite(m2) & good
    if m.any():
        ax[1].errorbar(m1[m], m2[m], xerr=e1[m], yerr=e2[m], fmt="o", ms=3.5, color=STAR_COLORS[0],
                       mec="white", mew=0.4, elinewidth=0.5, alpha=0.9)
        hi = float(np.nanpercentile(np.r_[m1[m], m2[m]], 99)) * 1.15
        ax[1].plot([0, hi], [0, hi], color="0.6", lw=0.8); ax[1].set_xlim(0, hi); ax[1].set_ylim(0, hi)
    else:
        ax[1].text(0.5, 0.5, "no double-lined fits", ha="center", transform=ax[1].transAxes, color="0.4")
    ax[1].set_xlabel("M1 sin³i (M☉)"); ax[1].set_ylabel("M2 sin³i (M☉)")
    ax[1].set_title(f"Double-lined fits not flagged: {int(m.sum())} systems", fontsize=10, loc="left")
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.savefig(out, dpi=130); plt.close(fig)