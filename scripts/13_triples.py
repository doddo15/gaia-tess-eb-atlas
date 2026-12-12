"""Third bodies: what each Gaia orbit on an EB is, light-time tests with TESS timings, masses, alignment.

    python scripts/13_triples.py                         # TEBC: atlas/tebc/orbits/orbits.csv -> atlas/tebc/triples/
    python scripts/13_triples.py --control data/tebc/mirror/nss_control.parquet   # + Gaia's inclination bias
    python scripts/13_triples.py --name tess_mms

Needs step 11 run with the orbit columns of Dec 10, 2026 (t_periastron, pos_ascending_node,
semi_major_axis, parallax; rerun `11_orbits.py`, it reads its cache), the refit timings
(data/<name>/refit_timings.csv) and, for the reference epoch, data/<name>/mirror/gaia_source.parquet
(else --ref-epoch). See src/ebatlas/triples.py for the tests and their assumptions.

--control: astrometric orbits of stars that are not our EBs (columns inclination and period, any
of .parquet/.ecsv/.csv; scripts/mirror_extract.py --nss-control makes one on the mirror). Without
it the alignment test is against isotropy only, which ignores Gaia's own preference for face-on orbits.

Writes atlas/<name>/triples/: triples.csv (one row per solution and EB), triples_report.md,
alignment.json, figures/ (one panel per file, png + pdf: p1_p2, p2_e2, cos_i2, cos_i2_by_period_ratio,
cos_i2_by_e2, etv_over_rv, outer_fraction_vs_p1, outer_fraction_vs_p1_by_morphology) and pages/<eb_id>_<solution>_<P>d.png (TESS O-C with
the predicted light-time curve) for every outer orbit with timings.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.triples import (CLASSES, DR4_BASELINE_D, OUTER_CLASSES, aligned_fraction, alignment_stats, btjd_of_julian_year, classify,
                             dynamical_etv_amplitude, eb_mass_from_teff, fit_ltte, is_astrometric, ltte_shape,
                             max_ltte_amplitude, min_mutual_inclination, one_orbit_per_eb, predicted_ltte_amplitude,
                             predicted_ltte_amplitudes, rv_star, stability_margin, tertiary_mass, ti_noise_null)

COLORS = dict(zip(CLASSES, ["#257de0", "#008a17", "#00b894", "#f2a600", "#ec4647", "#ee7fac", "#6a4ce2", "#9b9b9b"]))


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return np.nan
    return v if np.isfinite(v) else np.nan


def read_any(path):
    path = Path(path)
    if path.suffix == ".parquet":
        from ebatlas.gaia_mirror import read_parquet
        return read_parquet(path)
    return Table.read(path, format="ascii.csv" if path.suffix == ".csv" else None)


def ref_epoch_btjd(args, paths):
    if args.ref_epoch:
        return btjd_of_julian_year(args.ref_epoch), f"--ref-epoch {args.ref_epoch}"
    f = Path(paths.data_dir) / "mirror" / "gaia_source.parquet"
    if f.exists():
        from ebatlas.gaia_mirror import read_parquet
        ep = np.asarray(read_parquet(f, columns=["ref_epoch"])["ref_epoch"], float)
        ep = ep[np.isfinite(ep)]
        if len(ep):
            y = float(np.median(ep))
            return btjd_of_julian_year(y), f"gaia_source.ref_epoch = J{y:g}"
    return btjd_of_julian_year(2016.0), "J2016.0 assumed (DR3 convention; check)"


def eb_masses(orb, rv_fits, teff_by_eb, catalog_masses=None):
    """{eb_id: (M_eb, source)}: our RV fit, else Gaia's inner SB2 (M sin^3 i), else the catalog's own
    m1 + m2 (the M&M SED masses), else Teff guess, else 2."""
    out = {}
    for r in orb:
        if str(r["period_relation"]) == "match" and np.isfinite(_f(r["m1_sin3i"])) and np.isfinite(_f(r["m2_sin3i"])):
            m = _f(r["m1"]) + _f(r["m2"]) if np.isfinite(_f(r["m1"])) else _f(r["m1_sin3i"]) + _f(r["m2_sin3i"])
            out[str(r["eb_id"])] = (m, "Gaia inner SB2")
    if rv_fits is not None:
        for r in rv_fits:
            if str(r.get("good", "True")) in ("True", "1") and np.isfinite(_f(r["m1_sin3i"])):
                m = _f(r["m1"]) + _f(r["m2"]) if np.isfinite(_f(r["m1"])) else _f(r["m1_sin3i"]) + _f(r["m2_sin3i"])
                out[str(r["eb_id"])] = (m, "our RV fit")
    for eb, m in (catalog_masses or {}).items():
        if eb not in out and np.isfinite(m) and m > 0:
            out[eb] = (m, "catalog")
    for eb, teff in teff_by_eb.items():
        if eb not in out and np.isfinite(eb_mass_from_teff(teff)):
            out[eb] = (eb_mass_from_teff(teff), "Teff guess")
    return out


def oc_page(eb, sol_label, tim, P_in, t0, row, fit, tp_btjd, out):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, MUTED, new_figure, save
    E, T, s = (np.asarray(tim[c], float) for c in ("E", "T", "T_err"))
    oc = (T - (t0 + P_in * E)) * 86400.0
    P, e, w = row["gaia_period"], _f(row["eccentricity"]), np.radians(_f(row["omega_deg"]) if np.isfinite(_f(row["omega_deg"])) else 0.0)
    tt = np.linspace(min(T.min(), tp_btjd - P), T.max() + 30, 800)
    fig, ax = new_figure(5.0, 2.9)
    g = ltte_shape(tt, P, tp_btjd, e, w)
    gT = ltte_shape(T, P, tp_btjd, e, w)
    pred, kind = row["ltte_pred_s"], str(row["ltte_pred_kind"])
    if np.isfinite(pred):
        if kind == "spectroscopic":
            ax.plot(tt, pred * (g - np.median(gT)), color=MUTED, lw=0.9, ls="--", label="Gaia RV orbit")
        else:
            ax.plot(tt, pred * (g - np.median(gT)), color=MUTED, lw=0.9, ls="--", label="Gaia astrometric orbit")
            ax.plot(tt, -pred * (g - np.median(gT)), color=MUTED, lw=0.9, ls=":")
    a = fit["amp_s"]
    ax.plot(tt, a * (g - np.median(gT)), color=ACCENT, lw=1.2, label=f"Fit, {a:+.0f} $\\pm$ {fit['amp_err_s']:.0f} s")
    ax.errorbar(T, oc - np.median(oc), s * 86400 * fit["err_scale"], fmt="o", ms=3.5, color=INK, elinewidth=0.7,
                capsize=0, label="TESS")
    ax.set_xlabel("BTJD"); ax.set_ylabel(r"$O-C$ (s)")
    ax.text(0.02, 0.96, f"{eb.replace('TIC', 'TIC ')}   $P_2$ = {P:.0f} d   {sol_label}", transform=ax.transAxes,
            ha="left", va="top", fontsize=8)
    ax.legend(loc="lower right", ncol=3, fontsize=7)
    save(fig, Path(out).with_suffix(""), pdf=False)


FIG_ORDER = ("Orbital", "AstroSpectroSB1", "OrbitalAlternative", "OrbitalPoorlyConstrained", "OrbitalTargetedSearch",
             "SB1", "RVS", "VIMO")


def one_solution_per_eb(t, classes=("outer_confirmed", "outer_candidate")):
    """Indices of one outer solution per EB for plots: confirmed before candidate, astrometric first."""
    cls = np.asarray(t["triple_class"]).astype(str)
    st = np.asarray(t["solution_type"]).astype(str)
    eb = np.asarray(t["eb_id"]).astype(str)
    best = {}
    for i in np.where(np.isin(cls, classes))[0]:
        key = (classes.index(cls[i]), FIG_ORDER.index(st[i]) if st[i] in FIG_ORDER else 99)
        if eb[i] not in best or key < best[eb[i]][0]:
            best[eb[i]] = (key, i)
    return np.array(sorted(i for _, i in best.values()), int)


def _cdf(ax, x, **kw):
    x = np.sort(np.asarray(x, float)[np.isfinite(x)])
    if len(x):
        ax.step(np.r_[0, x, 1], np.r_[0, np.arange(1, len(x) + 1) / len(x), 1], where="post", **kw)


def figures(t, control, base, out):
    """One file per panel in <out>/ (png + pdf), plain style (ebatlas.figstyle)."""
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, binomial_err, new_figure, save
    out = Path(out)
    cls = np.asarray(t["triple_class"]).astype(str)
    idx = one_solution_per_eb(t)
    conf = idx[cls[idx] == "outer_confirmed"]; cand = idx[cls[idx] == "outer_candidate"]
    P1, P2, e2 = (np.asarray(t[c], float) for c in ("tess_period", "gaia_period", "eccentricity"))
    written = []

    def two_classes(ax, x, y):
        ax.scatter(x[cand], y[cand], s=9, facecolors="none", edgecolors=MUTED, linewidths=0.6,
                   label=f"Candidate ({len(cand)})")
        ax.scatter(x[conf], y[conf], s=10, color=ACCENT, lw=0, label=f"Confirmed by eclipse timing ({len(conf)})")

    # P1 vs P2
    fig, ax = new_figure()
    two_classes(ax, P1, P2)
    xx = np.array([0.1, 300.0])
    ax.plot(xx, 5 * xx, color=LIGHT, lw=0.8, ls="--", zorder=0)
    ax.axhline(DR4_BASELINE_D, color=LIGHT, lw=0.8, ls=":", zorder=0)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$P_1$ (d)"); ax.set_ylabel(r"$P_2$ (d)")
    ax.legend(loc="lower right")
    written.append(save(fig, out / "p1_p2"))

    # P2 vs e2
    fig, ax = new_figure()
    two_classes(ax, P2, e2)
    ax.set_xscale("log"); ax.set_ylim(0, 1)
    ax.set_xlabel(r"$P_2$ (d)"); ax.set_ylabel(r"$e_2$")
    ax.legend(loc="upper left")
    written.append(save(fig, out / "p2_e2"))

    # |cos i2|: one astrometric orbit per EB, against the control and isotropy
    inc = np.asarray(t["inclination"], float)
    ia = one_orbit_per_eb(t["eb_id"], cls, t["solution_type"], inc)
    c2 = np.abs(np.cos(np.radians(inc)))
    ctrl = None
    if control is not None and len(control):
        ctrl = np.abs(np.cos(np.radians(np.asarray(control["inclination"], float))))
    fig, ax = new_figure()
    ax.plot([0, 1], [0, 1], color=LIGHT, lw=0.8, ls="--")
    if ctrl is not None:
        _cdf(ax, ctrl, color=MUTED, lw=1.2, label=f"Gaia orbits, other stars ({np.isfinite(ctrl).sum()})")
    _cdf(ax, c2[ia], color=INK, lw=1.4, label=f"Outer orbits of TESS EBs ({len(ia)})")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel(r"$|\cos i_2|$"); ax.set_ylabel("Cumulative fraction")
    ax.legend(loc="lower right")
    written.append(save(fig, out / "cos_i2"))

    # the same split by period ratio and by e2
    ratio = P2 / P1
    for name, lo_mask, labels in (("cos_i2_by_period_ratio", ratio[ia] < 300, (r"$P_2/P_1 < 300$", r"$P_2/P_1 \geq 300$")),
                                  ("cos_i2_by_e2", e2[ia] < 0.3, (r"$e_2 < 0.3$", r"$e_2 \geq 0.3$"))):
        fig, ax = new_figure()
        ax.plot([0, 1], [0, 1], color=LIGHT, lw=0.8, ls="--")
        if ctrl is not None:
            _cdf(ax, ctrl, color=LIGHT, lw=1.0)
        _cdf(ax, c2[ia][lo_mask], color=ACCENT, lw=1.4, label=f"{labels[0]} ({lo_mask.sum()})")
        _cdf(ax, c2[ia][~lo_mask], color=ACCENT2, lw=1.4, label=f"{labels[1]} ({(~lo_mask).sum()})")
        ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        ax.set_xlabel(r"$|\cos i_2|$"); ax.set_ylabel("Cumulative fraction")
        ax.legend(loc="lower right")
        written.append(save(fig, out / name))

    # spectroscopic outer orbits: timing amplitude over the RV prediction
    rs = np.asarray(t["rv_star"]).astype(str)
    A, sA, Arv = (np.asarray(t[c], float) for c in ("ltte_amp_s", "ltte_amp_err_s", "ltte_pred_rv_s"))
    k = np.isin(rs, ("eb", "tertiary", "neither")) & np.isin(cls, ("outer_confirmed", "outer_candidate", "outer_contradicted"))
    if k.any():
        fig, ax = new_figure()
        for y in (1, -1):
            ax.axhline(y, color=LIGHT, lw=0.8, ls="--", zorder=0)
        ax.axhline(0, color=LIGHT, lw=0.6, zorder=0)
        ok = k & (cls == "outer_confirmed")
        ax.errorbar(P2[k & ~ok], (A / Arv)[k & ~ok], (sA / Arv)[k & ~ok], fmt="o", ms=3.5, mfc="none", mec=MUTED,
                    ecolor=LIGHT, elinewidth=0.6, label="Candidate or contradicted")
        ax.errorbar(P2[ok], (A / Arv)[ok], (sA / Arv)[ok], fmt="o", ms=3.5, color=ACCENT, ecolor=ACCENT,
                    elinewidth=0.6, label="Confirmed")
        ax.set_xscale("log"); ax.set_ylim(-2.6, 2.6)
        ax.set_xlabel(r"$P_2$ (d)"); ax.set_ylabel(r"$A_{\rm ETV} / A_{\rm RV}$")
        ax.legend(loc="upper left")
        written.append(save(fig, out / "etv_over_rv"))

    # how often a tight binary has a Gaia outer orbit, against P1
    if base is not None and len(base):
        bp = np.asarray(base["period"], float)
        has = np.isin(np.asarray(base["eb_id"]).astype(str), np.asarray(t["eb_id"]).astype(str)[idx])
        edges = np.array([0.2, 0.4, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 13.0, 30.0])
        cen, f, fe = [], [], []
        for lo, hi in zip(edges[:-1], edges[1:]):
            m = (bp >= lo) & (bp < hi)
            if m.sum() >= 30:
                cen.append(np.sqrt(lo * hi)); f.append(has[m].mean()); fe.append(binomial_err(has[m].sum(), m.sum()))
        if cen:
            fig, ax = new_figure()
            ax.errorbar(cen, np.array(f) * 100, np.array(fe) * 100, fmt="o", ms=4, color=INK, elinewidth=0.8, capsize=0)
            ax.set_xscale("log"); ax.set_ylim(0, None)
            ax.set_xlabel(r"$P_1$ (d)"); ax.set_ylabel("EBs with a Gaia outer orbit (%)")
            written.append(save(fig, out / "outer_fraction_vs_p1"))
        if "morph_class" in base.colnames:
            mc = np.asarray(base["morph_class"]).astype(str)
            fig, ax = new_figure()
            drew = False
            for lab, classes, col, mk, dx in (("Detached", ("detached",), INK, "o", 0.97),
                                              ("Semi-detached", ("semidetached",), ACCENT, "s", 1.0),
                                              ("Overcontact", ("overcontact",), ACCENT2, "D", 1.03)):
                cx, fy, fey = [], [], []
                for lo, hi in zip(edges[:-1], edges[1:]):
                    m = (bp >= lo) & (bp < hi) & np.isin(mc, classes)
                    if m.sum() >= 30:
                        cx.append(np.sqrt(lo * hi) * dx); fy.append(has[m].mean()); fey.append(binomial_err(has[m].sum(), m.sum()))
                if cx:
                    drew = True
                    ax.errorbar(cx, np.array(fy) * 100, np.array(fey) * 100, fmt=mk, ms=3.5, color=col, mfc=col,
                                elinewidth=0.7, capsize=0, label=lab)
            if drew:
                ax.set_xscale("log"); ax.set_ylim(0, None)
                ax.set_xlabel(r"$P_1$ (d)"); ax.set_ylabel("EBs with a Gaia outer orbit (%)")
                ax.legend(loc="upper right")
                written.append(save(fig, out / "outer_fraction_vs_p1_by_morphology"))
            else:
                import matplotlib.pyplot as plt
                plt.close(fig)
    return written


def tertiary_fraction(t, base, edges=(0.2, 0.6, 1.0, 2.0, 3.0, 5.0, 10.0, 30.0), morph=None):
    """Rows (P1 range, EBs, with an outer orbit, fraction, error); morph: only EBs of these classes."""
    from ebatlas.figstyle import binomial_err
    idx = one_solution_per_eb(t)
    has = np.isin(np.asarray(base["eb_id"]).astype(str), np.asarray(t["eb_id"]).astype(str)[idx])
    bp = np.asarray(base["period"], float)
    keep = np.ones(len(bp), bool) if morph is None or "morph_class" not in base.colnames else \
        np.isin(np.asarray(base["morph_class"]).astype(str), morph)
    rows = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (bp >= lo) & (bp < hi) & keep
        if m.sum():
            rows.append((lo, hi, int(m.sum()), int(has[m].sum()), float(has[m].mean()), float(binomial_err(has[m].sum(), m.sum()))))
    return rows


def base_sample(catalog, name, triage_file):
    """Every EB Gaia observed (triage), minus off-target ones; the catalog if there is no triage."""
    from ebatlas.catalogs import load_catalog
    try:
        cat = load_catalog(catalog, name)
    except Exception:
        return None
    from ebatlas.morphology import lookup
    per = {str(r["eb_id"]): _f(r["period"]) for r in cat}
    lut = lookup(cat)
    ids = list(per)
    if Path(triage_file).exists():
        tr = Table.read(triage_file, format="ascii.csv")
        cl = np.asarray(tr["class"]).astype(str) if "class" in tr.colnames else np.full(len(tr), "")
        ids = [str(e) for e, c in zip(tr["eb_id"], cl) if c != "off_target" and str(e) in per]
    return Table({"eb_id": ids, "period": [per[e] for e in ids],
                  "morph_class": [lut[e][1] for e in ids], "morph_coeff": [lut[e][0] for e in ids]})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--timings", default=None, help="default data/<name>/refit_timings.csv")
    ap.add_argument("--refit", default=None, help="default data/<name>/refit_graded.csv")
    ap.add_argument("--control", help="astrometric orbits of non-EB stars, for Gaia's inclination bias")
    ap.add_argument("--ref-epoch", type=float, help="Julian year of t_periastron's zero (default: gaia_source.ref_epoch)")
    ap.add_argument("--catalog", default=None, help="for the share of EBs with an outer orbit (default from --name)")
    ap.add_argument("--no-pages", action="store_true")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", timings="refit_timings", refit="refit_graded", catalog="catalog")
    out = Path(a.atlas) / "triples"
    (out / "pages").mkdir(parents=True, exist_ok=True)

    orb = Table.read(Path(a.atlas) / "orbits" / "orbits.csv", format="ascii.csv")
    for c in ("t_periastron", "a0", "parallax", "node_deg"):
        if c not in orb.colnames:
            raise SystemExit(f"orbits.csv has no {c}: rerun scripts/11_orbits.py (it reads its cache) first")
    ref, ref_note = ref_epoch_btjd(a, paths)
    tim = Table.read(a.timings, format="ascii.csv") if Path(a.timings).exists() else None
    tim_by = {}
    if tim is not None:
        for eb in np.unique(np.asarray(tim["eb_id"]).astype(str)):
            tim_by[eb] = tim[np.asarray(tim["eb_id"]).astype(str) == eb]
    ref_t0 = {}
    if Path(a.refit).exists():
        rf = Table.read(a.refit, format="ascii.csv")
        for r in rf:
            ref_t0[str(r["eb_id"])] = (_f(r["refit_period"]), _f(r["refit_t0"]))
    tri = Path(a.atlas) / "triage" / "triage.csv"
    teff = {}
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        if "teff" in tt.colnames:
            teff = {str(r["eb_id"]): _f(r["teff"]) for r in tt}
    cat_m = {}
    try:                                   # the catalog's own masses (M&Ms: SED, Table 3) and Teff without a triage
        from ebatlas.catalogs import load_catalog
        cat = load_catalog(a.catalog, a.name)
        if "m1" in cat.colnames and "m2" in cat.colnames:
            cat_m = {str(r["eb_id"]): _f(r["m1"]) + _f(r["m2"]) for r in cat}
        if "teff" in cat.colnames:
            for r in cat:
                if not np.isfinite(teff.get(str(r["eb_id"]), np.nan)):
                    teff[str(r["eb_id"])] = _f(r["teff"])
    except Exception:
        pass
    rvf = Path(a.atlas) / "rv" / "rv_fits.csv"
    masses = eb_masses(orb, Table.read(rvf, format="ascii.csv") if rvf.exists() else None, teff, cat_m)
    control = read_any(a.control) if a.control else None

    rows, n_pages = [], 0
    for r in orb:
        d = {k: (r[k] if not hasattr(r[k], "item") else r[k].item()) for k in orb.colnames}
        for k in ("gaia_period", "tess_period", "eccentricity", "omega_deg", "inclination", "a0", "parallax",
                  "t_periastron", "k1", "significance", "node_deg"):
            d[k] = _f(d.get(k))
        eb = str(d["eb_id"])
        m_eb, m_src = masses.get(eb, (2.0, "assumed 2 Msun"))
        d.update(m_eb=m_eb, m_eb_source=m_src)
        astro = is_astrometric(d["solution_type"])
        d["a12_au_min"] = d["a0"] / d["parallax"] if astro and d["parallax"] > 0 else np.nan
        d["m3"] = tertiary_mass(d["a12_au_min"], d["gaia_period"], m_eb) if str(d["period_relation"]) == "outer" else np.nan
        d["stability_margin"] = stability_margin(d["tess_period"], d["gaia_period"], d["eccentricity"], m_eb, d["m3"]) \
            if str(d["period_relation"]) == "outer" else np.nan
        d["ltte_pred_s"], d["ltte_pred_kind"] = predicted_ltte_amplitude(d)
        pp = predicted_ltte_amplitudes(d)
        d["ltte_pred_ast_s"], d["ltte_pred_rv_s"] = pp["ast"], pp["rv"]
        outer = str(d["period_relation"]) == "outer"
        d["ltte_max_s"] = max_ltte_amplitude(d["gaia_period"], m_eb) if outer else np.nan
        d["dyn_etv_s"] = dynamical_etv_amplitude(d["tess_period"], d["gaia_period"], d["eccentricity"], m_eb, d["m3"]) \
            if outer else np.nan
        d["min_mutual_inc"] = float(min_mutual_inclination(d["inclination"])) if astro and np.isfinite(d["inclination"]) else np.nan
        fit = None
        tp = d["t_periastron"] + ref if np.isfinite(d["t_periastron"]) else np.nan
        d["t_periastron_btjd"] = tp
        if str(d["period_relation"]) == "outer" and eb in tim_by and np.isfinite(tp):
            w = np.radians(d["omega_deg"]) if np.isfinite(d["omega_deg"]) else 0.0
            T = tim_by[eb]
            fit = fit_ltte(T["E"], T["T"], T["T_err"], d["gaia_period"], tp, d["eccentricity"], w)
        for k in ("amp_s", "amp_err_s", "dchi2", "best_shift", "dchi2_best", "n", "span_d", "coverage"):
            d[f"ltte_{k}"] = fit[k] if fit else np.nan
        d["triple_class"], d["triple_reason"] = classify(d, fit)
        d.update(rv_star(d, fit))
        rows.append(d)
        if fit and not a.no_pages and eb in ref_t0 and np.isfinite(ref_t0[eb][0]):
            oc_page(eb, d["solution_type"], tim_by[eb], ref_t0[eb][0], ref_t0[eb][1], d, fit, tp,
                    out / "pages" / f"{eb}_{d['solution_type']}_{int(round(d['gaia_period']))}d.png")
            n_pages += 1
    t = Table(rows=rows)
    base = base_sample(a.catalog, a.name, tri)
    from ebatlas.morphology import allowed, attach, lookup
    try:
        from ebatlas.catalogs import load_catalog
        attach(t, lookup(load_catalog(a.catalog, a.name)))
    except Exception:
        attach(t, {})
    t.write(out / "triples.csv", format="ascii.csv", overwrite=True)
    cls = np.asarray(t["triple_class"]).astype(str)
    # the alignment test assumes an edge-on inner orbit: ellipsoidal variables need not eclipse
    cls_al = np.where(allowed(t["morph_class"], "alignment"), cls, "excluded")
    inc = np.asarray(t["inclination"], float)
    sig = np.asarray(t["significance"], float)
    ctrl_inc = None if control is None else np.asarray(control["inclination"], float)
    idx = one_orbit_per_eb(t["eb_id"], cls_al, t["solution_type"], inc)
    al = alignment_stats(inc[idx], ctrl_inc, significance=sig[idx])
    al["n_excluded_ellipsoidal"] = len(set(np.asarray(t["eb_id"]).astype(str)[(cls_al == "excluded")
                                                                          & np.isin(cls, ("outer_confirmed", "outer_candidate"))]))
    al["n_solutions"] = int(np.sum(np.isin(cls, ("outer_confirmed", "outer_candidate"))
                                   & np.array([is_astrometric(s) for s in t["solution_type"]]) & np.isfinite(inc)))
    ac = np.abs(np.cos(np.radians(inc[idx])))
    null = None if control is None else np.abs(np.cos(np.radians(ctrl_inc[np.isfinite(ctrl_inc)])))
    al["mixture_isotropic"] = aligned_fraction(ac)
    al["mixture_noise_null"] = aligned_fraction(ac, null=ti_noise_null(sig[idx], n_per=300))
    if null is not None:
        al["mixture_control"] = aligned_fraction(ac, null=null)
    Pout = np.asarray(t["gaia_period"], float)[idx]
    al_split = {}
    rat = Pout / np.asarray(t["tess_period"], float)[idx]
    e2 = np.asarray(t["eccentricity"], float)[idx]
    for lab, k in (("P_out < 1000 d", Pout < 1000), ("P_out >= 1000 d", Pout >= 1000),
                   ("P_out / P_in < 300", rat < 300), ("P_out / P_in >= 300", rat >= 300),
                   ("e_out < 0.3", e2 < 0.3), ("e_out >= 0.3", e2 >= 0.3),
                   ("significance >= 20", sig[idx] >= 20)):
        if k.sum() >= 10:
            al_split[lab] = {**alignment_stats(inc[idx][k], ctrl_inc, significance=sig[idx][k]),
                             "mixture": aligned_fraction(ac[k], null=null)}
    idc = one_orbit_per_eb(t["eb_id"], cls_al, t["solution_type"], inc, use_classes=("outer_confirmed",))
    al_conf = alignment_stats(inc[idc], significance=sig[idc]) if len(idc) >= 3 else {}
    mclass = np.asarray(t["morph_class"]).astype(str)[idx]
    for lab in ("detached", "semidetached", "overcontact"):
        k = mclass == lab
        if k.sum() >= 10:
            al_split[f"inner pair {lab}"] = {**alignment_stats(inc[idx][k], ctrl_inc, significance=sig[idx][k]),
                                             "mixture": aligned_fraction(ac[k], null=null)}
    figures(t, control, base, out / "figures")
    frac = tertiary_fraction(t, base) if base is not None else []
    frac_m = {k: tertiary_fraction(t, base, morph=(k,)) for k in ("detached", "semidetached", "overcontact")} \
        if base is not None and "morph_class" in base.colnames else {}
    rep = report(t, al, al_conf, al_split, ref_note, n_pages, control is not None, frac, frac_m)
    (out / "triples_report.md").write_text(rep)
    (out / "alignment.json").write_text(json.dumps({"candidates_and_confirmed": al, "confirmed": al_conf,
                                                    "subsets": al_split}, indent=1))
    print(rep)
    print(f"-> {out}/")


def _mix(m):
    if not m or not np.isfinite(m.get("f", np.nan)):
        return "too few"
    return (f"{m['f']:.0%} ({m['f_lo']:.0%}–{m['f_hi']:.0%}) nearly coplanar, spread σ ≈ {m['sigma_deg']:.0f}° "
            f"({m['sigma_lo']:.0f}–{m['sigma_hi']:.0f}°)")


def _per_eb(t, mask):
    return len(set(np.asarray(t["eb_id"]).astype(str)[mask]))


def report(t, al, al_conf, al_split, ref_note, n_pages, has_control, frac=(), frac_m=None):
    cls = np.asarray(t["triple_class"]).astype(str)
    eb = np.asarray(t["eb_id"]).astype(str)
    L = [f"# Gaia orbits on TESS EBs: inner pairs, third bodies, alignment ({len(t)} solution–EB pairs, "
         f"{len(set(eb))} EBs)", "",
         f"- t_periastron zero point: {ref_note}. Astrometric semi_major_axis taken as the photocentre a0 in mas.",
         "- Predicted light time: from K where Gaia measured one (exact for the star whose lines Gaia measured), "
         "else from the photocentre orbit (a lower limit if the EB gives most of the light; sign arbitrary, Gaia "
         "gives the node in [0°, 180°)).",
         "- One Gaia source often has several solutions (Orbital, OrbitalAlternative, AstroSpectroSB1, RVS): counts "
         "below are per solution *and* per EB; the alignment test uses one orbit per EB.",
         "", "| class | solutions | EBs | meaning |", "|---|---|---|---|"]
    meaning = dict(inner="the eclipsing pair's own orbit (P = TESS P or a simple multiple)",
                   outer_confirmed="third body; TESS eclipse times follow Gaia's orbit",
                   outer_candidate="third body: stable, not an alias, timing test not decisive",
                   outer_suspect="near a scanning alias, beyond the baseline, low significance, or timing amplitude no orbit allows",
                   outer_unstable="too close to the inner pair to be a stable third body: not this EB's companion",
                   outer_contradicted="TESS timings rule out the predicted light-time effect",
                   other_star="the triage says Gaia does not see the eclipsing star",
                   unrelated="period neither a TESS multiple nor long enough for a third body")
    for c in CLASSES:
        m = cls == c
        L.append(f"| {c} | {m.sum()} | {len(set(eb[m]))} | {meaning[c]} |")
    reason = np.asarray(t["triple_reason"]).astype(str)
    nlim = np.char.find(reason, "more than any third body") >= 0
    if nlim.any():
        L.append(f"\n{nlim.sum()} solutions ({_per_eb(t, nlim)} EBs) are suspect because the timing amplitude is larger "
                 "than any third body allows at that period (a degenerate fit over a short span, apsidal motion or a bad ephemeris).")
    o = np.isin(cls, ("outer_confirmed", "outer_candidate"))
    if o.any():
        ratio = np.asarray(t["gaia_period"], float)[o] / np.asarray(t["tess_period"], float)[o]
        L += ["", "## Outer vs inner orbits (confirmed + candidates, per solution)", "",
              f"- P_out / P_in: median {np.nanmedian(ratio):.0f}, 16–84% {np.nanpercentile(ratio, 16):.0f}–{np.nanpercentile(ratio, 84):.0f}",
              f"- P_out: median {np.nanmedian(np.asarray(t['gaia_period'], float)[o]):.0f} d; "
              f"e_out median {np.nanmedian(np.asarray(t['eccentricity'], float)[o]):.2f}",
              f"- third-body mass (astrometric, dark-companion; wrong where the third star gives most of the light): median {np.nanmedian(np.asarray(t['m3'], float)[o]):.2f} M☉ "
              f"(EB masses: {', '.join(f'{k} {v}' for k, v in zip(*np.unique(np.asarray(t['m_eb_source'])[o], return_counts=True)))})"]
        dyn = np.asarray(t["dyn_etv_s"], float); amp = np.abs(np.asarray(t["ltte_amp_s"], float))
        k = (cls == "outer_confirmed") & (dyn > 0.3 * amp)
        if k.any():
            L.append(f"- Confirmed but with dynamical timing variations ≳ 30% of the light time (P_out/P_in small): "
                     f"{', '.join(sorted(set(eb[k])))}; their amplitudes are not pure light time.")

    # whose RVs
    rs = np.asarray(t["rv_star"]).astype(str)
    k = np.isin(rs, ("eb", "tertiary")) & np.isin(cls, ("outer_confirmed", "outer_candidate", "outer_contradicted"))
    if k.any():
        L += ["", "## Whose velocities does Gaia measure on the outer orbit?", "",
              "A spectroscopic outer orbit fixes the sign of the light-time curve. In phase: Gaia's RVs are the EB's and "
              "fitted/predicted should be ~1. In antiphase: they are the third star's, and |fitted/predicted| = M3/M12 "
              "(the outer orbit becomes double-lined: both masses, and with Gaia's inclination true masses). β_G: the "
              "third star's share of the G light, from the photocentre orbit.", ""]
        tri = rs == "tertiary"
        L.append(f"- RVs of the EB: {_per_eb(t, k & (rs == 'eb'))} EBs; of the third star: {_per_eb(t, k & tri)} EBs")
        tc = np.asarray(t["triage_class"]).astype(str)
        L.append(f"- Gaia eclipse shallower than TESS (third light) among them: EB {_per_eb(t, k & (rs == 'eb') & (tc == 'shallower_in_gaia'))}, "
                 f"third star {_per_eb(t, k & tri & (tc == 'shallower_in_gaia'))}")
        L += ["", "| eb_id | Gaia solution | class | P_in (d) | P_out (d) | i_out | fit / predicted (s) | RVs of | q_out = M3/M12 | M12 (M☉) | M3 (M☉) | β_G | triage |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in t[k]:
            sfx = "" if np.isfinite(_f(r["m12_dyn"])) else " sin³i"
            m12 = _f(r["m12_dyn"]) if np.isfinite(_f(r["m12_dyn"])) else _f(r["m12_sin3i"])
            m3 = _f(r["m3_dyn"]) if np.isfinite(_f(r["m3_dyn"])) else _f(r["m3_sin3i"])
            L.append(f"| {r['eb_id']} | {r['solution_type']} | {str(r['triple_class']).replace('outer_', '')} | {r['tess_period']:.3f} | "
                     f"{r['gaia_period']:.0f} | {_f(r['inclination']):.0f}° | {r['ltte_amp_s']:+.0f} ± {r['ltte_amp_err_s']:.0f} / "
                     f"{r['ltte_pred_rv_s']:.0f} | {'third star' if r['rv_star'] == 'tertiary' else 'EB'} | "
                     f"{_f(r['q_out']):.2f} | {m12:.2f}{sfx} | {m3:.2f}{sfx} | {_f(r['beta_g']):.2f} | {r['triage_class']} |")

    if frac:
        L += ["", "## How often does a tight binary have a Gaia outer orbit?", "",
              "EBs with a confirmed or candidate outer orbit, out of every EB Gaia observed (triage, off-target ones "
              "removed). Gaia finds outer orbits of roughly 100-2000 d around stars bright and near enough, so these are "
              "lower limits on the tertiary fraction; the trend with P1 is the result.", "",
              "| P1 (d) | EBs | with an outer orbit | % |", "|---|---|---|---|"]
        for lo, hi, n, k, f, fe in frac:
            L.append(f"| {lo:g}–{hi:g} | {n} | {k} | {100 * f:.1f} ± {100 * fe:.1f} |")
        if frac_m:
            L += ["", "By the inner pair's morphology (TEBC morph_coeff; Matijevič et al. 2012 classes): where the "
                  "classes overlap in period, a difference is the morphology, not the period.", "",
                  "| P1 (d) | " + " | ".join(frac_m) + " |", "|---|" + "---|" * len(frac_m)]
            for i, (lo, hi, *_r) in enumerate(frac):
                cells = []
                for k in frac_m:
                    row = [r for r in frac_m[k] if r[0] == lo]
                    cells.append(f"{100 * row[0][4]:.1f} ± {100 * row[0][5]:.1f} ({row[0][2]})" if row and row[0][2] >= 10 else "–")
                L.append(f"| {lo:g}–{hi:g} | " + " | ".join(cells) + " |")
    L += ["", "## Alignment of outer orbits with the eclipsing pairs (one astrometric orbit per EB)", "",
          f"- Ellipsoidal inner pairs (morph_coeff > 0.8) left out: they need not be edge-on "
          f"({al.get('n_excluded_ellipsoidal', 0)} EBs).",
          f"- {al['n']} EBs (from {al.get('n_solutions', al['n'])} solutions); median |cos i_out| {al['median_abs_cos']:.2f} "
          f"(isotropic 0.50); within ~12° of edge-on: {al['frac_edge_on']:.0%} (isotropic 20%)",
          f"- KS against isotropic: D = {al['ks_uniform_d']:.2f}, p = {al['ks_uniform_p']:.2g}"]
    if "ks_noise_p" in al:
        L.append(f"- KS against isotropic orbits through Gaia's fit noise at each orbit's significance (noise favours "
                 f"edge-on; this null has median {al['noise_null_median_abs_cos']:.2f}, {al['noise_null_frac_edge_on']:.0%} "
                 f"edge-on): D = {al['ks_noise_d']:.2f}, p = {al['ks_noise_p']:.2g}")
    if has_control:
        L.append(f"- KS against the control sample ({al.get('n_control', 0)} orbits, median |cos i| "
                 f"{al.get('control_median_abs_cos', np.nan):.2f}): D = {al.get('ks_control_d', np.nan):.2f}, "
                 f"p = {al.get('ks_control_p', np.nan):.2g}. This is the comparison that counts: it includes Gaia's own "
                 "inclination selection.")
    else:
        L.append("- No control sample: Gaia's own detection preference is not measured. Run with --control before "
                 "quoting this.")
    L.append(f"- Mixture fit (aligned + isotropic): {_mix(al.get('mixture_isotropic'))}; "
             f"with the noisy-isotropic null: {_mix(al.get('mixture_noise_null'))}"
             + (f"; with the control as null: {_mix(al.get('mixture_control'))}" if "mixture_control" in al else ""))
    for lab, v in al_split.items():
        L.append(f"- {lab}: {v['n']} EBs, median |cos i_out| {v['median_abs_cos']:.2f}, edge-on {v['frac_edge_on']:.0%}, "
                 f"p(isotropic) = {v['ks_uniform_p']:.2g}" + (f", p(control) = {v['ks_control_p']:.2g}" if "ks_control_p" in v else "")
                 + f"; {_mix(v.get('mixture'))}")
    if al_conf:
        L.append(f"- Confirmed only ({al_conf['n']} EBs): median |cos i_out| {al_conf['median_abs_cos']:.2f}, "
                 f"p(isotropic) = {al_conf['ks_uniform_p']:.2g}. Biased towards edge-on: sin i_out sets the light-time "
                 "amplitude, so edge-on orbits are easier to confirm.")
    L.append("- Per system only a lower limit exists: |90° − i_out| (column min_mutual_inc), since the inner "
             "orbit's orientation on the sky is unknown.")
    m = cls == "outer_confirmed"
    L += ["", f"## Confirmed third bodies: {m.sum()} solutions on {_per_eb(t, m)} EBs", ""]
    if m.any():
        L += ["| eb_id | Gaia solution | P_in (d) | P_out (d) | e_out | i_out | min mutual inc | light time: fit / predicted (s) | M3 (M☉) | stability |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for r in t[m]:
            ge = "" if str(r["ltte_pred_kind"]) == "spectroscopic" else "≥ "
            L.append(f"| {r['eb_id']} | {r['solution_type']} | {r['tess_period']:.3f} | {r['gaia_period']:.0f} | "
                     f"{r['eccentricity']:.2f} | {_f(r['inclination']):.0f}° | {_f(r['min_mutual_inc']):.0f}° | "
                     f"{r['ltte_amp_s']:+.0f} ± {r['ltte_amp_err_s']:.0f} / {ge}{r['ltte_pred_s']:.0f} | {_f(r['m3']):.2f} | {r['stability_margin']:.1f} |")
    m = cls == "outer_contradicted"
    if m.any():
        L += ["", f"## Contradicted by TESS timings: {m.sum()} solutions on {_per_eb(t, m)} EBs", "",
              "| eb_id | Gaia solution | P_out (d) | predicted (s) | fitted (s) | coverage |", "|---|---|---|---|---|---|"]
        for r in t[m]:
            ge = "" if str(r["ltte_pred_kind"]) == "spectroscopic" else "≥ "
            L.append(f"| {r['eb_id']} | {r['solution_type']} | {r['gaia_period']:.0f} | {ge}{r['ltte_pred_s']:.0f} | "
                     f"{r['ltte_amp_s']:+.0f} ± {r['ltte_amp_err_s']:.0f} | {r['ltte_coverage']:.1f} |")
    L += ["", f"O−C pages: {n_pages} (pages/). Every row and reason: triples.csv.", ""]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
