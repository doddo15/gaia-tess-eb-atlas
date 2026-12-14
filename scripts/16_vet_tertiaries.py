"""Check Gaia outer orbits on TESS EBs from both sides, before calling them triples (step 16).

    python scripts/16_vet_tertiaries.py                        # compact candidates: P2 < 100 d or P2/P1 < 30
    python scripts/16_vet_tertiaries.py --all-confirmed        # plus every timing-confirmed outer orbit
    python scripts/16_vet_tertiaries.py --eb TIC313142195.01 TIC295804815.01

For each selected EB (step 13's triples.csv, classes outer_confirmed and outer_candidate):

Morphology (ebatlas.morphology, from TEBC's morph_coeff): contact systems are tested on the mean of
each primary and secondary time (starspots move them oppositely), semi-detached ones with a quadratic
term (mass transfer); the eclipsing pair's own photocentre wobble at P1 (edge-on, TESS phase) is part
of the astrometric base model, so it cannot pass for an outer orbit.

TESS   one time per eclipse (not per sector: a sector averages over the outer orbit when P2 is
       short) from the cached light curve; sinusoids at P2 and P2/2 with an empirical false-alarm
       probability from random periods; Gaia's light-time curve at Gaia's phase; primary against
       secondary; the 3-sigma amplitude limit against the dynamical pull step 13 predicts; eclipse
       depth per sector; the light curve minus the EB model folded on P2 (a second pair).
Gaia   epoch RVs: inner orbit (P1, TESS phase), Gaia's outer orbit, both (Delta-BIC), the residual
       periodogram at P2 and the alias test (the inner orbit alone, sampled at Gaia's times, giving
       the P2 power); epoch astrometry (when data/<name>/mirror/epoch_astrometry.parquet exists):
       an orbit at P2 against random periods, and residuals that follow the eclipses (a blend).
       Since Dec 12, 2026 the astrometry is one position per transit with the DR4 orbit catalog's
       cuts (blended and multipeak transits, flagged CCDs and 5-sigma CCD outliers dropped; errors
       times k(G, BP-RP) when gaiamock is installed): ebatlas.dr4_astrometry.transit_observations.
       --astrometry-level ccd gives the old per-CCD fits (which overstate every Delta chi^2, because
       the CCDs of one transit share the attitude errors).

One verdict per solution (ebatlas.tertiary_vetting.VERDICTS): supported, gaia_only,
excluded_by_timing, alias, not_in_epoch_data, second_pair, blend, undecided.

Writes atlas/<name>/tertiary_vetting/: vetting.csv, vetting_report.md, figures/etv_limits
(png + pdf), pages/<eb_id>.png (diagnostics) and timings/<eb_id>_eclipse_timings.csv (per-eclipse
times, reusable). Reads only local caches: cache/tess, cache/dr4_epoch_rvs, cache/dr4_epoch_photometry.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.paths import SHARED, add_name_argument, fill_defaults
from ebatlas.tertiary_vetting import (DAY_S, VERDICTS, astrometry_tests, depth_by_sector, eclipse_timings, etv_tests,
                                      kepler_shape, residual_signal, rv_tests, verdict)


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return np.nan
    return v


def select(t, max_p2, max_ratio, all_confirmed, ebs):
    cls = np.asarray(t["triple_class"]).astype(str)
    P1, P2 = np.asarray(t["tess_period"], float), np.asarray(t["gaia_period"], float)
    if ebs:
        return np.isin(np.asarray(t["eb_id"]).astype(str), ebs) & (np.asarray(t["period_relation"]).astype(str) == "outer")
    m = np.isin(cls, ("outer_confirmed", "outer_candidate")) & ((P2 < max_p2) | (P2 / P1 < max_ratio))
    if all_confirmed:
        m |= cls == "outer_confirmed"
    return m


def load_ephemerides(catalog, name, refit):
    from ebatlas.catalogs import apply_refit, load_catalog, row_to_ephemeris
    from ebatlas.morphology import lookup
    cat = load_catalog(catalog, name)
    if refit and Path(refit).exists():
        cat = apply_refit(cat, refit)
    return {str(r["eb_id"]): (int(r["tic_id"]), row_to_ephemeris(r)) for r in cat}, lookup(cat)


def load_rvs(cache, sid, add_bary):
    from ebatlas.dr4_rvs import btjd
    for kind in ("double", "single"):
        f = Path(cache) / f"{sid}_{kind}.ecsv"
        if f.exists():
            tab = Table.read(f)
            ok = np.asarray(tab["ok1"]).astype(str) == "True"
            return dict(kind=kind, t=btjd(tab, add_bary=add_bary)[ok], rv=np.asarray(tab["rv1"], float)[ok],
                        err=np.asarray(tab["rv1_err"], float)[ok],
                        rv2=np.asarray(tab["rv2"], float)[ok], ok2=(np.asarray(tab["ok2"]).astype(str) == "True")[ok])
    return None


def g_flux_by_transit(cache, sid):
    f = Path(cache) / f"{sid}.ecsv"
    if not f.exists():
        return None
    tab = Table.read(f)
    if "transit_id" not in tab.colnames:
        return None
    g = (np.asarray(tab["band"]).astype(str) == "g") & np.isfinite(np.asarray(tab["flux"], float))
    if "rejected" in tab.colnames:
        g &= np.asarray(tab["rejected"]).astype(str) != "True"
    fl = np.asarray(tab["flux"], float)[g]
    if not len(fl):
        return None
    return {int(k): v for k, v in zip(np.asarray(tab["transit_id"])[g], fl / np.median(fl))}


def Astrometry(path, level="transit", use_k=True):
    """Epoch astrometry from the mirror extract, read once, reduced per source on demand
    (ebatlas.dr4_astrometry.EpochAstrometry: one along-scan position per transit with the DR4 orbit
    catalog's cuts and error scale, or level 'ccd' for every AF CCD as before Dec 12, 2026).
    Steps 18, 20 and showcase_triple.py use this too."""
    from ebatlas.dr4_astrometry import EpochAstrometry
    return EpochAstrometry(path, level=level, use_k=use_k)


def page(eb, P1, eph, tim, etv, rv, rvres, depth, sol, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, RC
    plt.rcParams.update(RC)
    fig, ax = plt.subplots(2, 2, figsize=(8.0, 5.6))
    P2 = sol["P2"]
    if len(tim["E"]) >= 3:
        sec = tim["kind"] == "secondary"
        A = np.column_stack([np.ones(len(tim["E"])), tim["E"] - np.median(tim["E"]), sec.astype(float)])
        w = 1 / tim["err"]
        p, *_ = np.linalg.lstsq(A * w[:, None], tim["T"] * w, rcond=None)
        oc = (tim["T"] - A @ p) * DAY_S
        for m, c, lab in ((~sec, INK, "Primary"), (sec, ACCENT2, "Secondary")):
            ax[0, 0].errorbar(tim["T"][m], oc[m], tim["err"][m] * DAY_S, fmt="o", ms=2, color=c, elinewidth=0.4,
                              capsize=0, label=lab)
            ax[0, 1].errorbar((tim["T"][m] / P2) % 1, oc[m], tim["err"][m] * DAY_S, fmt="o", ms=2, color=c,
                              elinewidth=0.4, capsize=0)
        lim = np.nanpercentile(np.abs(oc), 98) * 1.5 if len(oc) > 5 else None
        if lim and np.isfinite(lim) and lim > 0:
            ax[0, 0].set_ylim(-lim, lim); ax[0, 1].set_ylim(-lim, lim)
        ax[0, 0].legend(loc="upper right", fontsize=7)
    ax[0, 0].set_xlabel("BTJD"); ax[0, 0].set_ylabel(r"$O-C$ (s)")
    ax[0, 1].set_xlabel(rf"Phase at $P_2$ = {P2:.2f} d"); ax[0, 1].set_ylabel(r"$O-C$ (s)")
    if rv is not None and rvres is not None:
        ph = (rv["t"] / P2) % 1
        ax[1, 0].errorbar(ph, rvres, rv["err"], fmt="o", ms=2.5, color=INK, elinewidth=0.4, capsize=0)
        if np.isfinite(sol.get("tp", np.nan)):
            tt = np.linspace(0, P2, 300)
            sh, _ = kepler_shape(tt, P2, 0.0 if not np.isfinite(sol["tp"]) else sol["tp"] % P2, sol["e"], sol["w"])
            k = sol.get("k1", np.nan)
            if np.isfinite(k):
                o = np.argsort((tt / P2) % 1)
                ax[1, 0].plot(((tt / P2) % 1)[o], (k * sh)[o], "-", lw=1.2, color=ACCENT)
        ax[1, 0].set_xlabel(rf"Phase at $P_2$"); ax[1, 0].set_ylabel(r"RV $-$ inner orbit (km s$^{-1}$)")
    else:
        ax[1, 0].text(0.5, 0.5, "no epoch RVs", ha="center", va="center", transform=ax[1, 0].transAxes, color=MUTED)
        ax[1, 0].set_axis_off()
    secs, dep, derr, _ = depth
    if len(secs):
        ax[1, 1].errorbar(secs, dep, derr, fmt="o", ms=3, color=INK, elinewidth=0.6, capsize=0)
        ax[1, 1].axhline(1, color=LIGHT, lw=0.8, zorder=0)
    ax[1, 1].set_xlabel("TESS sector"); ax[1, 1].set_ylabel("Relative primary depth")
    fig.text(0.01, 0.995, f"{eb.replace('TIC', 'TIC ')}   $P_1$ = {P1:.4f} d   $P_2$ = {P2:.2f} d ({sol['type']})   "
             f"{sol['verdict'].replace('_', ' ')}", fontsize=9, va="top")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out); plt.close(fig)


def limits_figure(v, out):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    pred = np.asarray(v["dyn_pred_s"], float)
    lim = np.asarray(v["etv_amp_limit_s"], float)
    amp = np.asarray(v["etv_amp_p2_s"], float)
    det = np.asarray(v["etv_p_p2"], float) < 0.01
    m = np.isfinite(pred) & np.isfinite(lim) & (pred > 0)
    if not m.any():
        return None
    fig, ax = new_figure()
    xx = np.array([1, 1e5])
    ax.plot(xx, xx, color=LIGHT, lw=0.8); ax.plot(xx, 0.1 * xx, color=LIGHT, lw=0.8, ls="--")
    ax.scatter(pred[m & ~det], lim[m & ~det], s=10, marker="v", color=MUTED, lw=0, label="Upper limit")
    ax.scatter(pred[m & det], amp[m & det], s=12, color=ACCENT, lw=0, label="Detected at $P_2$")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"Predicted dynamical ETV amplitude (s)"); ax.set_ylabel(r"ETV amplitude at $P_2$ (s)")
    ax.legend(loc="upper left")
    return save(fig, out)


def check_eb(eb, sel, eph_by, morph, a, ast, out, rows):
    """All tests for one EB; appends one row per outer solution to `rows`."""
    from ebatlas.eclipses import measure_eclipses
    from ebatlas.ephemeris_fit import _with_geometry
    from ebatlas.templates import tess_template
    from ebatlas.tess import NotDownloaded, fetch_tess_lc
    sub = sel[np.asarray(sel["eb_id"]).astype(str) == eb]
    if eb not in eph_by:
        print(f"  {eb}: not in the catalog"); return
    tic, eph = eph_by[eb]
    mclass = morph.get(eb, (np.nan, "unknown", "none"))[1]
    # contact: starspots shift primary and secondary oppositely, so use their mean; semi-detached:
    # mass transfer changes the period steadily, so allow a quadratic term
    etv_mode = "mean_pairs" if mclass == "overcontact" else "all"
    etv_quad = mclass == "semidetached"
    try:
        lc = fetch_tess_lc(tic, cache_dir=a.tess_cache, offline=True)
    except NotDownloaded:
        lc = None
    tim, depth, template = {k: np.array([]) for k in ("E", "T", "err", "kind", "sector", "n")}, \
        (np.array([]), np.array([]), np.array([]), np.nan), None
    if lc is not None:
        tt, ff = np.asarray(lc.t, float), np.asarray(lc.flux, float)
        if not (eph.primary_width and np.isfinite(eph.primary_width)):
            eph = _with_geometry(eph, measure_eclipses(eph, tt, ff))
        if eph.primary_width and np.isfinite(eph.primary_width):
            template = tess_template(eph, tt, ff)
            tim = eclipse_timings(eph, tt, ff, lc.sector, lc.exptime, template=template)
            depth = depth_by_sector(eph, tt, ff, lc.sector, template=template)
            Table({k: tim[k] for k in tim}).write(out / "timings" / f"{eb}_eclipse_timings.csv",
                                                  format="ascii.csv", overwrite=True)
    sid = int(sub[0]["dr4_source_id"])
    rv = load_rvs(a.rv_cache, sid, a.bary == "add")
    obs = ast.obs(sid)
    fbt = g_flux_by_transit(a.phot_cache, sid) if obs is not None else None
    best_page = None
    for r in sub:
        P1, P2 = _f(r["tess_period"]), _f(r["gaia_period"])
        sol = dict(type=str(r["solution_type"]), P2=P2, tp=_f(r["t_periastron_btjd"]), e=_f(r["eccentricity"]),
                   w=np.radians(_f(r["omega_deg"])) if np.isfinite(_f(r["omega_deg"])) else 0.0, k1=_f(r["k1"]))
        gaia = dict(P=P2, tp=sol["tp"], e=sol["e"] if np.isfinite(sol["e"]) else 0.0, w=sol["w"])
        dyn = _f(r["dyn_etv_s"])
        etv = etv_tests(tim["E"], tim["T"], tim["err"], tim["kind"], P1, P2, gaia=gaia, dyn_pred_s=dyn,
                        n_random=a.n_random, mode=etv_mode, quadratic=etv_quad) if len(tim["E"]) else None
        res = residual_signal(eph, np.asarray(lc.t, float), np.asarray(lc.flux, float), P2, template=template) \
            if template is not None else None
        rvt = rvres = None
        if rv is not None:
            rvt = rv_tests(rv["t"], rv["rv"], rv["err"], P1, eph.t0, P2, sol["tp"], gaia["e"], sol["w"],
                           n_random=a.n_random)
            ph = 2 * np.pi * (rv["t"] - eph.t0) / P1
            A = np.column_stack([np.ones(len(ph)), np.sin(ph), np.cos(ph)])
            ok = np.isfinite(rv["rv"]) & np.isfinite(rv["err"]) & (rv["err"] > 0)
            if ok.sum() > 5:
                p, *_ = np.linalg.lstsq(A[ok] / rv["err"][ok, None], rv["rv"][ok] / rv["err"][ok], rcond=None)
                rvres = rv["rv"] - A @ p
        astt = None
        if obs is not None:
            tp_years = (sol["tp"] + 2457000.0 - 2457389.0) / 365.25 if np.isfinite(sol["tp"]) else np.nan
            astt = astrometry_tests(obs, P2, tp_years, gaia["e"], flux_by_transit=fbt, P1=P1, n_random=a.n_random,
                                    t0_btjd=eph.t0)
        vd, why = verdict(sol["type"], etv, rvt, astt, res, P2=P2)
        sol["verdict"] = vd
        row = dict(eb_id=eb, dr4_source_id=sid, morph_class=mclass, solution_type=sol["type"], triple_class=str(r["triple_class"]),
                   P1=P1, P2=P2, ratio=P2 / P1, e2=sol["e"], dyn_pred_s=dyn, verdict=vd, reasons="; ".join(why),
                   rv_kind="" if rv is None else rv["kind"], depth_chi2nu=depth[3])
        for pre, d in (("etv_", etv), ("rv_", rvt), ("ast_", astt), ("lc_", res)):
            for k, v in (d or {}).items():
                row[pre + k] = v
        rows.append(row)
        if best_page is None or (sol["type"] in ("Orbital", "AstroSpectroSB1") and best_page[1]["type"] not in ("Orbital", "AstroSpectroSB1")):
            best_page = (rvres, sol)
        print(f"  {eb} {sol['type']:>18s} P2 {P2:8.2f} d: {vd:20s} {row['reasons'][:110]}")
    if not a.no_pages and best_page is not None:
        page(eb, _f(sub[0]["tess_period"]), eph, tim, None, rv, best_page[0], depth, best_page[1],
             out / "pages" / f"{eb}.png")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--catalog"); ap.add_argument("--refit")
    ap.add_argument("--tess-cache", default=SHARED["tess_cache"])
    ap.add_argument("--rv-cache", default=SHARED["rv_cache"])
    ap.add_argument("--phot-cache", default=SHARED["dr4_epoch_cache"])
    ap.add_argument("--astrometry", help="epoch astrometry parquet (default data/<name>/mirror/epoch_astrometry.parquet)")
    ap.add_argument("--max-p2", type=float, default=100.0)
    ap.add_argument("--max-ratio", type=float, default=30.0)
    ap.add_argument("--all-confirmed", action="store_true")
    ap.add_argument("--eb", nargs="*", help="these EBs only (every outer solution of each)")
    ap.add_argument("--bary", choices=("add", "none"), default="add",
                    help="add obs_time_bary_corr to the RV times (as step 12 decided)")
    ap.add_argument("--n-random", type=int, default=200)
    ap.add_argument("--astrometry-level", choices=("transit", "ccd"), default="transit",
                    help="one position per transit with the DR4 catalog's cuts (default) or every AF CCD")
    ap.add_argument("--no-k", action="store_true", help="do not scale the per-transit errors by k(G, BP-RP)")
    ap.add_argument("--no-pages", action="store_true")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded")
    if a.astrometry is None:
        a.astrometry = str(Path(paths.data_dir) / "mirror" / "epoch_astrometry.parquet")
    atlas = Path(a.atlas)
    tf = atlas / "triples" / "triples.csv"
    if not tf.exists():
        raise SystemExit(f"{tf} not found: run scripts/13_triples.py first")
    t = Table.read(tf, format="ascii.csv")
    sel = t[select(t, a.max_p2, a.max_ratio, a.all_confirmed, a.eb)]
    print(f"{len(sel)} outer solutions on {len(set(sel['eb_id']))} EBs to check")
    eph_by, morph = load_ephemerides(a.catalog, a.name, a.refit)
    ast = Astrometry(a.astrometry, level=a.astrometry_level, use_k=not a.no_k)
    print(f"  epoch astrometry: {'yes, level ' + a.astrometry_level if ast.tab is not None else 'not found (' + a.astrometry + ')'}")
    out = atlas / "tertiary_vetting"
    (out / "timings").mkdir(parents=True, exist_ok=True)
    rows = []

    for eb in sorted(set(np.asarray(sel["eb_id"]).astype(str))):
        try:
            check_eb(eb, sel, eph_by, morph, a, ast, out, rows)
        except Exception as ex:                          # one bad EB must not stop the run
            import traceback
            print(f"  {eb}: FAILED ({type(ex).__name__}: {ex}); recorded as undecided")
            traceback.print_exc(limit=2)
            for r in sel[np.asarray(sel["eb_id"]).astype(str) == eb]:
                rows.append(dict(eb_id=eb, dr4_source_id=int(r["dr4_source_id"]), morph_class="",
                                 solution_type=str(r["solution_type"]), triple_class=str(r["triple_class"]),
                                 P1=_f(r["tess_period"]), P2=_f(r["gaia_period"]),
                                 ratio=_f(r["gaia_period"]) / _f(r["tess_period"]), e2=_f(r["eccentricity"]),
                                 dyn_pred_s=_f(r["dyn_etv_s"]), verdict="undecided",
                                 reasons=f"failed: {type(ex).__name__}: {ex}", rv_kind="", depth_chi2nu=np.nan))

    v = Table(rows=rows) if rows else Table()
    if len(v):
        cols = ["etv_amp_limit_s", "etv_amp_p2_s", "etv_p_p2"]
        for c in cols:
            if c not in v.colnames:
                v[c] = np.full(len(v), np.nan)
    v.write(out / "vetting.csv", format="ascii.csv", overwrite=True)
    if len(v):
        limits_figure(v, out / "figures" / "etv_limits")
    rep = report(v, ast.tab is not None, a.n_random, ast.summary())
    (out / "vetting_report.md").write_text(rep)
    print(rep); print(f"-> {out}/")


def report(v, have_ast, n_random=200, ast_lines=()):
    L = [f"# Gaia outer orbits checked against TESS eclipse times and Gaia epoch data: {len(v)} solution(s), "
         f"{len(set(np.asarray(v['eb_id']).astype(str))) if len(v) else 0} EB(s)", "",
         "Verdicts:", ""]
    vd = np.asarray(v["verdict"]).astype(str) if len(v) else np.array([])
    eb = np.asarray(v["eb_id"]).astype(str) if len(v) else np.array([])
    L += ["| verdict | solutions | EBs | meaning |", "|---|---|---|---|"]
    for k, m in VERDICTS.items():
        n = vd == k
        if n.any():
            L.append(f"| {k} | {n.sum()} | {len(set(eb[n]))} | {m} |")
    if not have_ast:
        L.append("\nNo epoch astrometry file: the astrometric tests were skipped (verdicts rest on RVs and TESS).")
    elif ast_lines:
        L += [""] + list(ast_lines)
    if len(v):
        L += ["", "| eb_id | Gaia solution | P1 (d) | P2 (d) | P2/P1 | eclipses | ETV at P2 (s) | p | limit / predicted pull |"
              " RV ΔBIC outer | RV alias | astrometry p | verdict | reasons |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        g = lambda r, c: _f(r[c]) if c in v.colnames else np.nan
        for r in v[np.argsort(np.asarray(v["P2"], float))]:
            L.append(f"| {r['eb_id']} | {r['solution_type']} | {r['P1']:.3f} | {r['P2']:.1f} | {r['ratio']:.0f} | "
                     f"{int(g(r, 'etv_n_eclipses')) if np.isfinite(g(r, 'etv_n_eclipses')) else 0} | "
                     f"{g(r, 'etv_amp_p2_s'):.0f} | {g(r, 'etv_p_p2'):.3f} | {g(r, 'etv_dyn_ratio'):.2f} | "
                     f"{g(r, 'rv_dbic_outer'):.0f} | {g(r, 'rv_alias_ratio'):.2f} | {g(r, 'ast_p_p2'):.3f} | "
                     f"{r['verdict']} | {r['reasons']} |")
    L += ["", f"Notes: p values are empirical (the same fit at {n_random} random periods between P2/2 and 2 P2), so spots and "
          "red noise in the timings are accounted for. 'limit / predicted pull' below 0.1 excludes the dynamical "
          "ETVs a third body at P2 would cause (step 13's estimate, an order of magnitude; it depends on e2 and the "
          "mutual inclination). Eclipse-depth changes between sectors (depth_chi2nu in vetting.csv) are listed but not "
          "used in the verdict: different apertures and contamination per sector change depths too.", ""]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
