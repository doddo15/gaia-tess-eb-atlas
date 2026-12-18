"""scripts/diagnose_rejected.py: why step-20 orbits were rejected (classes from the tables and from the eclipse times)."""
import csv
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from ebatlas.ephemeris import Ephemeris
from ebatlas.synthetic import eb_model

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("diag", ROOT / "scripts" / "diagnose_rejected.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)

P1, T0 = 1.3, 1500.0


def _row(**kw):
    r = dict(key="TIC1.01_periodogram", eb_id="TIC1.01", start="periodogram", model="kepler", P1=1.3, P=300.0, P_lo=290,
             P_hi=310, e=0.2, e_at_limit="False", ltte_s=100.0, ltte_s_lo=90.0, ltte_s_hi=110.0, m12_prior=2.0, M12=np.nan,
             gaia_P2=np.nan, timing_dchi2=500.0, astrometry_dchi2=5.0, rv_dchi2=np.nan, p_window=1.1, dBIC=200.0,
             converged="True", max_group_share=0.1, M3=np.nan, prior_dominated="", timing_scale=2.0, tp=1600.0)
    r.update(kw)
    return {k: str(v) for k, v in r.items()}


def _cls(row, pg=None, tc=None):
    t = D.table_checks(row, pg or {"span_d": "3500", "P": row["P"]})
    return D.classify(t, tc or {})[0]


def test_classes_from_the_tables():
    # Gaia's orbit at the timing period, amplitude above any light-time orbit: a real triple
    assert _cls(_row(P=76.8, gaia_P2=76.5, P1=3.55, ltte_s=900, ltte_s_lo=800, ltte_s_hi=1000)) == "triple_at_gaia_period"
    # strong Gaia signal, period longer than the data
    assert _cls(_row(P=4000, astrometry_dchi2=5000, timing_dchi2=3)) == "long_period_companion"
    # Gaia's period recovered from Gaia's data, eclipse times silent
    assert _cls(_row(P=941, gaia_P2=940, astrometry_dchi2=500, timing_dchi2=3)) == "gaia_orbit_recovered"
    assert _cls(_row(P=2300, gaia_P2=1800, astrometry_dchi2=5000, timing_dchi2=3, P_hi=2400)) == "gaia_period_differs"
    # one data set at the ~100 d pile-up
    assert _cls(_row(P=100.2, astrometry_dchi2=150, timing_dchi2=3)) == "period_pileup"
    # far too large for light time and for the dynamical pull
    assert _cls(_row(P=130.9, P1=3.04, e=0.3, ltte_s=5000, ltte_s_lo=4500, ltte_s_hi=5500)) == "not_light_time_or_dynamics"
    # too large for light time but within reach of the dynamical pull, and stable
    assert _cls(_row(P=90.6, P1=4.15, e=0.31, ltte_s=2000, ltte_s_lo=1800, ltte_s_hi=2200)) == "compact_dynamical_candidate"
    assert _cls(_row(e=0.95, e_at_limit="True")) == "model_wall"
    assert _cls(_row(P=8.0, P1=2.0, e=0.6, timing_dchi2=300)) == "unstable_orbit"
    assert _cls(_row(timing_dchi2=60, dBIC=40)) == "weak_signal"
    assert _cls(_row(dBIC=8)) == "no_detection"
    assert _cls(_row()) == "by_eye"
    # an amplitude only just above the light-time limit within its errors is not 'over'
    t = D.table_checks(_row(P=77, P1=0.77, ltte_s=285, ltte_s_lo=230, ltte_s_hi=340), {"span_d": "3500"})
    assert t["lt_ratio"] > 1 and not t["lt_over"]


def test_physics_helpers():
    assert D.stability_limit(0.0) == pytest.approx(4.9, abs=0.2)           # P2/P1 below ~5 is never stable
    assert D.stability_limit(0.8) > 50
    # beat period: P1 = 0.566219 d against 20-s exposures repeats every ~2.86 d (TIC161287859)
    assert any(abs(b - 2.86) < 0.02 for b in D.beat_periods(0.566219, 20))
    assert D.beat_match(0.566219, 2.85, (20,))
    # dynamical amplitude: (1/2pi) 0.6 P1^2/P2 at e = 0
    assert D.dynamical_max_s(4.0, 80.0, 0.0) == pytest.approx(0.6 / (2 * np.pi) * 16 / 80 * 86400)


def _sectors(n=6, cadence_s=1800.0, starts=(1500, 1530, 1800, 1830, 2200, 2230)):
    t = np.concatenate([np.arange(s, s + 25, cadence_s / 86400) for s in starts[:n]])
    sec = np.concatenate([np.full(len(np.arange(s, s + 25, cadence_s / 86400)), k + 1) for k, s in enumerate(starts[:n])])
    return t, sec


def _timings(signal, eph, t_lc, sec_lc, cadence_s=1800.0, err_s=5.0, seed=2):
    """Eclipse times of every primary and secondary inside the sectors, shifted by signal(T, sector, phase)."""
    from ebatlas.tess import TessLC
    rng = np.random.default_rng(seed)
    out = {k: [] for k in ("E", "T", "err", "kind", "sector")}
    for s in np.unique(sec_lc):
        ts = t_lc[sec_lc == s]
        for kind, c in (("primary", 0.0), ("secondary", 0.5)):
            for E in range(int(np.ceil((ts.min() - eph.t0) / eph.period)), int((ts.max() - eph.t0) / eph.period) + 1):
                T = eph.t0 + eph.period * (E + c)
                if not ts.min() + 0.1 < T < ts.max() - 0.1:
                    continue
                j = np.argmin(np.abs(ts - T))
                phi = ((T - ts[j]) * 86400 / cadence_s + 0.5) % 1.0 - 0.5
                T = T + (signal(T, int(s), phi, kind) + rng.normal(0, err_s)) / 86400
                out["E"].append(E + c); out["T"].append(T); out["err"].append(err_s / 86400)
                out["kind"].append(kind); out["sector"].append(int(s))
    lc = TessLC(t_lc, np.ones_like(t_lc), np.full(t_lc.size, 1e-3), sec_lc, np.full(t_lc.size, cadence_s),
                np.full(t_lc.size, "QLP", dtype=object))
    return {k: np.asarray(v) for k, v in out.items()}, lc


def test_eclipse_time_checks():
    eph = Ephemeris(P1, T0, primary_width=0.06, secondary_phase=0.5, secondary_width=0.06)
    t_lc, sec_lc = _sectors()
    # 1. a bias that follows where the eclipse falls in the 30-min exposure grid
    tim, lc = _timings(lambda T, s, phi, k: 60 * np.sin(2 * np.pi * phi), eph, t_lc, sec_lc)
    tc = D.timing_checks(tim, eph, "detached", 37.0, 0.1, 1600.0, lc)
    assert tc["phase_dchi2"] > 200 and tc["orbit_after_phase_dchi2"] < 25 and tc["phase_cadence_s"] == 1800
    t = D.table_checks(_row(P=37.0, P1=P1), {"span_d": "800"})
    assert D.classify(t, tc)[0] == "cadence_beat"
    # 2. a real light-time orbit: within sectors, primaries and secondaries alike, no exposure-phase bias
    tim, lc = _timings(lambda T, s, phi, k: 80 * np.sin(2 * np.pi * (T - 1600.0) / 37.0), eph, t_lc, sec_lc)
    tc = D.timing_checks(tim, eph, "detached", 37.0, 0.0, 1600.0 - 37.0 / 4, lc)
    assert tc["within_dchi2"] > 200 and not D._sig(tc["phase_dchi2"], tc["phase_dof"])
    assert tc["prim_sec_cos"] > 0.95 and tc["sec_over_prim"] == pytest.approx(1, abs=0.15)
    assert tc["rail_frac"] == 0
    assert D.classify(D.table_checks(_row(P=37.0, P1=P1), {"span_d": "800"}), tc)[0] == "by_eye"
    # 3. offsets between sectors, nothing within them
    offs = {1: 0, 2: 150, 3: -120, 4: 90, 5: -60, 6: 130}
    tim, lc = _timings(lambda T, s, phi, k: offs[s], eph, t_lc, sec_lc)
    tc = D.timing_checks(tim, eph, "detached", 20.0, 0.1, 1600.0, lc)
    assert tc["sector_dchi2"] > 1000 and tc["within_dchi2"] < 25
    assert D.classify(D.table_checks(_row(P=20.0, P1=P1), {"span_d": "800"}), tc)[0] == "sector_offsets"
    # 4. eclipses measured at the edge of the +-0.25-width search window: the ephemeris has drifted
    edge = 0.9 * 0.25 * 0.06 * P1 * 86400
    tim, lc = _timings(lambda T, s, phi, k: edge if s > 2 else 0.0, eph, t_lc, sec_lc, err_s=2.0)
    tc = D.timing_checks(tim, eph, "detached", 600.0, 0.1, 1600.0, lc)
    assert tc["rail_frac"] > 0.5
    assert D.classify(D.table_checks(_row(P=600.0, P1=P1), {"span_d": "800"}), tc)[0] == "ephemeris_drift"


def _write(rows, path):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def test_script_end_to_end(tmp_path):
    from ebatlas.tess import TessLC, save_compact
    eb = "TIC441794509.01"
    atlas, vet = tmp_path / "atlas", tmp_path / "vetting"
    (atlas / "joint").mkdir(parents=True); vet.mkdir()
    fits = [_row(key=f"{eb}_periodogram", eb_id=eb, P=37.0, P1=P1, tp=1600.0, e=0.1),            # rejected, cadence bias
            _row(key="TIC2.01_gaia", eb_id="TIC2.01", start="gaia", P=941, gaia_P2=940, astrometry_dchi2=5000,
                 timing_dchi2=3),                                                                  # bad, Gaia's period
            _row(key="TIC3.01_periodogram", eb_id="TIC3.01"),                                      # good, unflagged
            _row(key="TIC4.01_periodogram", eb_id="TIC4.01", e=0.95, e_at_limit="True")]           # set aside by step 20
    _write(fits, atlas / "joint" / "fits.csv")
    _write([dict(eb_id=r["eb_id"], span_d="3500", P=r["P"]) for r in fits], atlas / "joint" / "periodogram.csv")
    _write([dict(key=f"{eb}_periodogram", verdict="bad", notes=""), dict(key="TIC2.01_gaia", verdict="bad", notes=""),
            dict(key="TIC3.01_periodogram", verdict="good", notes="")], vet / "joint_new_dom.csv")
    # joint_vetting_summary.py's outputs share the name pattern but have no fit key (Dec 17 KeyError)
    _write([dict(eb_id="TIC2.01", verdict="bad", evidence="gaia")], vet / "joint_dispositions_dom.csv")
    _write([dict(eb_id="TIC2.01", i_m_deg="20")], vet / "joint_mutual_inclinations_dom.csv")
    base = [sys.executable, str(ROOT / "scripts" / "diagnose_rejected.py"), "--atlas", str(atlas), "--vetting-dir",
            str(vet), "--out", str(tmp_path / "out")]
    r = subprocess.run(base + ["--tables-only"], capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    got = {x["eb_id"]: x for x in csv.DictReader(open(tmp_path / "out" / "diagnostics.csv"))}
    assert set(got) == {eb, "TIC2.01", "TIC4.01"}                      # the good, unflagged EB is not listed
    assert got["TIC2.01"]["class"] == "gaia_orbit_recovered" and got["TIC4.01"]["class"] == "model_wall"
    txt = (vet / "rejected_diagnostics_report.md").read_text()
    assert "Tables only" in txt and "gaia_orbit_recovered" in txt and "By-eye record" in txt
    # with eclipse times and a light curve: the cadence bias is found and a page drawn
    eph = Ephemeris(P1, T0, primary_width=0.06, secondary_phase=0.5, secondary_width=0.06)
    t_lc, sec_lc = _sectors()
    tim, _ = _timings(lambda T, s, phi, k: 60 * np.sin(2 * np.pi * phi), eph, t_lc, sec_lc)
    (atlas / "tertiary_vetting" / "timings").mkdir(parents=True)
    Table(tim).write(atlas / "tertiary_vetting" / "timings" / f"{eb}_eclipse_timings.csv", format="ascii.csv")
    f = eb_model(eph, t_lc, 0.3, 0.15)
    save_compact(TessLC(t_lc, f, np.full(t_lc.size, 1e-3), sec_lc, np.full(t_lc.size, 1800.0),
                        np.full(t_lc.size, "QLP", dtype=object)), tmp_path / "tess" / "TIC441794509.npz")
    Table({"eb_id": [eb], "status": ["ok"], "refit_grade": ["A"], "refit_period": [P1], "refit_t0": [T0],
           "refit_period_err": [1e-6], "refit_t0_err": [1e-4]}).write(tmp_path / "refit.csv", format="ascii.csv")
    r = subprocess.run(base + ["--catalog", str(ROOT / "tests" / "data" / "tebc_sample.csv"), "--refit",
                               str(tmp_path / "refit.csv"), "--tess-cache", str(tmp_path / "tess")],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr[-3000:]
    got = {x["eb_id"]: x for x in csv.DictReader(open(tmp_path / "out" / "diagnostics.csv"))}
    assert got[eb]["class"] == "cadence_beat", got[eb]
    assert (tmp_path / "out" / "pages" / f"{eb}.png").exists()
    assert "Tables only" not in (vet / "rejected_diagnostics_report.md").read_text()
