"""Gaia DR4 orbit solutions for a catalog's EBs (TEBC by default), checked against TESS.

    python scripts/11_orbits.py                           # TEBC: writes atlas/tebc/orbits/
    python scripts/11_orbits.py --refresh                 # query Gaia again instead of the cache
    python scripts/11_orbits.py --name tess_mms           # M&M catalog: atlas/tess_mms/orbits/
    python scripts/11_orbits.py --name tess_mms --no-triage   # before 02/09 have been run

Needs the triage (scripts/09_atlas_triage.py) for the DR4 IDs and classes. With --no-triage the
DR4 IDs come from the DR3->DR4 cross-match instead (data/<name>/dr4_xmatch.ecsv, through the
catalog's own DR3 IDs or the stage-1 file), every host is 'unknown' (class not_triaged), and
rv_targets.txt keeps them all, so step 12 can run on a catalog that has no atlas yet. Fetches every column
of gaiadr4.nss_two_body_orbit and gaiadr4.rvs_two_body_orbit for those IDs (one query per 2000
IDs; cached per catalog as data/<name>/dr4_<table>.ecsv, since a cache holds only the sources it
was asked for) and compares each solution with the TESS EB on the same
source:
  - period: Gaia / TESS, and the nearest simple alias (1/2, 2, 1/3, ...), match within 1%
  - eccentricity: Gaia e cos w against (pi/2)(TESS secondary phase - 0.5)
  - masses: M1 sin^3 i and M2 sin^3 i when both semi-amplitudes are given (double-lined),
    the mass function otherwise
  - trusted: the triage says Gaia sees the eclipsing star (consistent, deeper, shallower); RVs
    on other hosts may belong to a different star

DR4 column names are read through src/ebatlas/orbits.py:ORBIT_COLUMNS, and the report lists the
names it found; if one is missing, add DR4's name there.

A failed query is never cached (the next run asks again), and an empty cache file is asked again
too. If astropy cannot parse the archive's VOTable (DR4's nss_two_body_orbit declares a column
it rejects), the query is repeated as ECSV, then CSV. The report compares the number of sources
found with the in_<table> memberships in data/<name>_dr4_xmatch.ecsv and lists every column.
The cache does not record which IDs were asked for: after triaging more EBs, use --refresh.

Writes orbits.csv, orbits_report.md, orbits.png and rv_targets.txt (DR4 IDs with a spectroscopic
solution whose period matches TESS, on a host the triage does not call off target: the ones worth
refitting from epoch RVs, see inspect_datalink.py --type EPOCH_PARAMETERS_RVS_SINGLE / _DOUBLE).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.catalogs import apply_refit, load_catalog
from ebatlas.orbits import compare_solutions, fetch_orbit_solutions, figure, found_columns, report, rv_targets
from ebatlas.paths import add_name_argument, fill_defaults

TABLES = ("nss_two_body_orbit", "rvs_two_body_orbit")


def untriaged(cat, dr4_xmatch, dr3_xmatch=None):
    """A stand-in for triage.csv (eb_id, gaia_dr4_id, class 'not_triaged') from the cross-match."""
    from ebatlas.dr4_subset import dr4_ids_by_eb
    if not Path(dr4_xmatch).exists():
        raise SystemExit(f"{dr4_xmatch} not found: run 06_dr4_subset.py --xmatch-only (or the mirror import) first")
    xm3 = Table.read(dr3_xmatch) if dr3_xmatch and Path(dr3_xmatch).exists() else None
    ids = dr4_ids_by_eb(cat, Table.read(dr4_xmatch), xm3)
    print(f"orbits: no triage; {len(ids)} EBs with a DR4 ID from {dr4_xmatch}")
    eb = [str(e) for e in cat["eb_id"] if str(e) in ids]
    return Table({"eb_id": eb, "gaia_dr4_id": np.array([ids[e] for e in eb], dtype=np.int64),
                  "class": ["not_triaged"] * len(eb)})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="atlas folder with triage/triage.csv (default atlas/<name>)")
    ap.add_argument("--triage", help="default <atlas>/triage/triage.csv")
    ap.add_argument("--out", help="default <atlas>/orbits")
    ap.add_argument("--catalog", default=None, help="catalog file or folder (default from --name)")
    ap.add_argument("--refit", default=None)
    ap.add_argument("--cache-dir", default=None, help="default data/<name>")
    ap.add_argument("--dr4-xmatch", default=None, help="for the expected membership counts")
    ap.add_argument("--schema", default="gaiadr4")
    ap.add_argument("--refresh", action="store_true", help="query Gaia again even if cached")
    ap.add_argument("--no-triage", action="store_true",
                    help="DR4 IDs from the cross-match, not the triage; every host 'unknown' (before 02/09 are run)")
    ap.add_argument("--dr3-xmatch", default=None, help="stage-1 file, for --no-triage when the catalog has no DR3 IDs")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, catalog="catalog", refit="refit_graded", dr4_xmatch="dr4_xmatch", atlas="atlas_dir",
                          cache_dir="orbit_cache_dir", dr3_xmatch="dr3_xmatch")

    atlas = Path(a.atlas)
    out = Path(a.out) if a.out else atlas / "orbits"; out.mkdir(parents=True, exist_ok=True)
    cat = load_catalog(a.catalog, a.name)
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    by = {str(r["eb_id"]): r for r in cat}
    if a.no_triage:
        tri = untriaged(cat, a.dr4_xmatch, a.dr3_xmatch)
    else:
        f = Path(a.triage or atlas / "triage" / "triage.csv")
        if not f.exists():
            raise SystemExit(f"{f} not found: run 09_atlas_triage.py first, or use --no-triage")
        tri = Table.read(f, format="ascii.csv")
    idcol = next(c for c in tri.colnames if c.startswith("gaia_") and c.endswith("_id"))

    rows = []
    for r in tri:
        eb, sid = str(r["eb_id"]), r[idcol]
        if np.ma.is_masked(sid) or int(sid) <= 0 or eb not in by:
            continue
        c = by[eb]
        sec = float(c["secondary_phase"]) if np.isfinite(float(c["secondary_phase"])) else np.nan
        rows.append(dict(eb_id=eb, dr4_source_id=int(sid), tess_period=float(c["period"]),
                         tess_secondary_phase=sec, triage_class=str(r["class"])))
    ebs = Table(rows=rows)
    ids = sorted(set(int(x) for x in ebs["dr4_source_id"]))
    print(f"orbits: {len(ebs)} EBs on {len(ids)} DR4 sources")

    expected = {}
    if Path(a.dr4_xmatch).exists():
        x4 = Table.read(a.dr4_xmatch)
        want = set(ids)
        for tbl in TABLES:
            c = f"in_{tbl}"
            if c in x4.colnames and not np.all(np.ma.getmaskarray(x4[c])):
                v = np.asarray(np.ma.filled(x4[c], False)).astype(str)
                yes = np.isin(np.char.lower(v), ("true", "1"))
                expected[tbl] = len(want & set(int(s) for s in x4["dr4_source_id"][yes]))

    parts, found, columns, failed = [], {}, {}, {}
    for tbl in TABLES:
        cache = Path(a.cache_dir) / f"{paths.orbit_cache_prefix}{tbl}.ecsv"
        sol = Table.read(cache) if cache.exists() and not a.refresh else None
        if sol is not None and not len(sol):
            sol = None                                  # an empty cache may be an old failed query: ask again
        if sol is None:
            print(f"  querying {a.schema}.{tbl} ...")
            sol, how = fetch_orbit_solutions(ids, tbl, a.schema)
            if sol is None:
                failed[tbl] = how
                print(f"  {tbl}: QUERY FAILED, nothing cached ({how})")
                continue
            sol.write(cache, overwrite=True)
            print(f"  {tbl}: fetched as {how}")
        nsrc = len(set(int(x) for x in sol["source_id"])) if len(sol) else 0
        print(f"  {tbl}: {len(sol)} solutions on {nsrc} sources" +
              (f" (cross-match memberships: {expected[tbl]})" if tbl in expected else "") + f"  [{cache}]")
        if not len(sol):
            continue
        found[tbl] = found_columns(sol)
        columns[tbl] = list(sol.colnames)
        part = compare_solutions(sol, ebs, tbl)
        if len(part):
            parts.append(part)
    from astropy.table import vstack
    t = vstack(parts) if parts else Table()
    if len(t):
        t.sort(["table", "solution_type", "eb_id"])
        t.write(out / "orbits.csv", format="ascii.csv", overwrite=True)
        figure(t, out / "orbits.png")
        rv_ids = rv_targets(t)
        (out / "rv_targets.txt").write_text("".join(f"{i}\n" for i in rv_ids))
        print(f"  {len(rv_ids)} DR4 IDs worth an epoch-RV refit -> rv_targets.txt")
    text = report(t, found, columns, expected, failed, catalog=a.name)
    (out / "orbits_report.md").write_text(text)
    print(text)
    print(f"-> {out}/")


if __name__ == "__main__":
    main()