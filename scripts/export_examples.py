"""Pick example atlas pages, copy them into docs/ for the repo, and print headline counts.

    python scripts/export_examples.py [atlas/tebc] [docs/dr4_examples] [--per 2] [--name tebc]

Reads <atlas>/summary.csv (from ebatlas-build / 02_release_day.sh), joins the refit grade
(data/<name>/refit_graded.csv) and the 08 diagnostics if present, and picks up to --per pages in
each category, best first, each EB used once:

  caught        Gaia epochs securely inside the primary eclipse (>= 3) with a clear dip
                (depth S/N >= 5), on a reliable ephemeris (max phase sigma < 0.01)
  both          as caught, and the secondary eclipse too
  missed        reliable ephemeris, >= 40 Gaia epochs, and not one even possibly in primary
                eclipse: Gaia got unlucky
  not_in_gaia_eb  caught, but not in Gaia DR4 vari_eclipsing_binary ("Gaia never flagged these")
  outlier       caught, and Gaia flagged in-eclipse transits as outliers for its mean photometry

Writes <dest>/<category>__<eb_id>.png and <dest>/README.md (counts, the examples, how they were
made, acknowledgements). Only use pages made from public DR4 data: pre-release material stays in
private_figures/ (CONTRIBUTING.md).
"""
import argparse
import shutil
from datetime import date
from pathlib import Path

import numpy as np
from astropy.table import Table, join

from ebatlas.paths import add_name_argument, fill_defaults

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("atlas", nargs="?", help="atlas folder with summary.csv and <eb_id>.png pages (default atlas/<name>)")
ap.add_argument("dest", nargs="?", default="docs/dr4_examples")
ap.add_argument("--per", type=int, default=2, help="examples per category")
ap.add_argument("--refit", default=None)
ap.add_argument("--diagnostics", default=None)
ap.add_argument("--min-snr", type=float, default=5.0)
ap.add_argument("--max-sigma", type=float, default=0.01)
add_name_argument(ap)
a = ap.parse_args()
paths = fill_defaults(a, atlas="atlas_dir", refit="refit_graded", diagnostics="diagnostics")

atlas = Path(a.atlas)
s = Table.read(atlas / "summary.csv", format="ascii.csv")
s = s[np.asarray(s["has_epoch_phot"]).astype(str) == "True"]
if Path(a.refit).exists():
    g = Table.read(a.refit, format="ascii.csv")[["eb_id", "refit_grade", "refit_period"]]
    s = join(s, g, keys="eb_id", join_type="left")
core = set()
if Path(a.diagnostics).exists():
    from ebatlas.refit_diagnostics import clean_core
    d = Table.read(a.diagnostics, format="ascii.csv")
    core = {str(e) for e in d["eb_id"][clean_core(d)]}


def col(name, fill=np.nan):
    if name not in s.colnames:
        return np.full(len(s), fill)
    c = s[name]
    v = np.asarray(c.filled(fill) if hasattr(c, "filled") else c)
    return v


def as_bool(name):
    v = np.asarray(col(name, "")).astype(str)
    return np.where(v == "True", 1, np.where(v == "False", 0, -1))       # -1 = unknown


f = lambda n: np.asarray(col(n), float)
reliable = f("max_phase_sigma") < a.max_sigma
caught = reliable & (f("n_primary_secure") >= 3) & (f("primary_depth_snr") >= a.min_snr)
both = caught & (f("n_secondary_secure") >= 2) & (f("secondary_depth_snr") >= a.min_snr)
missed = reliable & (f("n_epochs") >= 40) & (f("n_primary_possible") == 0)
in_eb = as_bool("in_vari_eclipsing_binary")
not_eb = caught & (in_eb == 0)
outl = caught & (f("primary_gaia_outlier_transits") >= 1)
is_core = np.array([str(e) in core for e in s["eb_id"]])

cats = [("caught", caught, -f("primary_depth_snr")), ("both", both, -f("secondary_depth_snr")),
        ("missed", missed, -f("n_epochs")), ("not_in_gaia_eb", not_eb, -f("primary_depth_snr")),
        ("outlier", outl, -f("primary_gaia_outlier_transits"))]

n = len(s); nr = int(reliable.sum())
lines = [f"EBs with DR4 epoch photometry in this atlas: {n}",
         f"  reliable ephemeris (max phase sigma < {a.max_sigma}): {nr}",
         f"  of those, primary eclipse clearly caught: {int(caught.sum())} ({caught.sum() / max(nr, 1):.0%})",
         f"  ... and the secondary too: {int(both.sum())}",
         f"  no epoch even possibly in primary (>= 40 epochs): {int(missed.sum())}",
         f"  caught but not in Gaia DR4 vari_eclipsing_binary: {int(not_eb.sum())}"
         + ("" if (in_eb >= 0).any() else " (membership column missing)"),
         f"  caught, with in-eclipse transits Gaia flagged as outliers: {int(outl.sum())}"]
print("\n".join(lines))

dest = Path(a.dest); dest.mkdir(parents=True, exist_ok=True)
used, picked = set(), []
for name, mask, key in cats:
    idx = np.where(mask)[0]
    idx = idx[np.lexsort((key[idx], ~is_core[idx]))]                    # clean core first, then best
    k = 0
    for i in idx:
        eb = str(s["eb_id"][i])
        page = atlas / f"{eb}.png"
        if eb in used or not page.exists():
            continue
        shutil.copy(page, dest / f"{name}__{eb}.png")
        used.add(eb); picked.append((name, i)); k += 1
        if k >= a.per:
            break

desc = {"caught": "primary eclipse clearly caught", "both": "both eclipses caught",
        "missed": "Gaia never landed in primary eclipse", "not_in_gaia_eb": "caught, but not in Gaia's EB table",
        "outlier": "Gaia flagged in-eclipse transits as outliers"}
fmt = lambda v, p: "–" if not np.isfinite(v) else f"{v:.{p}f}"
md = [f"# DR4 atlas examples", "",
      f"Made {date.today():%b %d, %Y} with `scripts/export_examples.py` from an early atlas run "
      f"(`ebatlas-build ... --cached-only`) on the {n} {paths.name} EBs ({paths.title}) whose DR4 epoch photometry had been "
      "downloaded so far. Counts will change as the full atlas fills in.", "",
      "Each page: TESS light curve folded on the refit ephemeris with the Gaia DR4 epochs on top "
      "(row 1), zooms on the primary and secondary eclipse (row 2), and the Gaia photometry against time (row 3).", "",
      "## Counts so far", "", "```", *lines, "```", "",
      "## Examples", "",
      "| page | what it shows | grade | P (d) | Gaia epochs | in primary (secure) | primary depth S/N | max phase σ |",
      "|---|---|---|---|---|---|---|---|"]
for name, i in picked:
    eb = str(s["eb_id"][i]); r = s[i]
    grade = str(r["refit_grade"]) if "refit_grade" in s.colnames and not np.ma.is_masked(r["refit_grade"]) else "–"
    per = fmt(float(r["refit_period"]), 4) if "refit_period" in s.colnames and not np.ma.is_masked(r["refit_period"]) else "–"
    md.append(f"| [{eb}]({name}__{eb}.png) | {desc[name]} | {grade} | {per} | {int(f('n_epochs')[i])} | "
              f"{int(f('n_primary_secure')[i])} | {fmt(f('primary_depth_snr')[i], 1)} | {fmt(f('max_phase_sigma')[i], 4)} |")
md += ["", "## Acknowledgements", "",
       "This work has made use of data from the European Space Agency (ESA) mission Gaia "
       "(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium "
       "(DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided "
       "by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. "
       "It includes data collected by the TESS mission, funded by NASA's Science Mission Directorate. "
       "Ephemerides start from the TESS Eclipsing Binary Catalog (Prša et al. 2022), refit with all TESS sectors.", ""]
(dest / "README.md").write_text("\n".join(md))
print(f"\n{len(picked)} pages -> {dest}/ (+ README.md)")
for name, i in picked:
    print(f"  {name:15s} {s['eb_id'][i]}")