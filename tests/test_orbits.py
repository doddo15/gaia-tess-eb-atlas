import numpy as np
import pytest
from astropy.table import MaskedColumn, Table

from ebatlas.orbits import (_col, compare_solutions, ecosw_from_secondary, fit_rv, found_columns, mass_function,
                            msini3, rv_shape)

P, T0 = 3.7, 1500.0


def test_mass_formulas():
    m1, m2 = msini3(10.0, 100.0, 100.0)
    assert m1 == pytest.approx(1.036149e-7 * 200 ** 2 * 100 * 10, rel=1e-9) and m1 == pytest.approx(m2)
    m1, m2 = msini3(10.0, 50.0, 100.0)
    assert m1 / m2 == pytest.approx(2.0)                      # heavier star moves less
    assert mass_function(10.0, 100.0) == pytest.approx(1.036149e-7 * 1e6 * 10)


def test_circular_sign_convention():
    # just after primary eclipse the primary comes towards us: RV1 = gamma - K1 sin(2 pi phase)
    assert rv_shape([T0 + 0.25 * P], P, T0)[0] == pytest.approx(-1.0)
    assert rv_shape([T0], P, T0)[0] == pytest.approx(0.0, abs=1e-12)


@pytest.mark.parametrize("e,w", [(0.01, 0.3), (0.3, 1.0), (0.5, -2.0)])
def test_eccentric_shape(e, w):
    # at primary eclipse nu = pi/2 - w, so g = e cos w; tends to the circular curve as e -> 0
    assert rv_shape([T0], P, T0, e, w)[0] == pytest.approx(e * np.cos(w), abs=1e-9)
    t = T0 + np.linspace(0, P, 50)
    assert np.allclose(rv_shape(t, P, T0, 1e-9, w), rv_shape(t, P, T0), atol=1e-6)


def test_secondary_phase_matches_ecosw():
    # secondary eclipse (nu = 3 pi/2 - w) falls where the RV model says, small e
    e, w = 0.02, 0.7
    t = T0 + np.linspace(0, P, 200001)
    # conjunction: primary at its RV zero crossing with the other sign, i.e. nu + w = 3 pi/2
    g = rv_shape(t, P, T0, e, w) - e * np.cos(w)          # cos(nu + w)
    up = np.where((g[:-1] < 0) & (g[1:] >= 0))[0]          # nu + w passes 3 pi/2 going up
    phase = (t[up[0]] - T0) / P
    assert ecosw_from_secondary(phase) == pytest.approx(e * np.cos(w), abs=2e-3)


def _fake(rng, e, w, k1, k2, gamma, n=25, err=1.5):
    t = T0 + rng.uniform(0, 300, n)
    g = rv_shape(t, P, T0, e, w)
    return t, gamma + k1 * g + rng.normal(0, err, n), gamma - k2 * g + rng.normal(0, err, n), np.full(n, err)


def test_fit_sb2_eccentric_recovers_masses():
    rng = np.random.default_rng(1)
    t, v1, v2, s = _fake(rng, 0.25, 1.2, 80.0, 110.0, -12.0)
    f = fit_rv(t, v1, s, P, T0, t2=t, rv2=v2, err2=s)
    assert f["double"] and f["e"] == pytest.approx(0.25, abs=0.03) and f["w"] == pytest.approx(1.2, abs=0.15)
    assert f["k1"] == pytest.approx(80, abs=4 * f["k1_err"]) and f["k2"] == pytest.approx(110, abs=4 * f["k2_err"])
    m1, m2 = msini3(P, 80, 110, 0.25)
    assert f["m1_sin3i"] == pytest.approx(m1, abs=4 * f["m1_sin3i_err"] + 0.02 * m1)
    assert f["q"] == pytest.approx(80 / 110, rel=0.05)
    assert 0.5 < f["chi2_red"] < 2


def test_fit_sb1_circular_fixed():
    rng = np.random.default_rng(2)
    t, v1, _, s = _fake(rng, 0.0, 0.0, 45.0, 0.0, 30.0, n=15)
    f = fit_rv(t, v1, s, P, T0, e=0.0)
    assert not f["double"] and f["e"] == 0
    assert f["k1"] == pytest.approx(45, abs=4 * f["k1_err"]) and f["gamma"] == pytest.approx(30, abs=4 * f["gamma_err"])
    assert f["mass_function"] == pytest.approx(mass_function(P, 45.0), rel=0.15)


def test_fit_inflates_errors_when_underestimated():
    rng = np.random.default_rng(3)
    t, v1, v2, _ = _fake(rng, 0.0, 0.0, 60.0, 70.0, 0.0, err=5.0)
    s = np.full(len(t), 1.0)                                      # quoted 5x too small
    f = fit_rv(t, v1, s, P, T0, t2=t, rv2=v2, err2=s, e=0.0)
    assert f["chi2_red"] > 10 and f["k1_err"] > 0.5               # scaled up by sqrt(chi2_red)


def test_col_names_and_masks():
    t = Table({"source_id": [1, 2], "orbital_period": [2.0, 4.0],
               "semi_amplitude_primary": MaskedColumn([10.0, 0.0], mask=[False, True])})
    assert np.allclose(_col(t, "period"), [2, 4])
    k = _col(t, "k1"); assert k[0] == 10 and np.isnan(k[1])
    assert _col(t, "eccentricity") is None
    f = found_columns(t); assert f["period"] == "orbital_period" and f["k2"] is None


def test_compare_solutions_alias_trust_masses():
    sol = Table({"source_id": [11, 22, 33], "nss_solution_type": ["SB2", "SB1", "EclipsingBinary"],
                 "period": [4.0, 4.02, 2.0], "eccentricity": [0.0, 0.1, 0.0], "arg_periastron": [0.0, 90.0, 0.0],
                 "semi_amplitude_primary": [90.0, 30.0, np.nan], "semi_amplitude_secondary": [100.0, np.nan, np.nan]})
    ebs = Table({"eb_id": ["a", "b", "c"], "dr4_source_id": [11, 22, 33], "tess_period": [4.0, 2.01, 4.0],
                 "tess_secondary_phase": [0.5, 0.5, np.nan],
                 "triage_class": ["consistent", "off_target", "deeper_in_gaia"]})
    c = compare_solutions(sol, ebs, "nss_two_body_orbit")
    r = {x["eb_id"]: x for x in c}
    assert r["a"]["period_match"] and r["a"]["period_alias"] == 1 and r["a"]["trusted"]
    assert r["a"]["m1_sin3i"] == pytest.approx(msini3(4.0, 90, 100)[0])
    assert r["b"]["period_alias"] == 2 and r["b"]["period_match"] and not r["b"]["trusted"]
    assert np.isfinite(r["b"]["mass_function"]) and np.isnan(r["b"]["m1_sin3i"])
    assert r["c"]["period_alias"] == 0.5 and np.isnan(r["c"]["ecosw_tess"])
    assert r["a"]["ecosw_tess"] == pytest.approx(0) and r["b"]["ecosw_gaia"] == pytest.approx(0, abs=1e-12)


# ---- fixes after the first real DR4 run (Dec 9, 2026) ---------------------------------------
def test_fetch_falls_back_when_votable_unparseable(monkeypatch):
    import ebatlas.crossmatch as xm
    from ebatlas.orbits import fetch_orbit_solutions
    calls = []

    def fake(q, output_format="votable", **kw):
        calls.append(output_format)
        if output_format == "votable":
            raise ValueError("None:?:?: E01: Invalid size specifier '50x' for a char field (in field 'original_solution_types')")
        return Table({"source_id": [1], "period": [2.0]})
    monkeypatch.setattr(xm, "_adql", fake)
    t, how = fetch_orbit_solutions([1, 2], "nss_two_body_orbit")
    assert how == "ecsv" and len(t) == 1 and calls == ["votable", "ecsv"]


def test_fetch_failure_is_not_an_empty_table(monkeypatch):
    import ebatlas.crossmatch as xm
    from ebatlas.orbits import fetch_orbit_solutions

    def fake(q, **kw):
        raise ValueError("Table gaiadr4.nope does not exist")
    monkeypatch.setattr(xm, "_adql", fake)
    with pytest.warns(UserWarning):
        t, how = fetch_orbit_solutions([1], "nope")
    assert t is None and "does not exist" in how


def test_host_status_and_period_relation():
    from ebatlas.orbits import host_status, period_relation
    assert host_status("consistent") == "confirmed" and host_status("off_target") == "wrong_star"
    assert host_status("not_covered") == "unknown"
    assert period_relation(1.004, 1.0) == "match" and period_relation(2.0, 2.0) == "match"
    assert period_relation(1.05, 1.0, rel_err=0.02) == "match"          # 3 sigma wider than 1%
    assert period_relation(40.0, 3.0) == "outer" and period_relation(1.3, 1.5) == "other"


def test_rv_targets_keep_unknown_hosts():
    from ebatlas.orbits import rv_targets
    sol = Table({"source_id": [1, 2, 3, 4], "period": [5.0, 5.0, 5.0, 300.0], "semi_amplitude_primary": [40.0] * 4})
    ebs = Table({"eb_id": list("abcd"), "dr4_source_id": [1, 2, 3, 4], "tess_period": [5.0, 5.0, 5.0, 5.0],
                 "tess_secondary_phase": [np.nan] * 4,
                 "triage_class": ["consistent", "not_covered", "off_target", "consistent"]})
    c = compare_solutions(sol, ebs, "rvs_two_body_orbit")
    assert rv_targets(c) == [1, 2]                                      # 3 is off target, 4 is an outer orbit
    assert list(c["period_relation"]) == ["match", "match", "match", "outer"]


def test_iter_tables_accepts_dump_to_file_tuple():
    from ebatlas.datalink import iter_tables
    res = ({"f.xml": [Table({"a": [1]})]}, "out.zip")
    assert [k for k, _ in iter_tables(res)] == ["f.xml"]


def test_inspect_datalink_zip_offline(tmp_path):
    import subprocess, sys, zipfile
    from pathlib import Path
    vot = ('<?xml version="1.0"?><VOTABLE version="1.4" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE>'
           '<FIELD name="source_id" datatype="long"/><FIELD name="rv_flags" datatype="char" arraysize="50x"/>'
           '<FIELD name="rv" datatype="double" unit="km/s"/>'
           '<DATA><TABLEDATA><TR><TD>1</TD><TD>x</TD><TD>3.5</TD></TR></TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>')
    z = tmp_path / "s.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("EPOCH_PARAMETERS_RVS_SINGLE-Gaia DR4 1.xml", vot)
    root = Path(__file__).resolve().parents[1]
    r = subprocess.run([sys.executable, str(root / "scripts" / "inspect_datalink.py"), "--zip", str(z)],
                       capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    assert "3 FIELDs declared" in r.stdout and "arraysize=50x" in r.stdout and "unit=km/s" in r.stdout
    assert "astropy cannot parse it" in r.stdout