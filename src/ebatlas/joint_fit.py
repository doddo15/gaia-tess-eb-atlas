"""One outer orbit fitted to TESS eclipse times, Gaia epoch astrometry and Gaia epoch RVs at once (step 20).

Steps 13 and 16 test a third body one data set at a time, each against Gaia's published elements held
fixed. Here the three data sets share one orbit, and the search does not need a Gaia orbit at all.

The physics that ties them together (the EB = the eclipsing pair, mass M12; the third body, M3;
M = M12 + M3; a = the relative outer orbit, a_out^3 = G M P^2 / 4 pi^2):

  EB about the system's centre of mass      r12 = -(M3 / M) r,  semi-major axis a12 = a_out M3 / M
  its distance along the line of sight      z12 = a12 (C X + H Y)          (au; X, Y: Kepler, unit orbit)
  light-travel time (TESS eclipse times)    dt  = z12 / c                  (C_AU_S s per au)
  its radial velocity                       v12 = dz12/dt;   the third star's v3 = -(M12 / M3) v12
  light centre on the sky (Gaia)            s a12 (B X + G Y, A X + F Y),  s = 1 - beta M / M3,
                                            beta = the third body's share of the G light, times the parallax

with the Thiele-Innes constants of the EB's orbit A, B, F, G (sky) and C = sin w sin i, H = cos w sin i
(line of sight), all from (w, Omega, i): the same convention as ebatlas.tertiary_vetting.campbell and
Gaia (Halbwachs et al. 2023). So one set (P, e, w, T_peri, i, Omega, M3, beta; M12 from a prior)
predicts every data set; the parallax, the five astrometric parameters, the eclipsing pair's own
light-centre wobble at P1, the linear ephemeris and the systemic velocity are linear and are
marginalised exactly. Each data set has an unknown error scale (TESS timings carry spot noise; the
Gaia errors may need rescaling), marginalised analytically with a Jeffreys prior, which turns its
chi^2 into -(N - k)/2 ln chi^2 (k: its linear parameters).

Parametrisation and the two ambiguities. The sampler works with the light centre's orbit: its node
Omega, the common w and i, and u = |s|, the size of the light centre's orbit over the EB's. The data
depend on these alone, whichever way the light centre goes:
  - beta < M3 / M (s = u > 0): the light centre follows the EB, whose node is Omega;
  - beta > M3 / M (s = -u < 0): it follows the third star; the EB's node is Omega + pi.
No data here tell these apart, so they are not sampled: for each u the prior counts the branches
whose beta = (1 -+ u) M3 / M is allowed (beta uniform), and each posterior sample is assigned a branch
afterwards with that weight (`branch_B_frac`: the share that follows the third star). The mutual
inclination is folded to [0, 90] deg, which the branch does not change.
  - (w + pi, Omega + pi) leaves the sky orbit unchanged and reverses the line of sight: eclipse times or
    RVs decide; with astrometry alone both are equally good. The sampler jumps across ('flip' move).

Stage 1, the joint periodogram (`periodogram`): at each trial (P, e, T_peri) every data set gets its own
free linear amplitudes (sky: four Thiele-Innes constants; eclipse times and RVs: two line-of-sight
constants each), so the Delta chi^2 of the data sets add. Circular orbits over the whole frequency
grid (the phase is then linear); the best peaks refined over e and T_peri. Errors are scaled per data
set (chi^2_nu of the better of the null and the best peak, never below 1). False-alarm probability:
chi^2 with 2 + 4 + 2 degrees of freedom at one frequency, times the number of independent frequencies;
`null_fap` gives an empirical one (residuals permuted, eclipse-time residuals kept in their sectors).

Stage 2, the full fit (`JointModel`, `fit`): the physical model above, a multi-start Nelder-Mead
optimisation from the periodogram (or Gaia's) solution, then an affine-invariant ensemble sampler
(Goodman & Weare 2010, as emcee) with the flip moves. Priors: log P uniform in a window around the
start, e uniform below 0.95 (sqrt e cos w, sqrt e sin w uniform in the unit disk), isotropic i,
uniform Omega and mean longitude, log M3 uniform (0.003-20 Msun), beta uniform in [0, beta_max] (beta_max 1, or 0:
`light='dark'`, or a main-sequence third star's share + 0.05: `light='ms'`), M12 log-normal around the
EB mass, and dynamical stability (Mardling & Aarseth 2001; ebatlas.triples.stability_margin).

Not modelled: the third body's dynamical pull on the eclipse times (choose systems where step 13's
dyn_etv_s is small against the light-time amplitude, or read the result with care); apsidal motion;
the Rossiter-McLaughlin effect (RVs and astrometric transits inside the TESS eclipses are left out).
Numpy only.
"""
from __future__ import annotations

import math

import numpy as np

C_AU_S = 499.004784                  # light-travel time for 1 au, s
AU_KM = 1.495978707e8
KMS_PER_AU_D = AU_KM / 86400.0       # km/s per au/day
GM_SUN = 2.9591220828559e-4          # G Msun in au^3 / day^2
DAY_S = 86400.0
DOF = dict(timing=2, astrometry=4, rv=2)
KINDS = ("timing", "astrometry", "rv")
LABELS = dict(timing="TESS eclipse times", astrometry="Gaia epoch astrometry", rv="Gaia epoch RVs")
TESS_SYSTEMATICS_D = (13.7, 27.4)    # TESS orbit and sector: timing systematics
E_MAX = 0.95
LOG10_M3 = (-2.5, 1.3)
MIN_POINTS = dict(timing=20, astrometry=20, rv=8)


# ------------------------------------------------------------------ orbits

def a_out_au(P_days, M_tot):
    """Relative semi-major axis (au) of an orbit of period P (d) and total mass M (Msun)."""
    return (GM_SUN * M_tot * np.asarray(P_days, float) ** 2 / (4 * np.pi ** 2)) ** (1 / 3)


def kepler_E(M, e, n_iter=50):
    """Eccentric anomaly for mean anomaly M (any shape) and eccentricity e (scalar or broadcastable)."""
    M = np.asarray(M, float)
    e = np.asarray(e, float)
    if not np.any(e):
        return M + 0 * e
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(n_iter):
        f = E - e * np.sin(E) - M
        d = f / (1 - e * np.cos(E))
        E = E - d
        if np.max(np.abs(d)) < 1e-12:
            break
    return E


def orbit_shapes(t, P, tp, e, derivative=False):
    """X = cos E - e, Y = sqrt(1 - e^2) sin E at times t (and their time derivatives, per day)."""
    M = 2 * np.pi * (np.asarray(t, float) - tp) / P
    E = kepler_E(M, e)
    cE, sE = np.cos(E), np.sin(E)
    r1 = np.sqrt(1 - e * e)
    X, Y = cE - e, r1 * sE
    if not derivative:
        return X, Y
    Ed = (2 * np.pi / P) / (1 - e * cE)
    return X, Y, -sE * Ed, r1 * cE * Ed


def thiele_innes_unit(w, O, i):
    """A, B, F, G (sky: dra* = B X + G Y, ddec = A X + F Y) and C, H (line of sight: z = C X + H Y)
    of a unit orbit with argument of periastron w, node Omega and inclination i (radians)."""
    cw, sw, cO, sO, ci, si = np.cos(w), np.sin(w), np.cos(O), np.sin(O), np.cos(i), np.sin(i)
    return (cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci,
            sw * si, cw * si)


def ltte_semi_amplitude_s(a12_au, inc_rad, e, w):
    """Light-travel-time semi-amplitude (s): a12 sin i / c sqrt(1 - e^2 cos^2 w) (Irwin 1952)."""
    return a12_au * np.abs(np.sin(inc_rad)) * C_AU_S * np.sqrt(1 - (e * np.cos(w)) ** 2)


M_LUM_RAMP = (1.2, 1.6)       # Msun: under light='ms' a companion must shine above 1.6 Msun (no white dwarf is that
                               # heavy), may be dark below 1.2; in between the floor on beta rises linearly, so the
                               # prior has no step (a step at 1.4 piled 29 posteriors against it, Dec 15, 2026)
LUM_FACTOR = 3.0               # the main-sequence luminosity is trusted to this factor either way


def ms_light_fraction(m12, m3, alpha=3.5, lum_scale=1.0):
    """Share of the light from a main-sequence third star of mass m3 beside a twin pair of total mass
    m12, with L ~ M^alpha (times lum_scale)."""
    l3, l12 = lum_scale * m3 ** alpha, 2 * (0.5 * m12) ** alpha
    return l3 / (l3 + l12)


# ------------------------------------------------------------------ data

class Block:
    """One data set of one EB, with its fixed linear base model (whitened by the errors).

    kind 'timing': y = eclipse O-C (days) against t0 + P1 E; base 1, E, secondary offset (+ E^2).
    kind 'astrometry': y = along-scan position (mas); base the five astrometric parameters (the
        parallax column, index 2, carries the orbit in the full fit) and the EB's own wobble at P1.
    kind 'rv': y = RV (km/s); base gamma and the inner orbit at P1 (sin, cos of the TESS phase).
    t: BTJD at which the outer orbit is evaluated."""

    def __init__(self, kind, t, y, err, base, psi=None, f_al=None, extra=None):
        self.kind = kind
        self.t = np.asarray(t, float)
        self.y = np.asarray(y, float)
        self.err = np.asarray(err, float)
        self.base = np.asarray(base, float)
        self.psi = None if psi is None else np.asarray(psi, float)
        self.f_al = None if f_al is None else np.asarray(f_al, float)
        self.extra = extra or {}
        self.n, self.k = self.base.shape
        self.yw = self.y / self.err
        Bw = self.base / self.err[:, None]
        self.Q, _ = np.linalg.qr(Bw)
        r = self.yw - self.Q @ (self.Q.T @ self.yw)
        self.chi2_base = float(r @ r)
        self.resid_w = r                                  # whitened residual of the base fit
        sign, ld = np.linalg.slogdet(Bw.T @ Bw)
        self.logdet_base = float(ld)

    def chi2_fixed(self, y):
        """chi^2 of y (unwhitened) after the base fit."""
        yw = y / self.err
        return float(yw @ yw - np.sum((self.Q.T @ yw) ** 2))

    def signal_columns(self, X, Y, Xd=None, Yd=None):
        """The free-amplitude signal of the periodogram, unwhitened: (..., n, m)."""
        if self.kind == "timing":
            return np.stack([X, Y], axis=-1)
        if self.kind == "astrometry":
            s, c = np.sin(self.psi), np.cos(self.psi)
            return np.stack([s * X, s * Y, c * X, c * Y], axis=-1)
        return np.stack([Xd, Yd], axis=-1)



def luminous_floor(m12, m3):
    """Least light share of the third body under light='ms': 0 below M_LUM_RAMP[0], the share of a star
    LUM_FACTOR times fainter than the main sequence above M_LUM_RAMP[1], linear in M3 in between."""
    lo, hi = M_LUM_RAMP
    w = min(1.0, max(0.0, (m3 - lo) / (hi - lo)))
    return w * ms_light_fraction(m12, m3, lum_scale=1.0 / LUM_FACTOR) if w > 0 else 0.0

def timing_block(E, T, err, kind, P1, t0, quadratic=False, clip=5.0, sector=None):
    """Block of per-eclipse times (BTJD; err in days). Outliers beyond clip x the robust scatter of the
    base fit are dropped (a light-time curve of amplitude A gives residuals within ~A, never clipped)."""
    E, T, err = (np.asarray(x, float) for x in (E, T, err))
    kind = np.asarray(kind).astype(str)
    sector = np.zeros(len(E), int) if sector is None or len(sector) != len(E) else np.asarray(sector)
    ok = np.isfinite(E) & np.isfinite(T) & np.isfinite(err) & (err > 0)
    E, T, err, kind, sector = E[ok], T[ok], err[ok], kind[ok], sector[ok]
    if len(E) < MIN_POINTS["timing"]:
        return None
    oc = T - (t0 + P1 * E)
    sec = kind == "secondary"
    Ec = (E - np.median(E)) / max(np.ptp(E), 1.0)
    cols = [np.ones(len(E)), Ec]
    if sec.any() and (~sec).any():
        cols.append(sec.astype(float))
    if quadratic:
        cols.append(Ec * Ec)
    base = np.column_stack(cols)
    keep = np.ones(len(E), bool)
    for _ in range(5):
        Bw = base[keep] / err[keep, None]
        p, *_ = np.linalg.lstsq(Bw, oc[keep] / err[keep], rcond=None)
        r = (oc - base @ p) / err
        mad = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep])))
        new = np.abs(r - np.median(r[keep])) < clip * max(mad, 1.0)
        if (new == keep).all():
            break
        keep = new
    if keep.sum() < MIN_POINTS["timing"]:
        return None
    return Block("timing", T[keep], oc[keep], err[keep], base[keep],
                 extra=dict(E=E[keep], kind=kind[keep], sector=sector[keep], n_clipped=int((~keep).sum()), P1=P1,
                            t0=t0, quadratic=bool(quadratic)))


def inner_wobble_columns(btjd, psi, P1, t0, free_phase=False):
    """The EB's own light-centre wobble at P1: edge-on, phase 0 at primary eclipse (two columns,
    alpha sin Omega1 and alpha cos Omega1), or a general circular orbit (four) for ellipsoidal pairs."""
    ph = 2 * np.pi * (np.asarray(btjd, float) - t0) / P1
    s, c = np.sin(psi), np.cos(psi)
    cols = [np.sin(ph) * s, np.sin(ph) * c]
    if free_phase:
        cols += [np.cos(ph) * s, np.cos(ph) * c]
    return np.column_stack(cols)


def astrometry_block(obs, P1=np.nan, t0=np.nan, free_phase=False, clip=5.0):
    """Block of along-scan positions (dict or Table with btjd, t_years, psi, f_al, w, w_err; per transit,
    ebatlas.dr4_astrometry.transit_observations). Gross outliers (clip x the robust scatter of the
    base fit) are dropped."""
    from .tertiary_vetting import btjd_of_obs
    t_years = np.asarray(obs["t_years"], float)
    btjd = btjd_of_obs(obs)
    psi, f_al = np.asarray(obs["psi"], float), np.asarray(obs["f_al"], float)
    w, err = np.asarray(obs["w"], float), np.asarray(obs["w_err"], float)
    ok = np.isfinite(btjd) & np.isfinite(psi) & np.isfinite(f_al) & np.isfinite(w) & np.isfinite(err) & (err > 0)
    t_years, btjd, psi, f_al, w, err = (x[ok] for x in (t_years, btjd, psi, f_al, w, err))
    if len(w) < MIN_POINTS["astrometry"]:
        return None
    s, c = np.sin(psi), np.cos(psi)
    cols = [s, c, f_al, s * t_years, c * t_years]
    wobble = np.isfinite(P1) and np.isfinite(t0)
    if wobble:
        base = np.column_stack([np.column_stack(cols), inner_wobble_columns(btjd, psi, P1, t0, free_phase)])
    else:
        base = np.column_stack(cols)
    keep = np.ones(len(w), bool)
    for _ in range(5):
        Bw = base[keep] / err[keep, None]
        p, *_ = np.linalg.lstsq(Bw, w[keep] / err[keep], rcond=None)
        r = (w - base @ p) / err
        mad = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep])))
        new = np.abs(r - np.median(r[keep])) < clip * max(mad, 1.0)
        if (new == keep).all():
            break
        keep = new
    if keep.sum() < MIN_POINTS["astrometry"]:
        return None
    return Block("astrometry", btjd[keep], w[keep], err[keep], base[keep], psi=psi[keep], f_al=f_al[keep],
                 extra=dict(t_years=t_years[keep], n_clipped=int((~keep).sum()), wobble=wobble,
                            free_phase=bool(free_phase), P1=P1, t0=t0))


def rv_block(t, rv, err, P1, t0):
    """Block of epoch RVs (BTJD, km/s): gamma and the inner orbit (circular, TESS phase) in the base."""
    t, rv, err = (np.asarray(x, float) for x in (t, rv, err))
    ok = np.isfinite(t) & np.isfinite(rv) & np.isfinite(err) & (err > 0)
    t, rv, err = t[ok], rv[ok], err[ok]
    if len(t) < MIN_POINTS["rv"]:
        return None
    ph = 2 * np.pi * (t - t0) / P1
    base = np.column_stack([np.ones(len(t)), np.sin(ph), np.cos(ph)])
    return Block("rv", t, rv, err, base, extra=dict(P1=P1, t0=t0))


def make_blocks(timing=None, obs=None, rv=None, P1=np.nan, t0=np.nan, quadratic=False, free_phase=False,
                use=KINDS):
    """{kind: Block} from per-eclipse timings (dict E, T, err, kind), along-scan data and RVs (dict t, rv,
    err); data sets with too few points are left out."""
    out = {}
    if timing is not None and "timing" in use and len(timing.get("T", [])):
        b = timing_block(timing["E"], timing["T"], timing["err"], timing["kind"], P1, t0, quadratic=quadratic,
                         sector=timing.get("sector"))
        if b is not None:
            out["timing"] = b
    if obs is not None and "astrometry" in use and len(obs["w"]):
        b = astrometry_block(obs, P1, t0, free_phase=free_phase)
        if b is not None:
            out["astrometry"] = b
    if rv is not None and "rv" in use and len(rv.get("t", [])):
        b = rv_block(rv["t"], rv["rv"], rv["err"], P1, t0)
        if b is not None:
            out["rv"] = b
    return out


def time_span(blocks):
    t = np.concatenate([b.t for b in blocks.values()])
    return float(t.min()), float(t.max())


# ------------------------------------------------------------------ periodogram

def _block_dchi2(block, X, Y, Xd=None, Yd=None, ridge=1e-9):
    """Delta chi^2 (whitened, unscaled) of the free-amplitude signal over the base, for a stack of
    trial orbits: X, Y (and Xd, Yd) of shape (n_trials, n). Returns (n_trials,) and the amplitudes."""
    S = block.signal_columns(X, Y, Xd, Yd) / block.err[None, :, None]          # (c, n, m)
    b = np.einsum("cnm,n->cm", S, block.resid_w)
    QS = np.einsum("nk,cnm->ckm", block.Q, S)
    G = np.einsum("cnm,cnl->cml", S, S) - np.einsum("ckm,ckl->cml", QS, QS)
    m = G.shape[-1]
    G = G + ridge * np.trace(G, axis1=1, axis2=2)[:, None, None] / m * np.eye(m)[None]
    amp = np.linalg.solve(G, b[..., None])[..., 0]
    return np.einsum("cm,cm->c", b, amp), amp


def _shapes_circular(t, freqs):
    ph = 2 * np.pi * freqs[:, None] * t[None, :]
    X, Y = np.cos(ph), np.sin(ph)
    w = 2 * np.pi * freqs[:, None]
    return X, Y, -w * Y, w * X


def _shapes_nodes(t, P, tp, e):
    """Shapes for arrays of nodes P, tp, e (n_nodes,) at times t: arrays (n_nodes, n)."""
    M = 2 * np.pi * (t[None, :] - tp[:, None]) / P[:, None]
    E = kepler_E(M, e[:, None])
    cE, sE = np.cos(E), np.sin(E)
    r1 = np.sqrt(1 - e * e)[:, None]
    Ed = (2 * np.pi / P[:, None]) / (1 - e[:, None] * cE)
    return cE - e[:, None], r1 * sE, -sE * Ed, r1 * cE * Ed


def chi2_sf_even(x, dof):
    """log10 of the chi^2 survival function for even dof (closed form, stable for large x)."""
    k = dof // 2
    h = x / 2.0
    terms = [j * math.log(h) - math.lgamma(j + 1) if h > 0 else (0.0 if j == 0 else -np.inf) for j in range(k)]
    mx = max(terms)
    return (-h + mx + math.log(sum(math.exp(v - mx) for v in terms))) / math.log(10)


def log10_fap(dchi2, dof, n_eff):
    """log10 false-alarm probability of the highest of n_eff independent chi^2(dof) trials reaching dchi2."""
    if not np.isfinite(dchi2) or dchi2 <= 0:
        return 0.0
    lp = chi2_sf_even(float(dchi2), int(dof))
    p = 10 ** lp
    if p * n_eff < 1e-6:
        return lp + math.log10(n_eff)
    return math.log10(-math.expm1(n_eff * math.log1p(-min(p, 1 - 1e-16))))


def frequency_grid(blocks, p_min, p_max, oversample=5.0, max_n=200000):
    t0, t1 = time_span(blocks)
    span = max(t1 - t0, 1.0)
    df = 1.0 / (oversample * span)
    f = np.arange(1.0 / p_max, 1.0 / p_min + df, df)
    if len(f) > max_n:
        f = np.linspace(1.0 / p_max, 1.0 / p_min, max_n)
    return f, span


def periodogram(blocks, p_min, p_max, oversample=5.0, chunk=None, scales=None):
    """Circular joint periodogram: {kind: Delta chi^2 (unscaled) per frequency}, freqs, span.
    scales: {kind: error scale}; the joint statistic is sum(Delta chi^2 / scale^2)."""
    freqs, span = frequency_grid(blocks, p_min, p_max, oversample)
    out = {}
    for kind, b in blocks.items():
        c = chunk or max(16, int(4e6 // max(b.n * 4, 1)))
        d = np.empty(len(freqs))
        for i in range(0, len(freqs), c):
            X, Y, Xd, Yd = _shapes_circular(b.t, freqs[i:i + c])
            d[i:i + c] = _block_dchi2(b, X, Y, Xd, Yd)[0]
        out[kind] = np.maximum(d, 0.0)
    return out, freqs, span


def base_scales(blocks):
    """Per data set error scale from the base fit alone (never below 1)."""
    return {k: math.sqrt(max(1.0, b.chi2_base / max(b.n - b.k, 1))) for k, b in blocks.items()}


def joint_power(dchi2, scales):
    return sum(dchi2[k] / scales[k] ** 2 for k in dchi2)


def find_peaks(J, freqs, n_peaks=3, min_sep=None):
    """Indices of the n highest local maxima of J, at least min_sep apart in frequency."""
    if len(J) < 3:
        return [int(np.argmax(J))] if len(J) else []
    loc = np.where((J[1:-1] >= J[:-2]) & (J[1:-1] >= J[2:]))[0] + 1
    loc = loc[np.argsort(J[loc])[::-1]]
    sep = min_sep if min_sep is not None else 3 * (freqs[1] - freqs[0])
    out = []
    for i in loc:
        if all(abs(freqs[i] - freqs[j]) > sep for j in out):
            out.append(int(i))
        if len(out) >= n_peaks:
            break
    return out


def refine_peak(blocks, f0, df, scales, eccs=(0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8), n_phase=16, n_f=7):
    """Best (P, e, T_peri) near a circular peak: a fine frequency grid times e and the periastron phase.
    Returns dict(P, e, tp, J, dchi2 {kind}, amps {kind})."""
    t_ref = 0.5 * sum(time_span(blocks))
    fs = f0 + df * np.linspace(-1, 1, n_f)
    fs = fs[fs > 0]
    nodes = [(f, 0.0, 0.0) for f in fs]
    for e in eccs:
        if e > 0:
            nodes += [(f, e, ph) for f in fs for ph in np.arange(n_phase) / n_phase]
    P = 1.0 / np.array([n[0] for n in nodes])
    e = np.array([n[1] for n in nodes])
    tp = t_ref - np.array([n[2] for n in nodes]) * P
    d, amps = {}, {}
    for kind, b in blocks.items():
        X, Y, Xd, Yd = _shapes_nodes(b.t, P, tp, e)
        d[kind], amps[kind] = _block_dchi2(b, X, Y, Xd, Yd)
    J = joint_power(d, scales)
    k = int(np.argmax(J))
    return dict(P=float(P[k]), e=float(e[k]), tp=float(tp[k]), J=float(J[k]),
                dchi2={kk: float(v[k]) for kk, v in d.items()}, amps={kk: v[k] for kk, v in amps.items()})


def amplitudes_at(blocks, P, e, tp):
    """Free amplitudes and Delta chi^2 (unscaled) of every data set at one trial orbit (P, e, T_peri)."""
    amps, d = {}, {}
    for kind, b in blocks.items():
        X, Y, Xd, Yd = _shapes_nodes(b.t, np.array([float(P)]), np.array([float(tp)]), np.array([float(e)]))
        dd, aa = _block_dchi2(b, X, Y, Xd, Yd)
        amps[kind], d[kind] = aa[0], float(dd[0])
    return amps, d


def five_parameter_parallax(blocks):
    """Parallax (mas) of the base astrometric fit (no outer orbit), NaN without astrometry."""
    b = blocks.get("astrometry")
    if b is None:
        return np.nan
    p, *_ = np.linalg.lstsq(b.base / b.err[:, None], b.yw, rcond=None)
    return float(p[2])


def search(blocks, p_min, p_max, oversample=5.0, n_peaks=3, refine=True):
    """The joint periodogram of one EB and its best peaks.

    Returns dict: freqs, span, dchi2 {kind: array}, scales {kind}, J (joint, scaled), n_eff, peaks (list of
    dicts: P_circ, J_circ, dchi2_circ {kind}, log10_fap, log10_fap_alone {kind}, refined (refine_peak))."""
    d, freqs, span = periodogram(blocks, p_min, p_max, oversample)
    sc = base_scales(blocks)
    J = joint_power(d, sc)
    i0 = int(np.argmax(J))
    # rescale each data set by the better of the null and the best joint peak (a real signal must not
    # inflate its own errors), never below 1
    sc = {k: math.sqrt(max(1.0, (b.chi2_base - d[k][i0]) / max(b.n - b.k - DOF[k], 1))) for k, b in blocks.items()}
    J = joint_power(d, sc)
    n_eff = max(1.0, len(freqs) / oversample)
    dof = sum(DOF[k] for k in blocks)
    peaks = []
    # distinct peaks: at least one peak width (1/span in frequency) apart, so the second and third are not
    # the best one's own shoulders or ripples (before Dec 15, 2026: 3 grid steps, 0.6 of a width)
    for i in find_peaks(J, freqs, n_peaks, min_sep=1.0 / span):
        pk = dict(P_circ=float(1 / freqs[i]), J_circ=float(J[i]),
                  dchi2_circ={k: float(d[k][i] / sc[k] ** 2) for k in blocks},
                  log10_fap=log10_fap(J[i], dof, n_eff),
                  log10_fap_alone={k: log10_fap(d[k][i] / sc[k] ** 2, DOF[k], n_eff) for k in blocks})
        if refine:
            pk["refined"] = refine_peak(blocks, freqs[i], freqs[1] - freqs[0] if len(freqs) > 1 else 1e-4, sc)
        peaks.append(pk)
    return dict(freqs=freqs, span=span, dchi2=d, scales=sc, J=J, n_eff=n_eff, dof=dof, peaks=peaks)


def null_fap(blocks, p_min, p_max, scales, n=100, oversample=2.0, seed=0):
    """Empirical false-alarm probability of the highest joint peak: the highest joint power over the
    whole grid for n data sets made of the residuals of the base fits, randomly permuted and sign-flipped
    (eclipse times: each TESS sector's residuals circularly shifted and sign-flipped as a block, keeping
    spot noise within a sector together). The observed J is measured on the same coarser grid.
    Returns (fap, n)."""
    rng = np.random.default_rng(seed)
    d_obs, _, _ = periodogram(blocks, p_min, p_max, oversample)
    J0 = joint_power(d_obs, scales)
    jmax = float(J0.max())
    exceed = 0
    for _ in range(n):
        fake = {}
        for kind, b in blocks.items():
            r = b.resid_w * b.err                                  # residuals, unwhitened
            sectors = b.extra.get("sector") if kind == "timing" else None
            if sectors is not None and len(np.unique(sectors)) > 1:
                rr = r.copy()
                for s in np.unique(sectors):
                    m = np.where(sectors == s)[0]
                    rr[m] = np.roll(r[m], rng.integers(len(m))) * rng.choice([-1.0, 1.0])
            else:
                rr = r[rng.permutation(b.n)] * rng.choice([-1.0, 1.0], b.n)
            fake[kind] = Block(kind, b.t, rr, b.err, b.base, b.psi, b.f_al)
        d, _, _ = periodogram(fake, p_min, p_max, oversample)
        if joint_power(d, scales).max() >= jmax:
            exceed += 1
    return (exceed + 1) / (n + 1), n


# ------------------------------------------------------------------ the physical model

# mlong: the mean longitude (mean anomaly + w) / 2 pi at t_ref. Sampled instead of the mean anomaly since
# Dec 14, 2026: for near-circular orbits w and the mean anomaly are degenerate but their sum is not, and the
# sampler mixed slowly (autocorrelation ~150 steps) with the mean anomaly.
PARAMS = ("log10_P", "sqrte_cosw", "sqrte_sinw", "mlong", "cos_i", "Omega", "log10_M3", "u", "ln_M12")
PERIODIC = {"mlong": 1.0, "Omega": 2 * np.pi}
MIN_ESS = 400                 # effective posterior samples a fit needs to count as converged


class JointModel:
    """Log posterior of the physical triple model for one EB's blocks.

    m12, m12_sig: the EB mass (Msun) and the fractional width of its log-normal prior; P_range: the
    period window (d); rv_star: whose lines the RVs are, 'eb' (v12), 'tertiary' (v3) or 'free' (a free
    signed multiple of v12; the fit then says which); light: 'ms' (default: beta at most a main-sequence
    third star's share, ms_light_fraction + 0.05, and above M_LUM_RAMP[1] at least the share of a star
    LUM_FACTOR times fainter than the main sequence, since only a black hole could be that heavy and
    dark; the floor rises linearly from 0 at M_LUM_RAMP[0]), 'ms-upper' (the upper bound only: dark companions of any mass allowed, the rule before
    Dec 15, 2026), 'free' (beta uniform in [0, 1)) or 'dark' (beta = 0);
    P1: the inner period for the stability prior (NaN: no prior).
    Parameters (PARAMS): log10 P, sqrt(e) cos w, sqrt(e) sin w, mean longitude (M + w) / 2 pi at t_ref, cos i,
    Omega (the light centre's node), log10 M3, u (light centre's orbit / EB's orbit), ln M12."""

    def __init__(self, blocks, m12, m12_sig=0.2, P_range=(1.0, 3000.0), rv_star="free", light="free", P1=np.nan,
                 t_ref=None):
        self.blocks = blocks
        self.m12, self.m12_sig = float(m12), float(max(m12_sig, 0.01))
        self.lp_lo, self.lp_hi = math.log10(P_range[0]), math.log10(P_range[1])
        self.rv_star = rv_star if "rv" in blocks else "none"
        self.light = light
        self.P1 = P1
        self.t_ref = float(t_ref) if t_ref is not None else 0.5 * sum(time_span(blocks))
        self.free = np.ones(len(PARAMS), bool)
        self.fixed = np.zeros(len(PARAMS))
        if light == "dark":                    # beta = 0: the light centre is the EB
            self.free[PARAMS.index("u")] = False
            self.fixed[PARAMS.index("u")] = 1.0
        self.step_full = np.array([0.002, 0.1, 0.1, 0.03, 0.1, 0.2, 0.2, 0.05, 0.05])
        self.scatter_full = np.array([2e-4, 0.02, 0.02, 0.005, 0.02, 0.02, 0.02, 0.02, 0.02])
        self.null = self._null()

    # --- parameters
    def full(self, x):
        th = self.fixed.copy()
        th[self.free] = x
        return th

    def reduce(self, th):
        return np.asarray(th, float)[self.free]

    def unpack(self, th):
        lp, a, b, lam, ci, O, lm3, u, lm12 = th
        P = 10 ** lp
        e = a * a + b * b
        w = math.atan2(b, a) if e > 0 else 0.0
        ph = lam - w / (2 * np.pi)                      # mean anomaly / 2 pi at t_ref
        M12, M3 = math.exp(lm12), 10 ** lm3
        M = M12 + M3
        a_out = float(a_out_au(P, M))
        return dict(P=P, e=e, w=w, tp=self.t_ref - ph * P, i=math.acos(max(-1.0, min(1.0, ci))), Omega=O,
                    M3=M3, M12=M12, a_out=a_out, a12=a_out * M3 / M, s=u, u=u,
                    beta_A=(1 - u) * M3 / M, beta_B=(1 + u) * M3 / M)

    def branches(self, p):
        """Allowed light branches for a parameter dict: (A: beta = (1 - u) M3/M, B: beta = (1 + u) M3/M)."""
        if self.light == "dark":
            return (True, False)
        lo, hi = self.beta_bounds(p["M12"], p["M3"])
        return (bool(lo <= p["beta_A"] <= hi), bool(lo <= p["beta_B"] <= hi))

    def wrap(self, th):
        th = np.array(th, float)
        for k, per in PERIODIC.items():
            j = PARAMS.index(k)
            th[..., j] = np.mod(th[..., j], per)
        return th

    def beta_bounds(self, M12, M3):
        """Allowed range of the third body's light share for this light prior."""
        if self.light == "dark":
            return 0.0, 0.0
        if self.light == "free":
            return 0.0, 0.999
        hi = min(0.999, ms_light_fraction(M12, M3) + 0.05)
        lo = 0.0
        if self.light == "ms":
            lo = luminous_floor(M12, M3)
        return lo, hi

    def beta_max(self, M12, M3):
        return self.beta_bounds(M12, M3)[1]

    def log_prior(self, th):
        lp, a, b, ph, ci, O, lm3, u, lm12 = th
        if not (self.lp_lo <= lp <= self.lp_hi):
            return -np.inf
        if a * a + b * b >= E_MAX or not (-1 <= ci <= 1) or not (LOG10_M3[0] <= lm3 <= LOG10_M3[1]) or u < 0:
            return -np.inf
        M12, M3 = math.exp(lm12), 10 ** lm3
        out = 0.0
        if self.light != "dark":
            # beta uniform in [lo, hi]: u = |1 - beta M / M3| has density (M3 / M) / (hi - lo) per allowed branch
            nA, nB = self.branches(dict(M12=M12, M3=M3, beta_A=(1 - u) * M3 / (M12 + M3), beta_B=(1 + u) * M3 / (M12 + M3)))
            if not (nA or nB):
                return -np.inf
            lo, hi = self.beta_bounds(M12, M3)
            out += math.log((int(nA) + int(nB)) * M3 / (M12 + M3) / max(hi - lo, 1e-6))
        if np.isfinite(self.P1):
            from .triples import stability_margin
            sm = stability_margin(self.P1, 10 ** lp, a * a + b * b, M12, M3)
            if np.isfinite(sm) and sm < 1:
                return -np.inf
        z = (lm12 - math.log(self.m12)) / self.m12_sig
        return out - 0.5 * z * z

    # --- likelihood
    def _null(self):
        out = {}
        for kind, b in self.blocks.items():
            out[kind] = dict(chi2=b.chi2_base, k=b.k, logdet=b.logdet_base)
        return out

    @staticmethod
    def _ll(chi2, n, k, logdet):
        return -0.5 * (n - k) * math.log(max(chi2, 1e-300)) - 0.5 * logdet

    def signals(self, p, t=None, kind=None):
        """Model pieces for one parameter dict p: {kind: unwhitened signal} at each block's times (or at t)."""
        A, B, F, G, C, H = thiele_innes_unit(p["w"], p["Omega"], p["i"])
        out = {}
        for k, b in self.blocks.items():
            if kind is not None and k != kind:
                continue
            tt = b.t if t is None else t
            X, Y, Xd, Yd = orbit_shapes(tt, p["P"], p["tp"], p["e"], derivative=True)
            if k == "timing":
                out[k] = p["a12"] * (C * X + H * Y) * C_AU_S / DAY_S
            elif k == "astrometry":
                psi = b.psi if t is None else None
                sky = (p["s"] * p["a12"] * (B * X + G * Y), p["s"] * p["a12"] * (A * X + F * Y))   # au: dra*, ddec
                out[k] = sky if psi is None else np.sin(psi) * sky[0] + np.cos(psi) * sky[1]
            else:
                out[k] = p["a12"] * (C * Xd + H * Yd) * KMS_PER_AU_D
        return out

    def block_fit(self, kind, p, sig=None):
        """chi^2, number of linear parameters, logdet and the linear parameters of one block."""
        b = self.blocks[kind]
        sig = self.signals(p, kind=kind)[kind] if sig is None else sig
        if kind == "timing":
            y = b.y - sig
            return self.blocks[kind].chi2_fixed(y), b.k, b.logdet_base, None
        if kind == "astrometry":
            A = b.base.copy()
            A[:, 2] = b.f_al + sig                     # parallax x (parallax factor + orbit in au)
            return _wlsq(A, b.y, b.err)
        if self.rv_star == "free":
            A = np.column_stack([b.base, sig])
            return _wlsq(A, b.y, b.err)
        y = b.y - (sig if self.rv_star == "eb" else -(p["M12"] / p["M3"]) * sig)
        return b.chi2_fixed(y), b.k, b.logdet_base, None

    def log_like(self, th, parts=False):
        p = self.unpack(th)
        sig = self.signals(p)
        ll, info = 0.0, {}
        for kind, b in self.blocks.items():
            chi2, k, ld, lin = self.block_fit(kind, p, sig[kind])
            ll += self._ll(chi2, b.n, k, ld)
            if parts:
                info[kind] = dict(chi2=chi2, k=k, lin=lin, scale=math.sqrt(chi2 / max(b.n - k, 1)))
        return (ll, info) if parts else ll

    def log_null(self):
        """Log likelihood without an outer orbit (every data set its base model alone)."""
        return sum(self._ll(b.chi2_base, b.n, b.k, b.logdet_base) for b in self.blocks.values())

    def log_post(self, x):
        th = self.full(x)
        lp = self.log_prior(th)
        if not np.isfinite(lp):
            return -np.inf
        ll = self.log_like(th)
        return lp + ll if np.isfinite(ll) else -np.inf

    def n_extra(self):
        """Parameters the outer orbit adds to the null model (for Delta BIC)."""
        return 7 + int(self.light != "dark") + int(self.rv_star == "free")


def _wlsq(A, y, err):
    Aw, yw = A / err[:, None], y / err
    M = Aw.T @ Aw
    try:
        p = np.linalg.solve(M, Aw.T @ yw)
    except np.linalg.LinAlgError:
        p, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
    r = yw - Aw @ p
    sign, ld = np.linalg.slogdet(M)
    return float(r @ r), A.shape[1], float(ld) if sign > 0 else 1e3, p


# ------------------------------------------------------------------ starting points

def campbell_full(A, B, F, G):
    """Thiele-Innes -> (a, i, w, Omega) in radians, Omega in [0, pi) (the other branch: w + pi, Omega + pi)."""
    from .tertiary_vetting import campbell
    a, i, w, O = campbell(A, B, F, G)
    return a, math.radians(i), math.radians(w), math.radians(O)


def starts_from_peak(model, ref, parallax=np.nan):
    """Starting parameter vectors from a periodogram peak's (or Gaia's) P, e, T_peri and the free
    amplitudes of each data set. ref: dict P, e, tp, amps {kind: amplitudes} (amps optional), and
    optionally inc_deg, node_deg, omega_deg (Gaia)."""
    P, e = ref["P"], min(ref.get("e", 0.0), 0.9)
    amps = ref.get("amps", {})
    ph0 = ((model.t_ref - ref["tp"]) / P) % 1.0
    geo = []                                                  # (w, Omega, i)
    a_ast = np.nan
    if "astrometry" in amps:
        B_, G_, A_, F_ = amps["astrometry"]                   # columns: s X, s Y, c X, c Y
        a_ast, i, w, O = campbell_full(A_, B_, F_, G_)
        geo += [(w, O, i), (w + np.pi, O + np.pi, i)]
    if all(np.isfinite([ref.get("inc_deg", np.nan), ref.get("node_deg", np.nan)])):
        i, O = math.radians(ref["inc_deg"]), math.radians(ref["node_deg"])
        w = math.radians(ref.get("omega_deg", 0.0)) if np.isfinite(ref.get("omega_deg", np.nan)) else 0.0
        geo += [(w, O, i), (w + np.pi, O + np.pi, i)]
    w_los, a12sini = [], np.nan
    for kind in ("timing", "rv"):
        if kind in amps:
            cx, cy = amps[kind]
            if kind == "timing":
                Cz, Hz = cx * DAY_S / C_AU_S, cy * DAY_S / C_AU_S
            else:
                Cz, Hz = cx / KMS_PER_AU_D, cy / KMS_PER_AU_D
            w_los.append(math.atan2(Cz, Hz))
            if kind == "timing":
                a12sini = math.hypot(Cz, Hz)
    if not geo:
        for w in (w_los or [0.0]):
            for i in (math.radians(60), math.radians(120)):
                geo += [(w, 0.0, i), (w, np.pi / 2, i)]
    else:
        geo = [(w2, O, i) for (w, O, i) in geo for w2 in [w] + w_los] + geo
    M12 = model.m12
    from .triples import tertiary_mass
    m3s = []
    for (w, O, i) in geo[:1]:
        if np.isfinite(a12sini) and abs(math.sin(i)) > 0.1:
            m3s.append(tertiary_mass(a12sini / abs(math.sin(i)), P, M12))
        if np.isfinite(a_ast) and np.isfinite(parallax) and parallax > 0:
            m3s.append(tertiary_mass(a_ast / parallax, P, M12))
    m3s = [m for m in m3s if np.isfinite(m) and m > 0] + [0.3 * M12, 0.08]
    out = []
    sq = math.sqrt(max(e, 1e-4))
    for (w, O, i) in geo:
        for m3 in m3s[:3]:
            m3 = min(max(m3, 0.004), 15.0)
            a12 = float(a_out_au(P, M12 + m3)) * m3 / (M12 + m3)
            us = [1.0, 0.5]
            if model.light != "dark" and np.isfinite(a_ast) and np.isfinite(parallax) and parallax > 0 and a12 > 0:
                us = [a_ast / (parallax * a12)] + us
            if model.light == "dark":
                us = [1.0]
            for u in us[:2]:
                th = np.array([math.log10(P), sq * math.cos(w), sq * math.sin(w), (ph0 + w / (2 * np.pi)) % 1.0,
                               math.cos(i), O % (2 * np.pi),
                               math.log10(m3), u, math.log(M12)])
                if np.isfinite(model.log_prior(th)):
                    out.append(th)
    if not out:                                                # last resort: a light, dark companion
        out.append(np.array([math.log10(P), sq, 0.0, ph0, 0.5, 1.0, math.log10(0.1 * M12), 1.0, math.log(M12)]))
    return out


# ------------------------------------------------------------------ optimiser and sampler

def nelder_mead(f, x0, step, max_iter=3000, tol=1e-7):
    """Minimise f from x0 (numpy-only Nelder-Mead). Returns (x, f(x))."""
    n = len(x0)
    simplex = [np.array(x0, float)]
    for j in range(n):
        x = np.array(x0, float)
        x[j] += step[j]
        simplex.append(x)
    vals = [f(x) for x in simplex]
    for _ in range(max_iter):
        order = np.argsort(vals)
        simplex = [simplex[k] for k in order]
        vals = [vals[k] for k in order]
        if np.isfinite(vals[0]) and abs(vals[-1] - vals[0]) < tol * (1 + abs(vals[0])):
            break
        c = np.mean(simplex[:-1], axis=0)
        xr = c + (c - simplex[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = c + 2 * (c - simplex[-1]); fe = f(xe)
            simplex[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            simplex[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (simplex[-1] - c); fc = f(xc)
            if fc < vals[-1]:
                simplex[-1], vals[-1] = xc, fc
            else:
                for j in range(1, n + 1):
                    simplex[j] = simplex[0] + 0.5 * (simplex[j] - simplex[0])
                    vals[j] = f(simplex[j])
    k = int(np.argmin(vals))
    return simplex[k], vals[k]


def optimise(model, starts, n_keep=4, max_iter=2500):
    """Nelder-Mead from the best few starts. Returns (best full parameter vector, log posterior)."""
    scored = sorted(((model.log_post(model.reduce(s)), i) for i, s in enumerate(starts)), reverse=True)
    best = (None, -np.inf)
    step = model.reduce(model.step_full)
    neg = lambda x: -model.log_post(x)
    for lp0, i in scored[:n_keep]:
        if not np.isfinite(lp0):
            continue
        x, fx = nelder_mead(neg, model.reduce(starts[i]), step, max_iter=max_iter)
        x, fx = nelder_mead(neg, x, step * 0.3, max_iter=max_iter)
        if -fx > best[1]:
            best = (model.wrap(model.full(x)), -fx)
    return best


def _flip(th):
    """(w + pi, Omega + pi): the same sky orbit with the line of sight reversed. Its own inverse with
    unit Jacobian, so a Metropolis step with it keeps detailed balance."""
    th = np.array(th, float)
    th[1], th[2] = -th[1], -th[2]
    th[3] = th[3] + 0.5                 # w + pi with the periastron time kept: the mean longitude moves by half
    th[5] = th[5] + np.pi
    return th


def sample(model, start, n_walkers=32, n_steps=3000, seed=0, scatter=None, a=2.0, p_flip=0.1, progress=None):
    """Affine-invariant ensemble sampler (stretch move) with the flip moves. Returns dict chain (n_steps,
    n_walkers, n_params, full vectors), lnp (n_steps, n_walkers), acceptance fraction."""
    rng = np.random.default_rng(seed)
    nd = int(model.free.sum())
    x0 = model.reduce(start)
    sc = model.reduce(scatter if scatter is not None else model.scatter_full)
    W = max(n_walkers, 2 * nd + 2)
    W += W % 2
    pos, lnp = np.empty((W, nd)), np.empty(W)
    for j in range(W):
        for _ in range(200):
            x = x0 + sc * rng.standard_normal(nd)
            v = model.log_post(x)
            if np.isfinite(v):
                break
        else:
            x, v = x0.copy(), model.log_post(x0)
        pos[j], lnp[j] = x, v
    chain = np.empty((n_steps, W, len(model.fixed)))
    lnps = np.empty((n_steps, W))
    acc = 0
    half = W // 2
    for it in range(n_steps):
        # periodic parameters (phase, Omega) are left unwrapped while sampling: the likelihood is periodic,
        # and wrapping would make the stretch move jump across the boundary
        for s0, s1, other in ((0, half, np.arange(half, W)), (half, W, np.arange(0, half))):
            for j in range(s0, s1):
                z = ((a - 1) * rng.uniform() + 1) ** 2 / a
                k = other[rng.integers(len(other))]
                y = pos[k] + z * (pos[j] - pos[k])
                v = model.log_post(y)
                if np.isfinite(v) and math.log(rng.uniform()) < (nd - 1) * math.log(z) + v - lnp[j]:
                    pos[j], lnp[j] = y, v
                    acc += 1
        if p_flip > 0 and getattr(model, "flips", True):
            for j in range(W):
                if rng.uniform() < p_flip:
                    y = model.reduce(_flip(model.full(pos[j])))
                    v = model.log_post(y)
                    if np.isfinite(v) and math.log(rng.uniform()) < v - lnp[j]:
                        pos[j], lnp[j] = y, v
        chain[it] = np.array([model.full(x) for x in pos])
        lnps[it] = lnp
        if progress and (it + 1) % progress == 0:
            print(f"    step {it + 1}/{n_steps}, best ln p {lnps[:it + 1].max():.1f}")
    return dict(chain=chain, lnp=lnps, acc=acc / (n_steps * W))


def autocorr_time(x, c=5.0):
    """Integrated autocorrelation time of a chain (n_steps, n_walkers), averaged over walkers (Sokal window)."""
    n = x.shape[0]
    if n < 20:
        return np.nan
    f = np.zeros(n)
    for j in range(x.shape[1]):
        y = x[:, j] - x[:, j].mean()
        ft = np.fft.rfft(y, n=2 * n)
        acf = np.fft.irfft(ft * np.conjugate(ft))[:n]
        if acf[0] > 0:
            f += acf / acf[0]
    f /= x.shape[1]
    taus = 2.0 * np.cumsum(f) - 1.0
    m = np.arange(len(taus)) < c * taus
    win = int(np.argmin(m)) if not m.all() else len(taus) - 1
    return float(taus[win])


# ------------------------------------------------------------------ summaries

def _pct(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if not len(x):
        return (np.nan, np.nan, np.nan)
    return tuple(float(v) for v in np.percentile(x, [50, 16, 84]))


def _circ_pct(x, period):
    """Percentiles of a circular quantity, unwrapped around its circular mean."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if not len(x):
        return (np.nan, np.nan, np.nan)
    ang = 2 * np.pi * x / period
    mu = math.atan2(np.mean(np.sin(ang)), np.mean(np.cos(ang)))
    d = np.mod(ang - mu + np.pi, 2 * np.pi) - np.pi
    lo, med, hi = np.percentile(d, [16, 50, 84])
    return (float((mu + med) / (2 * np.pi) * period % period), float((mu + lo) / (2 * np.pi) * period % period),
            float((mu + hi) / (2 * np.pi) * period % period))


def derived(model, chain, n_draw=400, seed=1, min_wobble_snr=4.0):
    """Physical quantities for a thinned set of posterior samples (full vectors). Returns dict of arrays."""
    from .tertiary_vetting import mutual_inclination
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(chain), size=min(n_draw, len(chain)), replace=False)
    keys = ("P", "e", "w_deg", "tp", "i_deg", "Omega_deg", "Omega_eb_deg", "M3", "beta", "branch_B", "u", "M12", "a_out",
            "a12", "ltte_s", "K12", "K3", "parallax", "a0_mas", "omega1_deg", "alpha1_snr", "i_m_deg", "rv_kappa")
    out = {k: np.full(len(idx), np.nan) for k in keys}
    for n, j in enumerate(idx):
        th = chain[j]
        p = model.unpack(th)
        out["P"][n], out["e"][n] = p["P"], p["e"]
        out["w_deg"][n], out["tp"][n] = math.degrees(p["w"]) % 360, p["tp"]
        out["i_deg"][n], out["Omega_deg"][n] = math.degrees(p["i"]), math.degrees(p["Omega"]) % 360
        okA, okB = model.branches(p)
        B_ = bool(okB and (not okA or rng.uniform() < 0.5))        # each allowed branch equally likely
        out["branch_B"][n] = float(B_)
        out["beta"][n] = p["beta_B"] if B_ else (0.0 if model.light == "dark" else p["beta_A"])
        out["Omega_eb_deg"][n] = (out["Omega_deg"][n] + (180.0 if B_ else 0.0)) % 360
        out["M3"][n], out["u"][n], out["M12"][n] = p["M3"], p["u"], p["M12"]
        out["a_out"][n], out["a12"][n] = p["a_out"], p["a12"]
        out["ltte_s"][n] = ltte_semi_amplitude_s(p["a12"], p["i"], p["e"], p["w"])
        K12 = 2 * np.pi * p["a12"] * abs(math.sin(p["i"])) / (p["P"] * math.sqrt(1 - p["e"] ** 2)) * KMS_PER_AU_D
        out["K12"][n], out["K3"][n] = K12, K12 * p["M12"] / p["M3"]
        if "astrometry" in model.blocks:
            b = model.blocks["astrometry"]
            chi2, k, ld, lin = model.block_fit("astrometry", p)
            plx = lin[2]
            out["parallax"][n] = plx
            out["a0_mas"][n] = abs(plx * p["s"] * p["a12"])
            if b.extra.get("wobble") and not b.extra.get("free_phase"):
                s_ = math.sqrt(chi2 / max(b.n - k, 1))
                A = b.base.copy(); A[:, 2] = b.f_al + model.signals(p, kind="astrometry")["astrometry"]
                Aw = A / (b.err * s_)[:, None]
                cov = np.linalg.pinv(Aw.T @ Aw)
                a_s, a_c = lin[5], lin[6]
                alpha = math.hypot(a_s, a_c)
                J = np.array([a_s, a_c]) / max(alpha, 1e-12)
                err = math.sqrt(max(J @ cov[5:7, 5:7] @ J, 0.0))
                out["alpha1_snr"][n] = alpha / err if err > 0 else np.nan
                om1 = math.degrees(math.atan2(a_s, a_c)) % 180
                out["omega1_deg"][n] = om1
                i1 = rng.uniform(80, 90) * (1 if rng.uniform() < 0.5 else -1) % 180
                out["i_m_deg"][n] = float(mutual_inclination(i1, om1, math.degrees(p["i"]), math.degrees(p["Omega"])))
        if "rv" in model.blocks and model.rv_star == "free":
            lin = model.block_fit("rv", p)[3]
            out["rv_kappa"][n] = lin[-1]
    wobble_seen = np.isfinite(out["alpha1_snr"]).any() and np.nanmedian(out["alpha1_snr"]) >= min_wobble_snr
    if not wobble_seen:                    # no measured inner node: no mutual inclination
        out["i_m_deg"][:] = np.nan
    return out


def summarize(model, res, best, burn=0.5):
    """One row of results from a sampler run."""
    chain = res["chain"]
    nb = int(len(chain) * burn)
    post = chain[nb:].reshape(-1, chain.shape[-1])
    der = derived(model, post)
    row = {"model": "physical"}
    for k in ("P", "e", "tp", "i_deg", "M3", "beta", "u", "M12", "a_out", "a12", "ltte_s", "K12", "K3", "parallax",
              "a0_mas", "alpha1_snr", "i_m_deg", "rv_kappa"):
        m, lo, hi = _pct(der[k])
        row[k], row[k + "_lo"], row[k + "_hi"] = m, lo, hi
    for k, per in (("w_deg", 360.0), ("Omega_deg", 360.0), ("omega1_deg", 180.0)):
        m, lo, hi = _circ_pct(der[k], per)
        row[k], row[k + "_lo"], row[k + "_hi"] = m, lo, hi
    m, lo, hi = _circ_pct(np.mod(der["Omega_deg"], 180.0), 180.0)
    row["node_mod180_deg"], row["node_mod180_lo"], row["node_mod180_hi"] = m, lo, hi
    halves = np.mod(der["Omega_deg"] - row["Omega_deg"] + 90, 360) < 180
    row["node_resolved_frac"] = float(np.mean(halves)) if len(halves) else np.nan
    row["branch_B_frac"] = float(np.nanmean(der["branch_B"]))
    ll_best, parts = model.log_like(best, parts=True)
    ll0 = model.log_null()
    ntot = sum(b.n for b in model.blocks.values())
    row["dlnL"] = float(ll_best - ll0)
    row["dBIC"] = float(2 * (ll_best - ll0) - model.n_extra() * math.log(ntot))
    for kind, b in model.blocks.items():
        row[f"{kind}_n"] = b.n
        row[f"{kind}_scale"] = parts[kind]["scale"]
        row[f"{kind}_dchi2"] = float((b.chi2_base - parts[kind]["chi2"]) / max(parts[kind]["scale"] ** 2, 1e-12))
    # which quantities the data measure: a posterior about as wide as its prior is the prior handed back.
    # Convergence is judged on the measured ones only (P, e and whichever of cos i and log M3 are measured;
    # w, Omega and the mean longitude jump between the flip move's two modes), because prior-dominated
    # directions are crossed slowly by any ensemble sampler and say nothing about the data.
    pd = prior_dominated(post)
    row["prior_dominated"] = ";".join(pd)
    ch = chain[nb:]
    series = {"log10_P": ch[:, :, 0], "e": ch[:, :, 1] ** 2 + ch[:, :, 2] ** 2}
    if "i" not in pd:
        series["cos_i"] = ch[:, :, PARAMS.index("cos_i")]
    if "M3" not in pd:
        series["log10_M3"] = ch[:, :, PARAMS.index("log10_M3")]
    row.update(convergence(series, res["acc"]))
    row["best_lnp"] = float(res["lnp"].max())
    return row, der, post


PRIOR_SD = {"i": ("cos_i", 2 / math.sqrt(12)), "M3": ("log10_M3", (LOG10_M3[1] - LOG10_M3[0]) / math.sqrt(12))}
PRIOR_DOMINATED_FRAC = 0.5      # posterior sd above this fraction of the prior sd: prior-dominated


def prior_dominated(post):
    """Quantities of the physical model whose posterior sd exceeds PRIOR_DOMINATED_FRAC of the prior's."""
    out = []
    for name, (par, sd) in PRIOR_SD.items():
        x = post[:, PARAMS.index(par)]
        if np.nanstd(x) > PRIOR_DOMINATED_FRAC * sd:
            out.append(name)
    return out


def convergence(series, acc):
    """Autocorrelation time over the given chains ({name: (n_steps, n_walkers)}), effective samples and the
    verdict (>= 20 tau of production and >= MIN_ESS effective samples)."""
    taus = [autocorr_time(v) for v in series.values()]
    n_prod, W = next(iter(series.values())).shape
    tau = float(np.nanmax(taus)) if taus else np.nan
    ess = float(n_prod * W / tau) if np.isfinite(tau) and tau > 0 else np.nan
    return dict(acceptance=acc, tau_max=tau, ess=ess,
                converged=bool(np.isfinite(tau) and n_prod >= 20 * tau and ess >= MIN_ESS))


def fallback_starts(model, n_p=9):
    """Starts that satisfy the prior when the periodogram's do not (e.g. a compact orbit the stability prior
    rules out at the start period, or a light branch the light prior forbids): periods across the window, a
    dark, light companion and a few orientations."""
    out = []
    for lp in np.linspace(model.lp_lo, model.lp_hi, n_p):
        for m3 in (0.01, 0.05, 0.2):
            for ci, O in ((0.5, 1.0), (-0.5, 4.0), (0.0, 2.5)):
                th = np.array([lp, 0.2, 0.1, 0.3, ci, O, math.log10(m3), 1.0, math.log(model.m12)])
                if np.isfinite(model.log_prior(th)):
                    out.append(th)
    return out


def fit(model, starts, n_walkers=32, n_steps=4000, seed=0, progress=None):
    """Optimise, sample, summarise. Returns (row, derived samples, posterior chain, best vector)."""
    best, lp = optimise(model, starts)
    if best is None:
        best, lp = optimise(model, fallback_starts(model))
    if best is None:
        raise ValueError("no starting point with a finite posterior anywhere in the period window "
                         "(stability or light prior rules every start out)")
    res = sample(model, best, n_walkers=n_walkers, n_steps=n_steps, seed=seed, progress=progress)
    i, j = np.unravel_index(np.argmax(res["lnp"]), res["lnp"].shape)
    if res["lnp"][i, j] > lp:
        best = res["chain"][i, j]
    row, der, post = summarize(model, res, best)
    return row, der, post, best


# ------------------------------------------------------------------ reduced model: one data set carries the signal

KPARAMS = ("log10_P", "sqrte_cosM", "sqrte_sinM")      # M: the mean anomaly at t_ref
SIGNAL_DCHI2 = 25.0           # a data set below this Delta chi^2 in the fit carries no signal: its quantities are blanked
E_LIMIT_FLAG = 0.8            # Keplerian fits whose e posterior sits above this (16th percentile) run into E_MAX
GROUP_SHARE_FLAG = 0.5        # ... and fits with more than this share of a data set's Delta chi^2 in one group


class KeplerModel:
    """One Keplerian orbit, each data set with its own free linear amplitudes (the periodogram's model),
    for candidates that only one data set sees (tiers B and T): only what that data set measures is
    fitted. Nonlinear parameters P, sqrt(e) cos M0, sqrt(e) sin M0 (M0: mean anomaly at t_ref; e -> 0
    collapses the phase smoothly); the amplitudes (sky: Thiele-Innes A, B, F, G; eclipse times and RVs:
    the line-of-sight C, H) and each data set's error scale are marginalised. Afterwards each sample's
    amplitudes are drawn from their conditional Gaussian, giving a0, i, Omega (astrometry), a12 sin i
    and the light-time amplitude (eclipse times) or K (RVs), and M3 only as a bound: the minimum (sin i =
    1) from a line-of-sight amplitude, the dark-companion mass from a0 (a luminous one is heavier)."""

    flips = False

    def __init__(self, blocks, m12, P_range=(1.0, 3000.0), t_ref=None):
        self.blocks = blocks
        self.m12 = float(m12)
        self.lp_lo, self.lp_hi = math.log10(P_range[0]), math.log10(P_range[1])
        self.t_ref = float(t_ref) if t_ref is not None else 0.5 * sum(time_span(blocks))
        self.free = np.ones(3, bool)
        self.fixed = np.zeros(3)
        self.step_full = np.array([0.002, 0.1, 0.1])
        self.scatter_full = np.array([2e-4, 0.02, 0.02])

    def full(self, x):
        return np.asarray(x, float)

    def reduce(self, th):
        return np.asarray(th, float)

    def wrap(self, th):
        return np.asarray(th, float)

    def unpack(self, th):
        lp, a, b = th
        P, e = 10 ** lp, a * a + b * b
        M0 = math.atan2(b, a) if e > 0 else 0.0
        return dict(P=P, e=e, tp=self.t_ref - M0 / (2 * np.pi) * P)

    def log_prior(self, th):
        lp, a, b = th
        if not (self.lp_lo <= lp <= self.lp_hi) or a * a + b * b >= E_MAX:
            return -np.inf
        return 0.0

    def design(self, kind, p):
        b = self.blocks[kind]
        X, Y, Xd, Yd = orbit_shapes(b.t, p["P"], p["tp"], p["e"], derivative=True)
        return np.column_stack([b.base, b.signal_columns(X, Y, Xd, Yd)])

    def log_like(self, th, parts=False):
        p = self.unpack(th)
        ll, info = 0.0, {}
        for kind, b in self.blocks.items():
            A = self.design(kind, p)
            chi2, k, ld, lin = _wlsq(A, b.y, b.err)
            ll += JointModel._ll(chi2, b.n, k, ld)
            if parts:
                info[kind] = dict(chi2=chi2, k=k, lin=lin, A=A, scale=math.sqrt(chi2 / max(b.n - k, 1)))
        return (ll, info) if parts else ll

    def log_null(self):
        return sum(JointModel._ll(b.chi2_base, b.n, b.k, b.logdet_base) for b in self.blocks.values())

    def log_post(self, x):
        lp = self.log_prior(x)
        if not np.isfinite(lp):
            return -np.inf
        ll = self.log_like(x)
        return lp + ll if np.isfinite(ll) else -np.inf

    def n_extra(self):
        return 3 + sum(DOF[k] for k in self.blocks)


def kepler_starts(model, ref):
    """Starts around a periodogram (or Gaia) solution: its e and periastron, and a few others."""
    P = ref["P"]
    M0 = 2 * np.pi * (model.t_ref - ref["tp"]) / P
    out = []
    for e in sorted({min(max(ref.get("e", 0.0), 0.01), 0.9), 0.05, 0.3}):
        for dM in (0.0, np.pi / 2, np.pi, 3 * np.pi / 2):
            th = np.array([math.log10(P), math.sqrt(e) * math.cos(M0 + dM), math.sqrt(e) * math.sin(M0 + dM)])
            if np.isfinite(model.log_prior(th)):
                out.append(th)
    return out


def kepler_derived(model, chain, n_draw=400, seed=1):
    """Per-sample quantities of the reduced model, with the amplitudes drawn from their conditional
    Gaussian posterior. Returns dict of arrays."""
    from .tertiary_vetting import campbell
    from .triples import tertiary_mass
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(chain), size=min(n_draw, len(chain)), replace=False)
    keys = ("P", "e", "tp", "a0_mas", "i_deg", "node_mod180_deg", "w_ast_deg", "parallax", "M3_dark",
            "a12sini_au", "ltte_s", "w_los_deg", "M3_min", "K_kms", "w_rv_deg", "M3_min_rv")
    out = {k: np.full(len(idx), np.nan) for k in keys}
    for n, j in enumerate(idx):
        th = chain[j]
        p = model.unpack(th)
        out["P"][n], out["e"][n], out["tp"][n] = p["P"], p["e"], p["tp"]
        _, info = model.log_like(th, parts=True)
        for kind, d in info.items():
            b = model.blocks[kind]
            Aw = d["A"] / (b.err * d["scale"])[:, None]
            try:
                cov = np.linalg.inv(Aw.T @ Aw)
                lin = rng.multivariate_normal(d["lin"], 0.5 * (cov + cov.T))
            except (np.linalg.LinAlgError, ValueError):
                lin = d["lin"]
            amp = lin[b.k:]
            if kind == "astrometry":
                B_, G_, A_, F_ = amp
                a0, i, w, O = campbell(A_, B_, F_, G_)
                plx = lin[2]
                out["a0_mas"][n], out["i_deg"][n], out["w_ast_deg"][n], out["node_mod180_deg"][n] = a0, i, w % 360, O % 180
                out["parallax"][n] = plx
                if plx > 0:
                    out["M3_dark"][n] = tertiary_mass(a0 / plx, p["P"], model.m12)
            elif kind == "timing":
                C, H = amp * DAY_S / C_AU_S
                asini = math.hypot(C, H)
                w = math.atan2(C, H)
                out["a12sini_au"][n], out["w_los_deg"][n] = asini, math.degrees(w) % 360
                out["ltte_s"][n] = ltte_semi_amplitude_s(asini, np.pi / 2, p["e"], w)
                out["M3_min"][n] = tertiary_mass(asini, p["P"], model.m12)
            else:
                C, H = amp / KMS_PER_AU_D
                asini = math.hypot(C, H)
                out["K_kms"][n] = 2 * np.pi * asini / (p["P"] * math.sqrt(1 - p["e"] ** 2)) * KMS_PER_AU_D
                out["w_rv_deg"][n] = math.degrees(math.atan2(C, H)) % 360
                out["M3_min_rv"][n] = tertiary_mass(asini, p["P"], model.m12)
    return out


def fit_kepler(model, starts, n_walkers=32, n_steps=4000, seed=0, burn=0.5):
    """Optimise, sample and summarise the reduced model. Returns (row, derived, posterior chain, best)."""
    best, lp = optimise(model, starts)
    if best is None:
        raise ValueError("no starting point with a finite posterior in the period window")
    res = sample(model, best, n_walkers=n_walkers, n_steps=n_steps, seed=seed, p_flip=0.0)
    i, j = np.unravel_index(np.argmax(res["lnp"]), res["lnp"].shape)
    if res["lnp"][i, j] > lp:
        best = res["chain"][i, j]
    chain = res["chain"]
    nb = int(len(chain) * burn)
    post = chain[nb:].reshape(-1, chain.shape[-1])
    der = kepler_derived(model, post)
    row = dict(model="kepler", prior_dominated="")
    for k in der:
        if k in ("w_ast_deg", "w_los_deg", "w_rv_deg"):
            m, lo, hi = _circ_pct(der[k], 360.0)
        elif k == "node_mod180_deg":
            m, lo, hi = _circ_pct(der[k], 180.0)
        else:
            m, lo, hi = _pct(der[k])
        row[k], row[k + "_lo"], row[k + "_hi"] = m, lo, hi
    ll_best, parts = model.log_like(best, parts=True)
    row["dlnL"] = float(ll_best - model.log_null())
    for kind, b in model.blocks.items():
        row[f"{kind}_n"] = b.n
        row[f"{kind}_scale"] = parts[kind]["scale"]
        row[f"{kind}_dchi2"] = float((b.chi2_base - parts[kind]["chi2"]) / max(parts[kind]["scale"] ** 2, 1e-12))
    # Delta BIC over the data sets that carry the signal: the amplitudes of the others are free too, but
    # counting them penalised real one-data-set orbits by ~(extra dof) x ln N (Dec 15, 2026: 154 of the 178
    # Keplerian fits with Delta BIC < 10 had a data set at Delta chi^2 >= 25)
    row["dBIC"], row["dBIC_all"] = kepler_dbic(model, parts), float(2 * row["dlnL"] - model.n_extra()
                                                                          * math.log(sum(b.n for b in model.blocks.values())))
    row.update(signal_concentration(model, parts))
    # what a data set without the signal 'measures' is noise: blank it
    owned = {"astrometry": ("a0_mas", "i_deg", "node_mod180_deg", "w_ast_deg", "M3_dark"),
             "timing": ("a12sini_au", "ltte_s", "w_los_deg", "M3_min"), "rv": ("K_kms", "w_rv_deg", "M3_min_rv")}
    for kind, keys in owned.items():
        if not row.get(f"{kind}_dchi2", 0) >= SIGNAL_DCHI2:
            for k in keys:
                row[k] = row[k + "_lo"] = row[k + "_hi"] = np.nan
    e = der["e"][np.isfinite(der["e"])]
    row["e_at_limit"] = bool(len(e) and np.percentile(e, 16) > E_LIMIT_FLAG)
    ch = chain[nb:]
    row.update(convergence({"log10_P": ch[:, :, 0], "h": ch[:, :, 1], "k": ch[:, :, 2]}, res["acc"]))
    row["best_lnp"] = float(res["lnp"].max())
    return row, der, post, best


def kepler_dbic(model, parts):
    """Delta BIC of a Keplerian fit counting only the data sets with Delta chi^2 >= SIGNAL_DCHI2 (their
    likelihood gain, their amplitudes, their points) plus P, e and the phase. NaN if no data set has one.
    Each data set's error scale is free, so its maximised Gaussian likelihood ratio is n ln(chi2_null /
    chi2_fit) (no term that depends on the units of chi^2)."""
    sig = [k for k, b in model.blocks.items()
           if (b.chi2_base - parts[k]["chi2"]) / max(parts[k]["scale"] ** 2, 1e-12) >= SIGNAL_DCHI2]
    if not sig:
        return float("nan")
    two_dll = sum(model.blocks[k].n * math.log(model.blocks[k].chi2_base / max(parts[k]["chi2"], 1e-300)) for k in sig)
    n = sum(model.blocks[k].n for k in sig)
    return float(two_dll - (3 + sum(DOF[k] for k in sig)) * math.log(n))


def _groups(kind, b, n_chunks=10):
    """Group labels for the concentration test: eclipse times by TESS sector (one sector holds a
    systematic offset or a spot episode together); astrometry and RVs by ten equal-time chunks."""
    if kind == "timing" and "sector" in b.extra and len(np.unique(b.extra["sector"])) > 1:
        return np.asarray(b.extra["sector"])
    t = b.t
    edges = np.linspace(t.min(), t.max(), n_chunks + 1)
    return np.clip(np.searchsorted(edges, t, side="right") - 1, 0, n_chunks - 1)


def signal_concentration(model, parts):
    """How much of each data set's Delta chi^2 comes from one group of points (one TESS sector, one tenth
    of the Gaia time span). A real orbit spreads its signal over many; a few outliers or one shifted sector
    make a spiky, highly eccentric 'orbit' with most of it in one group (Dec 15, 2026: 427 of 774 Keplerian
    fits had e > 0.85). Returns {kind}_top_group_share for data sets with a signal and the largest of
    them, max_group_share."""
    out, top = {}, np.nan
    for kind, b in model.blocks.items():
        d = parts[kind]
        sc2 = max(d["scale"] ** 2, 1e-12)
        if (b.chi2_base - d["chi2"]) / sc2 < SIGNAL_DCHI2:
            continue
        r_model = (b.y - d["A"] @ d["lin"]) / b.err
        gain = (b.resid_w ** 2 - r_model ** 2) / sc2          # per-point Delta chi^2 (base refitted with the orbit)
        g = _groups(kind, b)
        per = np.array([gain[g == u].sum() for u in np.unique(g)])
        tot = per[per > 0].sum()
        share = float(per.max() / tot) if tot > 0 and len(per) > 1 else 1.0
        out[f"{kind}_top_group_share"] = share
        top = share if not np.isfinite(top) else max(top, share)
    out["max_group_share"] = top
    return out


# ------------------------------------------------------------------ simulation (tests, injection)

def simulate(t_timing, t_ast, psi, f_al, t_rv, P1, t0, p, parallax=10.0, sig_t_s=20.0, sig_ast=0.1, sig_rv=1.0,
             k1_inner=50.0, rv_star="eb", seed=0):
    """Synthetic data sets of one triple (p: P, e, w, tp, i, Omega (radians), M12, M3, beta), with the
    models of this module. Returns (timing dict, obs dict, rv dict)."""
    rng = np.random.default_rng(seed)
    M = p["M12"] + p["M3"]
    a12 = float(a_out_au(p["P"], M)) * p["M3"] / M
    s = 1 - p["beta"] * M / p["M3"]
    A, B, F, G, C, H = thiele_innes_unit(p["w"], p["Omega"], p["i"])
    E = np.round((np.asarray(t_timing) - t0) / P1)
    T = t0 + P1 * E
    X, Y = orbit_shapes(T, p["P"], p["tp"], p["e"])
    T = T + a12 * (C * X + H * Y) * C_AU_S / DAY_S + rng.normal(0, sig_t_s / DAY_S, len(T))
    timing = dict(E=E, T=T, err=np.full(len(T), sig_t_s / DAY_S), kind=np.full(len(T), "primary"))
    obs = None
    if t_ast is not None:
        X, Y = orbit_shapes(t_ast, p["P"], p["tp"], p["e"])
        sp, cp = np.sin(psi), np.cos(psi)
        ty = (np.asarray(t_ast) - 389.0) / 365.25
        w = (0.3 * sp - 0.2 * cp + parallax * f_al + 2.0 * sp * ty - 1.0 * cp * ty
             + parallax * s * a12 * (sp * (B * X + G * Y) + cp * (A * X + F * Y)) + rng.normal(0, sig_ast, len(sp)))
        obs = dict(btjd=np.asarray(t_ast, float), t_years=ty, psi=psi, f_al=f_al, w=w, w_err=np.full(len(w), sig_ast))
    rv = None
    if t_rv is not None:
        X, Y, Xd, Yd = orbit_shapes(t_rv, p["P"], p["tp"], p["e"], derivative=True)
        v12 = a12 * (C * Xd + H * Yd) * KMS_PER_AU_D
        v = v12 if rv_star == "eb" else -(p["M12"] / p["M3"]) * v12
        inner = -k1_inner * np.sin(2 * np.pi * (np.asarray(t_rv) - t0) / P1) if rv_star == "eb" else 0.0
        rv = dict(t=np.asarray(t_rv, float), rv=12.0 + inner + v + rng.normal(0, sig_rv, len(t_rv)),
                  err=np.full(len(t_rv), sig_rv))
    return timing, obs, rv
