"""Grade the merged refit (A trustworthy / B usable / C unreliable) and re-fit robustly.

    python scripts/07_grade_refit.py                     # TEBC: data/tebc/refit.csv -> data/tebc/refit_graded.csv
    python scripts/07_grade_refit.py --name tess_mms      # data/tess_mms/refit.csv -> data/tess_mms/refit_graded.csv

Reads refit_timings.csv next to the input. Takes seconds. Later steps
(06_dr4_subset.py, ebatlas-build --refit) use only grades A and B.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.refit_grade import grade_refit

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("src", nargs="?"); ap.add_argument("dst", nargs="?")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, src="refit", dst="refit_graded")
src, dst = Path(a.src), Path(a.dst)
summary = Table.read(src, format="ascii.csv")
timings = Table.read(src.with_name(src.stem + "_timings.csv"), format="ascii.csv")
out = grade_refit(summary, timings)
out.write(dst, format="ascii.csv", overwrite=True)

g = np.asarray(out["refit_grade"]).astype(str)
print(f"{len(out)} EBs graded -> {dst}")
for k in ("A", "B", "C", "-"):
    print(f"  grade {k}: {np.sum(g == k):5d}  ({np.mean(g == k):.0%})")
P = np.asarray(out["refit_period"], float)
for lo, hi in ((0, 0.25), (0.25, 1), (1, 10), (10, 1e4)):
    m = (P > lo) & (P <= hi) & (g != "-")
    if m.any():
        print(f"  P {lo:>5}-{hi:<5} d: {m.sum():4d} EBs, grade A or B {np.mean(np.isin(g[m], ['A', 'B'])):.0%}")
