import numpy as np
from astropy.table import Table

from ebatlas.catalogs import apply_refit
from ebatlas.refit_catalog import refit_catalog, done_ids
from ebatlas.refit_summary import summarize_refit
from ebatlas.tess import save_compact, load_compact, TessLC


def _lc_factory():
    import importlib.util, pathlib
    spec = importlib.util.spec_from_file_location("th", pathlib.Path(__file__).parent / "test_refit_hardening.py")
    th = importlib.util.module_from_spec(spec); spec.loader.exec_module(th)
    return th


def _cat(th):
    return Table({"eb_id": ["TIC1.01", "TIC2.01", "TIC3.01"], "tic_id": [1, 2, 3],
                  "period": [th.P + 3e-6, th.P, th.P], "period_err": [1e-6] * 3, "t0_btjd": [th.T0] * 3,
                  "t0_err": [1e-4] * 3, "primary_width": [np.nan] * 3, "secondary_phase": [np.nan] * 3,
                  "secondary_width": [np.nan] * 3, "has_ephemeris": [True] * 3})


def test_refit_catalog_resume_and_errors(tmp_path):
    th = _lc_factory()
    lcs = {1: th._lc([th._sector(s) for s in (1, 27, 54, 80)]), 2: None}

    def getter(tic):
        if tic == 3:
            raise RuntimeError("simulated MAST failure")
        return lcs[tic]

    out = tmp_path / "refit.csv"
    cat = _cat(th)
    refit_catalog(cat[:2], out, lc_getter=getter)
    assert done_ids(out) == {"TIC1.01", "TIC2.01"}
    refit_catalog(cat, out, lc_getter=getter)                      # resumes: only TIC3 is new
    t = Table.read(out, format="ascii.csv")
    assert list(t["eb_id"]) == ["TIC1.01", "TIC2.01", "TIC3.01"]
    assert list(t["status"]) == ["ok", "no_tess", "error"]
    assert "simulated MAST failure" in str(t["error"][2])
    assert abs(t["refit_period"][0] - th.P) < 5e-7 and str(t["flag_catalog_superseded"][0]) == "True"
    assert (tmp_path / "refit_timings.csv").exists() and (tmp_path / "refit_sectors.csv").exists()
    summarize_refit(out, figure=True)
    assert (tmp_path / "refit_summary.png").exists()

    new = apply_refit(cat, t)
    assert list(new["ephem_source"]) == ["refit", "catalog", "catalog"]
    assert abs(new["period"][0] - th.P) < 5e-7 and new["period"][1] == th.P
    assert np.isfinite(new["primary_width"][0])


def test_compact_cache_roundtrip(tmp_path):
    n = 1000
    lc = TessLC(np.linspace(1500, 1527, n), np.ones(n), np.full(n, 1e-3), np.full(n, 14),
                np.full(n, 120.0), np.array(["SPOC"] * 500 + ["QLP"] * 500, dtype=object))
    save_compact(lc, tmp_path / "TIC1.npz")
    back = load_compact(tmp_path / "TIC1.npz")
    assert np.allclose(back.t, lc.t, rtol=0, atol=1e-9) and list(back.author[[0, -1]]) == ["SPOC", "QLP"]


def test_shards_offline_retry_and_merge(tmp_path):
    import pytest
    from ebatlas.refit_catalog import shard, part_path, merge_parts
    from ebatlas.tess import fetch_tess_lc, NotDownloaded
    th = _lc_factory()
    cat = _cat(th)
    shards = [shard(cat, i, 2) for i in range(2)]
    assert sorted(sum([list(p["eb_id"]) for p in shards], [])) == sorted(cat["eb_id"])   # disjoint, complete
    assert part_path(tmp_path / "r.csv", 3, 50).name == "r_part003of050.csv"

    cache = tmp_path / "tess"; cache.mkdir()
    save_compact(th._lc([th._sector(s) for s in (1, 27, 54, 80)]), cache / "TIC1.npz")
    (cache / "TIC2.none").touch()                                   # searched: no TESS data
    assert fetch_tess_lc(1, cache_dir=cache, offline=True) is not None
    assert fetch_tess_lc(2, cache_dir=cache, offline=True) is None
    with pytest.raises(NotDownloaded):
        fetch_tess_lc(3, cache_dir=cache, offline=True)             # never downloaded: no network call

    out = tmp_path / "refit.csv"
    for i in range(2):
        refit_catalog(shard(cat, i, 2), part_path(out, i, 2), tess_cache=cache, offline=True, workers=1)
    t0 = Table.read(part_path(out, 0, 2), format="ascii.csv")
    assert dict(zip(t0["eb_id"], t0["status"]))["TIC3.01"] == "not_downloaded"
    save_compact(th._lc([th._sector(s) for s in (1, 40, 80)]), cache / "TIC3.npz")   # "download" it later
    refit_catalog(shard(cat, 0, 2), part_path(out, 0, 2), tess_cache=cache, offline=True, workers=1)
    merge_parts(out)
    m = Table.read(out, format="ascii.csv")
    assert dict(zip(m["eb_id"], m["status"])) == {"TIC1.01": "ok", "TIC2.01": "no_tess", "TIC3.01": "ok"}
    tim = Table.read(tmp_path / "refit_timings.csv", format="ascii.csv")
    assert set(tim["eb_id"]) == {"TIC1.01", "TIC3.01"} and len(tim) == 7
    t = summarize_refit(part_path(out, 0, 2), figure=False)           # duplicates (retry) collapse to one row
    assert len(t) == len(set(t["eb_id"]))


def test_failed_downloads_are_not_cached_as_no_data(tmp_path, monkeypatch):
    """A network outage must not leave a permanent 'no TESS data' marker."""
    import sys, types, time
    import pytest
    from ebatlas import tess

    class Product:
        def download(self, **kw):
            raise ConnectionError("MAST unreachable")

    class Search:
        mission = ["TESS Sector 14", "TESS Sector 40"]
        author = ["SPOC", "QLP"]
        exptime = np.array([120.0, 600.0])
        def __len__(self): return 2
        def __getitem__(self, i): return Product()

    fake_lk = types.SimpleNamespace(search_lightcurve=lambda *a, **k: Search())
    monkeypatch.setitem(sys.modules, "lightkurve", fake_lk)
    monkeypatch.setattr(time, "sleep", lambda s: None)
    with pytest.raises(RuntimeError, match="will retry"):
        tess.fetch_tess_lc(99, cache_dir=tmp_path)
    assert not (tmp_path / "TIC99.none").exists() and not (tmp_path / "TIC99.npz").exists()
    assert not any(p.name.startswith("dl_") for p in tmp_path.iterdir())    # temp download dir cleaned up


def test_concurrent_saves_of_same_tic(tmp_path):
    """Two workers saving the same TIC at once (TEBC lists some TICs twice) must not collide."""
    from concurrent.futures import ThreadPoolExecutor
    n = 20000
    lc = TessLC(np.linspace(1500, 1527, n), np.ones(n), np.full(n, 1e-3), np.full(n, 14),
                np.full(n, 120.0), np.array(["SPOC"] * n, dtype=object))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda _: save_compact(lc, tmp_path / "TIC7.npz"), range(16)))
    assert load_compact(tmp_path / "TIC7.npz").t.size == n
    assert not list(tmp_path.glob("*.tmp.npz"))


def _suppress_stdout(f):                         # same pattern as lightkurve.utils.suppress_stdout
    import os, sys
    from functools import wraps

    @wraps(f)
    def wrapper(*a, **k):
        with open(os.devnull, "w") as devnull:
            old, sys.stdout = sys.stdout, devnull
            try:
                return f(*a, **k)
            finally:
                sys.stdout = old
    return wrapper


@_suppress_stdout
def _fake_fetch(tic, cache_dir=None, keep_raw=False):
    """Module level, so spawned workers (macOS) can import it; writes a no-data marker, no network."""
    import time
    from pathlib import Path
    time.sleep(0.02)
    (Path(cache_dir) / f"TIC{tic}.none").touch()


def test_download_survives_lightkurve_stdout_swapping(tmp_path):
    """Regression: lightkurve's suppress_stdout swaps sys.stdout, which broke threaded downloads
    ("I/O operation on closed file" at the first progress message). Downloads now run in
    processes and progress goes to sys.__stdout__. The fake fetch is passed in explicitly: a
    monkeypatch is not seen by spawned workers (macOS), which then queried MAST for real
    (fixed Dec 9, 2026)."""
    from ebatlas.refit_catalog import download_catalog
    cat = Table({"tic_id": list(range(1000, 1060))})
    failed = download_catalog(cat, tmp_path, workers=4, progress_every=10, fetch=_fake_fetch)
    assert failed == [] and len(list(tmp_path.glob("TIC*.none"))) == 60
    print("stdout still usable")                                  # would raise if stdout were closed