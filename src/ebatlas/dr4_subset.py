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


PREFETCH_TIERS = ("core", "ab", "rest")


def prefetch_order(xm3, xm4, graded=None, diagnostics=None):
    """DR4 source IDs to fetch, best first, as a Table (eb_id, dr4_source_id, tier).

    Every EB in the stage-1 file whose DR4 counterpart has epoch photometry (the same set
    `ebatlas-build --release dr4` fetches), in three tiers: 'core' = clean core from
    refit_diagnostics (if given), 'ab' = other refit grades A/B (if `graded` given),
    'rest' = everything else. A source shared by several EBs appears once, in its best tier.
    """
    from .refit_diagnostics import clean_core
    by4 = {int(r["dr3_source_id"]): r for r in xm4}
    core = set()
    if diagnostics is not None:
        core = {str(e) for e in diagnostics["eb_id"][clean_core(diagnostics)]}
    ab = set()
    if graded is not None:
        g = np.asarray(graded["refit_grade"]).astype(str)
        ab = {str(e) for e in graded["eb_id"][np.isin(g, ["A", "B"])]}
    best = {}
    for r in xm3:
        d3 = int(r["dr3_source_id"])
        m = by4.get(d3) if d3 > 0 else None
        if m is None or not _truthy(m["has_epoch_photometry"]):
            continue
        eb = str(r["eb_id"]); sid = int(m["dr4_source_id"])
        tier = 0 if eb in core else (1 if eb in ab else 2)
        if sid not in best or tier < best[sid][1]:
            best[sid] = (eb, tier)
    rows = sorted(((t, eb, sid) for sid, (eb, t) in best.items()))
    return Table({"eb_id": [r[1] for r in rows], "dr4_source_id": np.array([r[2] for r in rows], dtype=np.int64),
                  "tier": [PREFETCH_TIERS[r[0]] for r in rows]})


def shard(order, i, n):
    """Shard i of n, interleaved so every shard starts with the best tier."""
    return order[i::n]

def _valid_id(v):
    try:
        return None if np.ma.is_masked(v) or int(v) <= 0 else int(v)
    except (TypeError, ValueError):
        return None


def dr4_ids_by_eb(cat, xm4, xm3=None):
    """{eb_id: DR4 source ID} through the DR3 ID: the catalog's own dr3_source_id column (the M&Ms
    publish one) first, else the stage-1 file xm3 (eb_id, dr3_source_id). No triage needed: this is
    the route for steps that only need to know which DR4 source an EB is (11 --no-triage, 17)."""
    d3 = {}
    if "dr3_source_id" in cat.colnames:
        for r in cat:
            i = _valid_id(r["dr3_source_id"])
            if i:
                d3[str(r["eb_id"])] = i
    if xm3 is not None and len(xm3):
        for r in xm3:
            i = _valid_id(r["dr3_source_id"])
            if i:
                d3.setdefault(str(r["eb_id"]), i)
    by4 = {}
    for r in xm4:
        a, b = _valid_id(r["dr3_source_id"]), _valid_id(r["dr4_source_id"])
        if a and b:
            by4.setdefault(a, b)
    return {eb: by4[i] for eb, i in d3.items() if i in by4}
