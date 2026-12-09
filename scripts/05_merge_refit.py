"""Merge the per-shard outputs of a SLURM array refit, then summarise.

    python scripts/05_merge_refit.py data/tebc_refit.csv
    python scripts/05_merge_refit.py --name tess_mms        # data/tess_mms_refit.csv

Reads data/tebc_refit_part*of*.csv and their _timings / _sectors files, keeps the latest
row per EB (retried targets show their final result), and writes data/tebc_refit.csv,
data/tebc_refit_timings.csv, data/tebc_refit_sectors.csv and data/tebc_refit_summary.png.
"""
import argparse

import numpy as np

from ebatlas.refit_catalog import merge_parts
from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.refit_summary import summarize_refit

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("out", nargs="?", help="merged refit file (default from --name)")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, out="refit")
out = a.out
merge_parts(out)
t = summarize_refit(out)
st = np.asarray(t["status"]).astype(str)
if np.any(st == "not_downloaded"):
    print(f"\n{np.sum(st == 'not_downloaded')} EBs missing from the TESS cache: rerun the download step, then "
          "resubmit the array (finished EBs are skipped), then merge again.")
if np.any(st == "error"):
    print(f"{np.sum(st == 'error')} EBs raised errors (see the 'error' column); resubmitting retries them.")
