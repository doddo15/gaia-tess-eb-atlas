"""Inventory the data that git does not carry, and check a copy of it on another machine.

    python scripts/check_data.py                              # what is here, what is missing (TEBC essential)
    python scripts/check_data.py --name tess_mms              # another catalog's files as the essential ones
    python scripts/check_data.py --write-manifest data_manifest.txt
    python scripts/check_data.py --compare data_manifest.txt  # on the new machine, after copying

Run from the repo root. Everything under data/, cache/, runs/, tests/private/ and
private_figures/ is gitignored, so `git clone` alone does not bring it. The manifest holds
the size and SHA-256 of every file in data/ and the file count and total size of each
cache/run folder; --compare reports anything missing, truncated or changed.
"""
import argparse
import hashlib
import subprocess
from pathlib import Path

from ebatlas.paths import CATALOG_NAMES, SHARED, catalog_paths


def groups(name="tebc"):
    """(ESSENTIAL, USEFUL) as (path, how hard it is to get back) for catalog `name`; every other
    catalog's data/<other>/ folder is listed as useful."""
    p = catalog_paths(name)
    essential = [
        (p.catalog, f"catalog export ({p.title}); re-download"),
        (p.dr3_xmatch, "stage-1 TIC->DR3 cross-match; thousands of archive queries to redo"),
        (p.dr4_xmatch, "DR3->DR4 cross-match; redo with 06 --refresh-xmatch (archive 429s)"),
        (p.refit, "the full cluster refit (one row per EB)"),
        (p.refit_timings, "every sector timing: input to grading and O-C work"),
        (p.refit_sectors, "every sector's status (timed, or why not)"),
        (SHARED["tess_cache"], "TESS light curves (3-6 GB for TEBC); days of MAST downloads to redo"),
    ]
    useful = [
        (SHARED["noise_curve"], "DR3 constant-star noise curve; redo with diagnose_errors.py --noise-curve"),
        (SHARED["dr4_epoch_cache"], "DR4 epoch photometry downloaded so far; slow DataLink fetches to redo"),
        (SHARED["dr3_epoch_cache"], "DR3 epoch photometry used in verification"),
        (SHARED["rv_cache"], "DR4 epoch RVs (step 12); DataLink fetches to redo"),
        (p.refit_graded, "re-made in seconds by 07_grade_refit.py"),
        (p.refit_summary, "re-made by 05_merge_refit.py"),
        (p.dr3_properties, "Gaia DR3 properties for 09; one archive query"),
        (p.refit_oc_dir, "per-EB O-C figures from the cluster refit"),
    ] + [(catalog_paths(o).data_dir, f"everything for the {o} catalog") for o in CATALOG_NAMES if o != name]
    return essential, useful


ESSENTIAL, USEFUL = groups()
PRIVATE = [
    ("tests/private", "pre-release Gaia sample: never commit or post"),
    ("private_figures", "figures from pre-release data: never commit or post"),
]
SKIP = {"__pycache__", ".pytest_cache", ".ipynb_checkpoints"}


def _files(p):
    p = Path(p)
    if p.is_file():
        return [p]
    return sorted(f for f in p.rglob("*") if f.is_file() and not SKIP & set(f.parts)) if p.is_dir() else []


def _human(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024


def _sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _describe(path):
    fs = _files(path)
    if not fs:
        return None
    size = sum(f.stat().st_size for f in fs)
    if Path(path).is_file():
        return _human(size)
    extra = ""
    if Path(path).name == "tess":
        n_npz = sum(f.suffix == ".npz" for f in fs); n_none = sum(f.suffix == ".none" for f in fs)
        extra = f" ({n_npz} with data, {n_none} with none)"
    return f"{len(fs)} files, {_human(size)}{extra}"


def inventory():
    missing = 0
    for title, group, required in (("Essential", ESSENTIAL, True), ("Useful", USEFUL, False),
                                   ("Private (keep off git)", PRIVATE, False)):
        print(f"\n{title}")
        for path, why in group:
            d = _describe(path)
            mark = "ok " if d else ("MISSING" if required else "-  ")
            missing += required and not d
            print(f"  {mark:7s} {path:34s} {d or '':38s} {why}")
    known = {p for g in (ESSENTIAL, USEFUL, PRIVATE) for p, _ in g}
    try:
        out = subprocess.run(["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--directory"],
                             capture_output=True, text=True, check=True).stdout.split()
        other = []
        for o in (o.rstrip("/") for o in out):
            if SKIP & set(Path(o).parts) or o.endswith(".egg-info") or o in known:
                continue
            if any(k.startswith(o + "/") for k in known):        # e.g. runs/ holds runs/refit_oc: look inside
                other += [c.as_posix() for c in sorted(Path(o).iterdir())
                          if c.as_posix() not in known and not any(k.startswith(c.as_posix() + "/") for k in known)
                          and c.name not in SKIP]
            elif not any(o.startswith(k + "/") for k in known):
                other.append(o)
        if other:
            print("\nOther gitignored files and folders (not in the lists above; copy them if you want them)")
            for o in other:
                print(f"  {o:40s} {_describe(o) or ''}")
    except (OSError, subprocess.CalledProcessError):
        print("\n(not a git checkout: cannot list other gitignored files)")
    print("\nAll essential files present." if not missing else f"\n{missing} essential item(s) missing.")
    return missing


def manifest_lines():
    lines = []
    for f in _files("data"):
        lines.append(f"file\t{f.as_posix()}\t{f.stat().st_size}\t{_sha(f)}")
    for path, _ in ESSENTIAL + USEFUL + PRIVATE:
        if Path(path).is_dir():
            fs = _files(path)
            lines.append(f"dir\t{path}\t{len(fs)}\t{sum(f.stat().st_size for f in fs)}")
    for d in sorted(Path("runs").glob("*")) if Path("runs").is_dir() else []:
        if d.is_dir() and d.as_posix() not in {p for p, _ in USEFUL}:
            fs = _files(d)
            lines.append(f"dir\t{d.as_posix()}\t{len(fs)}\t{sum(f.stat().st_size for f in fs)}")
    return lines


def compare(path):
    bad = 0
    for line in Path(path).read_text().splitlines():
        kind, p, a, b = line.split("\t")
        if kind == "file":
            f = Path(p)
            if not f.is_file():
                print(f"  MISSING  {p}"); bad += 1
            elif f.stat().st_size != int(a) or _sha(f) != b:
                print(f"  CHANGED  {p} (size {f.stat().st_size} vs {a})"); bad += 1
        else:
            fs = _files(p)
            n, size = len(fs), sum(f.stat().st_size for f in fs)
            if n < int(a) or size < int(b):
                print(f"  SHORT    {p}: {n} files / {_human(size)} here vs {a} / {_human(int(b))}"); bad += 1
    print("Copy complete: everything in the manifest is here." if not bad else f"{bad} problem(s); copy those again.")
    return bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-manifest", metavar="FILE")
    ap.add_argument("--compare", metavar="FILE")
    ap.add_argument("--name", default="tebc", choices=CATALOG_NAMES, help="which catalog's files are essential")
    a = ap.parse_args()
    ESSENTIAL, USEFUL = groups(a.name)
    if a.compare:
        raise SystemExit(1 if compare(a.compare) else 0)
    m = inventory()
    if a.write_manifest:
        Path(a.write_manifest).write_text("\n".join(manifest_lines()) + "\n")
        print(f"Manifest written to {a.write_manifest} (copy it along with the data).")
    raise SystemExit(1 if m else 0)
