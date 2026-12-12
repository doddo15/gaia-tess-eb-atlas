"""Cut a few sources out of a big mirror table, to share or to look at before writing a reader.

    python scripts/sample_mirror_table.py --name tess_mms rvs_epoch_spectrum
    python scripts/sample_mirror_table.py --name tess_mms rvs_epoch_spectrum --ids 3551910607736786816 --n 3

Reads data/<name>/mirror/<table>.parquet one row group at a time (memory stays small even for the
~400 MB RVS epoch-spectrum table; every group is read, since a source's rows can span groups), keeps the rows of the chosen sources (--ids, else the first
--n sources found), and writes next to the table:
  <table>_sample.parquet   the rows, every column, as Gaia gave them (a few MB: small enough to attach)
  <table>_sample.txt       the schema, row counts per source, and one row printed column by column
                           (list columns shown by length, dtype, first values and finite range)
Needs pyarrow. Public DR4 data only.
"""
import argparse
from pathlib import Path

import numpy as np

from ebatlas.paths import add_name_argument, fill_defaults


def describe(v, k=5):
    """One cell, readably: scalars as they are, lists by length, dtype, first values and range."""
    if isinstance(v, (list, tuple, np.ndarray)):
        a = np.asarray([np.nan if x is None else x for x in v])
        s = f"list[{len(a)}] {a.dtype} first {a[:k].tolist()}"
        if a.dtype.kind in "fiu" and len(a):
            f = a[np.isfinite(a.astype(float))]
            if len(f):
                s += f", range {f.min():.6g} .. {f.max():.6g}, {np.sum(~np.isfinite(a.astype(float)))} non-finite"
        return s
    return repr(v)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table", help="mirror table name, e.g. rvs_epoch_spectrum")
    ap.add_argument("--mirror", default=None, help="default data/<name>/mirror")
    ap.add_argument("--ids", nargs="*", type=int, help="source IDs to keep (DR4)")
    ap.add_argument("--n", type=int, default=3, help="sources to keep when --ids is not given")
    ap.add_argument("--out", default=None, help="output stem (default <mirror>/<table>_sample)")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a)
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq

    mirror = Path(a.mirror or f"{paths.data_dir}/mirror")
    f = mirror / f"{a.table}.parquet"
    if not f.exists():
        have = sorted(p.stem for p in mirror.glob("*.parquet"))
        raise SystemExit(f"{f} not found. Tables in {mirror}: {', '.join(have) or 'none'}\n"
                         "RVS epoch spectra come only with mirror_extract.py --heavy (or --products rvs_epoch_spectrum).")
    pf = pq.ParquetFile(f)
    want = set(a.ids or [])
    keep, seen = [], []
    for g in range(pf.num_row_groups):
        t = pf.read_row_group(g)
        sid = t["source_id"]
        if want:
            m = pc.is_in(sid, value_set=pa.array(sorted(want), pa.int64()))
        else:
            seen += [int(x) for x in pc.unique(sid).to_pylist() if int(x) not in seen][: a.n - len(seen)]
            m = pc.is_in(sid, value_set=pa.array(seen, pa.int64())) if seen else None
        if m is not None:
            part = t.filter(m)
            if part.num_rows:
                keep.append(part)
    if not keep:
        raise SystemExit("no rows for those sources")
    s = pa.concat_tables(keep)
    stem = Path(a.out) if a.out else mirror / f"{a.table}_sample"
    pq.write_table(s, f"{stem}.parquet")
    L = [f"{f}: {pf.metadata.num_rows} rows, {pf.num_row_groups} row groups, {f.stat().st_size / 1e6:.0f} MB", "",
         "schema:", str(pf.schema_arrow), "", "rows per source in the sample:"]
    ids, counts = np.unique(np.asarray(s["source_id"]), return_counts=True)
    L += [f"  {i}: {c}" for i, c in zip(ids, counts)]
    L += ["", "first row, column by column:"]
    row = s.slice(0, 1).to_pylist()[0]
    L += [f"  {k}: {describe(v)}" for k, v in row.items()]
    Path(f"{stem}.txt").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    print(f"\n-> {stem}.parquet ({Path(f'{stem}.parquet').stat().st_size / 1e6:.2f} MB), {stem}.txt")


if __name__ == "__main__":
    main()
