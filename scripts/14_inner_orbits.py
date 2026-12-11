"""The eclipsing pairs' own orbits: eccentricities, tidal circularization and spectroscopic masses.

    python scripts/14_inner_orbits.py                  # TEBC: atlas/tebc/orbits/orbits.csv -> atlas/tebc/inner_orbits/
    python scripts/14_inner_orbits.py --name tess_mms

Uses every Gaia solution whose period matches TESS on an EB Gaia sees (step 11; not 'off target'),
one per EB, preferring the most informative kind: EclipsingSpectroSB2 > SB2 > EclipsingSpectroSB1 >
SB1 > RVS > EclipsingBinary. Adds the TESS light curve for every EB: the secondary-eclipse phase gives
e cos w (a lower limit on e) for thousands of EBs, Gaia gives e itself for the subset.

  1. Gaia vs TESS e cos w, per solution kind (an external check on both).
     Double-lined solutions label the stars by Gaia's choice, which for near-twins is often the
     opposite of TESS's primary: then e cos w flips sign, so those are compared allowing the swap
     (column ecosw_swapped).
  2. e against P: the tidal circularization period, where half the EBs are still eccentric, from
     Gaia e > 0.03 (eclipsing and double-lined solutions only: single-lined Gaia eccentricities are
     dominated by noise, 60-80% 'eccentric' even below 1 d) and from TESS |e cos w| (default > 0.03;
     the 0.01 curve flattens at ~30% below 3 d, the secondary-phase noise floor); split by Teff at
     6250 K with bootstrap ranges.
  3. Double-lined: mass ratios (and the twin excess at q > 0.95), M1 vs M2 (M sin^3 i, or true
     masses where Gaia's eclipsing solution gives i), M1 against Teff; and our step-12 fits against
     Gaia's where both exist.

Writes atlas/<name>/inner_orbits/: inner_orbits.csv (one row per EB), inner_orbits_report.md and figures/
(one panel per file, png + pdf: e_vs_p, eccentric_fraction, ecosw_gaia_vs_tess, mass_ratio).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.catalogs import apply_refit, load_catalog
from ebatlas.orbits import ecosw_from_secondary
from ebatlas.paths import add_name_argument, fill_defaults

TRUST_E = ("EclipsingSpectroSB2", "SB2", "AstroSpectroSB2", "SB2ScanAngleK1", "EclipsingSpectroSB1", "EclipsingBinary")
SB2_TYPES = ("EclipsingSpectroSB2", "SB2", "AstroSpectroSB2", "SB2ScanAngleK1")
PREFER = ("EclipsingSpectroSB2", "SB2", "AstroSpectroSB2", "SB2ScanAngleK1", "EclipsingSpectroSB1", "SB1",
          "AstroSpectroSB1", "SB1ScanAngleK1", "RVS", "EclipsingBinary")
BLUE, ORANGE, GREY = "#257de0", "#f47230", "0.65"


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return np.nan
    return v if np.isfinite(v) else np.nan


def circularization_period(P, eccentric, bins=np.logspace(-0.5, 2, 16), min_n=8):
    """(P where the eccentric fraction first reaches 0.5, bin centres, fractions, counts)."""
    P, ecc = np.asarray(P, float), np.asarray(eccentric, bool)
    cen, frac, cnt = [], [], []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (P >= lo) & (P < hi)
        if m.sum() >= min_n:
            cen.append(np.sqrt(lo * hi)); frac.append(ecc[m].mean()); cnt.append(int(m.sum()))
    cen, frac = np.array(cen), np.array(frac)
    pc = np.nan
    for i in range(1, len(frac)):
        if frac[i - 1] < 0.5 <= frac[i]:
            x0, x1 = np.log10(cen[i - 1]), np.log10(cen[i])
            pc = 10 ** (x0 + (0.5 - frac[i - 1]) / (frac[i] - frac[i - 1]) * (x1 - x0))
            break
    return pc, cen, frac, np.array(cnt)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--catalog", default=None)
    ap.add_argument("--refit", default=None)
    ap.add_argument("--e-min", type=float, default=0.03, help="Gaia e above this counts as eccentric")
    ap.add_argument("--ecosw-min", type=float, default=0.03,
                    help="TESS |e cos w| above this counts as eccentric (0.01 is inside the phase-noise floor)")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, atlas="atlas_dir", catalog="catalog", refit="refit_graded")
    out = Path(a.atlas) / "inner_orbits"; out.mkdir(parents=True, exist_ok=True)

    orb = Table.read(Path(a.atlas) / "orbits" / "orbits.csv", format="ascii.csv")
    cat = load_catalog(a.catalog, a.name)
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    teff = {}
    tri = Path(a.atlas) / "triage" / "triage.csv"
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        if "teff" in tt.colnames:
            teff = {str(r["eb_id"]): _f(r["teff"]) for r in tt}

    # TESS: e cos w for every EB with a measured secondary eclipse
    tess = {str(r["eb_id"]): (_f(r["period"]), _f(r["secondary_phase"])) for r in cat}
    # Gaia: one inner solution per EB
    st = np.asarray(orb["solution_type"]).astype(str)
    st = np.where(np.asarray(orb["table"]).astype(str) == "rvs_two_body_orbit", "RVS", st)
    use = (np.asarray(orb["period_relation"]).astype(str) == "match") & \
          (np.asarray(orb["host"]).astype(str) != "wrong_star") & np.isin(st, PREFER)
    best = {}
    for i in np.where(use)[0]:
        eb = str(orb["eb_id"][i])
        if eb not in best or PREFER.index(st[i]) < PREFER.index(st[best[eb]]):
            best[eb] = i
    rows = []
    for eb, (P, ph2) in tess.items():
        r = dict(eb_id=eb, period=P, tess_ecosw=float(ecosw_from_secondary(ph2)) if np.isfinite(ph2) else np.nan,
                 teff=teff.get(eb, np.nan), gaia_type="", gaia_e=np.nan, gaia_ecosw=np.nan, gaia_alias=np.nan,
                 m1_sin3i=np.nan, m2_sin3i=np.nan, m1=np.nan, m2=np.nan, q=np.nan, k1=np.nan, k2=np.nan, triage_class="")
        if eb in best:
            o = orb[best[eb]]
            r.update(gaia_type=st[best[eb]], gaia_e=_f(o["eccentricity"]), gaia_ecosw=_f(o["ecosw_gaia"]),
                     gaia_alias=_f(o["period_alias"]), m1_sin3i=_f(o["m1_sin3i"]), m2_sin3i=_f(o["m2_sin3i"]),
                     m1=_f(o["m1"]), m2=_f(o["m2"]), k1=abs(_f(o["k1"])), k2=abs(_f(o["k2"])), triage_class=str(o["triage_class"]))
            if np.isfinite(r["m1_sin3i"]) and r["m1_sin3i"] > 0:
                r["q"] = r["m2_sin3i"] / r["m1_sin3i"]
        r["ecosw_swapped"] = swapped_labels(r["gaia_type"], r["gaia_ecosw"], r["tess_ecosw"])
        rows.append(r)
    t = Table(rows=rows)
    from ebatlas.morphology import attach, lookup
    attach(t, lookup(cat))
    t.write(out / "inner_orbits.csv", format="ascii.csv", overwrite=True)
    rv = Path(a.atlas) / "rv" / "rv_fits.csv"
    rvf = Table.read(rv, format="ascii.csv") if rv.exists() else None
    figures(t, a, out / "figures")
    rep = report(t, a, rvf)
    (out / "inner_orbits_report.md").write_text(rep)
    print(rep); print(f"-> {out}/")


def swapped_labels(gaia_type, g, s, min_abs=0.02):
    """True when a double-lined solution's e cos w matches TESS only with the stars' labels
    swapped: both clearly non-zero, opposite signs, |g + s| < |g - s|."""
    return bool(str(gaia_type) in SB2_TYPES and np.isfinite(g) and np.isfinite(s) and abs(g) > min_abs
                and abs(s) > min_abs and abs(g + s) < abs(g - s))


def _morph_ok(t, analysis):
    """Rows whose morphology class may enter `analysis` (all rows if there is no morph_class)."""
    from ebatlas.morphology import allowed
    if "morph_class" not in t.colnames:
        return np.ones(len(t), bool)
    return allowed(t["morph_class"], analysis)


def _gaia_ok(t, trusted_only=True):
    """Gaia e usable for circularization: the true period (alias 1) and, by default, only solution
    kinds whose eccentricity is not noise-dominated (TRUST_E)."""
    ok = np.isfinite(np.asarray(t["gaia_e"], float)) & (np.asarray(t["gaia_alias"], float) == 1)
    if trusted_only:
        ok &= np.isin(np.asarray(t["gaia_type"]).astype(str), TRUST_E)
    return ok


def _delta_ecosw(t):
    """Gaia minus TESS e cos w, with the star labels swapped where that fits better (SB2 kinds)."""
    g, s = np.asarray(t["gaia_ecosw"], float), np.asarray(t["tess_ecosw"], float)
    sw = np.asarray(t["ecosw_swapped"]).astype(str) == "True"
    return np.where(sw, g + s, g - s), sw


def bootstrap_pc(P, ecc, n=200, seed=0):
    """16th and 84th percentiles of circularization_period over bootstrap resamples."""
    rng = np.random.default_rng(seed)
    P, ecc = np.asarray(P, float), np.asarray(ecc, bool)
    v = []
    for _ in range(n):
        k = rng.integers(0, len(P), len(P))
        v.append(circularization_period(P[k], ecc[k])[0])
    v = np.asarray(v)
    return tuple(np.nanpercentile(v, [16, 84])) if np.isfinite(v).sum() > n // 2 else (np.nan, np.nan)


def figures(t, a, out):
    """One file per panel in <out>/ (png + pdf), plain style (ebatlas.figstyle)."""
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    out = Path(out)
    P = np.asarray(t["period"], float)
    ec_t = np.abs(np.asarray(t["tess_ecosw"], float))
    e_g = np.asarray(t["gaia_e"], float)
    circ = _morph_ok(t, "circularization")
    g = _gaia_ok(t) & circ
    m = np.isfinite(ec_t) & np.isfinite(P) & circ
    written = []

    # e against P
    fig, ax = new_figure()
    ax.scatter(P[m], ec_t[m], s=2, color=LIGHT, lw=0, rasterized=True, label=r"TESS $|e\cos\omega|$")
    ax.scatter(P[g], e_g[g], s=5, color=ACCENT, lw=0, label=r"Gaia $e$")
    ax.set_xscale("log"); ax.set_yscale("symlog", linthresh=0.01, linscale=0.5); ax.set_ylim(0, 1)
    ax.set_xlabel(r"$P$ (d)"); ax.set_ylabel(r"$e$")
    ax.legend(loc="upper left", markerscale=2)
    written.append(save(fig, out / "e_vs_p"))

    # fraction eccentric against P
    fig, ax = new_figure()
    for lab, PP, ecc, c, ls in ((r"Gaia, $e > %g$" % a.e_min, P[g], e_g[g] > a.e_min, ACCENT, "-"),
                                (r"TESS, $|e\cos\omega| > %g$" % a.ecosw_min, P[m], ec_t[m] > a.ecosw_min, INK, "-")):
        pc, cen, fr, n = circularization_period(PP, ecc)
        if len(cen):
            ax.errorbar(cen, fr, np.sqrt(fr * (1 - fr) / n), fmt="o" + ls, ms=3.5, color=c, lw=1, elinewidth=0.7,
                        capsize=0, label=lab)
    ax.axhline(0.5, color=LIGHT, lw=0.8, ls=":", zorder=0)
    ax.set_xscale("log"); ax.set_ylim(0, 1)
    ax.set_xlabel(r"$P$ (d)"); ax.set_ylabel("Fraction eccentric")
    ax.legend(loc="upper left")
    written.append(save(fig, out / "eccentric_fraction"))

    # e cos w: Gaia against TESS
    a1, b1 = np.asarray(t["tess_ecosw"], float), np.asarray(t["gaia_ecosw"], float)
    mm = np.isfinite(a1) & np.isfinite(b1) & (np.asarray(t["gaia_alias"], float) == 1) & _morph_ok(t, "ecosw")
    sw = np.asarray(t["ecosw_swapped"]).astype(str) == "True"
    sb1 = np.asarray(t["gaia_type"]).astype(str) == "SB1"
    fig, ax = new_figure(3.2, 3.2)
    ax.plot([-0.6, 0.6], [-0.6, 0.6], color=LIGHT, lw=0.8, zorder=0)
    ax.scatter(a1[mm & sb1], b1[mm & sb1], s=4, color=LIGHT, lw=0, label="SB1")
    ax.scatter(a1[mm & ~sb1 & ~sw], b1[mm & ~sb1 & ~sw], s=6, color=INK, lw=0, label="Other solutions")
    ax.scatter(a1[mm & sw], b1[mm & sw], s=8, facecolors="none", edgecolors=ACCENT2, linewidths=0.7,
               label="SB2, components swapped")
    ax.set_xlim(-0.6, 0.6); ax.set_ylim(-0.6, 0.6); ax.set_aspect("equal")
    ax.set_xlabel(r"$e\cos\omega$ (TESS)"); ax.set_ylabel(r"$e\cos\omega$ (Gaia)")
    ax.legend(loc="upper left")
    written.append(save(fig, out / "ecosw_gaia_vs_tess"))

    # mass ratios
    q = np.asarray(t["q"], float)
    q = np.where(q > 1, 1 / q, q)
    q = q[np.isfinite(q)]
    if len(q):
        fig, ax = new_figure()
        ax.hist(q, bins=np.linspace(0, 1, 21), histtype="step", color=INK, lw=1.2)
        ax.set_xlim(0, 1)
        ax.set_xlabel(r"$q = M_2/M_1$"); ax.set_ylabel("Number of EBs")
        written.append(save(fig, out / "mass_ratio"))
    return written


def report(t, a, rvf):
    P = np.asarray(t["period"], float)
    circ = _morph_ok(t, "circularization")
    g = _gaia_ok(t) & circ
    ec_t = np.abs(np.asarray(t["tess_ecosw"], float)); m = np.isfinite(ec_t) & np.isfinite(P) & circ
    e_g = np.asarray(t["gaia_e"], float)
    L = [f"# Inner orbits of {len(t)} EBs: {np.sum(np.asarray(t['gaia_type']).astype(str) != '')} with a Gaia orbit on the "
         f"TESS period (alias 1: {_gaia_ok(t, False).sum()}; eccentricity trusted: {g.sum()}), {m.sum()} with a TESS "
         "secondary-eclipse phase", "",
         "## Gaia vs TESS e cos ω", "", "| Gaia solution | EBs | median |Δ e cos ω| | 90% |", "|---|---|---|---|"]
    st = np.asarray(t["gaia_type"]).astype(str)
    d, sw = _delta_ecosw(t)
    L[-2] = "| Gaia solution | EBs | median |Δ e cos ω| | 90% | star labels swapped (double-lined) |"
    L[-1] = "|---|---|---|---|---|"
    eok = _morph_ok(t, "ecosw")
    for s in PREFER:
        k = (st == s) & np.isfinite(d) & (np.asarray(t["gaia_alias"], float) == 1) & eok
        if k.sum():
            L.append(f"| {s} | {k.sum()} | {np.median(np.abs(d[k])):.3f} | {np.percentile(np.abs(d[k]), 90):.3f} | "
                     f"{(sw & k).sum() if s in SB2_TYPES else '–'} |")
    L += ["", "Gaia SB1 eccentricities are left out of the circularization below: on EBs that TESS shows to be circular "
          f"(|e cos ω| < 0.005), {np.sum((st == 'SB1') & (np.abs(np.asarray(t['tess_ecosw'], float)) < 0.005) & (np.abs(np.asarray(t['gaia_ecosw'], float)) > 0.05))} "
          "SB1 solutions have |e cos ω| > 0.05.", "", "## Circularization", ""]
    if "morph_class" in t.colnames:
        mc = np.asarray(t["morph_class"]).astype(str)
        L.insert(2, "Morphology (TEBC morph_coeff; Matijevič et al. 2012 classes, eclipse widths where there is none): "
                 + ", ".join(f"{k} {np.sum(mc == k)}" for k in ("detached", "semidetached", "overcontact", "ellipsoidal", "unknown"))
                 + ". The e cos ω comparison leaves out overcontact and ellipsoidal systems (secondary at 0.5 by geometry); "
                 "circularization uses detached and unclassified systems only (semi-detached ones stay circular through "
                 "mass transfer at any period).\n")
        sd = (mc == "semidetached") & np.isfinite(ec_t) & np.isfinite(P)
        if sd.sum() >= 20:
            L.append(f"- For comparison, semi-detached: {np.mean(ec_t[sd] > a.ecosw_min):.0%} of {sd.sum()} have TESS "
                     f"|e cos ω| > {a.ecosw_min} (median P {np.median(P[sd]):.1f} d)")
    for lab, PP, ecc in ((f"Gaia e > {a.e_min} (eclipsing and double-lined solutions)", P[g], e_g[g] > a.e_min),
                         (f"TESS |e cos ω| > {a.ecosw_min}", P[m], ec_t[m] > a.ecosw_min),
                         ("TESS |e cos ω| > 0.01 (inside the noise floor: ~30% 'eccentric' even below 3 d)", P[m], ec_t[m] > 0.01)):
        pc, cen, fr, n = circularization_period(PP, ecc)
        lo, hi = bootstrap_pc(PP, ecc)
        L.append(f"- {lab}: half of EBs eccentric at P ≈ {pc:.1f} d (bootstrap {lo:.1f}–{hi:.1f})" if np.isfinite(pc)
                 else f"- {lab}: no 50% crossing in range")
        L.append("  - " + ", ".join(f"{c:.2g} d: {f:.0%} of {k}" for c, f, k in zip(cen, fr, n)))
    te = np.asarray(t["teff"], float)
    if np.isfinite(te).sum() > 50:
        for lab, sel in (("Teff < 6250 K (convective envelopes)", te < 6250), ("Teff ≥ 6250 K (radiative)", te >= 6250)):
            k = m & sel
            pc, *_ = circularization_period(P[k], ec_t[k] > a.ecosw_min)
            lo, hi = bootstrap_pc(P[k], ec_t[k] > a.ecosw_min)
            L.append(f"- TESS |e cos ω| > {a.ecosw_min}, {lab}: {k.sum()} EBs, P(50% eccentric) ≈ {pc:.1f} d "
                     f"(bootstrap {lo:.1f}–{hi:.1f})" if np.isfinite(pc) else f"- TESS, {lab}: {k.sum()} EBs, no 50% crossing")
    q = np.asarray(t["q"], float); q = np.where(q > 1, 1 / q, q); q = q[np.isfinite(q)]
    L += ["", "## Double-lined masses", ""]
    if len(q):
        L += [f"- {len(q)} EBs; median q {np.median(q):.2f}; twins (q > 0.95): {np.mean(q > 0.95):.0%}. Not the population's "
              "q distribution: Gaia sees two sets of lines mostly when the stars are similar in brightness, which favours q ≈ 1.",
              f"- M1 sin³i median {np.nanmedian(np.asarray(t['m1_sin3i'], float)):.2f} M☉; true masses (Gaia eclipsing "
              f"solution inclination) for {np.isfinite(np.asarray(t['m1'], float)).sum()} EBs"]
    if rvf is not None and "k1_vs_gaia" in rvf.colnames:
        good = np.asarray(rvf["good"]).astype(str) == "True"
        r1 = np.asarray(rvf["k1_vs_gaia"], float)[good]
        L.append(f"- Our step-12 fits (not flagged): {good.sum()}; K1 ours/Gaia median {np.nanmedian(r1):.3f}")
    L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
