"""Atlas pages: Gaia epochs phase-folded on the TESS ephemeris."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from .ephemeris import _wrap
from astropy.time import Time

BAND_STYLE = {"G": dict(color="dodgerblue", ms=6, zorder=5),
              "BP": dict(color="forestgreen", ms=4, zorder=4),
              "RP": dict(color="firebrick", ms=4, zorder=4)}


def _oot_mask(ephem, t):
    """Points safely out of eclipse (or all points if widths unknown)."""
    m = np.ones(len(t), bool)
    if ephem.primary_width:
        m &= ~ephem.in_primary(t, "possible")
    if ephem.secondary_width:
        m &= ~ephem.in_secondary(t, "possible")
    return m if m.sum() >= 5 else np.ones(len(t), bool)


# Normalised fluxes above this are treated as rejected. Eclipses only remove light, so a
# point at twice the median cannot be eclipse signal; such points are usually BP/RP
# contamination or failed photometry that slipped past the pipeline flags.
MAX_NORM_FLUX = 2.0
# Normalised fluxes below this are failed measurements (an eclipse never removes ~all the light
# of a source Gaia detected); treated as rejected like the bright ones.
MIN_NORM_FLUX = 0.02


def normalize_band(ephem, tab, band, max_norm=MAX_NORM_FLUX):
    """Normalised (t, flux, err, rejected) for one band.

    Flux is divided by the median of non-rejected points outside eclipse (all
    non-rejected points when eclipse widths are unknown or cover most of the orbit).
    Points brighter than `max_norm` or fainter than MIN_NORM_FLUX after normalising are
    added to `rejected`.
    """
    sel = (tab["band"] == band) & np.isfinite(tab["flux"])
    t = np.asarray(tab["btjd"][sel]); f = np.asarray(tab["flux"][sel])
    e = np.asarray(tab["flux_err"][sel]); rej = np.asarray(tab["rejected"][sel]).astype(bool)
    oot = _oot_mask(ephem, t) & ~rej
    ref = np.median(f[oot]) if oot.any() else (np.median(f[~rej]) if (~rej).any() else np.median(f))
    fn = f / ref
    return t, fn, e / ref, rej | (fn > max_norm) | (fn < MIN_NORM_FLUX)


def normalize_tess(ephem, t, flux):
    """TESS flux divided by its out-of-eclipse median: the same reference as the Gaia bands.

    (A plain median would include the eclipses, pushing the curve above the Gaia
    points for deep or contact systems.)
    """
    ok = np.isfinite(flux)
    oot = _oot_mask(ephem, t) & ok
    ref = np.nanmedian(flux[oot]) if oot.sum() >= 5 else np.nanmedian(flux[ok])
    return flux / ref


def _tess_range(tess_flux, tess_phase):
    """TESS range from the phase-binned median curve (+ 3 x its robust scatter), so that bad
    sectors, systematics or negative fluxes in part of the data cannot stretch the axis."""
    f = np.asarray(tess_flux, float); ph = np.asarray(tess_phase, float)
    ok = np.isfinite(f) & np.isfinite(ph)
    f, ph = f[ok], ((ph[ok] + 0.5) % 1.0) - 0.5
    nb = int(np.clip(len(f) // 50, 50, 400))
    idx = np.clip(((ph + 0.5) * nb).astype(int), 0, nb - 1)
    med = np.full(nb, np.nan)
    for k in np.unique(idx):
        med[k] = np.median(f[idx == k])
    good = np.isfinite(med)
    if good.sum() < 10:
        return None
    resid = f - med[idx]
    sig = 1.4826 * np.nanmedian(np.abs(resid - np.nanmedian(resid)))
    return float(np.nanmin(med) - 3 * sig), float(np.nanmax(med) + 3 * sig)


def _display_limits(tess_flux, g_flux, g_err, tess_phase=None):
    """y-limits that a single outlier (or a bad TESS sector) cannot stretch.

    Base range: with `tess_phase`, the phase-binned TESS median curve +- 3 sigma of the TESS
    scatter about it; otherwise TESS 0.5-99.5 percentiles; else Gaia G 1-99 percentiles. Gaia G
    points are added only if they lie within half the light-curve amplitude (+4 sigma) of that
    range, so a real eclipse point a bit deeper than TESS still shows while a wild point does not.
    BP and RP never set the limits. Everything outside is drawn as a triangle at the edge.
    (Binned limits added Dec 8, 2026, after vetting found pages squashed by bad TESS data.)
    """
    g = np.asarray(g_flux, float); g = g[np.isfinite(g)]
    noise = float(np.nanmedian(g_err)) if len(g) else 0.0
    rng = None
    if tess_flux is not None and tess_phase is not None and np.isfinite(tess_flux).sum() > 500:
        rng = _tess_range(tess_flux, tess_phase)
    if rng is not None:
        lo, hi = rng
    elif tess_flux is not None and np.isfinite(tess_flux).sum() > 20:
        lo, hi = np.nanpercentile(tess_flux, [0.5, 99.5])
    elif len(g) >= 5:
        lo, hi = np.nanpercentile(g, [1, 99])
    else:
        return 0.0, 1.5
    amp = hi - lo
    if len(g):
        inside = (g > lo - 0.5 * amp - 4 * noise) & (g < hi + 0.5 * amp + 4 * noise)
        if inside.any():
            lo, hi = min(lo, g[inside].min()), max(hi, g[inside].max())
    pad = 0.08 * max(hi - lo, 0.005)
    return lo - pad, hi + pad


def summarize(ephem, tab, band="G"):
    """Per-target atlas statistics: how many Gaia epochs caught an eclipse, and how strongly."""
    t, f, e, rej = normalize_band(ephem, tab, band)
    good = ~rej
    row = {"n_epochs": int(good.sum()), "n_rejected": int(rej.sum()),
           "max_phase_sigma": float(np.max(ephem.phase_sigma(t))) if len(t) else np.nan,
           "ephem_reliable_frac": float(np.mean(ephem.is_reliable_at(t))) if len(t) else np.nan}
    oot = _oot_mask(ephem, t) & good
    scatter = 1.4826 * np.median(np.abs(f[oot] - np.median(f[oot]))) if oot.sum() > 3 else np.nan
    for name, fn in (("primary", ephem.in_primary), ("secondary", ephem.in_secondary)):
        try:
            sec = fn(t, "secure"); pos = fn(t, "possible")
        except ValueError:
            row.update({f"n_{name}_secure": -1, f"n_{name}_possible": -1,
                        f"{name}_rej_in_eclipse": -1, f"{name}_depth_snr": np.nan})
            continue
        row[f"n_{name}_secure"] = int((sec & good).sum())
        row[f"n_{name}_possible"] = int((pos & good).sum())
        # In-eclipse points thrown out by Gaia's outlier rejection: a known pitfall.
        row[f"{name}_rej_in_eclipse"] = int((pos & rej).sum())
        # DR4: in-eclipse G transits whose AF CCDs Gaia rejected from the *mean* photometry
        # (phot_ccd_proc_flags bit 7). The epoch flux is kept; this records that Gaia saw an outlier.
        if "n_ccd_outlier" in tab.colnames:
            selb = (tab["band"] == band) & np.isfinite(tab["flux"])
            nout = np.asarray(tab["n_ccd_outlier"][selb])
            row[f"{name}_gaia_outlier_transits"] = int(((nout > 0) & pos & good).sum())
        # DR3: in-eclipse points the variability pipeline rejected as outliers (kept in our analysis).
        if "rejected_by_variability" in tab.colnames:
            selb = (tab["band"] == band) & np.isfinite(tab["flux"])
            vr = np.asarray(tab["rejected_by_variability"][selb]).astype(bool)
            row[f"{name}_var_rejected_in_eclipse"] = int((vr & pos & good).sum())
        ins = sec & good
        if ins.any() and np.isfinite(scatter) and scatter > 0:
            depth = 1.0 - np.median(f[ins])
            row[f"{name}_depth_snr"] = float(depth / (scatter / np.sqrt(ins.sum())))
        else:
            row[f"{name}_depth_snr"] = np.nan
    return row


def _offscale_markers(ax, x, f, lo, hi, color):
    """Triangles at the top/bottom edge for points outside [lo, hi]. Drawn clipped to the axes
    (so zoom panels only show their own phase range) and inset enough to be seen whole."""
    edge = 0.04 * (hi - lo)
    for m, y, sym in ((f >= hi, hi - edge, "^"), (f <= lo, lo + edge, "v")):
        if m.any():
            ax.plot(x[m], np.full(m.sum(), y), sym, color=color, ms=6, mec="k", mew=0.4, zorder=7)


def atlas_page(ephem, gaia_tab, tess=None, title="", bands=("G", "BP", "RP"), out=None):
    """Three-row atlas page.

    Row 1: TESS light curve folded on the ephemeris, Gaia epochs on top.
    Row 2: zooms on primary and secondary eclipse.
    Row 3: Gaia G epochs vs calendar time, coloured by phase (shows the sampling).

    The y-range comes from the TESS light curve and the good Gaia points; anything
    outside it (usually rejected points) is drawn as a triangle at the plot edge.
    """
    fig = plt.figure(figsize=(10, 9), constrained_layout=True)
    gs = fig.add_gridspec(3, 2, height_ratios=[1.3, 1, 0.8])
    ax_full = fig.add_subplot(gs[0, :])
    ax_p = fig.add_subplot(gs[1, 0], sharey=ax_full)
    ax_s = fig.add_subplot(gs[1, 1], sharey=ax_full)
    ax_t = fig.add_subplot(gs[2, :])
    sec = ephem.secondary_phase
    panels = lambda ph: ((ax_full, ph), (ax_p, ph), (ax_s, _wrap(ph - sec)))

    tnorm = None
    if tess is not None:
        tt, tf = np.asarray(tess[0], float), np.asarray(tess[1], float)
        tnorm = normalize_tess(ephem, tt, tf)
    data = {}
    for band in bands:
        if np.any(gaia_tab["band"] == band):
            data[band] = normalize_band(ephem, gaia_tab, band)
    ref_band = "G" if "G" in data else (next(iter(data)) if data else None)   # G sets limits when present
    if ref_band:
        _, gf, ge, gr = data[ref_band]
        lo, hi = _display_limits(tnorm, gf[~gr], ge[~gr], ephem.phase(tt) if tnorm is not None else None)
    else:
        lo, hi = _display_limits(tnorm, [], [], ephem.phase(tt) if tnorm is not None else None)

    if tnorm is not None:
        tph = ephem.phase(tt)
        inr = (tnorm > lo) & (tnorm < hi)
        for ax, x in panels(tph):
            ax.plot(x[inr], tnorm[inr], ",", color="0.6", alpha=0.5, rasterized=True,
                    label="TESS" if ax is ax_full else None)

    n_off = 0
    for band, (t, f, e, rej) in data.items():
        ph = ephem.phase(t)
        st = BAND_STYLE.get(band, {})
        inr = (f > lo) & (f < hi)
        good, bad = ~rej & inr, rej & inr
        off_hi, off_lo = f >= hi, f <= lo
        n_off += int(off_hi.sum() + off_lo.sum())
        for ax, x in panels(ph):
            ax.errorbar(x[good], f[good], yerr=e[good], fmt="o", lw=0.8,
                        mec="k", mew=0.4, color=st.get("color"), ms=st.get("ms", 4),
                        zorder=st.get("zorder", 3),
                        label=f"Gaia {band} ({(~rej).sum()})" if ax is ax_full else None)
            if bad.any():
                ax.plot(x[bad], f[bad], "o", mfc="none", mec=st.get("color"), ms=st.get("ms", 4),
                        label=f"{band} rejected ({rej.sum()})" if ax is ax_full else None)
            _offscale_markers(ax, x, f, lo, hi, st.get("color"))
            if band == "G" and "rejected_by_variability" in gaia_tab.colnames:
                sel_g = (gaia_tab["band"] == "G") & np.isfinite(gaia_tab["flux"])
                vr = np.asarray(gaia_tab["rejected_by_variability"][sel_g]).astype(bool) & inr
                if vr.any():
                    ax.plot(x[vr], f[vr], "o", mfc="none", mec="k", ms=st.get("ms", 6) + 5, mew=1.0, zorder=6,
                            label=f"G var.-pipeline outlier ({vr.sum()})" if ax is ax_full else None)
    if n_off:
        ax_full.plot([], [], "^", color="0.5", mec="k", mew=0.4, label=f"off-scale ({n_off})")
    ax_full.set_ylim(lo, hi)

    # Zoom half-width: twice the eclipse width, kept between 0.05 and 0.25 of the orbit
    # (narrower is unreadable; wider means near-sinusoidal variation, where the zoom adds nothing).
    def half(w):
        return 0.25 if (w is None or not np.isfinite(w) or w > 0.25) else float(np.clip(2 * w, 0.05, 0.25))
    hp = half(ephem.primary_width)
    hs = half(ephem.secondary_width if ephem.secondary_width else ephem.primary_width)
    ax_p.set_xlim(-hp, hp)
    ax_s.set_xlim(-hs, hs)
    ax_s.set_xlabel(f"Phase − {sec:.3f}"); ax_p.set_xlabel("Phase")
    ax_full.set_xlim(-0.5, 0.5)
    ax_full.set_ylabel("Normalised flux")
    ax_full.set_xlabel("Phase")
    ax_p.set_title("Primary", fontsize=10); ax_s.set_title("Secondary", fontsize=10)
    ax_full.legend(fontsize=8, ncol=2, loc="lower left", framealpha=0.85)
    sig = float(np.nanmedian(ephem.phase_sigma(data["G"][0]))) if "G" in data and len(data["G"][0]) else np.nan
    sig_txt = "" if not np.isfinite(sig) else f"   σφ(Gaia) = {sig:.3f}"
    warn = "   ⚠ ephemeris too uncertain at Gaia epochs" if np.isfinite(sig) and sig > 0.05 else ""
    ax_full.set_title(f"{title}   P = {ephem.period:.6f} d{sig_txt}{warn}", fontsize=10,
                      color="#b00020" if warn else "black")

    if "G" in data:
        t, f, e, rej = data["G"]
        yr = Time(t + 2457000.0, format="jd", scale="tdb").decimalyear
        inr = ~rej & (f > lo) & (f < hi)
        sc = ax_t.scatter(yr[inr], f[inr], c=ephem.phase(t)[inr], cmap="twilight",
                          vmin=-0.5, vmax=0.5, s=18, edgecolor="k", linewidth=0.3)
        _offscale_markers(ax_t, yr[~rej], f[~rej], lo, hi, "0.5")
        ax_t.set_ylim(lo, hi)
        fig.colorbar(sc, ax=ax_t, label="Phase", pad=0.01)
        ax_t.set_xlabel("Year"); ax_t.set_ylabel("Gaia G (norm.)")

    if out:
        _save(fig, out, title)
        plt.close(fig)
    return fig


def _save(fig, out, title=""):
    """Save; if constrained_layout gives up (axes collapse), retry without it and say which page."""
    import warnings
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        fig.savefig(out, dpi=130)
    if any("constrained_layout not applied" in str(w.message) for w in caught):
        fig.set_layout_engine(None)
        fig.savefig(out, dpi=130, bbox_inches="tight")
        warnings.warn(f"layout fallback used for page: {title or out}")