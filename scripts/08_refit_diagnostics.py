"""Fit-quality diagnostics for the graded refit (see src/ebatlas/refit_diagnostics.py).

    python scripts/08_refit_diagnostics.py [data/tebc_refit_graded.csv] [runs/refit_diagnostics]
    python scripts/08_refit_diagnostics.py --name tess_mms     # data/tess_mms_refit_graded.csv -> runs/tess_mms_refit_diagnostics/

Reads data/tebc_refit_timings.csv and data/tebc_refit_sectors.csv next to the graded file
(override with --timings / --sectors). Writes refit_diagnostics.csv, diag_report.md,
diag_grade_vs_width.png and diag_by_grade.png to the output folder. Takes seconds.
"""
import argparse
from pathlib import Path

from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.refit_diagnostics import diagnose, figures, report

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("graded", nargs="?")
ap.add_argument("out", nargs="?")
ap.add_argument("--timings")
ap.add_argument("--sectors")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, graded="refit_graded", out="diagnostics_dir")

src = Path(a.graded); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
stem = src.stem.replace("_graded", "")
tim = Path(a.timings) if a.timings else src.with_name(stem + "_timings.csv")
sec = Path(a.sectors) if a.sectors else src.with_name(stem + "_sectors.csv")

t = diagnose(Table.read(src, format="ascii.csv"), Table.read(tim, format="ascii.csv"),
             Table.read(sec, format="ascii.csv") if sec.exists() else None)
t.write(out / "refit_diagnostics.csv", format="ascii.csv", overwrite=True)
figures(t, out)
text = report(t)
(out / "diag_report.md").write_text(text)
print(text)
print(f"-> {out}/")