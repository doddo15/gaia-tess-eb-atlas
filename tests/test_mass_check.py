"""Step 17 (Gaia orbit masses against catalog masses) and step 11 without a triage."""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from astropy.table import MaskedColumn, Table

from ebatlas.mass_check import cos_i_max, mc_masses, predicted_k, ratio_stats, semi_major_axis
from ebatlas.orbits import msini3

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "data" / "tess_mms"


def test_predicted_k_round_trip():
    P, m1, m2 = 2.3, 0.52, 0.31
    k1, k2 = predicted_k(P, m1, m2, 0.1, 1.0)
    a, b = msini3(P, k1, k2, 0.1)
    assert a == pytest.approx(m1, rel=2e-3) and b == pytest.approx(m2, rel=2e-3)
    assert k1 / k2 == pytest.approx(m2 / m1)


def test_semi_major_axis_and_eclipse_limit():
    assert semi_major_axis(365.25, 1.0) == pytest.approx(215.0, rel=0.01)       # 1 au
    c, src = cos_i_max(1.0, 0.8, 0.4, 0.35)
    assert src == "radii" and c == pytest.approx(0.75 / semi_major_axis(1.0, 0.8))
    assert cos_i_max(1.0, 0.8, np.nan, np.nan, 0.04) == (pytest.approx(np.pi * 0.04), "width")
    assert cos_i_max(1.0, 0.8) == (0.2, "default")


def test_mc_masses_exact_and_from_q():
    P, m1, m2 = 1.5, 0.45, 0.40
    k1, k2 = predicted_k(P, m1, m2)
    a = mc_masses(P, 0.0, np.nan, k1, 0.0, k2, 0.0, inc=90.0)
    assert a["m1"] == pytest.approx(m1, rel=2e-3) and a["m2"] == pytest.approx(m2, rel=2e-3)
    assert a["m1_err"] == pytest.approx(0, abs=1e-9) and a["incl_source"] == "gaia"
    b = mc_masses(P, 0.0, np.nan, k1, 0.0, q=k1 / k2, q_err=0.0, inc=90.0)
    assert b["m1"] == pytest.approx(a["m1"]) and b["m2"] == pytest.approx(a["m2"])
    c = mc_masses(P, 0.0, np.nan, k1, 1.0, k2, 1.0, cimax=0.3)                # eclipse prior
    assert c["incl_source"] == "eclipses" and c["m1"] >= c["m1_sin3i"]
    assert (1 - 0.3 ** 2) ** 1.5 <= c["sin3i"] <= 1 and c["m1_err"] > 0
    assert mc_masses(P, 0.0, np.nan, k1, 1.0) == {}                           # single-lined: no masses


def test_ratio_stats_sees_underestimated_errors():
    rng = np.random.default_rng(1)
    r = np.exp(rng.normal(0.0, 0.10, 400))
    s = ratio_stats(r, np.full(400, 0.03), np.full(400, 0.104))
    assert s["median"] == pytest.approx(1.0, abs=0.02) and s["scatter"] == pytest.approx(0.10, abs=0.015)
    assert s["chi2nu_gaia"] > 5 and s["extra_scatter"] == pytest.approx(0.095, abs=0.015)
    assert 0.6 < s["within_1sigma"] < 0.8


def test_dr4_ids_by_eb_catalog_then_stage1():
    from ebatlas.dr4_subset import dr4_ids_by_eb
    cat = Table({"eb_id": ["A", "B", "C"], "dr3_source_id": MaskedColumn([11, 0, 33], mask=[False, False, True])})
    xm3 = Table({"eb_id": ["B", "C"], "dr3_source_id": [22, 33]})
    xm4 = Table({"dr3_source_id": [11, 22, 33], "dr4_source_id": [111, 222, -1]})
    assert dr4_ids_by_eb(cat, xm4) == {"A": 111}
    assert dr4_ids_by_eb(cat, xm4, xm3) == {"A": 111, "B": 222}


# ------------------------------------------------------------------------- end to end, M&M fixture
def _setup(tmp_path):
    from ebatlas.catalogs import load_catalog
    d = tmp_path / "data" / "tess_mms"
    shutil.copytree(FIX, d / "catalog")
    cat = load_catalog(d / "catalog", "tess_mms")
    by = {int(r["tic_id"]): r for r in cat}
    d3 = np.asarray(cat["dr3_source_id"], np.int64)
    Table({"dr3_source_id": d3, "dr4_source_id": d3 + 1,
           "in_nss_two_body_orbit": [int(t) in (316050212, 270275404, 101845148, 44736355, 75089780) for t in cat["tic_id"]],
           "in_rvs_two_body_orbit": [int(t) == 354051137 for t in cat["tic_id"]]}).write(d / "dr4_xmatch.ecsv")

    def sid(tic):
        return int(by[tic]["dr3_source_id"]) + 1

    def kk(tic, P=None):
        r = by[tic]
        return predicted_k(P or float(r["period"]), float(r["m1"]), float(r["m2"]))

    nan = np.nan
    rows = []
    k1, k2 = kk(316050212)                                         # A: eclipsing SB2, exact, K2 from q
    rows.append(dict(source_id=sid(316050212), solution_type="EclipsingSpectroSB2", period=float(by[316050212]["period"]),
                     eccentricity=0.0, semi_amplitude_primary=k1, semi_amplitude_primary_error=1.0,
                     semi_amplitude_secondary=nan, semi_amplitude_secondary_error=nan, mass_ratio=k1 / k2,
                     mass_ratio_error=0.01, inclination=90.0, inclination_error=0.5, significance=40.0))
    k1, k2 = kk(270275404)                                         # B: SB2, both K 15% low, labels swapped
    rows.append(dict(source_id=sid(270275404), solution_type="SB2", period=float(by[270275404]["period"]),
                     eccentricity=0.0, semi_amplitude_primary=0.85 * k2, semi_amplitude_primary_error=1.0,
                     semi_amplitude_secondary=0.85 * k1, semi_amplitude_secondary_error=1.0, mass_ratio=nan,
                     mass_ratio_error=nan, inclination=nan, inclination_error=nan, significance=25.0))
    k1, _ = kk(101845148)                                          # C: single-lined, K of the heavier star
    rows.append(dict(source_id=sid(101845148), solution_type="SB1", period=float(by[101845148]["period"]),
                     eccentricity=0.0, semi_amplitude_primary=k1, semi_amplitude_primary_error=1.0,
                     semi_amplitude_secondary=nan, semi_amplitude_secondary_error=nan, mass_ratio=nan,
                     mass_ratio_error=nan, inclination=nan, inclination_error=nan, significance=20.0))
    k1, k2 = kk(44736355)                                          # D: shared TESS signal -> not usable
    rows.append(dict(source_id=sid(44736355), solution_type="SB2", period=float(by[44736355]["period"]),
                     eccentricity=0.0, semi_amplitude_primary=k1, semi_amplitude_primary_error=1.0,
                     semi_amplitude_secondary=k2, semi_amplitude_secondary_error=1.0, mass_ratio=nan,
                     mass_ratio_error=nan, inclination=nan, inclination_error=nan, significance=30.0))
    P3 = 3 * float(by[75089780]["period"])                         # E: 3x the TESS period -> not usable
    k1, k2 = kk(75089780, P3)
    rows.append(dict(source_id=sid(75089780), solution_type="SB2", period=P3, eccentricity=0.0,
                     semi_amplitude_primary=k1, semi_amplitude_primary_error=1.0, semi_amplitude_secondary=k2,
                     semi_amplitude_secondary_error=1.0, mass_ratio=nan, mass_ratio_error=nan, inclination=nan,
                     inclination_error=nan, significance=12.0))
    Table(rows=rows).write(d / "dr4_nss_two_body_orbit.ecsv")
    k1, _ = kk(354051137)
    Table({"source_id": [sid(354051137)], "period": [float(by[354051137]["period"])], "eccentricity": [0.0],
           "semi_amplitude_primary": [0.6 * k1], "semi_amplitude_primary_error": [2.0]}).write(
        d / "dr4_rvs_two_body_orbit.ecsv")
    m1, m2 = float(by[316050212]["m1"]), float(by[316050212]["m2"])
    Table({"source_id": [sid(316050212)], "m1": [m1], "m1_lower": [m1 - 0.01], "m1_upper": [m1 + 0.01],
           "m2": [m2], "m2_lower": [m2 - 0.01], "m2_upper": [m2 + 0.01],
           "combination_method": ["Eclipsing+SB2"]}).write(d / "dr4_nss_masses.ecsv")
    # step 12: our fit of B, exact semi-amplitudes, star 1 = TESS primary
    (tmp_path / "atlas" / "tess_mms" / "rv").mkdir(parents=True)
    k1, k2 = kk(270275404)
    Table({"eb_id": ["TIC270275404.01"], "double": ["True"], "good": ["True"],
           "period_used": [float(by[270275404]["period"])], "e": [0.0], "k1": [k1], "k1_err": [0.5], "k2": [k2],
           "k2_err": [0.5], "inclination": [nan]}).write(tmp_path / "atlas" / "tess_mms" / "rv" / "rv_fits.csv",
                                                         format="ascii.csv")
    return d


def test_script_17_end_to_end(tmp_path):
    _setup(tmp_path)
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "17_mass_check.py"), "--name", "tess_mms", "--cached-only"],
                       cwd=tmp_path, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr
    out = tmp_path / "atlas" / "tess_mms" / "mass_check"
    t = Table.read(out / "mass_check.csv", format="ascii.csv")
    row = {str(x["eb_id"]): x for x in t}
    a, b = row["TIC316050212.01"], row["TIC270275404.01"]
    assert str(a["usable"]) == "True" and a["incl_source"] == "gaia" and str(a["k2_from_q"]) == "True"
    assert a["ratio_mtot"] == pytest.approx(1.0, abs=0.03)
    assert str(b["usable"]) == "True" and b["incl_source"] == "eclipses" and b["gaia_primary_heavier"] == "no"
    assert b["ratio_mtot"] == pytest.approx(0.85 ** 3, rel=0.03)               # blended: masses low ...
    assert b["gaia_q"] == pytest.approx(b["cat_q"], abs=0.01)                    # ... q right
    assert b["k_ratio_heavy"] == pytest.approx(0.85, abs=0.02)
    assert row["TIC101845148.01"]["k_ratio_single"] == pytest.approx(1.0, abs=0.02)
    assert str(row["TIC44736355.01"]["usable"]) == "False"                       # shared TESS signal
    assert str(row["TIC75089780.01"]["usable"]) == "False"                       # 3x the TESS period
    assert row["TIC354051137.01"]["table"] == "rvs_two_body_orbit"
    rep = (out / "mass_check_report.md").read_text()
    assert "Double-lined, usable: 2 solutions" in rep and "nss_masses" in rep and "step-12 fits" in rep
    for f in ("mtot_gaia_vs_catalog", "masses_gaia_vs_catalog", "q_gaia_vs_catalog", "ratio_vs_teff", "ratio_vs_gmag",
              "ratio_vs_period", "precision_cdf", "k_ratio", "ours_vs_catalog"):
        assert (out / "figures" / f"{f}.png").exists() and (out / "figures" / f"{f}.pdf").exists(), f
    nss = Table.read(out / "nss_masses_vs_catalog.csv", format="ascii.csv")
    assert nss["ratio_mtot"][0] == pytest.approx(1.0, abs=1e-6)


def test_script_17_needs_the_crossmatch(tmp_path):
    shutil.copytree(FIX, tmp_path / "data" / "tess_mms" / "catalog")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "17_mass_check.py"), "--name", "tess_mms", "--cached-only"],
                       cwd=tmp_path, capture_output=True, text=True, timeout=300)
    assert r.returncode != 0 and "--xmatch-only" in r.stderr


def test_step_11_without_triage(tmp_path):
    _setup(tmp_path)
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "11_orbits.py"), "--name", "tess_mms", "--no-triage"],
                       cwd=tmp_path, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr
    o = Table.read(tmp_path / "atlas" / "tess_mms" / "orbits" / "orbits.csv", format="ascii.csv")
    assert set(np.asarray(o["host"]).astype(str)) == {"unknown"}
    assert set(np.asarray(o["triage_class"]).astype(str)) == {"not_triaged"}
    ids = (tmp_path / "atlas" / "tess_mms" / "orbits" / "rv_targets.txt").read_text().split()
    assert len(ids) >= 3                                       # period matches kept although nothing is triaged
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "11_orbits.py"), "--name", "tess_mms"],
                       cwd=tmp_path, capture_output=True, text=True, timeout=300)
    assert r.returncode != 0 and "--no-triage" in r.stderr


def test_script_17_takes_a_catalog_name():
    r = subprocess.run([sys.executable, "scripts/17_mass_check.py", "--help"], cwd=ROOT, capture_output=True, text=True,
                       timeout=120)
    assert r.returncode == 0, r.stderr
    assert "--name" in r.stdout and "tess_mms" in r.stdout
