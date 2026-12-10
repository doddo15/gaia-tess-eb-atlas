"""Use a local Gaia DR4 copy (the Flatiron mirror) instead of the archive. Two steps around the mirror:

    python scripts/gaia_mirror.py targets --name tebc
        -> data/tebc/mirror_targets.csv (DR3 and, where known, DR4 IDs of every catalog source).
           Upload it with scripts/mirror_extract.py to the mirror and run, there:
           python mirror_extract.py mirror_targets.csv --out ~/extract_tebc [--heavy]

    python scripts/gaia_mirror.py import --name tebc --extract path/to/extract_tebc
        -> the same files the archive route makes: cache/dr4_epoch_photometry/, cache/dr4_epoch_rvs/,
           data/tebc/dr4_<orbit table>.ecsv, data/tebc/dr4_xmatch.ecsv (or dr4_xmatch_mirror.ecsv
           next to an existing one, to compare), and data/tebc/mirror/ with every extracted table.
           Already-cached sources are kept unless --overwrite.

Then run the pipeline as usual (prefetch_dr4/06 find the epochs cached; 11 finds the orbit caches;
12 finds the epoch RVs). See src/ebatlas/gaia_mirror.py.
"""
import argparse
import sys

from ebatlas.paths import add_name_argument, catalog_paths


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("targets", help="write data/<name>/mirror_targets.csv")
    add_name_argument(t)
    i = sub.add_parser("import", help="turn a downloaded extract into the pipeline's caches")
    add_name_argument(i)
    i.add_argument("--extract", required=True, help="the folder mirror_extract.py wrote (unpacked)")
    i.add_argument("--overwrite", action="store_true", help="replace cached sources and an existing dr4_xmatch.ecsv")
    a = ap.parse_args(argv)
    p = catalog_paths(a.name)
    from ebatlas import gaia_mirror
    if a.cmd == "targets":
        tt = gaia_mirror.make_targets(p)
        out = f"{p.data_dir}/mirror_targets.csv"
        tt.write(out, format="ascii.csv", overwrite=True)
        n4 = int((tt["dr4_source_id"] > 0).sum())
        print(f"{len(tt)} sources ({n4} with a DR4 ID already, {len(tt) - n4} to match on the mirror) -> {out}")
        print("next: upload it and scripts/mirror_extract.py to the mirror and run mirror_extract.py there")
        return 0
    print(f"importing {a.extract} for {a.name} ...")
    gaia_mirror.import_extract(a.extract, p, overwrite=a.overwrite)
    return 0


if __name__ == "__main__":
    sys.exit(main())
