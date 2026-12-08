"""Triage an atlas run: compare every EB's Gaia DR4 epochs with its TESS eclipse, classify, and
look at the classes against magnitude, period, distance, Teff, morphology and latitude.

    python scripts/09_atlas_triage.py runs/atlas_dr4_demo                 # writes runs/atlas_dr4_demo/triage/
    python scripts/09_atlas_triage.py atlas_dr4 --workers 4               # full atlas, 4 processes
    python scripts/09_atlas_triage.py runs/atlas_dr4_demo --limit 50      # quick look

Needs the atlas summary.csv (02 / ebatlas-build), the DR4 epoch cache, the TESS cache, the graded
refit and the stage-1 cross-match. Magnitudes, parallaxes and GSP-Phot Teff come from one Gaia DR3
query, cached as data/tebc_dr3_properties.ecsv (skip with --offline). Uses data/dr3_noise_curve.ecsv
if present. Writes triage.csv (one row per EB: metrics, class, flags, properties), triage_report.md,
depth_ratio_vs_snr.png, triage_by_property.png, gaia_eb_recall_by_property.png. Classes and flags:
src/ebatlas/triage.py. Next: scripts/10_vetting.py to look at them by eye.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table, join

from ebatlas.catalogs import apply_refit, load_catalog, row_to_ephemeris
from ebatlas.triage import (CLASSES, classify, depth_ratio_figure, flags_for, population_figures, report,
                            run_triage, system_properties)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", help="atlas folder with summary.csv")
    ap.add_argument("--out", help="default <atlas>/triage")
    ap.add_argument("--catalog", default="data/TEBC.csv")
    ap.add_argument("--refit", default="data/tebc_refit_graded.csv")
    ap.add_argument("--xmatch", default="data/tebc_dr3_xmatch.ecsv")
    ap.add_argument("--diagnostics", default="runs/refit_diagnostics/refit_diagnostics.csv")
    ap.add_argument("--properties", default="data/tebc_dr3_properties.ecsv")
    ap.add_argument("--noise-curve", default="data/dr3_noise_curve.ecsv")
    ap.add_argument("--epoch-cache", default="cache/dr4_epoch_photometry")
    ap.add_argument("--tess-cache", default="cache/tess")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--n-boot", type=int, default=5, help="bootstrap TESS templates per EB (template noise)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--offline", action="store_true", help="no Gaia query for properties")
    a = ap.parse_args()

    atlas = Path(a.atlas); out = Path(a.out) if a.out else atlas / "triage"; out.mkdir(parents=True, exist_ok=True)
    summ = Table.read(atlas / "summary.csv", format="ascii.csv")
    cat = load_catalog(a.catalog, "tebc")
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    by = {str(r["eb_id"]): r for r in cat}
    idcol = next(c for c in summ.colnames if c.startswith("gaia_") and c.endswith("_id"))

    noise = a.noise_curve if Path(a.noise_curve).exists() else None
    tasks = []
    for r in summ:
        eb = str(r["eb_id"]); sid = int(r[idcol])
        f = Path(a.epoch_cache) / f"{sid}.ecsv"
        if sid <= 0 or eb not in by or not f.exists():
            continue
        tasks.append(dict(eb_id=eb, tic_id=int(by[eb]["tic_id"]), ephem=row_to_ephemeris(by[eb]), sid=sid,
                          epoch_file=str(f), tess_cache=a.tess_cache, noise_curve=noise, n_boot=a.n_boot))
    if a.limit:
        tasks = tasks[:a.limit]
    print(f"triage: {len(tasks)} EBs with DR4 epochs ({a.workers} worker{'s' if a.workers > 1 else ''})")
    recs = run_triage(tasks, workers=a.workers)
    t = Table(rows=recs)

    # context: refit grade, ephemeris source, atlas columns, refit-diagnostics flags
    ctx_cols = [c for c in ("refit_grade", "ephem_source") if c in cat.colnames]
    if ctx_cols:
        t = join(t, Table({"eb_id": np.asarray(cat["eb_id"]).astype(str), **{c: np.asarray(cat[c]).astype(str) for c in ctx_cols}}),
                 keys="eb_id", join_type="left")
    keep = ["eb_id", idcol, "max_phase_sigma", "n_primary_secure", "primary_depth_snr", "primary_gaia_outlier_transits"] + \
           [c for c in summ.colnames if c.startswith("in_")]
    t = join(t, summ[[c for c in keep if c in summ.colnames]], keys="eb_id", join_type="left")
    if Path(a.diagnostics).exists():
        d = Table.read(a.diagnostics, format="ascii.csv")
        t = join(t, Table({"eb_id": np.asarray(d["eb_id"]).astype(str), "refit_flags": np.asarray(d["flags"].filled("") if hasattr(d["flags"], "filled") else d["flags"]).astype(str)}),
                 keys="eb_id", join_type="left")

    # system properties
    xm3 = Table.read(a.xmatch) if Path(a.xmatch).exists() else None
    props = None
    if Path(a.properties).exists():
        props = Table.read(a.properties)
    elif not a.offline and xm3 is not None:
        from ebatlas.crossmatch import dr3_properties
        ids = sorted({int(x) for x in xm3["dr3_source_id"] if int(x) > 0})
        print(f"querying Gaia DR3 properties for {len(ids)} sources -> {a.properties}")
        props = dr3_properties(ids); props.write(a.properties, overwrite=True)
    raw = Table.read(a.catalog, format="ascii.csv")
    sp = system_properties(cat, raw, props, xm3)
    t = join(t, sp, keys="eb_id", join_type="left")

    def rowdict(r):
        d = {}
        for c in t.colnames:
            v = r[c]
            d[c] = None if np.ma.is_masked(v) else (v.item() if hasattr(v, "item") else v)
        return d

    rows = [rowdict(r) for r in t]
    for d in rows:
        for k in ("n_points", "n_in_eclipse"):
            d[k] = d.get(k) or 0
        for k in ("primary_width", "sigma_phase_gaia", "shift", "shift_err", "shift_leverage", "expected_snr",
                  "depth_ratio", "depth_ratio_err", "gaia_jitter_ratio", "primary_gaia_outlier_transits"):
            d[k] = np.nan if d.get(k) is None else d[k]
        d["refit_grade"] = d.get("refit_grade") or ""
        d["class"] = classify(d)
        d["flags"] = ";".join(flags_for(d))
    t["class"] = [d["class"] for d in rows]
    t["flags"] = [d["flags"] for d in rows]
    t.sort(["class", "eb_id"])
    t.write(out / "triage.csv", format="ascii.csv", overwrite=True)
    depth_ratio_figure(t, out)
    population_figures(t, out)
    text = report(t)
    (out / "triage_report.md").write_text(text)
    print(text)
    print(f"-> {out}/")


# The guard matters: on macOS (and Windows) worker processes start by re-importing this file,
# which must not start the run again.
if __name__ == "__main__":
    main()