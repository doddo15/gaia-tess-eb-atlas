"""Triage of an atlas run: does Gaia see what TESS sees, and where does it not?

For every EB with DR4 epoch photometry and a cached TESS light curve, compare the Gaia G epochs
with the TESS template on the adopted (refit) ephemeris:

  depth_ratio      Gaia eclipse depth / TESS depth at zero phase shift, from the linear fit
                   flux = a + b (template - 1) with Gaia errors (+) the instrumental floor (+) a
                   fitted out-of-eclipse jitter. ~1: Gaia agrees; ~0: Gaia flat (eclipse on
                   another source); > 1: TESS diluted by neighbours; 0 < b < 1: Gaia shallower.
  expected_snr     1 / depth_ratio_err: how strongly Gaia would see the TESS eclipse if it
                   were on this source. Below ~5, Gaia's sampling cannot tell.
  shift, shift_err phase offset of the TESS template that best matches Gaia (verify.phase_offset_scan)
  gaia_jitter_ratio  out-of-eclipse jitter / per-transit noise (Gaia scatter beyond its errors)
  tess_primary_detected  does the TESS fold on this ephemeris show a primary eclipse at all?

and assign one class (CLASSES, first rule that applies, in that order) plus flags (FLAGS).
Classes are a triage for looking by eye, not verdicts; vetting.py tracks the looks.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from astropy.table import Table

CLASSES = ("consistent", "deeper_in_gaia", "shallower_in_gaia", "off_target", "phase_offset",
           "not_covered", "ephemeris_unreliable", "tess_fold_bad")
OTHER_CLASSES = ("no_gaia", "no_tess", "error")
# reference categorical palette, validated in this order (dataviz validate_palette.js, light surface)
CLASS_COLORS = dict(zip(CLASSES, ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17",
                                  "#6a4ce2", "#ec4647"]))
CLASS_TEXT = {
    "consistent": "Gaia sees the TESS eclipse at the expected phase and depth",
    "deeper_in_gaia": "Gaia eclipse deeper than TESS: light from neighbours dilutes TESS",
    "shallower_in_gaia": "Gaia eclipse clearly shallower than TESS, but present (depth ratio 0.3-0.7: partial blend, band difference, or a poor template)",
    "off_target": "Gaia (nearly) flat where TESS shows eclipses: the eclipse is probably on another source (flag 'tentative' if not confidently flat)",
    "phase_offset": "Gaia eclipses at a different phase: the ephemeris is off at the Gaia epochs",
    "not_covered": "too few Gaia points where the eclipse would be (< 3, or expected S/N < 5) to tell",
    "ephemeris_unreliable": "refit grade C/- or phase uncertainty at Gaia epochs too large",
    "tess_fold_bad": "the TESS light curve shows no clear primary eclipse on this ephemeris",
    "no_gaia": "fewer than 10 usable Gaia G epochs",
    "no_tess": "no cached TESS light curve",
    "error": "the comparison failed (see the error column)",
}
FLAGS = {
    "not_in_gaia_eb": "not among Gaia DR4 vari_eclipsing_binary solutions",
    "tentative": "off_target, but Gaia is not confidently flat (depth ratio + 3 sigma >= 0.3)",
    "gaia_scatter_high": "Gaia out-of-eclipse scatter about the TESS template > 5x the median for EBs of similar morphology",
    "fragile_offset": "phase_offset that a single Gaia transit can move (jackknife leverage > 2)",
    "drift_candidate": "Gaia eclipses shifted by 10-25% of the eclipse width from the TESS ephemeris: period change or third-body candidate",
    "odd_even_differ": "alternate TESS eclipses differ in depth (> 10%, > 5 sigma): the true period is probably twice the catalog period",
    "no_secondary": "the TESS fold shows no secondary eclipse (true; or the period is half the true one with equal eclipses)",
    "gaia_outliers_in_eclipse": "Gaia flagged in-eclipse transits as outliers for its mean photometry",
}
TH = dict(min_points=10, min_expected_snr=5.0, min_in_eclipse=3, flat_max=0.3, shallow_max=0.7, deep_min=1.15, nsig=3.0,
          offset_z=5.0, offset_width_frac=0.25, offset_scale=(0.5, 2.0), drift_width_frac=0.1,
          odd_even_tol=0.1, odd_even_z=5.0, sigma_max=0.05, sigma_width_frac=0.5, scatter_rel=5.0,
          in_frac=0.2)


# ---------------------------------------------------------------------------------- measuring
def _depth_fit(ephem, tab, template, band="G", noise_curve=None):
    """Gaia depth / TESS depth in one band at zero phase shift: flux = a + b (template - 1), with
    Gaia errors (+) the instrumental floor (+) a jitter fitted to the out-of-eclipse residuals
    about the template. Returns dict(n, n_in, b, b_err, jitter_ratio) (NaNs if it cannot fit)."""
    from .errors import instrumental_floor, jitter_ml
    from .verify import _gaia_points

    out = dict(n=0, n_in=0, b=np.nan, b_err=np.nan, jitter_ratio=np.nan)
    t, f, e, mag = _gaia_points(tab, band)
    out["n"] = int(len(t))
    if len(t) < TH["min_points"]:
        return out
    ph = ephem.phase(t)
    grid = np.linspace(-0.5, 0.5, 4001)
    tg = template(grid); base = float(np.median(tg)); depth = base - float(np.min(tg))
    if not depth > 0:
        return out
    m = template(ph) - base                                  # <= 0 in eclipse
    out["n_in"] = int(np.sum(-m > TH["in_frac"] * depth))
    g = float(np.nanmedian(mag)) if np.isfinite(mag).any() else np.nan
    e1 = np.hypot(e, instrumental_floor(noise_curve, g))
    oot = -m < 0.05 * depth
    X = np.column_stack([np.ones_like(m), m])
    # jitter from the out-of-eclipse residuals about the TESS template (which includes
    # ellipsoidal/reflection variation), then refit with it
    c0, *_ = np.linalg.lstsq(X / e1[:, None], f / e1, rcond=None)
    res = f - X @ c0
    jit = jitter_ml(res[oot], e1[oot]) if oot.sum() >= 5 else jitter_ml(res, e1)
    out["jitter_ratio"] = float(jit / np.median(e1))
    ee = np.hypot(e1, jit)
    A = X / ee[:, None]
    coef, *_ = np.linalg.lstsq(A, f / ee, rcond=None)
    try:
        out["b_err"] = float(np.sqrt(np.linalg.inv(A.T @ A)[1, 1]))
    except np.linalg.LinAlgError:
        pass
    out["b"] = float(coef[1])
    return out


def compare_gaia_tess(ephem, tab, template, noise_curve=None, boot_templates=None, band="G"):
    """Depth ratio (G, and RP: the Gaia band closest to TESS), expected S/N, phase offset and Gaia
    scatter for one EB (see module docstring)."""
    from .verify import phase_offset_scan

    out = dict(n_points=0, n_in_eclipse=0, depth_ratio=np.nan, depth_ratio_err=np.nan, expected_snr=np.nan,
               depth_ratio_rp=np.nan, depth_ratio_rp_err=np.nan, expected_snr_rp=np.nan,
               gaia_jitter_ratio=np.nan, sigma_phase_gaia=np.nan, shift=np.nan, shift_err=np.nan,
               shift_constrained=False, shift_leverage=np.nan, shift_depth_scale=np.nan, shift_n_in_eclipse=0)
    d = _depth_fit(ephem, tab, template, band, noise_curve)
    out.update(n_points=d["n"], n_in_eclipse=d["n_in"])
    if d["n"] < TH["min_points"]:
        return out
    t_band = np.asarray(tab["btjd"], float)[np.asarray(tab["band"]) == band]
    out["sigma_phase_gaia"] = float(np.median(ephem.phase_sigma(t_band))) if len(t_band) else np.nan
    if not np.isfinite(d["b"]):
        return out
    sb = d["b_err"]
    out.update(depth_ratio=d["b"], depth_ratio_err=sb, expected_snr=1 / sb if sb > 0 else 0.0,
               gaia_jitter_ratio=d["jitter_ratio"])
    rp = _depth_fit(ephem, tab, template, "RP", noise_curve) if band != "RP" else d
    if np.isfinite(rp["b"]) and rp["b_err"] > 0:
        out.update(depth_ratio_rp=rp["b"], depth_ratio_rp_err=rp["b_err"], expected_snr_rp=1 / rp["b_err"])
    # full-phase scan, so offsets far beyond the ephemeris uncertainty are found too
    scan = phase_offset_scan(ephem, tab, template, span=0.5, n=2001, boot_templates=boot_templates,
                             noise_curve=noise_curve)
    out.update(shift=scan["best_shift"], shift_err=scan["shift_err"], shift_constrained=bool(scan["constrained"]),
               shift_leverage=scan["leverage"], shift_depth_scale=scan["depth_scale"],
               shift_n_in_eclipse=int(scan["n_in_eclipse"]))
    return out


def odd_even(ephem, t, f, core_frac=0.3, min_points=5):
    """Do alternate TESS eclipses differ? Median flux deficit in the eclipse core (|phase| <
    core_frac x primary width) for odd and even cycles, relative to the out-of-eclipse median.
    Returns (even/odd depth ratio, significance of the difference in sigma). Equal-depth eclipses
    folded at half the true period give ratio far from 1 when the true eclipses differ."""
    t = np.asarray(t, float); f = np.asarray(f, float)
    ok = np.isfinite(t) & np.isfinite(f)
    t, f = t[ok], f[ok]
    w = ephem.primary_width if ephem.primary_width and np.isfinite(ephem.primary_width) else 0.05
    ph = ((ephem.phase(t) + 0.5) % 1.0) - 0.5
    cyc = np.round((t - ephem.t0) / ephem.period).astype(np.int64)
    sec = ephem.secondary_phase if ephem.secondary_phase is not None and np.isfinite(ephem.secondary_phase) else 0.5
    d_sec = np.abs(((ph - sec + 0.5) % 1.0) - 0.5)
    oot = (np.abs(ph) > w) & (d_sec > w)
    if oot.sum() < 20:
        return np.nan, np.nan
    fn = f / np.median(f[oot])
    core = np.abs(ph) < core_frac * w
    res = []
    for parity in (1, 0):                                    # odd, even
        x = 1 - fn[core & (cyc % 2 == parity)]
        if len(x) < min_points:
            return np.nan, np.nan
        res.append((np.median(x), 1.4826 * np.median(np.abs(x - np.median(x))) / np.sqrt(len(x)) * 1.2533))
    (d_o, e_o), (d_e, e_e) = res
    if not d_o > 0:
        return np.nan, np.nan
    return float(d_e / d_o), float(abs(d_e - d_o) / max(np.hypot(e_o, e_e), 1e-12))


def _yes(v):
    """True for real booleans and for 'True'/'true'/'1' read back from a CSV ('False' is not)."""
    if isinstance(v, str):
        return v.strip().lower() in ("true", "t", "1", "yes")
    return bool(v) and not (isinstance(v, float) and np.isnan(v))


def classify(r, th=TH):
    """One class per EB from a triage record (first rule that applies)."""
    if r.get("error"):
        return "error"
    if not r.get("n_points", 0) >= th["min_points"]:
        return "no_gaia"
    if not _yes(r.get("has_tess")):
        return "no_tess"
    if not _yes(r.get("tess_primary_detected")):
        return "tess_fold_bad"
    w = r.get("primary_width", np.nan); sig = r.get("sigma_phase_gaia", np.nan)
    grade = str(r.get("refit_grade", ""))
    if (grade and grade not in ("A", "B")) or not np.isfinite(sig) or sig > th["sigma_max"] \
            or (w > 0 and sig > th["sigma_width_frac"] * w):
        return "ephemeris_unreliable"
    b, sb = r.get("depth_ratio", np.nan), r.get("depth_ratio_err", np.nan)
    covered = r.get("expected_snr", 0) >= th["min_expected_snr"] and r.get("n_in_eclipse", 0) >= th["min_in_eclipse"]
    if _offset_ok(r, th) and not _half_orbit(r, th) and not (covered and abs(b - 1) < th["nsig"] * sb) \
            and (not w > 0 or abs(r["shift"]) > th["offset_width_frac"] * w):
        return "phase_offset"
    if not covered:
        return "not_covered"
    if b < th["flat_max"] and b + th["nsig"] * sb < 1:
        return "off_target"
    # deeper/shallower: in RP, the Gaia band closest to TESS, when it has the S/N (G is bluer than
    # TESS, so eclipses of stars of different temperature differ in depth between G and TESS)
    br, sbr = r.get("depth_ratio_rp", np.nan), r.get("depth_ratio_rp_err", np.nan)
    if np.isfinite(br) and r.get("expected_snr_rp", 0) >= th["min_expected_snr"]:
        b, sb = br, sbr
    if b < th["shallow_max"] and b + th["nsig"] * sb < 1:
        return "shallower_in_gaia"
    if b > th["deep_min"] and b - th["nsig"] * sb > 1:
        return "deeper_in_gaia"
    return "consistent"


def _offset_ok(r, th=TH):
    """A significant, physical phase shift on enough in-eclipse points."""
    s, se = r.get("shift", np.nan), r.get("shift_err", np.nan)
    return bool(_yes(r.get("shift_constrained")) and se > 0 and abs(s) > th["offset_z"] * se
                and th["offset_scale"][0] < r.get("shift_depth_scale", np.nan) < th["offset_scale"][1]
                and r.get("shift_n_in_eclipse", 0) >= th["min_in_eclipse"])


def _half_orbit(r, th=TH):
    """Shift of half an orbit while the zero-shift depth already matches TESS: primary and secondary
    look alike, so the scan cannot tell them apart. Not an offset (vetting, Dec 8, 2026: 6/6 good)."""
    s, se, w = r.get("shift", np.nan), r.get("shift_err", np.nan), r.get("primary_width", np.nan)
    tol = max(0.25 * w if w > 0 else 0.0, 3 * se if se > 0 else 0.0, 0.01)
    return bool(abs(abs(s) - 0.5) < tol and r.get("depth_ratio", np.nan) >= th["shallow_max"])


def flags_for(r, th=TH):
    f = []
    cls = r.get("class")
    if str(r.get("in_vari_eclipsing_binary", "")) == "False":
        f.append("not_in_gaia_eb")
    if cls == "off_target" and r.get("depth_ratio", 0) + th["nsig"] * r.get("depth_ratio_err", 0) >= th["flat_max"]:
        f.append("tentative")
    if r.get("gaia_jitter_rel", 0) > th["scatter_rel"]:
        f.append("gaia_scatter_high")
    if cls == "phase_offset" and r.get("shift_leverage", 0) > 2:
        f.append("fragile_offset")
    w = r.get("primary_width", np.nan)
    if cls in ("consistent", "deeper_in_gaia", "shallower_in_gaia") and w > 0 and _offset_ok(r, th) \
            and not _half_orbit(r, th) and th["drift_width_frac"] * w <= abs(r["shift"]) < th["offset_width_frac"] * w:
        f.append("drift_candidate")
    oe, oz = r.get("odd_even_ratio", np.nan), r.get("odd_even_z", np.nan)
    if np.isfinite(oe) and abs(oe - 1) > th["odd_even_tol"] and oz > th["odd_even_z"]:
        f.append("odd_even_differ")
    sd = r.get("tess_secondary_detected", -1)
    if _yes(r.get("tess_primary_detected")) and sd is not None and np.isfinite(float(sd)) and int(sd) == 0:
        f.append("no_secondary")
    if r.get("primary_gaia_outlier_transits", 0) >= 1:
        f.append("gaia_outliers_in_eclipse")
    return f


def relative_scatter(t, bins=5):
    """gaia_jitter_ratio / its median among EBs of similar morphology (bins of morph_coeff; EBs
    without one form their own group). Out-of-eclipse scatter about the TESS template grows from
    ~4x (detached) to ~20x (contact) the quoted Gaia errors (TEBC, Dec 2026): mostly band-dependent
    ellipsoidal/reflection/spot variation, not bad photometry, so 'high' means high for its kind."""
    j = np.asarray(t["gaia_jitter_ratio"], float)
    m = np.asarray(t["morph_coeff"], float) if "morph_coeff" in t.colnames else np.full(len(j), np.nan)
    ok = np.isfinite(m)
    grp = np.full(len(j), bins)
    grp[ok] = np.clip((m[ok] * bins).astype(int), 0, bins - 1)
    rel = np.full(len(j), np.nan)
    for k in np.unique(grp):
        s = (grp == k) & np.isfinite(j)
        if s.sum():
            rel[s] = j[s] / np.median(j[s])
    return rel


# Every measurement record has exactly these fields (checkpoint files and tables need them uniform).
MEASURE_DEFAULTS = dict(eb_id="", has_tess=False, tess_primary_detected=False, primary_width=np.nan,
                        tess_primary_depth=np.nan, error="", n_points=0, n_in_eclipse=0, depth_ratio=np.nan,
                        depth_ratio_err=np.nan, expected_snr=np.nan, gaia_jitter_ratio=np.nan,
                        sigma_phase_gaia=np.nan, shift=np.nan, shift_err=np.nan, shift_constrained=False,
                        shift_leverage=np.nan, shift_depth_scale=np.nan, shift_n_in_eclipse=0,
                        depth_ratio_rp=np.nan, depth_ratio_rp_err=np.nan, expected_snr_rp=np.nan,
                        tess_secondary_detected=-1, odd_even_ratio=np.nan, odd_even_z=np.nan)   # -1 unknown, 0 no, 1 yes


def normalize(rec):
    """A measurement record with every MEASURE_DEFAULTS field, as plain Python types."""
    out = {}
    for k, d in MEASURE_DEFAULTS.items():
        v = rec.get(k)
        if v is None:
            v = d
        elif isinstance(d, bool):
            v = bool(v)
        elif isinstance(d, int):
            v = int(v) if np.isfinite(float(v)) else d
        elif isinstance(d, str):
            v = str(v)
        else:
            v = float(v)
        out[k] = v
    return out


_NOISE = {}


def triage_one(task):
    """Worker: task = dict(eb_id, tic_id, ephem, sid, epoch_file, tess_cache, noise_curve, n_boot)."""
    from .eclipses import measure_eclipses
    from .ephemeris import Ephemeris
    from .templates import bootstrap_templates, shortest_cadence_mask, tess_template
    from .tess import as_tesslc, fetch_tess_lc

    rec = dict(eb_id=task["eb_id"], has_tess=False, tess_primary_detected=False, primary_width=np.nan,
               tess_primary_depth=np.nan, error="")
    try:
        nc = task.get("noise_curve")
        if nc and nc not in _NOISE:
            _NOISE[nc] = Table.read(nc)
        noise = _NOISE.get(nc)
        tab = Table.read(task["epoch_file"])
        try:
            lc = as_tesslc(fetch_tess_lc(int(task["tic_id"]), cache_dir=task["tess_cache"], offline=True))
        except Exception:                                      # not in the TESS cache
            lc = None
        base = task["ephem"]
        if lc is None:
            rec.update(n_points=int(np.sum(np.asarray(tab["band"]) == "G")))
            return normalize(rec)
        rec["has_tess"] = True
        sc = shortest_cadence_mask(lc.exptime)
        t, f = np.asarray(lc.t)[sc], np.asarray(lc.flux)[sc]
        geom = measure_eclipses(base, t, f)
        rec["tess_primary_depth"] = float(geom["primary_depth"])
        rec["tess_primary_detected"] = bool(np.isfinite(geom["primary_depth"]))
        rec["tess_secondary_detected"] = int(bool(geom.get("secondary_detected", False)))
        pick = lambda k, d: geom[k] if np.isfinite(geom[k]) else d
        eph = Ephemeris(base.period, base.t0, base.period_err, base.t0_err,
                        primary_width=pick("primary_width", base.primary_width),
                        secondary_phase=pick("secondary_phase", base.secondary_phase),
                        secondary_width=pick("secondary_width", base.secondary_width))
        rec["primary_width"] = float(eph.primary_width) if eph.primary_width is not None else np.nan
        rec["odd_even_ratio"], rec["odd_even_z"] = odd_even(eph, t, f)
        tmpl = tess_template(eph, t, f)
        boots = bootstrap_templates(eph, t, f, n=task.get("n_boot", 5))
        rec.update(compare_gaia_tess(eph, tab, tmpl, noise_curve=noise, boot_templates=boots))
    except Exception as exc:                                   # keep going; record why
        rec["error"] = f"{type(exc).__name__}: {str(exc).splitlines()[0][:150] if str(exc) else ''}"
    return normalize(rec)


def run_triage(tasks, workers=1, progress=True, on_result=None, stall_timeout=900.0, batch=None):
    """Run triage_one over tasks, in worker processes if workers > 1 (see pool.run_pool: a fresh
    pool per batch, one math thread per worker, a stall guard). Returns the list of records.

    `on_result(i, rec)` is called for each record as it arrives (i counts arrivals), e.g. to
    checkpoint. A task that times out or whose worker dies twice comes back as a record with
    `error` set, so it is saved and classified as 'error' (retry with 09 --retry-errors).
    """
    out = []

    def handle(rec):
        out.append(rec)
        if on_result:
            on_result(len(out) - 1, rec)

    if workers > 1 and len(tasks) > 1:
        from .pool import run_pool
        run_pool(triage_one, tasks, workers=workers, batch=batch, stall_timeout=stall_timeout,
                 on_result=lambda t, r: handle(r),
                 on_failure=lambda t, why: handle(normalize({"eb_id": t["eb_id"], "error": why})),
                 progress_every=100 if progress else 0)
    else:
        for i, t in enumerate(tasks):
            handle(triage_one(t))
            if progress and (i + 1) % 100 == 0:
                print(f"  {i + 1}/{len(tasks)}", flush=True)
    return out


def save_measurements(recs, path):
    """Write measurement records (checkpoint) as ECSV; atomic, so an interrupted write never leaves half a file."""
    from pathlib import Path
    path = Path(path)
    t = Table(rows=[normalize(r) for r in recs], names=list(MEASURE_DEFAULTS)) if recs else \
        Table(names=list(MEASURE_DEFAULTS), dtype=[type(v) if not isinstance(v, float) else float
                                                   for v in MEASURE_DEFAULTS.values()])
    tmp = path.with_name(path.name + ".tmp")
    t.write(tmp, format="ascii.ecsv", overwrite=True)
    tmp.replace(path)


def load_measurements(path):
    """Records from a checkpoint written by save_measurements ({} if there is none)."""
    from pathlib import Path
    if not Path(path).exists():
        return {}
    t = Table.read(path, format="ascii.ecsv")
    recs = {}
    for r in t:
        d = {c: (None if np.ma.is_masked(r[c]) else (r[c].item() if hasattr(r[c], "item") else r[c])) for c in t.colnames}
        recs[str(d["eb_id"])] = normalize({k: v for k, v in d.items() if v is not None})
    return recs


# ---------------------------------------------------------------------------- system properties
def system_properties(cat, catalog_raw=None, dr3_props=None, xm3=None):
    """Per-EB table: period, tmag, morph_coeff, |b|, TIC Teff (the catalog's `teff` column, which
    catalogs.read_tebc keeps), and (if given) DR3 G, BP-RP,
    parallax, distance (1/parallax where parallax/error > 5, else GSP-Phot), Teff (TIC, else GSP-Phot)."""
    from astropy import units as u
    from astropy.coordinates import SkyCoord

    eb = np.asarray(cat["eb_id"]).astype(str)
    out = Table({"eb_id": eb, "period": np.asarray(cat["period"], float),
                 "tmag": np.asarray(cat["tmag"], float) if "tmag" in cat.colnames else np.full(len(eb), np.nan),
                 "morph_coeff": np.asarray(cat["morph_coeff"], float) if "morph_coeff" in cat.colnames else np.full(len(eb), np.nan)})
    ra, dec = np.asarray(cat["ra"], float), np.asarray(cat["dec"], float)
    ok = np.isfinite(ra) & np.isfinite(dec)
    b = np.full(len(eb), np.nan)
    if ok.any():
        b[ok] = SkyCoord(ra[ok] * u.deg, dec[ok] * u.deg).galactic.b.deg
    out["abs_glat"] = np.abs(b)
    teff_tic = np.asarray(cat["teff"], float) if "teff" in cat.colnames else np.full(len(eb), np.nan)
    if catalog_raw is not None and not np.isfinite(teff_tic).any():
        by = {}
        for r in catalog_raw:
            try:
                by[int(r["tic__tess_id"])] = float(r["tic__teff"])
            except (TypeError, ValueError):
                pass
        teff_tic = np.array([by.get(int(t), np.nan) for t in cat["tic_id"]], float)
    out["teff_tic"] = teff_tic
    for c in ("phot_g_mean_mag", "bp_rp", "parallax", "parallax_error", "teff_gspphot", "distance_gspphot"):
        out[c] = np.full(len(eb), np.nan)
    if dr3_props is not None and xm3 is not None and len(dr3_props):
        p = {int(r["source_id"]): r for r in dr3_props}
        d3 = {str(r["eb_id"]): int(r["dr3_source_id"]) for r in xm3}
        for i, e in enumerate(eb):
            r = p.get(d3.get(e, -1))
            if r is None:
                continue
            for c in ("phot_g_mean_mag", "bp_rp", "parallax", "parallax_error", "teff_gspphot", "distance_gspphot"):
                v = r[c] if c in r.colnames else np.nan
                out[c][i] = np.nan if np.ma.is_masked(v) else float(v)
    plx, pe = np.asarray(out["parallax"]), np.asarray(out["parallax_error"])
    good = (plx > 0) & (plx / pe > 5)
    out["distance_pc"] = np.where(good, 1000 / np.where(plx > 0, plx, np.nan), np.asarray(out["distance_gspphot"]))
    out["teff"] = np.where(np.isfinite(teff_tic), teff_tic, np.asarray(out["teff_gspphot"]))
    out["g_mag"] = np.where(np.isfinite(out["phot_g_mean_mag"]), out["phot_g_mean_mag"], out["tmag"])
    return out


# --------------------------------------------------------------------------------- summaries
POP_AXES = [("g_mag", "G (mag)", False), ("period", "period (d)", True), ("distance_pc", "distance (pc)", True),
            ("teff", "Teff (K)", False), ("morph_coeff", "morphology coefficient (0 detached → 1 contact)", False),
            ("abs_glat", "|galactic latitude| (deg)", False)]


def _fmt(v):
    return f"{v:.0f}" if abs(v) >= 100 else f"{v:.3g}"


def _bins(x, n=6):
    x = x[np.isfinite(x)]
    if len(x) < 2 * n:
        n = max(2, len(x) // 10)
    if len(x) < 4:
        return None
    return np.unique(np.nanquantile(x, np.linspace(0, 1, n + 1)))


def population_figures(t, out):
    """Two figures: class fractions per property bin, and Gaia EB-table recall per bin."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cls = np.asarray(t["class"]).astype(str)
    use = np.isin(cls, CLASSES)
    fig, axs = plt.subplots(2, 3, figsize=(14, 7.5), constrained_layout=True)
    for a, (col, lab, lg) in zip(axs.flat, POP_AXES):
        x = np.asarray(t[col], float)
        edges = _bins(x[use])
        if edges is None:
            a.set_axis_off(); a.text(0.5, 0.5, f"{lab}: no data", ha="center", color="0.4", transform=a.transAxes); continue
        k = np.clip(np.digitize(x, edges[1:-1]), 0, len(edges) - 2)
        centers = np.arange(len(edges) - 1)
        bottom = np.zeros(len(centers))
        for c in CLASSES:
            fr = np.array([np.sum(use & (k == j) & (cls == c) & np.isfinite(x)) /
                           max(np.sum(use & (k == j) & np.isfinite(x)), 1) for j in centers])
            a.bar(centers, fr, bottom=bottom, color=CLASS_COLORS[c], width=0.86, edgecolor="white", linewidth=1,
                  label=c.replace("_", " "))
            bottom += fr
        ns = [int(np.sum(use & (k == j) & np.isfinite(x))) for j in centers]
        a.set_xticks(centers, [f"{_fmt(edges[j])}–{_fmt(edges[j + 1])}\nN={ns[j]}" for j in centers], fontsize=7)
        a.set_ylim(0, 1); a.set_title(lab, fontsize=10, loc="left")
        a.spines[["top", "right"]].set_visible(False)
    axs[0, 0].set_ylabel("fraction of EBs"); axs[1, 0].set_ylabel("fraction of EBs")
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="outside right center", fontsize=8, frameon=False)
    fig.suptitle("Triage class by system property (quantile bins)", x=0.02, ha="left")
    fig.savefig(Path(out) / "triage_by_property.png", dpi=130); plt.close(fig)

    # Gaia EB-table recall among EBs Gaia demonstrably sees
    seen = np.isin(cls, ["consistent", "deeper_in_gaia", "shallower_in_gaia"])
    inb = np.asarray(t["in_vari_eclipsing_binary"]).astype(str) if "in_vari_eclipsing_binary" in t.colnames else None
    if inb is None or not np.isin(inb, ["True", "False"]).any():
        return
    known = np.isin(inb, ["True", "False"])
    fig, axs = plt.subplots(2, 3, figsize=(13, 6.5), constrained_layout=True)
    for a, (col, lab, lg) in zip(axs.flat, POP_AXES):
        x = np.asarray(t[col], float)
        sel = seen & known & np.isfinite(x)
        edges = _bins(x[sel])
        if edges is None:
            a.set_axis_off(); a.text(0.5, 0.5, f"{lab}: no data", ha="center", color="0.4", transform=a.transAxes); continue
        k = np.clip(np.digitize(x, edges[1:-1]), 0, len(edges) - 2)
        centers = np.arange(len(edges) - 1)
        n = np.array([np.sum(sel & (k == j)) for j in centers]); y = np.array([np.sum(sel & (k == j) & (inb == "True")) for j in centers])
        p = y / np.maximum(n, 1); err = np.sqrt(p * (1 - p) / np.maximum(n, 1))
        a.errorbar(centers, p, yerr=err, fmt="o", color=CLASS_COLORS["consistent"], ms=8, capsize=0, lw=2)
        a.set_xticks(centers, [f"{_fmt(edges[j])}–{_fmt(edges[j + 1])}\nN={n[j]}" for j in centers], fontsize=7)
        a.set_ylim(0, 1); a.set_title(lab, fontsize=10, loc="left"); a.grid(axis="y", color="0.9")
        a.spines[["top", "right"]].set_visible(False)
    axs[0, 0].set_ylabel("in Gaia DR4 EB table"); axs[1, 0].set_ylabel("in Gaia DR4 EB table")
    fig.suptitle("Gaia EB-table recall among EBs whose eclipses Gaia demonstrably sees (±1σ binomial)", x=0.02, ha="left")
    fig.savefig(Path(out) / "gaia_eb_recall_by_property.png", dpi=130); plt.close(fig)


def depth_ratio_figure(t, out):
    """Gaia/TESS depth ratio against expected S/N, one colour per class: the key diagnostic."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cls = np.asarray(t["class"]).astype(str)
    y_all = np.asarray(t["depth_ratio"], float)
    fin = y_all[np.isfinite(y_all) & np.isin(cls, CLASSES)]
    top = float(np.clip(np.nanpercentile(fin, 99) + 0.4, 2.0, 5.0)) if len(fin) else 2.5
    lo = -0.6
    fig, ax = plt.subplots(figsize=(8, 5.5), constrained_layout=True)
    for c in CLASSES:
        m = cls == c
        if not m.any() or c in ("tess_fold_bad",):
            continue
        x = np.asarray(t["expected_snr"], float)[m]; y = y_all[m]
        inside = (y >= lo) & (y <= top)
        ax.scatter(x[inside], y[inside], s=26, color=CLASS_COLORS[c], edgecolors="white", linewidths=0.6,
                   label=f"{c.replace('_', ' ')} ({m.sum()})")
        hi, low = y > top, y < lo                                # off-scale: triangles at the edges
        ax.scatter(x[hi], np.full(hi.sum(), top), marker="^", s=30, color=CLASS_COLORS[c], clip_on=False)
        ax.scatter(x[low], np.full(low.sum(), lo), marker="v", s=30, color=CLASS_COLORS[c], clip_on=False)
    ax.set_xscale("log"); ax.axhline(1, color="0.5", lw=1); ax.axhline(0, color="0.5", lw=1, ls=":")
    ax.axvline(TH["min_expected_snr"], color="0.5", lw=1, ls="--")
    ax.set_ylim(lo, top)
    ax.set_xlabel("expected S/N of the TESS eclipse in Gaia (1 / σ of the depth ratio)")
    ax.set_ylabel("Gaia depth / TESS depth")
    ax.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1))
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(Path(out) / "depth_ratio_vs_snr.png", dpi=130); plt.close(fig)


def report(t):
    cls = np.asarray(t["class"]).astype(str)
    L = [f"# Atlas triage: {len(t)} EBs", "", "| class | N | share | meaning |", "|---|---|---|---|"]
    for c in CLASSES + OTHER_CLASSES:
        n = int(np.sum(cls == c))
        if n:
            L.append(f"| {c} | {n} | {n / len(t):.0%} | {CLASS_TEXT[c]} |")
    L += ["", "## Flags (any class)", ""]
    fl = [x for f in t["flags"] for x in str(f).split(";") if x]
    u, c = np.unique(fl, return_counts=True) if fl else ([], [])
    for x, n in sorted(zip(u, c), key=lambda z: -z[1]):
        L.append(f"- {x}: {n} ({FLAGS.get(x, '')})")
    if "in_vari_eclipsing_binary" in t.colnames:
        inb = np.asarray(t["in_vari_eclipsing_binary"]).astype(str)
        L += ["", "## In Gaia's DR4 EB table, by class", "", "| class | in table | not | unknown |", "|---|---|---|---|"]
        for c in CLASSES:
            m = cls == c
            if m.any():
                L.append(f"| {c} | {np.sum(m & (inb == 'True'))} | {np.sum(m & (inb == 'False'))} | "
                         f"{np.sum(m & ~np.isin(inb, ['True', 'False']))} |")
    L += ["", "Thresholds: " + ", ".join(f"{k}={v}" for k, v in TH.items()), ""]
    return "\n".join(L)