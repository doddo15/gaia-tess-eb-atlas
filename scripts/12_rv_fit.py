"""Fit Gaia DR4 epoch radial velocities on the TESS ephemerides: semi-amplitudes and masses.

    python scripts/12_rv_fit.py                              # TEBC: all targets from step 11 -> atlas/tebc/rv/
    python scripts/12_rv_fit.py --only sb2                   # double-lined systems only (masses)
    python scripts/12_rv_fit.py --limit 20                   # a first look
    python scripts/12_rv_fit.py --cached-only                # no archive calls
    python scripts/12_rv_fit.py --name tess_mms           # M&M catalog: atlas/tess_mms/rv/
    python scripts/12_rv_fit.py --name tess_mms --all-epoch-rv --cached-only --refit none
                                                             # every M&M with epoch RVs, Gaia orbit or not

Targets come from step 11 (<atlas>/orbits/orbits.csv): sources with a spectroscopic Gaia solution
(SB1, SB2, combined eclipsing+spectroscopic, astro+spectro, or rvs_two_body_orbit) whose period
matches TESS, on EBs the triage does not call off target. Double-lined ones go first.

--all-epoch-rv adds every other catalog EB that has a DR4 source with epoch RVs (data/<name>/
dr4_xmatch.ecsv: flag_has_epoch_rv where the file has it), whether or not Gaia found an orbit
(gaia_type 'none'): Gaia publishes epoch RVs for almost every M&M but orbits for very few, and the
TESS ephemeris is what Gaia's own period search lacks. Their DOUBLE files are tried first, then
SINGLE. --only applies to the step-11 targets only. Fetching ~1,300 sources by DataLink is slow:
after the mirror import every epoch-RV file is already cached, so use --cached-only.

Epoch RVs are fetched through DataLink (EPOCH_PARAMETERS_RVS_DOUBLE for double-lined sources,
EPOCH_PARAMETERS_RVS_SINGLE for the rest and for any double-lined source without DOUBLE data),
cached per source in cache/dr4_epoch_rvs/, batches of 10, resumable like prefetch_dr4.py.

Each source is fitted with the TESS period and primary-eclipse time fixed (orbits.fit_epochs):
transits inside the TESS eclipses are left out (distorted spectra; --keep-eclipse-points keeps
them), and for double-lined data so are transits where the two stars' velocities differ by less
than --min-sep km/s (default 50: blended lines); Gaia's primary and secondary labels are swapped
per transit where that fits better; outliers are clipped at 5x the robust scatter; errors are
rescaled so the circular fit has chi2_red >= 1; an eccentric orbit replaces the circular one only
if it wins by ΔBIC > 10 with the TESS light curve as a prior (e cos ω from the secondary-eclipse
phase, e sin ω from the eclipse widths, e below the limit set by the primary-eclipse width); and
the components are labelled so that star 1 is the one eclipsed at the primary eclipse. Where Gaia's solution period is twice the TESS
one, 2 × P_TESS is tried too (the TESS period may be half the true one). True masses use the
inclination of Gaia's own eclipsing-binary solution when there is one.

--bary: whether to add obs_time_bary_corr to obs_time_rv. 'auto' (default) fits the strongest
short-period systems both ways and keeps the convention that fits better; the report shows the
test, so it can be fixed with --bary add / none once known.

Writes <atlas>/rv/: rv_fits.csv, rv_report.md, rv_summary.png, pages/<eb_id>.png (one page per
double-lined fit, and per single-lined fit with --pages-all).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.catalogs import apply_refit, load_catalog
from ebatlas.dr4_rvs import btjd, fetch_epoch_rvs
from ebatlas.orbits import eclipse_priors, fit_epochs, in_eclipse, model_rv, rv_page, rv_summary_figure
from ebatlas.paths import add_name_argument, fill_defaults

SB2_TYPES = ("SB2", "SB2ScanAngleK1", "AstroSpectroSB2", "EclipsingSpectroSB2")
SPEC_ORDER = ("SB2", "EclipsingSpectroSB2", "SB2ScanAngleK1", "AstroSpectroSB2", "SB1", "EclipsingSpectroSB1",
              "SB1ScanAngleK1", "AstroSpectroSB1", "RVS")


def pick_targets(orb):
    """One record per (source, EB): the Gaia solution to compare with, SB2 or not, inclination."""
    st = np.asarray(orb["solution_type"]).astype(str)
    st = np.where(np.asarray(orb["table"]).astype(str) == "rvs_two_body_orbit", "RVS", st)
    ok = (np.asarray(orb["period_relation"]).astype(str) == "match") & (np.asarray(orb["host"]).astype(str) != "wrong_star")
    by = {}
    for i in np.where(ok & np.isin(st, SPEC_ORDER))[0]:
        key = (int(orb["dr4_source_id"][i]), str(orb["eb_id"][i]))
        by.setdefault(key, []).append(i)
    inc = {}
    for i in np.where(np.char.startswith(st, "Eclipsing"))[0]:
        v = float(orb["inclination"][i]) if "inclination" in orb.colnames else np.nan
        if np.isfinite(v):
            inc[int(orb["dr4_source_id"][i])] = v
    out = []
    for (sid, eb), idx in by.items():
        best = min(idx, key=lambda i: SPEC_ORDER.index(st[i]))
        r = orb[best]
        out.append(dict(dr4_source_id=sid, eb_id=eb, gaia_type=st[best], sb2=st[best] in SB2_TYPES,
                        gaia_period=float(r["gaia_period"]), gaia_alias=float(r["period_alias"]),
                        gaia_k1=float(r["k1"]), gaia_k2=float(r["k2"]), gaia_e=float(r["eccentricity"]),
                        gaia_m1_sin3i=float(r["m1_sin3i"]), gaia_m2_sin3i=float(r["m2_sin3i"]),
                        inclination=inc.get(sid, np.nan), triage_class=str(r["triage_class"]), host=str(r["host"])))
    out.sort(key=lambda d: (not d["sb2"], SPEC_ORDER.index(d["gaia_type"]), d["eb_id"]))
    return out


def all_epoch_rv_targets(cat, dr4_xmatch, have, dr3_xmatch=None):
    """Targets for --all-epoch-rv: every catalog EB with a DR4 source that has epoch RVs, not in `have`."""
    from ebatlas.dr4_subset import dr4_ids_by_eb
    if not Path(dr4_xmatch).exists():
        raise SystemExit(f"{dr4_xmatch} not found: --all-epoch-rv needs the DR3->DR4 cross-match")
    xm4 = Table.read(dr4_xmatch)
    xm3 = Table.read(dr3_xmatch) if dr3_xmatch and Path(dr3_xmatch).exists() else None
    ids = dr4_ids_by_eb(cat, xm4, xm3)
    flag = next((c for c in ("flag_has_epoch_rv", "flag_has_epoch_rvs") if c in xm4.colnames), None)
    if flag:
        v = np.char.lower(np.asarray(np.ma.filled(xm4[flag], False)).astype(str))
        yes = {int(s) for s, k in zip(np.ma.filled(xm4["dr4_source_id"], -1), np.isin(v, ("true", "1"))) if k}
        ids = {e: s for e, s in ids.items() if s in yes}
    nan = np.nan
    return [dict(dr4_source_id=int(s), eb_id=e, gaia_type="none", sb2=False, try_double=True, gaia_period=nan,
                 gaia_alias=nan, gaia_k1=nan, gaia_k2=nan, gaia_e=nan, gaia_m1_sin3i=nan, gaia_m2_sin3i=nan,
                 inclination=nan, triage_class="not_triaged", host="unknown")
            for e, s in sorted(ids.items()) if (int(s), e) not in have]


NO_GEOM = dict(primary_width=np.nan, secondary_phase=np.nan, secondary_width=np.nan)


def fit_source(tab, P, t0, add_bary, try_double_period, geom=None, mask_eclipses=True, min_sep=50.0, **kw):
    """fit_epochs on a standard epoch-RV table, with the TESS eclipse mask and priors from `geom`
    (primary_width, secondary_phase, secondary_width in phase units); with try_double_period also
    2P, keeping it if it fits clearly better (chi^2 lower by 10 on as many points)."""
    geom = geom or NO_GEOM
    t = btjd(tab, add_bary=add_bary)
    dbl = str(tab["kind"][0]) == "double"
    args = dict(rv2=np.asarray(tab["rv2"]), err2=np.asarray(tab["rv2_err"]), ok2=np.asarray(tab["ok2"])) if dbl else {}
    ex = in_eclipse(t, P, t0, geom["primary_width"], geom["secondary_phase"], geom["secondary_width"]) if mask_eclipses else None
    ec, es, e_max = eclipse_priors(geom["secondary_phase"], geom["primary_width"], geom["secondary_width"])
    common = dict(exclude=ex, min_sep=min_sep if dbl else None, e_max=e_max)
    common.update(kw)
    f = fit_epochs(t, np.asarray(tab["rv1"]), np.asarray(tab["rv1_err"]), np.asarray(tab["ok1"]), P, t0, **args,
                   ecosw_prior=ec, esinw_prior=es, **common)
    if f is not None:
        f["period_used"], f["period_doubled"] = P, False
    if try_double_period:
        # on 2P the TESS eclipses alternate between the two stars at half the true orbit: e cos w ~ 0
        g = fit_epochs(t, np.asarray(tab["rv1"]), np.asarray(tab["rv1_err"]), np.asarray(tab["ok1"]), 2 * P, t0,
                       **args, ecosw_prior=(0.0, 0.02), esinw_prior=None, **common)
        if g is not None and (f is None or (g["chi2"] * g["err_scale"] ** 2 + 10 < f["chi2"] * f["err_scale"] ** 2
                                            and g["n_used"] >= f["n_used"])):
            g["period_used"], g["period_doubled"] = 2 * P, True
            f = g
    return f


def capped_chi2(f, cap=25.0):
    """chi^2 over all valid points with each term capped (outliers count, but only up to 5 sigma)."""
    A = f["_arrays"]
    k1, k2 = (f["k1"], f["k2"]) if not f["components_exchanged"] else (-f["k2"], -f["k1"])
    m1, m2 = model_rv(A["t"], f["period_used"], f["_t0"], f["e"], f["w"], f["gamma"], k1, k2 if f["double"] else np.nan)
    sc = f["err_scale"]                        # back to Gaia's errors, so both conventions are judged alike
    r = (A["rv1"] - m1) / (A["err1"] / sc)
    tot = np.nansum(np.minimum(r[A["ok_all1"]] ** 2, cap))
    if f["double"]:
        r2 = (A["rv2"] - m2) / (A["err2"] / sc)
        tot += np.nansum(np.minimum(r2[A["ok_all2"]] ** 2, cap))
    return float(tot)


def bary_test(data, eph, geoms=None, n_max=40):
    """Fit the strongest short-period systems with and without obs_time_bary_corr; capped chi^2 totals."""
    cand = []
    for key, tab in data.items():
        P, t0 = eph[key[1]]
        if P < 5 and np.sum(tab["ok1"]) >= 10:
            cand.append((key, tab, P, t0))
    res = {"add": 0.0, "none": 0.0, "n": 0, "wins_add": 0}
    scored = []
    for key, tab, P, t0 in cand:
        fits = {}
        for mode in ("add", "none"):
            f = fit_source(tab, P, t0, mode == "add", False, geom=(geoms or {}).get(key[1]), e=0.0, clip=1e9)
            if f is None:
                break
            f["_t0"] = t0
            A = f["_arrays"]
            A["ok_all1"] = np.asarray(tab["ok1"], bool) & ~A["excluded"] & ~A["blended"]
            A["ok_all2"] = np.asarray(tab["ok2"], bool) & ~A["excluded"] & ~A["blended"]
            fits[mode] = f
        if len(fits) == 2:
            snr = abs(fits["add"]["k1"]) / max(fits["add"]["k1_err"], 1e-3)
            scored.append((snr / P, key, capped_chi2(fits["add"]), capped_chi2(fits["none"])))
    scored.sort(reverse=True)
    for _, key, ca, cn in scored[:n_max]:
        res["add"] += ca; res["none"] += cn; res["n"] += 1; res["wins_add"] += int(ca < cn)
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="atlas folder with orbits/orbits.csv (default atlas/<name>)")
    ap.add_argument("--orbits", help="default <atlas>/orbits/orbits.csv")
    ap.add_argument("--out", help="default <atlas>/rv")
    ap.add_argument("--catalog", default=None, help="catalog file or folder (default from --name)")
    ap.add_argument("--refit", default=None)
    ap.add_argument("--cache", default="cache/dr4_epoch_rvs", help="per source, shared by every catalog")
    ap.add_argument("--only", choices=("all", "sb2"), default="all")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--cached-only", action="store_true", help="no archive calls")
    ap.add_argument("--bary", choices=("auto", "add", "none"), default="auto")
    ap.add_argument("--pages-all", action="store_true", help="pages for single-lined fits too")
    ap.add_argument("--min-sep", type=float, default=50.0,
                    help="double-lined: leave out transits where the model velocities differ by less (km/s)")
    ap.add_argument("--all-epoch-rv", action="store_true",
                    help="also every catalog EB with DR4 epoch RVs, with or without a Gaia orbit")
    ap.add_argument("--dr4-xmatch", default=None, help="for --all-epoch-rv (default data/<name>/dr4_xmatch.ecsv)")
    ap.add_argument("--dr3-xmatch", default=None, help="for --all-epoch-rv when the catalog has no DR3 IDs")
    ap.add_argument("--keep-eclipse-points", action="store_true", help="do not leave out transits inside the TESS eclipses")
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, catalog="catalog", refit="refit_graded", atlas="atlas_dir", dr4_xmatch="dr4_xmatch",
                  dr3_xmatch="dr3_xmatch")

    atlas = Path(a.atlas)
    out = Path(a.out) if a.out else atlas / "rv"; (out / "pages").mkdir(parents=True, exist_ok=True)
    orb = Table.read(a.orbits or atlas / "orbits" / "orbits.csv", format="ascii.csv")
    cat = load_catalog(a.catalog, a.name)
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    eph = {str(r["eb_id"]): (float(r["period"]), float(r["t0_btjd"])) for r in cat}

    def num(r, c):
        try:
            v = float(r[c])
        except (KeyError, TypeError, ValueError):
            return np.nan
        return v if np.isfinite(v) else np.nan
    geoms = {str(r["eb_id"]): dict(primary_width=num(r, "primary_width"), secondary_phase=num(r, "secondary_phase"),
                                   secondary_width=num(r, "secondary_width")) for r in cat}
    fit_kw = dict(mask_eclipses=not a.keep_eclipse_points, min_sep=a.min_sep)

    targets = [d for d in pick_targets(orb) if d["eb_id"] in eph and (a.only == "all" or d["sb2"])]
    if a.all_epoch_rv:
        extra = all_epoch_rv_targets(cat, a.dr4_xmatch, {(d["dr4_source_id"], d["eb_id"]) for d in targets},
                                     a.dr3_xmatch)
        print(f"  --all-epoch-rv: {len(extra)} more EBs with epoch RVs and no Gaia orbit on the TESS period")
        targets += extra
    for d in targets:
        d.setdefault("try_double", False)
    if a.limit:
        targets = targets[:a.limit]
    print(f"rv fit: {len(targets)} (source, EB) targets, {sum(d['sb2'] for d in targets)} double-lined in Gaia")

    sids_sb2 = sorted({d["dr4_source_id"] for d in targets if d["sb2"] or d.get("try_double")})
    if a.cached_only:
        dbl = {s: Table.read(Path(a.cache) / f"{s}_double.ecsv") for s in sids_sb2 if (Path(a.cache) / f"{s}_double.ecsv").exists()}
    else:
        dbl = fetch_epoch_rvs(sids_sb2, "double", a.cache)
    need_single = sorted({d["dr4_source_id"] for d in targets if d["dr4_source_id"] not in dbl})
    if a.cached_only:
        sgl = {s: Table.read(Path(a.cache) / f"{s}_single.ecsv") for s in need_single if (Path(a.cache) / f"{s}_single.ecsv").exists()}
    else:
        sgl = fetch_epoch_rvs(need_single, "single", a.cache)
    data = {}
    for d in targets:
        s = d["dr4_source_id"]
        tab = dbl.get(s) if s in dbl and np.sum(dbl[s]["ok2"]) >= 3 else sgl.get(s)
        if tab is not None and len(tab):
            data[(s, d["eb_id"])] = tab
    print(f"  epoch RVs for {len(data)} targets ({sum(str(t['kind'][0]) == 'double' for t in data.values())} double-lined)")

    if a.bary == "auto":
        bt = bary_test(data, eph, geoms)
        add_bary = bt["n"] == 0 or bt["add"] <= bt["none"]
        decided = (f"auto: {bt['n']} strongest short-period systems; capped χ² {bt['add']:.0f} with the correction added, "
                   f"{bt['none']:.0f} without; 'add' fits better in {bt['wins_add']} of {bt['n']} -> "
                   f"{'adding' if add_bary else 'not adding'} obs_time_bary_corr"
                   + ("" if bt["n"] == 0 or abs(bt["add"] - bt["none"]) > 25 else " (difference small: inconclusive)"))
    else:
        add_bary, decided = a.bary == "add", f"set by --bary {a.bary}"
    print(f"  times: {decided}")

    rows = []
    for d in targets:
        key = (d["dr4_source_id"], d["eb_id"])
        if key not in data:
            continue
        tab = data[key]
        P, t0 = eph[d["eb_id"]]
        try:
            f = fit_source(tab, P, t0, add_bary, try_double_period=d["sb2"] and d["gaia_alias"] == 2.0,
                           geom=geoms[d["eb_id"]], **fit_kw)
        except Exception as exc:
            print(f"  {d['eb_id']}: fit failed ({exc})"); continue
        if f is None:
            continue
        r = {**d, **{k: v for k, v in f.items() if not k.startswith("_")}, "kind": str(tab["kind"][0])}
        for k in ("template_teff1", "template_teff2"):          # Gaia's RVS template (DOUBLE files): M dwarfs show here
            v = np.asarray(tab[k], float) if k in tab.colnames else np.array([np.nan])
            r[f"gaia_{k}"] = float(np.nanmedian(v)) if np.isfinite(v).any() else np.nan
        for k in ("m1_sin3i", "m1_sin3i_err", "m2_sin3i", "m2_sin3i_err", "q", "mass_function", "mass_function_err"):
            r.setdefault(k, np.nan)
        s3 = np.sin(np.radians(d["inclination"])) ** 3 if np.isfinite(d["inclination"]) else np.nan
        r["m1"], r["m2"] = r["m1_sin3i"] / s3, r["m2_sin3i"] / s3
        r["m1_err"], r["m2_err"] = r["m1_sin3i_err"] / s3, r["m2_sin3i_err"] / s3
        rows.append(r)
        if f["double"] or a.pages_all:
            title = f"{d['eb_id']}  (Gaia DR4 {d['dr4_source_id']}; Gaia solution {d['gaia_type']}; {d['triage_class']})"
            g, k = geoms[d["eb_id"]], f["period_used"] / P
            ecl = [(0.0, g["primary_width"] / k)]
            sp = g["secondary_phase"] if np.isfinite(g["secondary_phase"]) else 0.5
            ecl += [(sp / k, g["secondary_width"] / k)]
            if k == 2:                                   # on 2P the TESS eclipses repeat at 0.5 and 0.5 + sp/2
                ecl += [(0.5, g["primary_width"] / k), (0.5 + sp / k, g["secondary_width"] / k)]
            rv_page(f, f["period_used"], t0, title, out / "pages" / f"{d['eb_id']}.png", eclipses=ecl)
    if not rows:
        raise SystemExit("no fits")
    t = Table(rows=rows)
    t["k1_vs_gaia"] = np.abs(np.asarray(t["k1"], float)) / np.abs(np.asarray(t["gaia_k1"], float))
    t["k2_vs_gaia"] = np.abs(np.asarray(t["k2"], float)) / np.abs(np.asarray(t["gaia_k2"], float))
    t["good"] = good_mask(t)
    t.write(out / "rv_fits.csv", format="ascii.csv", overwrite=True)
    rv_summary_figure(t, out / "rv_summary.png")
    text = report(t, decided)
    (out / "rv_report.md").write_text(text)
    print(text)
    print(f"-> {out}/")


def shifted(t):
    """The RV curve prefers a clearly different conjunction time than the TESS ephemeris."""
    return (np.abs(np.asarray(t["phase_shift"], float)) > 0.01) & (np.asarray(t["phase_shift_dchi2"], float) > 25)


def good_mask(t):
    """Fits to trust: raw circular chi2_red < 10 (err_scale < 3.2), no sign problems, e not at its
    limit, RV curve not shifted from the TESS ephemeris."""
    return ((np.asarray(t["err_scale"], float) ** 2 < 10) & ~np.asarray(t["signs_disagree"], bool)
            & ~np.asarray(t["phase_reversed"], bool) & ~np.asarray(t["e_at_limit"], bool) & ~shifted(t))


def report(t, decided):
    d = np.asarray(t["double"], bool)
    good = np.asarray(t["good"], bool)
    L = [f"# Epoch-RV fits on TESS ephemerides: {len(t)} EBs ({d.sum()} double-lined, {(~d).sum()} single-lined)", "",
         f"- Times: {decided}",
         f"- Transits left out: {int(np.sum(t['n_excluded']))} inside TESS eclipses, {int(np.sum(t['n_blended']))} "
         f"velocities where the lines are blended, {int(np.sum(t['n_clipped']))} outliers",
         f"- Gaia's errors scaled up by a median {np.median(np.asarray(t['err_scale'], float)):.2f} (so the circular fit has χ²ν ≥ 1)",
         f"- Eccentric orbit preferred (ΔBIC > 10 with the TESS priors): {np.sum(np.asarray(t['ecc_model']) == 'eccentric')}; "
         f"at the e limit set by the eclipse width (flagged): {int(np.sum(t['e_at_limit']))}",
         f"- Components relabelled (Gaia's primary is eclipsed at the secondary eclipse): {int(np.sum(t['components_exchanged']))}",
         f"- Single-lined fits with K1 < 0 (visible star eclipsed at the secondary eclipse, or times off): {int(np.sum(t['phase_reversed']))}",
         f"- Double-lined fits whose two K have opposite signs (not a clean SB2 fit): {int(np.sum(t['signs_disagree']))}",
         f"- Period doubled (2 × TESS fits better): {int(np.sum(t['period_doubled']))}",
         f"- Gaia's RVS template cooler than 4000 K for a star (M dwarf; RVS velocities less reliable): "
         f"{int(np.sum((np.asarray(t['gaia_template_teff1'], float) < 4000) | (np.asarray(t['gaia_template_teff2'], float) < 4000)))}",
         f"- RV curve shifted from the TESS ephemeris (> 0.01 of the orbit, capped Δχ² > 25): {int(np.sum(shifted(t)))}"
         " (ephemeris off at the Gaia epochs, a time-system problem, or a third body)",
         f"- Not flagged (raw χ²ν < 10, no sign problem, e not at its limit): {good.sum()}", ""]
    for lab, gcol, col in (("K1", "gaia_k1", "k1"), ("K2", "gaia_k2", "k2")):
        x, y = np.abs(np.asarray(t[gcol], float)), np.abs(np.asarray(t[col], float))
        m = np.isfinite(x) & np.isfinite(y) & good & (x > 0)
        if m.any():
            r = y[m] / x[m]
            L.append(f"- {lab} ours / Gaia's: median {np.median(r):.3f}, 16–84% {np.percentile(r, 16):.3f}–{np.percentile(r, 84):.3f} ({m.sum()} EBs)")
    off = good & ((np.abs(np.asarray(t["k1_vs_gaia"], float) - 1) > 0.1) | (np.abs(np.asarray(t["k2_vs_gaia"], float) - 1) > 0.1))
    L += ["", f"## Not flagged, but a K differs from Gaia's by more than 10%: {off.sum()}", ""]
    if off.any():
        L += ["| eb_id | P (d) | e (ours / Gaia) | K1 ours / Gaia | K2 ours / Gaia | err scale | pts | class |",
              "|---|---|---|---|---|---|---|---|"]
        for r in t[off]:
            L.append(f"| {r['eb_id']} | {r['period_used']:.4f} | {r['e']:.3f} / {r['gaia_e']:.3f} | {r['k1']:.1f} / {r['gaia_k1']:.1f} | "
                     f"{r['k2']:.1f} / {r['gaia_k2']:.1f} | {r['err_scale']:.1f} | {r['n_used']} | {r['triage_class']} |")
    bad = ~good
    L += ["", f"## Flagged fits (not in the mass table): {bad.sum()}", ""]
    if bad.any():
        L += ["| eb_id | P (d) | e | K1 | K2 | err scale | RV shift (phase) | why | class |",
              "|---|---|---|---|---|---|---|---|---|"]
        sh = shifted(t)
        for i in np.where(bad)[0]:
            r = t[i]
            why = [w for w, c in (("raw χ²ν ≥ 10", r["err_scale"] ** 2 >= 10), ("K signs differ", r["signs_disagree"]),
                                  ("K1 < 0", r["phase_reversed"]), ("e at limit", r["e_at_limit"]),
                                  ("RV curve shifted", sh[i])) if c]
            L.append(f"| {r['eb_id']} | {r['period_used']:.4f} | {r['e']:.3f} | {r['k1']:.1f} | {r['k2']:.1f} | "
                     f"{r['err_scale']:.1f} | {r['phase_shift']:+.3f} | {', '.join(why)} | {r['triage_class']} |")
    m = d & good & np.isfinite(np.asarray(t["m1_sin3i"], float))
    L += ["", f"## Double-lined masses: {m.sum()} EBs", "",
          "| eb_id | P (d) | e | K1 | K2 | M1 sin³i | M2 sin³i | i (Gaia EB) | M1 | M2 | err scale | pts | class |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in t[m]:
        L.append(f"| {r['eb_id']} | {r['period_used']:.4f} | {r['e']:.3f} | {r['k1']:.1f}±{r['k1_err']:.1f} | {r['k2']:.1f}±{r['k2_err']:.1f} | "
                 f"{r['m1_sin3i']:.3f}±{r['m1_sin3i_err']:.3f} | {r['m2_sin3i']:.3f}±{r['m2_sin3i_err']:.3f} | "
                 f"{r['inclination']:.1f} | {r['m1']:.3f} | {r['m2']:.3f} | {r['err_scale']:.1f} | {r['n_used']} | {r['triage_class']} |")
    L += ["", "Masses are M sin³i from the velocities alone; M1, M2 divide by sin³i from Gaia's own eclipsing-binary "
          "solution where there is one. Check the page of any system before using its masses.", ""]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()