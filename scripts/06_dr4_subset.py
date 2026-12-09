"""Preliminary DR4 atlas on the subset we already have (needs network for Gaia only).

    python scripts/06_dr4_subset.py data/TEBC.csv data/tebc_dr3_xmatch.ecsv \\
        --refit data/tebc_refit_graded.csv --out runs/dr4_prelim --limit 20
    python scripts/06_dr4_subset.py --name tess_mms --limit 20     # M&Ms: every file from data/tess_mms_*

1. DR3 -> DR4 cross-match for the whole catalog (one-time, cached in --dr4-xmatch) + day-one counts.
2. Subset: graded refit ephemeris (default grade A) + well-defined eclipses + cached TESS +
   DR4 epoch photometry; new-in-DR4 first, then wider eclipses first. --limit takes the top N.
3. DR4 epoch photometry for the subset (DataLink, cached per source in --gaia-cache).
4. Pages + verification.csv: are the Gaia DR4 eclipses where the refit ephemeris predicts?
TESS is read from --tess-cache only (no downloads). Rerunning is cheap: everything is cached.
"""
import argparse
from functools import partial
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.catalogs import load_catalog, apply_refit
from ebatlas.crossmatch import dr4_day_one_summary
from ebatlas.dr4_subset import dr4_crossmatch_all, select_subset
from ebatlas.dr4_photometry import fetch_dr4_epoch_photometry
from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.tess import fetch_tess_lc
from ebatlas.verify import verify_dr3

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("catalog", nargs="?"); ap.add_argument("xmatch3", nargs="?")
ap.add_argument("--refit", default=None,
                help="graded refit from scripts/07_grade_refit.py (only grades in --grades are used)")
ap.add_argument("--grades", default="A", help="refit grades to include, e.g. A or AB")
ap.add_argument("--all-morphologies", action="store_true",
                help="also include near-sinusoidal (contact-like) systems; default: well-defined eclipses only")
ap.add_argument("--dr4-xmatch", default=None)
ap.add_argument("--refresh-xmatch", action="store_true", help="redo the DR4 cross-match even if cached")
ap.add_argument("--tess-cache", default="cache/tess")
ap.add_argument("--gaia-cache", default="cache/dr4_epoch_photometry")
ap.add_argument("--data-release", default="Gaia DR4", help="astroquery DataLink release string")
ap.add_argument("--out", default=None)
ap.add_argument("--limit", type=int, default=20)
ap.add_argument("--include-catalog-ephem", action="store_true",
                help="also use EBs without a refit (catalog ephemeris: pages only, not timing)")
ap.add_argument("--noise-curve", default="data/dr3_noise_curve.ecsv")
ap.add_argument("--no-pages", action="store_true")
ap.add_argument("--xmatch-only", action="store_true", help="stop after step 1")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, catalog="catalog", xmatch3="dr3_xmatch", refit="refit_graded",
              dr4_xmatch="dr4_xmatch", out="dr4_prelim_dir")
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

# 1. cross-match + day-one numbers
xm3 = Table.read(a.xmatch3)
print("step 1: DR3 -> DR4 cross-match" + ("" if Path(a.dr4_xmatch).exists() and not a.refresh_xmatch
                                          else " (querying the archive; a few minutes)"), flush=True)
xm4 = dr4_crossmatch_all(xm3, a.dr4_xmatch, refresh=a.refresh_xmatch)
summary = dr4_day_one_summary(xm3, xm4)
print(summary)
(out / "dr4_day_one.txt").write_text(summary + "\n")
if a.xmatch_only:
    raise SystemExit(0)

# 2. subset
cat = load_catalog(a.catalog, a.name)
cat = cat[cat["has_ephemeris"]]
if not Path(a.refit).exists():
    raise SystemExit(f"{a.refit} not found: run scripts/07_grade_refit.py first")
cat = apply_refit(cat, a.refit, grades=tuple(a.grades))
sub, counts = select_subset(cat, xm3, xm4, a.tess_cache, require_refit=not a.include_catalog_ephem,
                            grades=tuple(a.grades), detached_only=not a.all_morphologies)
print("\nstep 2: subset " + " -> ".join(f"{k} {v}" for k, v in counts.items()))
if not len(sub):
    raise SystemExit("nothing to do: check the counts above")
if a.limit:
    sub = sub[: a.limit]
print(f"  using {len(sub)} EBs ({int(np.sum(sub['new_in_dr4']))} new in DR4)")
sub.write(out / "subset.csv", overwrite=True)

# 3 + 4. epoch photometry, pages, offset test
print(f"\nstep 3-4: DR4 epoch photometry ({a.data_release}) and pages -> {out}", flush=True)
fetcher = partial(fetch_dr4_epoch_photometry, cache_dir=a.gaia_cache, data_release=a.data_release)
lc_getter = partial(fetch_tess_lc, cache_dir=a.tess_cache, offline=True)
nc = a.noise_curve if a.noise_curve and Path(a.noise_curve).exists() else None
res = verify_dr3(cat, sub, out, fetcher=fetcher, lc_getter=lc_getter, pages=not a.no_pages,
                 refit=False, noise_curve=nc, release="DR4", id_col="dr4_source_id",
                 has_col="dr4_has_epoch_photometry")

# summary
b = lambda c: np.array([str(v).strip().lower() in ("true", "1") for v in res[c]]) if c in res.colnames \
    else np.zeros(len(res), bool)
f = lambda c: np.asarray(res[c], float) if c in res.colnames else np.full(len(res), np.nan)
new = np.isin(np.asarray(res["eb_id"]).astype(str), np.asarray(sub["eb_id"][sub["new_in_dr4"]]).astype(str))
got = b("has_dr4_epochs")
caught = (f("n_primary_secure") > 0) | (f("n_secondary_secure") > 0)
print(f"\n{len(res)} EBs; DR4 epoch photometry returned for {got.sum()}")
print(f"  Gaia caught >=1 eclipse (secure, in G): {np.sum(caught & got)} of {got.sum()}  "
      f"(new in DR4: {np.sum(caught & got & new)} of {np.sum(got & new)})")
con, good = b("offset_constrained"), b("offset_fit_ok")
print(f"  phase offset constrained: {con.sum()}; good fits: {good.sum()}")
if good.any():
    z = f("offset_z")[good]
    print(f"    good fits with |z| < 3: {np.mean(np.abs(z) < 3):.0%}")
    for r in res[good][np.abs(z) >= 3]:
        print(f"    |z|>=3: {r['eb_id']}  offset {r['offset_best_shift']:+.4f} ± {r['offset_shift_err']:.4f}  "
              f"(ephemeris σ {r['offset_sigma_phase_gaia']:.4f})")
print(f"wrote {out}/verification.csv, verification_summary.png, dr4_day_one.txt and pages")
