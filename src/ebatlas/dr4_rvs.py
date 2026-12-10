"""Gaia DR4 epoch radial velocities: read, cache, standardize.

Two DataLink products (layouts confirmed Dec 9, 2026):
  EPOCH_PARAMETERS_RVS_SINGLE  one velocity per transit (single-star model): radial_velocity,
      radial_velocity_error, rv_validity_flag, outlier_status, obs_time_rv, obs_time_bary_corr, ...
  EPOCH_PARAMETERS_RVS_DOUBLE  two velocities per transit for stars treated as SB2:
      radial_velocity_primary/_secondary (+ _error, rv_validity_flag_*), is_reordered,
      covariance_v1_v2, radial_velocity_single, ...
DATAMODEL_GAIA files hold many sources with a source_id column; DATAMODEL_STANDARD files hold one
source each, the ID only in the file name (datalink.split_by_source handles both).

Standard epoch-RV table (one row per transit): source_id, transit_id, kind ('single'/'double'),
time_gaia (obs_time_rv, d), bary_corr_s (obs_time_bary_corr in seconds), rv1, rv1_err, ok1, rv2,
rv2_err, ok2 (NaN / False for single), reordered, assumed_sb2, outlier_status, template_teff1,
template_teff2 (the RVS templates Gaia used, DOUBLE only: low values flag M dwarfs), grvs_mag, snr.

Velocities are already barycentric (rad_vel_bary_corr is the correction that was applied). Whether
obs_time_rv is already barycentric is not stated in the layout: obs_time_bary_corr (a few hundred
seconds) may have to be added. `btjd(tab, add_bary=...)` does either; scripts/12_rv_fit.py decides
from the data which fits the RV curves better (`--bary auto`).
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table

from .ephemeris import gaia_time_to_btjd

RETRIEVAL = {"single": "EPOCH_PARAMETERS_RVS_SINGLE", "double": "EPOCH_PARAMETERS_RVS_DOUBLE"}
DR4_RELEASE = "Gaia DR4"
STANDARD = ("source_id", "transit_id", "kind", "time_gaia", "bary_corr_s", "rv1", "rv1_err", "ok1",
            "rv2", "rv2_err", "ok2", "reordered", "assumed_sb2", "outlier_status", "template_teff1",
            "template_teff2", "grvs_mag", "snr")


def _get(tab, name, n, fill=np.nan, dtype=float):
    cols = {c.lower(): c for c in tab.colnames}
    if name not in cols:
        return np.full(n, fill, dtype=dtype)
    c = tab[cols[name]]
    if dtype is bool:
        a = np.ma.filled(np.ma.asarray(c), False)
        if a.dtype.kind in "US":
            return np.isin(np.char.lower(a.astype(str)), ("true", "1", "t"))
        return a.astype(bool)
    return np.asarray(np.ma.filled(np.ma.asarray(c, dtype=float), fill), dtype=dtype)


def standardize(tab, kind, source_id=None):
    """Raw SINGLE or DOUBLE table (one source) -> standard epoch-RV table."""
    n = len(tab)
    sid = _get(tab, "source_id", n, fill=-1, dtype=float)
    if source_id is not None:
        sid = np.full(n, source_id)
    out = Table()
    out["source_id"] = np.asarray(sid, np.int64)
    out["transit_id"] = _get(tab, "transit_id", n, fill=-1, dtype=float).astype(np.int64)
    out["kind"] = np.full(n, kind)
    out["time_gaia"] = _get(tab, "obs_time_rv", n)
    out["bary_corr_s"] = _get(tab, "obs_time_bary_corr", n, fill=0.0) * 1e-9
    if kind == "single":
        rv1, e1, v1 = _get(tab, "radial_velocity", n), _get(tab, "radial_velocity_error", n), \
            _get(tab, "rv_validity_flag", n, dtype=bool)
        rv2, e2, v2 = np.full(n, np.nan), np.full(n, np.nan), np.zeros(n, bool)
    elif kind == "double":
        rv1, e1, v1 = (_get(tab, "radial_velocity_primary", n), _get(tab, "radial_velocity_primary_error", n),
                       _get(tab, "rv_validity_flag_primary", n, dtype=bool))
        rv2, e2, v2 = (_get(tab, "radial_velocity_secondary", n), _get(tab, "radial_velocity_secondary_error", n),
                       _get(tab, "rv_validity_flag_secondary", n, dtype=bool))
    else:
        raise ValueError(f"kind must be 'single' or 'double', not {kind!r}")
    good = lambda r, e, v: v & np.isfinite(r) & np.isfinite(e) & (e > 0) & np.isfinite(out["time_gaia"])
    out["rv1"], out["rv1_err"], out["ok1"] = rv1, e1, good(rv1, e1, v1)
    out["rv2"], out["rv2_err"], out["ok2"] = rv2, e2, good(rv2, e2, v2)
    out["reordered"] = _get(tab, "is_reordered", n, dtype=bool)
    out["assumed_sb2"] = _get(tab, "rv_assumed_sb2", n, dtype=bool)
    out["outlier_status"] = _get(tab, "outlier_status", n, fill=0).astype(np.int16)
    out["template_teff1"] = _get(tab, "template_teff_primary", n)     # DOUBLE only: Gaia's template per star
    out["template_teff2"] = _get(tab, "template_teff_secondary", n)
    out["grvs_mag"] = _get(tab, "grvs_mag", n)
    out["snr"] = _get(tab, "expected_sig_to_noise", n)
    for c, u in (("time_gaia", "d"), ("bary_corr_s", "s"), ("rv1", "km/s"), ("rv1_err", "km/s"),
                 ("rv2", "km/s"), ("rv2_err", "km/s"), ("grvs_mag", "mag")):
        out[c].unit = u
    out.sort("time_gaia")
    return out


def btjd(tab, add_bary=True):
    """Transit times in BTJD; add_bary adds obs_time_bary_corr (see the module docstring)."""
    t = np.asarray(tab["time_gaia"], float)
    if add_bary:
        t = t + np.asarray(tab["bary_corr_s"], float) / 86400.0
    return gaia_time_to_btjd(t)


def fetch_epoch_rvs(source_ids, kind, cache_dir="cache/dr4_epoch_rvs", chunk=10, retries=4, pause=60.0,
                    between=3.0, structures=("DATAMODEL_GAIA", "DATAMODEL_STANDARD")):
    """Fetch DR4 epoch RVs (kind 'single' or 'double') with per-source caching.

    Same pattern as dr4_photometry.fetch_dr4_epoch_photometry: small batches, retries with growing
    waits, a failed batch is skipped (not marked empty) so a rerun fetches only what is missing.
    Cached as <cache_dir>/<source_id>_<kind>.ecsv; sources with no such product are listed in
    <cache_dir>/_empty_<kind>.txt. Returns {source_id: standard table} for the cached ones.
    """
    import sys
    import time
    from pathlib import Path
    from . import datalink
    from .datalink import iter_tables, split_by_source

    say = lambda m: print(m, file=sys.__stdout__, flush=True)
    cache = Path(cache_dir); cache.mkdir(parents=True, exist_ok=True)
    empty_file = cache / f"_empty_{kind}.txt"
    empty = set(int(x) for x in empty_file.read_text().split()) if empty_file.exists() else set()
    ids = [int(s) for s in source_ids]
    todo = [s for s in ids if s not in empty and not (cache / f"{s}_{kind}.ecsv").exists()]
    if todo:
        say(f"DR4 epoch RVs ({kind}): {len(ids) - len(todo)} of {len(ids)} known, {len(todo)} to fetch "
            f"in batches of {chunk}")
    failed = []
    for i in range(0, len(todo), chunk):
        block = todo[i:i + chunk]
        try:
            res, _ = datalink.load(block, RETRIEVAL[kind], DR4_RELEASE, structures=structures,
                                   retries=retries, pause=pause)
        except Exception as exc:
            failed += block
            say(f"  batch {i // chunk + 1}: gave up ({type(exc).__name__}: {str(exc).splitlines()[0][:80]}); continuing")
            continue
        got = set()
        for key, raw in iter_tables(res):
            for sid, sub in split_by_source(raw, key).items():
                standardize(sub, kind, source_id=sid).write(cache / f"{sid}_{kind}.ecsv", overwrite=True)
                got.add(int(sid))
        new_empty = set(block) - got
        if new_empty:
            empty |= new_empty
            if empty_file.exists():
                empty |= set(int(x) for x in empty_file.read_text().split())
            empty_file.write_text("\n".join(map(str, sorted(empty))))
        say(f"  batch {i // chunk + 1}/{(len(todo) + chunk - 1) // chunk}: {len(got)} with {kind} RVs")
        time.sleep(between)
    if failed:
        say(f"  {len(failed)} sources not fetched this time: rerun to retry them")
    return {s: Table.read(cache / f"{s}_{kind}.ecsv") for s in ids if (cache / f"{s}_{kind}.ecsv").exists()}