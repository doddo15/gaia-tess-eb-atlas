"""Release-day DR4 run on the subset we already have (refit ephemerides + cached TESS).

`dr4_crossmatch_all` maps every catalog EB's DR3 ID to DR4 once (cached to a file);
`select_subset` keeps the EBs that have a refit ephemeris of the required grade, a cached
TESS light curve and DR4 epoch photometry, and (by default) well-defined eclipses, i.e. a
detached-like system with a measured primary eclipse width between 0.003 and 0.2 of the
orbit. Near-sinusoidal systems (width ~0.5) are left out: their "eclipse" is the whole
orbit, timing is ill-defined, and they dominated the first DR4 sample. Order: new in DR4
first, then wider eclipses first (more Gaia transits land in eclipse).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from astropy.table import Table


def _truthy(v):
    return str(v).strip().lower() in ("true", "1", "t", "yes")


def dr4_crossmatch_all(xm3, path, refresh=False):
    """DR3 -> DR4 for every matched EB in the stage-1 file; read from `path` if it exists."""
    from .crossmatch import dr3_to_dr4
    path = Path(path)
    if path.exists() and not refresh:
        return Table.read(path)
    d3 = sorted({int(x) for x in xm3["dr3_source_id"] if int(x) > 0})
    xm4 = dr3_to_dr4(d3)
    path.parent.mkdir(parents=True, exist_ok=True)
    xm4.write(path, overwrite=True)
    return xm4


DETACHED_WIDTH = (0.003, 0.2)


def select_subset(cat, xm3, xm4, tess_cache="cache/tess", require_refit=True, require_tess=True,
                  grades=("A",), detached_only=True):
    """Rows (eb_id, tic_id, dr3_source_id, dr4_source_id, dr4_has_epoch_photometry, new_in_dr4,
    dr3_eb_frequency, primary_width, ephem_source) for EBs worth a DR4 page now, best first.

    `cat` should already carry refit ephemerides (catalogs.apply_refit), which adds ephem_source.
    Returns (subset, counts) where counts explains every cut.
    """
    by_eb = {str(r["eb_id"]): r for r in cat}
    by3 = {str(r["eb_id"]): r for r in xm3}
    by4 = {int(r["dr3_source_id"]): r for r in xm4}
    cache = Path(tess_cache)
    counts = {"catalog": len(cat), "dr3_match": 0, "in_dr4": 0, "dr4_epoch_phot": 0, "refit": 0,
              "grade_" + "".join(grades or ()): 0, "detached": 0, "tess_cached": 0}
    rows = []
    for eb, r in by_eb.items():
        x = by3.get(eb)
        if x is None or int(x["dr3_source_id"]) <= 0:
            continue
        counts["dr3_match"] += 1
        m = by4.get(int(x["dr3_source_id"]))
        if m is None:
            continue
        counts["in_dr4"] += 1
        if not _truthy(m["has_epoch_photometry"]):
            continue
        counts["dr4_epoch_phot"] += 1
        src = str(r["ephem_source"]) if "ephem_source" in cat.colnames else "catalog"
        if require_refit and src != "refit":
            continue
        counts["refit"] += 1
        if require_refit and "refit_grade" in cat.colnames and grades and str(r["refit_grade"]) not in grades:
            continue
        counts["grade_" + "".join(grades)] = counts.get("grade_" + "".join(grades), 0) + 1
        w = float(r["primary_width"]) if np.isfinite(float(r["primary_width"])) else np.nan
        if detached_only and not (DETACHED_WIDTH[0] < w < DETACHED_WIDTH[1]):
            continue
        counts["detached"] = counts.get("detached", 0) + 1
        if require_tess and not (cache / f"TIC{int(r['tic_id'])}.npz").exists():
            continue
        counts["tess_cached"] += 1
        had3 = _truthy(x["dr3_has_epoch_photometry"]) if "dr3_has_epoch_photometry" in xm3.colnames else False
        rows.append({"eb_id": eb, "tic_id": int(r["tic_id"]), "dr3_source_id": int(x["dr3_source_id"]),
                     "dr4_source_id": int(m["dr4_source_id"]), "dr4_has_epoch_photometry": True,
                     "new_in_dr4": not had3,
                     "dr3_eb_frequency": float(x["dr3_eb_frequency"]) if "dr3_eb_frequency" in xm3.colnames
                     and np.isfinite(float(x["dr3_eb_frequency"])) else np.nan,
                     "primary_width": float(r["primary_width"]) if np.isfinite(float(r["primary_width"])) else np.nan,
                     "ephem_source": src,
                     "refit_grade": str(r["refit_grade"]) if "refit_grade" in cat.colnames else ""})
    if not rows:
        return Table(), counts
    sub = Table(rows=rows)
    w = np.nan_to_num(np.asarray(sub["primary_width"], float), nan=0.0)
    order = np.lexsort((-w, ~np.asarray(sub["new_in_dr4"], bool)))     # new first, then widest eclipses
    return sub[order], counts
