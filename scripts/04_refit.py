"""Refit all catalog ephemerides from every TESS sector (needs network; resumable).

    python scripts/04_refit.py                     # TEBC: data/tebc/catalog.csv -> data/tebc/refit.csv [--workers 4] [--sample 100 --seed 0]
    python scripts/04_refit.py --name tess_mms [...]   # M&Ms: data/tess_mms/catalog/ -> data/tess_mms/refit.csv
        [--tess-cache cache/tess] [--oc-dir refit_oc/] [--keep-raw]
        [--download-only] [--offline] [--shard I --nshards N]

On a cluster (compute nodes usually have no internet), see slurm/README.md:
  1. --download-only, where there is internet: fills --tess-cache (resumable);
  2. --offline --shard $SLURM_ARRAY_TASK_ID --nshards N as a job array: refits from the
     cache, each task writing <out stem>_partIIIofNNN.csv;
  3. scripts/05_merge_refit.py combines the parts.

Run --sample 100 first to check timing and disk use. Re-running the same command
resumes: finished targets are skipped. Light curves are cached compactly in
--tess-cache (~0.5 MB for a typical target, up to ~5 MB in the CVZ; ~3-6 GB for all of TEBC); FITS downloads are deleted unless --keep-raw.
--oc-dir writes O-C diagrams for flagged targets. Ends with a summary and
<out stem>_summary.png.
"""
import argparse

import numpy as np

from ebatlas.catalogs import load_catalog
from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.refit_catalog import refit_catalog
from ebatlas.refit_summary import summarize_refit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("catalog", nargs="?"); ap.add_argument("out", nargs="?")
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--tess-cache", default="cache/tess")
    ap.add_argument("--sample", type=int, default=None); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--oc-dir", default=None); ap.add_argument("--keep-raw", action="store_true")
    ap.add_argument("--download-only", action="store_true", help="only fill the TESS cache (needs internet)")
    ap.add_argument("--offline", action="store_true", help="never use the network; read the TESS cache only")
    ap.add_argument("--shard", type=int, default=0); ap.add_argument("--nshards", type=int, default=1)
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, catalog="catalog", out="refit")

    cat = load_catalog(a.catalog, a.name)
    cat = cat[cat["has_ephemeris"]]
    if a.sample and a.sample < len(cat):
        cat = cat[np.sort(np.random.default_rng(a.seed).choice(len(cat), a.sample, replace=False))]
    from ebatlas.refit_catalog import shard, part_path, download_catalog
    cat = shard(cat, a.shard, a.nshards)
    if a.download_only:
        failed = download_catalog(cat, a.tess_cache, workers=a.workers, keep_raw=a.keep_raw)
        raise SystemExit(1 if failed else 0)
    out = part_path(a.out, a.shard, a.nshards)
    print(f"shard {a.shard} of {a.nshards}: {len(cat)} EBs -> {out}" + ("  [offline]" if a.offline else ""), flush=True)
    refit_catalog(cat, out, workers=a.workers, tess_cache=a.tess_cache, keep_raw=a.keep_raw, oc_dir=a.oc_dir,
                  offline=a.offline)
    if a.nshards <= 1:
        summarize_refit(out)


# The guard matters: on macOS (and Windows) the worker processes start by re-importing this file,
# which must not start the run again.
if __name__ == "__main__":
    main()