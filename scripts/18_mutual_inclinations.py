"""True mutual inclinations of TESS EB triples: the inner orbit's node from Gaia (step 18).

    python scripts/18_mutual_inclinations.py
    python scripts/18_mutual_inclinations.py --min-snr 5

Step 13's alignment test uses only i_out, because the eclipsing pair's orientation on the sky (its
node, Omega1) is unknown. Gaia can supply it, because the pair's light centre wobbles at P1:

gaia_pair    Gaia published an astrometric orbit at P1 (the inner pair's photocentre: Orbital,
             OrbitalAlternative, AstroSpectroSB1/SB2) and another at the outer period: both nodes and
             inclinations come from Gaia.
epoch_fit    from the epoch astrometry (data/<name>/mirror/epoch_astrometry.parquet): an eclipsing
             orbit is edge-on and TESS fixes its phase, so the light centre moves along one line,
             alpha sin(2 pi phase); fitting that (two linear parameters) together with the five
             astrometric parameters and the outer orbit at Gaia's P2, e and periastron gives Omega1
             for every EB with an outer orbit, published inner solution or not. Kept when alpha1 is
             detected at >= --min-snr sigma and a free-phase fit agrees with TESS's phase (the cosine
             terms below half the sine ones). Where Gaia also published the inner orbit, the fitted
             Omega1 is compared with Gaia's (a check of the method).
             The along-scan data are one position per transit with the DR4 orbit catalog's cuts
             (ebatlas.dr4_astrometry.transit_observations; --astrometry-level ccd for every AF CCD,
             as before Dec 12, 2026, which understates the errors of Omega1).
multiple     Gaia's two-orbit table (data/<name>/mirror/nss_multiple_orbits.parquet): one row per
             source with the second orbit in columns ending in 2 (period2, inclination2,
             pos_ascending_node2); used when one period is near P1 and the other far beyond.

cos i_m = cos i1 cos i2 + sin i1 sin i2 cos(Omega2 - Omega1), folded to [0, 90] deg: astrometry
leaves each node uncertain by 180 deg, so a prograde and a retrograde configuration are not told
apart. For epoch fits i1 is drawn between 80 and 90 deg with either sense; errors by Monte Carlo
with Gaia's inclination and node errors (from the cached orbit table). Ellipsoidal inner pairs (not
necessarily edge-on) are left out of the epoch fits.

Writes atlas/<name>/mutual_inclinations/: mutual.csv, mutual_report.md, figures/ (png + pdf:
mutual_inclination_cdf, mutual_inclination_vs_ratio, omega1_check).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.tertiary_vetting import (J2016_BTJD, joint_astrometric_fit, mutual_inclination_mc)
from ebatlas.triples import is_astrometric, ks_uniform, one_orbit_per_eb

INNER_PREFER = ("Orbital", "AstroSpectroSB2", "AstroSpectroSB1", "OrbitalAlternative", "OrbitalPoorlyConstrained")


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def gaia_errors(cache):
    """{(source_id, solution_type): [(period, inclination_error, pos_ascending_node_error), ...]}"""
    out = {}
    if not Path(cache).exists():
        return out
    t = Table.read(cache)
    have = [c for c in ("inclination_error", "pos_ascending_node_error") if c in t.colnames]
    if len(have) < 2:
        return out
    for r in t:
        key = (int(r["source_id"]), str(r["solution_type"]))
        out.setdefault(key, []).append((_f(r["period"]), _f(r["inclination_error"]), _f(r["pos_ascending_node_error"])))
    return out


def errors_for(errs, sid, st, P):
    rows = errs.get((int(sid), str(st)), [])
    if not rows:
        return np.nan, np.nan
    k = int(np.argmin([abs(p - P) / P if np.isfinite(p) else 9 for p, *_ in rows]))
    return rows[k][1], rows[k][2]


def inner_solutions(t):
    """{eb_id: row index} of the best Gaia astrometric orbit at P1 for each EB."""
    cls = np.asarray(t["triple_class"]).astype(str)
    st = np.asarray(t["solution_type"]).astype(str)
    best = {}
    for i in np.where((cls == "inner") & np.isfinite(np.asarray(t["inclination"], float))
                      & np.isfinite(np.asarray(t["node_deg"], float)))[0]:
        if not is_astrometric(st[i]) or st[i] not in INNER_PREFER:
            continue
        if abs(_f(t["gaia_period"][i]) / _f(t["tess_period"][i]) - 1) > 0.01:
            continue                                     # the photocentre orbit is at P1 itself
        e = str(t["eb_id"][i]); key = INNER_PREFER.index(st[i])
        if e not in best or key < best[e][0]:
            best[e] = (key, i)
    return {e: i for e, (_, i) in best.items()}


def read_multiple_orbits(path):
    """Rows of the two-orbit table as (source_id, period, inclination, node) when the layout is one
    row per orbit; otherwise (None, column list) so the report can show what is there."""
    if not path or not Path(path).exists():
        return None, None
    from ebatlas.gaia_mirror import read_parquet
    t = read_parquet(path)
    name = {c.lower(): c for c in t.colnames}
    need = ("source_id", "period", "inclination", "pos_ascending_node")
    if not all(c in name for c in need):
        return None, t.colnames
    out = []
    # DR4 layout (Dec 11): one row per source and solution, the second orbit in columns ending in 2
    # (period2, inclination2, pos_ascending_node2, ...); older layouts may have one row per orbit
    for r in t:
        sid = int(r[name["source_id"]])
        out.append((sid, _f(r[name["period"]]), _f(r[name["inclination"]]), _f(r[name["pos_ascending_node"]])))
        if all(c + "2" in name for c in ("period", "inclination", "pos_ascending_node")):
            out.append((sid, _f(r[name["period2"]]), _f(r[name["inclination2"]]), _f(r[name["pos_ascending_node2"]])))
    return out, t.colnames


def figures(m, out):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    out = Path(out)
    best = m[np.asarray(m["best"]).astype(str) == "True"] if len(m) else m
    written = []
    if len(best):
        im = np.sort(np.asarray(best["i_m_deg"], float))
        im = im[np.isfinite(im)]
        if len(im):
            fig, ax = new_figure()
            x = np.linspace(0, 90, 200)
            ax.plot(x, 1 - np.cos(np.radians(x)), color=LIGHT, lw=0.9, ls="--", label="Isotropic")
            ax.step(np.r_[0, im, 90], np.r_[0, np.arange(1, len(im) + 1) / len(im), 1], where="post", color=INK, lw=1.4,
                    label=f"TESS EB triples ({len(im)})")
            ax.set_xlim(0, 90); ax.set_ylim(0, 1)
            ax.set_xlabel(r"Mutual inclination $i_{\rm m}$ (deg)"); ax.set_ylabel("Cumulative fraction")
            ax.legend(loc="lower right")
            written.append(save(fig, out / "mutual_inclination_cdf"))
            fig, ax = new_figure()
            r = np.asarray(best["P2"], float) / np.asarray(best["P1"], float)
            lo, hi = np.asarray(best["i_m_lo"], float), np.asarray(best["i_m_hi"], float)
            v = np.asarray(best["i_m_deg"], float)
            ok = np.isfinite(v)
            ax.errorbar(r[ok], v[ok], [np.clip(v - lo, 0, None)[ok], np.clip(hi - v, 0, None)[ok]], fmt="o", ms=3.5,
                        color=INK, elinewidth=0.6, capsize=0)
            ax.set_xscale("log"); ax.set_ylim(0, 90)
            ax.set_xlabel(r"$P_2/P_1$"); ax.set_ylabel(r"$i_{\rm m}$ (deg)")
            written.append(save(fig, out / "mutual_inclination_vs_ratio"))
    if len(m) and "omega1_gaia_deg" in m.colnames:
        a = np.asarray(m["omega1_fit_deg"], float); b = np.asarray(m["omega1_gaia_deg"], float)
        ok = np.isfinite(a) & np.isfinite(b)
        if ok.any():
            fig, ax = new_figure(3.2, 3.2)
            d = (a - b + 90) % 180 - 90
            ax.plot([0, 180], [0, 180], color=LIGHT, lw=0.8)
            ax.errorbar(b[ok], b[ok] + d[ok], np.asarray(m["omega1_fit_err_deg"], float)[ok], fmt="o", ms=3, color=INK,
                        elinewidth=0.6, capsize=0)
            ax.set_xlim(0, 180); ax.set_ylim(-20, 200); ax.set_aspect("equal")
            ax.set_xlabel(r"$\Omega_1$, Gaia inner orbit (deg)"); ax.set_ylabel(r"$\Omega_1$, edge-on fit (deg)")
            written.append(save(fig, out / "omega1_check"))
    return written


def report(m, n_outer, have_ast, mo_cols, min_snr, max_bb=0.6, ast_lines=()):
    L = [f"# Mutual inclinations of TESS EB triples ({len(set(np.asarray(m['eb_id']).astype(str))) if len(m) else 0} EBs)", "",
         f"- Outer astrometric orbits (confirmed + candidates, one per EB, inner pair not ellipsoidal): {n_outer}",
         f"- Epoch astrometry: {'yes' if have_ast else 'not found: only Gaia-published orbit pairs are used'}",
         "- i_m is folded to [0°, 90°]: astrometry leaves each node uncertain by 180°, so prograde and retrograde "
         "configurations are not told apart.", ""]
    if ast_lines:
        L += list(ast_lines) + [""]
    if mo_cols is not None:
        L.append(f"- nss_multiple_orbits columns: {', '.join(mo_cols)}")
    if not len(m):
        return "\n".join(L + ["No mutual inclinations.", ""]) + "\n"
    meth = np.asarray(m["method"]).astype(str)
    for k in ("gaia_pair", "epoch_fit", "multiple"):
        L.append(f"- {k}: {np.sum(meth == k)} EBs")
    chk = np.isfinite(np.asarray(m["omega1_gaia_deg"], float)) & np.isfinite(np.asarray(m["omega1_fit_deg"], float))
    if chk.any():
        d = np.abs((np.asarray(m["omega1_fit_deg"], float) - np.asarray(m["omega1_gaia_deg"], float) + 90) % 180 - 90)[chk]
        L.append(f"- Check: where Gaia published the inner orbit, the edge-on fit's Ω1 differs from Gaia's by a median "
                 f"{np.median(d):.0f}° ({chk.sum()} EBs; within 20°: {np.mean(d < 20):.0%})")
    if "physical" in m.colnames:
        nphys = np.sum(np.asarray(m["physical"]).astype(str) != "True")
        L.append(f"- Left out of the statistics: {nphys} fits with no i_m or an implied |B−β| above {max_bb:g} "
                 "(a wobble larger than two stars can make: the fit took up something else, e.g. a mis-modelled outer "
                 "orbit, or the parallax is wrong). Listed below, not counted.")
    best = m[np.asarray(m["best"]).astype(str) == "True"]
    im = np.asarray(best["i_m_deg"], float); im = im[np.isfinite(im)]
    if len(im) >= 3:
        d, p = ks_uniform(np.cos(np.radians(im)))
        L += ["", "## Distribution (one value per EB)", "",
              f"- {len(im)} EBs; median i_m {np.median(im):.0f}°; below 10°: {np.mean(im < 10):.0%} (isotropic "
              f"{1 - np.cos(np.radians(10)):.1%}); below 20°: {np.mean(im < 20):.0%} (isotropic {1 - np.cos(np.radians(20)):.0%}); "
              f"40–60° (Kozai–Lidov range): {np.mean((im > 40) & (im < 60)):.0%} (isotropic "
              f"{np.cos(np.radians(40)) - np.cos(np.radians(60)):.0%})",
              f"- KS against isotropic (cos i_m uniform): D = {d:.2f}, p = {p:.2g}"]
    L += ["", "## Per EB", "", "| eb_id | method | P1 (d) | P2 (d) | morphology | Ω1 (°) | i2 (°) | Ω2 (°) | i_m (°) | "
          "α1 (mas) | α1/σ | implied \\|B−β\\| |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in m[np.argsort(np.asarray(m["i_m_deg"], float))]:
        L.append(f"| {r['eb_id']} | {r['method']} | {r['P1']:.3f} | {r['P2']:.0f} | {r['morph_class']} | "
                 f"{r['omega1_deg']:.0f} ± {r['omega1_err_deg']:.0f} | {r['i2_deg']:.0f} | {r['omega2_deg']:.0f} | "
                 f"{r['i_m_deg']:.0f} ({r['i_m_lo']:.0f}–{r['i_m_hi']:.0f}) | {_f(r['alpha1_mas']):.3f} | "
                 f"{_f(r['alpha1_snr']):.0f} | {_f(r['implied_B_minus_beta']):.2f} |")
    L += ["", f"Epoch fits kept: α1/σ ≥ {min_snr:g}, implied |B−β| ≤ {max_bb:g} and the free-phase cosine terms below half the sine ones. "
          "implied |B−β| = α1 / (a1 · parallax): the secondary's mass share minus its light share; values above ~0.5 "
          "are unphysical for two stars and flag a bad fit or a wrong parallax.", ""]
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--catalog"); ap.add_argument("--refit")
    ap.add_argument("--astrometry", help="default data/<name>/mirror/epoch_astrometry.parquet")
    ap.add_argument("--multiple-orbits", help="default data/<name>/mirror/nss_multiple_orbits.parquet")
    ap.add_argument("--min-snr", type=float, default=4.0)
    ap.add_argument("--max-b-minus-beta", type=float, default=0.6,
                    help="epoch fits whose implied |B - beta| (the wobble over a1 x parallax) exceeds this are "
                         "unphysical for two stars and left out of the statistics")
    ap.add_argument("--astrometry-level", choices=("transit", "ccd"), default="transit",
                    help="one position per transit with the DR4 catalog's cuts (default) or every AF CCD")
    ap.add_argument("--no-k", action="store_true", help="do not scale the per-transit errors by k(G, BP-RP)")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded")
    mirror = Path(paths.data_dir) / "mirror"
    a.astrometry = a.astrometry or str(mirror / "epoch_astrometry.parquet")
    a.multiple_orbits = a.multiple_orbits or str(mirror / "nss_multiple_orbits.parquet")
    atlas = Path(a.atlas)
    tf = atlas / "triples" / "triples.csv"
    if not tf.exists():
        raise SystemExit(f"{tf} not found: run scripts/13_triples.py first")
    t = Table.read(tf, format="ascii.csv")
    from ebatlas.catalogs import apply_refit, load_catalog
    from ebatlas.morphology import allowed, attach, lookup
    cat = load_catalog(a.catalog, a.name)
    if a.refit and Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    t0 = {str(r["eb_id"]): _f(r["t0_btjd"]) for r in cat}
    if "morph_class" not in t.colnames:
        attach(t, lookup(cat))
    errs = gaia_errors(Path(paths.orbit_cache_dir) / f"{paths.orbit_cache_prefix}nss_two_body_orbit.ecsv")
    cls = np.asarray(t["triple_class"]).astype(str)
    cls_al = np.where(allowed(t["morph_class"], "alignment"), cls, "excluded")
    outer_idx = one_orbit_per_eb(t["eb_id"], cls_al, t["solution_type"], t["inclination"])
    outer_idx = [i for i in outer_idx if np.isfinite(_f(t["node_deg"][i]))]
    inner_by = inner_solutions(t)

    from importlib import util
    spec = util.spec_from_file_location("s16", Path(__file__).with_name("16_vet_tertiaries.py"))
    s16 = util.module_from_spec(spec); spec.loader.exec_module(s16)
    ast = s16.Astrometry(a.astrometry, level=a.astrometry_level, use_k=not a.no_k)
    print(f"{len(outer_idx)} outer astrometric orbits; {len(inner_by)} Gaia inner photocentre orbits; "
          f"epoch astrometry: {'yes, level ' + a.astrometry_level if ast.tab is not None else 'no'}")
    rows = []

    def add(method, eb, r_out, om1, om1_err, i1=None, i1_err=None, fit=None, om1_gaia=np.nan):
        sid = int(r_out["dr4_source_id"])
        i2, om2 = _f(r_out["inclination"]), _f(r_out["node_deg"])
        i2e, om2e = errors_for(errs, sid, r_out["solution_type"], _f(r_out["gaia_period"]))
        med, lo, hi = mutual_inclination_mc(om1, om1_err, i2, i2e, om2, om2e, i1=i1, i1_err=i1_err)
        P1, P2 = _f(r_out["tess_period"]), _f(r_out["gaia_period"])
        plx, M = _f(r_out["parallax"]), _f(r_out["m_eb"]) if "m_eb" in t.colnames else np.nan
        a1 = ((M if np.isfinite(M) and M > 0 else 2.0) * (P1 / 365.25) ** 2) ** (1 / 3)
        alpha = fit["alpha1_mas"] if fit else np.nan
        rows.append(dict(eb_id=eb, method=method, dr4_source_id=sid, morph_class=str(r_out["morph_class"]),
                         outer_solution=str(r_out["solution_type"]), triple_class=str(r_out["triple_class"]),
                         P1=P1, P2=P2, omega1_deg=om1, omega1_err_deg=om1_err, i1_deg=i1 if i1 is not None else np.nan,
                         i2_deg=i2, i2_err_deg=i2e, omega2_deg=om2, omega2_err_deg=om2e, i_m_deg=med, i_m_lo=lo, i_m_hi=hi,
                         alpha1_mas=alpha, alpha1_snr=(alpha / fit["alpha1_err_mas"]) if fit else np.nan,
                         implied_B_minus_beta=(alpha / (a1 * plx)) if fit and np.isfinite(plx) and plx > 0 else np.nan,
                         inner_cos_ratio=fit["inner_cos_ratio"] if fit else np.nan,
                         i2_fit_deg=fit["i2_fit_deg"] if fit else np.nan, omega2_fit_deg=fit["Omega2_fit_deg"] if fit else np.nan,
                         omega1_fit_deg=fit["omega1_deg"] if fit else np.nan,
                         omega1_fit_err_deg=fit["omega1_err_deg"] if fit else np.nan, omega1_gaia_deg=om1_gaia))

    for i in outer_idx:
        r = t[i]; eb = str(r["eb_id"])
        om1_gaia = np.nan
        if eb in inner_by:
            ri = t[inner_by[eb]]
            sid = int(ri["dr4_source_id"])
            i1e, om1e = errors_for(errs, sid, ri["solution_type"], _f(ri["gaia_period"]))
            om1_gaia = _f(ri["node_deg"])
            add("gaia_pair", eb, r, om1_gaia, om1e, i1=_f(ri["inclination"]), i1_err=i1e)
        obs = ast.obs(int(r["dr4_source_id"])) if ast.tab is not None else None
        if obs is None or eb not in t0 or str(r["morph_class"]) == "ellipsoidal":
            continue
        tp = _f(r["t_periastron_btjd"])
        tp_years = (tp - J2016_BTJD) / 365.25 if np.isfinite(tp) else np.nan
        try:
            fit = joint_astrometric_fit(obs, _f(r["tess_period"]), t0[eb], _f(r["gaia_period"]), tp_years,
                                        _f(r["eccentricity"]))
        except Exception as ex:                          # one bad EB must not stop the run
            print(f"  {eb}: epoch fit FAILED ({type(ex).__name__}: {ex})")
            continue
        snr = fit["alpha1_mas"] / fit["alpha1_err_mas"] if fit["alpha1_err_mas"] > 0 else 0
        if snr >= a.min_snr and fit["inner_cos_ratio"] < 0.5:
            add("epoch_fit", eb, r, fit["omega1_deg"], fit["omega1_err_deg"], fit=fit, om1_gaia=om1_gaia)
        print(f"  {eb}: alpha1 {fit['alpha1_mas']:.3f} ± {fit['alpha1_err_mas']:.3f} mas, Omega1 {fit['omega1_deg']:.0f}"
              f"{' (kept)' if snr >= a.min_snr and fit['inner_cos_ratio'] < 0.5 else ''}")

    mo, mo_cols = read_multiple_orbits(a.multiple_orbits)
    if mo:
        by_sid = {}
        for sid, P, inc, node in mo:
            by_sid.setdefault(sid, []).append((P, inc, node))
        sid_to_eb = {int(s): (str(e), float(p)) for s, e, p in zip(t["dr4_source_id"], t["eb_id"], t["tess_period"])}
        for sid, orbits in by_sid.items():
            if sid not in sid_to_eb or len(orbits) < 2:
                continue
            eb, P1 = sid_to_eb[sid]
            inn = [o for o in orbits if np.isfinite(o[0]) and abs(o[0] / P1 - 1) < 0.01]
            out_ = [o for o in orbits if np.isfinite(o[0]) and o[0] > 5 * P1]
            if inn and out_:
                rr = dict(zip(t.colnames, t[np.asarray(t["eb_id"]).astype(str) == eb][0]))
                rr.update(gaia_period=out_[0][0], inclination=out_[0][1], node_deg=out_[0][2], solution_type="multiple")
                add("multiple", eb, rr, inn[0][2], np.nan, i1=inn[0][1])

    m = Table(rows=rows) if rows else Table()
    if len(m):
        bb = np.asarray(m["implied_B_minus_beta"], float)
        m["physical"] = ~(np.isfinite(bb) & (bb > a.max_b_minus_beta)) & np.isfinite(np.asarray(m["i_m_deg"], float))
        # one value per EB: Gaia pair > two-orbit table > epoch fit (Gaia's own two orbits are the cleanest)
        order = {"gaia_pair": 0, "multiple": 1, "epoch_fit": 2}
        best = {}
        for k, r in enumerate(m):
            if not bool(r["physical"]):
                continue
            key = order[str(r["method"])]
            if str(r["eb_id"]) not in best or key < best[str(r["eb_id"])][0]:
                best[str(r["eb_id"])] = (key, k)
        m["best"] = np.isin(np.arange(len(m)), [k for _, k in best.values()])
    out = atlas / "mutual_inclinations"
    out.mkdir(parents=True, exist_ok=True)
    m.write(out / "mutual.csv", format="ascii.csv", overwrite=True)
    figures(m, out / "figures")
    rep = report(m, len(outer_idx), ast.tab is not None, mo_cols, a.min_snr, a.max_b_minus_beta, ast.summary())
    (out / "mutual_report.md").write_text(rep)
    print(rep); print(f"-> {out}/")


if __name__ == "__main__":
    main()
