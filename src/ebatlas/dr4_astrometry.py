"""Gaia DR4 epoch astrometry (DataLink retrieval type EPOCH_ASTROMETRY).

Written against the DR4 draft data model (CU9, section 3.1) and a
DR4_RC3 pre-release VOTable. Key facts, each checked on that sample:

* One row per (source_id, transit_id); per-CCD quantities are length-10
  arrays indexed SM=0, AF1=1, ..., AF9=9.
* obs_time_tcb: int64 nanoseconds since J2010.0 (TCB) **at Gaia**, per CCD.
  J2010.0 = JD 2455197.5, i.e. the same origin as DR3 "Gaia time".
* obs_time_bary_corr: TCB(barycentre) - TCB(Gaia) in ns, for AF4.
  On the sample it matches astropy's Roemer delay to <4.4 s (Gaia vs
  geocentre), confirming its meaning. ~10% of values are NaN; we fill
  those with the geocentric estimate and flag them.
* The VOTable TIMESYS element claims refposition="BARYCENTER". That
  conflicts with the data model text; we follow the data model.
* centroid_pos_ac is empty in DR4 (1-D astrometry only).
* centroid_pos_al has rare gross outliers (data-model known issue);
  use used_by_agis_al and a robust clip.
* SM centroid errors are underestimated (data model); AF-only by default.

Two reductions of the CCD-level data, both returning the same columns (source_id, transit_id,
t_years, w, w_err, psi, f_al; the per-transit one adds btjd, w_err_formal, n_ccd):

transit_observations (default for every fit since Dec 12, 2026)
    One along-scan position per field-of-view transit, with the cuts of the Gaia DR4 astrometric
    orbit catalog (El-Badry et al., in prep.; the recipe of gaiamock.dr4.epochs, which is MIT-licensed
    source; reimplemented here, vectorised, with no gaiamock dependency):
      1. transits flagged blended or multipeak are rejected (a missing value rejects too);
      2. only AF CCDs that AGIS used along scan (used_by_agis_al), at least 3;
      3. CCDs with invalid values or with ccd_proc_flags & 0x50 (bits 4 and 6) are dropped, at
         least 3 must remain; for G < 6 (gate4=True) the gate-4 flag values the DPAC NSS run accepts
         (832 on AF2-AF9, 9024 or 9040 on AF1) are cleared first;
      4. CCDs more than 5 sigma (their own formal error) from the transit median are dropped, at
         least 3 must remain;
      5. inverse-variance means of position, time and scan angle (circular mean); the formal error
         is 1 / sqrt(sum 1/sigma^2), then multiplied by k(G, BP-RP), the DR4 error scale
         (gaiamock.dr4.k_for_fit, used only if gaiamock is installed: `epoch_error_scale`).
    Differences from the catalog: a missing obs_time_bary_corr is filled with the geocentric
    estimate (good to ~5 s, flagged) instead of rejecting the transit, and a cut whose column is
    absent from the table (e.g. a synthetic file without blended/multipeak) is skipped and listed in
    meta['cuts_skipped']. Times are barycentric (t_years: years since J2016.0, TCB; btjd: BTJD, TDB).
    Why per transit: the 8-9 CCDs of one transit share the attitude, so their errors are correlated;
    fitting them as independent points overstates every Delta chi^2 and understates parameter errors.

al_observations (level 'ccd', the behaviour before Dec 12, 2026)
    One row per usable AF CCD, times at Gaia (not barycentric), no transit flags.
"""
from __future__ import annotations

import warnings
from collections import Counter

import numpy as np
from astropy.table import Table

from .ephemeris import BTJD_OFFSET, GAIA_TIME_OFFSET

NS_PER_DAY = 86400e9
AF4 = 4
J2016_GAIA_DAYS = 2457389.0 - GAIA_TIME_OFFSET     # J2016.0 in Gaia time (days since J2010.0)

# the DR4 orbit catalog's per-transit recipe (gaiamock.dr4.epochs, recipe epoch-cuts-20261117-0x50)
CCD_VETO_MASK = 0x50
GATE4_G_MAX = 6.0
GATE4_FLAGS_AF1 = (9024, 9040)
GATE4_FLAGS_AF = (832,)
MIN_CCD = 3
CLIP_SIGMA = 5.0
TRANSIT_REASONS = {
    "accepted": "kept",
    "blended": "flagged blended",
    "multipeak": "flagged multipeak",
    "blended_and_multipeak": "flagged blended and multipeak",
    "fewer_than_3_agis_af": "fewer than 3 AF CCDs used by AGIS",
    "unknown_epoch_flag": "blended or multipeak flag missing",
    "invalid_epoch_geometry": "no parallax factor (or no barycentric correction and no position to estimate it)",
    "fewer_than_3_after_flags": "fewer than 3 valid CCDs without ccd_proc_flags bits 4 or 6",
    "fewer_than_3_after_clip": "fewer than 3 CCDs within 5 sigma of the transit median",
}
LEVELS = ("transit", "ccd")


def decode_transit_id(transit_id):
    """Decode transit_id bit fields (data model 3.1)."""
    tid = np.asarray(transit_id, dtype=np.int64)
    return {
        "obmt_ns": 204800 * ((tid >> 17) & 0x000003FFFFFFFFFF),
        "fov": 1 + ((tid >> 15) & 0x03),          # 1 preceding, 2 following
        "ccd_row": (tid >> 12) & 0x07,
        "ac_pixel_af1": tid & 0x0FFF,
    }


def _stack(col, dtype=float, width=10):
    """Turn a column of variable-length arrays into an (N, width) array."""
    out = np.full((len(col), width), np.nan if dtype is float else 0, dtype=dtype)
    for i, v in enumerate(col):
        a = np.ma.filled(np.ma.asarray(v), np.nan if dtype is float else 0).astype(dtype)
        out[i, : min(width, a.size)] = a[:width]
    return out


def read_epoch_astrometry(src):
    """Read a DR4 EPOCH_ASTROMETRY VOTable (path or astropy Table)."""
    if isinstance(src, Table):
        return src
    from astropy.io.votable import parse
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return parse(src).get_first_table().to_table()


def geocentric_bary_corr_s(t_gaia_days, ra, dec):
    """Approximate TCB(bary) - TCB(Gaia) [s] using the geocentre (good to ~5 s)."""
    import astropy.units as u
    from astropy.coordinates import EarthLocation, SkyCoord
    from astropy.time import Time

    t = Time(np.full(np.shape(t_gaia_days), GAIA_TIME_OFFSET), t_gaia_days, format="jd", scale="tcb")
    geo = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)
    c = SkyCoord(np.asarray(ra) * u.deg, np.asarray(dec) * u.deg)
    return t.light_travel_time(c, kind="barycentric", location=geo).to_value(u.s)


def transit_times(tab):
    """Per-transit barycentric times at AF4.

    Returns Table(source_id, transit_id, fov, t_gaia_bary, btjd, bary_corr_s, bary_corr_estimated)
    where t_gaia_bary is days since J2010.0 TCB at the barycentre (= DR3-style Gaia time).
    """
    from .ephemeris import gaia_time_to_btjd

    ns = _stack(tab["obs_time_tcb"], dtype=np.int64)[:, AF4]
    t_at_gaia = ns / NS_PER_DAY
    bc = np.ma.filled(np.ma.asarray(tab["obs_time_bary_corr"]).astype(float), np.nan) / 1e9
    est = ~np.isfinite(bc)
    if est.any():
        bc[est] = geocentric_bary_corr_s(t_at_gaia[est], np.asarray(tab["ra0"])[est],
                                         np.asarray(tab["dec0"])[est])
    t_bary = t_at_gaia + bc / 86400.0
    out = Table()
    out["source_id"] = np.asarray(tab["source_id"])
    out["transit_id"] = np.asarray(tab["transit_id"])
    out["fov"] = decode_transit_id(tab["transit_id"])["fov"]
    out["t_gaia_bary"] = t_bary
    out["btjd"] = gaia_time_to_btjd(t_bary)
    out["bary_corr_s"] = bc
    out["bary_corr_estimated"] = est
    return out


def al_observations(tab, ccds=range(1, 10), only_used=True, max_abs_w_mas=1e5, include_excess_noise=True):
    """Flatten to one row per usable AF CCD observation.

    Columns: source_id, transit_id, t_years (TCB at Gaia, years since J2016.0
    for conditioning), w (mas), w_err (mas, incl. source excess noise),
    psi (rad), f_al (parallax factor AL).

    include_excess_noise=False drops agis_source_excess_noise from the
    weights, so that unmodelled motion (e.g. orbital wobble) raises the UWE
    instead of being absorbed. Use this for binarity diagnostics.
    """
    ccds = list(ccds)
    t_ns = _stack(tab["obs_time_tcb"], dtype=np.int64)[:, ccds]
    w = _stack(tab["centroid_pos_al"])[:, ccds]
    werr = _stack(tab["centroid_pos_error_al"])[:, ccds]
    psi = np.deg2rad(_stack(tab["scan_pos_angle"])[:, ccds])
    used = _stack(tab["used_by_agis_al"], dtype=bool)[:, ccds]
    exc = np.nan_to_num(np.ma.filled(np.ma.asarray(tab["agis_source_excess_noise"]).astype(float), 0.0))
    if not include_excess_noise:
        # Without the source excess noise, misfit from binarity/blending shows up in UWE.
        exc = np.zeros_like(exc)
    f_al = np.ma.filled(np.ma.asarray(tab["parallax_factor_al"]).astype(float), np.nan)

    n, k = w.shape
    rep = lambda a: np.repeat(np.asarray(a), k)
    ok = np.isfinite(w) & np.isfinite(werr) & (np.abs(w) < max_abs_w_mas)
    if only_used:
        ok &= used
    ok = ok.ravel()
    out = Table()
    out["source_id"] = rep(tab["source_id"])[ok]
    out["transit_id"] = rep(tab["transit_id"])[ok]
    out["t_years"] = ((t_ns.ravel() / NS_PER_DAY) - J2016_GAIA_DAYS)[ok] / 365.25
    out["w"] = w.ravel()[ok]
    out["w_err"] = np.hypot(werr.ravel(), rep(exc))[ok]
    out["psi"] = psi.ravel()[ok]
    out["f_al"] = rep(f_al)[ok]
    out.meta["level"] = "ccd"
    return out


# ------------------------------------------------------------------ per-transit reduction

def _column(tab, name):
    """A column by case-insensitive name, or None."""
    for c in tab.colnames:
        if c.lower() == name:
            return tab[c]
    return None


def _tristate(col, n):
    """A per-transit boolean flag as +1 (True), 0 (False), -1 (missing); None if the column is absent."""
    if col is None:
        return None
    mask = np.ma.getmaskarray(col) if np.ma.isMaskedArray(col) else np.zeros(n, bool)
    raw = np.ma.getdata(col)
    out = np.zeros(n, int)
    for i in range(n):
        v = raw[i]
        if mask[i] or v is None or (isinstance(v, float) and not np.isfinite(v)):
            out[i] = -1
        elif isinstance(v, (bytes, str)):
            out[i] = 1 if str(v).strip().lower() in ("true", "1", "t") else 0
        else:
            out[i] = 1 if bool(v) else 0
    return out


def _scalar_column(col, n):
    if col is None:
        return np.full(n, np.nan)
    return np.ma.filled(np.ma.asarray(col).astype(float), np.nan)


def epoch_error_scale(phot_g_mean_mag, bp_rp):
    """(k, note): the factor that the formal DR4 per-transit errors must be multiplied by, from
    gaiamock.dr4.k_for_fit (measured on DR4 itself, as used for the orbit catalog), if gaiamock is
    installed (`pip install gaiamock`); otherwise k = 1 and every fit scales its errors itself."""
    try:
        from gaiamock.dr4 import k_for_fit
    except Exception:
        return 1.0, "k = 1 (gaiamock not installed)"
    try:
        k, origin = k_for_fit(float(phot_g_mean_mag), float(bp_rp))
        return float(k), f"gaiamock k_for_fit, k_origin {int(origin)}"
    except Exception as ex:                               # e.g. G missing
        return 1.0, f"k = 1 (k_for_fit failed: {type(ex).__name__})"


def transit_observations(tab, k=1.0, gate4=False, clip=CLIP_SIGMA, min_ccd=MIN_CCD):
    """CCD-level epoch astrometry (one row per transit, length-10 per-CCD arrays) -> one along-scan
    position per transit, with the DR4 orbit catalog's cuts (see the module docstring).

    k multiplies the formal errors (w_err = k * w_err_formal). Returns a Table sorted by time with
    source_id, transit_id, t_years (barycentric, years since J2016.0 TCB), btjd, w, w_err,
    w_err_formal, psi (rad), f_al, n_ccd, bary_estimated; meta: level, reasons (Counter of every
    unique transit's outcome), n_clipped_ccds, k, cuts_skipped, recipe."""
    from .ephemeris import gaia_time_to_btjd
    n_all = len(tab)
    meta = dict(level="transit", reasons=Counter(), n_clipped_ccds=0, k=float(k), cuts_skipped=[],
                recipe="DR4 orbit catalog (epoch-cuts-20261117-0x50)" + (" + gate-4 rule" if gate4 else ""))
    empty = Table({c: np.array([], float) for c in ("t_years", "btjd", "w", "w_err", "w_err_formal", "psi", "f_al")})
    empty["source_id"] = np.array([], np.int64); empty["transit_id"] = np.array([], np.int64)
    empty["n_ccd"] = np.array([], int); empty["bary_estimated"] = np.array([], bool)
    empty.meta.update(meta)
    if not n_all:
        return empty
    tid_all = np.asarray(tab["transit_id"]).astype(np.int64)
    sid_all = np.asarray(tab["source_id"]).astype(np.int64)
    # duplicate rows of the same transit (same source) are read once
    _, first = np.unique(np.column_stack([sid_all, tid_all]), axis=0, return_index=True)
    first = np.sort(first)
    tab = tab[first]
    n = len(tab)
    tid, sid = tid_all[first], sid_all[first]

    y = _stack(tab["centroid_pos_al"])
    e = _stack(tab["centroid_pos_error_al"])
    t_ns = _stack(tab["obs_time_tcb"])
    ang = np.deg2rad(_stack(tab["scan_pos_angle"]))
    used = _stack(_column(tab, "used_by_agis_al")) == 1.0 if _column(tab, "used_by_agis_al") is not None \
        else np.ones((n, 10), bool)
    if _column(tab, "used_by_agis_al") is None:
        meta["cuts_skipped"].append("used_by_agis_al")
    used[:, 0] = False                                          # the sky mapper is never used
    fcol = _column(tab, "ccd_proc_flags")
    if fcol is None:
        flags = np.zeros((n, 10))
        meta["cuts_skipped"].append("ccd_proc_flags")
    else:
        flags = _stack(fcol)
    flags_ok = np.isfinite(flags)
    fl = np.where(flags_ok, flags, 0).astype(np.int64) & 0xFFFF
    if gate4:
        gcol = _column(tab, "gates")
        if gcol is None:
            meta["cuts_skipped"].append("gate-4 rule (no gates column)")
        else:
            gates = _stack(gcol)
            af1 = np.zeros((n, 10), bool); af1[:, 1] = True
            af = np.zeros((n, 10), bool); af[:, 2:] = True
            ok4 = (gates == 4) & ((af1 & np.isin(fl, GATE4_FLAGS_AF1)) | (af & np.isin(fl, GATE4_FLAGS_AF)))
            fl = np.where(ok4, fl & ~CCD_VETO_MASK, fl)
    blended = _tristate(_column(tab, "blended"), n)
    multipeak = _tristate(_column(tab, "multipeak"), n)
    if blended is None:
        meta["cuts_skipped"].append("blended"); blended = np.zeros(n, int)
    if multipeak is None:
        meta["cuts_skipped"].append("multipeak"); multipeak = np.zeros(n, int)
    pf = _scalar_column(_column(tab, "parallax_factor_al"), n)
    bary = _scalar_column(_column(tab, "obs_time_bary_corr"), n) / 1e9          # s
    est = ~np.isfinite(bary)
    ra0, dec0 = _column(tab, "ra0"), _column(tab, "dec0")
    if est.any() and ra0 is not None and dec0 is not None:
        t_af4 = t_ns[:, AF4] / NS_PER_DAY
        m = est & np.isfinite(t_af4)
        if m.any():
            bary[m] = geocentric_bary_corr_s(t_af4[m], _scalar_column(ra0, n)[m], _scalar_column(dec0, n)[m])

    reason = np.full(n, "accepted", dtype=object)
    flagged = (blended == 1) | (multipeak == 1)
    reason[flagged & (blended == 1) & (multipeak == 1)] = "blended_and_multipeak"
    reason[flagged & (blended == 1) & (multipeak != 1)] = "blended"
    reason[flagged & (blended != 1) & (multipeak == 1)] = "multipeak"
    good = used.copy()
    open_ = reason == "accepted"
    r1 = open_ & (good.sum(1) < min_ccd)
    reason[r1] = "fewer_than_3_agis_af"; open_ &= ~r1
    r2 = open_ & ((blended == -1) | (multipeak == -1))
    reason[r2] = "unknown_epoch_flag"; open_ &= ~r2
    r3 = open_ & ~(np.isfinite(pf) & np.isfinite(bary))
    reason[r3] = "invalid_epoch_geometry"; open_ &= ~r3
    good &= np.isfinite(y) & np.isfinite(e) & (e > 0) & np.isfinite(t_ns) & np.isfinite(ang)
    good &= flags_ok & ((fl & CCD_VETO_MASK) == 0)
    r4 = open_ & (good.sum(1) < min_ccd)
    reason[r4] = "fewer_than_3_after_flags"; open_ &= ~r4
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        med = np.nanmedian(np.where(good, y, np.nan), axis=1)
    out_ = good & (np.abs(y - med[:, None]) > clip * e)
    meta["n_clipped_ccds"] = int(out_[open_].sum())
    good &= ~out_
    r5 = open_ & (good.sum(1) < min_ccd)
    reason[r5] = "fewer_than_3_after_clip"; open_ &= ~r5
    meta["reasons"] = Counter(reason.tolist())

    keep = open_
    if not keep.any():
        empty.meta.update(meta)
        return empty
    g = good[keep]
    ee = np.where(g, e[keep], np.inf)
    emin = np.min(ee, axis=1, keepdims=True)
    wgt = np.where(g, (emin / ee) ** 2, 0.0)                     # scaled weights avoid overflow
    wsum = wgt.sum(1)
    wn = wgt / wsum[:, None]
    pos = np.nansum(wn * np.where(g, y[keep], 0.0), axis=1)
    err_formal = emin[:, 0] / np.sqrt(wsum)
    a = np.where(g, ang[keep], 0.0)
    psi = np.arctan2((wn * np.sin(a)).sum(1), (wn * np.cos(a)).sum(1))
    tg = (wn * np.where(g, t_ns[keep], 0.0)).sum(1) / NS_PER_DAY + bary[keep] / 86400.0   # Gaia time, barycentric
    out = Table()
    out["source_id"] = sid[keep]
    out["transit_id"] = tid[keep]
    out["t_years"] = (tg - J2016_GAIA_DAYS) / 365.25
    out["btjd"] = gaia_time_to_btjd(tg)
    out["w"] = pos
    out["w_err"] = err_formal * float(k)
    out["w_err_formal"] = err_formal
    out["psi"] = psi
    out["f_al"] = pf[keep]
    out["n_ccd"] = g.sum(1)
    out["bary_estimated"] = est[keep]
    out = out[np.lexsort((out["transit_id"], out["t_years"]))]
    out.meta.update(meta)
    return out


def observations(tab, level="transit", k=1.0, gate4=False):
    """The along-scan data every fit uses: 'transit' (transit_observations, errors x k; default) or
    'ccd' (al_observations without the source excess noise, the behaviour before Dec 12, 2026)."""
    if level == "ccd":
        return al_observations(tab, include_excess_noise=False)
    if level != "transit":
        raise ValueError(f"level must be one of {LEVELS}")
    return transit_observations(tab, k=k, gate4=gate4)


class EpochAstrometry:
    """The local copy's epoch astrometry (data/<name>/mirror/epoch_astrometry.parquet), read once and
    reduced per source on demand: one along-scan position per transit with the catalog's cuts and
    the DR4 error scale k(G, BP-RP) (level 'transit', the default), or every AF CCD (level 'ccd').

    G and BP-RP for k come from gaia_source.parquet next to the epoch astrometry (or `gaia_source`).
    `reasons` adds up the outcome of every transit served, `k_notes` how k was found per source."""

    def __init__(self, path, level="transit", gaia_source=None, use_k=True):
        from pathlib import Path
        if level not in LEVELS:
            raise ValueError(f"level must be one of {LEVELS}")
        self.level, self.use_k = level, use_k
        self.tab, self.phot = None, {}
        self.reasons, self.k_notes, self.cuts_skipped = Counter(), Counter(), set()
        self.path = path
        if path and Path(path).exists():
            from .gaia_mirror import read_parquet
            self.tab = read_parquet(path)
            self.sid = np.asarray(self.tab["source_id"]).astype(np.int64)
            gs = Path(gaia_source) if gaia_source else Path(path).with_name("gaia_source.parquet")
            if gs.exists():
                try:
                    import pyarrow.parquet as pq
                    names = set(pq.read_schema(gs).names)
                    cols = [c for c in ("source_id", "phot_g_mean_mag", "bp_rp") if c in names]
                    g = read_parquet(gs, columns=cols)
                    gm = _scalar_column(g["phot_g_mean_mag"], len(g)) if "phot_g_mean_mag" in g.colnames \
                        else np.full(len(g), np.nan)
                    br = _scalar_column(g["bp_rp"], len(g)) if "bp_rp" in g.colnames else np.full(len(g), np.nan)
                    self.phot = {int(s): (float(a), float(b)) for s, a, b in
                                 zip(np.asarray(g["source_id"]).astype(np.int64), gm, br)}
                except Exception as ex:                              # k = 1 then; say so
                    self.k_notes[f"gaia_source unreadable ({type(ex).__name__})"] += 1

    @property
    def available(self):
        return self.tab is not None

    def source_ids(self):
        return set() if self.tab is None else set(int(s) for s in np.unique(self.sid))

    def gmag(self, sid):
        return self.phot.get(int(sid), (np.nan, np.nan))[0]

    def obs(self, sid):
        """Along-scan data of one source (None if it has none, or none survive the cuts)."""
        if self.tab is None:
            return None
        rows = self.tab[self.sid == int(sid)]
        if not len(rows):
            return None
        try:
            if self.level == "ccd":
                o = al_observations(rows, include_excess_noise=False)
            else:
                g, c = self.phot.get(int(sid), (np.nan, np.nan))
                k, note = epoch_error_scale(g, c) if self.use_k else (1.0, "k = 1 (--no-k)")
                o = transit_observations(rows, k=k, gate4=bool(np.isfinite(g) and g < GATE4_G_MAX))
                self.reasons.update(o.meta["reasons"])
                self.k_notes[note.split(",")[0]] += 1
                self.cuts_skipped.update(o.meta["cuts_skipped"])
                o.meta["k_note"] = note
        except Exception as ex:                                  # layout surprises: report, don't stop
            print(f"    astrometry for {sid} unreadable: {type(ex).__name__}: {ex}")
            return None
        return o if len(o) else None

    def summary(self):
        """Markdown lines: what the reduction kept and dropped over every source served."""
        if self.tab is None:
            return []
        if self.level == "ccd":
            return ["Epoch astrometry: every AF CCD used by AGIS (level 'ccd'), no transit flags."]
        tot = sum(self.reasons.values())
        L = [f"Epoch astrometry: one along-scan position per transit with the DR4 orbit catalog's cuts "
             f"(level 'transit'); {tot} transits read, {self.reasons.get('accepted', 0)} kept."]
        for k_, n_ in self.reasons.most_common():
            if k_ != "accepted":
                L.append(f"- {TRANSIT_REASONS.get(k_, k_)}: {n_}")
        if self.k_notes:
            L.append("Error scale: " + "; ".join(f"{k_} ({n_} sources)" for k_, n_ in self.k_notes.most_common()))
        if self.cuts_skipped:
            L.append("Cuts skipped because the table has no such column: " + ", ".join(sorted(self.cuts_skipped)))
        return L


# ------------------------------------------------------------------ fits

def fit_five_parameter_al(obs, clip=5.0, n_iter=3):
    """Weighted linear 5-parameter (single-star) fit to AL data for ONE source.

    Model: w = sin(psi) * (da* + mua* t) + cos(psi) * (dd + mud t) + plx * f_al
    (data model: sin/cos of the scan angle are dw/dalpha*, dw/ddec.)
    Returns dict with params [mas, mas/yr], uwe (sqrt of reduced chi^2),
    n_obs, n_transits, and per-observation residuals.
    """
    s, c, t = np.sin(obs["psi"]), np.cos(obs["psi"]), np.asarray(obs["t_years"])
    A = np.column_stack([s, c, np.asarray(obs["f_al"]), s * t, c * t])
    y = np.asarray(obs["w"], float); e = np.asarray(obs["w_err"], float)
    keep = np.isfinite(y) & np.isfinite(e) & (e > 0) & np.all(np.isfinite(A), axis=1)
    for _ in range(n_iter):
        Aw, yw = A[keep] / e[keep, None], y[keep] / e[keep]
        p, *_ = np.linalg.lstsq(Aw, yw, rcond=None)
        r = (y - A @ p) / e
        mad = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep])))
        new = keep & (np.abs(r) < clip * max(mad, 1.0))
        if new.sum() == keep.sum():
            break
        keep = new
    dof = keep.sum() - 5
    chi2 = float(np.sum(r[keep] ** 2))
    cov = np.linalg.inv(Aw.T @ Aw)
    names = ["ra_offset", "dec_offset", "parallax", "pmra", "pmdec"]
    return {
        "params": dict(zip(names, p)), "errors": dict(zip(names, np.sqrt(np.diag(cov)))),
        "uwe": float(np.sqrt(chi2 / dof)) if dof > 0 else np.nan,
        "n_obs": int(keep.sum()), "n_clipped": int((~keep).sum()),
        "n_transits": int(len(np.unique(np.asarray(obs["transit_id"])[keep]))),
        "residuals": y - A @ p, "keep": keep,
    }


def _design(obs, period_days=None, e=0.0):
    s, c, t = np.sin(obs["psi"]), np.cos(obs["psi"]), np.asarray(obs["t_years"])
    cols = [s, c, np.asarray(obs["f_al"]), s * t, c * t]
    if period_days is not None:
        if e != 0.0:
            raise NotImplementedError("Eccentric orbits: scan e and T as nonlinear parameters.")
        ph = 2 * np.pi * t * 365.25 / period_days
        X, Y = np.cos(ph), np.sin(ph)
        # Thiele-Innes (circular): dra* = B X + G Y, ddec = A X + F Y
        cols += [s * X, s * Y, c * X, c * Y]
    return np.column_stack(cols)


def astrometric_periodogram(obs, periods_days):
    """Delta-chi^2 of a 9-parameter (5 + circular Thiele-Innes) fit vs the 5-parameter fit.

    Linear at fixed period, so it is fast and avoids the projection
    problems of running Lomb-Scargle on 1-D AL residuals. Returns
    (delta_chi2 array, chi2_5p). Peaks are candidates, not detections:
    check against Gaia scanning-law aliases (~63 d precession, 1 yr) and
    the DR4 NSS tables.
    """
    y = np.asarray(obs["w"], float); e = np.asarray(obs["w_err"], float)
    def chi2(A):
        Aw = A / e[:, None]
        p, *_ = np.linalg.lstsq(Aw, y / e, rcond=None)
        return float(np.sum(((y - A @ p) / e) ** 2)), p
    c5, _ = chi2(_design(obs))
    dchi = np.array([c5 - chi2(_design(obs, P))[0] for P in periods_days])
    return dchi, c5


def photocentre_orbit_fit(obs, period_days):
    """Best 9-parameter circular-orbit fit at a fixed period. Returns dict incl. semi-major axis (mas)."""
    y = np.asarray(obs["w"], float); e = np.asarray(obs["w_err"], float)
    A = _design(obs, period_days)
    p, *_ = np.linalg.lstsq(A / e[:, None], y / e, rcond=None)
    B, G, A_, F = p[5], p[6], p[7], p[8]
    # For a circular orbit, X/Y amplitudes give the semi-major axis: a^2 = (A^2+B^2+F^2+G^2)/2 * (1 + ...);
    # report the rms photocentre amplitude, which equals a for face-on and is bounded by a otherwise.
    amp = np.sqrt((A_**2 + B**2 + F**2 + G**2) / 2)
    dof = len(y) - 9
    return {"params": p, "rms_photocentre_amp_mas": float(amp),
            "uwe": float(np.sqrt(np.sum(((y - A @ p) / e) ** 2) / dof)), "model": A @ p}


def _kepler_XY(t_years, P_days, e, T0_phase):
    M = 2 * np.pi * (np.asarray(t_years) * 365.25 / P_days - T0_phase)
    E = M.copy()
    for _ in range(40):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e**2) * np.sin(E)


def orbit_grid_fit(obs, periods_days, eccs=(0.0, 0.2, 0.4, 0.6, 0.8), n_t0=24):
    """Brute-force (P, e, T0) grid with linear Thiele-Innes constants at each node.

    Returns the best node as a dict (period, e, t0_phase, uwe, chi2, model).
    Coarse by design: use it to seed a proper nonlinear fit, and treat
    periods longer than the ~5.5-yr DR4 baseline as poorly constrained.
    """
    y = np.asarray(obs["w"], float); err = np.asarray(obs["w_err"], float)
    s, c = np.sin(obs["psi"]), np.cos(obs["psi"])
    base = _design(obs)
    best = {"chi2": np.inf}
    for P in periods_days:
        for e in eccs:
            for T0 in np.linspace(0, 1, n_t0, endpoint=False):
                X, Y = _kepler_XY(obs["t_years"], P, e, T0)
                A = np.column_stack([base, s * X, s * Y, c * X, c * Y])
                p, *_ = np.linalg.lstsq(A / err[:, None], y / err, rcond=None)
                chi2 = float(np.sum(((y - A @ p) / err) ** 2))
                if chi2 < best["chi2"]:
                    best = {"chi2": chi2, "period": float(P), "e": float(e), "t0_phase": float(T0),
                            "params": p, "model": A @ p}
    best["uwe"] = float(np.sqrt(best["chi2"] / (len(y) - 9)))
    return best


def fetch_dr4_epoch_astrometry(source_ids, data_release="Gaia DR4", chunk=500,
                               structures=("DATAMODEL_GAIA", "DATAMODEL_STANDARD")):
    """DataLink fetch (EPOCH_ASTROMETRY). The reader follows the DATAMODEL_GAIA layout
    documented in the draft data model. TODO(relay): confirm data_release on release day."""
    from astropy.table import vstack
    from . import datalink

    out = []
    ids = [int(s) for s in source_ids]
    for i in range(0, len(ids), chunk):
        res, _ = datalink.load(ids[i:i + chunk], "EPOCH_ASTROMETRY", data_release, structures=structures)
        out += [t for _k, t in datalink.iter_tables(res)]
    return vstack(out) if out else Table()
