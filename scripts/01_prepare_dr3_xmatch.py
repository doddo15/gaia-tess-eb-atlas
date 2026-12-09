"""Stage 1 (run now, needs network): catalog -> Gaia DR3 IDs + DR3 context.

    python scripts/01_prepare_dr3_xmatch.py                       # TEBC: data/tebc/catalog.csv -> data/tebc/dr3_xmatch.ecsv
    python scripts/01_prepare_dr3_xmatch.py --name tess_mms       # M&Ms: data/tess_mms/catalog/ -> data/tess_mms/dr3_xmatch.ecsv
    python scripts/01_prepare_dr3_xmatch.py data/tebc/catalog.csv data/tebc/dr3_xmatch.ecsv --tic-dr3 <file>

Catalogs that publish their own DR3 IDs (the M&M catalog) use them directly (match_method
'catalog'); only the DR3 context is queried. --tic-dr3 uses the Hardegree-Ullman et al. TIC/DR3
table before the TIC -> DR2 -> DR3 queries. On DR4 release day only the DR3 -> DR4 step remains
(scripts/02_release_day.sh).
"""
import argparse

import numpy as np

from ebatlas.catalogs import load_catalog
from ebatlas.crossmatch import prepare_dr3_crossmatch
from ebatlas.paths import add_name_argument, fill_defaults

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("src", nargs="?", help="catalog file or folder (default from --name)")
ap.add_argument("dst", nargs="?", help="output stage-1 file (default from --name)")
ap.add_argument("--tic-dr3", default=None, help="Hardegree-Ullman et al. TIC/DR3 table, used first")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, src="catalog", dst="dr3_xmatch")

cat = load_catalog(a.src, a.name)
cat = cat[cat["has_ephemeris"]]
xm = prepare_dr3_crossmatch(cat, tic_dr3=a.tic_dr3)
xm.write(a.dst, overwrite=True)

ok = xm["dr3_source_id"] > 0
methods = ", ".join(f"{m} {n}" for m, n in zip(*np.unique(np.asarray(xm["match_method"]).astype(str), return_counts=True)))
print(f"{len(xm)} EBs; {ok.sum()} with a DR3 match ({methods}; {(xm['n_dr3_candidates'] > 1).sum()} ambiguous)")
hep = np.asarray(xm["dr3_has_epoch_photometry"], bool)
eb = np.isfinite(np.asarray(xm["dr3_eb_frequency"], float))
print(f"DR3 already had epoch photometry for {hep.sum()}, and classified {eb.sum()} as EBs.")
print(f"=> {ok.sum() - hep.sum()} matched {a.name} systems will get Gaia epoch photometry for the first time in DR4 "
      f"(if DR4 publishes it for them).")
print("wrote", a.dst)
