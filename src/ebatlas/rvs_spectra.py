"""Gaia DR4 RVS epoch spectra: reading, and orbit-constrained velocity fits with the TESS ephemeris.

The table (gaiadr4 rvs_epoch_spectrum; data/<name>/mirror/rvs_epoch_spectrum.parquet after the
mirror import) has one row per transit: source_id, transit_id, flux and flux_error (961 values),
obs_time_rv (barycentric, TCB, Gaia time = JD - 2455197.5), combined_ccds, deblended_ccds,
combined_ccd_in_index, index, normalisation_method, is_contaminated. It carries no wavelengths.
Read from the first M&M sample (Dec 11, 2026), not from Gaia's documentation:
  - the grid is 846-870 nm in steps of 0.025 nm (961 points; vacuum): the Ca II triplet falls at
    850.03, 854.44 and 866.45 nm on it. `LAMBDA_NM`; check it against the DR4 data model.
  - the spectra are in the observed frame (not shifted to rest): velocities from leave-one-out
    templates follow the TESS orbital phase, with the RV1 = gamma - K1 sin(2 pi phase) sign.
  - fluxes are normalised to ~1 (normalisation_method 3 in the sample).

Why fit all transits at once: an M&M transit spectrum has S/N ~ 4 per pixel at G = 13.8 (less
for the fainter majority), too little for a velocity per transit. With P and the eclipse time
fixed by TESS, every transit's orbital phase is known, so one fit over all of them needs only the
semi-amplitudes. The stars' spectra are not assumed: they are solved from the data at each trial
(K1, K2), in Fourier space where a velocity shift is a phase ramp (spectral disentangling as in
Hadrava's KOREL), on a log-wavelength grid. Three models:
  - single-lined: one spectrum moving with K (blended twin lines give a K between the stars');
  - shared shape: star 2 = alpha x star 1's spectrum (same lines, fainter), K1, K2, alpha;
  - two free spectra: K1, K2 (more freedom: needs much more S/N).
Models are compared by leave-one-out cross-validation: each transit is predicted from the spectra
solved without it, so a model that only fits noise loses (in-sample chi2 always favours more
freedom). Transits inside the TESS eclipses are left out. Circular orbits only (fine for the
short-period M&Ms; eccentric ones need e and omega added to `phases`).

Numpy only (pyarrow to read).
"""
from __future__ import annotations

import numpy as np

C_KMS = 299792.458
LAMBDA_NM = np.linspace(846.0, 870.0, 961)          # inferred; see the module docstring
CA_TRIPLET_VAC_NM = (850.035, 854.444, 866.452)


# ---------------------------------------------------------------------------------------- reading
def read_epoch_spectra(path, ids=None, columns=None):
    """{source_id: dict(transit_id, btjd, flux (n, 961), flux_err, combined_ccds, deblended_ccds,
    is_contaminated)} from an rvs_epoch_spectrum parquet file. `ids` limits the sources read."""
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    from .ephemeris import gaia_time_to_btjd

    cols = columns or ["source_id", "transit_id", "flux", "flux_error", "obs_time_rv", "combined_ccds",
                       "deblended_ccds", "is_contaminated"]
    if ids is not None:
        want = pa.array(sorted(int(i) for i in ids), pa.int64())
        t = pq.read_table(path, columns=cols, filters=[("source_id", "in", want.to_pylist())])
        t = t.filter(pc.is_in(t["source_id"], value_set=want))
    else:
        t = pq.read_table(path, columns=cols)
    if t.num_rows == 0:
        return {}
    sid = np.asarray(t["source_id"].to_numpy(zero_copy_only=False), np.int64)

    def stack(name):
        col = t[name].combine_chunks()
        lens = np.asarray(pc.list_value_length(col).to_numpy(zero_copy_only=False))
        n = int(np.max(lens))
        if np.all(lens == n):
            return np.asarray(pc.list_flatten(col).to_numpy(zero_copy_only=False), float).reshape(-1, n)
        out = np.full((len(col), n), np.nan)
        for i, v in enumerate(col.to_pylist()):
            if v:
                out[i, :len(v)] = v
        return out

    flux, err = stack("flux"), stack("flux_error")
    if flux.shape[1] != LAMBDA_NM.size:
        raise ValueError(f"spectra have {flux.shape[1]} pixels, LAMBDA_NM {LAMBDA_NM.size}: check the grid")
    btjd = gaia_time_to_btjd(np.asarray(t["obs_time_rv"].to_numpy(zero_copy_only=False), float))
    other = {c: np.asarray(t[c].to_numpy(zero_copy_only=False)) for c in cols
             if c not in ("source_id", "flux", "flux_error", "obs_time_rv")}
    out = {}
    for s in np.unique(sid):
        k = np.where(sid == s)[0]
        k = k[np.argsort(btjd[k])]
        out[int(s)] = dict(btjd=btjd[k], flux=flux[k], flux_err=err[k], **{c: v[k] for c, v in other.items()})
    return out


def phases(btjd, period, t0):
    """Orbital phase in [0, 1), 0 at primary eclipse."""
    return np.mod((np.asarray(btjd, float) - t0) / period, 1.0)


def eclipse_mask(phase, primary_width, secondary_phase=0.5, secondary_width=None, scale=0.6):
    """True for transits inside either eclipse (half-width = scale x width, widths in phase)."""
    pw = primary_width if np.isfinite(primary_width) and primary_width > 0 else 0.05
    sw = secondary_width if secondary_width is not None and np.isfinite(secondary_width) and secondary_width > 0 else pw
    sp = secondary_phase if np.isfinite(secondary_phase) else 0.5
    d1 = np.abs((phase + 0.5) % 1 - 0.5)
    d2 = np.abs((phase - sp + 0.5) % 1 - 0.5)
    return (d1 < scale * pw) | (d2 < scale * sw)


# ------------------------------------------------------------------------------------ the model
class OrbitFit:
    """Leave-one-out fits of one source's transit spectra with known orbital phases.

    flux, err: (n, 961) on LAMBDA_NM; phase: (n,). After resampling once to a uniform log-lambda
    grid (identical for every transit, so no velocity-dependent smoothing), velocity shifts are
    exact phase ramps in Fourier space and the component spectra have closed-form solutions."""

    def __init__(self, flux, err, phase, n_log=1024, lam=LAMBDA_NM, edge_nm=0.3, taper=24):
        f = np.asarray(flux, float); e = np.asarray(err, float)
        good = np.isfinite(f) & np.isfinite(e) & (e > 0)
        w = np.where(good, 1.0 / np.where(good, e, 1.0) ** 2, 0.0)
        f = np.where(good, f, 1.0)
        self.N = n_log
        ll = np.linspace(np.log(lam[0] + edge_nm), np.log(lam[-1] - edge_nm), n_log)
        self.dv = C_KMS * (ll[1] - ll[0])                         # km/s per log pixel
        x = np.log(lam)
        tap = np.ones(n_log)
        tap[:taper] = 0.5 - 0.5 * np.cos(np.pi * np.arange(taper) / taper)
        tap[-taper:] = tap[:taper][::-1]
        self.Y = np.array([np.interp(ll, x, fi) - 1.0 for fi in f])
        self.W = np.array([np.interp(ll, x, wi) for wi in w]) * tap
        self.wj = np.array([np.median(wi[wi > 0]) if np.any(wi > 0) else 0.0 for wi in self.W])
        self.M = 2 * n_log
        k = np.fft.rfftfreq(self.M)
        self.om = 2 * np.pi * k / self.dv
        self.Yf = np.fft.rfft(np.c_[self.Y * tap, np.zeros((len(f), self.M - n_log))], axis=1)
        self.phase = np.asarray(phase, float)
        self.n = len(f)

    def _ramp(self, v):
        return np.exp(-1j * np.outer(v, self.om))

    def predict(self, K1, K2=0.0, alpha=0.0, dphase=0.0, ridge=1e-6, loo=True):
        """Each transit's model spectrum (minus 1) from component spectra solved without it (loo)
        or with it. alpha=None: two free component spectra; else star 2 = alpha x star 1."""
        s = np.sin(2 * np.pi * (self.phase + dphase))
        e1, e2 = self._ramp(-K1 * s), self._ramp(K2 * s)
        W = self.wj[:, None]

        def sums(x):
            tot = x.sum(0)
            return tot - x if loo else np.broadcast_to(tot, x.shape)

        if alpha is not None:
            H = e1 + alpha * e2
            A = sums(W * np.conj(H) * self.Yf) / (sums(W * np.abs(H) ** 2) + ridge)
            P = H * A
        else:
            S11 = sums(W * np.abs(e1) ** 2) + ridge
            S22 = sums(W * np.abs(e2) ** 2) + ridge
            S12 = sums(W * np.conj(e1) * e2)
            B1 = sums(W * np.conj(e1) * self.Yf)
            B2 = sums(W * np.conj(e2) * self.Yf)
            det = S11 * S22 - np.abs(S12) ** 2
            A = (S22 * B1 - S12 * B2) / det
            B = (S11 * B2 - np.conj(S12) * B1) / det
            A[:, 0] = B1[:, 0] / S11[:, 0]                         # the mean level is degenerate: star 1's
            B[:, 0] = 0.0
            P = e1 * A + e2 * B
        return np.fft.irfft(P, self.M, axis=1)[:, :self.N]

    def chi2(self, K1, K2=0.0, alpha=0.0, dphase=0.0, loo=True):
        """Sum over transits of the weighted residual, each model with a free offset and scale."""
        m = self.predict(K1, K2, alpha, dphase, loo=loo)
        w, y = np.clip(self.W, 0, None), self.Y
        s0, s1, s2 = w.sum(1), (w * m).sum(1), (w * m * m).sum(1)
        sy, sym, syy = (w * y).sum(1), (w * y * m).sum(1), (w * y * y).sum(1)
        det = s0 * s2 - s1 ** 2
        ok = det > 1e-12 * np.maximum(s0 * s2, 1e-300)
        c0 = np.where(ok, (s2 * sy - s1 * sym) / np.where(ok, det, 1), sy / np.maximum(s0, 1e-300))
        c1 = np.where(ok, (s0 * sym - s1 * sy) / np.where(ok, det, 1), 0.0)
        return float(np.sum(syy - c0 * sy - c1 * sym))

    def subset(self, keep):
        new = object.__new__(OrbitFit)
        new.__dict__.update(self.__dict__)
        for a in ("Y", "W", "wj", "Yf", "phase"):
            setattr(new, a, getattr(self, a)[keep])
        new.n = int(np.sum(keep))
        return new


# ------------------------------------------------------------------------------------- the tests
def sb1_scan(fit, K=np.arange(0.0, 201.0, 2.0)):
    """Single-lined leave-one-out chi2 against K: best K and the detection dchi2 (K=0 minus best)."""
    c = np.array([fit.chi2(k) for k in K])
    i = int(np.argmin(c))
    return dict(k_sb1=float(K[i]), dchi2_detect=float(c[np.argmin(np.abs(K))] - c[i]), profile=c - c[i], K=K,
                chi2_sb1=float(c[i]))


def phase_scan(fit, K=np.arange(0.0, 201.0, 4.0), dphase=np.arange(-0.5, 0.5, 0.02)):
    """Best phase offset of the single-lined fit: about 0 if the TESS ephemeris holds at Gaia's epochs."""
    best = []
    for d in dphase:
        c = [fit.chi2(k, dphase=d) for k in K]
        best.append((min(c), d, K[int(np.argmin(c))]))
    c0 = np.array([b[0] for b in best])
    j = int(np.argmin(c0))
    return dict(dphase_best=float(best[j][1]), k_at_best=float(best[j][2]), dchi2_phase0=float(
        c0[np.argmin(np.abs(dphase))] - c0[j]), profile=c0 - c0[j], dphase=dphase)


def jackknife_k(fit, K=np.arange(0.0, 201.0, 2.0)):
    """Jackknife error of the single-lined K (drop one transit at a time)."""
    ks = []
    for i in range(fit.n):
        keep = np.ones(fit.n, bool); keep[i] = False
        sub = fit.subset(keep)
        ks.append(K[int(np.argmin([sub.chi2(k) for k in K]))])
    ks = np.asarray(ks, float)
    n = len(ks)
    return float(np.sqrt((n - 1) / n * np.sum((ks - ks.mean()) ** 2)))


def sb2_scan(fit, K1=np.arange(20.0, 201.0, 6.0), K2=np.arange(20.0, 241.0, 6.0), alphas=(0.25, 0.5, 0.75, 1.0, None)):
    """Double-lined leave-one-out chi2 on a K1-K2 grid for each light model. Returns the best per
    model and overall, with dchi2 against the single-lined best (negative = double-lined better)."""
    out = {}
    for a in alphas:
        g = np.array([[fit.chi2(x, y, a) for y in K2] for x in K1])
        i, j = np.unravel_index(int(np.argmin(g)), g.shape)
        out["free" if a is None else f"{a:g}"] = dict(k1=float(K1[i]), k2=float(K2[j]), chi2=float(g.min()), grid=g)
    best = min(out, key=lambda m: out[m]["chi2"])
    return dict(models=out, best_model=best, K1=K1, K2=K2)


def chi2_at(fit, K1, K2, alphas=(0.25, 0.5, 0.75, 1.0)):
    """Smallest leave-one-out chi2 over the shared-shape light ratios at given semi-amplitudes
    (e.g. those the catalog masses predict)."""
    return float(min(fit.chi2(K1, K2, a) for a in alphas))
