"""What does DR4 have for the catalog's sources (TEBC by default; --name tess_mms for the M&Ms)? Counts of every availability flag and table membership.

    python scripts/dr4_census.py                    # adds any missing memberships, then counts
    python scripts/dr4_census.py --no-update        # counts only what the cached file already has

Reads the cached DR3->DR4 match (data/<name>/dr4_xmatch.ecsv, from 06 or prefetch_dr4). Tables in
crossmatch.DR4_MEMBERSHIP that the file has no column for (e.g. rvs_two_body_orbit and
nss_multiple_orbits, added Dec 8, 2026) are queried (one small query each) and saved back to the
file; the previous version is kept as <file>.bak. Then prints, for all matched sources and for
the clean core / A-B / other tiers: every flag_* column from all_source_flags (epoch photometry,
epoch RVs, epoch astrometry, ... under whatever names DR4 uses) and every in_<table> membership.
"""
import argparse
import shutil
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.crossmatch import DR4_MEMBERSHIP, add_dr4_memberships
from ebatlas.paths import add_name_argument, fill_defaults

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--dr4-xmatch", default=None)
ap.add_argument("--xmatch", default=None)
ap.add_argument("--refit", default=None)
ap.add_argument("--diagnostics", default=None)
ap.add_argument("--no-update", action="store_true", help="do not query missing memberships")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, dr4_xmatch="dr4_xmatch", xmatch="dr3_xmatch", refit="refit_graded", diagnostics="diagnostics")

p = Path(a.dr4_xmatch)
if not p.exists():
    raise SystemExit(f"{p} not found: run scripts/06_dr4_subset.py --xmatch-only first")
xm4 = Table.read(p)
if not a.no_update:
    new, done = add_dr4_memberships(xm4, DR4_MEMBERSHIP)
    if done:
        shutil.copy(p, p.with_suffix(p.suffix + ".bak"))
        new.write(p, overwrite=True)
        print(f"added memberships: {', '.join(done)} -> {p} (previous version: {p.name}.bak)")
    xm4 = new

# tier per DR4 source (best tier over the EBs it hosts)
tier = {}
if Path(a.xmatch).exists():
    from ebatlas.dr4_subset import prefetch_order
    xm3 = Table.read(a.xmatch)
    graded = Table.read(a.refit, format="ascii.csv") if Path(a.refit).exists() else None
    diag = Table.read(a.diagnostics, format="ascii.csv") if Path(a.diagnostics).exists() else None
    o = prefetch_order(xm3, xm4, graded, diag)
    tier = {int(s): str(t) for s, t in zip(o["dr4_source_id"], o["tier"])}

ids = np.asarray(xm4["dr4_source_id"], np.int64)
ok = ids > 0
groups = [("all matched", ok)]
for t in ("core", "ab", "rest"):
    m = ok & np.array([tier.get(int(i)) == t for i in ids])
    if m.any():
        groups.append((t, m))

cols = [c for c in xm4.colnames if c.startswith("flag_") or c.startswith("in_") or c == "has_epoch_photometry"]
w = max(len(c) for c in cols) if cols else 10
print(f"\n{'':{w}s}  " + "  ".join(f"{g:>12s}" for g, _ in groups))
print(f"{'sources':{w}s}  " + "  ".join(f"{int(m.sum()):>12d}" for _, m in groups))
for c in cols:
    v = xm4[c]
    mask = np.ma.getmaskarray(v)
    if mask.all():
        print(f"{c:{w}s}  " + "  ".join(f"{'(no data)':>12s}" for _ in groups))
        continue
    arr = np.ma.filled(np.ma.asarray(v), False)
    if arr.dtype.kind in "US":
        arr = np.isin(np.char.lower(arr.astype(str)), ["true", "t", "1"])
    arr = arr.astype(bool)
    print(f"{c:{w}s}  " + "  ".join(f"{int(np.sum(arr & m & ~mask)):>12d}" for _, m in groups))
rv = [c for c in cols if "rv" in c.lower()]
print("\nRV-related columns: " + (", ".join(rv) if rv else "none found; check the flag_ names above"))