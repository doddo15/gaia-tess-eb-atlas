"""Step 20: the joint model (signs and conventions), the joint periodogram, the full fit, the per-transit
astrometry reduction, and scripts/20_joint_search.py end to end on synthetic data in the pipeline's layouts."""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from ebatlas import joint_fit as J

ROOT = Path(__file__).resolve().parents[1]

EB, EB_NULL = "TIC441794509.01", "TIC233866651.01"
SID, SID_NULL = 4417945090001, 2338666510001
P1, T0 = 1.2, 1500.0
TRUE = dict(P=310.0, e=0.25, w=1.1, tp=1200.0, i=math.radians(60), Omega=math.radians(200), M12=1.6, M3=0.5, beta=0.03)
PLX = 12.0


def make_env(root, signal=True, seed=0):
    import pyarrow as pa, pyarrow.parquet as pq
    from ebatlas import joint_fit as J
    from ebatlas.ephemeris import Ephemeris, GAIA_TIME_OFFSET, gaia_time_to_btjd
    from ebatlas.synthetic import eb_model
    from ebatlas.tess import TessLC, save_compact
    root = Path(root)
    rng = np.random.default_rng(seed)
    p = dict(TRUE)
    if not signal:
        p["M3"] = 1e-6
    M = p["M12"] + p["M3"]
    a12 = float(J.a_out_au(p["P"], M)) * p["M3"] / M
    s = 1 - p["beta"] * M / p["M3"]
    A, B, F, G, C, H = J.thiele_innes_unit(p["w"], p["Omega"], p["i"])
    # TESS: 8 sectors, 10-min cadence, eclipses delayed by the light time
    for tic, P_, ltte in ((441794509, P1, True), (233866651, 2.7, False)):
        eph = Ephemeris(P_, T0, primary_width=0.06, secondary_phase=0.5, secondary_width=0.06)
        starts = 1420 + 260 * np.arange(8)
        t = np.concatenate([np.arange(st, st + 25, 10 / 1440) for st in starts])
        sec = np.concatenate([np.full(len(np.arange(st, st + 25, 10 / 1440)), k + 1) for k, st in enumerate(starts)])
        tau = 0.0
        if ltte:
            X, Y = J.orbit_shapes(t, p["P"], p["tp"], p["e"])
            tau = a12 * (C * X + H * Y) * J.C_AU_S / J.DAY_S
        f = eb_model(eph, t - tau, 0.3, 0.15) + rng.normal(0, 1e-3, t.size)
        save_compact(TessLC(t, f, np.full(t.size, 1e-3), sec, np.full(t.size, 600.0), np.full(t.size, "SPOC", dtype=object)),
                     root / "cache" / "tess" / f"TIC{tic}.npz")
    # catalog ephemerides through a graded refit
    Table({"eb_id": [EB, EB_NULL], "status": ["ok", "ok"], "refit_grade": ["A", "A"], "refit_period": [P1, 2.7],
           "refit_t0": [T0, T0], "refit_period_err": [1e-6, 1e-6], "refit_t0_err": [1e-4, 1e-4]}).write(
        root / "refit_graded.csv", format="ascii.csv", overwrite=True)
    # EB -> DR3 -> DR4
    Table({"eb_id": [EB, EB_NULL], "dr3_source_id": [11, 22]}).write(root / "dr3_xmatch.ecsv", overwrite=True)
    Table({"dr3_source_id": [11, 22], "dr4_source_id": [SID, SID_NULL]}).write(root / "dr4_xmatch.ecsv", overwrite=True)
    # Gaia epoch astrometry, CCD level, DR4 list layout; three transits flagged blended (and off by 20 mas)
    rows = {k: [] for k in ("source_id", "transit_id", "obs_time_tcb", "centroid_pos_al", "centroid_pos_error_al",
                            "scan_pos_angle", "used_by_agis_al", "ccd_proc_flags", "blended", "multipeak",
                            "parallax_factor_al", "obs_time_bary_corr", "ra0", "dec0", "agis_source_excess_noise")}
    for sid, orbit in ((SID, signal), (SID_NULL, False)):
        nt = 60
        tg = np.sort(rng.uniform(2456941.6 - GAIA_TIME_OFFSET + 5, 2458869.4 - GAIA_TIME_OFFSET - 5, nt))
        btjd = gaia_time_to_btjd(tg)
        psi = rng.uniform(0, 2 * np.pi, nt); fal = rng.uniform(-1, 1, nt)
        ty = (tg - (2457389.0 - GAIA_TIME_OFFSET)) / 365.25
        sp, cp = np.sin(psi), np.cos(psi)
        w = 0.3 * sp - 0.2 * cp + PLX * fal + 2.0 * sp * ty - 1.0 * cp * ty
        if orbit:
            X, Y = J.orbit_shapes(btjd, p["P"], p["tp"], p["e"])
            w = w + PLX * s * a12 * (sp * (B * X + G * Y) + cp * (A * X + F * Y))
        blended = np.zeros(nt, bool); blended[[5, 20, 40]] = True
        w = w + 20.0 * blended
        flags = np.zeros((nt, 10), int); flags[7, :] = 0x10              # one transit with every CCD vetoed
        for j in range(nt):
            rows["source_id"].append(sid); rows["transit_id"].append(1000 + j)
            rows["obs_time_tcb"].append([int(round(tg[j] * 86400e9)) + k * 4_400_000_000 for k in range(10)])
            rows["centroid_pos_al"].append(list(w[j] + rng.normal(0, 0.3, 10)))
            rows["centroid_pos_error_al"].append([0.3] * 10)
            rows["scan_pos_angle"].append([float(np.degrees(psi[j]))] * 10)
            rows["used_by_agis_al"].append([False] + [True] * 9)
            rows["ccd_proc_flags"].append([int(x) for x in flags[j]])
            rows["blended"].append(bool(blended[j])); rows["multipeak"].append(False)
            rows["parallax_factor_al"].append(float(fal[j])); rows["obs_time_bary_corr"].append(0.0)
            rows["ra0"].append(10.0); rows["dec0"].append(20.0); rows["agis_source_excess_noise"].append(0.0)
    mirror = root / "data" / "tebc" / "mirror"
    mirror.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.table(rows), mirror / "epoch_astrometry.parquet")
    pq.write_table(pa.table(dict(source_id=[SID, SID_NULL], phot_g_mean_mag=[11.5, 12.0], bp_rp=[0.9, 1.0])),
                   mirror / "gaia_source.parquet")
    # Gaia epoch RVs of the EB (its own lines: inner orbit + its motion about the triple's centre of mass)
    rvc = root / "cache" / "dr4_epoch_rvs"; rvc.mkdir(parents=True, exist_ok=True)
    tg = np.sort(rng.uniform(2456941.6 - GAIA_TIME_OFFSET + 5, 2458869.4 - GAIA_TIME_OFFSET - 5, 30))
    tb = gaia_time_to_btjd(tg)
    X, Y, Xd, Yd = J.orbit_shapes(tb, p["P"], p["tp"], p["e"], derivative=True)
    v = -15 - 60 * np.sin(2 * np.pi * (tb - T0) / P1) + (a12 * (C * Xd + H * Yd) * J.KMS_PER_AU_D if signal else 0)
    n = len(tb)
    Table(dict(source_id=np.full(n, SID), transit_id=np.arange(n), kind=["single"] * n, time_gaia=tg,
               bary_corr_s=np.zeros(n), rv1=v + rng.normal(0, 1.5, n), rv1_err=np.full(n, 1.5), ok1=[True] * n,
               rv2=np.full(n, np.nan), rv2_err=np.full(n, np.nan), ok2=[False] * n)).write(rvc / f"{SID}_single.ecsv",
                                                                                          overwrite=True)
    return dict(a12=a12, s=s, ltte_s=J.ltte_semi_amplitude_s(a12, p["i"], p["e"], p["w"]), a0=PLX * abs(s) * a12)


def run_args(root, repo, *extra):
    root = Path(root)
    return ["scripts/20_joint_search.py", str(root / "atl"), "--catalog", str(Path(repo) / "tests" / "data" / "tebc_sample.csv"),
            "--refit", str(root / "refit_graded.csv"), "--dr4-xmatch", str(root / "dr4_xmatch.ecsv"),
            "--dr3-xmatch", str(root / "dr3_xmatch.ecsv"),
            "--astrometry", str(root / "data" / "tebc" / "mirror" / "epoch_astrometry.parquet"),
            "--tess-cache", str(root / "cache" / "tess"), "--rv-cache", str(root / "cache" / "dr4_epoch_rvs"),
            "--workers", "1", *extra]


# ------------------------------------------------------------------ conventions

def test_signs_and_conventions():
    """The line of sight agrees with step 13's light-time shape, the RV is its time derivative, and the
    Thiele-Innes constants go back to the same elements through tertiary_vetting.campbell."""
    from ebatlas.tertiary_vetting import campbell
    from ebatlas.triples import ltte_shape
    P, tp, e, w, i, O = 400.0, 120.0, 0.4, 1.3, 1.0, 2.2
    t = np.linspace(0, 1200, 500)
    A, B, F, G, C, H = J.thiele_innes_unit(w, O, i)
    X, Y, Xd, Yd = J.orbit_shapes(t, P, tp, e, derivative=True)
    z = C * X + H * Y
    ref = math.sin(i) * ltte_shape(t, P, tp, e, w)                  # differs by a constant (e sin w sin i)
    assert np.std(z - ref) < 1e-9
    dz = np.gradient(z, t)
    assert np.max(np.abs(dz[2:-2] - (C * Xd + H * Yd)[2:-2])) < 1e-4
    a, ii, ww, OO = campbell(3 * A, 3 * B, 3 * F, 3 * G)
    assert a == pytest.approx(3) and ii == pytest.approx(math.degrees(i))
    assert (ww - math.degrees(w)) % 180 == pytest.approx(0, abs=1e-6) or (ww - math.degrees(w)) % 180 == pytest.approx(180, abs=1e-6)
    assert (OO - math.degrees(O)) % 180 == pytest.approx(0, abs=1e-6)
    # Kepler: 1 Msun, 365.25 d -> 1 au
    assert float(J.a_out_au(365.25, 1.0)) == pytest.approx(1.0, rel=1e-3)


def test_chi2_tail_and_fap():
    assert 10 ** J.chi2_sf_even(6.0, 2) == pytest.approx(math.exp(-3.0))
    assert 10 ** J.chi2_sf_even(6.0, 4) == pytest.approx(math.exp(-3.0) * 4.0)
    assert J.chi2_sf_even(2000.0, 8) < -400                         # no underflow
    assert J.log10_fap(60.0, 8, 1000) == pytest.approx(J.chi2_sf_even(60.0, 8) + 3, abs=1e-6)   # N p << 1
    p = 10 ** J.chi2_sf_even(30.0, 8)
    assert 10 ** J.log10_fap(30.0, 8, 1000) == pytest.approx(1 - (1 - p) ** 1000, rel=1e-6)
    assert J.log10_fap(0.0, 8, 1000) == 0.0


def _sim(seed, M3, sig_t, sig_a, rv=False):
    rng = np.random.default_rng(seed)
    P1, t0 = 1.7, 1500.0
    starts = np.sort(rng.choice(np.arange(1325, 3600, 27.4), 10, replace=False))
    tt = np.concatenate([np.arange(s, s + 25, P1) for s in starts])
    sector = np.concatenate([np.full(len(np.arange(s, s + 25, P1)), k) for k, s in enumerate(starts)])
    ta = np.sort(rng.uniform(-160, 1865, 45)); psi = rng.uniform(0, 2 * np.pi, 45); fal = rng.uniform(-1, 1, 45)
    tr = np.sort(rng.uniform(-160, 1865, 30)) if rv else None
    p = dict(P=320.0, e=0.15, w=1.0, tp=900.0, i=math.radians(70), Omega=2.0, M12=0.55, M3=M3, beta=0.0)
    timing, obs, rvd = J.simulate(tt, ta, psi, fal, tr, P1, t0, p, parallax=35.0, sig_t_s=sig_t, sig_ast=sig_a, seed=seed)
    timing["sector"] = sector
    return J.make_blocks(timing, obs, rvd, P1, t0), P1


def test_joint_periodogram_finds_what_neither_data_set_finds_alone():
    """A brown-dwarf-mass companion of a nearby M-dwarf pair: TESS eclipse times and Gaia astrometry
    each give a false-alarm probability near 0.1 at the true period, together below 1e-3."""
    blocks, P1 = _sim(2, 0.04, 50.0, 1.6)
    r = J.search(blocks, 5 * P1, 3000.0)
    pk = r["peaks"][0]
    assert abs(pk["refined"]["P"] / 320 - 1) < 0.03
    assert pk["log10_fap"] < -3
    assert pk["log10_fap_alone"]["timing"] > -2 and pk["log10_fap_alone"]["astrometry"] > -2
    # pure noise: nothing
    blocks, P1 = _sim(2, 1e-6, 50.0, 1.6)
    assert J.search(blocks, 5 * P1, 3000.0)["peaks"][0]["log10_fap"] > -2
    fap, n = J.null_fap(blocks, 5 * P1, 3000.0, J.base_scales(blocks), n=10)
    assert fap > 0.05


def test_full_fit_recovers_the_triple_and_its_node():
    """Eclipse times, astrometry and the EB's own RVs: P, e, i, M3 recovered, the node over the full
    circle (the line of sight decides it), and rv_kappa ~ +1 (the RVs are the EB's)."""
    rng = np.random.default_rng(1)
    P1, t0 = 2.3, 1500.0
    starts = np.sort(rng.choice(np.arange(1325, 3600, 27.4), 14, replace=False))
    tt = np.concatenate([np.arange(s, s + 25, P1) for s in starts])
    ta = np.sort(rng.uniform(-160, 1865, 60)); psi = rng.uniform(0, 2 * np.pi, 60); fal = rng.uniform(-1, 1, 60)
    tr = np.sort(rng.uniform(-160, 1865, 30))
    p = dict(P=430.0, e=0.3, w=math.radians(70), tp=1100.0, i=math.radians(55), Omega=math.radians(220), M12=1.0, M3=0.35,
             beta=0.02)
    timing, obs, rv = J.simulate(tt, ta, psi, fal, tr, P1, t0, p, parallax=25.0, sig_t_s=25.0, sig_ast=0.25, sig_rv=2.0)
    blocks = J.make_blocks(timing, obs, rv, P1, t0)
    pk = J.search(blocks, 5 * P1, 3000.0)["peaks"][0]["refined"]
    model = J.JointModel(blocks, 1.0, 0.1, P_range=(pk["P"] / 1.3, pk["P"] * 1.3), P1=P1)
    starts = J.starts_from_peak(model, pk, parallax=J.five_parameter_parallax(blocks))
    row, der, post, best = J.fit(model, starts, n_walkers=24, n_steps=500)
    assert row["P"] == pytest.approx(430, abs=2)
    assert row["e"] == pytest.approx(0.3, abs=0.06)
    assert row["i_deg"] == pytest.approx(55, abs=3)
    assert row["M3"] == pytest.approx(0.35, rel=0.15)
    assert abs((row["Omega_deg"] - 220 + 180) % 360 - 180) < 6 and row["node_resolved_frac"] > 0.95
    assert row["rv_kappa"] == pytest.approx(1.0, abs=0.15)
    assert row["dBIC"] > 100 and row["timing_dchi2"] > 100 and row["astrometry_dchi2"] > 100


def test_symmetries_and_light_branches():
    blocks, P1 = _sim(0, 0.3, 20.0, 0.3)
    ast_only = {"astrometry": blocks["astrometry"]}
    th = np.array([math.log10(320), 0.3, 0.2, 0.4, 0.3, 2.0, math.log10(0.2), 0.8, math.log(0.55)])
    m = J.JointModel(ast_only, 0.55, P_range=(200, 500), P1=P1)
    assert m.log_like(th) == pytest.approx(m.log_like(J._flip(th)))       # astrometry cannot tell the line of sight
    m2 = J.JointModel(blocks, 0.55, P_range=(200, 500), P1=P1)
    assert abs(m2.log_like(th) - m2.log_like(J._flip(th))) > 1            # eclipse times can
    p = m.unpack(th)
    M = p["M12"] + p["M3"]
    assert p["beta_A"] == pytest.approx(0.2 * 0.2 / M) and p["beta_B"] == pytest.approx(1.8 * 0.2 / M)
    assert m.branches(p) == (True, True)
    ms = J.JointModel(ast_only, 0.55, P_range=(200, 500), light="ms", P1=P1)
    assert not ms.branches(ms.unpack(th))[1]                               # a faint MS star cannot outshine the pair
    dark = J.JointModel(ast_only, 0.55, P_range=(200, 500), light="dark", P1=P1)
    assert dark.free.sum() == 8 and dark.full(dark.reduce(th))[7] == 1.0
    # an unstable configuration has no prior support
    th_bad = th.copy(); th_bad[0] = math.log10(5 * P1)
    m3 = J.JointModel(ast_only, 0.55, P_range=(1, 500), P1=P1)
    assert not np.isfinite(m3.log_prior(th_bad))


# ------------------------------------------------------------------ per-transit astrometry

def _ccd_table(rows):
    """CCD-level epoch astrometry rows (dicts) in the DR4 list layout, as read from the mirror parquet."""
    import pyarrow as pa
    from ebatlas.gaia_mirror import read_parquet
    import tempfile, os
    keys = rows[0].keys()
    tab = pa.table({k: [r[k] for r in rows] for k in keys})
    with tempfile.TemporaryDirectory() as d:
        import pyarrow.parquet as pq
        f = os.path.join(d, "x.parquet")
        pq.write_table(tab, f)
        return read_parquet(f)


def _transit(tid, w, err=0.2, flags=0, blended=False, multipeak=False, gates=None, used=None, psi=30.0, t_days=2500.0):
    return dict(source_id=7, transit_id=tid, obs_time_tcb=[int(t_days * 86400e9) + k * 4_400_000_000 for k in range(10)],
                centroid_pos_al=list(w), centroid_pos_error_al=[err] * 10, scan_pos_angle=[psi] * 10,
                used_by_agis_al=used if used is not None else [False] + [True] * 9,
                ccd_proc_flags=[flags] * 10 if np.isscalar(flags) else list(flags),
                gates=gates if gates is not None else [0] * 10, blended=blended, multipeak=multipeak,
                parallax_factor_al=0.5, obs_time_bary_corr=120e9, ra0=10.0, dec0=20.0)


def test_transit_reduction_cuts_like_the_orbit_catalog():
    from ebatlas.dr4_astrometry import transit_observations
    from ebatlas.ephemeris import gaia_time_to_btjd
    w = np.full(10, 1.0)
    w_out = w.copy(); w_out[4] = 9.0                                   # one CCD 40 sigma off
    rows = [_transit(1, w), _transit(2, w, blended=True), _transit(3, w, multipeak=True),
            _transit(4, w, flags=0x40), _transit(5, w_out), _transit(6, w, used=[False, True, True] + [False] * 7),
            _transit(7, w, blended=None),
            _transit(8, w, flags=[0, 832, 832, 832, 832, 832, 832, 832, 832, 832], gates=[0] + [4] * 9),
            _transit(1, w)]                                                 # a duplicate row of transit 1
    tab = _ccd_table(rows)
    o = transit_observations(tab, k=1.5)
    r = o.meta["reasons"]
    assert r["accepted"] == 2 and r["blended"] == 1 and r["multipeak"] == 1 and r["fewer_than_3_after_flags"] == 2
    assert r["fewer_than_3_agis_af"] == 1 and r["unknown_epoch_flag"] == 1 and sum(r.values()) == 8
    assert o.meta["n_clipped_ccds"] == 1
    assert list(o["transit_id"]) == [1, 5]
    assert np.allclose(o["w"], 1.0)                                         # the outlier CCD was clipped
    assert o["w_err_formal"][0] == pytest.approx(0.2 / 3) and o["w_err"][0] == pytest.approx(1.5 * 0.2 / 3)
    assert o["n_ccd"][1] == 8
    t_mid = 2500.0 + 5 * 4.4 / 86400 + 120 / 86400                          # mean over AF1-AF9 + bary correction
    assert o["btjd"][0] == pytest.approx(gaia_time_to_btjd(t_mid)[0], abs=1e-6)
    # the gate-4 rule (G < 6) accepts the gate-4 flag values
    o4 = transit_observations(tab, gate4=True)
    assert 8 in list(o4["transit_id"])
    # a table without the flag columns: those cuts are skipped and listed
    tab2 = tab.copy(); tab2.remove_columns(["blended", "multipeak", "ccd_proc_flags"])
    o2 = transit_observations(tab2)
    assert set(o2.meta["cuts_skipped"]) >= {"blended", "multipeak", "ccd_proc_flags"}


def test_epoch_astrometry_reader_levels(tmp_path):
    pytest.importorskip("pyarrow")
    from ebatlas.dr4_astrometry import EpochAstrometry, epoch_error_scale
    info = make_env(tmp_path)
    ast = EpochAstrometry(tmp_path / "data" / "tebc" / "mirror" / "epoch_astrometry.parquet")
    o = ast.obs(SID)
    assert 50 <= len(o) <= 57 and "btjd" in o.colnames
    assert ast.reasons["blended"] == 3 and ast.reasons["fewer_than_3_after_flags"] == 1
    assert ast.gmag(SID) == pytest.approx(11.5)
    assert any("one along-scan position per transit" in x for x in ast.summary())
    ccd = EpochAstrometry(tmp_path / "data" / "tebc" / "mirror" / "epoch_astrometry.parquet", level="ccd").obs(SID)
    assert len(ccd) == 60 * 9
    k, note = epoch_error_scale(11.5, 0.9)
    assert k >= 1.0 and ("gaiamock" in note or "k = 1" in note)


# ------------------------------------------------------------------ the script

def test_script_20_end_to_end(tmp_path):
    """Search and fit on two EBs in the pipeline's layouts: one with a third body seen in all three data
    sets (found, fitted, the orbit recovered), one without (not a candidate); a rerun does nothing new."""
    pytest.importorskip("pyarrow")
    info = make_env(tmp_path)
    run = lambda *extra: subprocess.run([sys.executable, *run_args(tmp_path, ROOT, *extra)], capture_output=True,
                                        text=True, cwd=ROOT)
    r = run("--steps", "300", "--walkers", "20", "--n-null", "20")
    assert r.returncode == 0, r.stderr[-3000:]
    out = tmp_path / "atl" / "joint"
    pg = Table.read(out / "periodogram.csv", format="ascii.csv")
    by = {str(x["eb_id"]): x for x in pg}
    assert by[EB]["log10_fap"] < -10 and abs(by[EB]["P"] / 310 - 1) < 0.01
    assert by[EB_NULL]["log10_fap"] > -3
    assert by[EB]["datasets"] == "timing+astrometry+rv" and by[EB_NULL]["datasets"] == "timing+astrometry"
    assert "alias_dJ" in pg.colnames and "gaia_acceleration" in pg.colnames
    fits = Table.read(out / "fits.csv", format="ascii.csv")
    assert list(fits["key"]) == [f"{EB}_pg"]
    f = fits[0]
    assert f["model"] == "physical" and str(f["converged"]) in ("True", "False")
    assert "astrometry" in str(f["model_basis"]) and "timing" in str(f["model_basis"])
    assert f["P"] == pytest.approx(310, abs=2) and f["i_deg"] == pytest.approx(60, abs=4)
    assert f["M3"] == pytest.approx(0.5, rel=0.25) and f["ltte_s"] == pytest.approx(info["ltte_s"], rel=0.05)
    assert f["a0_mas"] == pytest.approx(info["a0"], rel=0.1)
    assert abs((f["Omega_deg"] - 200 + 180) % 360 - 180) < 8
    for p in (f"pages/{EB}_pg.png", f"pages/{EB}_pg_posterior.png", f"chains/{EB}_pg.npz", f"periodograms/{EB}.npz",
              f"timings/{EB}_eclipse_timings.csv", "figures/fap_vs_gmag.png", "figures/m3_vs_p2.pdf", "joint_report.md"):
        assert (out / p).exists(), p
    rep = (out / "joint_report.md").read_text()
    assert "Candidates (fitted tiers): 1 EBs" in rep and "flagged blended: 6" in rep
    assert fits[0]["tier"] == "A" and "| A | two or more data sets" in rep
    r = run("--steps", "300", "--walkers", "20", "--n-null", "20")
    assert r.returncode == 0, r.stderr[-3000:]
    assert "search: 0 EBs to do" in r.stdout and "fits: 0 to do" in r.stdout


def test_peak_flags_and_tiers():
    """Low harmonics of P1 only (the rule before Dec 14 flagged most compact orbits); tiers from each data
    set's own false-alarm probability."""
    from ebatlas.joint_tasks import peak_flags, tier
    P1 = 1.1
    assert "p1_harmonic" in peak_flags(6 * P1 * 1.002, P1, "timing", 4000)
    assert "p1_harmonic" not in peak_flags(6 * P1 * 1.01, P1, "timing", 4000)
    k = np.linspace(10.2, 50, 4001)
    frac = np.mean(["p1_harmonic" in peak_flags(x * P1, P1, "timing", 4000) for x in k])
    assert frac == 0                                          # n > 10: never
    assert "e_grid_edge" in peak_flags(300, P1, "timing", 4000, e=0.8)
    assert "longer_than_data" in peak_flags(5000, P1, "timing", 4000)
    assert "gaia_scan_alias" in peak_flags(365.25, P1, "astrometry", 4000)
    assert "gaia_scan_alias" not in peak_flags(365.25, P1, "timing", 4000)
    assert tier(dict(log10_fap_timing=-40, log10_fap_astrometry=-2.0, log10_fap_rv=np.nan)) == "A"
    assert tier(dict(log10_fap_timing=-40, log10_fap_astrometry=-0.5, log10_fap_rv=0.0)) == "T"
    assert tier(dict(log10_fap_timing=-0.2, log10_fap_astrometry=-8, log10_fap_rv="nan")) == "B"
    assert tier(dict(log10_fap_timing=-1.0, log10_fap_astrometry=-1.0, log10_fap_rv=-1.0, dominant="rv")) == "B"


def test_mean_longitude_keeps_the_orbit():
    """The sampled mean longitude gives the same periastron time as before for any e and w, and the flip move
    keeps the periastron time."""
    blocks, P1 = _sim(0, 0.3, 20.0, 0.3)
    m = J.JointModel(blocks, 0.55, P_range=(200, 500), P1=P1)
    for a, b in ((0.3, 0.2), (-0.4, 0.1), (1e-3, -2e-3)):
        w = math.atan2(b, a)
        th = np.array([math.log10(320), a, b, 0.4 + w / (2 * np.pi), 0.3, 2.0, math.log10(0.2), 0.8, math.log(0.55)])
        p, q = m.unpack(th), m.unpack(J._flip(th))
        assert p["tp"] == pytest.approx(m.t_ref - 0.4 * 320)
        assert (q["tp"] - p["tp"]) / 320 == pytest.approx(round((q["tp"] - p["tp"]) / 320), abs=1e-9)


def _sim_one(label):
    """The 430-d triple of the full-fit test seen by one data set only (the other made uninformative)."""
    rng = np.random.default_rng(1)
    P1, t0 = 2.3, 1500.0
    starts = np.sort(rng.choice(np.arange(1325, 3600, 27.4), 14, replace=False))
    tt = np.concatenate([np.arange(s, s + 25, P1) for s in starts])
    ta = np.sort(rng.uniform(-160, 1865, 60)); psi = rng.uniform(0, 2 * np.pi, 60); fal = rng.uniform(-1, 1, 60)
    p = dict(P=430.0, e=0.3, w=math.radians(70), tp=1100.0, i=math.radians(55), Omega=math.radians(220), M12=1.0, M3=0.35,
             beta=0.02)
    plx, sig_t = (0.5, 25.0) if label == "timing" else (25.0, 2000.0)
    timing, obs, _ = J.simulate(tt, ta, psi, fal, None, P1, t0, p, parallax=plx, sig_t_s=sig_t, sig_ast=0.25)
    blocks = J.make_blocks(timing, obs, None, P1, t0)
    M = p["M12"] + p["M3"]
    a12 = float(J.a_out_au(430, M)) * p["M3"] / M
    true = dict(ltte_s=J.ltte_semi_amplitude_s(a12, p["i"], p["e"], p["w"]), a0_mas=plx * (1 - 0.02 * M / 0.35) * a12)
    return blocks, true


@pytest.mark.parametrize("label", ["timing", "astrometry"])
def test_kepler_model_fits_what_one_data_set_measures(label):
    """One data set sees the orbit: the Keplerian model with free amplitudes recovers P, e and what that
    data set measures (light-time amplitude; or a0, i and the node mod 180), converges, and blanks the
    quantities of the data set without the signal."""
    from ebatlas.joint_tasks import window_factor
    blocks, true = _sim_one(label)
    pk = J.search(blocks, 5 * 2.3, 3000.0)["peaks"][0]["refined"]
    t_lo, t_hi = J.time_span(blocks)
    fac = window_factor(pk["P"], t_hi - t_lo)
    assert 1.01 <= fac < 1.3
    m = J.KeplerModel(blocks, 1.0, P_range=(pk["P"] / fac, pk["P"] * fac))
    row, der, post, best = J.fit_kepler(m, J.kepler_starts(m, pk), n_walkers=32, n_steps=2500)
    assert row["model"] == "kepler" and row["converged"] and row["dBIC"] > 30
    assert row["dBIC"] > row["dBIC_all"]                       # the no-signal data sets' amplitudes not counted
    assert not row["e_at_limit"] and row["max_group_share"] < J.GROUP_SHARE_FLAG
    assert row["P"] == pytest.approx(430, rel=0.01)
    assert row["e"] == pytest.approx(0.3, abs=0.07)
    if label == "timing":
        assert row["ltte_s"] == pytest.approx(true["ltte_s"], rel=0.1)
        assert np.isnan(row["a0_mas"]) and np.isnan(row["M3_dark"])
    else:
        assert row["a0_mas"] == pytest.approx(true["a0_mas"], rel=0.1)
        assert row["i_deg"] == pytest.approx(55, abs=6)
        assert abs((row["node_mod180_deg"] - 40 + 90) % 180 - 90) < 6
        assert np.isnan(row["ltte_s"])


def test_luminous_companion_prior_and_prior_dominated():
    """'ms': a companion above 1.6 Msun shines (beta has a floor), one below 1.2 Msun may be dark, and the
    floor and the log prior change smoothly in between (no step for posteriors to pile against);
    'ms-upper' keeps the old upper bound only. A posterior as wide as the prior is reported as
    prior-dominated."""
    blocks, P1 = _sim(0, 0.3, 20.0, 0.3)
    ms = J.JointModel(blocks, 1.0, P_range=(200, 500), P1=P1, light="ms")
    up = J.JointModel(blocks, 1.0, P_range=(200, 500), P1=P1, light="ms-upper")
    assert ms.beta_bounds(1.0, 0.5)[0] == 0.0
    lo, hi = ms.beta_bounds(1.0, 3.0)
    assert 0.5 < lo < hi and lo == pytest.approx(J.ms_light_fraction(1.0, 3.0, lum_scale=1 / J.LUM_FACTOR))
    assert up.beta_bounds(1.0, 3.0) == (0.0, pytest.approx(hi))
    assert ms.beta_bounds(1.0, 1.19)[0] == 0.0 and ms.beta_bounds(1.0, 1.4)[0] > 0
    m3 = np.linspace(1.0, 2.0, 2001)
    floor = np.array([ms.beta_bounds(1.0, m)[0] for m in m3])
    hi_ = np.array([ms.beta_bounds(1.0, m)[1] for m in m3])
    assert np.all(floor <= hi_) and np.max(np.abs(np.diff(floor))) < 0.005      # continuous: no jump at any M3
    # the log prior along M3 (beta mid-range): smooth, except a factor 2 where the other light branch's beta
    # enters or leaves the allowed range (the two-branch mapping beta -> u, there before and unchanged)
    lp, nb = [], []
    for m in m3:
        lo_, hi2 = ms.beta_bounds(1.0, m)
        beta = 0.5 * (lo_ + hi2)
        u = abs(1 - beta * (1.0 + m) / m)
        lp.append(ms.log_prior(np.array([math.log10(320), 0.1, 0.1, 0.4, 0.3, 2.0, math.log10(m), u, 0.0])))
        nb.append(sum(ms.branches(dict(M12=1.0, M3=m, beta_A=(1 - u) * m / (1 + m), beta_B=(1 + u) * m / (1 + m)))))
    lp, nb = np.array(lp), np.array(nb)
    assert np.all(np.isfinite(lp))
    same = nb[1:] == nb[:-1]
    assert np.max(np.abs(np.diff(lp))[same]) < 0.05
    assert np.allclose(np.abs(np.diff(lp))[~same], math.log(2), atol=0.05)
    # a heavy dark companion is outside the 'ms' prior, inside 'ms-upper'
    th = np.array([math.log10(320), 0.3, 0.2, 0.4, 0.3, 2.0, math.log10(3.0), 1.0, math.log(1.0)])  # u = 1: beta = 0
    assert not np.isfinite(ms.log_prior(th)) and np.isfinite(up.log_prior(th))
    rng = np.random.default_rng(0)
    post = np.zeros((4000, len(J.PARAMS)))
    post[:, J.PARAMS.index("cos_i")] = rng.uniform(-1, 1, 4000)
    post[:, J.PARAMS.index("log10_M3")] = rng.normal(-0.5, 0.05, 4000)
    assert J.prior_dominated(post) == ["i"]


def test_new_flags_window_and_csv_booleans(tmp_path):
    """Non-blocking flags beyond the Gaia baseline, acceleration solutions and ambiguous aliases; the
    period window; booleans that survive a CSV round trip (they came back as 1.0/0.0 before Dec 15)."""
    import importlib.util
    from ebatlas.joint_tasks import BLOCKING, peak_flags, window_factor
    f = peak_flags(2500, 1.1, "astrometry", 4000, gaia_acceleration=True, alias_dJ=4.0)
    assert {"beyond_gaia_baseline", "gaia_acceleration", "alias_ambiguous"} <= set(f)
    assert not set(f) & set(BLOCKING)
    assert peak_flags(800, 1.1, "astrometry", 4000, alias_dJ=3000.0) == []
    assert peak_flags(800, 1.1, "astrometry", 4000) == []                   # no distinct second peak
    assert window_factor(300, 3000) == pytest.approx(1.15)
    assert window_factor(1000, 3000) == pytest.approx(1.3)
    assert window_factor(30, 3000) == pytest.approx(1.015)
    assert window_factor(1, 3000) == pytest.approx(1.01)
    spec = importlib.util.spec_from_file_location("s20", ROOT / "scripts" / "20_joint_search.py")
    s20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s20)
    s20.write_rows([dict(a=True, x=1.0), dict(a=np.bool_(False), x=2.0)], tmp_path / "r.csv")
    back = s20.read_rows(tmp_path / "r.csv")
    assert [s20._true(r["a"]) for r in back] == [True, False]
    assert s20._true(1.0) and s20._true("1.0") and not s20._true(0.0) and not s20._true("nan")



def _sector_timing(offset_s=0.0, ltte_s=0.0, P2=430.0, seed=3):
    """Eclipse times in 14 TESS-like sectors over ~6 yr, sector labels kept; optionally one sector in
    the middle shifted by offset_s (a systematic or a spot episode) and/or a sinusoidal light-time curve."""
    rng = np.random.default_rng(seed)
    P1, t0 = 2.3, 1500.0
    starts = 1325 + 165.0 * np.arange(14)
    T, sec = [], []
    for j, st in enumerate(starts):
        tt = np.arange(st, st + 25, P1)
        T.append(tt)
        sec.append(np.full(len(tt), j))
    T, sec = np.concatenate(T), np.concatenate(sec)
    E = np.round((T - t0) / P1)
    Tm = t0 + P1 * E + ltte_s / J.DAY_S * np.sin(2 * np.pi * (t0 + P1 * E) / P2) + rng.normal(0, 20.0 / J.DAY_S, len(E))
    Tm[sec == 7] += offset_s / J.DAY_S
    return dict(E=E, T=Tm, err=np.full(len(E), 20.0 / J.DAY_S), kind=np.full(len(E), "primary"), sector=sec), P1, t0


def test_kepler_flags_a_one_sector_signal_and_keeps_a_real_orbit():
    """Real-data pathology (Dec 15, 2026: 427 of 774 Keplerian fits ran to e > 0.85): one TESS sector shifted
    by 70 s (3.5 sigma per eclipse: inside the 5-sigma clip) makes a spiky e ~ 0.9 'orbit' with Delta BIC ~ 30
    that the old counts took as real; most of its Delta chi^2 sits in that sector and its e at the limit, so
    fit_quality does not call it clean. A real 90 s light-time orbit spreads
    its signal over the sectors and is clean."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("s20", ROOT / "scripts" / "20_joint_search.py")
    s20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s20)
    out = {}
    for label, kw in (("shifted_sector", dict(offset_s=70.0)), ("orbit", dict(ltte_s=90.0))):
        timing, P1, t0 = _sector_timing(**kw)
        blocks = J.make_blocks(timing, None, None, P1, t0)
        pk = J.search(blocks, 5 * P1, 3000.0)["peaks"][0]["refined"]
        t_lo, t_hi = J.time_span(blocks)
        from ebatlas.joint_tasks import window_factor
        fac = window_factor(pk["P"], t_hi - t_lo)
        m = J.KeplerModel(blocks, 1.0, P_range=(pk["P"] / fac, pk["P"] * fac))
        row, *_ = J.fit_kepler(m, J.kepler_starts(m, pk), n_walkers=32, n_steps=2000)
        row["status"] = "ok"
        out[label] = (row, s20.fit_quality(row))
    shifted, q_shift = out["shifted_sector"]
    orbit, q_orbit = out["orbit"]
    assert shifted["timing_dchi2"] > 25                         # it does look like a signal
    assert shifted["max_group_share"] > J.GROUP_SHARE_FLAG or shifted["e_at_limit"]
    assert q_shift and ("one_group" in q_shift or "e_at_limit" in q_shift)
    assert orbit["max_group_share"] < 0.3 and not orbit["e_at_limit"]
    assert orbit["P"] == pytest.approx(430, rel=0.02) and q_orbit == []


def test_model_choice_alias_test_and_distinct_peaks(tmp_path):
    """The physical model only when the astrometry and a line-of-sight scale see the orbit; Gaia starts read
    the saved periodogram near Gaia's period; the alias test skips the best peak's own shoulders; the search
    stores peaks at least a peak width apart."""
    import importlib.util
    from ebatlas.joint_tasks import choose_model, dchi2_at
    spec = importlib.util.spec_from_file_location("s20", ROOT / "scripts" / "20_joint_search.py")
    s20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s20)
    assert choose_model(dict(timing=900, astrometry=60, rv=2)) == ("physical", "timing+astrometry")
    assert choose_model(dict(timing=3, astrometry=6000, rv=300)) == ("kepler", "astrometry+rv")       # RVs of unknown star
    assert choose_model(dict(timing=3, astrometry=6000, rv=300), "eb")[0] == "physical"
    assert choose_model(dict(timing=3, astrometry=6000, rv=300), "tertiary")[0] == "physical"
    assert choose_model(dict(timing=900, astrometry=10, rv=400), "eb")[0] == "kepler"                # no astrometry: no i
    assert choose_model(dict(timing=900, astrometry=np.nan, rv=np.nan)) == ("kepler", "timing")
    assert choose_model({}) == ("kepler", "none")
    # a saved periodogram: peak at 500 d in timing and astrometry, nothing at 100 d
    span = 2000.0
    f = np.arange(1 / 3000, 1 / 10, 1 / (5 * span))
    bump = lambda P, h: h * np.exp(-0.5 * ((f - 1 / P) / (0.3 / span)) ** 2)
    np.savez(tmp_path / "TICX.npz", freqs=f, d_timing=bump(500, 400), d_astrometry=bump(500, 80), d_rv=0 * f,
             J=bump(500, 480))
    d = dchi2_at(tmp_path / "TICX.npz", 505.0, span)                          # Gaia's period 1% off: same peak
    assert d["timing"] == pytest.approx(400, rel=0.05) and d["astrometry"] == pytest.approx(80, rel=0.05)
    assert max(dchi2_at(tmp_path / "TICX.npz", 100.0, span).values()) < 1
    assert dchi2_at(tmp_path / "missing.npz", 500.0, span) == {}
    todo = [dict(eb_id="TICX", rv_star="free", start=dict(kind="gaia", P=505.0)),
            dict(eb_id="TICY", rv_star="free", start=dict(kind="periodogram", P=300.0))]
    rows = [dict(eb_id="TICX", span_d=span), dict(eb_id="TICY", span_d=span, dchi2_timing=50.0, dchi2_astrometry=5.0,
                                                   dchi2_rv=np.nan)]
    (tmp_path / "periodograms").mkdir()
    (tmp_path / "TICX.npz").rename(tmp_path / "periodograms" / "TICX.npz")
    s20.assign_models(todo, rows, tmp_path)
    assert [t["model"] for t in todo] == ["physical", "kepler"] and todo[1]["model_basis"] == "timing"
    # alias test: rank 2 is a shoulder of rank 1 (closer than 1/span), rank 3 a distinct peak
    pk = {1: (500.0, 1000.0), 2: (505.0, 990.0), 3: (330.0, 400.0)}
    assert s20.alias_dj(pk, span) == pytest.approx(600.0)
    assert s20.alias_dj({1: (500.0, 50.0), 2: (330.0, 45.0)}, span) == pytest.approx(5.0)
    assert np.isnan(s20.alias_dj({1: (500.0, 50.0), 2: (505.0, 49.0)}, span))
    # the search keeps peaks a peak width apart
    blocks, true = _sim_one("timing")
    res = J.search(blocks, 5 * 2.3, 3000.0)
    fr = [1 / p["P_circ"] for p in res["peaks"]]
    assert all(abs(a - b) >= 1 / res["span"] - 1e-12 for i, a in enumerate(fr) for b in fr[i + 1:])
    # the Keplerian Delta BIC does not depend on the units of the errors (each data set's scale is free)
    m = J.KeplerModel(blocks, 1.0, P_range=(400, 470))
    best, _ = J.optimise(m, J.kepler_starts(m, res["peaks"][0]["refined"]))
    d1 = J.kepler_dbic(m, m.log_like(best, parts=True)[1])
    big = {k: J.Block(b.kind, b.t, b.y, 10 * b.err, b.base, b.psi, b.f_al, b.extra) for k, b in blocks.items()}
    m10 = J.KeplerModel(big, 1.0, P_range=(400, 470))
    assert J.kepler_dbic(m10, m10.log_like(best, parts=True)[1]) == pytest.approx(d1, rel=1e-6) and d1 > 30
    # fit_quality: one definition
    good = dict(model="physical", converged="True", dBIC=50.0, e=0.3, M3=0.8, prior_dominated="nan")
    assert s20.fit_quality(good) == []
    assert s20.fit_quality(dict(good, prior_dominated="i;M3")) == ["M3_prior"]
    assert s20.fit_quality(dict(good, converged=1.0, M3=6.0)) == ["M3>=5"]
    assert set(s20.fit_quality(dict(model="kepler", converged="False", dBIC=float("nan"), e=0.93, e_at_limit="True",
                                    max_group_share=0.8, timing_dchi2=30.0))) == {"not_converged", "dBIC<=10",
                                                                                  "e_at_limit", "one_group"}
    assert s20._txt(float("nan")) == "" and s20._txt("i") == "i"


def test_joint_vetting_samples_and_kept_marks(tmp_path):
    """scripts/joint_vetting.py: each sample holds the right fits (an EB whose only Gaia sign is a fit started
    at Gaia's orbit is not 'new'), the sheet is written in order, and marks survive a rerun, also for a fit
    that has left the sample."""
    import csv
    import importlib.util
    import subprocess
    import sys
    spec = importlib.util.spec_from_file_location("s20", ROOT / "scripts" / "20_joint_search.py")
    s20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s20)
    joint = tmp_path / "atlas" / "tebc" / "joint"
    joint.mkdir(parents=True)
    ok = dict(status="ok", model="physical", converged=True, dBIC=100.0, e=0.3, M3=0.8, prior_dominated="",
              timing_dchi2=500.0, astrometry_dchi2=80.0, rv_dchi2=np.nan, P_lo=1.0, P_hi=2.0)
    fits = [dict(ok, key="TIC1.01_pg", eb_id="TIC1.01", start="periodogram", P=400.0),          # new
            dict(ok, key="TIC2.01_pg", eb_id="TIC2.01", start="periodogram", P=402.0),          # agrees with Gaia (400)
            dict(ok, key="TIC3.01_pg", eb_id="TIC3.01", start="periodogram", P=250.0),          # Gaia says 500: disagree
            dict(ok, key="TIC4.01_pg", eb_id="TIC4.01", start="periodogram", P=300.0, converged=False),   # near
            dict(ok, key="TIC5.01_pg", eb_id="TIC5.01", start="periodogram", P=300.0, model="kepler",
                 e=0.93, e_at_limit=True, max_group_share=0.2),                                   # not clean
            dict(ok, key="TIC6.01_gaia", eb_id="TIC6.01", start="gaia", P=900.0, model="kepler", max_group_share=0.2)]
    rows = [dict(eb_id="TIC1.01", gaia_P2=np.nan, flags=""), dict(eb_id="TIC2.01", gaia_P2=400.0, flags=""),
            dict(eb_id="TIC3.01", gaia_P2=500.0, flags="alias_ambiguous"), dict(eb_id="TIC4.01", gaia_P2=np.nan, flags=""),
            dict(eb_id="TIC5.01", gaia_P2=np.nan, flags=""), dict(eb_id="TIC6.01", gaia_P2=np.nan, flags="")]
    s20.write_rows(fits, joint / "fits.csv")
    s20.write_rows(rows, joint / "periodogram.csv")
    run = lambda *x: subprocess.run([sys.executable, str(ROOT / "scripts" / "joint_vetting.py"), *x], cwd=tmp_path,
                                    capture_output=True, text=True, check=True).stdout
    listing = {l.split()[0]: int(l.split()[1]) for l in run("--list").splitlines()}
    assert listing == dict(new=1, disagree=1, gaia=2, near=1, clean=4)
    run("--sample", "gaia")
    sheet = tmp_path / "vetting" / "tebc" / "joint_gaia_dom.csv"
    got = list(csv.DictReader(open(sheet)))
    assert [r["key"] for r in got] == ["TIC2.01_pg", "TIC6.01_gaia"] and [r["n"] for r in got] == ["1", "2"]
    got[0]["verdict"], got[1]["notes"] = "good", "arc only"
    got.append(dict(got[0], key="TIC9.01_pg", verdict="bad"))
    with open(sheet, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(got[0])); w.writeheader(); w.writerows(got)
    run("--sample", "gaia"); run("--sample", "gaia")
    again = {r["key"]: r for r in csv.DictReader(open(sheet))}
    assert again["TIC2.01_pg"]["verdict"] == "good" and again["TIC6.01_gaia"]["notes"] == "arc only"
    assert again["TIC9.01_pg"]["verdict"] == "bad" and again["TIC9.01_pg"]["sample"] == "gaia (no longer in sample)"


def test_joint_vetting_summary_dispositions(tmp_path):
    """scripts/joint_vetting_summary.py: one disposition per EB from the sheets (the best-judged fit, a
    periodogram start before a Gaia start), the evidence behind good fits (physical model or eclipse times at
    Gaia's period: tess+gaia; Gaia data only; eclipse times only), CBTS counting as agreeing with Gaia, the
    report and the figures."""
    import csv
    import subprocess
    import sys
    import importlib.util
    spec = importlib.util.spec_from_file_location("s20", ROOT / "scripts" / "20_joint_search.py")
    s20 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s20)
    joint = tmp_path / "atlas" / "tebc" / "joint"
    joint.mkdir(parents=True)
    vdir = tmp_path / "vetting" / "tebc"
    vdir.mkdir(parents=True)
    base = dict(status="ok", converged=True, dBIC=100.0, e=0.3, M3=0.8, M3_lo=0.7, M3_hi=0.9, P1=2.0, P_lo=1.0, P_hi=2.0)
    fits = [dict(base, key="TIC1.01_pg", eb_id="TIC1.01", start="periodogram", P=400.0, model="physical",
                 model_basis="timing+astrometry"),                                  # good, new, tess+gaia
            dict(base, key="TIC2.01_pg", eb_id="TIC2.01", start="periodogram", P=300.0, model="kepler",
                 model_basis="timing"),                                             # good, new, tess
            dict(base, key="TIC3.01_pg", eb_id="TIC3.01", start="periodogram", P=1500.0, model="kepler",
                 model_basis="timing"),                                             # good + CBTS: tess+gaia, known
            dict(base, key="TIC4.01_pg", eb_id="TIC4.01", start="periodogram", P=500.0, model="kepler",
                 model_basis="astrometry"),                                         # bad
            dict(base, key="TIC4.01_gaia", eb_id="TIC4.01", start="gaia", P=800.0, model="kepler",
                 model_basis="astrometry"),                                         # good: the EB's disposition
            dict(base, key="TIC5.01_pg", eb_id="TIC5.01", start="periodogram", P=200.0, model="kepler",
                 model_basis="astrometry")]                                         # unsure
    rows = [dict(eb_id="TIC1.01", gaia_P2=np.nan, flags=""), dict(eb_id="TIC2.01", gaia_P2=np.nan, flags=""),
            dict(eb_id="TIC3.01", gaia_P2=2400.0, flags=""), dict(eb_id="TIC4.01", gaia_P2=800.0, flags=""),
            dict(eb_id="TIC5.01", gaia_P2=np.nan, flags="alias_ambiguous")]
    s20.write_rows(fits, joint / "fits.csv")
    s20.write_rows(rows, joint / "periodogram.csv")
    sheets = dict(new=[("TIC1.01_pg", "good", ""), ("TIC2.01_pg", "good", ""), ("TIC5.01_pg", "unsure", "")],
                  disagree=[("TIC3.01_pg", "Good", "CBTS"), ("TIC4.01_pg", "bad", "")],
                  gaia=[("TIC4.01_gaia", "good", "")])
    for s, marks in sheets.items():
        with open(vdir / f"joint_{s}_dom.csv", "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(["key", "verdict", "notes"]); w.writerows(marks)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "joint_vetting_summary.py")], cwd=tmp_path, check=True,
                   capture_output=True, text=True)
    d = {r["eb_id"]: r for r in csv.DictReader(open(vdir / "joint_dispositions_dom.csv"))}
    assert (d["TIC1.01"]["verdict"], d["TIC1.01"]["evidence"], d["TIC1.01"]["known"]) == ("good", "tess+gaia", "False")
    assert (d["TIC2.01"]["evidence"], d["TIC2.01"]["known"]) == ("tess", "False")
    assert (d["TIC3.01"]["evidence"], d["TIC3.01"]["known"]) == ("tess+gaia", "True")
    assert (d["TIC4.01"]["key"], d["TIC4.01"]["verdict"], d["TIC4.01"]["evidence"]) == ("TIC4.01_gaia", "good", "gaia")
    assert (d["TIC5.01"]["verdict"], d["TIC5.01"]["evidence"]) == ("unsure", "")
    rep = (vdir / "joint_vetting_report.md").read_text()
    assert "| good, tess+gaia | 2 | 1 | 1 |" in rep and "| bad (rejected) | 0 |" in rep and "1 fits noted CBTS" in rep
    assert (joint / "figures" / "vetted_p1_p2_nobad.png").exists() and (joint / "figures" / "vetted_gaia_p2_good.pdf").exists()


def test_joint_vetting_summary_masses_and_mutual_inclinations():
    """Mass classes (SB2 RVs, pinned by RVs of a known star, assumed, in tension with the prior) and one
    mutual inclination per EB: step 20's for good fits, else step 18's by method order, none for EBs judged bad."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("jvs", ROOT / "scripts" / "joint_vetting_summary.py")
    jvs = importlib.util.module_from_spec(spec); spec.loader.exec_module(jvs)
    base = dict(model="physical", prior_dominated="", M3=1.0, M12=1.5, M12_lo=1.45, M12_hi=1.55, m12_prior=1.6)
    assert jvs.mass_class(dict(base, m12_source="Gaia inner SB2", m12_prior=1.5)) == "sb2"
    assert jvs.mass_class(dict(base, m12_source="Teff guess", rv_star="tertiary")) == "dynamical"
    assert jvs.mass_class(dict(base, m12_source="Teff guess", rv_star="free")) == "assumed"      # no velocity scale
    assert jvs.mass_class(dict(base, m12_source="Teff guess", rv_star="tertiary", M12_lo=1.0, M12_hi=2.2)) == "assumed"
    assert jvs.mass_class(dict(base, m12_source="Teff guess", rv_star="eb", M12=0.11, M12_lo=0.10, M12_hi=0.12)) == "tension"
    assert jvs.mass_class(dict(base, prior_dominated="i;M3", m12_source="Gaia inner SB2")) == ""
    assert jvs.mass_class(dict(base, model="kepler")) == ""
    d = [dict(eb_id="A", verdict="good", i_m_deg=12.0, i_m_lo_deg=8.0, i_m_hi_deg=16.0, P2_d=500.0),
         dict(eb_id="B", verdict="bad", i_m_deg=np.nan, i_m_lo_deg=np.nan, i_m_hi_deg=np.nan, P2_d=300.0),
         dict(eb_id="C", verdict="unsure", i_m_deg=np.nan, i_m_lo_deg=np.nan, i_m_hi_deg=np.nan, P2_d=900.0)]
    s18 = [dict(eb_id="A", method="epoch_fit", i_m_deg=30.0, i_m_lo=25.0, i_m_hi=35.0, P2=500.0, physical="True"),
           dict(eb_id="B", method="multiple", i_m_deg=5.0, i_m_lo=5.0, i_m_hi=5.0, P2=300.0, physical="True"),
           dict(eb_id="C", method="epoch_fit", i_m_deg=50.0, i_m_lo=40.0, i_m_hi=60.0, P2=900.0, physical="True"),
           dict(eb_id="C", method="multiple", i_m_deg=20.0, i_m_lo=20.0, i_m_hi=20.0, P2=900.0, physical="True"),
           dict(eb_id="D", method="gaia_pair", i_m_deg=7.0, i_m_lo=4.0, i_m_hi=10.0, P2=131.0, physical="True"),
           dict(eb_id="E", method="epoch_fit", i_m_deg=40.0, i_m_lo=30.0, i_m_hi=50.0, P2=700.0, physical="False")]
    m = {r["eb_id"]: r for r in jvs.mutual_inclinations(d, s18)}
    assert set(m) == {"A", "C", "D"}
    assert (m["A"]["source"], m["A"]["i_m_deg"], m["A"]["step18_i_m_deg"]) == ("step 20", 12.0, 30.0)
    assert (m["C"]["method"], m["C"]["i_m_deg"], m["C"]["verdict"]) == ("multiple", 20.0, "unsure")
    assert m["D"]["verdict"] == "not vetted"
    assert jvs.mass_class(dict(base, M12=np.nan)) == ""                  # no M12 written: no class, no NaN axis limits
