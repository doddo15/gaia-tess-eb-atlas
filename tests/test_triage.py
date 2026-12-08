import numpy as np
from astropy.table import Table

from ebatlas import Ephemeris
from ebatlas.dr4_photometry import read_epoch_photometry
from ebatlas.synthetic import eb_model, make_dr4_epoch_photometry
from ebatlas.templates import tess_template
from ebatlas.triage import classify, compare_gaia_tess, flags_for
from ebatlas.vetting import make_queue, read_labels, vetting_page, vetting_summary

EPH = Ephemeris(2.7, 1500.0, 1e-7, 1e-5, primary_width=0.06, secondary_width=0.06)


def _template(depths=(0.3, 0.1)):
    rng = np.random.default_rng(0)
    t = np.arange(1500, 1527, 10 / 1440)
    f = eb_model(EPH, t, *depths)                      # same ellipsoidal term as the Gaia synthetics * (1 + rng.normal(0, 0.002, t.size))
    return tess_template(EPH, t, f)


def _gaia(depths, shift=0.0, n_scans=60, seed=1):
    e = Ephemeris(2.7, 1500.0 + shift * 2.7, primary_width=0.06, secondary_width=0.06)
    raw = make_dr4_epoch_photometry(e, 77, seed=seed, n_scans=n_scans, depths={"g": depths, "bp": depths, "rp": depths})
    return read_epoch_photometry(raw)[77]


def test_depth_ratio_separates_agreeing_flat_and_diluted():
    tm = _template()
    same = compare_gaia_tess(EPH, _gaia((0.3, 0.1)), tm)
    flat = compare_gaia_tess(EPH, _gaia((0.0, 0.0)), tm)
    deep = compare_gaia_tess(EPH, _gaia((0.3, 0.1)), _template((0.12, 0.04)))
    assert abs(same["depth_ratio"] - 1) < 0.1 and same["expected_snr"] > 20
    assert flat["depth_ratio"] < 0.2 and flat["expected_snr"] > 20
    assert deep["depth_ratio"] > 2
    assert same["gaia_jitter_ratio"] < 1.5                   # ellipsoidal variation is in the template, not noise


def test_phase_offset_found_by_full_scan():
    r = compare_gaia_tess(EPH, _gaia((0.3, 0.1), shift=0.12), _template())
    assert r["shift_constrained"] and abs(abs(r["shift"]) - 0.12) < 0.01


def _rec(**kw):
    r = dict(n_points=120, has_tess=True, tess_primary_detected=True, primary_width=0.06, sigma_phase_gaia=1e-4,
             refit_grade="A", shift=0.0, shift_err=1e-3, shift_constrained=True, shift_depth_scale=1.0,
             shift_n_in_eclipse=10, expected_snr=50.0, n_in_eclipse=10, depth_ratio=1.0, depth_ratio_err=0.02)
    r.update(kw)
    return r


def test_classify_rules():
    assert classify(_rec()) == "consistent"
    assert classify(_rec(n_points=5)) == "no_gaia"
    assert classify(_rec(has_tess=False)) == "no_tess"
    assert classify(_rec(tess_primary_detected=False)) == "tess_fold_bad"
    assert classify(_rec(refit_grade="C")) == "ephemeris_unreliable"
    assert classify(_rec(sigma_phase_gaia=0.06)) == "ephemeris_unreliable"
    assert classify(_rec(depth_ratio=0.02)) == "off_target"
    assert classify(_rec(depth_ratio=2.4)) == "deeper_in_gaia"
    assert classify(_rec(depth_ratio=0.5)) == "shallower_in_gaia"
    assert classify(_rec(n_in_eclipse=2)) == "not_covered"
    assert classify(_rec(expected_snr=3, depth_ratio_err=0.3)) == "not_covered"
    off = dict(shift=0.12, depth_ratio=-0.05)
    assert classify(_rec(**off)) == "phase_offset"
    assert classify(_rec(**off, shift_depth_scale=3.5)) == "off_target"        # template primary on Gaia's secondary
    assert classify(_rec(shift=0.12)) == "consistent"                           # zero shift already fits
    assert "not_in_gaia_eb" in flags_for({**_rec(), "class": "consistent", "in_vari_eclipsing_binary": "False"})
    assert "gaia_noisy" not in flags_for({**_rec(), "class": "phase_offset", "gaia_jitter_ratio": 9})


def test_vetting_queue_page_and_summary(tmp_path):
    cls = ["consistent"] * 50 + ["off_target"] * 5 + ["deeper_in_gaia"] * 5
    tri = Table({"eb_id": [f"TIC{i}.01" for i in range(60)], "class": cls})
    q = make_queue(tri, n_controls=10, seed=1)
    assert len(q) == 20 and q["is_control"].sum() == 10
    assert set(q["auto_class"][~q["is_control"]]) == {"off_target", "deeper_in_gaia"}
    assert list(q["eb_id"]) != sorted(q["eb_id"])                                # shuffled
    page = vetting_page(q, tmp_path / "atlas", tmp_path / "v" / "vetting.html", vetter="me").read_text()
    import json, re
    items = json.loads(re.search(r"const ITEMS=(\[.*?\]), LABELS=", page).group(1))
    assert len(items) == 20 and all(set(i) == {"eb", "img"} for i in items)      # the auto class is not on the page
    assert items[0]["img"].startswith("../atlas/")
    (tmp_path / "labels_me.csv").write_text(
        'eb_id,label,confidence,vetter,date,notes\n'
        'TIC50.01,good,2,me,2026-12-08,"first, then changed"\n'
        'TIC50.01,off_target,3,me,2026-12-09,\n'
        'TIC0.01,good,3,me,2026-12-08,\n')
    lab = read_labels([tmp_path / "labels_me.csv"])
    assert len(lab) == 2 and dict(zip(lab["eb_id"], lab["label"]))["TIC50.01"] == "off_target"
    text = vetting_summary(tri, lab)
    assert "| off_target | 0 | 1 | 100% |" in text and "| consistent | 1 | 0 | 100% |" in text


def test_add_dr4_memberships_only_queries_missing(monkeypatch):
    import ebatlas.crossmatch as xm
    asked = []

    def fake(ids, table, schema="gaiadr4"):
        asked.append(table)
        return {11} if table != "nss_multiple_orbits" else None             # one table "missing"
    monkeypatch.setattr(xm, "dr4_membership", fake)
    t = Table({"dr4_source_id": [11, 12], "in_vari_eclipsing_binary": [True, False]})
    out, done = xm.add_dr4_memberships(t, ("vari_eclipsing_binary", "rvs_two_body_orbit", "nss_multiple_orbits"))
    assert asked == ["rvs_two_body_orbit", "nss_multiple_orbits"] and done == asked
    assert list(out["in_rvs_two_body_orbit"]) == [True, False]
    assert np.ma.getmaskarray(out["in_nss_multiple_orbits"]).all()


def test_phase_offset_scan_with_no_positive_fit_does_not_crash():
    from ebatlas.verify import phase_offset_scan
    tab = _gaia((0.3, 0.1), shift=0.3)
    out = phase_offset_scan(EPH, tab, _template(), span=0.02, n=41)          # window misses the real eclipse
    assert out["constrained"] is False or out["constrained"] == False


def test_scripts_that_start_processes_have_a_main_guard():
    # macOS/Windows workers re-import the launching script (spawn); without the guard it reruns itself
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    for name in ("04_refit_tebc.py", "09_atlas_triage.py"):
        src = (root / "scripts" / name).read_text()
        assert 'if __name__ == "__main__":' in src, name


def test_run_triage_in_spawned_workers(tmp_path):
    from ebatlas.tess import TessLC, save_compact
    from ebatlas.triage import run_triage
    rng = np.random.default_rng(3)
    t = np.arange(1500, 1527, 10 / 1440)
    f = eb_model(EPH, t, 0.3, 0.1) * (1 + rng.normal(0, 0.002, t.size))
    save_compact(TessLC(t, f, np.full(t.size, 0.002), np.ones(t.size, int), np.full(t.size, 600.0),
                        np.full(t.size, "QLP", dtype=object)), tmp_path / "TIC77.npz")
    _gaia((0.3, 0.1)).write(tmp_path / "77.ecsv")
    task = dict(eb_id="TIC77.01", tic_id=77, ephem=EPH, sid=77, epoch_file=str(tmp_path / "77.ecsv"),
                tess_cache=str(tmp_path), noise_curve=None, n_boot=2)
    recs = run_triage([task, dict(task, eb_id="TIC77.02")], workers=2, progress=False)
    assert [r["error"] for r in recs] == ["", ""] and all(abs(r["depth_ratio"] - 1) < 0.1 for r in recs)


def test_measurements_checkpoint_roundtrip(tmp_path):
    from ebatlas.triage import MEASURE_DEFAULTS, load_measurements, normalize, save_measurements
    recs = [normalize({"eb_id": "TIC1.01", "n_points": 120, "depth_ratio": 0.98, "shift_constrained": True}),
            normalize({"eb_id": "TIC2.01", "error": "ValueError: x"})]
    p = tmp_path / "m.ecsv"
    save_measurements(recs, p)
    back = load_measurements(p)
    assert set(back) == {"TIC1.01", "TIC2.01"} and set(back["TIC1.01"]) == set(MEASURE_DEFAULTS)
    assert back["TIC1.01"]["depth_ratio"] == 0.98 and back["TIC1.01"]["shift_constrained"] is True
    assert back["TIC2.01"]["error"] == "ValueError: x" and back["TIC2.01"]["n_points"] == 0
    assert load_measurements(tmp_path / "missing.ecsv") == {}


def test_system_properties_takes_teff_from_the_catalog():
    from pathlib import Path
    from ebatlas.catalogs import load_catalog
    from ebatlas.triage import system_properties
    cat = load_catalog(Path(__file__).parent / "data" / "tebc_sample.csv", "tebc")   # real TEBC format
    sp = system_properties(cat)
    assert np.allclose(np.asarray(sp["teff_tic"]), np.asarray(cat["teff"]), equal_nan=True)
    assert np.isfinite(np.asarray(sp["abs_glat"])).all()