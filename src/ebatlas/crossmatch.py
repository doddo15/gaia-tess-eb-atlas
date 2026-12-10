"""TIC -> Gaia cross-matching and Gaia-side context queries.

Two stages:
  1. Pre-release (runs now): TIC -> DR3 from the published Hardegree-Ullman et al. (2026)
     table when available, else TIC v8.2 (Gaia DR2 IDs) -> gaiadr3.dr2_neighbourhood -> DR3,
     plus DR3 context. `prepare_dr3_crossmatch` writes this to a file.
  2. Release day: DR3 -> DR4 via the DR4 `dr3_neighbourhood` table, joined with
     `all_source_flags.has_epoch_photometry`. `dr3_to_dr4` does it in one
     uploaded-table query.
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table, vstack

from .gaia_epochs import _chunks


def tic_to_gaia_dr2(tic_ids, chunk=500):
    """Return Table(tic_id, gaia_dr2_id) from the TIC at MAST."""
    from astroquery.mast import Catalogs

    rows = []
    ids = [str(int(t)) for t in tic_ids]
    for block in _chunks(ids, chunk):
        tab = Catalogs.query_criteria(catalog="TIC", ID=block)
        for r in tab:
            g = r["GAIA"]
            if g is not None and not np.ma.is_masked(g) and str(g).strip():
                rows.append((int(r["ID"]), int(g)))
    return Table(rows=rows, names=("tic_id", "gaia_dr2_id"), dtype=(np.int64, np.int64))


import re as _re

# Waits (s) before each retry of a query refused for load (429 Too Many Requests, 5xx).
# Release-day archives throttle hard, so these are long. Override: export EBATLAS_RETRY_WAITS=30,60
ADQL_RETRY_WAITS = [60, 120, 300, 600, 900]
ADQL_PAUSE_S = 3.0          # pause between consecutive queries, to stay under the rate limit
_TRANSIENT = _re.compile(r"\b(429|5\d\d)\b|Too Many Requests|Service Unavailable|Bad Gateway|"
                         r"Gateway Time-?out|timed? ?out|Connection ?(Error|reset|aborted)|"
                         r"Max retries exceeded|RemoteDisconnected", _re.I)


def _adql(query, waits=None, sleep=None, output_format="votable"):
    """Run an async ADQL job; retry with growing waits (plus jitter) on 429 / 5xx / timeouts.

    Permanent errors (bad query, unknown table) are raised immediately. output_format: anything
    the archive serves ("votable", "ecsv", "csv"); ecsv/csv avoid astropy's VOTable parser, which
    refuses some DR4 column declarations (e.g. arraysize '50x' in nss_two_body_orbit).
    """
    import os, random, sys, time
    from astroquery.gaia import Gaia
    sleep = sleep or time.sleep
    if waits is None:
        env = os.environ.get("EBATLAS_RETRY_WAITS")
        waits = [int(x) for x in env.split(",") if x.strip()] if env else ADQL_RETRY_WAITS
    for attempt in range(len(waits) + 1):
        try:
            res = (Gaia.launch_job_async(query) if output_format == "votable"
                   else Gaia.launch_job_async(query, output_format=output_format)).get_results()
            sleep(ADQL_PAUSE_S)
            return res
        except Exception as exc:
            if not _TRANSIENT.search(f"{exc!r} {exc}") or attempt == len(waits):
                raise
            w = waits[attempt] + random.uniform(0, 15)
            print(f"  archive busy ({str(exc).splitlines()[0][:60]}); retry {attempt + 1}/{len(waits)} "
                  f"in {w:.0f} s", file=sys.__stderr__, flush=True)
            sleep(w)


def dr2_to_dr3(dr2_ids, chunk=2000):
    """All DR3 counterparts per DR2 ID, with a `best` flag (closest match).

    DR2 sources can split into several DR3 sources; keep all and flag
    ambiguous cases rather than silently choosing one.
    """
    parts = []
    ids = [int(i) for i in dr2_ids]
    for block in _chunks(ids, chunk):
        q = f"""
        SELECT dr2_source_id, dr3_source_id, angular_distance, magnitude_difference
        FROM gaiadr3.dr2_neighbourhood
        WHERE dr2_source_id IN ({",".join(map(str, block))})
        """
        parts.append(_adql(q))
    t = vstack(parts) if parts else Table()
    if len(t):
        t.sort(["dr2_source_id", "angular_distance"])
        first = np.r_[True, t["dr2_source_id"][1:] != t["dr2_source_id"][:-1]]
        t["best"] = first
    return t


def dr3_context(source_ids, chunk=2000):
    """RUWE, NSS flag, and whether Gaia DR3 already flagged the source as an EB."""
    parts = []
    ids = [int(i) for i in source_ids]
    for block in _chunks(ids, chunk):
        q = f"""
        SELECT s.source_id, s.ra, s.dec, s.phot_g_mean_mag, s.bp_rp, s.ruwe,
               s.non_single_star, s.phot_variable_flag, s.has_epoch_photometry,
               c.best_class_name, e.frequency AS dr3_eb_frequency
        FROM gaiadr3.gaia_source AS s
        LEFT JOIN gaiadr3.vari_classifier_result AS c ON s.source_id = c.source_id
        LEFT JOIN gaiadr3.vari_eclipsing_binary AS e ON s.source_id = e.source_id
        WHERE s.source_id IN ({",".join(map(str, block))})
        """
        parts.append(_adql(q))
    return vstack(parts) if parts else Table()


def gaia_neighbours(ra, dec, radius_arcsec=42.0, gmax=None):
    """All DR3 sources within radius (default ~2 TESS pixels).

    Any of these could be the true host of a TESS eclipse signal; with DR4
    epoch photometry for all of them, Gaia can say which one actually dips.
    """
    cut = f"AND phot_g_mean_mag < {gmax}" if gmax is not None else ""
    q = f"""
    SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, ruwe,
           DISTANCE(POINT({ra}, {dec}), POINT(ra, dec)) * 3600 AS sep_arcsec
    FROM gaiadr3.gaia_source
    WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({ra}, {dec}, {radius_arcsec / 3600.0}))
    {cut}
    ORDER BY phot_g_mean_mag
    """
    return _adql(q)


def _launch_with_upload(query, ids, colname, table_name="ids"):
    """Run ADQL against an uploaded one-column table (avoids huge IN (...) lists)."""
    import tempfile
    from astropy.io.votable import from_table, writeto
    from astroquery.gaia import Gaia

    up = Table({colname: np.asarray(ids, dtype=np.int64)})
    with tempfile.NamedTemporaryFile(suffix=".xml", delete=False) as fh:
        writeto(from_table(up), fh.name)
        job = Gaia.launch_job_async(query, upload_resource=fh.name, upload_table_name=table_name)
    return job.get_results()


def positional_dr3_match(ra, dec, radius_arcsec=2.0):
    """Fallback for TIC entries without a Gaia DR2 ID: nearest DR3 source within radius.

    TIC positions are J2000; for high proper-motion stars widen the radius.
    """
    q = f"""
    SELECT TOP 1 source_id, phot_g_mean_mag,
           DISTANCE(POINT({ra}, {dec}), POINT(ra, dec)) * 3600 AS sep_arcsec
    FROM gaiadr3.gaia_source
    WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({ra}, {dec}, {radius_arcsec / 3600.0}))
    ORDER BY sep_arcsec
    """
    t = _adql(q)
    return (int(t["source_id"][0]), float(t["sep_arcsec"][0])) if len(t) else (None, np.nan)


# --- Stage 1 option: the published TIC / Gaia DR3 cross-match ------------------------
# Hardegree-Ullman et al. 2026, RNAAS 10, 77 (ExoFOP, doi:10.26134/exofop6).
# Built from TIC v8.2 + gaiadr3.dr2_neighbourhood with cuts: angular distance < 100 mas
# and |delta G| <= 0.2 mag. Column names in the download are not known here, so they are
# auto-detected; pass `columns=` to override.
HU26_CUTS = {"max_dist_mas": 100.0, "max_abs_dmag": 0.2}
_HU26_PATTERNS = {
    "tic_id": ("tic",),
    "gaia_dr2_id": ("dr2",),
    "dr3_source_id": ("dr3",),
    "angular_distance_mas": ("dist", "angular", "sep"),
    "g_mag_difference": ("mag", "dg", "delta"),
}


def _detect_columns(names):
    low = {n: n.lower().replace(" ", "_") for n in names}
    out = {}
    for std, keys in _HU26_PATTERNS.items():
        for n, l in low.items():
            if n in out.values():
                continue
            if any(k in l for k in keys):
                out[std] = n
                break
    missing = {"tic_id", "dr3_source_id"} - set(out)
    if missing:
        raise ValueError(f"Could not find columns {missing} among {list(names)}; pass columns=")
    return out


def load_tic_dr3_table(path, tic_ids, columns=None):
    """Rows of the TIC/DR3 cross-match table for the given TIC IDs, without loading 33 GB.

    Uses Polars' lazy scan (CSV, gzipped CSV, Parquet; globs allowed), so only
    matching rows are materialised. Returns Table(tic_id, gaia_dr2_id, dr3_source_id,
    angular_distance_mas, g_mag_difference).
    """
    import polars as pl

    path = str(path)
    lf = pl.scan_parquet(path) if path.endswith(".parquet") else pl.scan_csv(path, infer_schema_length=10000)
    names = lf.collect_schema().names()
    cols = columns or _detect_columns(names)
    tics = [int(t) for t in np.unique(np.asarray(tic_ids))]
    df = (lf.select([pl.col(c).alias(k) for k, c in cols.items()])
            .filter(pl.col("tic_id").cast(pl.Int64).is_in(tics))
            .collect())
    t = Table({k: df[k].to_numpy() for k in df.columns})
    for k in ("tic_id", "gaia_dr2_id", "dr3_source_id"):
        if k in t.colnames:
            t[k] = np.asarray(t[k]).astype(np.int64)
    return t


def _best_per(key, t, dist_col):
    """{key: (best_row, n_rows)} choosing the smallest distance."""
    out = {}
    for r in t:
        k = int(r[key]); d = float(r[dist_col]) if dist_col in t.colnames else 0.0
        if k not in out:
            out[k] = (r, 1, d)
        else:
            best, n, bd = out[k]
            out[k] = (r, n + 1, d) if d < bd else (best, n + 1, bd)
    return {k: (v[0], v[1]) for k, v in out.items()}


def prepare_dr3_crossmatch(cat, positional_fallback=True, tic_dr3=None):
    """Stage 1: one row per catalog EB with its DR3 source_id and DR3 context.

    Match order, recorded in `match_method`:
      'catalog'     -- the catalog's own DR3 ID (a `dr3_source_id` column > 0, e.g. the M&M
                       catalog's Table 1); no distance or magnitude difference, so
                       `passes_hu26_cuts` is False for these,
      'hu26'        -- the published TIC/DR3 table (pass a path as `tic_dr3`),
      'tic_dr2'     -- TIC -> DR2 (MAST) -> gaiadr3.dr2_neighbourhood, closest match, no cuts,
      'positional'  -- nearest DR3 source within 2 arcsec of the TIC position,
      'none'.
    `passes_hu26_cuts` applies the paper's quality cuts to every match that has
    distance and magnitude difference, so query matches can be compared fairly.
    `shared_dr3_id` marks DR3 sources claimed by more than one TIC (TIC v7->v8 artifact).
    """
    tics = np.unique(np.asarray(cat["tic_id"]))
    found = {}   # tic -> dict
    if "dr3_source_id" in cat.colnames:
        for r in cat:
            d3 = int(r["dr3_source_id"]) if not np.ma.is_masked(r["dr3_source_id"]) else -1
            if d3 > 0:
                found.setdefault(int(r["tic_id"]), {"dr3_source_id": d3, "n_dr3_candidates": 1,
                                                    "match_method": "catalog"})
    if tic_dr3 is not None:
        hu = tic_dr3 if isinstance(tic_dr3, Table) else load_tic_dr3_table(tic_dr3, tics)
        for tic, (r, n) in _best_per("tic_id", hu, "angular_distance_mas").items():
            if tic in found:                 # the catalog's own ID comes first
                continue
            found[tic] = {"gaia_dr2_id": int(r["gaia_dr2_id"]) if "gaia_dr2_id" in hu.colnames else -1,
                          "dr3_source_id": int(r["dr3_source_id"]), "n_dr3_candidates": n,
                          "angular_distance_mas": float(r["angular_distance_mas"]) if "angular_distance_mas" in hu.colnames else np.nan,
                          "g_mag_difference": float(r["g_mag_difference"]) if "g_mag_difference" in hu.colnames else np.nan,
                          "match_method": "hu26"}

    todo = [int(t) for t in tics if int(t) not in found]
    if todo:
        tic2 = tic_to_gaia_dr2(todo)
        t2 = {int(r["tic_id"]): int(r["gaia_dr2_id"]) for r in tic2}
        nb = dr2_to_dr3(list(t2.values())) if t2 else Table()
        per = _best_per("dr2_source_id", nb, "angular_distance") if len(nb) else {}
        for tic, d2 in t2.items():
            if d2 in per:
                r, n = per[d2]
                found[tic] = {"gaia_dr2_id": d2, "dr3_source_id": int(r["dr3_source_id"]), "n_dr3_candidates": n,
                              "angular_distance_mas": float(r["angular_distance"]),
                              "g_mag_difference": float(r["magnitude_difference"]), "match_method": "tic_dr2"}

    rows = []
    for r in cat:
        tic = int(r["tic_id"])
        rec = {"eb_id": r["eb_id"], "tic_id": tic, "gaia_dr2_id": -1, "dr3_source_id": -1, "n_dr3_candidates": 0,
               "angular_distance_mas": np.nan, "g_mag_difference": np.nan, "match_method": "none"}
        rec.update(found.get(tic, {}))
        if rec["dr3_source_id"] < 0 and positional_fallback and np.isfinite(r["ra"]):
            d3, sep = positional_dr3_match(float(r["ra"]), float(r["dec"]))
            if d3 is not None:
                rec.update(dr3_source_id=d3, n_dr3_candidates=1, angular_distance_mas=sep * 1000.0,
                           match_method="positional")
        rows.append(rec)
    xm = Table(rows=rows)
    dist, dmag = np.asarray(xm["angular_distance_mas"], float), np.asarray(xm["g_mag_difference"], float)
    xm["passes_hu26_cuts"] = (dist < HU26_CUTS["max_dist_mas"]) & (np.abs(dmag) <= HU26_CUTS["max_abs_dmag"])
    d3 = np.asarray(xm["dr3_source_id"])
    tic_per_d3 = {}
    for t, d in zip(np.asarray(xm["tic_id"]), d3):
        if d > 0:
            tic_per_d3.setdefault(int(d), set()).add(int(t))
    xm["shared_dr3_id"] = [d > 0 and len(tic_per_d3[int(d)]) > 1 for d in d3]

    ids = sorted({int(x) for x in d3 if x > 0})
    ctx = dr3_context(ids)
    by = {int(c["source_id"]): c for c in ctx}
    for col in ("ruwe", "non_single_star", "has_epoch_photometry", "best_class_name", "dr3_eb_frequency"):
        vals = []
        for d in d3:
            c = by.get(int(d))
            v = c[col] if c is not None and col in c.colnames else None
            missing = v is None or np.ma.is_masked(v)
            default = {"best_class_name": "", "has_epoch_photometry": False}.get(col, np.nan)
            vals.append(default if missing else v)
        xm[f"dr3_{col}" if not col.startswith("dr3_") else col] = vals
    return xm


# --- Stage 2: release day -------------------------------------------------------------
# Confirmed against the live archive on 2026-12-02: schema gaiadr4; dr3_neighbourhood has
# columns source_id (the DR4 ID), dr3_source_id, angular_distance, magnitude_difference,
# proper_motion_propagation, probable_match.
DR4_XMATCH = {
    "schema": "gaiadr4",
    "table": "dr3_neighbourhood",
    "dr3_col": "dr3_source_id",
    "dr4_col": "source_id",
    "dist_col": "angular_distance",
    "dmag_col": "magnitude_difference",
    "probable_col": "probable_match",
}
# Optional membership checks: each is its own query, so a table that does not exist (or is
# named differently) costs a warning, not the cross-match.
DR4_MEMBERSHIP = ("gaia_source", "vari_eclipsing_binary", "nss_two_body_orbit", "nss_acceleration_astro",
                  "rvs_two_body_orbit", "nss_multiple_orbits")


def _in_list_query(template, ids, chunk=2000, output_format=None):
    """Run `template` (with an {ids} placeholder) over chunks of an ID list; vstack results."""
    parts = []
    ids = [int(i) for i in ids]
    kw = {"output_format": output_format} if output_format else {}
    for block in _chunks(ids, chunk):
        parts.append(_adql(template.format(ids=",".join(map(str, block))), **kw))
    parts = [p for p in parts if len(p)]
    return vstack(parts) if parts else Table()


def _bool_col(col):
    a = np.ma.filled(np.ma.asarray(col), False)
    if a.dtype.kind in "US":
        return np.isin(np.char.lower(np.char.strip(a.astype(str))), ["true", "t", "1"])
    return a.astype(bool)


def dr4_neighbours(dr3_ids, cfg=None):
    """All DR4 candidates for each DR3 ID: dr3_source_id, dr4_source_id, angular_distance,
    magnitude_difference, probable_match."""
    c = {**DR4_XMATCH, **(cfg or {})}
    q = (f"SELECT {c['dr3_col']} AS dr3_source_id, {c['dr4_col']} AS dr4_source_id, "
         f"{c['dist_col']} AS angular_distance, {c['dmag_col']} AS magnitude_difference, "
         f"{c['probable_col']} AS probable_match "
         f"FROM {c['schema']}.{c['table']} WHERE {c['dr3_col']} IN ({{ids}})")
    return _in_list_query(q, dr3_ids)


def resolve_dr4_matches(t):
    """One DR4 counterpart per DR3 ID: a probable_match first, then the smallest distance.

    Adds n_dr4_candidates and best_is_probable_match. Ambiguous cases are kept but counted.
    """
    if len(t) == 0:
        return t
    t = t.copy()
    prob = _bool_col(t["probable_match"]) if "probable_match" in t.colnames else np.zeros(len(t), bool)
    t["_rank"] = (~prob).astype(int)
    t.sort(["dr3_source_id", "_rank", "angular_distance"])
    d3 = np.asarray(t["dr3_source_id"])
    first = np.r_[True, d3[1:] != d3[:-1]]
    counts = dict(zip(*np.unique(d3, return_counts=True)))
    out = t[first]
    out["n_dr4_candidates"] = [int(counts[int(x)]) for x in out["dr3_source_id"]]
    out["best_is_probable_match"] = out["_rank"] == 0
    out.remove_column("_rank")
    if "probable_match" in out.colnames:
        out.remove_column("probable_match")
    return out


def dr4_flags(dr4_ids, schema="gaiadr4"):
    """all_source_flags rows for DR4 IDs (all columns; we do not guess names).

    Returns (table, column used for epoch-photometry availability or None).
    """
    t = _in_list_query(f"SELECT * FROM {schema}.all_source_flags WHERE source_id IN ({{ids}})", dr4_ids)
    return t, flags_epoch_photometry_column(t)


def dr4_membership(dr4_ids, table, schema="gaiadr4"):
    """Set of DR4 IDs present in `table`, or None if the query fails (table missing/renamed)."""
    import warnings
    try:
        t = _in_list_query(f"SELECT source_id FROM {schema}.{table} WHERE source_id IN ({{ids}})", dr4_ids)
    except Exception as exc:
        warnings.warn(f"membership check skipped: {schema}.{table} ({str(exc).splitlines()[0][:120]})")
        return None
    return {int(x) for x in t["source_id"]} if len(t) else set()


def dr3_to_dr4(dr3_ids, cfg=None, membership=DR4_MEMBERSHIP):
    """Stage 2: DR3 IDs -> best DR4 counterpart + epoch-photometry availability + memberships.

    Columns: dr3_source_id, dr4_source_id, angular_distance, magnitude_difference,
    n_dr4_candidates, best_is_probable_match, has_epoch_photometry (bool, or all False with a
    warning if all_source_flags has no such column), flag_* (all_source_flags has_* columns),
    in_<table> for each membership table (masked -> table unavailable).
    """
    c = {**DR4_XMATCH, **(cfg or {})}
    best = resolve_dr4_matches(dr4_neighbours(dr3_ids, c))
    if len(best) == 0:
        return best
    d4 = [int(x) for x in best["dr4_source_id"]]
    flags, _ = dr4_flags(d4, c["schema"])
    return assemble_dr4_xmatch(best, flags, {tbl: dr4_membership(d4, tbl, c["schema"]) for tbl in membership})


def flags_epoch_photometry_column(flags):
    """Name of the all_source_flags column that says a source has epoch photometry, or None."""
    if not len(flags):
        return None
    low = {c.lower(): c for c in flags.colnames}
    return low.get("has_epoch_photometry") or next(
        (c for l, c in low.items() if "epoch_photometry" in l and "ccd" not in l), None)


def assemble_dr4_xmatch(best, flags, memberships):
    """The stage-2 table from its pieces, whatever their source (archive queries or a local copy).

    best: resolve_dr4_matches output; flags: all_source_flags rows (source_id + has_* columns);
    memberships: {table: set of DR4 IDs in it, or None if unknown}.
    """
    import warnings
    best = best.copy()
    d4 = [int(x) for x in best["dr4_source_id"]]
    col = flags_epoch_photometry_column(flags)
    fl = {int(r["source_id"]): r for r in flags} if len(flags) else {}
    if col is None:
        warnings.warn("all_source_flags has no epoch-photometry column; columns are: "
                      + ", ".join(flags.colnames[:40] if len(flags) else []))
    best["has_epoch_photometry"] = [bool(_bool_col([fl[i][col]])[0]) if (col and i in fl) else False for i in d4]
    for fc in (flags.colnames if len(flags) else []):
        if fc.lower().startswith("has_") and fc != col:
            best[f"flag_{fc.lower()}"] = [bool(_bool_col([fl[i][fc]])[0]) if i in fl else False for i in d4]
    for tbl, mem in memberships.items():
        if mem is None:
            best[f"in_{tbl}"] = np.ma.masked_all(len(best), dtype=bool)
        else:
            best[f"in_{tbl}"] = [i in mem for i in d4]
    return best


def add_dr4_memberships(xm4, tables=DR4_MEMBERSHIP, schema="gaiadr4", refresh=False):
    """Add in_<table> columns to a cached DR3->DR4 match without redoing the match.

    Only tables whose column is missing (or entirely masked, i.e. the earlier query failed) are
    queried, unless `refresh`. Returns (table, list of tables queried).
    """
    xm4 = xm4.copy()
    d4 = [int(x) for x in xm4["dr4_source_id"] if int(x) > 0]
    done = []
    for tbl in tables:
        col = f"in_{tbl}"
        if col in xm4.colnames and not refresh and not np.all(np.ma.getmaskarray(xm4[col])):
            continue
        mem = dr4_membership(d4, tbl, schema)
        if mem is None:
            xm4[col] = np.ma.masked_all(len(xm4), dtype=bool)
        else:
            xm4[col] = [int(i) in mem for i in xm4["dr4_source_id"]]
        done.append(tbl)
    return xm4, done


DR3_PROPERTY_COLUMNS = ("phot_g_mean_mag", "bp_rp", "parallax", "parallax_error", "ruwe",
                        "teff_gspphot", "distance_gspphot")


def dr3_properties(dr3_ids, columns=DR3_PROPERTY_COLUMNS):
    """Gaia DR3 gaia_source columns for population studies (magnitude, colour, parallax, Teff)."""
    cols = ", ".join(columns)
    return _in_list_query(f"SELECT source_id, {cols} FROM gaiadr3.gaia_source WHERE source_id IN ({{ids}})",
                          dr3_ids)


def dr4_day_one_summary(xm3, xm4):
    """Human-readable day-one statistics joining the stage-1 (DR3) and DR4 cross-matches."""
    by4 = {int(r["dr3_source_id"]): r for r in xm4}
    d3 = np.asarray(xm3["dr3_source_id"], dtype=np.int64)
    matched3 = d3 > 0
    had3 = _bool_col(xm3["dr3_has_epoch_photometry"]) if "dr3_has_epoch_photometry" in xm3.colnames \
        else np.zeros(len(xm3), bool)
    eb3 = np.isfinite(np.asarray(xm3["dr3_eb_frequency"], float)) if "dr3_eb_frequency" in xm3.colnames \
        else np.zeros(len(xm3), bool)
    in4 = np.array([int(x) in by4 for x in d3])
    has4 = np.array([bool(by4[int(x)]["has_epoch_photometry"]) if int(x) in by4 else False for x in d3])
    lines = [f"{len(xm3)} catalog EBs; {matched3.sum()} with a DR3 ID; {in4.sum()} of those found in DR4",
             f"  DR4 epoch photometry: {has4.sum()}",
             f"    of which had NO DR3 epoch photometry (new in DR4): {np.sum(has4 & ~had3)}",
             f"    of which DR3 had already classified as EB: {np.sum(has4 & eb3)}"]
    if len(xm4):
        lines.append(f"  more than one DR4 candidate: {np.sum(np.asarray(xm4['n_dr4_candidates']) > 1)}; "
                     f"best match not flagged probable_match: {np.sum(~np.asarray(xm4['best_is_probable_match']))}")
        for c in xm4.colnames:
            if c.startswith("in_"):
                v = np.ma.asarray(xm4[c])
                if np.ma.getmaskarray(v).all():
                    lines.append(f"  {c[3:]}: table not available (check its name)")
                else:
                    lines.append(f"  in {c[3:]}: {int(np.sum(np.ma.filled(v, False)))} of {len(xm4)}")
    return "\n".join(lines)