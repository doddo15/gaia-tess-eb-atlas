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


# ---- after the first real run (Dec 9, 2026): blended points near conjunction pulled free-e fits to
# e ~ 0.9 with absurd masses --------------------------------------------------------------------
def _blended_sb2(rng, n=45, k1=110.0, k2=125.0, gamma=10.0, err=2.0):
    raw = raw_rvs(rng, 3, n=n, double=True, k1=k1, k2=k2, gamma=gamma, err=err)
    # three transits near conjunction where Gaia's two-component fit failed: both velocities far off
    s = standardize(raw, "double")
    ph = np.mod((btjd(s, True) - T0) / P + 0.5, 1) - 0.5
    near = np.argsort(np.abs(np.abs(ph) - 0.0))[:2].tolist() + np.argsort(np.abs(np.abs(ph) - 0.5))[:1].tolist()
    order = np.argsort(np.asarray(raw["obs_time_rv"]))
    for i in near:
        j = order[i]
        raw["radial_velocity_primary"][j] = gamma - 250
        raw["radial_velocity_secondary"][j] = gamma - 240
    return raw


def test_blended_conjunction_points_do_not_make_an_eccentric_orbit():
    rng = np.random.default_rng(11)
    raw = _blended_sb2(rng)
    s = standardize(raw, "double")
    t = btjd(s, True)
    f = fit_epochs(t, s["rv1"], s["rv1_err"], s["ok1"], P, T0, rv2=s["rv2"], err2=s["rv2_err"], ok2=s["ok2"],
                   min_sep=50.0, e_max=0.6, ecosw_prior=(0.0, 0.02), esinw_prior=(0.0, 0.1))
    assert f["ecc_model"] == "circular" and f["n_blended"] + f["n_clipped"] >= 4
    assert f["k1"] == pytest.approx(110, abs=3) and f["k2"] == pytest.approx(125, abs=3)
    m1, m2 = msini3(P, 110, 125)
    assert f["m1_sin3i"] == pytest.approx(m1, rel=0.05)


def test_in_eclipse_mask_and_priors():
    from ebatlas.orbits import eclipse_priors, in_eclipse
    t = T0 + P * np.array([0.0, 0.01, 0.1, 0.5, 0.52, 0.7, 3.0])
    m = in_eclipse(t, P, T0, primary_width=0.04, secondary_phase=0.5, secondary_width=0.06)
    assert list(m) == [True, True, False, True, True, False, True]
    assert not in_eclipse(t, P, T0, np.nan, np.nan, np.nan).any()
    ec, es, emax = eclipse_priors(0.5 + 2 / np.pi * 0.1, 0.05, 0.07)
    assert ec[0] == pytest.approx(0.1) and es[0] == pytest.approx(0.02 / 0.12) and emax == pytest.approx(1 - np.pi * 0.05)
    assert eclipse_priors(np.nan, np.nan, np.nan) == (None, None, 0.9)


def test_real_eccentricity_survives_the_tess_prior():
    rng = np.random.default_rng(12)
    e, w = 0.3, 0.6
    raw = raw_rvs(rng, 4, n=45, e=e, w=w, k1=60.0, k2=70.0, double=True)
    s = standardize(raw, "double")
    f = fit_epochs(btjd(s, True), s["rv1"], s["rv1_err"], s["ok1"], P, T0, rv2=s["rv2"], err2=s["rv2_err"], ok2=s["ok2"],
                   min_sep=30.0, e_max=0.8, ecosw_prior=(e * np.cos(w), 0.02), esinw_prior=(e * np.sin(w), 0.1))
    assert f["ecc_model"] == "eccentric" and f["e"] == pytest.approx(e, abs=0.03) and not f["e_at_limit"]


def test_eclipse_points_left_out_by_fit_source():
    mod = _load_script()
    rng = np.random.default_rng(13)
    raw = raw_rvs(rng, 5, n=60, double=True, k1=80.0, k2=90.0)
    s = standardize(raw, "double")
    geom = dict(primary_width=0.08, secondary_phase=0.5, secondary_width=0.08)
    f = mod.fit_source(s, P, T0, True, False, geom=geom)
    ph = np.mod((btjd(s, True) - T0) / P + 0.5, 1) - 0.5
    expected = int(np.sum((np.abs(ph) < 0.04) | (np.abs(np.abs(ph) - 0.5) < 0.04)))
    assert f["n_excluded"] == expected > 0
    g = mod.fit_source(s, P, T0, True, False, geom=geom, mask_eclipses=False)
    assert g["n_excluded"] == 0


def test_phase_shift_diagnostic():
    rng = np.random.default_rng(14)
    raw = raw_rvs(rng, 6, n=50, double=True, k1=100.0, k2=110.0, t0=T0 + 0.06 * P)   # RVs 0.06 orbit late
    s = standardize(raw, "double")
    f = fit_epochs(btjd(s, True), s["rv1"], s["rv1_err"], s["ok1"], P, T0, rv2=s["rv2"], err2=s["rv2_err"],
                   ok2=s["ok2"], min_sep=50.0, e_max=0.6, ecosw_prior=(0.0, 0.02), esinw_prior=(0.0, 0.1))
    assert f["phase_shift"] == pytest.approx(0.06, abs=0.004) and f["phase_shift_dchi2"] > 100
    g = _fit(raw_rvs(rng, 7, n=50, double=True, k1=100.0, k2=110.0))
    assert abs(g["phase_shift"]) < 0.01

def test_script_12_all_epoch_rv(tmp_path):
    """--all-epoch-rv: EBs with epoch RVs but no Gaia orbit are fitted too (the M&Ms: RVs for almost all, orbits for few)."""
    import shutil
    from ebatlas.catalogs import load_catalog
    rng = np.random.default_rng(21)
    d = tmp_path / "data" / "tess_mms"
    shutil.copytree(ROOT / "tests" / "data" / "tess_mms", d / "catalog")
    cat = load_catalog(d / "catalog", "tess_mms")
    by = {int(r["tic_id"]): r for r in cat}
    pick = [316050212, 270275404, 101845148, 75089780]          # Gaia SB1 / epoch RVs double / single / flag off
    d3 = np.asarray(cat["dr3_source_id"], np.int64)
    Table({"dr3_source_id": d3, "dr4_source_id": d3 + 1,
           "flag_has_epoch_rv": [int(t) in pick[:3] for t in cat["tic_id"]]}).write(d / "dr4_xmatch.ecsv")
    cache = tmp_path / "cache"; cache.mkdir()
    for tic, kind in zip(pick, ("single", "double", "single", "single")):
        r = by[tic]
        sid = int(r["dr3_source_id"]) + 1
        raw = raw_rvs(rng, sid, n=30, double=kind == "double", k1=80.0, k2=90.0, period=float(r["period"]),
                      t0=float(r["t0_btjd"]))
        standardize(raw, kind).write(cache / f"{sid}_{kind}.ecsv")
    r = by[316050212]
    (tmp_path / "atlas" / "tess_mms" / "orbits").mkdir(parents=True)
    Table(rows=[dict(eb_id=str(r["eb_id"]), dr4_source_id=int(r["dr3_source_id"]) + 1, table="nss_two_body_orbit",
                     solution_type="SB1", gaia_period=float(r["period"]), tess_period=float(r["period"]), period_ratio=1.0,
                     period_alias=1.0, period_match=True, period_relation="match", eccentricity=0.0, omega_deg=0.0,
                     ecosw_gaia=0.0, ecosw_tess=0.0, gamma=-5.0, k1=80.0, k2=np.nan, significance=50.0,
                     mass_ratio=np.nan, inclination=np.nan, k2_from_q=False, m1=np.nan, m2=np.nan,
                     triage_class="not_triaged", host="unknown", trusted=False, m1_sin3i=np.nan, m2_sin3i=np.nan,
                     mass_function=np.nan)]).write(tmp_path / "atlas" / "tess_mms" / "orbits" / "orbits.csv",
                                                    format="ascii.csv")
    res = subprocess.run([sys.executable, str(ROOT / "scripts" / "12_rv_fit.py"), "--name", "tess_mms", "--cached-only",
                          "--cache", str(cache), "--refit", "none", "--all-epoch-rv"],
                         capture_output=True, text=True, cwd=tmp_path)
    assert res.returncode == 0, res.stderr[-2000:]
    t = Table.read(tmp_path / "atlas" / "tess_mms" / "rv" / "rv_fits.csv", format="ascii.csv")
    got = {str(e): str(g) for e, g in zip(t["eb_id"], t["gaia_type"])}
    assert got == {"TIC316050212.01": "SB1", "TIC270275404.01": "none", "TIC101845148.01": "none"}
    dbl = t[np.asarray(t["eb_id"]).astype(str) == "TIC270275404.01"][0]
    assert str(dbl["double"]) == "True" and abs(dbl["k2"]) == pytest.approx(90, abs=6)
