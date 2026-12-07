"""Gaia DR4 epoch photometry (DataLink retrieval type EPOCH_PHOTOMETRY).

Written against the DR4 draft data model, section 11.1, which documents the
DATAMODEL_GAIA serialisation (requested first; DATAMODEL_STANDARD is the fallback,
see datalink.py). Facts from the data model:

* One row per (source_id, transit_id), wide format: g_*, bp_*, rp_* columns.
* g_obs_time, bp_obs_time, rp_obs_time are **already barycentric**: BJD(TCB)
  - 2455197.5 days (unlike epoch_astrometry.obs_time_tcb, which is at Gaia).
  G time is the FoV-transit average over ~9 AF CCDs spanning ~44 s.
* g_n_obs in [0, 9] (SM not used); 0 means every AF flux was discarded.
* BP/RP flux and errors are NaN when rejected or unavailable.
* phot_ccd_proc_flags: short[12] (SM, AF1..AF9, BP, RP). Bit 7 = rejected
  in the *mean* (source) accumulation only; the transit-level flux still
  uses all calibrated CCD data. So eclipses are NOT removed from epoch
  photometry by outlier rejection, but bit 7 tells us Gaia's pipeline
  regarded the in-eclipse CCDs as outliers. We count those.
* The variability pipeline's own epoch flags are a separate product
  (retrieval type EPOCH_FLAGS_VARI).

The output follows ebatlas.gaia_epochs.STANDARD_COLUMNS (long format, one
row per band per transit) plus: transit_id, fov, n_ccd, n_ccd_outlier, suspect.
"""
from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
from astropy.table import Table, vstack

from .ephemeris import gaia_time_to_btjd
from .dr4_astrometry import decode_transit_id, _stack

# data_release confirmed 2026-12-04 (DR4 epoch photometry fetched with "Gaia DR4").
DR4_DATALINK = {"data_release": "Gaia DR4", "retrieval_type": "EPOCH_PHOTOMETRY",
                "structures": ("DATAMODEL_GAIA", "DATAMODEL_STANDARD")}

PHOT_BITS = {
    "saturation_corrected": 0, "predicted_position_failed": 1, "ac_centring_clamped": 2,
    "no_calibration": 3, "calibration_replaced": 4, "calibration_failure": 5,
    "prefiltered_from_mean": 6, "outlier_in_mean": 7, "satellite_event": 8,
    "xp_charge_release": 9, "xp_straylight": 10, "xp_knn_background": 11,
    "xp_crowding_info": 12, "xp_truncation_unrecoverable": 13, "xp_truncation_treated": 14,
}
IDX_AF = slice(1, 10)
IDX_BP, IDX_RP = 10, 11
ACQ_BP_TRUNC, ACQ_RP_TRUNC, ACQ_NO_BP, ACQ_NO_RP = 0x0002, 0x0001, 0x0008, 0x0004

EXTRA_COLUMNS = ["transit_id", "fov", "n_ccd", "n_ccd_outlier", "suspect"]


def _bit(a, name):
    return (np.asarray(a, dtype=np.int64) >> PHOT_BITS[name]) & 1


def _col(tab, name, fill=np.nan):
    if name not in tab.colnames:
        return np.full(len(tab), fill)
    return np.ma.filled(np.ma.asarray(tab[name]).astype(float), fill)


# DR3-style names that the DR4 data model renamed (g_transit_* -> g_*)
_DR3_STYLE = {"g_transit_time": "g_obs_time", "g_transit_flux": "g_flux", "g_transit_flux_error": "g_flux_error",
              "g_transit_flux_over_error": "g_flux_over_error", "g_transit_mag": "g_mag",
              "g_transit_n_obs": "g_n_obs"}


def _explode_per_source(tab):
    """One row per source with per-transit arrays (DR3's DATAMODEL_GAIA layout) -> one row per transit.

    Columns whose cells are arrays with one entry per transit are flattened (2-D cells such as
    phot_ccd_proc_flags keep one row of CCD values per transit); scalars are repeated.
    """
    from astropy.table import vstack
    ref = "g_obs_time" if "g_obs_time" in tab.colnames else "transit_id"
    parts = []
    for row in tab:
        nt = int(np.size(row[ref]))
        cols = {}
        for c in tab.colnames:
            v = row[c]
            a = np.ma.asarray(v)
            if a.ndim >= 1 and a.shape[0] == nt and nt > 1:
                cols[c] = a
            elif a.ndim >= 1 and nt == 1 and a.size >= 1:
                cols[c] = a.reshape((1,) + a.shape[1:]) if a.ndim > 1 else a[:1]
            else:
                cols[c] = np.ma.asarray([v] * nt)
        parts.append(Table(cols))
    return vstack(parts) if parts else Table()


def standardize_dr4(tab):
    """DR4 epoch photometry -> long standard table.

    Accepts (all seen or plausible, since the served layout is not documented here):
    one row per transit with g_/bp_/rp_ columns (DR4 data model); one row per source with
    per-transit arrays (DR3 DATAMODEL_GAIA style); DR3-style g_transit_* names; and IVOA
    long format (band, time, flux), which goes through the DR3 reader.
    """
    from .gaia_epochs import standardize_dr3, STANDARD_COLUMNS

    cols = set(tab.colnames)
    if {"band", "time", "flux"} <= cols:          # IVOA-style long format: reuse DR3 path
        return standardize_dr3(tab)
    ren = {k: v for k, v in _DR3_STYLE.items() if k in cols and v not in cols}
    if ren:
        tab = tab.copy()
        for k, v in ren.items():
            tab.rename_column(k, v)
        cols = set(tab.colnames)
    if "g_obs_time" not in cols:
        raise ValueError(f"Not DR4 epoch photometry: {sorted(cols)[:12]} ...")
    first = tab["g_obs_time"][0] if len(tab) else None
    if first is not None and np.ndim(np.ma.asarray(first)) >= 1:
        tab = _explode_per_source(tab)
        cols = set(tab.colnames)

    n = len(tab)
    tid = np.asarray(tab["transit_id"], dtype=np.int64)
    fov = decode_transit_id(tid)["fov"]
    pf = (_stack(tab["phot_ccd_proc_flags"], dtype=np.int64, width=12)
          if "phot_ccd_proc_flags" in cols else np.zeros((n, 12), np.int64))
    acq = np.ma.filled(np.ma.asarray(tab["transit_acq_flags"]), 0).astype(np.int64) if "transit_acq_flags" in cols else np.zeros(n, np.int64)
    xpi = (_stack(tab["xp_ccd_info_flags"], dtype=np.int64, width=2)
           if "xp_ccd_info_flags" in cols else np.zeros((n, 2), np.int64))
    n_g = np.ma.filled(np.ma.asarray(tab["g_n_obs"]), 0).astype(int) if "g_n_obs" in cols else np.full(n, 9)

    af = pf[:, IDX_AF]
    g_outlier = _bit(af, "outlier_in_mean").sum(axis=1)
    g_suspect = (_bit(af, "satellite_event") | _bit(af, "no_calibration") | _bit(af, "calibration_failure")).any(axis=1)

    parts = []
    for band, idx, trunc, missing in (("G", None, 0, 0), ("BP", IDX_BP, ACQ_BP_TRUNC, ACQ_NO_BP),
                                      ("RP", IDX_RP, ACQ_RP_TRUNC, ACQ_NO_RP)):
        p = band.lower()
        t = _col(tab, f"{p}_obs_time"); f = _col(tab, f"{p}_flux")
        e = _col(tab, f"{p}_flux_error"); m = _col(tab, f"{p}_mag")
        if band == "G":
            rejected = (n_g == 0) | ~np.isfinite(f)
            n_ccd, n_out, suspect = n_g, g_outlier, g_suspect
        else:
            flags = pf[:, idx]
            unrec = _bit(flags, "xp_truncation_unrecoverable").astype(bool)
            rejected = ~np.isfinite(f) | unrec | ((acq & missing) > 0)
            n_ccd = np.isfinite(f).astype(int)
            n_out = _bit(flags, "outlier_in_mean")
            suspect = (((acq & trunc) > 0) | ((xpi[:, idx - IDX_BP] & 0b11) > 0)
                       | _bit(flags, "satellite_event").astype(bool))
        parts.append(Table({
            "band": [band] * n, "time_gaia": t, "flux": f, "flux_err": e, "mag": m,
            "rejected": rejected, "transit_id": tid, "fov": fov, "n_ccd": n_ccd,
            "n_ccd_outlier": n_out, "suspect": suspect,
        }))
    out = vstack(parts)
    out = out[np.isfinite(out["time_gaia"])]
    out["btjd"] = gaia_time_to_btjd(out["time_gaia"])
    return out[STANDARD_COLUMNS + EXTRA_COLUMNS]


def read_epoch_photometry(src):
    """Read a DR4 EPOCH_PHOTOMETRY file (VOTable/ECSV/FITS) or Table -> {source_id: standard table}."""
    if isinstance(src, Table):
        raw = src
    else:
        src = str(src)
        if src.endswith((".xml", ".vot")):
            from astropy.io.votable import parse
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                raw = parse(src).get_first_table().to_table()
        else:
            raw = Table.read(src)
    out = {}
    for sid in np.unique(np.asarray(raw["source_id"])):
        out[int(sid)] = standardize_dr4(raw[np.asarray(raw["source_id"]) == sid])
    return out


def fetch_dr4_epoch_photometry(source_ids, cache_dir="cache/dr4_epoch_photometry", chunk=10,
                               retries=4, pause=60.0, between=3.0, **datalink_overrides):
    """Fetch DR4 epoch photometry with per-source caching; never dies on a failed request.

    Requests go out `chunk` sources at a time (small: DR4 epoch files are large, and big
    requests get dropped by a busy archive with "Remote end closed connection"). A request
    is retried `retries` times, waiting pause, 2*pause, ... seconds. If it still fails, its
    sources are skipped for this run (not marked empty) and the next batch is tried, so
    rerunning the same command fetches only what is still missing.

    Each source is cached as <cache_dir>/<source_id>.ecsv. Sources the archive answers with
    no data are listed in <cache_dir>/_empty.txt and not re-requested.
    Returns {source_id: standard table} for every source now in the cache.
    """
    import sys
    import time
    from . import datalink
    from .datalink import iter_tables, split_by_source

    say = lambda m: print(m, file=sys.__stdout__, flush=True)
    p = {**DR4_DATALINK, **datalink_overrides}
    cache = Path(cache_dir); cache.mkdir(parents=True, exist_ok=True)
    empty_file = cache / "_empty.txt"
    empty = set(int(x) for x in empty_file.read_text().split()) if empty_file.exists() else set()
    ids = [int(s) for s in source_ids]
    todo = [s for s in ids if s not in empty and not (cache / f"{s}.ecsv").exists()]
    say(f"DR4 epoch photometry: {len(ids) - len(todo)} of {len(ids)} already cached, "
        f"{len(todo)} to fetch in batches of {chunk}")

    failed = []
    for i in range(0, len(todo), chunk):
        block = todo[i:i + chunk]
        try:
            res, _ = datalink.load(block, p["retrieval_type"], p["data_release"], structures=p["structures"],
                                   retries=retries, pause=pause)
        except Exception as exc:
            failed += block
            say(f"  batch {i // chunk + 1}: gave up after {retries} tries "
                f"({type(exc).__name__}: {str(exc).splitlines()[0][:80]}); continuing")
            continue
        got = set()
        for key, raw in iter_tables(res):
            for sid, sub in split_by_source(raw, key).items():
                standardize_dr4(sub).write(cache / f"{sid}.ecsv", overwrite=True)
                got.add(sid)
        new_empty = set(block) - got
        if new_empty:
            empty |= new_empty
            if empty_file.exists():     # merge what parallel fetchers (scripts/prefetch_dr4.py) wrote
                empty |= set(int(x) for x in empty_file.read_text().split())
            empty_file.write_text("\n".join(map(str, sorted(empty))))
        say(f"  batch {i // chunk + 1}/{(len(todo) + chunk - 1) // chunk}: {len(got)} fetched")
        time.sleep(between)
    if failed:
        say(f"  {len(failed)} sources not fetched this time: rerun the same command to retry them")

    out = {}
    for s in ids:
        q = cache / f"{s}.ecsv"
        if q.exists():
            out[s] = Table.read(q)
    return out


def per_transit_g_noise_forecast(gmag, n_transits=70, release="dr4"):
    """Rough per-transit G uncertainty [mag] from PyGaia's mean-magnitude error model.

    sigma_transit ~ sigma_mean * sqrt(N). Ignores calibration floors that do not
    average down, so treat as a forecast and compare with real g_flux_error.
    """
    from pygaia.errors.photometric import magnitude_uncertainty
    g = np.clip(np.atleast_1d(np.asarray(gmag, float)), 4.0, 21.0)
    return magnitude_uncertainty("g", g, release=release) / 1000.0 * np.sqrt(n_transits)