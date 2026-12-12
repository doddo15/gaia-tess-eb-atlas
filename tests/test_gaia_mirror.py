"""Local DR4 copy: mirror_extract.py on a fake mirror (same layout as the Flatiron one), then the import."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")

ROOT = Path(__file__).resolve().parents[1]
HP8 = {"000": (0, 4095), "001": (4096, 8191), "002": (8192, 12287)}


def sid(hp8, k):
    return (hp8 << 43) | k


A, B, C, OTHER = sid(10, 1), sid(5000, 7), sid(5000, 9), sid(9000, 3)   # A in cell 000; B, C in 001; OTHER elsewhere
A3, C3 = sid(10, 101), sid(5000, 109)                                     # their DR3 IDs (same sky cell)


def _mod():
    spec = importlib.util.spec_from_file_location("mirror_extract", ROOT / "scripts" / "mirror_extract.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _write(root, folder, cell, table, row_group_size=None):
    d = root / folder / "data" / f"region={cell}" / "sector_001"
    d.mkdir(parents=True, exist_ok=True)
    name = folder.split("/")[-1]
    pq.write_table(table, d / f"{name}_{cell}_001_001.parquet", row_group_size=row_group_size)


def _phot(ids, n=12):
    rows = {k: [] for k in ("source_id", "transit_id", "g_n_obs", "g_obs_time", "g_flux", "g_flux_error", "g_mag",
                            "bp_obs_time", "bp_flux", "bp_flux_error", "bp_mag", "rp_obs_time", "rp_flux",
                            "rp_flux_error", "rp_mag", "transit_acq_flags", "phot_ccd_proc_flags", "xp_ccd_info_flags")}
    for s in ids:
        for i in range(n):
            t = 1800.0 + 13.1 * i
            rows["source_id"].append(s); rows["transit_id"].append(17358531303493689 + 2 ** 17 * i)
            rows["g_n_obs"].append(9); rows["g_obs_time"].append(t); rows["g_flux"].append(1e4)
            rows["g_flux_error"].append(10.0); rows["g_mag"].append(12.0)
            for b in ("bp", "rp"):
                rows[f"{b}_obs_time"].append(t); rows[f"{b}_flux"].append(5e3)
                rows[f"{b}_flux_error"].append(20.0); rows[f"{b}_mag"].append(12.3)
            rows["transit_acq_flags"].append(0); rows["phot_ccd_proc_flags"].append([0] * 12)
            rows["xp_ccd_info_flags"].append([0, 0])
    return pa.table(rows)


def _rvs(ids, double):
    rows = {"source_id": [], "transit_id": [], "obs_time_rv": [], "obs_time_bary_corr": [], "els_probability": []}
    cols = (["radial_velocity_primary", "radial_velocity_primary_error", "rv_validity_flag_primary",
             "radial_velocity_secondary", "radial_velocity_secondary_error", "rv_validity_flag_secondary"]
            if double else ["radial_velocity", "radial_velocity_error", "rv_validity_flag"])
    rows.update({c: [] for c in cols})
    for s in ids:
        for i in range(8):
            rows["source_id"].append(s); rows["transit_id"].append(1000 + i)
            rows["obs_time_rv"].append(1800.0 + 20 * i); rows["obs_time_bary_corr"].append(int(2e11))
            rows["els_probability"].append([0.0, 0.0, 1.0])
            for c in cols:
                rows[c].append(True if "flag" in c else (2.0 if "error" in c else 40.0 * np.sin(i)))
    return pa.table(rows)


@pytest.fixture
def mirror(tmp_path):
    root = tmp_path / "dr4"
    (root / "metadata").mkdir(parents=True)
    (root / "metadata" / "healpix_distribution_dr4_test.csv").write_text(
        "".join(f"{c},{lo},{hi}\n" for c, (lo, hi) in HP8.items()))
    for cell, ids in (("000", [A]), ("001", [B, C]), ("002", [OTHER])):
        phot_ids = ids + [sid(5000, 11)] if cell == "001" else ids       # a source we do not ask for
        _write(root, "Photometry/EpochPhotometry", cell, _phot(phot_ids), row_group_size=6)
        _write(root, "Spectroscopy/RvsEpochParametersSingle", cell, _rvs(ids, False))
        _write(root, "All-source/AllSourceFlags", cell,
               pa.table({"source_id": ids, "has_epoch_photometry": [True] * len(ids), "has_epoch_rv": [True] * len(ids)}))
        _write(root, "GaiaSource", cell, pa.table({"source_id": ids, "parallax": [5.0] * len(ids)}))
    _write(root, "Spectroscopy/RvsEpochParametersDouble", "001", _rvs([C], True))     # only C is double-lined
    _write(root, "Non-single_stars/NssTwoBodyOrbit", "001",
           pa.table({"source_id": [C, C], "solution_type": ["SB2", "Orbital"], "period": [2.5, 900.0],
                     "correlations": [[0.1, 0.2], [0.1, 0.2, 0.3, 0.4]]}))
    _write(root, "Cross_match/Dr3Neighbourhood", "000",
           pa.table({"source_id": [A, sid(10, 2)], "dr3_source_id": [A3, A3], "angular_distance": [0.05, 1.5],
                     "magnitude_difference": [0.0, 3.0], "proper_motion_propagation": [True, True],
                     "probable_match": [True, False]}))
    _write(root, "Cross_match/Dr3Neighbourhood", "001",
           pa.table({"source_id": [C], "dr3_source_id": [C3], "angular_distance": [0.02],
                     "magnitude_difference": [0.01], "proper_motion_propagation": [True], "probable_match": [True]}))
    return root


def test_cells_from_source_ids():
    m = _mod()
    cells = [(c, lo, hi) for c, (lo, hi) in HP8.items()]
    got = m.cells_for([A, B, C, sid(20000, 1)], cells)                 # the last is outside every cell
    assert set(got) == {"000", "001"} and list(got["001"]) == sorted([B, C])


def test_extract_reads_only_our_rows(mirror, tmp_path):
    m = _mod()
    targets = tmp_path / "targets.csv"
    targets.write_text(f"dr3_source_id,dr4_source_id\n{A3},-1\n0,{B}\n{C3},{C}\n")
    out = tmp_path / "ex"
    assert m.main([str(targets), "--root", str(mirror), "--out", str(out), "--workers", "2"]) == 0
    man = json.loads((out / "manifest.json").read_text())
    assert man["n_dr4_ids"] == 3                                        # A found through the neighbourhood
    ph = pq.read_table(out / "epoch_photometry.parquet")
    assert set(ph.column("source_id").to_pylist()) == {A, B, C}         # OTHER never read
    assert man["epoch_photometry"]["files"] == 2                        # cells 000 and 001 only
    assert man["epoch_photometry"]["row_groups"] == 6                   # of 8: the unrequested source's 2 skipped
    assert set(pq.read_table(out / "rvs_epoch_double.parquet").column("source_id").to_pylist()) == {C}
    assert "missing" in man["nss_masses"]
    # rerun skips what exists
    assert m.main([str(targets), "--root", str(mirror), "--out", str(out)]) == 0


def test_import_makes_the_archive_route_files(mirror, tmp_path, monkeypatch):
    from astropy.table import Table
    from ebatlas import gaia_mirror
    from ebatlas.dr4_photometry import read_epoch_photometry  # noqa: F401
    from ebatlas.paths import catalog_paths
    m = _mod()
    targets = tmp_path / "targets.csv"
    targets.write_text(f"dr3_source_id,dr4_source_id\n{A3},-1\n0,{B}\n{C3},{C}\n")
    out = tmp_path / "ex"
    m.main([str(targets), "--root", str(mirror), "--out", str(out), "--workers", "2"])
    work = tmp_path / "repo"
    (work / "data" / "tess_mms").mkdir(parents=True)
    monkeypatch.chdir(work)
    Table({"dr3_source_id": [A3, C3], "dr4_source_id": [-1, C]}).write("data/tess_mms/mirror_targets.csv",
                                                                      format="ascii.csv")
    p = catalog_paths("tess_mms")
    rep = gaia_mirror.import_extract(out, p, log=lambda *_: None)
    # epoch photometry in the standard per-source cache
    for s in (A, B, C):
        t = Table.read(f"cache/dr4_epoch_photometry/{s}.ecsv")
        assert set(t["band"]) == {"G", "BP", "RP"} and len(t) == 36 and np.all(np.isfinite(t["btjd"]))
    # epoch RVs: single for all three, double only for C; the others marked as having none
    assert Path(f"cache/dr4_epoch_rvs/{A}_single.ecsv").exists()
    d = Table.read(f"cache/dr4_epoch_rvs/{C}_double.ecsv")
    assert d["ok2"].all() and abs(d["bary_corr_s"][0] - 200) < 1e-6
    assert set(int(x) for x in Path("cache/dr4_epoch_rvs/_empty_double.txt").read_text().split()) == {A, B}
    # orbit cache for step 11, ragged columns made writable
    o = Table.read("data/tess_mms/dr4_nss_two_body_orbit.ecsv")
    assert list(o["solution_type"]) == ["SB2", "Orbital"]
    # DR3 -> DR4 with the probable match preferred, memberships from the extracted tables
    x = Table.read(p.dr4_xmatch)
    best = {int(a): int(b) for a, b in zip(x["dr3_source_id"], x["dr4_source_id"])}
    assert best == {A3: A, C3: C}
    row = x[x["dr4_source_id"] == C][0]
    assert row["has_epoch_photometry"] and row["in_nss_two_body_orbit"] and row["in_gaia_source"]
    assert bool(x[x["dr4_source_id"] == A][0]["in_nss_two_body_orbit"]) is False
    assert np.all(np.ma.getmaskarray(x["in_nss_acceleration_astro"]))   # table not extracted: unknown, not False
    assert (Path(p.data_dir) / "mirror" / "epoch_photometry.parquet").exists()
    # a second import keeps what is cached; an existing cross-match is not replaced
    rep2 = gaia_mirror.import_extract(out, p, log=lambda *_: None)
    assert rep2["epoch_photometry"]["written"] == 0 and rep2["dr4_xmatch"]["file"].endswith("dr4_xmatch_mirror.ecsv")


def test_targets_file(tmp_path, monkeypatch):
    from astropy.table import Table
    from ebatlas.gaia_mirror import make_targets
    from ebatlas.paths import catalog_paths
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data" / "tebc").mkdir(parents=True)
    Table({"eb_id": ["a", "b", "c"], "dr3_source_id": [11, 12, -1]}).write("data/tebc/dr3_xmatch.ecsv")
    Table({"dr3_source_id": [11], "dr4_source_id": [99]}).write("data/tebc/dr4_xmatch.ecsv")
    t = make_targets(catalog_paths("tebc"))
    assert list(t["dr3_source_id"]) == [11, 12] and list(t["dr4_source_id"]) == [99, -1]


def test_sample_mirror_table_keeps_whole_sources(tmp_path):
    """sample_mirror_table.py: a few sources out of a big table, every row even across row groups."""
    import subprocess
    import sys
    d = tmp_path / "data" / "tess_mms" / "mirror"
    d.mkdir(parents=True)
    rows = [dict(source_id=sid, transit_id=k, flux=[float(x) for x in np.arange(8) + k])
            for sid in (11, 22, 33) for k in range(5)]
    pq.write_table(pa.Table.from_pylist(rows), d / "rvs_epoch_spectrum.parquet", row_group_size=4)
    run = [sys.executable, str(ROOT / "scripts" / "sample_mirror_table.py"), "--name", "tess_mms", "rvs_epoch_spectrum"]
    r = subprocess.run(run + ["--n", "2"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    s = pq.read_table(d / "rvs_epoch_spectrum_sample.parquet")
    assert sorted(set(s["source_id"].to_pylist())) == [11, 22] and s.num_rows == 10
    txt = (d / "rvs_epoch_spectrum_sample.txt").read_text()
    assert "list[8]" in txt and "schema:" in txt
    r = subprocess.run(run + ["--ids", "33"], cwd=tmp_path, capture_output=True, text=True)
    assert set(pq.read_table(d / "rvs_epoch_spectrum_sample.parquet")["source_id"].to_pylist()) == {33}
    r = subprocess.run(run[:-1] + ["epoch_astrometry"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode != 0 and "--heavy" in r.stderr
