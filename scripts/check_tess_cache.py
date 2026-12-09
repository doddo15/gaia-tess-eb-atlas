"""Is every catalog target in the TESS cache? Run before copying the cache to the cluster, and after.

    python scripts/check_tess_cache.py data/tebc/catalog.csv cache/tess
    python scripts/check_tess_cache.py --name tess_mms            # M&Ms, data/tess_mms/catalog/ and cache/tess

Counts TICs with data (.npz), with no TESS data (.none) and missing (never downloaded or
failed), plus the cache size. Exit code 0 only if nothing is missing.
"""
import argparse
import sys
from pathlib import Path

from ebatlas.catalogs import load_catalog
from ebatlas.paths import add_name_argument, fill_defaults

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("catalog", nargs="?", help="catalog file or folder (default from --name)")
ap.add_argument("cache", nargs="?", default="cache/tess")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, catalog="catalog")
cat_path, cache = a.catalog, Path(a.cache)
cat = load_catalog(cat_path, a.name)
tics = sorted({int(t) for t in cat["tic_id"][cat["has_ephemeris"]]})
have = {int(p.stem[3:]) for p in cache.glob("TIC*.npz") if p.stem[3:].isdigit()}
none = {int(p.stem[3:]) for p in cache.glob("TIC*.none") if p.stem[3:].isdigit()}
missing = [t for t in tics if t not in have and t not in none]
size = sum(p.stat().st_size for p in cache.glob("TIC*.npz")) / 1e9
leftovers = list(cache.glob("dl_*")) + list(cache.glob("*.tmp.npz"))
print(f"{len(tics)} TICs in {cat_path}")
print(f"  with TESS data:   {len(set(tics) & have):5d}  ({size:.2f} GB in {cache})")
print(f"  no TESS data:     {len(set(tics) & none):5d}")
print(f"  missing:          {len(missing):5d}" + (f"  e.g. TIC {missing[:5]}" if missing else ""))
if leftovers:
    print(f"  {len(leftovers)} leftover temporary files/folders from interrupted downloads (safe to delete)")
sys.exit(1 if missing else 0)
