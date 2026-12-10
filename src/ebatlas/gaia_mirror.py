"""Use a Gaia DR4 extract from a local copy (the Flatiron mirror) instead of archive queries.

scripts/mirror_extract.py runs on the mirror and writes one <product>.parquet per DR4 table for our
sources. The functions here turn that folder into exactly the files the archive route makes, so
nothing downstream changes:

    epoch_photometry   -> cache/dr4_epoch_photometry/<id>.ecsv (+ _empty.txt)      atlas, 09
    rvs_epoch_single   -> cache/dr4_epoch_rvs/<id>_single.ecsv (+ _empty_single.txt)   12
    rvs_epoch_double   -> cache/dr4_epoch_rvs/<id>_double.ecsv (+ _empty_double.txt)   12
    nss_two_body_orbit, rvs_two_body_orbit -> data/<name>/dr4_<table>.ecsv              11
    dr3_neighbourhood + all_source_flags + membership tables -> data/<name>/dr4_xmatch.ecsv (06, 11)
    everything else (incl. RVS epoch spectra, epoch astrometry) stays as parquet in data/<name>/mirror/

The extract holds every requested source the mirror has, so a requested source with no rows is
recorded as having no data (the archive route does the same after an answered query).
Needs pyarrow (pip install pyarrow, or the [mirror] extra).
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import numpy as np
from astropy.table import MaskedColumn, Table

MEMBERSHIP_PRODUCTS = ("gaia_source", "vari_eclipsing_binary", "nss_two_body_orbit", "nss_acceleration_astro",
                       "rvs_two_body_orbit", "nss_multiple_orbits")


def read_parquet(path, columns=None):
    """Parquet -> astropy Table. List columns become 2-D arrays when every row has the same length,
    otherwise object columns of arrays; nulls become masked values."""
    import pyarrow as pa
    import pyarrow.parquet as pq
    t = pq.read_table(path, columns=columns)
    out = Table()
    for name in t.column_names:
        col = t.column(name).combine_chunks()
        if pa.types.is_list(col.type) or pa.types.is_large_list(col.type) or pa.types.is_fixed_size_list(col.type):
            vals = col.to_pylist()
            lens = {len(v) for v in vals if v is not None}
            arr = None
            if len(lens) == 1:
                n = lens.pop()
                try:
                    arr = np.array([v if v is not None else [None] * n for v in vals], dtype=float)
                except (TypeError, ValueError):     # e.g. lists of strings
                    arr = None
            if arr is not None:
                out[name] = arr
            else:
                arr = np.empty(len(vals), dtype=object)
                arr[:] = [np.asarray(v) if v is not None else np.array([]) for v in vals]
                out[name] = arr
            continue
        nulls = col.is_null().to_numpy(zero_copy_only=False)
        if pa.types.is_string(col.type) or pa.types.is_large_string(col.type):
            vals = np.asarray(col.fill_null("").to_pylist(), dtype=str)
        elif pa.types.is_boolean(col.type):
            vals = col.fill_null(False).to_numpy(zero_copy_only=False).astype(bool)
        elif pa.types.is_integer(col.type) and nulls.any():
            vals = col.fill_null(0).to_numpy(zero_copy_only=False)
        else:
            vals = col.to_numpy(zero_copy_only=False)
        out[name] = MaskedColumn(vals, mask=nulls) if nulls.any() else vals
    return out


def _groups(tab, key="source_id"):
    """{id: rows} for a table, without a Python loop over rows."""
    if not len(tab):
        return {}
    sid = np.asarray(tab[key], dtype=np.int64)
    order = np.argsort(sid, kind="stable")
    s = sid[order]
    cuts = np.flatnonzero(np.diff(s)) + 1
    return {int(s[a]): tab[order[a:b]] for a, b in zip(np.r_[0, cuts], np.r_[cuts, len(s)])}


def _ecsv_safe(t):
    """Copy that ECSV can write: ragged (object) columns become strings."""
    t = t.copy(copy_data=False)
    for c in t.colnames:
        if t[c].dtype == object:
            t[c] = [np.array2string(np.asarray(v), separator=",", max_line_width=10 ** 9) if v is not None else ""
                    for v in t[c]]
    return t


def _update_empty(path, ids):
    old = set(int(x) for x in path.read_text().split()) if path.exists() else set()
    new = old | {int(i) for i in ids}
    if new != old:
        path.write_text("\n".join(map(str, sorted(new))))
    return len(new - old)


def _write_per_source(groups, asked, cache, name_fmt, convert, empty_file, overwrite):
    cache.mkdir(parents=True, exist_ok=True)
    written = skipped = failed = 0
    for sid, rows in groups.items():
        f = cache / name_fmt.format(sid=sid)
        if f.exists() and not overwrite:
            skipped += 1
            continue
        try:
            convert(rows).write(f, overwrite=True)
            written += 1
        except Exception as exc:                       # keep going; report at the end
            failed += 1
            if failed <= 3:
                print(f"    {sid}: could not convert ({type(exc).__name__}: {exc})")
    none = [i for i in asked if int(i) not in groups]
    newly_empty = _update_empty(empty_file, none)
    return dict(sources_with_data=len(groups), written=written, kept_existing=skipped, failed=failed,
                no_data=len(none), newly_marked_no_data=newly_empty)


def import_epoch_photometry(extract, asked, cache="cache/dr4_epoch_photometry", overwrite=False):
    from .dr4_photometry import standardize_dr4
    f = Path(extract) / "epoch_photometry.parquet"
    g = _groups(read_parquet(f)) if f.exists() else {}
    return _write_per_source(g, asked, Path(cache), "{sid}.ecsv", standardize_dr4, Path(cache) / "_empty.txt", overwrite)


def import_epoch_rvs(extract, asked, kind, cache="cache/dr4_epoch_rvs", overwrite=False):
    from .dr4_rvs import standardize
    f = Path(extract) / f"rvs_epoch_{kind}.parquet"
    g = _groups(read_parquet(f)) if f.exists() else {}
    return _write_per_source(g, asked, Path(cache), "{sid}_" + kind + ".ecsv",
                             lambda rows: standardize(rows, kind), Path(cache) / f"_empty_{kind}.txt", overwrite)


def import_orbit_table(extract, table, out):
    """The whole <table>.parquet (our sources only) -> the step-11 cache file."""
    f = Path(extract) / f"{table}.parquet"
    if not f.exists():
        return None
    t = read_parquet(f)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    _ecsv_safe(t).write(out, overwrite=True)
    return dict(rows=len(t), sources=len(set(np.asarray(t["source_id"]).tolist())) if len(t) else 0)


def build_dr4_xmatch(extract, dr3_ids):
    """The stage-2 cross-match (as crossmatch.dr3_to_dr4 makes it) from the extract, or None
    when the extract has no dr3_neighbourhood table."""
    from .crossmatch import assemble_dr4_xmatch, resolve_dr4_matches
    ex = Path(extract)
    f = ex / "dr3_neighbourhood.parquet"
    if not f.exists():
        return None
    nb = read_parquet(f)
    nb = nb[np.isin(np.asarray(nb["dr3_source_id"], np.int64), np.asarray(list(dr3_ids), np.int64))]
    nb.rename_column("source_id", "dr4_source_id")
    keep = [c for c in ("dr3_source_id", "dr4_source_id", "angular_distance", "magnitude_difference", "probable_match")
            if c in nb.colnames]
    best = resolve_dr4_matches(nb[keep])
    flags = read_parquet(ex / "all_source_flags.parquet") if (ex / "all_source_flags.parquet").exists() else Table()
    mem = {}
    for p in MEMBERSHIP_PRODUCTS:
        q = ex / f"{p}.parquet"
        mem[p] = set(int(x) for x in read_parquet(q, columns=["source_id"])["source_id"]) if q.exists() else None
    return assemble_dr4_xmatch(best, flags, mem)


def import_extract(extract, paths, overwrite=False, epoch_cache="cache/dr4_epoch_photometry",
                   rv_cache="cache/dr4_epoch_rvs", log=print):
    """Everything in an extract folder -> the caches and files the pipeline reads. Returns a report dict."""
    ex = Path(extract)
    man = json.loads((ex / "manifest.json").read_text()) if (ex / "manifest.json").exists() else {}
    asked = [int(x) for x in np.atleast_1d(np.loadtxt(ex / "dr4_ids.txt", dtype=np.int64))] \
        if (ex / "dr4_ids.txt").exists() else []
    rep = {"extract": str(ex), "dr4_ids": len(asked)}

    # cross-match first (other steps read it); never silently replace an archive-made one
    targets = Path(paths.data_dir) / "mirror_targets.csv"
    if (ex / "dr3_neighbourhood.parquet").exists():
        d3 = []
        if targets.exists():
            tt = Table.read(targets, format="ascii.csv")
            d3 = [int(x) for x in tt["dr3_source_id"] if int(x) > 0]
        xm = build_dr4_xmatch(ex, d3) if d3 else None
        if xm is not None:
            dest = Path(paths.dr4_xmatch)
            if dest.exists() and not overwrite:
                dest = dest.with_name("dr4_xmatch_mirror.ecsv")
            xm.write(dest, overwrite=True)
            rep["dr4_xmatch"] = dict(file=str(dest), rows=len(xm))
            log(f"  DR3->DR4 cross-match: {len(xm)} matched -> {dest}")

    for table in ("nss_two_body_orbit", "rvs_two_body_orbit"):
        out = Path(paths.orbit_cache_dir) / f"{paths.orbit_cache_prefix}{table}.ecsv"
        r = import_orbit_table(ex, table, out)
        if r is not None:
            rep[table] = {**r, "file": str(out)}
            log(f"  {table}: {r['rows']} solutions on {r['sources']} sources -> {out}")

    if (ex / "epoch_photometry.parquet").exists():
        log("  epoch photometry: converting ...")
        rep["epoch_photometry"] = r = import_epoch_photometry(ex, asked, epoch_cache, overwrite)
        log(f"  epoch photometry: {r['written']} written, {r['kept_existing']} already cached, "
            f"{r['no_data']} sources without (marked), {r['failed']} failed -> {epoch_cache}/")
    for kind in ("single", "double"):
        if (ex / f"rvs_epoch_{kind}.parquet").exists():
            rep[f"rvs_epoch_{kind}"] = r = import_epoch_rvs(ex, asked, kind, rv_cache, overwrite)
            log(f"  epoch RVs ({kind}): {r['written']} written, {r['kept_existing']} already cached, "
                f"{r['no_data']} sources without -> {rv_cache}/")

    # keep every parquet (spectra, astrometry, flags, masses, ...) for later steps
    keep = Path(paths.data_dir) / "mirror"
    keep.mkdir(parents=True, exist_ok=True)
    for f in sorted(ex.glob("*.parquet")) + [ex / "manifest.json", ex / "dr4_ids.txt"]:
        if f.exists() and (overwrite or not (keep / f.name).exists()):
            shutil.copy2(f, keep / f.name)
    rep["kept_in"] = str(keep)
    rep["manifest"] = man
    (keep / "import_report.json").write_text(json.dumps(rep, indent=1, default=str))
    log(f"  all extract tables kept in {keep}/ (report: import_report.json)")
    return rep


def make_targets(paths):
    """Target list for mirror_extract.py: every catalog source with its DR3 and (if known) DR4 ID."""
    d3 = Table.read(paths.dr3_xmatch)
    d3 = d3[np.asarray(d3["dr3_source_id"], np.int64) > 0]
    best = {}
    if Path(paths.dr4_xmatch).exists():
        x4 = Table.read(paths.dr4_xmatch)
        best = {int(a): int(b) for a, b in zip(x4["dr3_source_id"], x4["dr4_source_id"])}
    ids3 = sorted(set(int(x) for x in d3["dr3_source_id"]))
    return Table({"dr3_source_id": ids3, "dr4_source_id": [best.get(i, -1) for i in ids3]})
