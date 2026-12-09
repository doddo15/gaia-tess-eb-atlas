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
    "goodness_of_fit": ("goodness_of_fit",),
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


def fit_rv(t1, rv1, err1, P, t0, t2=None, rv2=None, err2=None, e=None, w=None, e_max=0.9, grid=41):
    """Fit RVs with P and the primary-eclipse time t0 fixed (from TESS).

    t1, rv1, err1: primary (or the only) component; t2, rv2, err2: secondary for a double-lined
    system. e, w: fix them (e=0 for circular); otherwise searched on a grid in (sqrt(e) cos w,
    sqrt(e) sin w), refined twice. Uncertainties are scaled by sqrt(chi2_red) when it exceeds 1
    (errors that are too small), and those of gamma/K are at the best e, w.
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

    if e is not None:
        best = (float(e), float(w if w is not None else np.pi / 2))
    else:
        r = np.sqrt(e_max)
        best, best_chi2 = (0.0, np.pi / 2), chi2_at(0.0, np.pi / 2)[2]
        lo_x, hi_x, lo_y, hi_y = -r, r, -r, r
        for _ in range(3):
            xs, ys = np.linspace(lo_x, hi_x, grid), np.linspace(lo_y, hi_y, grid)
            for x in xs:
                for y in ys:
                    ee = x * x + y * y
                    if ee >= e_max:
                        continue
                    c2 = chi2_at(ee, np.arctan2(y, x))[2]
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
    k1, k2 = abs(out["k1"]), abs(out["k2"])
    if double:
        m1, m2 = msini3(P, k1, k2, out["e"])
        # linear propagation from K1, K2 (e fixed at its best value)
        f = C_MASS * (1 - out["e"] ** 2) ** 1.5 * P
        dm1 = f * np.hypot(2 * (k1 + k2) * k2 * out["k1_err"], ((k1 + k2) ** 2 + 2 * (k1 + k2) * k2) * out["k2_err"])
        dm2 = f * np.hypot(((k1 + k2) ** 2 + 2 * (k1 + k2) * k1) * out["k1_err"], 2 * (k1 + k2) * k1 * out["k2_err"])
        out.update(m1_sin3i=float(m1), m1_sin3i_err=float(dm1), m2_sin3i=float(m2), m2_sin3i_err=float(dm2),
                   q=float(k1 / k2) if k2 > 0 else np.nan)
    else:
        out.update(mass_function=float(mass_function(P, k1, out["e"])),
                   mass_function_err=float(3 * mass_function(P, k1, out["e"]) * out["k1_err"] / k1) if k1 > 0 else np.nan)
    return out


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
    nan = np.full(len(sol), np.nan)
    st = st if st is not None else np.full(len(sol), "")
    P, Perr, e, w, K1, K2, gam, sig = (x if x is not None else nan for x in (P, Perr, e, w, K1, K2, gam, sig))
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
                       triage_class=str(eb["triage_class"]), host=host_status(eb["triage_class"]),
                       trusted=host_status(eb["triage_class"]) == "confirmed")
            if np.isfinite(K1[i]) and np.isfinite(K2[i]) and K2[i] > 0:
                m1, m2 = msini3(P[i], abs(K1[i]), abs(K2[i]), ee)
                row.update(m1_sin3i=float(m1), m2_sin3i=float(m2), mass_function=np.nan)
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


def report(t, found, columns=None, expected=None, failed=None):
    """Markdown report. found: {table: found_columns}; columns: {table: all column names};
    expected: {table: N sources the cross-match says are in it}; failed: {table: error}."""
    L = [f"# Gaia DR4 orbit solutions for TEBC EBs: {len(t)} (solution, EB) pairs", ""]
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

    def table(mask, title):
        sub = t[mask]
        L.extend(["", f"## {title}: {len(sub)}", ""])
        if not len(sub):
            return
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