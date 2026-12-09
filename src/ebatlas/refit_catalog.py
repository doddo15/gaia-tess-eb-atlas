"""Refit every ephemeris in a catalog from all TESS sectors: resumable, parallel, crash-tolerant.

Outputs (CSV, appended target by target so an interrupted run resumes where it stopped):
  <out>              one row per EB: catalog and refit ephemerides, quality numbers, flags
  <out>_timings.csv  every sector timing (for O-C work)
  <out>_sectors.csv  every sector's status (timed, or why not)
Flags: period_change (|quad_snr| > 5 against the fitted timing jitter), catalog_superseded
(refit period > 3 sigma from the catalog's), variable_depth (depth-scale spread within one
pipeline > 10%), catalog_far_off (first pass needed a whole-orbit search).
"""
from __future__ import annotations

import csv
import time
import traceback
from pathlib import Path

import numpy as np

from .ephemeris import Ephemeris, _wrap
from .planning import DR4_MID_BTJD

SUMMARY_FIELDS = [
    "eb_id", "tic_id", "status", "error",
    "cat_period", "cat_period_err", "cat_t0", "cat_t0_err",
    "refit_period", "refit_period_err", "refit_t0", "refit_t0_err",
    "n_sectors_available", "n_sectors", "first_sector_timed", "last_sector_timed", "baseline_days",
    "chi2_red", "jitter_s", "quad_snr", "period_shift_sigma", "n_outliers", "n_wide", "depth_scale_spread",
    "drift_dr4_mid", "drift_last_sector", "primary_width", "secondary_phase", "secondary_width",
    "authors", "flag_period_change", "flag_catalog_superseded", "flag_variable_depth", "flag_catalog_far_off",
    "elapsed_s",
]
TIMING_FIELDS = ["eb_id", "sector", "author", "exptime", "n_points", "n_in_eclipse", "E", "T", "T_err",
                 "O_C_min", "T_err_min", "depth_scale", "wide"]
SECTOR_FIELDS = ["eb_id", "sector", "author", "exptime", "n_points", "status", "n_in_eclipse", "depth_scale", "wide"]


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def refit_one(row, tess_cache="cache/tess", keep_raw=False, lc_getter=None, oc_dir=None, offline=False):
    """Refit one catalog row (a dict). Returns (summary, timing_rows, sector_rows); never raises."""
    from .ephemeris_fit import refit_ephemeris, oc_figure
    from .tess import fetch_tess_lc, NotDownloaded

    t_start = time.time()
    s = {k: "" for k in SUMMARY_FIELDS}
    s.update(eb_id=row["eb_id"], tic_id=int(row["tic_id"]), cat_period=_f(row["period"]),
             cat_period_err=_f(row["period_err"]), cat_t0=_f(row["t0_btjd"]), cat_t0_err=_f(row["t0_err"]))
    try:
        cat = Ephemeris(_f(row["period"]), _f(row["t0_btjd"]), np.nan_to_num(_f(row["period_err"])),
                        np.nan_to_num(_f(row["t0_err"])))
        getter = lc_getter or (lambda tic: fetch_tess_lc(tic, cache_dir=tess_cache, keep_raw=keep_raw, offline=offline))
        try:
            lc = getter(int(row["tic_id"]))
        except NotDownloaded:
            s.update(status="not_downloaded", elapsed_s=time.time() - t_start)
            return s, [], []
        if lc is None:
            s.update(status="no_tess", elapsed_s=time.time() - t_start)
            return s, [], []
        s["n_sectors_available"] = int(len(np.unique(lc.sector)))
        s["authors"] = ";".join(sorted(set(map(str, lc.author))))
        fit = refit_ephemeris(cat, lc)
        e = fit["ephem"]
        s.update(status=fit["status"], n_sectors=fit["n_sectors"], baseline_days=fit["baseline_days"],
                 chi2_red=fit["chi2_red"], jitter_s=fit["jitter_s"], quad_snr=fit["quad_snr"],
                 period_shift_sigma=fit["period_shift_sigma"], n_outliers=fit["n_outliers"], n_wide=fit["n_wide"],
                 depth_scale_spread=fit["depth_scale_spread"], primary_width=e.primary_width,
                 secondary_phase=e.secondary_phase, secondary_width=e.secondary_width)
        tim = fit["timings"]
        if len(tim):
            s.update(first_sector_timed=int(np.min(tim["sector"])), last_sector_timed=int(np.max(tim["sector"])))
        if fit["status"] == "ok":
            s.update(refit_period=e.period, refit_period_err=e.period_err, refit_t0=e.t0, refit_t0_err=e.t0_err,
                     drift_dr4_mid=float(_wrap(cat.phase(DR4_MID_BTJD) - e.phase(DR4_MID_BTJD))),
                     drift_last_sector=float(_wrap(cat.phase(np.max(tim["T"])) - e.phase(np.max(tim["T"])))))
            s.update(flag_period_change=bool(abs(_f(fit["quad_snr"])) > 5),
                     flag_catalog_superseded=bool(abs(_f(fit["period_shift_sigma"])) > 3),
                     flag_variable_depth=bool(_f(fit["depth_scale_spread"]) > 0.10),
                     flag_catalog_far_off=bool(fit["n_wide"] > 0))
            if oc_dir and (s["flag_period_change"] or s["flag_variable_depth"] or s["flag_catalog_far_off"]):
                Path(oc_dir).mkdir(parents=True, exist_ok=True)
                oc_figure(fit, Path(oc_dir) / f"{row['eb_id']}_oc.png", title=row["eb_id"])
        timing_rows = [{"eb_id": row["eb_id"], **{k: r[k] for k in TIMING_FIELDS[1:] if k in tim.colnames}} for r in tim]
        st = fit["sector_status"]
        sector_rows = [{"eb_id": row["eb_id"], **{k: r[k] for k in SECTOR_FIELDS[1:] if k in st.colnames}} for r in st]
        s["elapsed_s"] = time.time() - t_start
        return s, timing_rows, sector_rows
    except Exception as exc:
        s.update(status="error", error=f"{type(exc).__name__}: {exc}"[:300], elapsed_s=time.time() - t_start)
        s["error"] += " | " + traceback.format_exc().strip().splitlines()[-2][:200]
        return s, [], []


class _Appender:
    def __init__(self, path, fields):
        self.path = Path(path); self.fields = fields
        new = not self.path.exists()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.fh = open(self.path, "a", newline="")
        self.w = csv.DictWriter(self.fh, fieldnames=fields, extrasaction="ignore")
        if new:
            self.w.writeheader()

    def write(self, rows):
        for r in rows:
            self.w.writerow(r)
        self.fh.flush()

    def close(self):
        self.fh.close()


def done_ids(path, skip_status=()):
    """eb_ids already in `path`, except rows whose status is in skip_status (those get retried)."""
    p = Path(path)
    if not p.exists():
        return set()
    with open(p, newline="") as fh:
        return {r["eb_id"] for r in csv.DictReader(fh) if r.get("status") not in skip_status}


def shard(cat, index, n):
    """Rows of `cat` for shard `index` of `n`, interleaved: the catalog is sorted by period,
    so contiguous blocks would give some array tasks all the slow long-period systems."""
    if n <= 1:
        return cat
    if not 0 <= index < n:
        raise ValueError(f"shard index {index} not in 0..{n - 1}")
    return cat[np.arange(len(cat)) % n == index]


def part_path(out, index, n):
    """Per-shard output file, <stem>_part007of050.csv (no two array tasks share a file)."""
    out = Path(out)
    return out if n <= 1 else out.with_name(f"{out.stem}_part{index:03d}of{n:03d}{out.suffix}")


def _download_one(t, tess_cache, keep_raw, fetch=None):
    """Fetch one TIC into the cache (runs in a worker process). Never raises."""
    if fetch is None:
        from .tess import fetch_tess_lc as fetch
    try:
        fetch(t, cache_dir=tess_cache, keep_raw=keep_raw)
        return t, None
    except Exception as exc:
        return t, f"{type(exc).__name__}: {exc}"


def download_catalog(cat, tess_cache="cache/tess", workers=2, keep_raw=False, progress_every=25, fetch=None):
    """Only fill the TESS cache (needs internet). Resumable: cached targets are skipped.

    Returns [(tic, error message)] for failures; rerunning retries exactly those.
    Keep `workers` small (2-4): MAST is a shared service.

    Downloads run in separate *processes*, not threads: lightkurve silences its output
    by temporarily replacing sys.stdout, which is not thread-safe. With threads, one
    download can "restore" another's already-closed stand-in, leaving the whole
    program's stdout closed ("I/O operation on closed file").

    `fetch` replaces tess.fetch_tess_lc (tests). It is handed to the workers explicitly, because
    with spawn (the macOS default) workers start fresh and a monkeypatched module is not seen.
    """
    from concurrent.futures import ProcessPoolExecutor, as_completed

    cache = Path(tess_cache)
    tics = sorted({int(t) for t in cat["tic_id"]})
    todo = [t for t in tics if not (cache / f"TIC{t}.npz").exists() and not (cache / f"TIC{t}.none").exists()]
    _say(f"{len(tics) - len(todo)} TICs already cached, {len(todo)} to download into {cache}")
    t0, failed = time.time(), []
    with ProcessPoolExecutor(max_workers=max(1, workers)) as ex:
        futs = [ex.submit(_download_one, t, str(tess_cache), keep_raw, fetch) for t in todo]
        for i, fu in enumerate(as_completed(futs), 1):
            t, err = fu.result()
            if err:
                failed.append((t, err))
            if i % progress_every == 0 or i == len(todo):
                _progress(i, len(todo), t0, n_failed=len(failed))
    if failed:
        _say(f"{len(failed)} downloads failed; rerun the same command to retry them. "
             f"First: TIC {failed[0][0]}: {failed[0][1][:150]}")
    else:
        _say("all downloads done")
    return failed


def refit_catalog(cat, out, workers=4, tess_cache="cache/tess", keep_raw=False, lc_getter=None,
                  oc_dir=None, progress_every=25, offline=False):
    """Refit every row of a unified catalog (rows with has_ephemeris only). Resumes from `out`.

    `offline`: read the TESS cache only (compute nodes without internet). Targets missing
    from the cache get status 'not_downloaded'; those, and 'error' rows, are retried on the
    next run instead of counting as done.
    """
    out = Path(out)
    stem = out.with_suffix("")
    todo_rows = [{k: r[k] for k in cat.colnames} for r in cat
                 if ("has_ephemeris" not in cat.colnames or r["has_ephemeris"])]
    done = done_ids(out, skip_status=("not_downloaded", "error"))
    todo_rows = [r for r in todo_rows if r["eb_id"] not in done]
    print(f"{len(done)} already done, {len(todo_rows)} to refit")
    summ = _Appender(out, SUMMARY_FIELDS)
    tim = _Appender(f"{stem}_timings.csv", TIMING_FIELDS)
    sec = _Appender(f"{stem}_sectors.csv", SECTOR_FIELDS)
    t0 = time.time()
    try:
        if workers <= 1 or lc_getter is not None:
            results = (refit_one(r, tess_cache, keep_raw, lc_getter, oc_dir, offline) for r in todo_rows)
            for i, (s, tr, sr) in enumerate(results, 1):
                summ.write([s]); tim.write(tr); sec.write(sr)
                if i % progress_every == 0:
                    _progress(i, len(todo_rows), t0)
        else:
            from concurrent.futures import ProcessPoolExecutor, as_completed
            with ProcessPoolExecutor(max_workers=workers) as ex:
                futs = [ex.submit(refit_one, r, tess_cache, keep_raw, None, oc_dir, offline) for r in todo_rows]
                for i, fu in enumerate(as_completed(futs), 1):
                    s, tr, sr = fu.result()
                    summ.write([s]); tim.write(tr); sec.write(sr)
                    if i % progress_every == 0:
                        _progress(i, len(todo_rows), t0)
    finally:
        summ.close(); tim.close(); sec.close()
    return out


def _say(msg):
    """Print to the real terminal (sys.__stdout__): libraries that swap sys.stdout can't break it."""
    import sys
    out = sys.__stdout__ if sys.__stdout__ is not None and not sys.__stdout__.closed else sys.stderr
    print(msg, file=out, flush=True)


def _progress(i, n, t0, n_failed=0):
    el = time.time() - t0
    extra = f", {n_failed} failed so far" if n_failed else ""
    _say(f"  {i}/{n} done, {el / 60:.1f} min elapsed, ~{el / i * (n - i) / 60:.0f} min left{extra}")


def merge_parts(out, pattern=None):
    """Combine per-shard outputs (summary, timings, sectors) into single files next to `out`.

    The last row per eb_id wins, so a target retried in a later run (not_downloaded or
    error first, ok later) appears once with its final result; timings and sector rows
    are kept one per (eb_id, sector) from the latest run.
    """
    import glob
    out = Path(out)
    stem = out.with_suffix("")
    pattern = pattern or f"{stem}_part*of*{out.suffix}"
    parts = sorted(p for p in glob.glob(str(pattern)) if not p.endswith(("_timings.csv", "_sectors.csv")))
    if not parts:
        raise FileNotFoundError(f"no part files match {pattern}")
    summary = {}
    for p in parts:
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                summary[r["eb_id"]] = r
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=SUMMARY_FIELDS, extrasaction="ignore"); w.writeheader()
        for k in sorted(summary):
            w.writerow(summary[k])
    for kind, fields in (("timings", TIMING_FIELDS), ("sectors", SECTOR_FIELDS)):
        rows = {}
        for p in parts:
            q = Path(p).with_name(Path(p).stem + f"_{kind}.csv")
            if q.exists():
                with open(q, newline="") as fh:
                    for r in csv.DictReader(fh):
                        rows.setdefault(r["eb_id"], {})[r["sector"]] = r
        with open(f"{stem}_{kind}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore"); w.writeheader()
            for k in sorted(rows):
                if k in summary:
                    for sec in sorted(rows[k], key=lambda x: int(float(x))):
                        w.writerow(rows[k][sec])
    n_ok = sum(1 for r in summary.values() if r["status"] == "ok")
    print(f"merged {len(parts)} parts: {len(summary)} EBs ({n_ok} ok) -> {out}")
    return out