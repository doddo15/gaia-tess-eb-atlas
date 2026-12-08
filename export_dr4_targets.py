"""List TEBC targets with Gaia DR4 source IDs and coordinates, for someone with a local copy of
the Gaia data to pull DR4 epoch photometry. One-off helper: run from the repo root, not part of
the repo.

    python export_dr4_targets.py                  # only sources not yet in the cache (default)
    python export_dr4_targets.py --all            # every TEBC source with DR4 epoch photometry
    python export_dr4_targets.py --out dr4_targets.csv

Columns: dr4_source_id, ra, dec, coord_epoch, coord_source, eb_id, tic_id, dr3_source_id, tier,
cached. Match on dr4_source_id; ra/dec are for reference (DR3 positions at J2016.0, or TIC J2000
where no DR3 position is stored), not the DR4 reference epoch. Rows are ordered best tier
first (core, ab, rest; see scripts/prefetch_dr4.py) and are one per DR4 source.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.catalogs import load_catalog
from ebatlas.dr4_subset import dr4_crossmatch_all, prefetch_order

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--catalog", default="data/TEBC.csv")
ap.add_argument("--xmatch", default="data/tebc_dr3_xmatch.ecsv")
ap.add_argument("--dr4-xmatch", default="data/tebc_dr4_xmatch.ecsv")
ap.add_argument("--refit", default="data/tebc_refit_graded.csv")
ap.add_argument("--diagnostics", default="runs/refit_diagnostics/refit_diagnostics.csv")
ap.add_argument("--cache", default="cache/dr4_epoch_photometry")
ap.add_argument("--all", action="store_true", help="include sources already cached")
ap.add_argument("--out", default="dr4_targets.csv")
a = ap.parse_args()

if not Path(a.dr4_xmatch).exists():
    raise SystemExit(f"{a.dr4_xmatch} not found: run scripts/06_dr4_subset.py --xmatch-only first")
xm3 = Table.read(a.xmatch)
xm4 = dr4_crossmatch_all(xm3, a.dr4_xmatch)
graded = Table.read(a.refit, format="ascii.csv") if Path(a.refit).exists() else None
diag = Table.read(a.diagnostics, format="ascii.csv") if Path(a.diagnostics).exists() else None
order = prefetch_order(xm3, xm4, graded, diag)       # eb_id, dr4_source_id, tier; one row per DR4 source

# coordinates: DR3 position from the stage-1 file if it kept one, else TIC position from TEBC
def pick(t, names):
    return next((n for n in names if n in t.colnames), None)

ra3, de3 = pick(xm3, ["ra", "dr3_ra", "ra_dr3"]), pick(xm3, ["dec", "dr3_dec", "dec_dr3"])
by3 = {str(r["eb_id"]): r for r in xm3}
cat = load_catalog(a.catalog, "tebc")
bycat = {str(r["eb_id"]): r for r in cat}

def num(v):
    try:
        f = float(v)
    except (TypeError, ValueError, np.ma.MaskError):
        return np.nan
    return f if np.isfinite(f) else np.nan

rows = []
for r in order:
    eb = str(r["eb_id"]); x = by3.get(eb); c = bycat.get(eb)
    ra = dec = np.nan; src, ep = "", ""
    if x is not None and ra3 and de3:
        ra, dec = num(x[ra3]), num(x[de3]); src, ep = "gaia_dr3", "J2016.0"
    if not np.isfinite(ra) and c is not None:
        ra, dec = num(c["ra"]), num(c["dec"]); src, ep = "tic", "J2000.0"
    sid = int(r["dr4_source_id"])
    rows.append(dict(dr4_source_id=sid, ra=ra, dec=dec, coord_epoch=ep, coord_source=src, eb_id=eb,
                     tic_id=int(c["tic_id"]) if c is not None else -1,
                     dr3_source_id=int(x["dr3_source_id"]) if x is not None else -1,
                     tier=str(r["tier"]), cached=(Path(a.cache) / f"{sid}.ecsv").exists()))
t = Table(rows=rows)
t["dr4_source_id"] = t["dr4_source_id"].astype(np.int64)
t["dr3_source_id"] = t["dr3_source_id"].astype(np.int64)
n_all = len(t)
if not a.all:
    t = t[~np.asarray(t["cached"], bool)]
t["ra"].format = ".7f"; t["dec"].format = ".7f"
t.write(a.out, format="ascii.csv", overwrite=True)

u, cnt = np.unique(np.asarray(t["tier"]).astype(str), return_counts=True)
print(f"{len(t)} DR4 sources -> {a.out}  ({n_all} with DR4 epoch photometry; "
      f"{n_all - int(np.sum(~np.asarray(Table(rows=rows)['cached'], bool)))} already cached)")
print("  by tier: " + ", ".join(f"{x} {n}" for x, n in zip(u, cnt)))
print("  coordinates: " + ", ".join(f"{x or 'none'} {n}" for x, n in zip(*np.unique(np.asarray(t['coord_source']).astype(str), return_counts=True))))