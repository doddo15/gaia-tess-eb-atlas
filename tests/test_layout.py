"""Per-catalog layout: python -m ebatlas.paths, and scripts/migrate_layout.py on an old-style tree."""
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _mig():
    spec = importlib.util.spec_from_file_location("mig", ROOT / "scripts" / "migrate_layout.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _touch(root, *paths):
    for p in paths:
        f = root / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(p)


OLD = ["data/TEBC.csv", "data/tebc_dr3_xmatch.ecsv", "data/tebc_dr4_xmatch.ecsv", "data/tebc_dr4_xmatch.ecsv.bak",
       "data/tebc_refit.csv", "data/tebc_refit_timings.csv", "data/tebc_refit_part001of050.csv",
       "data/tebc_refit_graded.csv", "data/tebc_dr3_properties.ecsv", "data/dr4_nss_two_body_orbit.ecsv",
       "data/dr4_rvs_two_body_orbit.ecsv", "data/dr3_noise_curve.ecsv", "dr4_targets.csv",
       "atlas_dr4/summary.csv", "atlas_dr4/TIC1.01.png", "atlas_dr4/triage/triage.csv", "atlas_dr4/rv/pages/TIC1.01.png",
       "verify_dr3/verification.csv", "verify_dr3_refit/verification.csv",
       "runs/refit_diagnostics/refit_diagnostics.csv", "runs/refit_oc/TIC1.png", "runs/vetting/queue.csv",
       "runs/atlas_dr4_demo/summary.csv", "vetting/labels_dom.csv", "vetting/vetting_report.md",
       "data/tess_mms/mms_table1.txt", "data/tess_mms/mms_table2.txt", "data/tess_mms_refit.csv",
       "data/tess_mms_dr4_nss_two_body_orbit.ecsv", "atlas_tess_mms_dr4/summary.csv",
       "runs/tess_mms_refit_diagnostics/refit_diagnostics.csv", "dr4_targets_tess_mms.csv",
       "cache/tess/TIC1.npz"]
NEW = ["data/tebc/catalog.csv", "data/tebc/dr3_xmatch.ecsv", "data/tebc/dr4_xmatch.ecsv",
       "data/tebc/dr4_xmatch.ecsv.bak", "data/tebc/refit.csv", "data/tebc/refit_timings.csv",
       "data/tebc/refit_part001of050.csv", "data/tebc/refit_graded.csv", "data/tebc/dr3_properties.ecsv",
       "data/tebc/dr4_nss_two_body_orbit.ecsv", "data/tebc/dr4_rvs_two_body_orbit.ecsv", "data/dr3_noise_curve.ecsv",
       "data/tebc/dr4_targets.csv", "atlas/tebc/summary.csv", "atlas/tebc/TIC1.01.png", "atlas/tebc/triage/triage.csv",
       "atlas/tebc/rv/pages/TIC1.01.png", "runs/tebc/verify_dr3/verification.csv",
       "runs/tebc/verify_dr3_refit/verification.csv", "runs/tebc/refit_diagnostics/refit_diagnostics.csv",
       "runs/tebc/refit_oc/TIC1.png", "runs/tebc/vetting/queue.csv", "vetting/tebc/labels_dom.csv",
       "vetting/tebc/vetting_report.md", "data/tess_mms/catalog/mms_table1.txt", "data/tess_mms/catalog/mms_table2.txt",
       "data/tess_mms/refit.csv", "data/tess_mms/dr4_nss_two_body_orbit.ecsv", "atlas/tess_mms/summary.csv",
       "runs/tess_mms/refit_diagnostics/refit_diagnostics.csv", "data/tess_mms/dr4_targets.csv", "cache/tess/TIC1.npz"]


def test_dry_run_changes_nothing(tmp_path, capsys):
    _touch(tmp_path, *OLD)
    assert _mig().main(["--root", str(tmp_path)]) == 0
    assert all((tmp_path / p).exists() for p in OLD)
    out = capsys.readouterr().out
    assert "would move" in out and "runs/atlas_dr4_demo" in out          # unknown old run: listed, not moved


def test_apply_moves_everything_and_keeps_contents(tmp_path):
    _touch(tmp_path, *OLD)
    mig = _mig()
    assert mig.main(["--apply", "--root", str(tmp_path)]) == 0
    for new in NEW:
        assert (tmp_path / new).is_file(), new
    assert (tmp_path / "data/tebc/catalog.csv").read_text() == "data/TEBC.csv"         # moved, not rewritten
    assert (tmp_path / "data/tess_mms/catalog/mms_table1.txt").read_text() == "data/tess_mms/mms_table1.txt"
    for gone in ("data/TEBC.csv", "atlas_dr4", "verify_dr3", "atlas_tess_mms_dr4", "dr4_targets.csv"):
        assert not (tmp_path / gone).exists(), gone
    assert (tmp_path / "runs/atlas_dr4_demo/summary.csv").exists()                     # left alone
    assert (tmp_path / "migrate_layout.log").exists()
    assert mig.plan(tmp_path) == []                                                     # nothing left to do


def test_never_overwrites(tmp_path):
    _touch(tmp_path, "data/TEBC.csv", "atlas_dr4/summary.csv", "atlas_dr4/TIC1.png")
    (tmp_path / "data/tebc").mkdir(parents=True)
    (tmp_path / "data/tebc/catalog.csv").write_text("newer")
    (tmp_path / "atlas/tebc").mkdir(parents=True)
    (tmp_path / "atlas/tebc/summary.csv").write_text("newer")
    assert _mig().main(["--apply", "--root", str(tmp_path)]) == 1                      # skips reported
    assert (tmp_path / "data/tebc/catalog.csv").read_text() == "newer"
    assert (tmp_path / "data/TEBC.csv").exists()
    assert (tmp_path / "atlas/tebc/summary.csv").read_text() == "newer"
    assert (tmp_path / "atlas/tebc/TIC1.png").exists()                                  # merged into the folder
    assert "SKIPPED" in (tmp_path / "migrate_layout.log").read_text()


def test_paths_cli():
    r = subprocess.run([sys.executable, "-m", "ebatlas.paths", "tess_mms", "atlas_dir"], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.strip() == "atlas/tess_mms"
    r = subprocess.run([sys.executable, "-m", "ebatlas.paths", "tebc", "tess_cache"], capture_output=True, text=True)
    assert r.stdout.strip() == "cache/tess"
    r = subprocess.run([sys.executable, "-m", "ebatlas.paths", "nope"], capture_output=True, text=True)
    assert r.returncode != 0
