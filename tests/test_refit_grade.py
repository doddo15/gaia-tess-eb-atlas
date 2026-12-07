import numpy as np
from astropy.table import Table, vstack

from ebatlas import Ephemeris, btjd_to_gaia_time
from ebatlas.refit_grade import grade_refit, robust_ephemeris
from ebatlas.synthetic import eb_model


def _timings(eb, P, n, scatter_phase, rng, outliers=0):
    E = np.sort(rng.choice(np.arange(0, 3000), n, replace=False))
    T = 1500.0 + P * E + rng.normal(0, scatter_phase * P, n)
    T[:outliers] += 0.2 * P                                         # a few sectors timed on the wrong feature
    return Table({"eb_id": [eb] * n, "E": E, "T": T, "T_err": np.full(n, 5 / 86400)})


def test_grades_and_robust_refit():
    rng = np.random.default_rng(0)
    t = vstack([_timings("good", 1.3, 10, 1e-4, rng), _timings("one_bad", 0.8, 12, 1e-4, rng, outliers=2),
                _timings("scatter", 2.1, 8, 0.08, rng)])
    s = Table({"eb_id": ["good", "one_bad", "scatter", "none"], "status": ["ok"] * 4,
               "refit_period": [1.0] * 4, "refit_period_err": [1.0] * 4, "refit_t0": [0.0] * 4, "refit_t0_err": [1.0] * 4})
    g = {r["eb_id"]: r for r in grade_refit(s, t)}
    assert g["good"]["refit_grade"] == "A" and abs(g["good"]["refit_period"] - 1.3) < 1e-6
    assert g["one_bad"]["refit_grade"] == "A" and g["one_bad"]["n_timings_kept"] == 10   # 2 outliers clipped
    assert abs(g["one_bad"]["refit_period"] - 0.8) < 1e-6
    assert g["scatter"]["refit_grade"] == "C"
    assert g["none"]["refit_grade"] == "-" and g["none"]["refit_period"] == 1.0           # untouched


def test_apply_refit_uses_only_good_grades():
    from ebatlas.catalogs import apply_refit
    cat = Table({"eb_id": ["a", "b"], "period": [1.0, 2.0], "period_err": [1e-5] * 2, "t0_btjd": [100.0, 200.0],
                 "t0_err": [1e-3] * 2, "primary_width": [np.nan] * 2, "secondary_phase": [np.nan] * 2,
                 "secondary_width": [np.nan] * 2})
    ref = Table({"eb_id": ["a", "b"], "status": ["ok", "ok"], "refit_period": [1.0001, 2.0001],
                 "refit_period_err": [1e-7] * 2, "refit_t0": [100.0, 200.0], "refit_t0_err": [1e-4] * 2,
                 "refit_grade": ["A", "C"]})
    out = apply_refit(cat, ref)
    assert list(out["ephem_source"]) == ["refit", "catalog"] and list(out["refit_grade"]) == ["A", ""]


def test_one_wild_point_does_not_set_plot_limits():
    from ebatlas.plotting import atlas_page
    eph = Ephemeris(1.55, 1500.0, primary_width=0.06, secondary_phase=0.5, secondary_width=0.06)
    rng = np.random.default_rng(1)
    bt = np.sort(rng.uniform(-130, 1860, 80))
    f = eb_model(eph, bt, 0.08, 0.03) * (1 + rng.normal(0, 0.003, bt.size))
    f[10] = 0.49                                                    # one wild G point, like TIC287151976
    rows = [("G", x, y) for x, y in zip(bt, f)] + [("RP", x, (0.0 if i == 3 else y)) for i, (x, y) in enumerate(zip(bt, f))]
    tab = Table(rows=[(b, btjd_to_gaia_time([x])[0], x, y * 1e4, 30.0, np.nan, False) for b, x, y in rows],
                names=("band", "time_gaia", "btjd", "flux", "flux_err", "mag", "rejected"))
    tt = np.arange(1490, 1516, 0.007); tf = eb_model(eph, tt, 0.08, 0.03)
    fig = atlas_page(eph, tab, tess=(tt, tf, None))
    lo, hi = fig.axes[0].get_ylim()
    assert lo > 0.85 and hi < 1.05                                  # set by the light curve, not the 0.49 / 0.0 points


def test_refit_diagnostics_flags():
    from ebatlas.refit_diagnostics import clean_core, diagnose, disagreements
    rng = np.random.default_rng(2)
    t = vstack([_timings("good", 1.3, 10, 1e-4, rng), _timings("two", 0.9, 2, 1e-4, rng),
                _timings("narrow", 8.0, 8, 3e-3, rng)])                     # drift ~ width of a narrow eclipse
    s = Table({"eb_id": ["good", "two", "narrow"], "status": ["ok"] * 3, "cat_period": [1.3, 0.9, 8.0],
               "refit_period": [1.0] * 3, "refit_period_err": [1.0] * 3, "refit_t0": [0.0] * 3, "refit_t0_err": [1.0] * 3,
               "primary_width": [0.08, 0.2, 0.01]})
    gr = grade_refit(s, t)
    d = {r["eb_id"]: r for r in diagnose(gr, t)}
    assert d["good"]["grade"] == "A" and d["good"]["flags"] == ""
    assert "two_timings" in d["two"]["flags"] and d["two"]["grade_dof_corr"] == "B?"
    assert "rms>5%width" in d["narrow"]["flags"]                            # passes the orbit-fraction grade...
    assert d["narrow"]["grade"] in ("A", "B")                               # ...but not the eclipse-relative check
    tab = diagnose(gr, t)
    bad, _ = disagreements(tab)
    assert list(tab["eb_id"][bad]) == ["narrow"]
    assert list(tab["eb_id"][clean_core(tab)]) == ["good"]