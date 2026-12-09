"""TESS M&M catalog reader (Oddo et al. 2026), catalog IDs in stage 1, and per-catalog file names.

The fixture in tests/data/tess_mms/ is the published Tables 1-3 cut to eight systems that cover
each quirk: widths capped at 0.6000 d, a coarse epoch, the duplicated TIC 354051137, a pair of
neighbouring TICs with one shared signal, a repeated sector and a missing Gaia magnitude.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from ebatlas.catalogs import MMS_T0_ERR, MMS_T0_ERR_COARSE, load_catalog, row_to_ephemeris
from ebatlas.paths import CATALOG_NAMES, catalog_paths, fill_defaults

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "data" / "tess_mms"


def _cat():
    return load_catalog(FIX, "tess_mms")


def _row(cat, tic):
    return cat[cat["tic_id"] == tic][0]


def test_reads_all_systems_once():
    cat = _cat()
    assert len(cat) == 8 and len(set(cat["eb_id"])) == 8          # TIC 354051137 listed twice in Table 2
    assert cat["tic_id"].dtype == np.int64 and cat["dr3_source_id"].dtype == np.int64
    assert all(cat["has_ephemeris"]) and set(cat["source_catalog"]) == {"tess_mms"}
    r = _row(cat, 316050212)
    assert r["eb_id"] == "TIC316050212.01" and r["dr3_source_id"] == 446592078128154240
    assert r["ra"] == pytest.approx(51.388823) and r["tmag"] == pytest.approx(14.5735)
    assert r["t0_btjd"] == pytest.approx(1791.2741) and r["t0_err"] == MMS_T0_ERR


def test_widths_converted_from_days_to_phase():
    r = _row(_cat(), 316050212)                                    # PWidth 0.0484 d, SWidth 0.0471 d, P 0.954149 d
    assert r["primary_width"] == pytest.approx(0.0484 / 0.954149)
    assert r["secondary_width"] == pytest.approx(0.0471 / 0.954149)
    assert r["secondary_phase"] == pytest.approx(0.4983)
    e = row_to_ephemeris(r)
    assert e.primary_width == pytest.approx(0.0484 / 0.954149) and e.period_err > 0


def test_capped_widths_dropped_and_flagged():
    r = _row(_cat(), 334070778)                                    # both widths 0.6000 d
    assert not np.isfinite(r["primary_width"]) and not np.isfinite(r["secondary_width"])
    assert set(r["mms_flags"].split(";")) == {"primary_width_cap", "secondary_width_cap"}


def test_coarse_epoch_gets_a_larger_error():
    r = _row(_cat(), 270275404)                                    # epoch 1329.0000
    assert r["t0_err"] == MMS_T0_ERR_COARSE and "t0_coarse" in r["mms_flags"]


def test_duplicate_physical_rows_flagged():
    r = _row(_cat(), 354051137)
    assert r["m1"] == pytest.approx(0.5586) and r["mms_flags"] == "physical_rows_differ"


def test_shared_signal_flags_both_neighbours():
    cat = _cat()
    assert _row(cat, 44736355)["mms_flags"] == "shared_signal:TIC44736354"
    assert _row(cat, 44736354)["mms_flags"] == "shared_signal:TIC44736355"


def test_sectors_unique_and_missing_values_nan():
    cat = _cat()
    assert _row(cat, 75089780)["sectors"] == "13;39;66"            # Table 1 says "13, 39, 66, 66"
    assert _row(cat, 316050212)["other_catalogs"] == "Simbad;VSX;Gaia"
    r = _row(cat, 101845148)
    assert not np.isfinite(r["gmag"]) and not np.isfinite(r["ruwe"]) and r["dr3_source_id"] > 0


def test_tables_found_by_title_not_name(tmp_path):
    for i, f in enumerate(sorted(FIX.iterdir())):
        shutil.copy(f, tmp_path / f"anything_{i}.dat")
    (tmp_path / "notes.txt").write_text("not a table\n")
    assert len(load_catalog(tmp_path / "anything_0.dat", "tess_mms")) == 8   # any file in the folder works


def test_table3_optional_tables1_2_required(tmp_path):
    for n in (1, 2):
        shutil.copy(FIX / f"mms_table{n}.txt", tmp_path)
    cat = load_catalog(tmp_path, "tess_mms")
    assert len(cat) == 8 and not np.isfinite(cat["teff"]).any()
    (tmp_path / "mms_table2.txt").unlink()
    with pytest.raises(FileNotFoundError, match="Eclipse and orbital properties"):
        load_catalog(tmp_path, "tess_mms")


def test_stage1_uses_catalog_ids_without_tic_queries(monkeypatch):
    from ebatlas import crossmatch
    asked = []
    monkeypatch.setattr(crossmatch, "tic_to_gaia_dr2", lambda tics, **k: asked.append(tics) or Table())
    monkeypatch.setattr(crossmatch, "positional_dr3_match", lambda *a, **k: (_ for _ in ()).throw(AssertionError))
    monkeypatch.setattr(crossmatch, "dr3_context", lambda ids, **k: Table(
        {"source_id": np.asarray(ids, np.int64), "ruwe": np.ones(len(ids)), "has_epoch_photometry": np.zeros(len(ids), bool)}))
    cat = _cat()
    xm = crossmatch.prepare_dr3_crossmatch(cat)
    assert not asked                                               # every TIC had its own DR3 ID
    assert set(xm["match_method"]) == {"catalog"}
    assert list(xm["dr3_source_id"]) == list(cat["dr3_source_id"])
    assert np.all(np.asarray(xm["dr3_ruwe"]) == 1.0) and not np.any(xm["passes_hu26_cuts"])


def test_catalog_paths_one_layout_for_every_catalog():
    p = catalog_paths("tebc")
    assert (p.catalog, p.dr3_xmatch, p.dr4_xmatch, p.refit, p.refit_graded) == (
        "data/tebc/catalog.csv", "data/tebc/dr3_xmatch.ecsv", "data/tebc/dr4_xmatch.ecsv", "data/tebc/refit.csv",
        "data/tebc/refit_graded.csv")
    assert (p.diagnostics, p.verify_dr3_dir, p.dr4_prelim_dir, p.atlas_dir, p.dr4_targets) == (
        "runs/tebc/refit_diagnostics/refit_diagnostics.csv", "runs/tebc/verify_dr3", "runs/tebc/dr4_prelim",
        "atlas/tebc", "data/tebc/dr4_targets.csv")
    m = catalog_paths("tess_mms")
    assert (m.catalog, m.refit_timings, m.diagnostics_dir, m.atlas_dir, m.orbit_cache_dir, m.vetting_dir) == (
        "data/tess_mms/catalog", "data/tess_mms/refit_timings.csv", "runs/tess_mms/refit_diagnostics",
        "atlas/tess_mms", "data/tess_mms", "vetting/tess_mms")
    assert p.has_morphology and not m.has_morphology
    # every field but name/title/morphology/catalog input is the TEBC one with the name swapped
    from dataclasses import fields
    for f in fields(p):
        if f.name not in ("name", "title", "has_morphology", "catalog"):
            assert getattr(m, f.name) == getattr(p, f.name).replace("tebc", "tess_mms"), f.name
    with pytest.raises(ValueError):
        catalog_paths("nope")


def test_fill_defaults_keeps_explicit_paths():
    a = argparse.Namespace(name="tess_mms", refit=None, xmatch="mine.ecsv")
    fill_defaults(a, refit="refit_graded", xmatch="dr3_xmatch")
    assert a.refit == "data/tess_mms/refit_graded.csv" and a.xmatch == "mine.ecsv"


def test_every_named_catalog_has_a_reader():
    from ebatlas.catalogs import READERS
    assert set(CATALOG_NAMES) <= set(READERS)


def test_ebatlas_build_finds_the_named_catalog(tmp_path, monkeypatch, capsys):
    from ebatlas.atlas import main
    (tmp_path / "data" / "tess_mms").mkdir(parents=True)
    shutil.copytree(FIX, tmp_path / "data" / "tess_mms" / "catalog")
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit):                                # catalog loads; the stage-1 file is missing
        main(["--name", "tess_mms", "--release", "dr4"])
    assert "data/tess_mms/dr3_xmatch.ecsv" in capsys.readouterr().err


def test_orbit_cache_is_per_catalog(tmp_path, monkeypatch):
    # TEBC's data/tebc/dr4_<table>.ecsv must not answer for the M&Ms: 11 asks the archive for their sources
    import importlib.util
    spec = importlib.util.spec_from_file_location("orbits11", ROOT / "scripts" / "11_orbits.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    (tmp_path / "data" / "tebc").mkdir(parents=True)
    shutil.copytree(FIX, tmp_path / "data" / "tess_mms" / "catalog")
    (tmp_path / "atl" / "triage").mkdir(parents=True)
    Table({"eb_id": ["TIC316050212.01"], "gaia_dr4_id": [446592078128154240], "class": ["consistent"]}).write(
        tmp_path / "atl" / "triage" / "triage.csv", format="ascii.csv")
    for tbl in mod.TABLES:
        Table({"source_id": [1]}).write(tmp_path / "data" / "tebc" / f"dr4_{tbl}.ecsv")
    asked = []
    monkeypatch.setattr(mod, "fetch_orbit_solutions", lambda ids, tbl, schema: asked.append((tbl, ids)) or (None, "offline"))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, "argv", ["11_orbits.py", "atl", "--name", "tess_mms"])
    mod.main()
    assert [t for t, _ in asked] == list(mod.TABLES) and asked[0][1] == [446592078128154240]

SCRIPTS = ["scripts/01_prepare_dr3_xmatch.py", "scripts/03_verify_dr3.py", "scripts/04_refit.py",
           "scripts/05_merge_refit.py", "scripts/06_dr4_subset.py", "scripts/07_grade_refit.py",
           "scripts/08_refit_diagnostics.py", "scripts/09_atlas_triage.py", "scripts/prefetch_dr4.py",
           "scripts/dr4_census.py", "scripts/check_tess_cache.py", "scripts/audit_tess_coverage.py",
           "scripts/11_orbits.py", "scripts/12_rv_fit.py", "scripts/export_dr4_targets.py",
           "scripts/10_vetting.py", "scripts/export_examples.py", "scripts/check_data.py"]


@pytest.mark.parametrize("script", SCRIPTS)
def test_scripts_take_a_catalog_name(script):
    r = subprocess.run([sys.executable, script, "--help"], cwd=ROOT, capture_output=True, text=True, timeout=120)
    if r.returncode and "ModuleNotFoundError" in r.stderr:
        pytest.skip(f"optional dependency missing: {r.stderr.strip().splitlines()[-1]}")
    assert r.returncode == 0, r.stderr
    assert "--name" in r.stdout and "tess_mms" in r.stdout
