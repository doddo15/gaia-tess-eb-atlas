"""Atlas builders.

DR4:           ebatlas-build --release dr4                    # TEBC -> atlas/tebc/
DR3:           ebatlas-build --release dr3                    # -> runs/tebc/atlas_dr3/
Any catalog:   ebatlas-build --name tess_mms --release dr4    # -> atlas/tess_mms/
               (catalog path, --xmatch and --out default to that catalog's files; see paths.py)

`build_pages` does the per-target work and is shared by both flows.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from .catalogs import load_catalog, row_to_ephemeris
from .dr4_subset import _truthy
from .eclipses import measure_eclipses
from .planning import phase_sigma_table
from .plotting import atlas_page, summarize


def _rows_to_table(rows):
    """Rows may have different keys; fill gaps so every column exists everywhere."""
    keys = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    def fill(k):
        sample = next(r[k] for r in rows if k in r)
        if isinstance(sample, str):
            return ""
        if isinstance(sample, (bool, np.bool_)):
            return False
        return np.nan
    return Table({k: [r.get(k, fill(k)) for r in rows] for k in keys})


def _needs_geometry(row):
    return not np.isfinite(row["primary_width"]) or not np.isfinite(row["secondary_phase"])


class CachedEpochs:
    """Read-on-demand view of the DR4 epoch cache for build_pages: `sid in epochs` and
    `epochs[sid]` read one file at a time (the last one is kept), so the whole cache is never in
    memory. A file that cannot be read (e.g. still being written by a prefetch shard) counts as
    absent."""

    def __init__(self, cache_dir, ids):
        self.dir = Path(cache_dir)
        self.available = {int(s) for s in ids if (self.dir / f"{int(s)}.ecsv").exists()}
        self._last = (None, None)
        self.unreadable = set()

    def _load(self, sid):
        if self._last[0] == sid:
            return self._last[1]
        try:
            tab = Table.read(self.dir / f"{sid}.ecsv")
        except Exception:
            self.unreadable.add(sid)
            tab = None
        self._last = (sid, tab)
        return tab

    def __contains__(self, sid):
        return sid is not None and int(sid) in self.available and self._load(int(sid)) is not None

    def __getitem__(self, sid):
        tab = self._load(int(sid)) if sid is not None and int(sid) in self.available else None
        if tab is None:
            raise KeyError(sid)
        return tab


def build_pages(cat, gaia_ids, epochs, out_dir, context=None, lc_getter=None, release="DR4", progress_every=100):
    """Per-target atlas pages and summary.

    gaia_ids:  {eb_id: source_id} in the release being plotted
    epochs:    {source_id: standard epoch table}
    context:   {eb_id: dict of extra summary columns} (cross-match info, flags)
    lc_getter: callable(tic_id) -> (btjd, flux, flux_err) or None; None disables TESS.
    progress_every: print a line every this many EBs (0: quiet).

    A TESS light curve is kept only until the last EB on its TIC has been drawn (a few TICs host
    two EBs); before Dec 8, 2026 every light curve stayed in memory for the whole run, which
    filled a laptop's memory on the full catalog.
    """
    from collections import Counter

    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    context = context or {}
    sig = {r["eb_id"]: r for r in phase_sigma_table(cat)}
    needs_lc = lambda row: lc_getter is not None and (gaia_ids.get(row["eb_id"]) in epochs or _needs_geometry(row))
    uses = Counter(int(r["tic_id"]) for r in cat if needs_lc(r))
    lc_cache, rows = {}, []
    n_pages = 0
    for i, row in enumerate(cat):
        if progress_every and i and i % progress_every == 0:
            print(f"  {i}/{len(cat)} EBs, {n_pages} pages", flush=True)
        eid = row["eb_id"]; tic = int(row["tic_id"]); sid = gaia_ids.get(eid)
        s = sig[eid]
        rec = {"eb_id": eid, "tic_id": tic, f"gaia_{release.lower()}_id": sid if sid else -1,
               "has_epoch_phot": sid in epochs,
               "sigma_phase_start": float(s["sigma_phase_start"]),
               "sigma_phase_mid": float(s["sigma_phase_mid"])}
        rec.update(context.get(eid, {}))

        lc = None
        if needs_lc(row):
            if tic not in lc_cache:
                lc_cache[tic] = lc_getter(tic)
            lc = lc_cache[tic]
            uses[tic] -= 1
            if uses[tic] <= 0:                        # last EB on this TIC: let the light curve go
                lc_cache.pop(tic, None)

        overrides = {}
        if lc is not None and _needs_geometry(row):
            geom = measure_eclipses(row_to_ephemeris(row), lc[0], lc[1])
            rec.update({f"meas_{k}": v for k, v in geom.items()
                        if k in ("primary_width", "primary_depth", "secondary_phase",
                                 "secondary_width", "secondary_depth", "contact_like")})
            overrides = {k: geom[k] for k in ("primary_width", "secondary_phase", "secondary_width")
                         if np.isfinite(geom[k])}

        if sid in epochs:
            eph = row_to_ephemeris(row, **overrides)
            rec.update(summarize(eph, epochs[sid]))
            atlas_page(eph, epochs[sid], tess=lc, title=f"{eid} / Gaia {release} {sid}",
                       out=out_dir / f"{eid}.png")
            n_pages += 1
        del lc
        rows.append(rec)

    summary = _rows_to_table(rows) if rows else Table()
    summary.write(out_dir / "summary.csv", overwrite=True)
    return summary


def build_atlas_dr3(cat, out_dir, with_tess=True):
    """DR3 flow (works now): cross-match, DR3 epoch photometry, pages."""
    from . import crossmatch, gaia_epochs, tess
    cat = cat[cat["has_ephemeris"]] if "has_ephemeris" in cat.colnames else cat
    xm = crossmatch.prepare_dr3_crossmatch(cat)
    ids = {r["eb_id"]: int(r["dr3_source_id"]) for r in xm if r["dr3_source_id"] > 0}
    epochs = gaia_epochs.fetch_dr3_epoch_photometry(sorted(set(ids.values())))
    ctx = {r["eb_id"]: {k: r[k] for k in xm.colnames if k not in ("eb_id", "tic_id")} for r in xm}
    return build_pages(cat, ids, epochs, out_dir, ctx, tess.fetch_tess_lc if with_tess else None, "DR3")


def build_atlas_dr4(cat, xmatch_dr3, out_dir, with_tess=True, cache_dir="cache/dr4_epoch_photometry",
                    tess_cache="cache/tess", offline_tess=True, xmatch_dr4=None, cached_only=False):
    """DR4 flow: stage-1 file -> DR4 IDs -> epoch photometry -> pages. TESS from the cache only
    (offline_tess) so release-day runs never re-download light curves.

    xmatch_dr4:  the cached DR3 -> DR4 match (data/<name>/dr4_xmatch.ecsv, from 06 or prefetch_dr4)
                 instead of querying the archive again.
    cached_only: pages only for EBs whose DR4 epoch photometry is already in `cache_dir`; nothing
                 is fetched. Files that cannot be read (e.g. still being written by a prefetch
                 shard) are skipped. Use it for an early atlas while prefetch_dr4 runs."""
    from functools import partial
    from . import crossmatch, tess
    from .dr4_photometry import fetch_dr4_epoch_photometry
    cat = cat[cat["has_ephemeris"]] if "has_ephemeris" in cat.colnames else cat
    d3 = sorted({int(x) for x in xmatch_dr3["dr3_source_id"] if x > 0})
    m4 = xmatch_dr4 if xmatch_dr4 is not None else crossmatch.dr3_to_dr4(d3)
    by3 = {int(r["dr3_source_id"]): r for r in m4}
    ids, ctx = {}, {}
    for r in xmatch_dr3:
        m = by3.get(int(r["dr3_source_id"]))
        c = {k: r[k] for k in xmatch_dr3.colnames if k not in ("eb_id", "tic_id")}
        if m is not None:
            has = _truthy(m["has_epoch_photometry"])
            c.update(dr4_source_id=int(m["dr4_source_id"]),
                     n_dr4_candidates=int(m["n_dr4_candidates"]) if "n_dr4_candidates" in m.colnames else -1,
                     dr4_has_epoch_photometry=has)
            for k in m.colnames:
                if k.startswith("in_") and not np.ma.is_masked(m[k]):
                    c[k] = bool(m[k])
            if has:
                ids[r["eb_id"]] = int(m["dr4_source_id"])
        ctx[r["eb_id"]] = c
    if cached_only:
        epochs = CachedEpochs(cache_dir, set(ids.values()))
        ids = {e: s for e, s in ids.items() if s in epochs.available}
        cat = cat[np.isin(np.asarray(cat["eb_id"]).astype(str), list(ids))]
        print(f"cached only: {len(epochs.available)} DR4 sources in {cache_dir} -> {len(cat)} EBs", flush=True)
    else:
        epochs = fetch_dr4_epoch_photometry(sorted(set(ids.values())), cache_dir=cache_dir)
    getter = partial(tess.fetch_tess_lc, cache_dir=tess_cache, offline=offline_tess) if with_tess else None

    def safe_getter(tic):
        try:
            return getter(tic)
        except tess.NotDownloaded:
            return None
    summary = build_pages(cat, ids, epochs, out_dir, ctx, safe_getter if with_tess else None, "DR4")
    if cached_only and epochs.unreadable:            # files that could not be read: as if not cached
        keep = ~np.isin(np.asarray(summary["gaia_dr4_id"]), list(epochs.unreadable))
        summary = summary[keep]
        summary.write(Path(out_dir) / "summary.csv", overwrite=True)
        print(f"skipped {len(epochs.unreadable)} unreadable cache file(s)")
    return summary


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    from .paths import CATALOG_NAMES, catalog_paths
    p.add_argument("catalog", nargs="?", help="catalog file or folder (default: the named catalog's, see paths.py)")
    p.add_argument("--catalog", "--name", dest="name", default="tebc", choices=CATALOG_NAMES)
    p.add_argument("--out", default=None, help="default atlas/<name> (dr4) or runs/<name>/atlas_dr3 (dr3)"); p.add_argument("--release", choices=["dr3", "dr4"], default="dr3")
    p.add_argument("--xmatch", help="stage-1 cross-match file (--release dr4; default: data/<name>/dr3_xmatch.ecsv)")
    p.add_argument("--limit", type=int, default=None); p.add_argument("--no-tess", action="store_true")
    p.add_argument("--dr4-xmatch", default=None, help="cached DR3->DR4 match (e.g. data/tebc/dr4_xmatch.ecsv); skips the archive queries")
    p.add_argument("--cached-only", action="store_true", help="DR4: pages only for sources already in the epoch-photometry cache; fetch nothing")
    p.add_argument("--refit", default=None, help="graded refit from scripts/07_grade_refit.py (grades A/B used; catalog ephemeris elsewhere)")
    a = p.parse_args(argv)
    paths = catalog_paths(a.name)
    if a.out is None:
        a.out = paths.atlas_dir if a.release == "dr4" else f"{paths.runs_dir}/atlas_dr3"
    cat = load_catalog(a.catalog or paths.catalog, a.name)
    if a.refit:
        from .catalogs import apply_refit
        cat = apply_refit(cat, a.refit)
        print(f"ephemerides: {np.sum(cat['ephem_source'] == 'refit')} refit, {np.sum(cat['ephem_source'] == 'catalog')} catalog")
    if a.limit:
        cat = cat[: a.limit]
    if a.release == "dr3":
        s = build_atlas_dr3(cat, a.out, with_tess=not a.no_tess)
    else:
        xmatch = a.xmatch or paths.dr3_xmatch
        if not Path(xmatch).exists():
            p.error(f"--release dr4 needs the stage-1 file {xmatch} (run scripts/01_prepare_dr3_xmatch.py first)")
        xm = Table.read(xmatch)
        xm = xm[np.isin(xm["eb_id"], cat["eb_id"])]
        xm4 = Table.read(a.dr4_xmatch) if a.dr4_xmatch else None
        s = build_atlas_dr4(cat, xm, a.out, with_tess=not a.no_tess, xmatch_dr4=xm4, cached_only=a.cached_only)
    print(f"Wrote {len(s)} rows to {a.out}/summary.csv")


if __name__ == "__main__":
    main()