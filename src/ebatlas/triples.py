"""Third bodies around TESS EBs from Gaia DR4 orbits: which orbit is what, and how outer orbits are aligned.

For every Gaia orbit solution on an EB (step 11's orbits.csv):

  1. What it is (`classify`): the eclipsing pair itself ('inner', period = TESS period or a simple
     multiple), a third body ('outer_*', Gaia period > 5 x TESS), another star ('other_star', the
     triage says Gaia does not see the eclipsing star) or neither ('unrelated').
  2. Outer orbits are tested:
       - dynamical stability (Mardling & Aarseth 2001, coplanar, the strictest case): an orbit too
         close to the inner pair to be stable is not a real third body of this EB;
       - Gaia scanning-law aliases (63 d precession, 1 yr and harmonics, their beats) and periods
         beyond ~90% of the DR4 baseline: suspect;
       - light-travel time (`fit_ltte`): a real companion moves the EB, so TESS eclipses arrive early
         and late by up to a_12 sin i / c with the outer period and phase. Gaia's orbit predicts that
         curve: from an astrometric orbit, a0 / parallax * sin i (a lower limit: the photocentre moves
         less than the EB when the third star gives light), from a spectroscopic one K P sqrt(1-e^2) /
         2 pi, with no free shape. The TESS sector timings (refit_timings.csv) are fitted with a free
         linear ephemeris plus amplitude x that shape; a significant amplitude at Gaia's phase confirms
         the companion, a clear absence contradicts it.
  3. Masses: the tertiary mass from the astrometric orbit (dark-companion approximation) and the
     EB mass (Gaia SB2 / our RV fit / a main-sequence guess from Teff).
  4. Which star Gaia's velocities follow (`rv_star`): a spectroscopic outer orbit fixes the sign of
     the light-time curve. Timings in phase with it (amplitude ratio ~1) mean the RVs are the EB's;
     timings in antiphase mean the RVs are the *third star's* (its sharp lines dominate the RVS
     spectrum while the EB's lines are smeared by the inner orbit), and then the amplitude ratio is
     the outer mass ratio M3 / M12: a double-lined outer orbit, with dynamical masses where Gaia
     gives the inclination and, from the photocentre orbit, the third star's share of the G light.
     Pure astrometric orbits cannot do this: Gaia gives their node in [0, 180) deg, so their sign
     is arbitrary.
  5. Alignment (`alignment_stats`, one orbit per EB): eclipses fix the inner inclination at ~90 deg but not its
     position angle on the sky, so one system gives only a lower limit on the mutual inclination,
     |90 deg - i_out|. Across a population, aligned triples pile up at |cos i_out| ~ 0 while random
     orientations are uniform in |cos i_out|; a control sample of astrometric orbits around
     non-eclipsing stars measures Gaia's own inclination selection (face-on orbits are easier to
     detect), which must be compared against, not ignored. Noise in the Thiele-Innes constants
     also pushes fitted inclinations towards edge-on (pure noise gives median |cos i| 0.27), so the
     test is also made against isotropic orbits passed through that noise at each orbit's
     significance (`ti_noise_null`), and `aligned_fraction` fits the share of nearly coplanar
     systems.

Assumptions to check against the DR4 documentation (the report repeats them): astrometric
semi_major_axis is the photocentre a0 in mas; t_periastron is in days from the reference epoch
(ref_epoch, Julian years; J2016.0 in DR3). The LTTE fit also scans the outer phase freely, so a
wrong reference epoch shows up as a consistent phase offset rather than a silent failure.
"""
from __future__ import annotations

import numpy as np

from .orbits import _true_anomaly

C_AU_S = 499.004784                   # light travel time for 1 AU, s
AU_KM = 1.495978707e8
DR4_BASELINE_D = 2010.0               # ~66 months of data
PRECESSION_D = 62.97                  # Gaia scanning-law precession period
OUTER_MIN_RATIO = 5.0


# ------------------------------------------------------------------------- kinds of solutions
def is_astrometric(solution_type):
    s = str(solution_type)
    return "Orbital" in s or s.startswith("Astro")


def is_spectroscopic(solution_type, table=""):
    s = str(solution_type)
    return "SB" in s or s == "RVS" or table == "rvs_two_body_orbit"


def alias_periods():
    """Periods (d) where Gaia's scanning law makes spurious orbits likely."""
    yr = 365.25
    out = [PRECESSION_D, PRECESSION_D / 2] + [yr / k for k in (1, 2, 3, 4)]
    for k in (1, 2):
        for sgn in (1, -1):
            f = 1 / PRECESSION_D + sgn * k / yr
            if f > 0:
                out.append(1 / f)
    return np.array(sorted(out))


def near_alias(P, tol=0.03):
    a = alias_periods()
    return bool(np.isfinite(P) and np.any(np.abs(P / a - 1) < tol))


# --------------------------------------------------------------------------------- time
def btjd_of_julian_year(year):
    return 2451545.0 + (float(year) - 2000.0) * 365.25 - 2457000.0


def ltte_shape(t, P, tp, e, w_rad):
    """Dimensionless light-time curve of the EB in its outer orbit:
    (1 - e^2) / (1 + e cos nu) sin(nu + w) + e sin w   (times a_12 sin i / c gives seconds).
    t, tp (time of periastron) in the same days; w is the argument of periastron of the EB's orbit."""
    t = np.asarray(t, float)
    e = 0.0 if not np.isfinite(e) else float(e)
    M = np.mod(2 * np.pi * (t - tp) / P + np.pi, 2 * np.pi) - np.pi
    nu = _true_anomaly(M, e) if e > 0 else M
    return (1 - e ** 2) / (1 + e * np.cos(nu)) * np.sin(nu + w_rad) + e * np.sin(w_rad)


def predicted_ltte_amplitudes(row):
    """Both light-time amplitudes Gaia's outer orbit implies, in s (NaN where not available):
    'ast' = a0 / parallax * sin i (photocentre; the EB moves at least this much if it gives most of
    the light) and 'rv' = K P sqrt(1-e^2) / (2 pi c) (exact for the star whose lines are measured)."""
    st = str(row.get("solution_type", ""))
    e = row.get("eccentricity", np.nan)
    e = 0.0 if not np.isfinite(e) else e
    out = dict(ast=np.nan, rv=np.nan)
    a0, plx, inc = row.get("a0", np.nan), row.get("parallax", np.nan), row.get("inclination", np.nan)
    if is_astrometric(st) and np.isfinite(a0) and np.isfinite(plx) and plx > 0 and np.isfinite(inc):
        out["ast"] = a0 / plx * abs(np.sin(np.radians(inc))) * C_AU_S
    K, P = abs(row.get("k1", np.nan)), row.get("gaia_period", np.nan)
    if np.isfinite(K) and K > 0 and np.isfinite(P):
        a_sini_au = K * P * 86400 * np.sqrt(1 - e ** 2) / (2 * np.pi) / AU_KM
        out["rv"] = a_sini_au * C_AU_S
    return out


def predicted_ltte_amplitude(row):
    """(amplitude in s, kind): the spectroscopic one where Gaia measured K ('spectroscopic', exact
    for the star whose lines are measured), else the astrometric one ('astrometric_lower_limit')."""
    p = predicted_ltte_amplitudes(row)
    if np.isfinite(p["rv"]):
        return float(p["rv"]), "spectroscopic"
    if np.isfinite(p["ast"]):
        return float(p["ast"]), "astrometric_lower_limit"
    return np.nan, "none"


def max_ltte_amplitude(P_out, M_eb, m3_factor=2.0, mass_margin=1.5):
    """Largest light-time amplitude (s) any third body can give at this outer period: the EB's
    orbit a12 = a_rel M3 / M_tot with M3 up to m3_factor x M_eb (and >= 3 Msun) and M_eb itself
    allowed to be mass_margin x larger than estimated. Fitted amplitudes far above it are not
    light time (a degenerate fit, apsidal motion, a wrong ephemeris)."""
    if not (np.isfinite(P_out) and P_out > 0):
        return np.nan
    M = (M_eb if np.isfinite(M_eb) and M_eb > 0 else 2.0) * mass_margin
    M3 = max(m3_factor * M, 3.0)
    a_rel = ((M + M3) * (P_out / 365.25) ** 2) ** (1 / 3)
    return float(a_rel * M3 / (M + M3) * C_AU_S)


def dynamical_etv_amplitude(P_in, P_out, e_out, M_eb, M3):
    """Rough amplitude (s) of the dynamical (third-body perturbation) eclipse-timing variations,
    (1 / 2 pi) M3 / M_tot P_in^2 / P_out (1 - e_out^2)^-3/2 (Borkovits et al. 2016). When it is not
    small against the light-time amplitude, the timings are not a clean light-time test."""
    if not all(np.isfinite([P_in, P_out])) or P_out <= 0:
        return np.nan
    M_eb = M_eb if np.isfinite(M_eb) and M_eb > 0 else 2.0
    M3 = M3 if np.isfinite(M3) and M3 > 0 else 0.5 * M_eb
    e = min(max(e_out if np.isfinite(e_out) else 0.0, 0.0), 0.95)
    return float(M3 / (M_eb + M3) * P_in ** 2 / P_out * (1 - e ** 2) ** -1.5 / (2 * np.pi) * 86400.0)


def fit_ltte(E, T, T_err, P_out, tp, e, w_rad, n_phase=200):
    """Fit eclipse times T (BTJD) at cycle numbers E with T0 + P E + A * shape(T), A in seconds.

    Errors are scaled by sqrt(chi2_red) of the best model (linear + light time at the best phase)
    when it exceeds 1 (TESS timings carry extra scatter); scaling by the plain linear fit would count
    the signal itself as noise. Returns dict: amp_s, amp_err_s, dchi2 (linear minus with-LTTE, at
    Gaia's phase), best_shift (outer-phase offset, in orbits, that fits best when the phase is free),
    dchi2_best, n, span_d, coverage (span / P_out), err_scale; or None with < 5 timings."""
    E, T, s = (np.asarray(x, float) for x in (E, T, T_err))
    ok = np.isfinite(E) & np.isfinite(T) & np.isfinite(s) & (s > 0)
    E, T, s = E[ok], T[ok], s[ok]
    if len(T) < 5 or not (np.isfinite(P_out) and P_out > 0):
        return None
    w = 1 / s

    def lsq(cols):
        A = np.column_stack(cols) * w[:, None]
        b = T * w
        p, *_ = np.linalg.lstsq(A, b, rcond=None)
        r = A @ p - b
        try:
            cov = np.linalg.inv(A.T @ A)
        except np.linalg.LinAlgError:
            cov = np.full((A.shape[1],) * 2, np.nan)
        return p, cov, float(r @ r)

    one = np.ones_like(E)
    _, _, c_lin = lsq([one, E])

    def at(shift):
        g = ltte_shape(T, P_out, tp + shift * P_out, e, w_rad) / 86400.0      # seconds -> days
        p, cov, c = lsq([one, E, g])
        return p[2], np.sqrt(cov[2, 2]), c

    amp, amp_err, c0 = at(0.0)
    shifts = np.linspace(-0.5, 0.5, n_phase, endpoint=False)
    cs = np.array([at(d)[2] for d in shifts])
    k = int(np.argmin(cs))
    scale = max(1.0, min(c0, cs[k]) / max(len(T) - 3, 1))
    c_lin, c0, cs = c_lin / scale, c0 / scale, cs / scale
    amp_err = amp_err * np.sqrt(scale)
    span = float(T.max() - T.min())
    return dict(amp_s=float(amp), amp_err_s=float(amp_err), dchi2=float(c_lin - c0),
                best_shift=float(shifts[k]), dchi2_best=float(c_lin - cs[k]), n=int(len(T)), span_d=span,
                coverage=span / P_out, err_scale=float(np.sqrt(scale)))


# ------------------------------------------------------------------------------- dynamics
def tertiary_mass(a12_au, P_days, M_eb):
    """Third-body mass (Msun) from the EB's orbit about the triple's centre of mass (dark third
    star): a12^3 / P^2 = M3^3 / (M_eb + M3)^2 (AU, yr). NaN if inputs are missing."""
    if not all(np.isfinite([a12_au, P_days, M_eb])) or a12_au <= 0 or P_days <= 0 or M_eb <= 0:
        return np.nan
    f = a12_au ** 3 / (P_days / 365.25) ** 2
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        m = 0.5 * (lo + hi)
        if m ** 3 / (M_eb + m) ** 2 < f:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def stability_margin(P_in, P_out, e_out, M_eb, M3):
    """(a_out/a_in) / (Mardling & Aarseth 2001 critical ratio, coplanar). > 1: stable."""
    if not all(np.isfinite([P_in, P_out, M_eb])) or P_in <= 0 or P_out <= 0:
        return np.nan
    M3 = M3 if np.isfinite(M3) else 0.5 * M_eb
    e = e_out if np.isfinite(e_out) else 0.0
    e = min(max(e, 0.0), 0.99)
    q = M3 / M_eb
    ratio = ((M_eb + M3) / M_eb) ** (1 / 3) * (P_out / P_in) ** (2 / 3)
    crit = 2.8 * (1 + q) ** 0.4 * (1 + e) ** 0.4 * (1 - e) ** -1.2
    return float(ratio / crit)


def eb_mass_from_teff(teff):
    """Rough EB total mass from the system Teff: two main-sequence stars, M ~ (Teff/5772)^1.7 each,
    the secondary taken as 0.8 of the primary. Only for orders of magnitude (third-body masses)."""
    if not np.isfinite(teff) or teff <= 0:
        return np.nan
    m1 = (teff / 5772.0) ** 1.7
    return 1.8 * m1


MASS_C = 1.036149e-7                  # M sin^3 i = C (1-e^2)^1.5 (K1+K2)^2 K P  (Msun, km/s, d)
C_KMS = 299792.458


def rv_star(row, ltte, min_snr=3.0, min_ratio=0.3):
    """For an outer orbit with a Gaia K (SB1, AstroSpectroSB1, RVS): whose velocities are they?

    The fitted light-time amplitude A (signed, at Gaia's phase) against the spectroscopic
    prediction A_K: A > 0 -> the EB's ('eb'; then A / A_K should be ~1), A < 0 -> the third star's
    ('tertiary'; then q_out = |A| / A_K = M3 / M12). |A| / A_K below min_ratio fits neither ('neither':
    a third star with M3 < 0.3 M12 cannot outshine the EB, and the EB's own orbit would give A_K). For 'tertiary' the timings give the EB's own
    semi-amplitude K_eb, so both outer masses follow (M sin^3 i, and true masses where Gaia gives
    the inclination), and with a photocentre orbit (a0) the third star's share of the G-band light:
    beta = B + (a0 / a3)(1 - B), B = q / (1 + q). Returns a dict (all NaN / '' when not applicable)."""
    out = dict(rv_star="", rv_ratio=np.nan, q_out=np.nan, k_eb=np.nan, m12_sin3i=np.nan, m3_sin3i=np.nan,
               m12_dyn=np.nan, m3_dyn=np.nan, beta_g=np.nan)
    pred = predicted_ltte_amplitudes(row)
    A_K = pred["rv"]
    if ltte is None or not np.isfinite(A_K) or str(row.get("period_relation", "")) != "outer":
        return out
    A, s = ltte["amp_s"], ltte["amp_err_s"]
    if not (np.isfinite(A) and np.isfinite(s)) or abs(A) < min_snr * s:
        out["rv_star"] = "undetermined"
        return out
    out["rv_ratio"] = float(A / A_K)
    if abs(A) < min_ratio * A_K:
        out["rv_star"] = "neither"
        return out
    if A > 0:
        out["rv_star"] = "eb"
        return out
    out["rv_star"] = "tertiary"
    e = row.get("eccentricity", np.nan)
    e = 0.0 if not np.isfinite(e) else min(max(e, 0.0), 0.99)
    P, K3 = row.get("gaia_period", np.nan), abs(row.get("k1", np.nan))
    q = abs(A) / A_K
    k_eb = q * K3
    f = MASS_C * (1 - e ** 2) ** 1.5 * (K3 + k_eb) ** 2 * P
    out.update(q_out=float(q), k_eb=float(k_eb), m12_sin3i=float(f * K3), m3_sin3i=float(f * k_eb))
    inc = row.get("inclination", np.nan)
    if np.isfinite(inc) and abs(np.sin(np.radians(inc))) > 0.2:
        s3 = abs(np.sin(np.radians(inc))) ** 3
        out.update(m12_dyn=out["m12_sin3i"] / s3, m3_dyn=out["m3_sin3i"] / s3)
    if np.isfinite(pred["ast"]):
        B = q / (1 + q)
        out["beta_g"] = float(B + pred["ast"] / A_K * (1 - B))
    return out


# ------------------------------------------------------------------------------- verdicts
OUTER_CLASSES = ("outer_confirmed", "outer_candidate", "outer_suspect", "outer_unstable", "outer_contradicted")
CLASSES = ("inner",) + OUTER_CLASSES + ("other_star", "unrelated")


def classify(row, ltte=None, min_significance=5.0, dchi2_confirm=25.0, min_ratio=0.3):
    """One of CLASSES, and a short reason.

    With a light-time fit: a timing amplitude beyond `ltte_max_s` (no third body can give it) makes
    the orbit suspect; confirmed needs a significant amplitude (dchi2 > dchi2_confirm) at Gaia's
    phase of at least min_ratio x the prediction (not 1: the third star's RVs, or a photocentre
    pulled by its light, legitimately give less); contradicted needs |A| + 2 sigma below that."""
    if str(row.get("host", "")) == "wrong_star":
        return "other_star", "triage: Gaia does not see the eclipsing star"
    rel = str(row.get("period_relation", ""))
    if rel == "match":
        return "inner", f"P = {row.get('period_alias', 1):g} x P_TESS"
    if rel != "outer":
        return "unrelated", "period neither a TESS multiple nor > 5 x"
    P = row.get("gaia_period", np.nan)
    marg = row.get("stability_margin", np.nan)
    if np.isfinite(marg) and marg < 1:
        return "outer_unstable", f"inside the stability limit (margin {marg:.2f})"
    why = []
    if near_alias(P):
        why.append("near a scanning-law alias")
    if np.isfinite(P) and P > 0.9 * DR4_BASELINE_D:
        why.append("period near or beyond the DR4 baseline")
    sig = row.get("significance", np.nan)
    if is_astrometric(row.get("solution_type", "")) and np.isfinite(sig) and sig < min_significance:
        why.append(f"significance {sig:.1f} < {min_significance:g}")
    if ltte is not None:
        pred = row.get("ltte_pred_s", np.nan)
        a, ae = abs(ltte["amp_s"]), ltte["amp_err_s"]
        amax = row.get("ltte_max_s", np.nan)
        if np.isfinite(amax) and a - 3 * ae > amax:
            why.append(f"timing amplitude {a:.0f} s is more than any third body can give at this period "
                       f"(≤ {amax:.0f} s): not light time")
            return "outer_suspect", "; ".join(why)
        phase_ok = abs(ltte["best_shift"]) < 0.1 or ltte["dchi2"] > ltte["dchi2_best"] - 4
        if ltte["dchi2"] > dchi2_confirm and phase_ok and (not np.isfinite(pred) or a > min_ratio * pred):
            return "outer_confirmed", f"TESS timings show the light-time effect (Δχ² {ltte['dchi2']:.0f}, " \
                                      f"{ltte['amp_s']:+.0f} ± {ae:.0f} s vs {pred:.0f} s predicted)"
        if np.isfinite(pred) and pred > 5 * ae and ltte["coverage"] > 0.5 and a + 2 * ae < min_ratio * pred:
            return "outer_contradicted", f"TESS timings exclude the predicted {pred:.0f} s light-time effect " \
                                         f"(fit {a:.0f} ± {ae:.0f} s)"
    if why:
        return "outer_suspect", "; ".join(why)
    return "outer_candidate", "stable, not an alias; light-time effect not (yet) decisive"


# ------------------------------------------------------------------------------- statistics
def _ks_p(d, n_eff):
    lam = (np.sqrt(n_eff) + 0.12 + 0.11 / np.sqrt(n_eff)) * d
    k = np.arange(1, 101)
    return float(np.clip(2 * np.sum((-1) ** (k - 1) * np.exp(-2 * k ** 2 * lam ** 2)), 0, 1))


def ks_uniform(x):
    """Kolmogorov-Smirnov test of x (in [0, 1]) against a uniform distribution: (D, p)."""
    x = np.sort(np.asarray(x, float)[np.isfinite(x)])
    n = len(x)
    if n == 0:
        return np.nan, np.nan
    i = np.arange(1, n + 1)
    d = max(np.max(i / n - x), np.max(x - (i - 1) / n))
    return float(d), _ks_p(d, n)


def ks_two_sample(a, b):
    a = np.sort(np.asarray(a, float)[np.isfinite(a)]); b = np.sort(np.asarray(b, float)[np.isfinite(b)])
    if not len(a) or not len(b):
        return np.nan, np.nan
    grid = np.concatenate([a, b])
    d = float(np.max(np.abs(np.searchsorted(a, grid, side="right") / len(a)
                            - np.searchsorted(b, grid, side="right") / len(b))))
    return d, _ks_p(d, len(a) * len(b) / (len(a) + len(b)))


ALIGN_PREFER = ("Orbital", "AstroSpectroSB1", "OrbitalAlternative", "OrbitalPoorlyConstrained", "OrbitalTargetedSearch")


def one_orbit_per_eb(eb_ids, classes, solution_types, inclinations,
                     use_classes=("outer_confirmed", "outer_candidate")):
    """Row indices for the alignment test: one astrometric outer orbit per EB (several Gaia
    solutions of one source are one measurement, not several), confirmed before candidate, then in
    ALIGN_PREFER order. RVS rows carry an inclination too but are left out (not an astrometric orbit)."""
    eb_ids, classes, st = (np.asarray(x).astype(str) for x in (eb_ids, classes, solution_types))
    inc = np.asarray(inclinations, float)
    best = {}
    for i in range(len(eb_ids)):
        if classes[i] not in use_classes or st[i] not in ALIGN_PREFER or not np.isfinite(inc[i]):
            continue
        key = (use_classes.index(classes[i]), ALIGN_PREFER.index(st[i]))
        if eb_ids[i] not in best or key < best[eb_ids[i]][0]:
            best[eb_ids[i]] = (key, i)
    return np.array(sorted(i for _, i in best.values()), int)


def _thiele_innes_abs_cos(A, B, F, G):
    u = (A * A + B * B + F * F + G * G) / 2
    v = A * G - B * F
    return np.abs(v / (u + np.sqrt(np.maximum(u * u - v * v, 0))))


def ti_noise_null(significance, n_per=2000, seed=0):
    """|cos i| that isotropic orbits would show after Gaia's fit, for orbits detected at these
    significances (a0 / sigma_a0): the Thiele-Innes constants of a random orientation plus Gaussian
    noise of a0 / significance on each. Noise favours edge-on solutions (pure noise: median 0.27,
    39% below 0.2), so this, not a uniform distribution, is the null for low-significance orbits."""
    rng = np.random.default_rng(seed)
    out = []
    for sig in np.atleast_1d(np.asarray(significance, float)):
        sig = sig if np.isfinite(sig) and sig > 1 else 5.0
        ci = rng.uniform(-1, 1, n_per); w = rng.uniform(0, 2 * np.pi, n_per); O = rng.uniform(0, 2 * np.pi, n_per)
        A = np.cos(w) * np.cos(O) - np.sin(w) * np.sin(O) * ci
        B = np.cos(w) * np.sin(O) + np.sin(w) * np.cos(O) * ci
        F = -np.sin(w) * np.cos(O) - np.cos(w) * np.sin(O) * ci
        G = -np.sin(w) * np.sin(O) + np.cos(w) * np.cos(O) * ci
        out.append(_thiele_innes_abs_cos(*(x + rng.normal(0, 1 / sig, n_per) for x in (A, B, F, G))))
    return np.concatenate(out) if out else np.array([])


def alignment_stats(inc_deg, control_inc_deg=None, significance=None):
    """|cos i_out| of outer astrometric orbits (pass one per EB, see one_orbit_per_eb): KS against
    uniform (isotropic), against isotropic orbits seen through Thiele-Innes noise at each orbit's
    significance (if given), and against a control sample (Gaia's own detection bias). Also the
    fraction with |cos i| < 0.2 (i within ~12 deg of edge-on, as the inner orbits are). A dict."""
    x = np.abs(np.cos(np.radians(np.asarray(inc_deg, float))))
    keep = np.isfinite(x)
    x = x[keep]
    d, p = ks_uniform(x)
    out = dict(n=int(len(x)), median_abs_cos=float(np.median(x)) if len(x) else np.nan,
               frac_edge_on=float(np.mean(x < 0.2)) if len(x) else np.nan, ks_uniform_d=d, ks_uniform_p=p)
    if significance is not None and len(x):
        nul = ti_noise_null(np.asarray(significance, float)[keep])
        d3, p3 = ks_two_sample(x, nul)
        out.update(noise_null_median_abs_cos=float(np.median(nul)), noise_null_frac_edge_on=float(np.mean(nul < 0.2)),
                   ks_noise_d=d3, ks_noise_p=p3)
    if control_inc_deg is not None:
        c = np.abs(np.cos(np.radians(np.asarray(control_inc_deg, float))))
        c = c[np.isfinite(c)]
        d2, p2 = ks_two_sample(x, c)
        out.update(n_control=int(len(c)), control_median_abs_cos=float(np.median(c)) if len(c) else np.nan,
                   control_frac_edge_on=float(np.mean(c < 0.2)) if len(c) else np.nan,
                   ks_control_d=d2, ks_control_p=p2)
    return out


def aligned_fraction(abs_cos, inner_inc=(80.0, 90.0), sigmas=np.arange(2.0, 62.0, 2.0),
                     fracs=np.linspace(0, 1, 51), null=None, seed=1):
    """Fit |cos i_out| with a fraction f of nearly coplanar triples (mutual inclination |N(0, sigma)|,
    random node, inner inclination uniform in inner_inc) and 1 - f drawn from `null` (default
    isotropic; pass a control or ti_noise_null sample to include Gaia's selection). Binned maximum
    likelihood on a grid. Returns dict(f, sigma_deg, f_lo, f_hi, sigma_lo, sigma_hi) with ranges at
    Δ ln L = 0.5, or NaNs with fewer than 10 values."""
    x = np.asarray(abs_cos, float); x = x[np.isfinite(x)]
    nan = dict(f=np.nan, sigma_deg=np.nan, f_lo=np.nan, f_hi=np.nan, sigma_lo=np.nan, sigma_hi=np.nan)
    if len(x) < 10:
        return nan
    rng = np.random.default_rng(seed)
    bins = np.linspace(0, 1, 21)
    k = np.clip(np.digitize(x, bins) - 1, 0, len(bins) - 2)
    if null is None:
        h0 = np.ones(len(bins) - 1)
    else:
        h0, _ = np.histogram(np.asarray(null, float), bins, density=True)
    h0 = h0 + 1e-6
    n = 200000
    ii = np.radians(rng.uniform(*inner_inc, n)); phi = rng.uniform(0, 2 * np.pi, n); z = np.abs(rng.normal(0, 1, n))
    grid = []
    for sg in sigmas:
        im = z * np.radians(sg)
        h, _ = np.histogram(np.abs(np.cos(ii) * np.cos(im) + np.sin(ii) * np.sin(im) * np.cos(phi)), bins, density=True)
        h = h + 1e-6
        for f in fracs:
            grid.append((sg, f, float(np.sum(np.log(f * h[k] + (1 - f) * h0[k])))))
    g = np.array(grid)
    b = g[np.argmax(g[:, 2])]
    ok = g[:, 2] > b[2] - 0.5
    return dict(f=float(b[1]), sigma_deg=float(b[0]), f_lo=float(g[ok, 1].min()), f_hi=float(g[ok, 1].max()),
                sigma_lo=float(g[ok, 0].min()), sigma_hi=float(g[ok, 0].max()))


def min_mutual_inclination(inc_out_deg, inc_in_deg=90.0):
    """Lower limit on the mutual inclination (deg) when the inner orbit's node is unknown."""
    i = np.asarray(inc_out_deg, float)
    return np.abs(np.minimum(i, 180 - i) - np.minimum(inc_in_deg, 180 - inc_in_deg))
