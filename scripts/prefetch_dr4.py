"""Fill the DR4 epoch-photometry cache in parallel, best targets first, before the atlas build.

The archive takes minutes per request of 10 sources (Dec 2026), so one process fetching all
~4,500 TEBC sources takes ~45 h. Requests are latency-bound, so a few fetchers in separate
terminals scale almost linearly. Each source is cached as its own file, so the fetchers share
cache/dr4_epoch_photometry/ safely, Ctrl-C loses at most one batch, and rerunning a shard
fetches only what is missing. `ebatlas-build` / 02_release_day.sh then finds everything cached.

    python scripts/prefetch_dr4.py --dry-run                     # counts per tier and shard
    python scripts/prefetch_dr4.py --shard 0 --nshards 3         # terminal 1
    python scripts/prefetch_dr4.py --shard 1 --nshards 3         # terminal 2
    python scripts/prefetch_dr4.py --shard 2 --nshards 3         # terminal 3
    python scripts/prefetch_dr4.py --tiers core --shard 0 --nshards 3   # clean core only
    python scripts/prefetch_dr4.py --name tess_mms --dry-run      # M&M catalog files (same cache)

Tiers: core = clean core from runs/<name>/refit_diagnostics/refit_diagnostics.csv (scripts/08),
ab = other refit grades A/B, rest = everything else. Shards are interleaved, so each one
works through the core first. Keep to about 3 shards: more invites refusals from the archive.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.dr4_photometry import fetch_dr4_epoch_photometry
from ebatlas.dr4_subset import PREFETCH_TIERS, dr4_crossmatch_all, prefetch_order, shard
from ebatlas.paths import add_name_argument, fill_defaults

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--xmatch", default=None, help="stage-1 file (01)")
ap.add_argument("--dr4-xmatch", default=None, help="cached DR3->DR4 match (06 step 1); made if missing")
ap.add_argument("--refit", default=None)
ap.add_argument("--diagnostics", default=None)
ap.add_argument("--cache", default="cache/dr4_epoch_photometry")
ap.add_argument("--tiers", default="core,ab,rest", help="comma list from core, ab, rest")
ap.add_argument("--shard", type=int, default=0)
ap.add_argument("--nshards", type=int, default=1)
ap.add_argument("--chunk", type=int, default=10, help="sources per request")
ap.add_argument("--dry-run", action="store_true", help="print counts and stop")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, xmatch="dr3_xmatch", dr4_xmatch="dr4_xmatch", refit="refit_graded", diagnostics="diagnostics")

xm3 = Table.read(a.xmatch)
xm4 = dr4_crossmatch_all(xm3, a.dr4_xmatch)
graded = Table.read(a.refit, format="ascii.csv") if Path(a.refit).exists() else None
diag = Table.read(a.diagnostics, format="ascii.csv") if Path(a.diagnostics).exists() else None
if diag is None:
    print(f"(no {a.diagnostics}: run scripts/08_refit_diagnostics.py for a 'core' tier)")

order = prefetch_order(xm3, xm4, graded, diag)
tiers = [t.strip() for t in a.tiers.split(",") if t.strip()]
bad = set(tiers) - set(PREFETCH_TIERS)
if bad:
    ap.error(f"unknown tiers {sorted(bad)}; choose from {PREFETCH_TIERS}")
order = order[np.isin(order["tier"], tiers)]
mine = shard(order, a.shard, a.nshards)

cache = Path(a.cache)
cached = lambda t: np.array([(cache / f"{s}.ecsv").exists() for s in t["dr4_source_id"]], bool)
for name, t in (("all selected", order), (f"shard {a.shard}/{a.nshards}", mine)):
    c = cached(t)
    per = ", ".join(f"{x} {np.sum(t['tier'] == x)} ({np.sum(c & (t['tier'] == x))} cached)" for x in tiers)
    print(f"{name}: {len(t)} sources [{per}]")
if a.dry_run:
    raise SystemExit
fetch_dr4_epoch_photometry(list(mine["dr4_source_id"]), cache_dir=a.cache, chunk=a.chunk)
print(f"shard {a.shard}/{a.nshards} done; rerun to retry anything that failed")