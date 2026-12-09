"""Release-day DR4 code, tested against a simulated archive (column names as confirmed 2026-12-02)."""
import re

import numpy as np
import pytest
from astropy.table import Table, MaskedColumn

import ebatlas.crossmatch as xm
from ebatlas import Ephemeris
from ebatlas.dr4_photometry import standardize_dr4
from ebatlas.synthetic import make_dr4_epoch_photometry

NEIGH = Table({"source_id": [11, 12, 21, 31], "dr3_source_id": [1, 1, 2, 3],
               "angular_distance": [0.05, 0.4, 0.1, 0.2], "magnitude_difference": [0.0, 2.1, 0.0, 0.1],
               "proper_motion_propagation": [True] * 4, "probable_match": [False, True, True, True]})
FLAGS = Table({"source_id": [11, 12, 21, 31], "has_epoch_photometry": [True, True, False, True],
               "has_epoch_astrometry": [True, True, True, False], "some_other_flag": [0, 1, 0, 0]})
TABLES = {"gaiadr4.dr3_neighbourhood": NEIGH, "gaiadr4.all_source_flags": FLAGS,
          "gaiadr4.gaia_source": Table({"source_id": [12, 21]}),
          "gaiadr4.nss_acceleration_astro": Table({"source_id": [31]})}


def fake_adql(query):
    """Minimal ADQL: SELECT ... FROM <table> WHERE <col> IN (...); unknown tables raise like the archive."""
    tbl = re.search(r"FROM\s+(\S+)", query).group(1)
    if tbl not in TABLES:
        raise RuntimeError(f"Error 400: Cannot parse query: table {tbl} not found")
    col = re.search(r"WHERE\s+(\w+)\s+IN", query).group(1)
    ids = [int(x) for x in re.search(r"IN \(([^)]*)\)", query).group(1).split(",")]
    t = TABLES[tbl]
    t = t[np.isin(t[col], ids)]
    sel = re.search(r"SELECT\s+(.*?)\s+FROM", query, re.S).group(1)
    if sel.strip() == "*":
        return t.copy()
    out = Table()
    for part in sel.split(","):
        m = re.match(r"\s*(\w+)(?:\s+AS\s+(\w+))?\s*$", part)
        out[m.group(2) or m.group(1)] = t[m.group(1)]
    return out


def test_dr3_to_dr4_with_simulated_archive(monkeypatch):
    monkeypatch.setattr(xm, "_adql", fake_adql)
    with pytest.warns(UserWarning, match="vari_eclipsing_binary"):
        r = xm.dr3_to_dr4([1, 2, 3, 4])                          # 4: not in DR4
    r = {int(x["dr3_source_id"]): x for x in r}
    assert sorted(r) == [1, 2, 3]
    assert r[1]["dr4_source_id"] == 12 and r[1]["n_dr4_candidates"] == 2   # probable_match beats distance
    assert bool(r[1]["best_is_probable_match"])
    assert [bool(r[k]["has_epoch_photometry"]) for k in (1, 2, 3)] == [True, False, True]
    assert bool(r[3]["flag_has_epoch_astrometry"]) is False
    assert [bool(r[k]["in_gaia_source"]) for k in (1, 2, 3)] == [True, True, False]
    assert bool(r[3]["in_nss_acceleration_astro"])
    assert np.ma.is_masked(r[1]["in_vari_eclipsing_binary"])              # table missing -> masked


def test_day_one_summary(monkeypatch):
    monkeypatch.setattr(xm, "_adql", fake_adql)
    with pytest.warns(UserWarning):
        x4 = xm.dr3_to_dr4([1, 2, 3])
    x3 = Table({"eb_id": ["a", "b", "c", "d"], "dr3_source_id": [1, 2, 3, -1],
                "dr3_has_epoch_photometry": ["True", "False", "False", "False"],
                "dr3_eb_frequency": [0.5, np.nan, np.nan, np.nan]})
    s = xm.dr4_day_one_summary(x3, x4)
    assert "DR4 epoch photometry: 2" in s and "new in DR4): 1" in s
    assert "vari_eclipsing_binary: table not available" in s


EPH = Ephemeris(2.7, 1500.0, primary_width=0.045, secondary_width=0.045)


def test_reader_accepts_per_source_arrays_and_dr3_names():
    raw = make_dr4_epoch_photometry(EPH, 5, seed=4)
    ref = standardize_dr4(raw)
    per = Table(rows=[{c: (raw[c][0] if c in ("solution_id", "source_id") else np.asarray(raw[c]))
                       for c in raw.colnames}])
    out = standardize_dr4(per)
    assert len(out) == len(ref) and np.allclose(np.sort(out["btjd"]), np.sort(ref["btjd"]))
    assert out["rejected"].sum() == ref["rejected"].sum()
    old = raw.copy()
    for k, v in {"g_obs_time": "g_transit_time", "g_flux": "g_transit_flux", "g_flux_error": "g_transit_flux_error",
                 "g_mag": "g_transit_mag", "g_n_obs": "g_transit_n_obs"}.items():
        old.rename_column(k, v)
    assert len(standardize_dr4(old)) == len(ref)


def test_select_subset_and_offline_dr4_run(tmp_path):
    from ebatlas.dr4_subset import select_subset
    from ebatlas.tess import save_compact, TessLC
    from ebatlas.verify import verify_dr3
    from ebatlas.dr4_photometry import read_epoch_photometry
    from ebatlas.synthetic import eb_model

    cat = Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC3.01", "TIC4.01"], "tic_id": [1, 2, 3, 4],
                 "period": [2.7] * 4, "t0_btjd": [1500.0] * 4, "period_err": [1e-6] * 4, "t0_err": [1e-4] * 4,
                 "primary_width": [0.03, 0.06, 0.05, 0.05], "secondary_phase": [0.5] * 4,
                 "secondary_width": [0.03, 0.06, 0.05, 0.05], "ephem_source": ["refit", "refit", "catalog", "refit"]})
    x3 = Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC3.01", "TIC4.01"], "dr3_source_id": [1, 2, 3, 4],
                "dr3_has_epoch_photometry": ["True", "False", "False", "False"], "dr3_eb_frequency": [1 / 2.7] + [np.nan] * 3})
    x4 = Table({"dr3_source_id": [1, 2, 3, 4], "dr4_source_id": [11, 21, 31, 41],
                "has_epoch_photometry": [True, True, True, True]})
    cache = tmp_path / "tess"; cache.mkdir()
    t = np.arange(1490, 1516, 10 / 1440)
    for tic in (1, 2, 3):                                           # TIC4 not cached
        n = t.size
        save_compact(TessLC(t, eb_model(EPH, t, 0.3, 0.1), np.full(n, 1e-3), np.full(n, 14),
                            np.full(n, 600.0), np.full(n, "TESS-SPOC", dtype=object)), cache / f"TIC{tic}.npz")
    sub, counts = select_subset(cat, x3, x4, cache)
    assert list(sub["eb_id"]) == ["TIC2.01", "TIC1.01"]              # new in DR4 first; TIC3 not refit; TIC4 no TESS
    assert counts["dr4_epoch_phot"] == 4 and counts["refit"] == 3 and counts["tess_cached"] == 2

    eph_true = Ephemeris(2.7, 1500.0, primary_width=0.05, secondary_width=0.05)
    gaia = {sid: read_epoch_photometry(make_dr4_epoch_photometry(eph_true, sid, seed=sid, n_scans=60))[sid]
            for sid in (11, 21)}
    from functools import partial
    from ebatlas.tess import fetch_tess_lc
    res = verify_dr3(cat, sub, tmp_path / "out", fetcher=lambda ids: {i: gaia[i] for i in ids},
                     lc_getter=partial(fetch_tess_lc, cache_dir=cache, offline=True), refit=False, n_boot=3,
                     release="DR4", id_col="dr4_source_id", has_col="dr4_has_epoch_photometry")
    assert list(res["gaia_dr4_id"]) == [21, 11] and all(res["has_dr4_epochs"])
    assert all(np.asarray(res["ephem_source"]) == "refit")
    assert (tmp_path / "out" / "TIC2.01.png").exists()


def test_adql_retries_on_429_but_not_on_bad_query(monkeypatch):
    import requests
    import astroquery.gaia
    calls = {"n": 0}

    class Job:
        def get_results(self):
            return Table({"source_id": [1]})

    class FakeGaia:
        @staticmethod
        def launch_job_async(q):
            calls["n"] += 1
            if "bad" in q:
                raise RuntimeError("Error 400: Cannot parse query")
            if calls["n"] < 3:
                raise requests.exceptions.HTTPError("429")
            return Job()

    monkeypatch.setattr(astroquery.gaia, "Gaia", FakeGaia)
    slept = []
    assert len(xm._adql("SELECT 1", waits=[1, 1, 1], sleep=slept.append)) == 1
    assert calls["n"] == 3 and len(slept) == 3                      # 2 retry waits + 1 pause
    calls["n"] = 10
    with pytest.raises(RuntimeError, match="400"):
        xm._adql("bad", waits=[1, 1], sleep=slept.append)
    assert calls["n"] == 11                                         # no retry for a bad query


def test_dr4_fetch_survives_dropped_connections(tmp_path, monkeypatch):
    """A batch the archive keeps dropping is skipped (and retried on the next run); others still arrive."""
    from http.client import RemoteDisconnected
    import astroquery.gaia
    import ebatlas.datalink as dl
    from ebatlas.dr4_photometry import fetch_dr4_epoch_photometry
    raws = {sid: make_dr4_epoch_photometry(EPH, sid, seed=sid) for sid in range(1, 7)}

    class FakeGaia:
        @staticmethod
        def load_data(ids, **kw):
            if 3 in ids:
                raise RemoteDisconnected("Remote end closed connection without response")
            from astropy.table import vstack
            return {"f.xml": [vstack([raws[i] for i in ids])]}

    monkeypatch.setattr(astroquery.gaia, "Gaia", FakeGaia)
    dl._WORKING.clear()
    with pytest.warns(UserWarning):
        got = fetch_dr4_epoch_photometry(range(1, 7), cache_dir=tmp_path, chunk=2, retries=2, pause=0, between=0)
    assert sorted(got) == [1, 2, 5, 6]                               # batch (3, 4) skipped, not fatal
    assert not (tmp_path / "_empty.txt").exists()                     # skipped != "no data"


def test_apply_refit_ignores_rows_without_values():
    from ebatlas.catalogs import apply_refit
    cat = Table({"eb_id": ["a", "b"], "period": [1.0, 2.0], "period_err": [1e-5, 1e-5], "t0_btjd": [100.0, 200.0],
                 "t0_err": [1e-3, 1e-3], "primary_width": [np.nan, np.nan], "secondary_phase": [np.nan, np.nan],
                 "secondary_width": [np.nan, np.nan]})
    ref = Table({"eb_id": ["a", "b"], "status": ["ok", "ok"],
                 "refit_period": MaskedColumn([1.0001, 0.0], mask=[False, True]),
                 "refit_period_err": MaskedColumn([1e-7, 0.0], mask=[False, True]),
                 "refit_t0": [100.01, 200.0], "refit_t0_err": MaskedColumn([0.0, 0.0], mask=[True, True])})
    out = apply_refit(cat, ref)
    assert list(out["ephem_source"]) == ["refit", "catalog"]
    assert out["period"][0] == 1.0001 and out["t0_err"][0] == 1e-3     # masked error -> catalog's kept

def test_prefetch_order_tiers_and_shards():
    from ebatlas.dr4_subset import prefetch_order, shard
    xm3 = Table({"eb_id": ["e1", "e2", "e3", "e4", "e5", "e5b"], "dr3_source_id": [1, 2, 3, 4, -1, 1]})
    xm4 = Table({"dr3_source_id": [1, 2, 3, 4], "dr4_source_id": [11, 21, 31, 41],
                 "has_epoch_photometry": [True, True, True, False]})
    graded = Table({"eb_id": ["e1", "e2", "e3", "e5b"], "refit_grade": ["A", "B", "C", "A"]})
    diag = Table({"eb_id": ["e2"], "grade": ["A"], "n_kept": [6], "width": [0.05], "flags": [""],
                  "rms_over_width": [0.01], "sig_dr4_over_width": [0.01]})
    o = prefetch_order(xm3, xm4, graded, diag)
    # e4 has no epoch photometry, e5 no DR3 match; source 11 (e1 and e5b) appears once
    assert list(o["dr4_source_id"]) == [21, 11, 31] and list(o["tier"]) == ["core", "ab", "rest"]
    assert list(shard(o, 0, 2)["dr4_source_id"]) == [21, 31] and list(shard(o, 1, 2)["dr4_source_id"]) == [11]
    assert list(prefetch_order(xm3, xm4)["tier"]) == ["rest"] * 3     # without grades: one tier


def test_parallel_fetchers_keep_each_others_empty_lists(tmp_path, monkeypatch):
    import astroquery.gaia
    import ebatlas.datalink as dl
    from ebatlas.dr4_photometry import fetch_dr4_epoch_photometry

    class FakeGaia:                                                     # the archive has nothing for anyone
        @staticmethod
        def load_data(ids, **kw):
            (tmp_path / "_empty.txt").write_text("99")                 # another fetcher writes meanwhile
            return {}

    monkeypatch.setattr(astroquery.gaia, "Gaia", FakeGaia)
    dl._WORKING.clear()
    fetch_dr4_epoch_photometry([1, 2], cache_dir=tmp_path, chunk=2, between=0)
    assert sorted(int(x) for x in (tmp_path / "_empty.txt").read_text().split()) == [1, 2, 99]


def test_atlas_dr4_cached_only_uses_no_network(tmp_path, monkeypatch):
    import ebatlas.dr4_photometry as dp
    from ebatlas.atlas import build_atlas_dr4
    from ebatlas.dr4_photometry import read_epoch_photometry

    def no_network(*a, **k):
        raise AssertionError("cached-only build touched the archive")
    monkeypatch.setattr(xm, "dr3_to_dr4", no_network)
    monkeypatch.setattr(dp, "fetch_dr4_epoch_photometry", no_network)

    cat = Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC3.01"], "tic_id": [1, 2, 3], "period": [2.7] * 3,
                 "t0_btjd": [1500.0] * 3, "period_err": [1e-6] * 3, "t0_err": [1e-4] * 3,
                 "primary_width": [0.05] * 3, "secondary_phase": [0.5] * 3, "secondary_width": [0.05] * 3})
    x3 = Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC3.01"], "dr3_source_id": [1, 2, 3]})
    x4 = Table({"dr3_source_id": [1, 2, 3], "dr4_source_id": [11, 21, 31],
                "has_epoch_photometry": ["True", "True", "True"]})          # as read back from a file
    cache = tmp_path / "dr4"; cache.mkdir()
    eph = Ephemeris(2.7, 1500.0, primary_width=0.05, secondary_width=0.05)
    read_epoch_photometry(make_dr4_epoch_photometry(eph, 11, seed=1, n_scans=60))[11].write(cache / "11.ecsv")
    (cache / "21.ecsv").write_text("# %ECSV 1.0\n# ---\n# datatype:\n")   # half-written by a shard
    s = build_atlas_dr4(cat, x3, tmp_path / "out", with_tess=False, cache_dir=cache, xmatch_dr4=x4, cached_only=True)
    assert list(s["eb_id"]) == ["TIC1.01"] and (tmp_path / "out" / "TIC1.01.png").exists()
    assert not (tmp_path / "out" / "TIC2.01.png").exists()


def test_build_pages_releases_light_curves(tmp_path):
    """Each TESS light curve is dropped after its last EB is drawn (it used to stay in memory)."""
    import weakref
    from ebatlas.atlas import build_pages
    from ebatlas.dr4_photometry import read_epoch_photometry
    from ebatlas.synthetic import eb_model

    class LC(list):                                   # a list subclass can be weakly referenced
        pass

    n = 6
    cat = Table({"eb_id": [f"TIC{i}.01" for i in range(n)] + ["TIC0.02"], "tic_id": list(range(n)) + [0],
                 "period": [2.7] * (n + 1), "t0_btjd": [1500.0] * (n + 1), "period_err": [1e-6] * (n + 1),
                 "t0_err": [1e-4] * (n + 1), "primary_width": [0.05] * (n + 1), "secondary_phase": [0.5] * (n + 1),
                 "secondary_width": [0.05] * (n + 1)})
    eph = Ephemeris(2.7, 1500.0, primary_width=0.05, secondary_width=0.05)
    epochs = {100 + i: read_epoch_photometry(make_dr4_epoch_photometry(eph, 100 + i, seed=i, n_scans=30))[100 + i]
              for i in range(n)}
    ids = {f"TIC{i}.01": 100 + i for i in range(n)}
    ids["TIC0.02"] = 100                              # a second EB on TIC 0 (listed last)
    alive, calls = [], []

    def getter(tic):
        live = sum(r() is not None for r in alive)
        calls.append((tic, live))
        t = np.arange(1500, 1527, 30 / 1440)
        lc = LC([t, eb_model(eph, t, 0.3, 0.1), np.full(t.size, 0.002)])
        alive.append(weakref.ref(lc))
        return lc

    build_pages(cat, ids, epochs, tmp_path, lc_getter=getter, progress_every=0)
    assert [c[0] for c in calls] == list(range(n))              # TIC 0 loaded once for both its EBs
    assert max(c[1] for c in calls) <= 2                         # only TIC 0 (still needed) + at most one more
    assert sum(r() is not None for r in alive) == 0