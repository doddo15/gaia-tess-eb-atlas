"""Triage an atlas run: compare every EB's Gaia DR4 epochs with its TESS eclipse, classify, and
look at the classes against magnitude, period, distance, Teff, morphology and latitude.

    python scripts/09_atlas_triage.py                               # TEBC: writes atlas/tebc/triage/
    python scripts/09_atlas_triage.py --workers 3                   # more processes (default 2)
    python scripts/09_atlas_triage.py --limit 50                    # quick look
    python scripts/09_atlas_triage.py --remeasure                   # ignore saved measurements
    python scripts/09_atlas_triage.py --name tess_mms              # M&M catalog files

Order of work: everything cheap first (atlas summary, catalog, refit, cross-match, Gaia DR3
properties: one query, cached as data/<name>_dr3_properties.ecsv, skipped with --offline), so a
problem there stops the run in seconds. Then the slow part, one Gaia-vs-TESS comparison per EB,
saved every 100 EBs to <out>/triage_measurements.ecsv. A rerun reuses saved measurements and
measures only what is missing, so after a crash it resumes, and changing thresholds in
src/ebatlas/triage.py only reclassifies (seconds). Use --remeasure after the DR4 or TESS caches
change. Workers get a fresh pool every few hundred EBs; an EB that produces no result for
--stall-minutes is saved as an error (class 'error'), and --retry-errors measures those again.
Uses data/dr3_noise_curve.ecsv if present.

Writes triage.csv (one row per EB: measurements, class, flags, properties), triage_report.md,
depth_ratio_vs_snr.png, triage_by_property.png, gaia_eb_recall_by_property.png. Classes and
flags: src/ebatlas/triage.py. Next: scripts/10_vetting.py to look at them by eye.

Each worker process uses one CPU and a few hundred MB for long TESS light curves; --workers 2
keeps a laptop usable, more is faster.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table, join

from ebatlas.catalogs import apply_refit, load_catalog, row_to_ephemeris
from ebatlas.triage import (classify, depth_ratio_figure, flags_for, load_measurements, population_figures,
                            relative_scatter, report, run_triage, save_measurements, system_properties)
from ebatlas.paths import add_name_argument, fill_defaults


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="atlas folder with summary.csv (default atlas/<name>)")
    ap.add_argument("--out", help="default <atlas>/triage")
    ap.add_argument("--catalog", default=None, help="catalog file or folder (default from --name)")
    ap.add_argument("--refit", default=None)
    ap.add_argument("--xmatch", default=None)
    ap.add_argument("--diagnostics", default=None)
    ap.add_argument("--properties", default=None)
    ap.add_argument("--noise-curve", default="data/dr3_noise_curve.ecsv")
    ap.add_argument("--epoch-cache", default="cache/dr4_epoch_photometry")
    ap.add_argument("--tess-cache", default="cache/tess")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--n-boot", type=int, default=5, help="bootstrap TESS templates per EB (template noise)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--remeasure", action="store_true", help="ignore saved measurements")
    ap.add_argument("--retry-errors", action="store_true", help="measure again EBs saved with an error (e.g. timeouts)")
    ap.add_argument("--stall-minutes", type=float, default=15,
                    help="give up on EBs that produce no result for this long (they are saved as errors)")
    ap.add_argument("--offline", action="store_true", help="no Gaia query for properties")
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, catalog="catalog", refit="refit_graded", xmatch="dr3_xmatch", diagnostics="diagnostics",
                  properties="dr3_properties", atlas="atlas_dir")

    # ---- 1. everything cheap, so problems show up before the slow part -------------------------
    atlas = Path(a.atlas); out = Path(a.out) if a.out else atlas / "triage"; out.mkdir(parents=True, exist_ok=True)
    summ = Table.read(atlas / "summary.csv", format="ascii.csv")
    cat = load_catalog(a.catalog, a.name)
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    by = {str(r["eb_id"]): r for r in cat}
    idcol = next(c for c in summ.colnames if c.startswith("gaia_") and c.endswith("_id"))
    xm3 = Table.read(a.xmatch) if Path(a.xmatch).exists() else None
    props = None
    if Path(a.properties).exists():
        props = Table.read(a.properties)
    elif not a.offline and xm3 is not None:
        from ebatlas.crossmatch import dr3_properties
        ids = sorted({int(x) for x in xm3["dr3_source_id"] if int(x) > 0})
        print(f"querying Gaia DR3 properties for {len(ids)} sources -> {a.properties}")
        props = dr3_properties(ids)
        props.write(a.properties, overwrite=True)
    sp = system_properties(cat, dr3_props=props, xm3=xm3)
    diag = Table.read(a.diagnostics, format="ascii.csv") if Path(a.diagnostics).exists() else None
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

    # ---- 2. the slow part: measure, with checkpoints ------------------------------------------
    ckpt = out / "triage_measurements.ecsv"
    done = {} if a.remeasure else load_measurements(ckpt)
    if a.retry_errors:
        done = {k: v for k, v in done.items() if not v.get("error")}
    todo = [t for t in tasks if t["eb_id"] not in done]
    print(f"triage: {len(tasks)} EBs with DR4 epochs; {len(tasks) - len(todo)} already measured "
          f"({ckpt.name}), {len(todo)} to measure with {a.workers} worker{'s' if a.workers > 1 else ''}")
    if todo:
        def checkpoint(i, rec):
            done[rec["eb_id"]] = rec
            if (i + 1) % 100 == 0 or i + 1 == len(todo):
                save_measurements(list(done.values()), ckpt)
        run_triage(todo, workers=a.workers, on_result=checkpoint, stall_timeout=60 * a.stall_minutes)
    recs = [done[t["eb_id"]] for t in tasks if t["eb_id"] in done]
    if not recs:
        raise SystemExit("nothing to triage")
    t = Table(rows=recs, names=list(recs[0]))

    # ---- 3. context, classes, outputs (seconds) -----------------------------------------------
    ctx_cols = [c for c in ("refit_grade", "ephem_source") if c in cat.colnames]
    if ctx_cols:
        t = join(t, Table({"eb_id": np.asarray(cat["eb_id"]).astype(str),
                           **{c: np.asarray(cat[c]).astype(str) for c in ctx_cols}}), keys="eb_id", join_type="left")
    keep = ["eb_id", idcol, "max_phase_sigma", "n_primary_secure", "primary_depth_snr",
            "primary_gaia_outlier_transits"] + [c for c in summ.colnames if c.startswith("in_")]
    t = join(t, summ[[c for c in keep if c in summ.colnames]], keys="eb_id", join_type="left")
    if diag is not None:
        fl = diag["flags"].filled("") if hasattr(diag["flags"], "filled") else diag["flags"]
        t = join(t, Table({"eb_id": np.asarray(diag["eb_id"]).astype(str), "refit_flags": np.asarray(fl).astype(str)}),
                 keys="eb_id", join_type="left")
    t = join(t, sp, keys="eb_id", join_type="left")
    t["gaia_jitter_rel"] = relative_scatter(t)

    rows = []
    for r in t:
        d = {c: (None if np.ma.is_masked(r[c]) else (r[c].item() if hasattr(r[c], "item") else r[c])) for c in t.colnames}
        for k in ("primary_gaia_outlier_transits", "gaia_jitter_rel"):
            d[k] = np.nan if d.get(k) is None else d[k]
        d["refit_grade"] = d.get("refit_grade") or ""
        d["class"] = classify(d)
        d["flags"] = ";".join(flags_for(d))
        rows.append(d)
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


# The guard matters: on macOS (and Windows) the worker processes start by re-importing this file,
# which must not start the run again.
if __name__ == "__main__":
    main()