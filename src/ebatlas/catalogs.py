"""Load TESS EB catalogs into one unified schema.

Each catalog gets either a simple column mapping (CATALOG_MAPPINGS) or a
dedicated reader when its file needs special handling (READERS: TEBC, the TESS
M&M catalog). Default file locations per catalog are in paths.py.
Rows are keyed by `eb_id`, not `tic_id`: one TIC can host more than one
catalogued EB signal.
"""
from __future__ import annotations

import csv

import numpy as np
from astropy.table import Table

from .ephemeris import Ephemeris

UNIFIED_COLUMNS = [
    "eb_id", "tic_id", "ra", "dec", "tmag",
    "period", "period_err", "t0_btjd", "t0_err",
    "primary_width", "secondary_phase", "secondary_width",
    "morph_coeff", "source_catalog",
]

# Precision floors: catalogs round uncertainties, so a published 0 means "below the last digit".
PERIOD_ERR_FLOOR = 5e-8   # TEBC periods are given to 1e-7 d
T0_ERR_FLOOR = 5e-7       # TEBC bjd0 given to 1e-6 d

CATALOG_MAPPINGS = {
    "example": {
        "tic_id": "tic_id", "period": "period", "period_err": "period_err",
        "t0_btjd": "t0", "t0_err": "t0_err", "primary_width": "w1",
        "secondary_phase": "phi2", "secondary_width": "w2",
        "_t0_offset": 0.0,  # amount to SUBTRACT to get BTJD (2457000 if t0 is BJD)
    },
    "tess10k": None,    # Kostov et al. 2025 -- TODO
}


def _num(values):
    out = np.full(len(values), np.nan)
    for i, v in enumerate(values):
        try:
            out[i] = float(v)
        except (TypeError, ValueError):
            pass
    return out


def read_tebc(path):
    """Read the TESS Eclipsing Binary Catalog export (Prsa et al. 2022).

    Quirks handled (all checked against the 4584-row export):
    * every data row has a trailing comma (24 fields vs 23 header names);
    * fields have leading spaces; TIC IDs are zero-padded strings;
    * `bjd0` is already BTJD (matches each EB's first-sector start time);
    * `tic__glat` / `tic__glon` are swapped: `tic__glat` holds Galactic
      longitude l and `tic__glon` holds latitude b (verified with astropy);
    * `morph_coeff` uses -1 as a missing-value sentinel;
    * no eclipse widths or secondary phases -- measure them from TESS
      light curves with `ebatlas.eclipses.measure_eclipses`;
    * six TICs appear twice (two entries with similar periods). Both are
      kept, with eb_id suffixes "TIC<id>.01", ".02".
    """
    with open(path, newline="") as fh:
        rows = list(csv.reader(fh, skipinitialspace=True))
    header, data = rows[0], rows[1:]
    cols = {h: [r[i].strip() if i < len(r) else "" for r in data] for i, h in enumerate(header)}

    n = len(data)
    tic = np.array([int(x) for x in cols["tic__tess_id"]], dtype=np.int64)
    seen = {}
    eb_id = []
    for t in tic:
        seen[t] = seen.get(t, 0) + 1
        eb_id.append(f"TIC{t}.{seen[t]:02d}")

    morph = _num(cols["morph_coeff"])
    morph[morph < 0] = np.nan

    out = Table()
    out["eb_id"] = eb_id
    out["tic_id"] = tic
    out["ra"] = _num(cols["tic__ra"])
    out["dec"] = _num(cols["tic__dec"])
    out["tmag"] = _num(cols["tic__Tmag"])
    out["period"] = _num(cols["period"])
    out["period_err"] = np.fmax(_num(cols["period_uncert"]), PERIOD_ERR_FLOOR)
    out["t0_btjd"] = _num(cols["bjd0"])
    out["t0_err"] = np.fmax(_num(cols["bjd0_uncert"]), T0_ERR_FLOOR)
    out["primary_width"] = np.full(n, np.nan)
    out["secondary_phase"] = np.full(n, np.nan)   # unknown, not assumed 0.5
    out["secondary_width"] = np.full(n, np.nan)
    out["morph_coeff"] = morph
    out["source_catalog"] = ["tebc"] * n
    # Extras kept for later use
    out["glon"] = _num(cols["tic__glat"])          # sic: swapped in export
    out["glat"] = _num(cols["tic__glon"])
    out["teff"] = _num(cols["tic__teff"])
    out["logg"] = _num(cols["tic__logg"])
    out["sectors"] = cols["sectors"]
    out["tebc_flags"] = cols["flags"]
    # A missing t0 or period error means we cannot propagate the ephemeris.
    out["has_ephemeris"] = np.isfinite(out["t0_btjd"]) & np.isfinite(_num(cols["period_uncert"]))
    return out


# --- TESS M&M catalog (Oddo et al. 2026) ------------------------------------------------------
MMS_PERIOD_ERR = 5e-7       # periods published to 1e-6 d without uncertainties: half the last digit
MMS_T0_ERR = 5e-5           # epochs published to 1e-4 d
MMS_T0_ERR_COARSE = 0.05    # epochs ending in .x000 (rounded to 0.1 d or coarser)
MMS_WIDTH_CAP = 0.6         # widths (days) of exactly 0.6000 are a fit bound, not a measurement
MMS_SHARED_RADIUS = 120.0   # arcsec: neighbouring TICs with the same period share one signal
MMS_SHARED_DP = 1e-4        # ... "same period": relative difference below this
MMS_TABLE_TITLES = {"observables": "Observables", "eclipses": "Eclipse and orbital properties",
                    "physical": "Physical properties"}


def _mms_tables(path):
    """The M&M tables in `path` (a folder, or any file in it), recognised by their 'Table:' line."""
    from pathlib import Path
    p = Path(path)
    folder = p if p.is_dir() else p.parent
    found = {}
    for f in sorted(folder.iterdir()):
        if not f.is_file():
            continue
        try:
            with open(f, errors="replace") as fh:
                head = [next(fh, "") for _ in range(6)]
        except OSError:
            continue
        title = next((h.split(":", 1)[1].strip() for h in head if h.startswith("Table:")), "")
        for key, prefix in MMS_TABLE_TITLES.items():
            if title.startswith(prefix):
                found.setdefault(key, f)
    missing = [MMS_TABLE_TITLES[k] for k in ("observables", "eclipses") if k not in found]
    if missing:
        raise FileNotFoundError(f"no M&M table(s) titled {missing} in {folder}: put the paper's "
                                "machine-readable Tables 1-3 there (any file names)")
    return found


def _masked(v):
    return v is None or np.ma.is_masked(v)


def _fval(v):
    if _masked(v):
        return np.nan
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def read_tess_mms(path):
    """Read the TESS M&M catalog (Oddo et al. 2026, ApJ 996, 82; Table 1 from the erratum).

    `path`: the folder holding the paper's machine-readable tables, or any file in it. Each table
    is recognised by its 'Table:' title line, so file names do not matter. Tables 1 (observables)
    and 2 (eclipse and orbital properties) are required; Table 3 (physical properties) is optional.

    Quirks handled (all checked against the 1291-system tables):
    * eclipse widths are in days (the header says so, and width/period matches the width expected
      from the Table 3 radii and masses in every period range); converted to phase units;
    * 16 widths (7 primary, 9 secondary) are exactly 0.6000 d, 2-5x the physical width: a fit
      bound. Set to NaN, so the atlas measures them from TESS, and flagged *_width_cap;
    * no period or epoch uncertainties: period_err and t0_err are half the last published digit
      (5e-7 d, 5e-5 d), i.e. lower limits. Use the refit (04-07) for real uncertainties;
    * two epochs end in .x000 (rounded to 0.1 d or coarser): t0_err 0.05 d, flagged t0_coarse;
    * TIC 354051137 is in Tables 2 and 3 twice: identical rows in Table 2 (kept once), different
      masses in Table 3 (first kept, flagged physical_rows_differ);
    * 10 pairs of TICs 4-19" apart list the same period: one eclipse signal seen in two blended
      TESS apertures. Both are kept, each flagged shared_signal:TIC<other>; Gaia can tell which
      star eclipses;
    * Table 1 repeats a few sector numbers ("66, 66"): sectors are stored unique, sorted and
      ';'-joined, as for TEBC;
    * the Gaia DR3 ID from Table 1 is kept as `dr3_source_id`, which stage 1
      (crossmatch.prepare_dr3_crossmatch) uses directly (match_method 'catalog').
    Extra columns: dr3_source_id, gmag, hmag, distance_pc, ruwe, contamination_ratio,
    high_contamination, sectors, other_catalogs, primary_depth, secondary_depth, ecc, teff_ratio,
    teff (primary, SED fit), teff2, r1, r2, m1, m2, av, feh, sep_au, sed_chi2, mms_flags.
    """
    files = _mms_tables(path)
    t1 = Table.read(files["observables"], format="ascii.mrt")
    t2 = Table.read(files["eclipses"], format="ascii.mrt")
    t3 = Table.read(files["physical"], format="ascii.mrt") if "physical" in files else None

    obs = {int(r["TIC"]): r for r in t1}
    phys, phys_differ = {}, set()
    for r in (t3 if t3 is not None else []):
        tic = int(r["TIC"])
        if tic in phys:
            if [str(x) for x in phys[tic]] != [str(x) for x in r]:
                phys_differ.add(tic)
            continue
        phys[tic] = r

    seen_rows, per_tic, rows = set(), {}, []
    for r in t2:
        tic = int(r["TIC"])
        key = (tic, str(r["Period"]), str(r["Epoch"]))
        if key in seen_rows:                 # exact duplicate row (TIC 354051137)
            continue
        seen_rows.add(key)
        per_tic[tic] = per_tic.get(tic, 0) + 1
        o, x = obs.get(tic), phys.get(tic)
        flags = []
        P, t0 = _fval(r["Period"]), _fval(r["Epoch"])
        widths = {}
        for k, c in (("primary_width", "PWidth"), ("secondary_width", "SWidth")):
            w = _fval(r[c])
            if np.isclose(w, MMS_WIDTH_CAP):
                flags.append(k.replace("_width", "") + "_width_cap")
                w = np.nan
            widths[k] = w / P if np.isfinite(w) and P > 0 else np.nan
        coarse = np.isfinite(t0) and round(t0 * 1e4) % 1000 == 0
        if coarse:
            flags.append("t0_coarse")
        if tic in phys_differ:
            flags.append("physical_rows_differ")
        gaia = str(o["Gaia"]).split()[-1] if o is not None and not _masked(o["Gaia"]) else ""
        sectors = ""
        if o is not None and not _masked(o["Sectors"]):
            sectors = ";".join(str(s) for s in sorted({int(s) for s in str(o["Sectors"]).split(",") if s.strip()}))
        cats = ""
        if o is not None and not _masked(o["Catalogs"]):
            cats = ";".join(s.strip(" '\"") for s in str(o["Catalogs"]).split(",") if s.strip(" '\""))
        g = lambda t, c: _fval(t[c]) if t is not None and c in t.colnames else np.nan
        rows.append(dict(
            eb_id=f"TIC{tic}.{per_tic[tic]:02d}", tic_id=tic,
            ra=g(o, "RAdeg"), dec=g(o, "DEdeg"), tmag=g(o, "Tmag"),
            period=P, period_err=MMS_PERIOD_ERR, t0_btjd=t0, t0_err=MMS_T0_ERR_COARSE if coarse else MMS_T0_ERR,
            primary_width=widths["primary_width"], secondary_phase=_fval(r["Phase"]),
            secondary_width=widths["secondary_width"], morph_coeff=np.nan, source_catalog="tess_mms",
            dr3_source_id=int(gaia) if gaia.isdigit() else -1,
            gmag=g(o, "Gmag"), hmag=g(o, "Hmag"), distance_pc=g(o, "Dis"), ruwe=g(o, "RUWE"),
            contamination_ratio=g(o, "contratio"),
            high_contamination=o is not None and str(o["Contam"]).strip() == "True",
            sectors=sectors, other_catalogs=cats,
            primary_depth=_fval(r["PDepth"]), secondary_depth=_fval(r["SDepth"]), ecc=_fval(r["e"]),
            teff_ratio=_fval(r["Ratio"]), teff=g(x, "PTeff"), teff2=g(x, "STeff"),
            r1=g(x, "PRad"), r2=g(x, "SRad"), m1=g(x, "PMass"), m2=g(x, "SMass"),
            av=g(x, "AV"), feh=g(x, "[Fe/H]"), sep_au=g(x, "Sep"), sed_chi2=g(x, "ChiSq"),
            mms_flags=flags))

    # One signal in two blended apertures: neighbours with the same period
    ra = np.array([d["ra"] for d in rows]); dec = np.array([d["dec"] for d in rows])
    per = np.array([d["period"] for d in rows])
    ok = np.flatnonzero(np.isfinite(ra) & np.isfinite(dec))
    if len(ok) > 1:
        from astropy import units as u
        from astropy.coordinates import SkyCoord
        c = SkyCoord(ra[ok] * u.deg, dec[ok] * u.deg)
        i1, i2, _, _ = c.search_around_sky(c, MMS_SHARED_RADIUS * u.arcsec)
        for a, b in zip(ok[i1], ok[i2]):
            if a != b and rows[a]["tic_id"] != rows[b]["tic_id"] and \
                    abs(per[a] / per[b] - 1) < MMS_SHARED_DP:
                rows[a]["mms_flags"].append(f"shared_signal:TIC{rows[b]['tic_id']}")

    out = Table()
    for c in rows[0]:
        out[c] = [";".join(d[c]) if c == "mms_flags" else d[c] for d in rows]
    out["tic_id"] = np.asarray(out["tic_id"], np.int64)
    out["dr3_source_id"] = np.asarray(out["dr3_source_id"], np.int64)
    out["has_ephemeris"] = np.isfinite(out["period"]) & np.isfinite(out["t0_btjd"])
    return out


READERS = {"tebc": read_tebc, "tess_mms": read_tess_mms}


def load_catalog(path, name, mapping=None, fmt=None):
    """Return an astropy Table in the unified schema."""
    if name in READERS and mapping is None:
        return READERS[name](path)
    mapping = mapping or CATALOG_MAPPINGS.get(name)
    if mapping is None:
        raise NotImplementedError(
            f"No reader or column mapping for catalog {name!r} yet; add one to catalogs.py."
        )
    raw = Table.read(path, format=fmt)
    out = Table()
    n = len(raw)
    for col in UNIFIED_COLUMNS:
        if col in ("eb_id", "source_catalog"):
            continue
        src = mapping.get(col)
        if src is not None and src in raw.colnames:
            out[col] = np.asarray(raw[src], dtype=None if col == "tic_id" else float)
        else:
            out[col] = np.full(n, np.nan)
    out["t0_btjd"] = out["t0_btjd"] - mapping.get("_t0_offset", 0.0)
    out["tic_id"] = np.asarray(out["tic_id"]).astype(np.int64)
    seen = {}
    ids = []
    for t in out["tic_id"]:
        seen[t] = seen.get(t, 0) + 1
        ids.append(f"TIC{t}.{seen[t]:02d}")
    out["eb_id"] = ids
    out["source_catalog"] = [name] * n
    has = np.isfinite(out["t0_btjd"]) & np.isfinite(out["period"])
    out["has_ephemeris"] = has
    return out


def row_to_ephemeris(row, **overrides):
    """Build an Ephemeris from one unified-schema row (NaN -> unset).

    `overrides` (e.g. widths measured from the TESS light curve) take
    precedence over catalog values.
    """
    def val(k, default=None):
        if k in overrides and overrides[k] is not None:
            return float(overrides[k])
        if k not in row.colnames:
            return default
        v = row[k]
        return default if v is None or not np.isfinite(v) else float(v)

    return Ephemeris(
        period=float(row["period"]), t0=float(row["t0_btjd"]),
        period_err=val("period_err", 0.0), t0_err=val("t0_err", 0.0),
        primary_width=val("primary_width"),
        secondary_phase=val("secondary_phase", 0.5),
        secondary_width=val("secondary_width"),
    )


def apply_refit(cat, refit, require_status="ok", grades=("A", "B")):
    """Copy of `cat` with ephemerides replaced by refit ones (matched on eb_id).

    `refit`: table or path from scripts/04_refit_tebc.py or 07_grade_refit.py. Rows whose refit
    status is not `require_status`, or (graded files) whose grade is not in `grades`, keep the
    catalog ephemeris. Adds `ephem_source` ('refit'|'catalog')
    and copies measured eclipse geometry when the catalog has none.
    """
    if not isinstance(refit, Table):
        refit = Table.read(refit)
    use = lambda r: (str(r["status"]) == require_status and
                     ("refit_grade" not in refit.colnames or str(r["refit_grade"]) in grades))
    by = {str(r["eb_id"]): r for r in refit if use(r)}
    out = cat.copy()
    src, grades_col = [], []
    for i, r in enumerate(out):
        x = by.get(str(r["eb_id"]))
        val = lambda c: (np.nan if (x is None or np.ma.is_masked(x[c]) or str(x[c]).strip() == "")
                         else float(x[c]))
        if x is None or not (np.isfinite(val("refit_period")) and np.isfinite(val("refit_t0"))):
            src.append("catalog"); grades_col.append(""); continue   # no usable refit: keep the catalog ephemeris
        out["period"][i], out["t0_btjd"][i] = val("refit_period"), val("refit_t0")
        for col, rc in (("period_err", "refit_period_err"), ("t0_err", "refit_t0_err")):
            if np.isfinite(val(rc)):
                out[col][i] = val(rc)
        for col in ("primary_width", "secondary_phase", "secondary_width"):
            if col in refit.colnames and not np.isfinite(out[col][i]) and np.isfinite(x[col]):
                out[col][i] = float(x[col])
        src.append("refit")
        grades_col.append(str(x["refit_grade"]) if "refit_grade" in refit.colnames else "")
    out["ephem_source"] = src
    out["refit_grade"] = grades_col
    return out
