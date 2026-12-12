import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from ebatlas.triples import (AU_KM, C_AU_S, aligned_fraction, alignment_stats, classify, dynamical_etv_amplitude, fit_ltte,
                             ks_uniform, ltte_shape, max_ltte_amplitude, min_mutual_inclination, near_alias,
                             one_orbit_per_eb, predicted_ltte_amplitude, predicted_ltte_amplitudes, rv_star,
                             stability_margin, tertiary_mass, ti_noise_null)

ROOT = Path(__file__).resolve().parents[1]


def test_ltte_shape_circular_and_eccentric():
    t = np.linspace(0, 1000, 50)
    assert np.allclose(ltte_shape(t, 400.0, 100.0, 0.0, 0.3), np.sin(2 * np.pi * (t - 100) / 400 + 0.3))
    g = ltte_shape(t, 400.0, 100.0, 0.5, 1.0)
    assert np.all(np.isfinite(g)) and g.max() - g.min() > 1.0


def _timings(rng, amp_s, P_out=700.0, tp=300.0, e=0.3, w=1.0, P_in=2.5, n=40, err_s=8.0):
    T_lin = 1400 + np.sort(rng.uniform(0, 2000, n))
    E = np.round((T_lin - 1400) / P_in)
    T = 1400 + P_in * E + amp_s / 86400 * ltte_shape(1400 + P_in * E, P_out, tp, e, w) + rng.normal(0, err_s / 86400, n)
    return E, T, np.full(n, err_s / 86400)


def test_fit_ltte_recovers_amplitude_and_phase():
    rng = np.random.default_rng(1)
    E, T, s = _timings(rng, 120.0)
    f = fit_ltte(E, T, s, 700.0, 300.0, 0.3, 1.0)
    assert f["amp_s"] == pytest.approx(120, abs=4 * f["amp_err_s"]) and f["dchi2"] > 100
    assert abs(f["best_shift"]) < 0.02 and f["coverage"] > 2
    g = fit_ltte(E, T, s, 700.0, 300.0 + 0.25 * 700, 0.3, 1.0)        # wrong zero point: the free phase finds it
    assert g["best_shift"] == pytest.approx(-0.25, abs=0.02) and g["dchi2_best"] > g["dchi2"] + 50
    assert fit_ltte(E[:4], T[:4], s[:4], 700.0, 300.0, 0.3, 1.0) is None


def test_predicted_amplitudes():
    a, k = predicted_ltte_amplitude(dict(solution_type="Orbital", a0=2.0, parallax=10.0, inclination=90.0))
    assert k == "astrometric_lower_limit" and a == pytest.approx(0.2 * C_AU_S)
    a, k = predicted_ltte_amplitude(dict(solution_type="SB1", k1=10.0, gaia_period=365.25, eccentricity=0.0))
    a_au = 10 * 365.25 * 86400 / (2 * np.pi) / 1.495978707e8
    assert k == "spectroscopic" and a == pytest.approx(a_au * C_AU_S)


def test_tertiary_mass_and_stability():
    M_eb, M3, P = 2.0, 0.5, 800.0
    a_rel = ((M_eb + M3) * (P / 365.25) ** 2) ** (1 / 3)
    a12 = a_rel * M3 / (M_eb + M3)
    assert tertiary_mass(a12, P, M_eb) == pytest.approx(M3, rel=1e-6)
    assert stability_margin(2.0, 6.0, 0.2, 2.0, 0.5) < 1 < stability_margin(2.0, 600.0, 0.2, 2.0, 0.5)
    assert stability_margin(2.0, 100.0, 0.9, 2.0, 0.5) < stability_margin(2.0, 100.0, 0.0, 2.0, 0.5)


def _outer_orbit(M12, M3, P, e, inc_deg):
    """K (km/s) of each body and the EB's light-time amplitude (s) for a triple."""
    a_rel_au = ((M12 + M3) * (P / 365.25) ** 2) ** (1 / 3)
    a12, a3 = a_rel_au * M3 / (M12 + M3), a_rel_au * M12 / (M12 + M3)
    s = np.sin(np.radians(inc_deg))
    k = lambda a: 2 * np.pi * a * AU_KM * s / (P * 86400 * np.sqrt(1 - e ** 2))
    return k(a12), k(a3), a12 * s * C_AU_S, a_rel_au


def test_rv_star_tertiary_gives_both_masses_and_light():
    M12, M3, P, e, inc = 1.2, 0.8, 800.0, 0.2, 80.0
    k12, k3, A12, a_rel = _outer_orbit(M12, M3, P, e, inc)
    beta = 0.85                                                     # third star's share of the light
    B = M3 / (M12 + M3)
    a0_au = a_rel * (beta - B)                                     # photocentre orbit (towards the third star)
    row = dict(solution_type="AstroSpectroSB1", period_relation="outer", gaia_period=P, eccentricity=e, k1=k3,
               inclination=inc, a0=a0_au * 10.0, parallax=10.0)
    assert predicted_ltte_amplitudes(row)["rv"] == pytest.approx(A12 * M12 / M3, rel=1e-6)   # the third star's orbit
    r = rv_star(row, dict(amp_s=-A12, amp_err_s=5.0))
    assert r["rv_star"] == "tertiary" and r["q_out"] == pytest.approx(M3 / M12, rel=1e-6)
    assert r["m12_dyn"] == pytest.approx(M12, rel=1e-4) and r["m3_dyn"] == pytest.approx(M3, rel=1e-4)
    assert r["beta_g"] == pytest.approx(beta, rel=1e-6)
    eb_row = dict(row, k1=k12, solution_type="SB1", inclination=np.nan, a0=np.nan)
    r = rv_star(eb_row, dict(amp_s=A12, amp_err_s=5.0))
    assert r["rv_star"] == "eb" and r["rv_ratio"] == pytest.approx(1.0, rel=1e-6)
    assert rv_star(eb_row, dict(amp_s=0.1 * A12, amp_err_s=1.0))["rv_star"] == "neither"
    assert rv_star(eb_row, dict(amp_s=A12, amp_err_s=A12))["rv_star"] == "undetermined"
    assert rv_star(dict(eb_row, period_relation="match"), dict(amp_s=A12, amp_err_s=5.0))["rv_star"] == ""


def test_amplitude_limits():
    k12, k3, A12, _ = _outer_orbit(2.0, 2.0, 600.0, 0.0, 90.0)
    assert A12 < max_ltte_amplitude(600.0, 2.0) < 3000
    assert dynamical_etv_amplitude(10.0, 300.0, 0.3, 2.0, 1.0) > 10 * dynamical_etv_amplitude(1.0, 300.0, 0.3, 2.0, 1.0)


def test_aliases():
    assert near_alias(365.0) and near_alias(63.5) and near_alias(182.0) and not near_alias(500.0)


def test_classify():
    base = dict(host="confirmed", period_relation="outer", gaia_period=700.0, solution_type="Orbital",
                significance=20.0, stability_margin=5.0, ltte_pred_s=100.0)
    assert classify({**base, "host": "wrong_star"})[0] == "other_star"
    assert classify({**base, "period_relation": "match", "period_alias": 1.0})[0] == "inner"
    assert classify({**base, "stability_margin": 0.5})[0] == "outer_unstable"
    assert classify({**base, "gaia_period": 366.0})[0] == "outer_suspect"
    assert classify({**base, "significance": 3.0})[0] == "outer_suspect"
    fit = dict(amp_s=130.0, amp_err_s=10.0, dchi2=200.0, best_shift=0.0, dchi2_best=200.0, coverage=2.0)
    assert classify(base, fit)[0] == "outer_confirmed"
    fit = dict(amp_s=-40.0, amp_err_s=5.0, dchi2=80.0, best_shift=0.0, dchi2_best=80.0, coverage=2.0)
    assert classify(base, fit)[0] == "outer_confirmed"                  # a third star's RVs or light: |A| < prediction
    fit = dict(amp_s=5.0, amp_err_s=8.0, dchi2=0.3, best_shift=0.3, dchi2_best=5.0, coverage=2.0)
    assert classify(base, fit)[0] == "outer_contradicted"
    assert classify(base, None)[0] == "outer_candidate"
    huge = dict(amp_s=60000.0, amp_err_s=300.0, dchi2=900.0, best_shift=0.0, dchi2_best=900.0, coverage=3.0)
    c, why = classify({**base, "ltte_max_s": max_ltte_amplitude(700.0, 2.0)}, huge)
    assert c == "outer_suspect" and "more than any third body" in why


def test_alignment_statistics():
    rng = np.random.default_rng(3)
    iso = np.degrees(np.arccos(rng.uniform(-1, 1, 400)))
    aligned = 90 + rng.normal(0, 8, 400)
    assert ks_uniform(np.abs(np.cos(np.radians(iso))))[1] > 0.01
    s = alignment_stats(aligned, control_inc_deg=iso)
    assert s["ks_uniform_p"] < 1e-6 and s["ks_control_p"] < 1e-6 and s["frac_edge_on"] > 0.8
    assert min_mutual_inclination([90.0, 60.0, 120.0, 10.0]).tolist() == [0, 30, 30, 80]
    # noise pushes isotropic orbits towards edge-on; the noise-aware null knows it
    assert np.median(ti_noise_null([1e4], n_per=20000)) == pytest.approx(0.5, abs=0.02)
    assert np.median(ti_noise_null([2.0], n_per=20000)) < 0.36
    s = alignment_stats(iso, significance=np.full(len(iso), 50.0))
    assert s["ks_noise_p"] > 0.01 and s["noise_null_median_abs_cos"] == pytest.approx(0.5, abs=0.03)
    # mixture: 40% nearly coplanar (mutual inclination |N(0, 6 deg)|, random node), 60% isotropic
    n_al, n_iso = 400, 600
    im = np.abs(rng.normal(0, np.radians(6), n_al)); phi = rng.uniform(0, 2 * np.pi, n_al)
    ii = np.radians(rng.uniform(80, 90, n_al))
    c = np.r_[np.abs(np.cos(ii) * np.cos(im) + np.sin(ii) * np.sin(im) * np.cos(phi)), rng.uniform(0, 1, n_iso)]
    f = aligned_fraction(c)
    assert f["f_lo"] - 0.05 <= 0.4 <= f["f_hi"] + 0.05 and f["sigma_deg"] < 16
    assert np.isnan(aligned_fraction(c[:5])["f"])


def test_one_orbit_per_eb():
    eb = ["A", "A", "A", "B", "B", "C", "D"]
    cls = ["outer_candidate", "outer_confirmed", "outer_confirmed", "outer_candidate", "outer_candidate",
           "outer_suspect", "outer_candidate"]
    st = ["Orbital", "OrbitalAlternative", "RVS", "AstroSpectroSB1", "Orbital", "Orbital", "Orbital"]
    inc = [80.0, 85.0, 85.0, 70.0, 71.0, 50.0, np.nan]
    assert one_orbit_per_eb(eb, cls, st, inc).tolist() == [1, 4]


def _orbits_row(eb, sid, sol, P_out, rel="outer", host="confirmed", **kw):
    r = dict(eb_id=eb, dr4_source_id=sid, table="nss_two_body_orbit", solution_type=sol, gaia_period=P_out,
             tess_period=2.5, period_ratio=P_out / 2.5, period_alias=np.nan, period_match=rel == "match",
             period_relation=rel, eccentricity=0.3, omega_deg=np.degrees(1.0), ecosw_gaia=np.nan, ecosw_tess=0.0,
             gamma=np.nan, k1=np.nan, k2=np.nan, significance=30.0, mass_ratio=np.nan, inclination=85.0,
             period_error=1.0, t_periastron=300.0 - 936.875, node_deg=40.0, a0=1.0, parallax=5.0, flags=0.0,
             k2_from_q=False, m1=np.nan, m2=np.nan, triage_class="consistent", host=host, trusted=host == "confirmed",
             m1_sin3i=np.nan, m2_sin3i=np.nan, mass_function=np.nan)
    r.update(kw)
    return r


def test_script_13_end_to_end(tmp_path):
    rng = np.random.default_rng(5)
    pred = 1.0 / 5.0 * np.sin(np.radians(85)) * C_AU_S                       # a0/plx * sin i -> ~100 s
    E1, T1, s1 = _timings(rng, pred * 1.3)                                     # real companion (photocentre < EB orbit)
    E2, T2, s2 = _timings(rng, 0.0)                                            # nothing in the timings
    k12, k3, A12, _ = _outer_orbit(1.0, 0.7, 700.0, 0.3, 90.0)
    E6, T6, s6 = _timings(rng, -A12)                                           # Gaia's RVs are the third star's
    tim = Table({"eb_id": ["TIC1.01"] * len(E1) + ["TIC2.01"] * len(E2) + ["TIC6.01"] * len(E6),
                 "E": np.r_[E1, E2, E6], "T": np.r_[T1, T2, T6], "T_err": np.r_[s1, s2, s6],
                 "sector": np.arange(len(E1) + len(E2) + len(E6))})
    (tmp_path / "data" / "tebc").mkdir(parents=True)
    tim.write(tmp_path / "data" / "tebc" / "refit_timings.csv", format="ascii.csv")
    Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC6.01"], "refit_period": [2.5] * 3, "refit_t0": [1400.0] * 3}).write(
        tmp_path / "data" / "tebc" / "refit_graded.csv", format="ascii.csv")
    rows = [_orbits_row("TIC1.01", 1, "Orbital", 700.0), _orbits_row("TIC2.01", 2, "Orbital", 700.0),
            _orbits_row("TIC3.01", 3, "Orbital", 6.0), _orbits_row("TIC4.01", 4, "SB2", 2.5, rel="match", period_alias=1.0),
            _orbits_row("TIC5.01", 5, "Orbital", 900.0, host="wrong_star"),
            _orbits_row("TIC6.01", 6, "SB1", 700.0, k1=k3, a0=np.nan, inclination=np.nan, parallax=np.nan)]
    (tmp_path / "atl" / "orbits").mkdir(parents=True)
    Table(rows=rows).write(tmp_path / "atl" / "orbits" / "orbits.csv", format="ascii.csv")
    rng2 = np.random.default_rng(9)
    Table({"inclination": np.degrees(np.arccos(rng2.uniform(-1, 1, 300)))}).write(tmp_path / "ctrl.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "13_triples.py"), str(tmp_path / "atl"),
                        "--ref-epoch", "2017.5", "--control", str(tmp_path / "ctrl.csv")],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    t = Table.read(tmp_path / "atl" / "triples" / "triples.csv", format="ascii.csv")
    cls = dict(zip(t["eb_id"], t["triple_class"]))
    assert cls == {"TIC1.01": "outer_confirmed", "TIC2.01": "outer_contradicted", "TIC3.01": "outer_unstable",
                   "TIC4.01": "inner", "TIC5.01": "other_star", "TIC6.01": "outer_confirmed"}
    r6 = t[t["eb_id"] == "TIC6.01"][0]
    assert r6["rv_star"] == "tertiary" and r6["q_out"] == pytest.approx(0.7, abs=0.1)
    rep = (tmp_path / "atl" / "triples" / "triples_report.md").read_text()
    assert "Confirmed third bodies: 2 solutions on 2 EBs" in rep and "KS against the control" in rep
    assert "Whose velocities" in rep and "fit noise" in rep and "Mixture fit" in rep
    assert len(list((tmp_path / "atl" / "triples" / "pages").glob("*.png"))) == 3
    for f in ("p1_p2", "p2_e2", "cos_i2", "cos_i2_by_period_ratio", "cos_i2_by_e2", "etv_over_rv"):
        assert (tmp_path / "atl" / "triples" / "figures" / f"{f}.png").exists(), f


def test_swapped_star_labels():
    import importlib.util
    spec = importlib.util.spec_from_file_location("s14", ROOT / "scripts" / "14_inner_orbits.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    assert m.swapped_labels("SB2", -0.2, 0.21) and not m.swapped_labels("SB2", 0.2, 0.21)
    assert not m.swapped_labels("SB1", -0.2, 0.21) and not m.swapped_labels("SB2", -0.005, 0.004)


def test_script_14_end_to_end(tmp_path):
    from ebatlas.catalogs import load_catalog
    cat = load_catalog(ROOT / "tests" / "data" / "tebc_sample.csv", "tebc")
    ids = [str(x) for x in cat["eb_id"][:3]]
    rows = [_orbits_row(ids[0], 1, "SB2", float(cat["period"][0]), rel="match", period_alias=1.0, eccentricity=0.0,
                        ecosw_gaia=0.0, k1=80.0, k2=100.0, m1_sin3i=1.2, m2_sin3i=0.96),
            _orbits_row(ids[1], 2, "EclipsingBinary", float(cat["period"][1]), rel="match", period_alias=1.0,
                        eccentricity=0.2, ecosw_gaia=0.1),
            _orbits_row(ids[2], 3, "SB1", float(cat["period"][2]), rel="match", period_alias=1.0, host="wrong_star")]
    (tmp_path / "atl" / "orbits").mkdir(parents=True)
    Table(rows=rows).write(tmp_path / "atl" / "orbits" / "orbits.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "14_inner_orbits.py"), str(tmp_path / "atl"),
                        "--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"), "--refit", "none"],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    t = Table.read(tmp_path / "atl" / "inner_orbits" / "inner_orbits.csv", format="ascii.csv")
    g = {str(a): str(b) for a, b in zip(t["eb_id"], t["gaia_type"])}
    assert g[ids[0]] == "SB2" and g[ids[1]] == "EclipsingBinary" and g.get(ids[2], "") in ("", "--", "nan")
    assert (tmp_path / "atl" / "inner_orbits" / "figures" / "ecosw_gaia_vs_tess.png").exists()


def test_script_15_masses(tmp_path):
    rng = np.random.default_rng(4)
    n = 30
    m1 = rng.uniform(0.7, 1.6, n); m2 = m1 * rng.uniform(0.6, 1.0, n)
    rows = dict(eb_id=[f"TIC{i}.01" for i in range(n)], double=[True] * n, good=[True] * (n - 2) + [False] * 2,
                period_used=rng.uniform(1, 10, n), e=np.zeros(n), k1=np.full(n, 80.0), k1_err=np.full(n, 1.0),
                k2=np.full(n, 90.0), k2_err=np.full(n, 1.0), m1_sin3i=m1, m1_sin3i_err=0.02 * m1, m2_sin3i=m2,
                m2_sin3i_err=0.03 * m2, inclination=np.full(n, np.nan), m1=np.full(n, np.nan), m1_err=np.full(n, np.nan),
                m2=np.full(n, np.nan), m2_err=np.full(n, np.nan), gaia_m1_sin3i=m1 * 1.01, gaia_m2_sin3i=m2,
                n_used=np.full(n, 25), gaia_template_teff1=np.r_[np.full(n - 1, 5800.0), 3500.0],
                gaia_template_teff2=np.full(n, 5500.0))
    (tmp_path / "atl" / "rv").mkdir(parents=True); (tmp_path / "atl" / "triage").mkdir()
    Table(rows).write(tmp_path / "atl" / "rv" / "rv_fits.csv", format="ascii.csv")
    Table({"eb_id": rows["eb_id"], "teff": np.r_[np.full(n - 5, 5800.0), np.full(5, 3300.0)]}).write(
        tmp_path / "atl" / "triage" / "triage.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "15_masses.py"), str(tmp_path / "atl")],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    t = Table.read(tmp_path / "atl" / "masses" / "masses.csv", format="ascii.csv")
    assert len(t) == n - 2 and int(np.sum(np.asarray(t["fgk"]).astype(str) == "True")) == n - 5
    rep = (tmp_path / "atl" / "masses" / "masses_report.md").read_text()
    assert "Primary: σM/M median 2.0%" in rep and "Secondary: σM/M median 3.0%" in rep
    for f in ("m1_m2", "mass_precision", "mass_precision_cdf", "mass_vs_teff", "ours_vs_gaia"):
        assert (tmp_path / "atl" / "masses" / "figures" / f"{f}.png").exists()


def test_eb_masses_use_catalog_masses_before_teff():
    """Step 13 without a triage (the M&Ms): the catalog's own masses come before a Teff guess, after RV fits."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("s13", ROOT / "scripts" / "13_triples.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    orb = Table({"eb_id": ["A", "B", "C"], "period_relation": ["outer"] * 3, "m1_sin3i": [np.nan] * 3,
                 "m2_sin3i": [np.nan] * 3, "m1": [np.nan] * 3, "m2": [np.nan] * 3})
    rv = Table({"eb_id": ["B"], "good": ["True"], "m1_sin3i": [0.5], "m2_sin3i": [0.4], "m1": [np.nan], "m2": [np.nan]})
    got = m.eb_masses(orb, rv, {"A": 3500.0, "C": 3500.0}, {"A": 0.9, "B": 1.1, "C": np.nan})
    assert got["A"] == (0.9, "catalog")
    assert got["B"] == (pytest.approx(0.9), "our RV fit")
    assert got["C"][1] == "Teff guess"
