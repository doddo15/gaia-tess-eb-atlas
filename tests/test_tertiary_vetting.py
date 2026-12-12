"""Step 16: per-eclipse timings, ETV tests, Gaia epoch RV and astrometry tests, verdicts, the script."""
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from ebatlas import tertiary_vetting as V
from ebatlas.dr4_astrometry import _kepler_XY
from ebatlas.ephemeris import Ephemeris, gaia_time_to_btjd
from ebatlas.synthetic import eb_model, gaia_like_times

ROOT = Path(__file__).resolve().parents[1]
P1, T0 = 1.2, 1500.0


def _lc(amp_s, P2=9.0, seed=1, starts=(1500, 1850, 2600)):
    rng = np.random.default_rng(seed)
    eph = Ephemeris(P1, T0, primary_width=0.06, secondary_phase=0.5, secondary_width=0.06)
    t = np.concatenate([np.arange(s, s + 25, 2 / 1440) for s in starts])
    sec = np.concatenate([np.full(len(np.arange(s, s + 25, 2 / 1440)), k + 1) for k, s in enumerate(starts)])
    tau = amp_s * np.sin(2 * np.pi * t / P2) / 86400
    f = eb_model(eph, t - tau, 0.3, 0.15) + rng.normal(0, 1e-3, t.size)
    return eph, t, f, sec


def test_eclipse_timings_and_etv_detection():
    eph, t, f, sec = _lc(120.0)
    tim = V.eclipse_timings(eph, t, f, sec, np.full(t.size, 120.0))
    assert len(tim["E"]) > 100 and set(tim["kind"]) == {"primary", "secondary"}
    r = V.etv_tests(tim["E"], tim["T"], tim["err"], tim["kind"], P1, 9.0, dyn_pred_s=500.0)
    assert r["p_p2"] < 0.01 and r["amp_p2_s"] == pytest.approx(120, rel=0.1) and r["same_sign"] == 1.0
    assert V.verdict("Orbital", etv=r)[0] == "supported"
    eph, t, f, sec = _lc(0.0)
    tim = V.eclipse_timings(eph, t, f, sec, np.full(t.size, 120.0))
    r = V.etv_tests(tim["E"], tim["T"], tim["err"], tim["kind"], P1, 9.0, dyn_pred_s=500.0)
    assert r["p_p2"] > 0.01 and r["amp_limit_s"] < 5 and r["dyn_ratio"] < 0.1
    assert V.verdict("SB1", etv=r)[0] == "excluded_by_timing"
    assert V.verdict("SB2", etv=r)[0] == "second_pair"


def test_rv_alias_and_real_outer_orbit():
    rng = np.random.default_rng(3)
    tg, _ = gaia_like_times(36, seed=2)
    t = gaia_time_to_btjd(tg)
    Pin = 0.8
    rv = 20 - 80 * np.sin(2 * np.pi * (t - T0) / Pin) + rng.normal(0, 3, t.size)
    err = np.full(t.size, 3.0)
    grid = np.exp(np.linspace(np.log(2), np.log(80), 4000))
    P_alias = grid[np.argmax(V.sine_dchi2(t, rv, err, grid, np.ones((t.size, 1))))]
    r = V.rv_tests(t, rv, err, Pin, T0, P_alias)
    assert r["alias_ratio"] > 0.8 and r["dbic_outer"] < 10
    assert V.verdict("SB1", rv=r)[0] == "alias"
    sh, _ = V.kepler_shape(t, 9.0, 1600.0, 0.2, 1.0)
    r = V.rv_tests(t, rv + 15 * sh, err, Pin, T0, 9.0, 1600.0, 0.2, 1.0)
    assert r["dbic_outer"] > 100 and r["p_p2"] < 0.01
    assert V.verdict("SB1", rv=r)[0] == "gaia_only"


def _obs(rng, nt=70, k=9):
    tt = np.sort(rng.uniform(-1.5, 4.0, nt))
    obs = Table(dict(transit_id=np.repeat(np.arange(nt) + 1000, k), t_years=np.repeat(tt, k),
                     psi=np.repeat(rng.uniform(0, 2 * np.pi, nt), k), f_al=np.repeat(rng.uniform(-1, 1, nt), k)))
    obs["w_err"] = 0.1
    s, c = np.sin(obs["psi"]), np.cos(obs["psi"])
    return obs, s, c, 0.3 * s - 0.2 * c + 2.0 * obs["f_al"] + s * obs["t_years"] + rng.normal(0, 0.1, len(obs))


def test_astrometry_orbit_and_blend():
    rng = np.random.default_rng(5)
    obs, s, c, base = _obs(rng)
    X, Y = _kepler_XY(obs["t_years"], 40.0, 0.3, 0.2)
    obs["w"] = base + s * (0.3 * X + 0.1 * Y) + c * (-0.2 * X + 0.25 * Y)
    r = V.astrometry_tests(obs, 40.0, tp_years=-0.2 * 40 / 365.25, e2=0.3, P1=1.1)
    assert r["p_p2"] < 0.01 and V.verdict("Orbital", ast=r)[0] == "gaia_only"
    obs["w"] = base
    assert V.astrometry_tests(obs, 40.0, P1=1.1)["p_p2"] > 0.01
    flux = 1 - 0.3 * (rng.uniform(0, 1, 70) < 0.15)
    obs["w"] = base + np.repeat(flux - 1, 9) * (1.5 * s + 0.5 * c)
    r = V.astrometry_tests(obs, 40.0, P1=1.1, flux_by_transit={1000 + i: flux[i] for i in range(70)})
    assert r["vim_p"] < 1e-6 and V.verdict("Orbital", ast=r)[0] == "blend"


def test_script_16_end_to_end(tmp_path):
    from ebatlas.tess import TessLC, save_compact
    eb1, eb2 = "TIC441794509.01", "TIC441794509.02"            # one TIC in the sample catalog, two signals
    eph, t, f, sec = _lc(150.0, P2=9.0)
    save_compact(TessLC(t, f, np.full(t.size, 1e-3), sec, np.full(t.size, 120.0),
                        np.full(t.size, "SPOC", dtype=object)), tmp_path / "cache" / "tess" / "TIC441794509.npz")
    Table({"eb_id": [eb1, eb2], "status": ["ok", "ok"], "refit_grade": ["A", "A"], "refit_period": [P1, P1],
           "refit_t0": [T0, T0], "refit_period_err": [1e-6, 1e-6], "refit_t0_err": [1e-4, 1e-4]}).write(
        tmp_path / "refit_graded.csv", format="ascii.csv")
    rng = np.random.default_rng(9)
    tg, _ = gaia_like_times(36, seed=4)
    tb = gaia_time_to_btjd(tg)
    sh, _ = V.kepler_shape(tb, 9.0, 1600.0, 0.1, 0.5)
    rvs = 5 - 60 * np.sin(2 * np.pi * (tb - T0) / P1) + 12 * sh + rng.normal(0, 2, tb.size)
    cache = tmp_path / "cache" / "dr4_epoch_rvs"; cache.mkdir(parents=True)
    n = tb.size
    Table(dict(source_id=np.full(n, 11), transit_id=np.arange(n), kind=["single"] * n, time_gaia=tg,
               bary_corr_s=np.zeros(n), rv1=rvs, rv1_err=np.full(n, 2.0), ok1=[True] * n, rv2=np.full(n, np.nan),
               rv2_err=np.full(n, np.nan), ok2=[False] * n)).write(cache / "11_single.ecsv")
    row = lambda eb, sid, P2: dict(eb_id=eb, dr4_source_id=sid, solution_type="SB1", triple_class="outer_candidate",
                                   tess_period=P1, gaia_period=P2, period_relation="outer", eccentricity=0.1,
                                   omega_deg=np.degrees(0.5), t_periastron_btjd=1600.0, k1=12.0, dyn_etv_s=400.0)
    (tmp_path / "atl" / "triples").mkdir(parents=True)
    Table(rows=[row(eb1, 11, 9.0), row(eb2, 12, 31.0)]).write(tmp_path / "atl" / "triples" / "triples.csv",
                                                              format="ascii.csv")
    run = lambda *extra: subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "16_vet_tertiaries.py"), str(tmp_path / "atl"),
         "--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"), "--refit", str(tmp_path / "refit_graded.csv"),
         "--tess-cache", str(tmp_path / "cache" / "tess"), "--rv-cache", str(cache), "--n-random", "100", *extra],
        capture_output=True, text=True, cwd=tmp_path)
    r = run("--eb", eb1)
    assert r.returncode == 0, r.stderr[-3000:]
    out = tmp_path / "atl" / "tertiary_vetting"
    v = Table.read(out / "vetting.csv", format="ascii.csv")
    assert list(v["verdict"]) == ["supported"]                # RVs need P2 and the eclipse times move at P2
    assert (out / "pages" / f"{eb1}.png").exists() and (out / "figures" / "etv_limits.png").exists()
    assert (out / "timings" / f"{eb1}_eclipse_timings.csv").exists()
    assert "supported" in (out / "vetting_report.md").read_text()
    # the same EB with flat eclipse times and no RVs: the predicted 400 s pull at 31 d is excluded
    eph, t, f, sec = _lc(0.0)
    save_compact(TessLC(t, f, np.full(t.size, 1e-3), sec, np.full(t.size, 120.0),
                        np.full(t.size, "SPOC", dtype=object)), tmp_path / "cache" / "tess" / "TIC441794509.npz")
    r = run("--eb", eb2)
    assert r.returncode == 0, r.stderr[-3000:]
    v = Table.read(out / "vetting.csv", format="ascii.csv")
    assert list(v["verdict"]) == ["excluded_by_timing"]


# ------------------------------------------------------------------ morphology, contact timings, mutual inclinations

def test_morphology_classes():
    from ebatlas.morphology import allowed, morph_class
    assert morph_class(0.2) == ("detached", "coefficient")
    assert morph_class(0.6)[0] == "semidetached" and morph_class(0.75)[0] == "overcontact"
    assert morph_class(0.9)[0] == "ellipsoidal"
    assert morph_class(np.nan, 0.4) == ("overcontact", "widths") and morph_class(-1, 0.05)[0] == "detached"
    assert morph_class(np.nan, 0.18) == ("unknown", "none")
    assert allowed(["detached", "semidetached", "overcontact", "ellipsoidal"], "circularization").tolist() == \
        [True, False, False, False]
    assert allowed(["ellipsoidal", "overcontact"], "alignment").tolist() == [False, True]


def test_contact_binary_spot_timings_average_out():
    rng = np.random.default_rng(2)
    P = 0.35
    E = np.arange(0, 3000, 1.0)
    E = E[(E % 1000) < 70]
    Tp = 1500 + P * E
    spot = 80 / 86400 * np.sin(2 * np.pi * Tp / 13.0)            # opposite shifts of primary and secondary
    T = np.r_[Tp + spot, Tp + 0.5 * P - spot] + rng.normal(0, 5 / 86400, 2 * len(E))
    EE = np.r_[E, E + 0.5]
    kind = np.r_[["primary"] * len(E), ["secondary"] * len(E)]
    err = np.full(len(T), 5 / 86400)
    r = V.etv_tests(EE, T, err, kind, P, 13.0, mode="mean_pairs", n_random=100)
    assert r["n_eclipses"] == len(E) and r["p_p2"] > 0.05 and r["amp_p2_s"] < 3
    common = np.tile(60 / 86400 * np.sin(2 * np.pi * Tp / 13.0 + 1), 2)
    r = V.etv_tests(EE, T + common, err, kind, P, 13.0, mode="mean_pairs", n_random=100)
    assert r["p_p2"] < 0.02 and r["amp_p2_s"] == pytest.approx(60, rel=0.1)


def _ti(a, i, w, O):
    i, w, O = np.radians([i, w, O])
    return (a * (np.cos(w) * np.cos(O) - np.sin(w) * np.sin(O) * np.cos(i)),
            a * (np.cos(w) * np.sin(O) + np.sin(w) * np.cos(O) * np.cos(i)),
            a * (-np.sin(w) * np.cos(O) - np.cos(w) * np.sin(O) * np.cos(i)),
            a * (-np.sin(w) * np.sin(O) + np.cos(w) * np.cos(O) * np.cos(i)))


def test_campbell_and_mutual_inclination():
    for args in ((1.0, 80, 30, 50), (0.5, 120, 200, 170), (2.0, 30, 10, 100)):
        assert np.allclose(V.campbell(*_ti(*args)), args, atol=1e-6)
    assert V.mutual_inclination(90, 40, 90, 40) == pytest.approx(0)
    assert V.mutual_inclination(90, 40, 90, 220) == pytest.approx(0)        # node ambiguity folds
    assert V.mutual_inclination(90, 0, 90, 30) == pytest.approx(30)
    assert V.mutual_inclination(90, 0, 0, 0) == pytest.approx(90)


SID, P1_IN, T0_IN, OM1, ALPHA = 21, 7.3, 1500.2, 40.0, 0.08
P2_OUT, E2, T0PH, I2, W2, OM2 = 400.0, 0.3, 0.25, 82.0, 70.0, 55.0


def _astrometry_parquet(path, seed=5, nt=70):
    """Epoch astrometry of one source in the DR4 list-column layout, with an edge-on inner wobble
    (TESS phase) and an outer orbit."""
    import pyarrow as pa
    import pyarrow.parquet as pq
    from ebatlas.ephemeris import GAIA_TIME_OFFSET
    rng = np.random.default_rng(seed)
    ty = np.sort(rng.uniform(-1.5, 4.0, nt))
    gaia_days = ty * 365.25 + (2457389.0 - GAIA_TIME_OFFSET)
    psi = rng.uniform(0, 360, nt); fal = rng.uniform(-1, 1, nt)
    sp, cp = np.sin(np.radians(psi)), np.cos(np.radians(psi))
    btjd = ty * 365.25 + V.J2016_BTJD
    inner = ALPHA * np.sin(2 * np.pi * (btjd - T0_IN) / P1_IN) * np.cos(np.radians(psi - OM1))
    A, B, F, G = _ti(0.6, I2, W2, OM2)
    X, Y = _kepler_XY(ty, P2_OUT, E2, T0PH)
    w0 = 0.3 * sp - 0.2 * cp + 2 * fal + sp * ty + inner + sp * (B * X + G * Y) + cp * (A * X + F * Y)
    rows = dict(source_id=[SID] * nt, transit_id=list(range(5000, 5000 + nt)),
                obs_time_tcb=[[int(d * 86400e9)] * 10 for d in gaia_days],
                centroid_pos_al=[list(w + rng.normal(0, 0.05, 10)) for w in w0],
                centroid_pos_error_al=[[0.05] * 10] * nt, scan_pos_angle=[[float(x)] * 10 for x in psi],
                used_by_agis_al=[[True] * 10] * nt, agis_source_excess_noise=[0.0] * nt,
                parallax_factor_al=list(fal), ra0=[10.0] * nt, dec0=[20.0] * nt, obs_time_bary_corr=[0] * nt)
    path.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.table(rows), path)


def test_script_18_mutual_inclinations(tmp_path):
    pytest.importorskip("pyarrow")
    eb, eb2 = "TIC441794509.01", "TIC441794509.02"
    _astrometry_parquet(tmp_path / "data" / "tebc" / "mirror" / "epoch_astrometry.parquet")
    Table({"eb_id": [eb, eb2], "status": ["ok", "ok"], "refit_grade": ["A", "A"], "refit_period": [P1_IN, 3.0],
           "refit_t0": [T0_IN, 1500.0], "refit_period_err": [1e-6] * 2, "refit_t0_err": [1e-4] * 2}).write(
        tmp_path / "refit_graded.csv", format="ascii.csv")
    tp_btjd = V.J2016_BTJD - T0PH * P2_OUT
    base = dict(table="nss_two_body_orbit", period_relation="outer", eccentricity=E2, omega_deg=W2,
                t_periastron_btjd=tp_btjd, parallax=5.0, m_eb=2.0, significance=40.0)
    rows = [dict(base, eb_id=eb, dr4_source_id=SID, solution_type="Orbital", triple_class="outer_candidate",
                 tess_period=P1_IN, gaia_period=P2_OUT, inclination=I2, node_deg=OM2),
            # a second EB whose inner photocentre orbit Gaia published (the gaia_pair route)
            dict(base, eb_id=eb2, dr4_source_id=22, solution_type="Orbital", triple_class="outer_confirmed",
                 tess_period=3.0, gaia_period=900.0, inclination=95.0, node_deg=100.0),
            dict(base, eb_id=eb2, dr4_source_id=22, solution_type="OrbitalAlternative", triple_class="inner",
                 period_relation="match", tess_period=3.0, gaia_period=3.0, inclination=88.0, node_deg=110.0)]
    (tmp_path / "atl" / "triples").mkdir(parents=True)
    Table(rows=rows).write(tmp_path / "atl" / "triples" / "triples.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "18_mutual_inclinations.py"), str(tmp_path / "atl"),
                        "--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"),
                        "--refit", str(tmp_path / "refit_graded.csv")], capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    out = tmp_path / "atl" / "mutual_inclinations"
    m = Table.read(out / "mutual.csv", format="ascii.csv")
    by = {(str(x["eb_id"]), str(x["method"])): x for x in m}
    fit = by[(eb, "epoch_fit")]
    assert abs((fit["omega1_deg"] - OM1 + 90) % 180 - 90) < 4 * fit["omega1_err_deg"]
    assert fit["i_m_deg"] == pytest.approx(V.mutual_inclination(90, OM1, I2, OM2), abs=8)
    pair = by[(eb2, "gaia_pair")]
    assert pair["i_m_deg"] == pytest.approx(V.mutual_inclination(88, 110, 95, 100), abs=3)
    rep = (out / "mutual_report.md").read_text()
    assert "gaia_pair: 1 EBs" in rep and "epoch_fit: 1 EBs" in rep
    assert (out / "figures" / "mutual_inclination_cdf.png").exists()


def test_etv_without_secondaries_or_with_a_straight_light_time_curve():
    """Regression (Dec 11): primaries only, and Gaia's light-time shape a straight line over the TESS
    span, made the covariance singular and stopped step 16."""
    rng = np.random.default_rng(1)
    E = np.arange(0, 600, 1.0)
    T = 1500 + 2.0 * E + rng.normal(0, 3 / 86400, E.size)
    err = np.full(E.size, 3 / 86400)
    gaia = dict(P=1e6, tp=1500.0, e=0.0, w=0.0)          # outer period far beyond the span
    r = V.etv_tests(E, T, err, np.full(E.size, "primary"), 2.0, 40.0, gaia=gaia, n_random=50)
    assert np.isfinite(r["p_p2"]) and r["n_eclipses"] == E.size
    assert r["ltte_amp_err_s"] > 0


def test_verdict_rules_fixed_after_first_run():
    """Dec 11: astrometric orbits were called aliases because RVs (blind to their small K) did not
    need them, even when astrometry and eclipse times both showed P2; long-P2 orbits were failed by
    an astrometric random-period test that cannot single out such periods; slow residual variability
    made 'second pairs'."""
    rv_blind = dict(dbic_outer=-3.0, p_p2=0.6, alias_ratio=0.9)
    ast_yes = dict(p_p2=0.005, dchi2_p2=50.0)
    etv_yes = dict(n_eclipses=200, p_p2=0.005, amp_p2_s=60.0, dyn_ratio=5.0, amp_limit_s=30.0)
    etv_no = dict(n_eclipses=200, p_p2=0.5, amp_p2_s=5.0, dyn_ratio=5.0, amp_limit_s=30.0)
    assert V.verdict("Orbital", etv=etv_yes, rv=rv_blind, ast=ast_yes, P2=250.0)[0] == "supported"
    assert V.verdict("Orbital", etv=etv_no, rv=rv_blind, ast=ast_yes, P2=250.0)[0] == "gaia_only"
    assert V.verdict("SB1", etv=etv_no, rv=rv_blind, ast=None, P2=250.0)[0] == "alias"
    assert V.verdict("SB1", etv=etv_yes, rv=rv_blind, ast=None, P2=250.0)[0] == "supported"
    ast_flat = dict(p_p2=0.9, dchi2_p2=1.0)
    assert V.verdict("Orbital", etv=etv_no, rv=rv_blind, ast=ast_flat, P2=2000.0)[0] == "undecided"
    assert V.verdict("Orbital", etv=etv_no, rv=rv_blind, ast=ast_flat, P2=300.0)[0] == "not_in_epoch_data"
    slow = dict(dip_snr=2.0, sine_dchi2=500.0)
    assert V.verdict("Orbital", etv=etv_no, rv=None, ast=ast_flat, resid=slow, P2=300.0)[0] == "not_in_epoch_data"
    dips = dict(dip_snr=12.0, sine_dchi2=10.0)
    assert V.verdict("SB1", etv=etv_no, rv=rv_blind, ast=None, resid=dips, P2=9.0)[0] == "alias"
    assert V.verdict("SB1", etv=etv_no, rv=dict(dbic_outer=-3.0, p_p2=0.6, alias_ratio=0.1), resid=dips,
                     P2=9.0)[0] == "second_pair"


def test_script_18_reads_gaias_two_orbit_rows(tmp_path):
    """Gaia's nss_multiple_orbits has one row per source, the second orbit in columns ending in 2."""
    import pyarrow as pa, pyarrow.parquet as pq
    from importlib import util
    spec = util.spec_from_file_location("s18", Path(__file__).parents[1] / "scripts" / "18_mutual_inclinations.py")
    s18 = util.module_from_spec(spec); spec.loader.exec_module(s18)
    p = tmp_path / "mo.parquet"
    pq.write_table(pa.table(dict(source_id=[7], period=[3.2], inclination=[88.0], pos_ascending_node=[40.0],
                                 period2=[410.0], inclination2=[80.0], pos_ascending_node2=[55.0])), p)
    rows, cols = s18.read_multiple_orbits(p)
    assert rows == [(7, 3.2, 88.0, 40.0), (7, 410.0, 80.0, 55.0)]


def test_showcase_triple(tmp_path):
    """scripts/showcase_triple.py on a synthetic triple: TESS eclipses delayed by a 150 s light-time
    curve at P2 = 9 d, Gaia RVs of the third star (K = 12 km/s) on the same orbit, Gaia G epochs,
    epoch astrometry: every panel written and both amplitudes recovered in the card."""
    pytest.importorskip("pyarrow")
    from ebatlas.tess import TessLC, save_compact
    eb = "TIC441794509.01"
    P2 = 9.0
    eph, t, f, sec = _lc(150.0, P2=P2)                     # tau = 150 s sin(2 pi t / P2): tp = 0, e = 0, w = 0
    save_compact(TessLC(t, f, np.full(t.size, 1e-3), sec, np.full(t.size, 120.0),
                        np.full(t.size, "SPOC", dtype=object)), tmp_path / "cache" / "tess" / "TIC441794509.npz")
    Table({"eb_id": [eb], "status": ["ok"], "refit_grade": ["A"], "refit_period": [P1], "refit_t0": [T0],
           "refit_period_err": [1e-6], "refit_t0_err": [1e-4]}).write(tmp_path / "refit_graded.csv", format="ascii.csv")
    rng = np.random.default_rng(3)
    tg, _ = gaia_like_times(40, seed=2)
    tb = gaia_time_to_btjd(tg)
    sh, _ = V.kepler_shape(tb, P2, 0.0, 0.0, 0.0)
    n = tb.size
    rvc = tmp_path / "cache" / "dr4_epoch_rvs"; rvc.mkdir(parents=True)
    Table(dict(source_id=np.full(n, SID), transit_id=np.arange(n), kind=["single"] * n, time_gaia=tg,
               bary_corr_s=np.zeros(n), rv1=-8 + 12 * sh + rng.normal(0, 1.0, n), rv1_err=np.full(n, 1.0),
               ok1=[True] * n, rv2=np.full(n, np.nan), rv2_err=np.full(n, np.nan), ok2=[False] * n)).write(
        rvc / f"{SID}_single.ecsv")
    ph = tmp_path / "cache" / "dr4_epoch_photometry"; ph.mkdir(parents=True)
    Table(dict(band=["G"] * n, btjd=tb, flux=1e5 * eb_model(eph, tb, 0.3, 0.15), rejected=[False] * n)).write(
        ph / f"{SID}.ecsv")
    _astrometry_parquet(tmp_path / "data" / "tebc" / "mirror" / "epoch_astrometry.parquet")
    (tmp_path / "atl" / "triples").mkdir(parents=True)
    Table(rows=[dict(eb_id=eb, dr4_source_id=SID, solution_type="AstroSpectroSB1", triple_class="outer_candidate",
                     period_relation="outer", tess_period=P1, gaia_period=P2, eccentricity=0.0, omega_deg=0.0,
                     t_periastron_btjd=0.0, k1=12.0, inclination=80.0, node_deg=30.0, a0=0.6, parallax=5.0,
                     significance=40.0, m_eb=2.0, m12_dyn=2.0, m3_dyn=1.0, q_out=0.5, beta_g=0.4, rv_star="tertiary",
                     ltte_amp_s=140.0, ltte_amp_err_s=20.0, ltte_pred_rv_s=300.0, dyn_etv_s=20.0,
                     stability_margin=3.0)]).write(tmp_path / "atl" / "triples" / "triples.csv", format="ascii.csv")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "showcase_triple.py"), eb, "--atlas", str(tmp_path / "atl"),
                        "--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"),
                        "--refit", str(tmp_path / "refit_graded.csv"), "--tess-cache", str(tmp_path / "cache" / "tess"),
                        "--rv-cache", str(rvc), "--phot-cache", str(ph), "--out", str(tmp_path / "show")],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    out = tmp_path / "show"
    for p in ("lc_tess_gaia", "etv_fold", "etv_time", "rv_two_orbits", "astrometry_signal", "sky_orbit",
              "depth_by_sector"):
        assert (out / f"{p}.png").exists() and (out / f"{p}.pdf").exists(), p
    import re
    txt = (out / "card.md").read_text()
    amp = float(re.search(r"light-time amplitude ([+-]\d+)", txt).group(1))
    k = float(re.search(r"K = ([\d.]+) ±", txt).group(1))
    assert amp == pytest.approx(150, abs=25) and k == pytest.approx(12, abs=1.0)
    assert "M12 = 2.00 M☉" in txt and "Not shown" not in txt
    # masses from the third star's K and the pair's light time (antiphase): K12 = 34.3 km/s here
    spec = importlib.util.spec_from_file_location("show", ROOT / "scripts" / "showcase_triple.py")
    show = importlib.util.module_from_spec(spec); spec.loader.exec_module(show)
    mm = show.masses_from_timing(-104.0, 0.0, 50.0, np.nan, 66.8, 0.15, 84.0)
    assert mm["m12"][0] == pytest.approx(2.418, rel=2e-3) and mm["m3"][0] == pytest.approx(1.660, rel=2e-3)
