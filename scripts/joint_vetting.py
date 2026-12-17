"""Step-20 fits to check by eye, and a sheet to mark them in.

    python scripts/joint_vetting.py                         # new: clean orbits on EBs Gaia gives no outer orbit
    python scripts/joint_vetting.py --sample disagree       # clean, Gaia has an outer orbit at another period (> 5%)
    python scripts/joint_vetting.py --sample near --copy-pages
    python scripts/joint_vetting.py --list                  # how many fits each sample holds

Samples (clean = `fit_quality` in scripts/20_joint_search.py, the report's 'quality' column):
  new       clean, periodogram start, EB without a Gaia outer orbit: the possible new detections
  disagree  clean, periodogram start, Gaia's outer orbit is more than 5% away in period
  gaia      clean and agreeing with Gaia (periodogram starts within 5%, and fits started at Gaia's orbit)
  near      not clean only because not converged
  clean     every clean fit

Writes vetting/<name>/joint_<sample>_<vetter>.csv (commit it: IDs, fit summary, your marks). Open it in
Excel, Numbers or Google Sheets, fill 'verdict' (good / bad / unsure) and 'notes', save as CSV. Rerunning
keeps every verdict and note already entered (matched by fit key), including fits no longer in the sample.
--copy-pages copies the pages, numbered in the sheet's order, to runs/<name>/joint_vetting/<sample>/
(pages are read from atlas/<name>/joint/pages/ on the machine that ran step 20).
"""
import argparse
import csv
import importlib.util
import shutil
from pathlib import Path

import numpy as np

from ebatlas.paths import add_name_argument, catalog_paths

ROOT = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("s20", ROOT / "20_joint_search.py")
s20 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s20)
f_, fit_quality = s20._f, s20.fit_quality

SAMPLES = ("new", "disagree", "gaia", "near", "clean")
MARKS = ("verdict", "notes")
FIELDS = ("n", "key", "eb_id", "tic_id", "sample", "model", "tier", "seen_by", "morph", "P1_d", "P2_d", "P2_range_d", "e",
          "measured", "dBIC", "dchi2_timing_astrometry_rv", "gaia_P2_d", "flags", "page") + MARKS


def samples(fits, rows):
    """{sample: [fit rows]} under one definition of clean and of 'Gaia has an outer orbit'."""
    gaia_p2 = {str(r["eb_id"]): f_(r.get("gaia_P2")) for r in rows}
    gaia_eb = {e for e, p in gaia_p2.items() if np.isfinite(p)} | {str(r["eb_id"]) for r in fits if r.get("start") == "gaia"}
    out = {s: [] for s in SAMPLES}
    for r in fits:
        if str(r.get("status")) != "ok":
            continue
        q, eb, pg = fit_quality(r), str(r["eb_id"]), r.get("start") == "periodogram"
        if q == ["not_converged"]:
            out["near"].append(r)
        if q:
            continue
        out["clean"].append(r)
        off = abs(f_(r["P"]) / gaia_p2.get(eb, np.nan) - 1)
        if pg and eb not in gaia_eb:
            out["new"].append(r)
        elif pg and off >= 0.05:
            out["disagree"].append(r)
        elif eb in gaia_eb:
            out["gaia"].append(r)
    for s in out:
        out[s].sort(key=lambda r: (r.get("model") != "physical", -np.nan_to_num(f_(r.get("dBIC")), nan=-1e300)))
    return out, gaia_p2


def line(r, n, sample, gaia_p2, flags, page):
    g = lambda k, f="{:.2f}": f.format(f_(r.get(k))) if np.isfinite(f_(r.get(k))) else ""
    measured = (f"M3 {g('M3')} Msun, i {g('i_deg', '{:.0f}')}" if r.get("model") == "physical" else
                "; ".join(x for x in (f"a0 {g('a0_mas')} mas" if g("a0_mas") else "",
                                      f"light time {g('ltte_s', '{:.0f}')} s" if g("ltte_s") else "",
                                      f"K {g('K_kms', '{:.1f}')} km/s" if g("K_kms") else "") if x))
    gp = gaia_p2.get(str(r["eb_id"]), np.nan)
    return dict(n=n, key=r["key"], eb_id=r["eb_id"], tic_id=r["eb_id"].split(".")[0].replace("TIC", ""), sample=sample,
                model=r.get("model"), tier=r.get("tier"), seen_by=r.get("model_basis"), morph=r.get("morph_class"),
                P1_d=g("P1", "{:.4f}"), P2_d=g("P", "{:.1f}"), P2_range_d=f"{g('P_lo', '{:.1f}')}-{g('P_hi', '{:.1f}')}",
                e=g("e"), measured=measured, dBIC=g("dBIC", "{:.0f}"),
                dchi2_timing_astrometry_rv=" / ".join(g(f"{k}_dchi2", "{:.0f}") or "-" for k in ("timing", "astrometry", "rv")),
                gaia_P2_d="" if not np.isfinite(gp) else f"{gp:.1f}", flags=flags.get(str(r["eb_id"]), ""),
                page=page, verdict="", notes="")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_name_argument(ap)
    ap.add_argument("--sample", choices=SAMPLES, default="new")
    ap.add_argument("--vetter", default="dom", help="your name, in the sheet's file name")
    ap.add_argument("--copy-pages", action="store_true")
    ap.add_argument("--list", action="store_true", help="only print the size of each sample")
    a = ap.parse_args()
    p = catalog_paths(a.name)
    joint = Path(p.atlas_dir) / "joint"
    fits, rows = s20.read_rows(joint / "fits.csv"), s20.read_rows(joint / "periodogram.csv")
    if not fits:
        raise SystemExit(f"no fits in {joint / 'fits.csv'}: run step 20's fit stage first")
    by, gaia_p2 = samples(fits, rows)
    if a.list:
        for s in SAMPLES:
            print(f"{s:9s} {len(by[s]):5d} fits, {len({r['eb_id'] for r in by[s]}):5d} EBs")
        return
    flags = {str(r["eb_id"]): s20._txt(r.get("flags")) for r in rows}
    out = Path("vetting") / a.name / f"joint_{a.sample}_{a.vetter}.csv"
    prev = {}
    if out.exists():                                    # keep what was marked before
        with open(out, newline="") as fh:
            prev = {r["key"]: r for r in csv.DictReader(fh)}
    pages = Path(p.runs_dir) / "joint_vetting" / a.sample
    sheet = []
    for n, r in enumerate(by[a.sample], 1):
        src, dst = joint / "pages" / f"{r['key']}.png", pages / f"{n:03d}_{r['key']}.png"
        row = line(r, n, a.sample, gaia_p2, flags, str(dst if a.copy_pages else src))
        row.update({k: prev.get(r["key"], {}).get(k, "") for k in MARKS})
        if a.copy_pages and src.exists():
            pages.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        sheet.append(row)
    now = {row["key"] for row in sheet}
    gone = [dict(r, sample=r.get("sample", "").replace(" (no longer in sample)", "") + " (no longer in sample)")
            for k, r in prev.items() if k not in now and (r.get("verdict") or r.get("notes"))]
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(sheet + gone)
    missing = sum(not (joint / "pages" / f"{r['key']}.png").exists() for r in by[a.sample])
    print(f"{a.sample}: {len(sheet)} fits -> {out}" + (f" ({len(gone)} marked rows kept from before)" if gone else ""))
    if a.copy_pages:
        print(f"pages -> {pages}" + (f" ({missing} not found under {joint / 'pages'})" if missing else ""))
    elif missing:
        print(f"{missing} pages not found under {joint / 'pages'} (not in git: use the machine that ran step 20)")


if __name__ == "__main__":
    main()
