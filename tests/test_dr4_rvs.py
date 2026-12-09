import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import MaskedColumn, Table

from ebatlas.dr4_rvs import btjd, fetch_epoch_rvs, standardize
from ebatlas.ephemeris import btjd_to_gaia_time
from ebatlas.orbits import fit_epochs, msini3, rv_shape

ROOT = Path(__file__).resolve().parents[1]
P, T0 = 2.7, 1500.0


def raw_rvs(rng, sid, n=30, e=0.0, w=0.0, k1=80.0, k2=None, gamma=-5.0, err=2.0, double=False,
            swap_frac=0.0, gaia_primary_is_star2=False, layout="gaia", period=P, t0=T0):
    """A raw DataLink-like table with the DR4 column names (Dec 9, 2026)."""
    t = np.sort(t0 - 2000 + rng.uniform(0, 2000, n))                 # true BTJD
    corr = rng.uniform(-450, 450, n)                                  # obs_time_bary_corr, s
    tg = btjd_to_gaia_time(t) - corr / 86400                          # obs_time_rv: needs the correction added
    g = rv_shape(t, period, t0, e, w)
    v1 = gamma + k1 * g + rng.normal(0, err, n)
    tab = Table()
    if layout == "gaia":
        tab["source_id"] = np.full(n, sid, np.int64)
    tab["transit_id"] = np.arange(n, dtype=np.int64) + 1000
    tab["obs_time_rv"] = tg
    tab["obs_time_bary_corr"] = (corr * 1e9).astype(np.int64)
    if not double:
        tab["radial_velocity"] = v1.astype(np.float32)
        tab["radial_velocity_error"] = np.full(n, err, np.float32)
        tab["rv_validity_flag"] = np.ones(n, bool)
        tab["outlier_status"] = np.zeros(n, np.int16)
        tab["rv_outlier_probability"] = MaskedColumn(np.zeros(n, np.float32), mask=np.r_[True, np.zeros(n - 1, bool)])
        return tab
    v2 = gamma - k2 * g + rng.normal(0, err, n)
    if gaia_primary_is_star2:
        v1, v2 = v2, v1
    sw = rng.random(n) < swap_frac
    v1, v2 = np.where(sw, v2, v1), np.where(sw, v1, v2)
    tab["radial_velocity_primary"] = v1; tab["radial_velocity_primary_error"] = np.full(n, err)
    tab["rv_validity_flag_primary"] = np.ones(n, bool)
    tab["radial_velocity_secondary"] = v2; tab["radial_velocity_secondary_error"] = np.full(n, err)
    tab["rv_validity_flag_secondary"] = np.ones(n, bool)
    tab["is_reordered"] = np.zeros(n, bool)
    tab["covariance_v1_v2"] = np.zeros(n)
    return tab


def test_standardize_single_both_layouts():
    rng = np.random.default_rng(0)
    s = standardize(raw_rvs(rng, 11), "single")
    assert set(s["source_id"]) == {11} and s["ok1"].all() and not s["ok2"].any() and np.isnan(s["rv2"]).all()
    s2 = standardize(raw_rvs(rng, 11, layout="standard"), "single", source_id=22)
    assert set(s2["source_id"]) == {22}
    assert np.all(np.abs(s["bary_corr_s"]) < 500)


def test_standardize_double_and_invalid():
    rng = np.random.default_rng(1)
    raw = raw_rvs(rng, 5, double=True, k2=100.0)
    raw["rv_validity_flag_secondary"][3] = False
    raw["radial_velocity_primary"][4] = np.nan
    s = standardize(raw, "double")
    assert not s["ok2"][list(raw["obs_time_rv"].argsort()).index(3)] and s["ok1"].sum() == len(s) - 1


def test_btjd_bary_correction():
    rng = np.random.default_rng(2)
    s = standardize(raw_rvs(rng, 1), "single")
    d = (btjd(s, True) - btjd(s, False)) * 86400
    assert np.allclose(d, s["bary_corr_s"], atol=1e-3)


def test_fetch_caches_and_marks_empty(tmp_path, monkeypatch):
    import ebatlas.datalink as dl
    rng = np.random.default_rng(3)
    both = Table(np.concatenate([np.asarray(raw_rvs(rng, 1, n=5)), np.asarray(raw_rvs(rng, 2, n=7))]))
    calls = []

    def fake_load(ids, rtype, release, **kw):
        calls.append((tuple(ids), rtype))
        return {"EPOCH_PARAMETERS_RVS_SINGLE_DATAMODEL_GAIA.xml": [both]}, "DATAMODEL_GAIA"
    monkeypatch.setattr(dl, "load", fake_load)
    got = fetch_epoch_rvs([1, 2, 3], "single", tmp_path, between=0)
    assert sorted(got) == [1, 2] and len(got[2]) == 7 and calls[0][1] == "EPOCH_PARAMETERS_RVS_SINGLE"
    assert (tmp_path / "_empty_single.txt").read_text().split() == ["3"]
    fetch_epoch_rvs([1, 2, 3], "single", tmp_path, between=0)
    assert len(calls) == 1                                            # nothing left to ask for


def _fit(tab, add=True, **kw):
    s = standardize(tab, "double" if "radial_velocity_primary" in tab.colnames else "single")
    extra = dict(rv2=s["rv2"], err2=s["rv2_err"], ok2=s["ok2"]) if s["kind"][0] == "double" else {}
    return fit_epochs(btjd(s, add), s["rv1"], s["rv1_err"], s["ok1"], P, T0, **extra, **kw)


def test_sb2_with_swaps_outliers_and_exchanged_labels():
    rng = np.random.default_rng(4)
    raw = raw_rvs(rng, 9, n=40, double=True, k1=70.0, k2=95.0, swap_frac=0.2, gaia_primary_is_star2=True)
    raw["radial_velocity_primary"][[5, 17]] += 60                     # two bad transits
    f = _fit(raw)
    assert f["double"] and f["components_exchanged"] and f["n_swapped"] >= 4 and f["n_clipped"] >= 2
    assert f["k1"] == pytest.approx(70, abs=4 * f["k1_err"] + 1) and f["k2"] == pytest.approx(95, abs=4 * f["k2_err"] + 1)
    m1, m2 = msini3(P, 70, 95)
    assert f["m1_sin3i"] == pytest.approx(m1, rel=0.08) and f["m2_sin3i"] == pytest.approx(m2, rel=0.08)
    assert f["ecc_model"] == "circular" and f["chi2_red"] < 2


def test_eccentric_chosen_only_when_needed():
    rng = np.random.default_rng(5)
    f = _fit(raw_rvs(rng, 1, n=40, e=0.3, w=1.0, k1=60.0))
    assert f["ecc_model"] == "eccentric" and f["e"] == pytest.approx(0.3, abs=0.05)
    g = _fit(raw_rvs(rng, 1, n=40, k1=60.0))
    assert g["ecc_model"] == "circular"


def test_single_lined_phase_reversed_flag():
    rng = np.random.default_rng(6)
    f = _fit(raw_rvs(rng, 1, k1=-40.0))
    assert f["phase_reversed"] and not f["double"]


def _load_script():
    spec = importlib.util.spec_from_file_location("rvfit12", ROOT / "scripts" / "12_rv_fit.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def test_bary_test_picks_the_right_convention():
    mod = _load_script()
    rng = np.random.default_rng(7)
    data, eph = {}, {}
    for i in range(8):
        data[(i, f"eb{i}")] = standardize(raw_rvs(rng, i, n=35, k1=120.0, err=1.0, double=True, k2=140.0), "double")
        eph[f"eb{i}"] = (P, T0)
    bt = mod.bary_test(data, eph)
    assert bt["n"] == 8 and bt["add"] < bt["none"] and bt["wins_add"] >= 6


def test_script_12_offline(tmp_path):
    rng = np.random.default_rng(8)
    from ebatlas.catalogs import load_catalog
    cat = load_catalog(ROOT / "tests" / "data" / "tebc_sample.csv", "tebc")
    rows, cache = [], tmp_path / "cache"; cache.mkdir()
    for j, r in enumerate(cat[:3]):
        per, t0 = float(r["period"]), float(r["t0_btjd"])
        sid = 100 + j
        dbl = j < 2
        raw = raw_rvs(rng, sid, n=30, double=dbl, k1=50.0, k2=60.0, period=per, t0=t0)
        standardize(raw, "double" if dbl else "single").write(cache / f"{sid}_{'double' if dbl else 'single'}.ecsv")
        rows.append(dict(eb_id=str(r["eb_id"]), dr4_source_id=sid, table="nss_two_body_orbit",
                         solution_type="SB2" if dbl else "SB1", gaia_period=per, tess_period=per, period_ratio=1.0,
                         period_alias=1.0, period_match=True, period_relation="match", eccentricity=0.0,
                         omega_deg=0.0, ecosw_gaia=0.0, ecosw_tess=0.0, gamma=-5.0, k1=50.0,
                         k2=60.0 if dbl else np.nan, significance=50.0, mass_ratio=np.nan,
                         inclination=np.nan, k2_from_q=False, m1=np.nan, m2=np.nan, triage_class="consistent",
                         host="confirmed", trusted=True, m1_sin3i=np.nan, m2_sin3i=np.nan, mass_function=np.nan))
    (tmp_path / "atl" / "orbits").mkdir(parents=True)
    Table(rows=rows).write(tmp_path / "atl" / "orbits" / "orbits.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "12_rv_fit.py"), str(tmp_path / "atl"), "--cached-only",
                        "--cache", str(cache), "--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"),
                        "--refit", "none"], capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-2000:]
    t = Table.read(tmp_path / "atl" / "rv" / "rv_fits.csv", format="ascii.csv")
    assert len(t) == 3 and np.sum(np.asarray(t["double"]).astype(str) == "True") == 2
    assert np.allclose(np.abs(t["k1"]), 50, atol=5)
    assert len(list((tmp_path / "atl" / "rv" / "pages").glob("*.png"))) == 2
    assert "Double-lined masses: 2" in (tmp_path / "atl" / "rv" / "rv_report.md").read_text()