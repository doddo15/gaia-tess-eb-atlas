"""Pull our sources out of a local Gaia DR4 copy (the Flatiron mirror): run this ON the mirror machine.

Stand-alone on purpose (numpy + pyarrow only, no ebatlas install): upload this file and a target
list to the Binder, run it there, download the small output folder, then on your own machine:

    python scripts/gaia_mirror.py import --name tebc --extract <downloaded folder>

Make the target list on your machine first:

    python scripts/gaia_mirror.py targets --name tebc        # -> data/tebc/mirror_targets.csv

On the mirror (a Binder terminal, or `!python ...` in a notebook):

    python mirror_extract.py tebc_mirror_targets.csv --out ~/extract_test --sample 50   # time it first
    python mirror_extract.py tebc_mirror_targets.csv --out ~/extract_tebc
    python mirror_extract.py tebc_mirror_targets.csv --out ~/extract_tebc --heavy   # + RVS epoch spectra, epoch astrometry
    python mirror_extract.py tebc_mirror_targets.csv --out ~/extract_tebc --nss-control 30000
        # + nss_control.parquet: a random sample of Gaia astrometric orbits of OTHER stars (step 13's
        #   control for Gaia's inclination bias); only a few columns, but it reads every NssTwoBodyOrbit file
    cd ~ && tar czf extract_tebc.tgz extract_tebc        # then download it from the file browser

Mirror layout (from its AGENTS.md, Dec 2026): <root>/<Group>/<Table>/data/region=<cell>/sector_<nnn>/*.parquet,
the same 1788 region cells for every table, files sorted by source_id; source_id >> 35 is the
nested HEALPix index at level 12, and metadata/healpix_distribution_*.csv gives each cell's
level-8 range. So for each table only the cells holding our sources are opened, and within a
file only the row groups whose source_id range contains one of them are read.

Targets CSV: a dr4_source_id column (-1 or empty when unknown) and/or dr3_source_id. The
Cross_match/Dr3Neighbourhood rows of every DR3 ID are extracted; sources with only a DR3 ID get
their DR4 ID from them (a probable_match first, then the nearest), as the archive route does.

Output folder: one <product>.parquet per table with every column, for our sources only, plus
manifest.json (what was asked for, what was found, how long it took). Rerunning skips products
already written (--overwrite to redo). Read-only on the mirror; writes only to --out.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

PRODUCTS = {   # name -> folder under the DR4 root
    "all_source_flags": "All-source/AllSourceFlags",
    "gaia_source": "GaiaSource",
    "vari_eclipsing_binary": "Variability/VariEclipsingBinary",
    "nss_two_body_orbit": "Non-single_stars/NssTwoBodyOrbit",
    "nss_acceleration_astro": "Non-single_stars/NssAccelerationAstro",
    "nss_multiple_orbits": "Non-single_stars/NssMultipleOrbits",
    "nss_masses": "Non-single_stars/NssMasses",
    "rvs_two_body_orbit": "Spectroscopy/RvsTwoBodyOrbit",
    "epoch_photometry": "Photometry/EpochPhotometry",
    "rvs_epoch_single": "Spectroscopy/RvsEpochParametersSingle",
    "rvs_epoch_double": "Spectroscopy/RvsEpochParametersDouble",
    "ap_rvs": "Astrophysical_parameters/ApRvs",
}
HEAVY = {
    "rvs_epoch_spectrum": "Spectroscopy/RvsEpochSpectrum",
    "epoch_astrometry": "Astrometry/EpochAstrometry",
    "ap_rvs_epoch": "Astrophysical_parameters/ApRvsEpoch",
}
NEIGHBOURHOOD = "Cross_match/Dr3Neighbourhood"


def say(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------------------- sky cells
def load_cells(root):
    """[(cell, lo, hi)] in level-8 nested HEALPix, sorted by lo."""
    f = next((root / "metadata").glob("healpix_distribution*.csv"))
    rows = []
    for line in f.read_text().splitlines():
        parts = line.strip().split(",")
        if len(parts) == 3 and parts[1].isdigit():
            rows.append((parts[0], int(parts[1]), int(parts[2])))
    rows.sort(key=lambda r: r[1])
    return rows


def cells_for(ids, cells):
    """{cell: sorted array of the ids in it} (ids whose level-8 pixel no cell covers are dropped)."""
    ids = np.unique(np.asarray(ids, dtype=np.int64))
    hp8 = ids >> 43                      # level 12 is >> 35; level 8 drops 2 x 4 more bits
    lo = np.array([c[1] for c in cells]); hi = np.array([c[2] for c in cells])
    k = np.searchsorted(lo, hp8, side="right") - 1
    ok = (k >= 0) & (hp8 <= hi[np.clip(k, 0, None)])
    out = {}
    for kk, i in zip(k[ok], ids[ok]):
        out.setdefault(cells[kk][0], []).append(i)
    return {c: np.array(v, dtype=np.int64) for c, v in out.items()}


# ------------------------------------------------------------------------------ reading
def _files(table_dir, cell=None):
    d = table_dir / "data"
    if cell is not None and (d / f"region={cell}").is_dir():
        return sorted((d / f"region={cell}").rglob("*.parquet"))
    if cell is not None and any(p.name.startswith("region=") for p in d.iterdir()):
        return []                        # this table has nothing in that cell
    return sorted(d.rglob("*.parquet"))  # table not split by region: read everything (pruned by stats)


def _read_file(path, ids, key):
    """Rows of one parquet file whose `key` is in `ids` (sorted int64), reading only row groups
    whose min/max range can hold one of them."""
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    pf = pq.ParquetFile(path)
    names = pf.schema_arrow.names
    if key not in names:
        return None, 0
    j = names.index(key)
    keep = []
    for g in range(pf.metadata.num_row_groups):
        st = pf.metadata.row_group(g).column(j).statistics
        if st is not None and st.has_min_max:
            a = np.searchsorted(ids, st.min, side="left")
            if a >= len(ids) or ids[a] > st.max:
                continue
        keep.append(g)
    if not keep:
        return None, 0
    t = pf.read_row_groups(keep)
    m = pc.is_in(t.column(key), value_set=pa.array(ids, type=pa.int64()))
    t = t.filter(m)
    return (t if t.num_rows else None), len(keep)


def extract(root, folder, ids, cells, key="source_id", key_ids_for_cells=None, workers=8):
    """All rows of DR4 table `folder` whose `key` is in `ids`. Cells come from
    `key_ids_for_cells` (default: ids). Returns (pyarrow Table or None, stats)."""
    import pyarrow as pa
    table_dir = root / folder
    ids = np.unique(np.asarray(ids, dtype=np.int64))
    by_cell = cells_for(key_ids_for_cells if key_ids_for_cells is not None else ids, cells)
    jobs = []
    if (table_dir / "data").is_dir() and any(p.name.startswith("region=") for p in (table_dir / "data").iterdir()):
        for cell in by_cell:
            for f in _files(table_dir, cell):
                jobs.append(f)
    else:
        jobs = _files(table_dir)
    t0 = time.time()
    parts, n_groups = [], 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for i, (t, g) in enumerate(ex.map(lambda f: _read_file(f, ids, key), jobs), 1):
            n_groups += g
            if t is not None:
                parts.append(t)
            if i % 200 == 0:
                say(f"    {i}/{len(jobs)} files, {sum(p.num_rows for p in parts)} rows so far")
    if parts:
        try:
            tab = pa.concat_tables(parts, promote_options="default")
        except TypeError:                # pyarrow < 14
            tab = pa.concat_tables(parts, promote=True)
    else:
        tab = None
    found = len(np.unique(tab.column(key).to_numpy())) if tab is not None else 0
    return tab, dict(files=len(jobs), row_groups=n_groups, rows=tab.num_rows if tab is not None else 0,
                     ids_asked=int(len(ids)), ids_found=int(found), seconds=round(time.time() - t0, 1))


# ------------------------------------------------------------------------------ targets
CONTROL_COLUMNS = ["source_id", "solution_type", "period", "eccentricity", "inclination", "significance",
                   "semi_major_axis", "parallax"]


def nss_control(root, exclude, n, workers=8, seed=1):
    """A random sample of astrometric orbits (solution_type containing 'Orbital' or starting 'Astro')
    from every NssTwoBodyOrbit file, without our targets: the control for Gaia's inclination bias."""
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    files = sorted((root / "Non-single_stars/NssTwoBodyOrbit/data").rglob("*.parquet"))
    t0 = time.time()

    def one(f):
        pf = pq.ParquetFile(f)
        cols = [c for c in CONTROL_COLUMNS if c in pf.schema_arrow.names]
        t = pf.read(columns=cols)
        st = pc.cast(t.column("solution_type"), pa.string())
        m = pc.or_(pc.match_substring(st, "Orbital"), pc.starts_with(st, "Astro"))
        return t.filter(m)

    parts = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for i, t in enumerate(ex.map(one, files), 1):
            parts.append(t)
            if i % 300 == 0:
                say(f"    {i}/{len(files)} files")
    tab = pa.concat_tables(parts)
    sid = tab.column("source_id").to_numpy()
    keep = np.flatnonzero(~np.isin(sid, np.fromiter(exclude, np.int64, len(exclude))))
    rng = np.random.default_rng(seed)
    pick = np.sort(rng.choice(keep, size=min(n, len(keep)), replace=False)) if len(keep) else keep
    out = tab.take(pa.array(pick))
    return out, dict(files=len(files), astrometric_orbits=int(len(keep)), sampled=int(out.num_rows),
                     seconds=round(time.time() - t0, 1))


def read_targets(path):
    import csv
    d3, d4 = [], []
    with open(path, newline="") as fh:
        for r in csv.DictReader(fh):
            def num(k):
                v = (r.get(k) or "").strip()
                if not v:
                    return -1
                try:
                    return int(v)                  # never via float: source IDs exceed 2**53
                except ValueError:
                    try:
                        return int(v.split(".")[0]) if v.replace(".", "", 1).lstrip("-").isdigit() else -1
                    except ValueError:
                        return -1
            d4.append(num("dr4_source_id")); d3.append(num("dr3_source_id"))
    return np.array(d3, dtype=np.int64), np.array(d4, dtype=np.int64)


def resolve_neighbourhood(tab):
    """One DR4 source per DR3 ID: probable_match first, then the smallest angular distance."""
    d3 = tab.column("dr3_source_id").to_numpy()
    d4 = tab.column("source_id").to_numpy()
    dist = tab.column("angular_distance").to_numpy(zero_copy_only=False).astype(float)
    prob = (tab.column("probable_match").fill_null(False).to_numpy(zero_copy_only=False).astype(bool)
            if "probable_match" in tab.column_names else np.zeros(len(d3), bool))
    order = np.lexsort((dist, ~prob, d3))
    best = {}
    for i in order:
        best.setdefault(int(d3[i]), int(d4[i]))
    return best


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", help="CSV with dr4_source_id and/or dr3_source_id")
    ap.add_argument("--root", default="/home/jovyan/gaia/dr4", help="DR4 root on the mirror")
    ap.add_argument("--out", required=True)
    ap.add_argument("--products", nargs="*", help=f"default: {' '.join(PRODUCTS)}")
    ap.add_argument("--heavy", action="store_true", help=f"also {' '.join(HEAVY)} (much bigger)")
    ap.add_argument("--workers", type=int, default=8, help="parallel file reads")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--nss-control", type=int, metavar="N",
                    help="also write nss_control.parquet: N random astrometric orbits of stars not in the targets")
    ap.add_argument("--sample", type=int, help="only the first N targets (to time a run before the full one)")
    a = ap.parse_args(argv)
    import pyarrow.parquet as pq

    root, out = Path(a.root), Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    cells = load_cells(root)
    d3, d4 = read_targets(a.targets)
    if a.sample:
        d3, d4 = d3[:a.sample], d4[:a.sample]
    say(f"{len(d3)} targets: {np.sum(d4 > 0)} with a DR4 ID, {np.sum((d4 <= 0) & (d3 > 0))} with only a DR3 ID")
    manifest_f = out / "manifest.json"
    manifest = json.loads(manifest_f.read_text()) if manifest_f.exists() else {}
    manifest.update(root=str(root), targets=str(a.targets), n_targets=int(len(d3)))

    # DR3 -> DR4: the neighbourhood rows of every DR3 ID (the import rebuilds the whole cross-match
    # from them, so it can be checked against an archive-made one); fills in missing DR4 IDs
    need = np.unique(d3[d3 > 0])
    if len(need):
        f = out / "dr3_neighbourhood.parquet"
        if f.exists() and not a.overwrite:
            nb = pq.read_table(f)
        else:
            say(f"dr3_neighbourhood: matching {len(need)} DR3 IDs ...")
            nb, st = extract(root, NEIGHBOURHOOD, need, cells, key="dr3_source_id", workers=a.workers)
            manifest["dr3_neighbourhood"] = st
            if nb is not None:
                pq.write_table(nb, f)
            say(f"  {st}")
        best = resolve_neighbourhood(nb) if nb is not None else {}
        for i in np.where((d4 <= 0) & (d3 > 0))[0]:
            d4[i] = best.get(int(d3[i]), -1)
        say(f"  {sum(int(x) in best for x in need)} of {len(need)} DR3 IDs have a DR4 counterpart")
    ids = np.unique(d4[d4 > 0])
    np.savetxt(out / "dr4_ids.txt", ids, fmt="%d")
    manifest["n_dr4_ids"] = int(len(ids))

    todo = dict(PRODUCTS) if not a.products else {p: {**PRODUCTS, **HEAVY}[p] for p in a.products}
    if a.heavy:
        todo.update(HEAVY)
    for name, folder in todo.items():
        f = out / f"{name}.parquet"
        if f.exists() and not a.overwrite:
            say(f"{name}: already extracted, skipped")
            continue
        if not (root / folder / "data").is_dir():
            say(f"{name}: {folder} not on this mirror, skipped")
            manifest[name] = {"missing": folder}
            continue
        say(f"{name}: reading {folder} ...")
        tab, st = extract(root, folder, ids, cells, workers=a.workers)
        if tab is not None:
            pq.write_table(tab, f)
        manifest[name] = {**st, "folder": folder}
        say(f"  {st['ids_found']} of {st['ids_asked']} sources, {st['rows']} rows, {st['files']} files, {st['seconds']} s")
        manifest_f.write_text(json.dumps(manifest, indent=1))
    if a.nss_control:
        f = out / "nss_control.parquet"
        if f.exists() and not a.overwrite:
            say("nss_control: already extracted, skipped")
        else:
            say(f"nss_control: sampling {a.nss_control} astrometric orbits of other stars ...")
            tab, st = nss_control(root, set(int(i) for i in ids), a.nss_control, a.workers)
            pq.write_table(tab, f)
            manifest["nss_control"] = st
            say(f"  {st}")
    manifest_f.write_text(json.dumps(manifest, indent=1))
    say(f"done -> {out}  (tar czf it and download; then gaia_mirror.py import)")
    return 0


if __name__ == "__main__":
    sys.exit(main())