"""Gaia DR4 orbit masses against a catalog's own masses (step 17).

The question: are Gaia's double-lined (SB2) orbits good enough to weigh the stars of these EBs, or
are their errors too large, or their values biased? Written for the M&M catalog, whose masses come
from broadband SED fits (Oddo et al. 2026, Table 3), where the RVS band is a poor match to M dwarfs
(the Ca II triplet is weak and molecular bands dominate), but nothing here is specific to M dwarfs:
any catalog with m1, m2 columns (or a --masses file) works.

Three tests, from most to least direct:
  - masses: Gaia M sin^3 i (from K1, K2, e, P) turned into masses with an inclination (Gaia's own
    for EclipsingSpectroSB2, a user file, or the eclipse prior below), against the catalog masses.
    Gaia's 'primary' is not necessarily TESS's, so the comparison is label-free: total mass, the
    heavier star against the heavier star, and q <= 1 against q <= 1.
  - semi-amplitudes: Gaia K against the K the catalog masses predict at the TESS period. Works for
    single-lined solutions too, and separates the two usual failure modes: blended lines pull both
    K down (total mass low, q fine), a wrong mass scale moves the total mass with K right.
  - Gaia's own masses (gaiadr4.nss_masses), when they can be found, against the catalog.

The eclipse prior: an EB eclipses only if cos i < (R1 + R2) / a, so with no measured inclination
cos i is drawn uniformly from [0, (R1 + R2) / a] (isotropic orbits that eclipse). Radii from the
catalog (M&Ms: Table 3), else (R1 + R2) / a ~ pi x the primary eclipse width in phase, else 0.2.

Errors: Monte Carlo over Gaia's quoted errors on K1, K2 (or K1 and q for combined solutions, which
give K2 = K1 / q), e and i; correlations between them (Gaia's `correlations` column) are not used.
Catalog masses carry a fractional error (--mass-err, or per star from a --masses file).

Numpy only; scripts/17_mass_check.py reads and writes the files.
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table

from .orbits import C_MASS, ORBIT_COLUMNS, compare_solutions

K_UNIT = C_MASS ** (-1 / 3)        # km/s: K1 = K_UNIT m2 sin i / ((m1+m2)^(2/3) P^(1/3) sqrt(1-e^2)), Msun, days
_GM_SUN, _R_SUN, _DAY = 1.32712440018e20, 6.957e8, 86400.0
A_UNIT = (_GM_SUN * _DAY ** 2 / (4 * np.pi ** 2)) ** (1 / 3) / _R_SUN    # Rsun: a = A_UNIT M^(1/3) P^(2/3)

# error and bookkeeping columns, first name found wins (DR3 names; add DR4's if the report says one is missing)
EXTRA_COLUMNS = {
    "k1_error": ("semi_amplitude_primary_error", "k1_error"),
    "k2_error": ("semi_amplitude_secondary_error", "k2_error"),
    "mass_ratio_error": ("mass_ratio_error",),
    "eccentricity_error": ("eccentricity_error",),
    "inclination_error": ("inclination_error",),
    "n_rv1": ("rv_n_good_obs_primary", "rv_n_obs_primary", "rv_nb_combined_transits"),
    "n_rv2": ("rv_n_good_obs_secondary", "rv_n_obs_secondary"),
    "gof": ("goodness_of_fit", "gof"),
}
# gaiadr4.nss_masses (DR3's binary_masses names); value and 16/84 bounds per star
NSS_MASS_COLUMNS = {
    "m1": ("m1", "mass_primary", "m1_value"), "m1_lower": ("m1_lower",), "m1_upper": ("m1_upper",),
    "m2": ("m2", "mass_secondary", "m2_value"), "m2_lower": ("m2_lower",), "m2_upper": ("m2_upper",),
    "method": ("combination_method", "method"),
}
SB2_TYPES = ("SB2", "EclipsingSpectroSB2", "AstroSpectroSB2", "SB2ScanAngleK1", "SB2C")


def _get(t, names, n=None):
    """Float column under the first of `names` present (masked -> NaN), else NaNs."""
    for c in names:
        if c in t.colnames:
            try:
                return np.asarray(np.ma.filled(np.ma.asarray(t[c], dtype=float), np.nan), float)
            except (TypeError, ValueError):
                return np.array([np.nan if str(x) in ("", "--", "nan") else float(x) for x in t[c]])
    return np.full(len(t) if n is None else n, np.nan)


def _found(t, mapping):
    return {k: next((c for c in names if c in t.colnames), None) for k, names in mapping.items()}


def is_double_lined(solution_type):
    s = str(solution_type)
    return "SB2" in s


# ------------------------------------------------------------------------------------- physics
def predicted_k(P, m1, m2, e=0.0, sin_i=1.0):
    """(K1, K2) in km/s from masses (Msun), period (days), e and sin i. K1 is star 1's (mass m1)."""
    P, m1, m2, e, s = (np.asarray(x, float) for x in (P, m1, m2, e, sin_i))
    f = K_UNIT * s / ((m1 + m2) ** (2 / 3) * P ** (1 / 3) * np.sqrt(1 - e ** 2))
    return f * m2, f * m1


def semi_major_axis(P, M):
    """Relative orbit a (Rsun) for period P (days) and total mass M (Msun)."""
    return A_UNIT * np.asarray(M, float) ** (1 / 3) * np.asarray(P, float) ** (2 / 3)


def cos_i_max(P, M, r1=np.nan, r2=np.nan, width=np.nan, default=0.2):
    """Largest cos i that still eclipses: (R1 + R2) / a from radii, else pi x primary width (phase),
    else `default`. Returns (value, source)."""
    if all(np.isfinite(x) and x > 0 for x in (P, M, r1, r2)):
        return float(min(1.0, (r1 + r2) / semi_major_axis(P, M))), "radii"
    if np.isfinite(width) and width > 0:
        return float(min(1.0, np.pi * width)), "width"
    return float(default), "default"


def _summ(x):
    x = x[np.isfinite(x)]
    if not len(x):
        return np.nan, np.nan
    lo, med, hi = np.percentile(x, [16, 50, 84])
    return float(med), float(0.5 * (hi - lo))


def mc_masses(P, e, e_err, k1, k1_err, k2=np.nan, k2_err=np.nan, q=np.nan, q_err=np.nan,
              inc=np.nan, inc_err=np.nan, cimax=np.nan, n=4000, seed=0):
    """Masses from a double-lined orbit by Monte Carlo over the quoted errors.

    m1 is the mass of the star whose semi-amplitude is K1. K2 from q (= K1/K2 = m2/m1) when K2 is
    not given. Inclination: Gaia's (inc, inc_err, degrees) if given, else cos i uniform in [0, cimax],
    else none (only M sin^3 i). Returns {name: value, name_err: half the 16-84% range} for m1_sin3i,
    m2_sin3i, mtot_sin3i, q_k, and m1, m2, mtot, sin3i when there is an inclination; plus incl_source."""
    rng = np.random.default_rng(seed)

    def draw(x, s):
        return x + (s if np.isfinite(s) and s > 0 else 0.0) * rng.standard_normal(n)

    if not (np.isfinite(k1) and np.isfinite(P) and P > 0):
        return {}
    K1 = np.abs(draw(k1, k1_err))
    if np.isfinite(k2) and k2 != 0:
        K2 = np.abs(draw(k2, k2_err))
    elif np.isfinite(q) and q > 0:
        K2 = K1 / np.clip(draw(q, q_err), 1e-3, None)
    else:
        return {}
    E = np.clip(draw(e if np.isfinite(e) else 0.0, e_err), 0.0, 0.95)
    f = C_MASS * (1 - E ** 2) ** 1.5 * (K1 + K2) ** 2 * P
    m1s, m2s = f * K2, f * K1
    out = {}
    for name, x in (("m1_sin3i", m1s), ("m2_sin3i", m2s), ("mtot_sin3i", m1s + m2s), ("q_k", K1 / K2)):
        out[name], out[name + "_err"] = _summ(x)
    s3, src = None, ""
    if np.isfinite(inc) and inc > 0:
        s3, src = np.abs(np.sin(np.radians(draw(inc, inc_err)))) ** 3, "gaia"
    elif np.isfinite(cimax) and cimax > 0:
        ci = rng.uniform(0.0, min(cimax, 1.0), n)
        s3, src = (1 - ci ** 2) ** 1.5, "eclipses"
    if s3 is not None:
        s3 = np.clip(s3, 1e-3, None)
        for name, x in (("m1", m1s / s3), ("m2", m2s / s3), ("mtot", (m1s + m2s) / s3), ("sin3i", s3)):
            out[name], out[name + "_err"] = _summ(x)
    out["incl_source"] = src
    return out


# --------------------------------------------------------------------------------- comparison
def eb_table(cat, dr4_ids, masses=None, mass_err=0.10, inclinations=None, triage=None):
    """One row per EB with a DR4 ID: what the comparison needs from the catalog side.

    masses: optional Table (eb_id or tic_id, m1, m2, optional m1_err, m2_err) overriding the
    catalog's m1, m2; mass_err: fractional error where none is given. inclinations: optional
    Table (eb_id or tic_id, inc, optional inc_err), e.g. from your own light-curve fits.
    triage: optional {eb_id: class}."""
    def keyed(t):
        if t is None:
            return {}
        out = {}
        for r in t:
            if "eb_id" in t.colnames:
                out[str(r["eb_id"])] = r
            if "tic_id" in t.colnames:
                out[f"TIC{int(r['tic_id'])}"] = r
        return out

    mk, ik = keyed(masses), keyed(inclinations)
    triage = triage or {}

    def val(r, c):
        if r is None or c not in r.colnames:
            return np.nan
        v = r[c]
        return np.nan if np.ma.is_masked(v) or str(v) in ("", "--") else float(v)

    rows = []
    for r in cat:
        eb = str(r["eb_id"])
        if eb not in dr4_ids:
            continue
        tic = f"TIC{int(r['tic_id'])}" if "tic_id" in cat.colnames else ""
        m = mk.get(eb, mk.get(tic))
        m1 = val(m, "m1") if m is not None else val(r, "m1")
        m2 = val(m, "m2") if m is not None else val(r, "m2")
        e1 = val(m, "m1_err") if m is not None else np.nan
        e2 = val(m, "m2_err") if m is not None else np.nan
        e1 = e1 if np.isfinite(e1) else mass_err * m1
        e2 = e2 if np.isfinite(e2) else mass_err * m2
        inc = ik.get(eb, ik.get(tic))
        flags = str(r["mms_flags"]) if "mms_flags" in cat.colnames else ""
        rows.append(dict(
            eb_id=eb, tic_id=int(r["tic_id"]) if "tic_id" in cat.colnames else -1, dr4_source_id=int(dr4_ids[eb]),
            tess_period=val(r, "period"), tess_secondary_phase=val(r, "secondary_phase"),
            primary_width=val(r, "primary_width"), cat_ecc=val(r, "ecc"),
            cat_m1=m1, cat_m1_err=e1, cat_m2=m2, cat_m2_err=e2, r1=val(r, "r1"), r2=val(r, "r2"),
            teff=val(r, "teff"), teff2=val(r, "teff2"), gmag=val(r, "gmag"), distance_pc=val(r, "distance_pc"),
            ruwe=val(r, "ruwe"), user_inc=val(inc, "inc"), user_inc_err=val(inc, "inc_err"),
            shared_signal="shared_signal" in flags, catalog_flags=flags,
            triage_class=str(triage.get(eb, "not_triaged"))))
    return Table(rows=rows) if rows else Table()


def _log_pull(g, sg, c, sc):
    """ln(g/c) and its error from fractional errors."""
    ok = (g > 0) & (c > 0)
    r = np.where(ok, np.log(np.where(ok, g, 1) / np.where(ok, c, 1)), np.nan)
    s = np.sqrt((sg / g) ** 2 + (sc / c) ** 2)
    return r, s


def compare(solutions, ebs, table_name, n_mc=4000, seed=0):
    """One row per (Gaia solution with a semi-amplitude, EB on that source): Gaia masses and K
    against the catalog's, label-free. `solutions`: rows of nss_two_body_orbit or rvs_two_body_orbit;
    `ebs`: eb_table output."""
    if not len(solutions) or not len(ebs):
        return Table()
    rows = []
    by_eb = {str(r["eb_id"]): r for r in ebs}
    ex = {k: _get(solutions, names) for k, names in EXTRA_COLUMNS.items()}
    for i in range(len(solutions)):
        base = compare_solutions(solutions[i:i + 1], ebs, table_name)
        for b in base:
            if not np.isfinite(b["k1"]):
                continue
            e = by_eb[str(b["eb_id"])]
            d = {c: b[c] for c in ("eb_id", "dr4_source_id", "table", "solution_type", "gaia_period", "tess_period",
                                   "period_ratio", "period_alias", "period_relation", "eccentricity", "k1", "k2",
                                   "mass_ratio", "inclination", "significance", "k2_from_q", "host")}
            d.update({k: float(v[i]) for k, v in ex.items()})
            for c in ("tic_id", "cat_m1", "cat_m1_err", "cat_m2", "cat_m2_err", "r1", "r2", "teff", "teff2", "gmag",
                      "distance_pc", "ruwe", "shared_signal", "catalog_flags", "triage_class", "cat_ecc"):
                d[c] = e[c]
            P = float(b["gaia_period"])
            double = is_double_lined(b["solution_type"]) and np.isfinite(b["k2"])
            d["double_lined"] = bool(double)
            mc_tot = e["cat_m1"] + e["cat_m2"]
            cim, cim_src = cos_i_max(P, mc_tot, e["r1"], e["r2"], e["primary_width"])
            d["cos_i_max"], d["cos_i_max_source"] = cim, cim_src
            # inclination: Gaia's eclipsing solution, else the user's, else the eclipse prior
            inc, inc_err = float(b["inclination"]), float(ex["inclination_error"][i])
            if not (str(b["solution_type"]).startswith("Eclipsing") and np.isfinite(inc)):
                inc, inc_err = float(e["user_inc"]), float(e["user_inc_err"])
            mc = mc_masses(P, float(b["eccentricity"]), d["eccentricity_error"], float(b["k1"]), d["k1_error"],
                           float(b["k2"]) if not b["k2_from_q"] else np.nan, d["k2_error"],
                           float(b["mass_ratio"]), d["mass_ratio_error"], inc, inc_err, cim, n_mc, seed + i) \
                if double else {}
            for k in ("m1_sin3i", "m2_sin3i", "mtot_sin3i", "q_k", "m1", "m2", "mtot", "sin3i"):
                d[f"gaia_{k}"] = mc.get(k, np.nan)
                d[f"gaia_{k}_err"] = mc.get(k + "_err", np.nan)
            d["incl_source"] = mc.get("incl_source", "") if double else \
                ("gaia" if np.isfinite(inc) else "eclipses")
            # label-free: the star with the smaller K is the heavier one
            k1, k2 = abs(float(b["k1"])), abs(float(b["k2"]))
            heavy_first = k1 <= k2 if double else True
            d["gaia_primary_heavier"] = ("yes" if heavy_first else "no") if double else ""
            gb, gs = (d["gaia_m1"], d["gaia_m2"]) if heavy_first else (d["gaia_m2"], d["gaia_m1"])
            sgb, sgs = (d["gaia_m1_err"], d["gaia_m2_err"]) if heavy_first else (d["gaia_m2_err"], d["gaia_m1_err"])
            c1, c2 = e["cat_m1"], e["cat_m2"]
            cb, cs, scb, scs = (c1, c2, e["cat_m1_err"], e["cat_m2_err"]) if c1 >= c2 else \
                (c2, c1, e["cat_m2_err"], e["cat_m1_err"])
            d.update(gaia_m_heavy=gb, gaia_m_heavy_err=sgb, gaia_m_light=gs, gaia_m_light_err=sgs,
                     cat_m_heavy=cb, cat_m_heavy_err=scb, cat_m_light=cs, cat_m_light_err=scs,
                     cat_mtot=mc_tot, cat_mtot_err=float(np.hypot(scb, scs)),
                     cat_q=cs / cb if cb > 0 else np.nan,
                     gaia_q=min(k1 / k2, k2 / k1) if double and k1 > 0 and k2 > 0 else np.nan)
            # semi-amplitudes the catalog masses predict (sin^3 i from the same inclination route)
            s = np.nan
            if np.isfinite(inc):
                s = abs(np.sin(np.radians(inc)))
            elif np.isfinite(cim):
                s = float(np.mean(np.sqrt(1 - np.random.default_rng(seed).uniform(0, cim, 4000) ** 2)))
            ecc_pred = float(b["eccentricity"]) if np.isfinite(b["eccentricity"]) else 0.0
            kp_heavy, kp_light = predicted_k(P, cb, cs, min(ecc_pred, 0.95), s)
            d["k_pred_heavy"], d["k_pred_light"] = float(kp_heavy), float(kp_light)
            if double:
                kh, kl = (k1, k2) if heavy_first else (k2, k1)
                d["k_ratio_heavy"] = kh / kp_heavy if kp_heavy > 0 else np.nan
                d["k_ratio_light"] = kl / kp_light if kp_light > 0 else np.nan
                d["k_ratio_single"] = np.nan
            else:
                # one set of lines: most likely the brighter (heavier) star; blended twin lines pull K down
                d["k_ratio_heavy"] = d["k_ratio_light"] = np.nan
                d["k_ratio_single"] = k1 / kp_heavy if kp_heavy > 0 else np.nan
            for which, g, sg, c, sc in (("mtot", d["gaia_mtot"], d["gaia_mtot_err"], mc_tot, d["cat_mtot_err"]),
                                        ("heavy", gb, sgb, cb, scb), ("light", gs, sgs, cs, scs)):
                r, sr = _log_pull(np.float64(g), np.float64(sg), np.float64(c), np.float64(sc))
                d[f"ratio_{which}"] = float(np.exp(r)) if np.isfinite(r) else np.nan
                d[f"lnratio_{which}_err"] = float(sr)
                d[f"lnratio_{which}_err_gaia"] = float(sg / g) if g > 0 else np.nan
                d[f"pull_{which}"] = float(r / sr) if np.isfinite(r) and sr > 0 else np.nan
            d["gaia_prec_heavy"] = sgb / gb if gb > 0 else np.nan
            d["gaia_prec_light"] = sgs / gs if gs > 0 else np.nan
            rows.append(d)
    return Table(rows=rows) if rows else Table()


def usable(t):
    """On the TESS period (Gaia P = 1x or 2x TESS: Gaia right where TESS has half the orbit), not a
    TESS signal shared by neighbouring TICs, not a host the triage calls the wrong star."""
    if not len(t):
        return np.zeros(0, bool)
    alias = np.asarray(t["period_alias"], float)
    rel = np.asarray(t["period_relation"]).astype(str)
    return (rel == "match") & np.isin(alias, (1.0, 2.0)) & ~np.asarray(t["shared_signal"], bool) \
        & (np.asarray(t["host"]).astype(str) != "wrong_star")


def ratio_stats(ratio, lnerr_gaia, lnerr_total, n_boot=2000, seed=0):
    """Summary of Gaia/catalog ratios: median with a bootstrap error, robust scatter of ln ratio,
    the median Gaia fractional error, chi2_nu of ln ratio about 0 with Gaia errors alone and with
    both, and the extra scatter Gaia's errors do not explain."""
    r = np.asarray(ratio, float)
    k = np.isfinite(r) & (r > 0)
    out = dict(n=int(k.sum()))
    if k.sum() == 0:
        return out
    lr, eg, et = np.log(r[k]), np.asarray(lnerr_gaia, float)[k], np.asarray(lnerr_total, float)[k]
    rng = np.random.default_rng(seed)
    med = float(np.median(lr))
    boot = np.median(rng.choice(lr, (n_boot, len(lr))), axis=1) if len(lr) > 1 else np.array([med])
    scat = 1.4826 * float(np.median(np.abs(lr - med))) if len(lr) > 1 else np.nan
    ge = float(np.nanmedian(eg))
    out.update(median=float(np.exp(med)), median_err=float(np.exp(med) * np.std(boot)), scatter=scat,
               gaia_err=ge,
               chi2nu_gaia=float(np.nanmean((lr / eg) ** 2)) if np.isfinite(eg).any() else np.nan,
               chi2nu_both=float(np.nanmean((lr / et) ** 2)) if np.isfinite(et).any() else np.nan,
               extra_scatter=float(np.sqrt(max(0.0, scat ** 2 - ge ** 2))) if np.isfinite(scat) else np.nan,
               within_1sigma=float(np.nanmean(np.abs(lr / et) < 1)), within_3sigma=float(np.nanmean(np.abs(lr / et) < 3)))
    return out


def nss_masses_table(t):
    """gaiadr4.nss_masses rows -> source_id, m1, m1_err, m2, m2_err, method (errors: half the
    lower-upper range, or the error column if there is one)."""
    if t is None or not len(t):
        return Table(), {}
    found = _found(t, NSS_MASS_COLUMNS)
    out = Table()
    out["source_id"] = np.asarray(t["source_id"], np.int64)
    for s in ("m1", "m2"):
        v = _get(t, NSS_MASS_COLUMNS[s])
        lo, hi = _get(t, NSS_MASS_COLUMNS[s + "_lower"]), _get(t, NSS_MASS_COLUMNS[s + "_upper"])
        err = _get(t, (s + "_error",))
        out[f"nss_{s}"] = v
        out[f"nss_{s}_err"] = np.where(np.isfinite(err), err, 0.5 * (hi - lo))
    out["nss_method"] = np.asarray(t[found["method"]]).astype(str) if found["method"] else np.full(len(t), "")
    return out, found
