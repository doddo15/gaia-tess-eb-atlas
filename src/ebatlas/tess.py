"""TESS light curves from every available pipeline, one per sector.

`fetch_tess_lc` returns a `TessLC`: a tuple (t, flux, flux_err, sector, exptime, author)
so code that only needs (t, flux, ...) can keep indexing [0], [1]. Per sector, the
preferred product is chosen by AUTHOR_PRIORITY and then by cadence (see
`select_products`). Each sector is normalised by its own median; upward outliers are
clipped, never downward ones (eclipses).

Why several pipelines: SPOC 2-min data exist only for pre-selected targets, so many
EBs have them in a few sectors at most; TESS-SPOC and QLP light curves come from the
full-frame images and cover far more sectors, which is what an ephemeris refit needs.
FFI cadence is 1800 s (cycles 1-2), 600 s (3-4) and 200 s (5+); `exptime` lets later
steps account for the resulting smearing.
"""
from __future__ import annotations

import os
import re
import tempfile
import warnings
from collections import namedtuple
from pathlib import Path

import numpy as np

TessLC = namedtuple("TessLC", "t flux err sector exptime author")

AUTHOR_PRIORITY = ("SPOC", "TESS-SPOC", "QLP")
PREFERRED_CADENCE = {"SPOC": (120.0, 20.0)}     # within SPOC, 2-min before 20-s (same photometry, 6x fewer points)


def _sector_of(mission):
    m = re.search(r"(\d+)", str(mission))
    return int(m.group(1)) if m else -1


def select_products(rows, authors=AUTHOR_PRIORITY):
    """Choose one product per sector.

    rows: iterable of dicts with keys index, sector, author, exptime (s).
    Order: author priority, then PREFERRED_CADENCE for that author, then shortest exptime.
    Returns the chosen rows sorted by sector.
    """
    rank_a = {a: i for i, a in enumerate(authors)}
    best = {}
    for r in rows:
        a = str(r["author"])
        if a not in rank_a or r["sector"] < 0:
            continue
        pref = PREFERRED_CADENCE.get(a, ())
        cad_rank = pref.index(float(r["exptime"])) if float(r["exptime"]) in pref else len(pref)
        key = (rank_a[a], cad_rank, float(r["exptime"]))
        if r["sector"] not in best or key < best[r["sector"]][0]:
            best[r["sector"]] = (key, r)
    return [best[s][1] for s in sorted(best)]


def save_compact(lc, path):
    """Write a TessLC as a compressed .npz (times float64, fluxes float32): ~10x smaller than the FITS files."""
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    authors = np.asarray(lc.author).astype(str)
    names, codes = np.unique(authors, return_inverse=True)
    # unique temporary name per writer: two processes saving the same TIC (TEBC lists some
    # TICs twice) must not share a temp file, or one rename fails
    import uuid
    tmp = path.with_name(f"{path.stem}.{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp.npz")
    np.savez_compressed(tmp, t=np.asarray(lc.t, float), flux=np.asarray(lc.flux, np.float32),
                        err=np.asarray(lc.err, np.float32), sector=np.asarray(lc.sector, np.int16),
                        exptime=np.asarray(lc.exptime, np.float32), author_code=codes.astype(np.uint8),
                        author_names=names)
    os.replace(tmp, path)                 # atomic: parallel workers never see half-written files


def load_compact(path):
    d = np.load(path, allow_pickle=False)
    names = d["author_names"]
    return TessLC(d["t"], d["flux"].astype(float), d["err"].astype(float), d["sector"].astype(int),
                  d["exptime"].astype(float), names[d["author_code"]].astype(object))


class NotDownloaded(Exception):
    """Offline mode: the target is not in the cache (neither data nor a no-data marker)."""


def fetch_tess_lc(tic_id, authors=AUTHOR_PRIORITY, quality_bitmask="default", sigma_upper=5.0,
                  sectors=None, cache_dir=None, keep_raw=False, offline=False):
    """All sectors of TESS photometry for one TIC, one product per sector, or None.

    `sectors` optionally restricts to a list of sector numbers. With `cache_dir`, the
    result is stored as <cache_dir>/TIC<id>.npz and reused (a TIC<id>.none marker
    records targets with no data). Unless `keep_raw`, the FITS files are downloaded to a
    temporary folder inside cache_dir and deleted afterwards, instead of accumulating in
    lightkurve's own cache. With `offline`, only the cache is read (for compute nodes
    without internet): a target that was never downloaded raises NotDownloaded.
    """
    cache = Path(cache_dir) if cache_dir else None
    if cache is not None and sectors is None:
        npz, none = cache / f"TIC{int(tic_id)}.npz", cache / f"TIC{int(tic_id)}.none"
        if npz.exists():
            return load_compact(npz)
        if none.exists():
            return None
        if offline:
            raise NotDownloaded(f"TIC {int(tic_id)} not in {cache}")
    elif offline:
        raise NotDownloaded("offline mode needs cache_dir and no sector selection")
    import lightkurve as lk
    if cache is not None and sectors is None:
        cache.mkdir(parents=True, exist_ok=True)
        lc = _fetch(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, cache, keep_raw)
        if lc is None:
            none.touch()
        else:
            save_compact(lc, npz)
        return lc
    return _fetch(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, cache, keep_raw)


def _fetch(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, cache, keep_raw):
    if keep_raw or cache is None:
        return _fetch_into(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, None)
    with tempfile.TemporaryDirectory(dir=cache, prefix="dl_") as tmp:
        return _fetch_into(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, tmp)


def _fetch_into(lk, tic_id, authors, quality_bitmask, sigma_upper, sectors, download_dir):

    sr = lk.search_lightcurve(f"TIC {int(tic_id)}", mission="TESS")
    if len(sr) == 0:
        return None
    exptimes = np.atleast_1d(getattr(sr.exptime, "value", sr.exptime)).astype(float)
    rows = [{"index": i, "sector": _sector_of(sr.mission[i]), "author": str(sr.author[i]),
             "exptime": float(exptimes[i])} for i in range(len(sr))]
    chosen = select_products(rows, authors)
    if sectors is not None:
        chosen = [r for r in chosen if r["sector"] in set(sectors)]
    if not chosen:
        return None

    parts, failed = [], []
    for r in chosen:
        lc, last_exc = None, None
        for attempt in range(3):                      # transient MAST/network errors: retry with backoff
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    kw = {"download_dir": download_dir} if download_dir else {}
                    lc = sr[r["index"]].download(quality_bitmask=quality_bitmask, **kw)
                last_exc = None
                break
            except Exception as exc:
                last_exc = exc
                import time
                time.sleep(5 * (attempt + 1))
        if last_exc is not None:                      # one bad file should not lose the target
            warnings.warn(f"TIC {tic_id} sector {r['sector']} ({r['author']}): download failed ({last_exc})")
            failed.append(int(r["sector"]))
            continue
        if lc is None:
            continue
        lc = lc.remove_nans()
        if len(lc) < 10:
            continue
        lc = lc.normalize()
        if sigma_upper:
            lc = lc.remove_outliers(sigma_lower=float("inf"), sigma_upper=sigma_upper)
        n = len(lc)
        parts.append((np.asarray(lc.time.value, float), np.asarray(lc.flux.value, float),
                      np.asarray(lc.flux_err.value, float), np.full(n, r["sector"]),
                      np.full(n, r["exptime"]), np.full(n, r["author"], dtype=object)))
    if not parts:
        if failed:                                    # products exist but none could be fetched: not "no data"
            raise RuntimeError(f"TIC {tic_id}: all {len(failed)} sector downloads failed (will retry next run)")
        return None
    cat = [np.concatenate([p[k] for p in parts]) for k in range(6)]
    o = np.argsort(cat[0])
    out = TessLC(*[c[o] for c in cat])
    if failed:
        warnings.warn(f"TIC {tic_id}: cached without sectors {failed} (downloads failed); "
                      f"delete its .npz to retry them")
    return out


def as_tesslc(lc):
    """Accept old-style (t, f, e) tuples too: treat them as one sector with unknown exposure."""
    if lc is None or isinstance(lc, TessLC):
        return lc
    t = np.asarray(lc[0], float); f = np.asarray(lc[1], float)
    e = np.asarray(lc[2], float) if len(lc) > 2 and lc[2] is not None else np.full(t.size, np.nan)
    return TessLC(t, f, e, np.zeros(t.size, int), np.full(t.size, 120.0), np.full(t.size, "unknown", dtype=object))
