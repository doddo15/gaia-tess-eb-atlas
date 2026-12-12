"""RVS epoch spectra (rvs_spectra.py) and step 19, on synthetic spectra in the DR4 parquet layout."""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")

from ebatlas import rvs_spectra as R                      # noqa: E402
from ebatlas.ephemeris import btjd_to_gaia_time           # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
LAM = R.LAMBDA_NM


def star(seed):
    """A made-up M-dwarf-like spectrum: the Ca II triplet plus many narrow lines; returns f(v)."""
    rng = np.random.default_rng(seed)
    s = np.zeros_like(LAM)
    for l0, d, w in zip(R.CA_TRIPLET_VAC_NM, (.35, .45, .4), (.25, .3, .28)):
        s += d * np.exp(-0.5 * ((LAM - l0) / w) ** 2)
    for l0 in rng.uniform(846, 870, 120):
        s += rng.uniform(.03, .15) * np.exp(-0.5 * ((LAM - l0) / 0.05) ** 2)
    return lambda v: 1 - np.interp(LAM / (1 + v / R.C_KMS), LAM, s)


def spectra(K1, K2, light2, snr, phase, seed=0, dphase=0.0):
    s1, s2 = star(seed + 1), star(seed + 2)
    sn = np.sin(2 * np.pi * (phase + dphase))
    f = np.array([(s1(-K1 * x) + light2 * s2(K2 * x)) / (1 + light2) for x in sn])
    rng = np.random.default_rng(seed + 7)
    return f + rng.normal(0, 1 / snr, f.shape), np.full(f.shape, 1 / snr)


def out_of_eclipse_phases(n, seed=0):
    ph = np.random.default_rng(seed).uniform(0, 1, 3 * n)
    ph = ph[(np.abs((ph + .5) % 1 - .5) > .05) & (np.abs((ph - .5 + .5) % 1 - .5) > .05)]
    return ph[:n]


def test_single_lined_k_and_phase_offset():
    ph = out_of_eclipse_phases(36)
    f, e = spectra(90.0, 0.0, 0.0, 8.0, ph)
    fit = R.OrbitFit(f, e, ph)
    s1 = R.sb1_scan(fit, np.arange(0, 161, 2.0))
    assert s1["k_sb1"] == pytest.approx(90, abs=6) and s1["dchi2_detect"] > 100
    f2, e2 = spectra(90.0, 0.0, 0.0, 8.0, ph, dphase=0.1)
    ps = R.phase_scan(R.OrbitFit(f2, e2, ph), K=np.arange(0, 161, 8.0), dphase=np.arange(-0.5, 0.5, 0.05))
    assert ps["dphase_best"] == pytest.approx(0.1, abs=0.051) and ps["dchi2_phase0"] > 9


def test_double_lined_recovered_and_noise_not_detected():
    ph = out_of_eclipse_phases(40, seed=3)
    f, e = spectra(100.0, 120.0, 0.5, 20.0, ph, seed=3)
    fit = R.OrbitFit(f, e, ph)
    s1 = R.sb1_scan(fit, np.arange(0, 161, 4.0))
    sb2 = R.sb2_scan(fit, K1=np.arange(40, 161, 8.0), K2=np.arange(40, 201, 8.0), alphas=(0.5, None))
    best = sb2["models"][sb2["best_model"]]
    assert best["chi2"] < s1["chi2_sb1"] - 100
    assert best["k1"] == pytest.approx(100, abs=10) and best["k2"] == pytest.approx(120, abs=12)
    rng = np.random.default_rng(5)
    noise = R.OrbitFit(1 + rng.normal(0, 0.25, (30, LAM.size)), np.full((30, LAM.size), 0.25), ph[:30])
    assert R.sb1_scan(noise, np.arange(0, 161, 4.0))["dchi2_detect"] < 25


def write_parquet(path, sources):
    """sources: {source_id: (flux, err, btjd)} in the DR4 rvs_epoch_spectrum layout."""
    rows = []
    for sid, (f, e, t) in sources.items():
        tg = btjd_to_gaia_time(t)
        for i in range(len(f)):
            rows.append(dict(solution_id=1, source_id=int(sid), transit_id=int(sid % 1000) * 1000 + i,
                             flux=[float(x) for x in f[i]], flux_error=[float(x) for x in e[i]], obs_time_rv=float(tg[i]),
                             combined_ccds=3, deblended_ccds=0, combined_ccd_in_index=None, index=None,
                             normalisation_method=3, is_contaminated=False))
    pq.write_table(pa.Table.from_pylist(rows), path)


def test_reader_round_trip(tmp_path):
    t = np.sort(np.random.default_rng(1).uniform(1000, 1800, 12))
    f, e = spectra(50.0, 0.0, 0.0, 10.0, np.zeros(12))
    write_parquet(tmp_path / "s.parquet", {11: (f, e, t), 22: (f[:5], e[:5], t[:5])})
    d = R.read_epoch_spectra(tmp_path / "s.parquet", ids=[11])
    assert list(d) == [11] and d[11]["flux"].shape == (12, 961)
    assert np.allclose(d[11]["btjd"], t, atol=1e-6) and np.allclose(d[11]["flux"], f, atol=1e-6)
    assert set(R.read_epoch_spectra(tmp_path / "s.parquet")) == {11, 22}


def test_script_19_end_to_end(tmp_path):
    from ebatlas.catalogs import load_catalog
    from ebatlas.mass_check import predicted_k
    from astropy.table import Table
    d = tmp_path / "data" / "tess_mms"
    shutil.copytree(ROOT / "tests" / "data" / "tess_mms", d / "catalog")
    (d / "mirror").mkdir()
    cat = load_catalog(d / "catalog", "tess_mms")
    by = {int(r["tic_id"]): r for r in cat}
    srcs = {}
    for tic, kind in ((316050212, "sb2"), (101845148, "noise")):
        r = by[tic]
        P, t0 = float(r["period"]), float(r["t0_btjd"])
        t = np.sort(np.random.default_rng(tic % 97).uniform(t0 - 1500, t0 - 200, 60))
        ph = np.mod((t - t0) / P, 1)
        ok = ~R.eclipse_mask(ph, float(r["primary_width"]), float(r["secondary_phase"]))
        t, ph = t[ok][:40], ph[ok][:40]
        if kind == "sb2":
            k1, k2 = predicted_k(P, float(r["m1"]), float(r["m2"]))
            f, e = spectra(float(k1), float(k2), 0.8, 25.0, ph, seed=4)
        else:
            rng = np.random.default_rng(9)
            f, e = 1 + rng.normal(0, 0.25, (len(t), 961)), np.full((len(t), 961), 0.25)
        srcs[int(r["dr3_source_id"]) + 1] = (f, e, t)
    write_parquet(d / "mirror" / "rvs_epoch_spectrum.parquet", srcs)
    d3 = np.asarray(cat["dr3_source_id"], np.int64)
    Table({"dr3_source_id": d3, "dr4_source_id": d3 + 1}).write(d / "dr4_xmatch.ecsv")
    run = [sys.executable, str(ROOT / "scripts" / "19_rvs_spectra.py"), "--name", "tess_mms", "--refit", "none",
           "--sb2-step", "12", "--k-max", "160", "--no-jackknife", "--pages", "1"]
    r = subprocess.run(run, cwd=tmp_path, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    out = tmp_path / "atlas" / "tess_mms" / "rvs_spectra"
    t = Table.read(out / "rvs_fits.csv", format="ascii.csv")
    v = {str(x["eb_id"]): x for x in t}
    a = v["TIC316050212.01"]
    assert a["verdict"] == "double_lined"
    assert (a["m1_sin3i"] + a["m2_sin3i"]) / (a["m1"] + a["m2"]) == pytest.approx(1.0, abs=0.25)
    assert v["TIC101845148.01"]["verdict"] == "no_signal"
    assert v["TIC270275404.01"]["verdict"] == "too_few_transits"          # no spectra in the file
    for f in ("k_ratio_vs_g", "detection_vs_g", "masses_vs_catalog"):
        assert (out / "figures" / f"{f}.png").exists()
    assert (out / "pages" / "TIC316050212_01.png").exists()
    assert "double_lined | 1" in (out / "rvs_report.md").read_text()
    r = subprocess.run(run, cwd=tmp_path, capture_output=True, text=True, timeout=900)     # resumes: nothing to fit
    assert "0 to fit" in r.stdout
