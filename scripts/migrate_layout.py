"""Move your files from the old TEBC-centred names to the per-catalog layout (Dec 2026).

    python scripts/migrate_layout.py            # dry run: list every move, change nothing
    python scripts/migrate_layout.py --apply    # do the moves, and log them to migrate_layout.log

Run from the repo root, with no pipeline script running. It only moves (never copies, never
deletes) and never overwrites: a destination that already exists is reported and skipped.
Shared caches (cache/tess/, cache/dr4_epoch_photometry/, cache/dr4_epoch_rvs/, ...) and
data/dr3_noise_curve.ecsv do not move. Old run folders it does not know are listed, not moved
(delete them yourself if you don't need them).

Old -> new, for every catalog <name> (TEBC's old names had no prefix in places):

    data/TEBC.csv                         -> data/tebc/catalog.csv
    data/tess_mms/<published tables>      -> data/tess_mms/catalog/
    data/<name>_<file>                    -> data/<name>/<file>   (xmatches, refit*, refit parts, properties, .bak)
    data/dr4_<orbit table>.ecsv (TEBC)    -> data/tebc/dr4_<orbit table>.ecsv
    dr4_targets.csv, dr4_targets_<name>.csv -> data/<name>/dr4_targets.csv
    atlas_dr4/, atlas_<name>_dr4/         -> atlas/<name>/
    verify_dr3*/  (TEBC), verify_dr3_<name>/ -> runs/<name>/verify_dr3*/
    runs/refit_diagnostics, refit_oc, dr4_prelim, vetting (TEBC) -> runs/tebc/...
    runs/<name>_refit_diagnostics, ... (others)                  -> runs/<name>/...
    vetting/labels_*.csv, vetting/vetting_report.md (TEBC)       -> vetting/tebc/

Tracked files (atlas/<name>/summary.csv and reports, vetting labels) move too: afterwards run
`git add -A atlas atlas_dr4 vetting` so git records them as renames, and commit.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ORBIT_TABLES = ("nss_two_body_orbit", "rvs_two_body_orbit")
RUN_FOLDERS = ("refit_diagnostics", "refit_oc", "dr4_prelim", "vetting")


def _catalog_names():
    try:
        from ebatlas.paths import CATALOG_NAMES
        return CATALOG_NAMES
    except Exception:                                   # migrating before the package is reinstalled
        return ("tebc", "tess_mms")


def plan(root=".", names=None):
    """[(src, dst, note)] of moves that would happen now (sources that exist), relative to root."""
    root = Path(root)
    names = names or _catalog_names()
    moves = []

    def add(src, dst, note=""):
        if (root / src).exists() and Path(src) != Path(dst):
            moves.append((str(src), str(dst), note))

    for name in names:
        d = Path("data") / name
        # the catalog export
        if name == "tebc":
            add("data/TEBC.csv", d / "catalog.csv", "catalog export")
        elif (root / d).is_dir() and not (root / d / "catalog").exists():
            for f in sorted((root / d).iterdir()):     # an old data/<name>/ held only the published tables
                add(d / f.name, d / "catalog" / f.name, "catalog table")
        elif (root / "data" / f"{name}.csv").exists():
            add(f"data/{name}.csv", d / "catalog.csv", "catalog export")
        # derived files with the catalog prefix
        if (root / "data").is_dir():
            for f in sorted((root / "data").glob(f"{name}_*")):
                if f.is_file():
                    add(Path("data") / f.name, d / f.name[len(name) + 1:], "derived")
        if name == "tebc":
            for t in ORBIT_TABLES:
                add(f"data/dr4_{t}.ecsv", d / f"dr4_{t}.ecsv", "orbit solutions (step 11)")
            add("dr4_targets.csv", d / "dr4_targets.csv", "target list")
        else:
            add(f"dr4_targets_{name}.csv", d / "dr4_targets.csv", "target list")
        # outputs
        add("atlas_dr4" if name == "tebc" else f"atlas_{name}_dr4", Path("atlas") / name, "atlas")
        r = Path("runs") / name
        if name == "tebc":
            for v in sorted(root.glob("verify_dr3*")):
                if v.is_dir() and not any(v.name == f"verify_dr3_{n}" for n in names if n != "tebc"):
                    add(v.name, r / v.name, "DR3 verification")
            for f in RUN_FOLDERS:
                add(Path("runs") / f, r / f, "run outputs")
            for f in ("vetting_report.md",):
                add(Path("vetting") / f, Path("vetting") / "tebc" / f, "vetting (committed)")
            if (root / "vetting").is_dir():
                for f in sorted((root / "vetting").glob("labels_*.csv")):
                    add(Path("vetting") / f.name, Path("vetting") / "tebc" / f.name, "vetting labels (committed)")
        else:
            add(f"verify_dr3_{name}", r / "verify_dr3", "DR3 verification")
            for f in RUN_FOLDERS:
                add(Path("runs") / f"{name}_{f}", r / f, "run outputs")
    return moves


def leftovers(root=".", names=None):
    """Old-style things plan() does not move: unknown run folders, for you to keep or delete."""
    root = Path(root)
    names = names or _catalog_names()
    known = set(names) | set(RUN_FOLDERS) | {f"{n}_{f}" for n in names for f in RUN_FOLDERS}
    out = []
    if (root / "runs").is_dir():
        out += [f"runs/{p.name}" for p in sorted((root / "runs").iterdir()) if p.name not in known]
    if (root / "data" / "old").exists():
        out.append("data/old")
    return out


def _move(src, dst, log):
    """Move a file or folder; folders merge into an existing destination file by file. Never overwrites."""
    src, dst = Path(src), Path(dst)
    if src.is_dir() and dst.is_dir():
        for f in sorted(src.rglob("*")):
            if f.is_file():
                _move(f, dst / f.relative_to(src), log)
        for f in sorted(src.rglob("*"), reverse=True):     # remove the folders left empty
            if f.is_dir() and not any(f.iterdir()):
                f.rmdir()
        if not any(src.iterdir()):
            src.rmdir()
        return
    if dst.exists():
        log.append(f"SKIPPED (destination exists): {src} -> {dst}")
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    log.append(f"moved {src} -> {dst}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true", help="do the moves (default: only list them)")
    ap.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    root = Path(a.root)
    moves = plan(root)
    if not moves:
        print("nothing to move: already on the per-catalog layout")
    for src, dst, note in moves:
        clash = "   [destination exists: will merge/skip]" if (root / dst).exists() else ""
        print(f"{'move' if a.apply else 'would move'}  {src:45s} -> {dst}   ({note}){clash}")
    left = leftovers(root)
    if left:
        print("\nnot moved (old runs or files the pipeline no longer uses; delete or keep as you like):")
        for x in left:
            print(f"  {x}")
    if not a.apply:
        print("\ndry run: nothing changed. Run again with --apply to move.")
        return 0
    log = []
    for src, dst, _ in moves:
        _move(root / src, root / dst, log)
    (root / "migrate_layout.log").write_text("\n".join(log) + "\n")
    skipped = [x for x in log if x.startswith("SKIPPED")]
    print(f"\n{len(log) - len(skipped)} moved, {len(skipped)} skipped (see migrate_layout.log)")
    for x in skipped:
        print("  " + x)
    print("next: git add -A atlas atlas_dr4 vetting && git status   (then commit)")
    return 1 if skipped else 0


if __name__ == "__main__":
    sys.exit(main())
