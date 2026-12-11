"""Stellar masses from Gaia epoch RVs: how well can Gaia alone weigh the stars of double-lined EBs?

    python scripts/15_masses.py                       # TEBC: atlas/tebc/rv/rv_fits.csv -> atlas/tebc/masses/
    python scripts/15_masses.py --name tess_mms

Uses step 12's double-lined fits that are not flagged (column good). The RVs are Gaia's; TESS only fixes
the period and the time of primary eclipse, which add nothing measurable to the mass errors. Each star
gets M sin^3 i from K1, K2, e and P; the eclipses make sin^3 i close to 1 (i > 80 deg gives sin^3 i >
0.955), and where Gaia's own eclipsing solution gives i the true mass is reported too.

Precision is sigma(M sin^3 i) / M sin^3 i from the fit (errors already rescaled to chi2_nu >= 1 by
step 12). FGK stars: --teff-min <= Teff < --teff-max (default 3900-7300 K, Teff from the triage);
EBs whose Gaia RVS template is cooler than 4000 K are left out of the FGK sample (the Ca triplet is
weak in M dwarfs and the RVs are unreliable).

Writes atlas/<name>/masses/: masses.csv (one row per EB), masses_report.md and figures/ (png + pdf:
m1_m2, mass_precision, mass_precision_cdf, mass_vs_teff, ours_vs_gaia).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults


def _col(t, c, fill=np.nan):
    if c not in t.colnames:
        return np.full(len(t), fill)
    v = t[c]
    if hasattr(v, "filled"):
        v = v.filled(fill)
    try:
        return np.asarray(v, float)
    except (TypeError, ValueError):
        return np.array([fill if str(x) in ("", "--", "nan") else float(x) for x in v])


def _bool(t, c):
    return np.asarray(t[c]).astype(str) == "True" if c in t.colnames else np.zeros(len(t), bool)


def spectral_class(teff):
    teff = np.asarray(teff, float)
    out = np.full(len(teff), "", dtype="<U2")
    out[(teff >= 6000) & (teff < 7300)] = "F"
    out[(teff >= 5200) & (teff < 6000)] = "G"
    out[(teff >= 3900) & (teff < 5200)] = "K"
    return out


def build(rv, teff_by_eb, teff_min, teff_max, morph=None):
    d = _bool(rv, "double") & _bool(rv, "good")
    t = rv[d]
    ids = np.asarray(t["eb_id"]).astype(str)
    out = Table()
    out["eb_id"] = ids
    for c in ("period_used", "e", "k1", "k1_err", "k2", "k2_err", "m1_sin3i", "m1_sin3i_err", "m2_sin3i",
              "m2_sin3i_err", "inclination", "m1", "m1_err", "m2", "m2_err", "gaia_m1_sin3i", "gaia_m2_sin3i",
              "n_used", "gaia_template_teff1", "gaia_template_teff2"):
        out[c] = _col(t, c)
    out["teff"] = [teff_by_eb.get(e, np.nan) for e in ids]
    out["prec_m1"] = out["m1_sin3i_err"] / out["m1_sin3i"]
    out["prec_m2"] = out["m2_sin3i_err"] / out["m2_sin3i"]
    out["spectral_class"] = spectral_class(out["teff"])
    cool_template = np.asarray(out["gaia_template_teff1"], float) < 4000
    from ebatlas.morphology import allowed, attach
    attach(out, morph or {})
    out["fgk"] = (np.asarray(out["teff"]) >= teff_min) & (np.asarray(out["teff"]) < teff_max) & ~cool_template \
        & np.isfinite(np.asarray(out["prec_m1"])) & (np.asarray(out["m1_sin3i"]) > 0) & allowed(out["morph_class"], "masses")
    return out


def figures(t, out):
    from ebatlas.figstyle import ACCENT, INK, LIGHT, MUTED, new_figure, save
    out = Path(out)
    fgk = np.asarray(t["fgk"], bool)
    m1, m2 = np.asarray(t["m1_sin3i"], float), np.asarray(t["m2_sin3i"], float)
    s1, s2 = np.asarray(t["m1_sin3i_err"], float), np.asarray(t["m2_sin3i_err"], float)
    p1, p2 = 100 * np.asarray(t["prec_m1"], float), 100 * np.asarray(t["prec_m2"], float)
    written = []

    fig, ax = new_figure(3.2, 3.2)
    hi = np.nanpercentile(np.r_[m1, m2], 99.5) * 1.1 if np.isfinite(m1).any() else 3
    ax.plot([0, hi], [0, hi], color=LIGHT, lw=0.8, zorder=0)
    ax.errorbar(m1[~fgk], m2[~fgk], s2[~fgk], s1[~fgk], fmt="o", ms=2.5, color=MUTED, elinewidth=0.5, capsize=0,
                label="Other")
    ax.errorbar(m1[fgk], m2[fgk], s2[fgk], s1[fgk], fmt="o", ms=2.5, color=INK, elinewidth=0.5, capsize=0,
                label=f"FGK ({fgk.sum()})")
    ax.set_xlim(0, hi); ax.set_ylim(0, hi); ax.set_aspect("equal")
    ax.set_xlabel(r"$M_1 \sin^3 i$ ($M_\odot$)"); ax.set_ylabel(r"$M_2 \sin^3 i$ ($M_\odot$)")
    ax.legend(loc="upper left")
    written.append(save(fig, out / "m1_m2"))

    fig, ax = new_figure()
    ax.scatter(m1[fgk], p1[fgk], s=7, color=INK, lw=0, label="Primary")
    ax.scatter(m2[fgk], p2[fgk], s=7, facecolors="none", edgecolors=ACCENT, linewidths=0.6, label="Secondary")
    for y in (1, 3, 10):
        ax.axhline(y, color=LIGHT, lw=0.6, ls=":", zorder=0)
    ax.set_yscale("log")
    ax.set_xlabel(r"$M \sin^3 i$ ($M_\odot$)"); ax.set_ylabel(r"$\sigma_M / M$ (%)")
    ax.legend(loc="upper right")
    written.append(save(fig, out / "mass_precision"))

    fig, ax = new_figure()
    for p, c, lab in ((p1[fgk], INK, "Primary"), (p2[fgk], ACCENT, "Secondary")):
        x = np.sort(p[np.isfinite(p)])
        if len(x):
            ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", color=c, lw=1.3, label=lab)
    ax.set_xscale("log"); ax.set_ylim(0, 1)
    ax.set_xlabel(r"$\sigma_M / M$ (%)"); ax.set_ylabel("Cumulative fraction")
    ax.legend(loc="lower right")
    written.append(save(fig, out / "mass_precision_cdf"))

    te = np.asarray(t["teff"], float)
    k = np.isfinite(te)
    if k.any():
        fig, ax = new_figure()
        ax.errorbar(te[k & ~fgk], m1[k & ~fgk], s1[k & ~fgk], fmt="o", ms=2.5, color=MUTED, elinewidth=0.5, capsize=0)
        ax.errorbar(te[k & fgk], m1[k & fgk], s1[k & fgk], fmt="o", ms=2.5, color=INK, elinewidth=0.5, capsize=0)
        ax.invert_xaxis()
        ax.set_xlabel(r"$T_{\rm eff}$ (K)"); ax.set_ylabel(r"$M_1 \sin^3 i$ ($M_\odot$)")
        written.append(save(fig, out / "mass_vs_teff"))

    g = np.asarray(t["gaia_m1_sin3i"], float)
    k = np.isfinite(g) & np.isfinite(m1)
    if k.any():
        fig, ax = new_figure(3.2, 3.2)
        hi = np.nanpercentile(np.r_[g[k], m1[k]], 99.5) * 1.1
        ax.plot([0, hi], [0, hi], color=LIGHT, lw=0.8, zorder=0)
        ax.scatter(g[k], m1[k], s=5, color=INK, lw=0)
        ax.set_xlim(0, hi); ax.set_ylim(0, hi); ax.set_aspect("equal")
        ax.set_xlabel(r"$M_1 \sin^3 i$, Gaia catalogue ($M_\odot$)"); ax.set_ylabel(r"$M_1 \sin^3 i$, this work ($M_\odot$)")
        written.append(save(fig, out / "ours_vs_gaia"))
    return written


def _pct(x):
    x = x[np.isfinite(x)]
    if not len(x):
        return "–"
    return f"{100 * np.median(x):.1f}% (16–84%: {100 * np.percentile(x, 16):.1f}–{100 * np.percentile(x, 84):.1f}%)"


def report(t, n_fits, n_double, teff_min, teff_max):
    fgk = np.asarray(t["fgk"], bool)
    p1, p2 = np.asarray(t["prec_m1"], float), np.asarray(t["prec_m2"], float)
    L = [f"# Stellar masses from Gaia epoch RVs: {len(t)} double-lined EBs with trusted fits", "",
         f"- Step 12: {n_fits} fits, {n_double} double-lined; {len(t)} double-lined and not flagged.",
         f"- FGK ({teff_min:g} ≤ Teff < {teff_max:g} K, RVS template not cooler than 4000 K, not overcontact or "
         f"ellipsoidal): {fgk.sum()} EBs, {2 * fgk.sum()} stars.",
         "- Morphology of the trusted double-lined fits: " + ", ".join(
             f"{k} {np.sum(np.asarray(t['morph_class']).astype(str) == k)}"
             for k in ("detached", "semidetached", "overcontact", "ellipsoidal", "unknown")) +
         ". Overcontact K values are biased by blended, rotationally broadened lines; ellipsoidal systems need not "
         "eclipse, so M sin³i need not be close to M.",
         "- RVs from Gaia only; TESS fixes P and the primary-eclipse time. Eclipses make sin³i ≥ 0.955 for "
         "i > 80°, so M sin³i is within a few per cent of the mass.", "",
         "## Precision, FGK", "",
         f"- Primary: σM/M median {_pct(p1[fgk])}", f"- Secondary: σM/M median {_pct(p2[fgk])}", "",
         "| σM/M better than | primaries | secondaries |", "|---|---|---|"]
    for lim in (0.01, 0.02, 0.03, 0.05, 0.10):
        L.append(f"| {100 * lim:g}% | {np.sum(p1[fgk] < lim)} ({np.mean(p1[fgk] < lim):.0%}) | "
                 f"{np.sum(p2[fgk] < lim)} ({np.mean(p2[fgk] < lim):.0%}) |" if fgk.any() else f"| {100 * lim:g}% | – | – |")
    sc = np.asarray(t["spectral_class"]).astype(str)
    L += ["", "| class | EBs | median σM1/M1 | median σM2/M2 | median M1 sin³i (M☉) |", "|---|---|---|---|---|"]
    for c in ("F", "G", "K"):
        k = fgk & (sc == c)
        if k.any():
            L.append(f"| {c} | {k.sum()} | {100 * np.nanmedian(p1[k]):.1f}% | {100 * np.nanmedian(p2[k]):.1f}% | "
                     f"{np.nanmedian(np.asarray(t['m1_sin3i'], float)[k]):.2f} |")
    n = np.asarray(t["n_used"], float)
    if np.isfinite(n[fgk]).any():
        lo = fgk & (n < np.nanmedian(n[fgk])); hi = fgk & (n >= np.nanmedian(n[fgk]))
        L.append(f"\n- RV epochs per EB (FGK): median {np.nanmedian(n[fgk]):.0f}; σM1/M1 median "
                 f"{100 * np.nanmedian(p1[lo]):.1f}% below that, {100 * np.nanmedian(p1[hi]):.1f}% at or above.")
    m1 = np.asarray(t["m1"], float)
    L.append(f"- True masses (Gaia eclipsing-solution inclination): {np.isfinite(m1).sum()} EBs "
             f"({np.isfinite(m1[fgk]).sum()} FGK).")
    g = np.asarray(t["gaia_m1_sin3i"], float); o = np.asarray(t["m1_sin3i"], float)
    k = np.isfinite(g) & np.isfinite(o) & (g > 0)
    if k.any():
        r = o[k] / g[k]
        L.append(f"- Against Gaia's own orbit solutions: M1 sin³i ours / Gaia median {np.median(r):.3f}, "
                 f"scatter (half 16–84% range) {0.5 * (np.percentile(r, 84) - np.percentile(r, 16)):.3f}, {k.sum()} EBs.")
    L.append("")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("atlas", nargs="?", help="default atlas/<name>")
    ap.add_argument("--teff-min", type=float, default=3900.0)
    ap.add_argument("--teff-max", type=float, default=7300.0)
    ap.add_argument("--catalog", help="for the morphology classes (default from --name)")
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, atlas="atlas_dir", catalog="catalog")
    atlas = Path(a.atlas)
    f = atlas / "rv" / "rv_fits.csv"
    if not f.exists():
        raise SystemExit(f"{f} not found: run scripts/12_rv_fit.py first")
    rv = Table.read(f, format="ascii.csv")
    teff = {}
    tri = atlas / "triage" / "triage.csv"
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        if "teff" in tt.colnames:
            teff = {str(e): float(v) for e, v in zip(tt["eb_id"], _col(tt, "teff"))}
    morph = {}
    try:
        from ebatlas.catalogs import load_catalog
        from ebatlas.morphology import lookup
        morph = lookup(load_catalog(a.catalog, a.name))
    except Exception as ex:
        print(f"  no catalog for morphology ({ex}); every EB counted as unknown")
    t = build(rv, teff, a.teff_min, a.teff_max, morph)
    out = atlas / "masses"
    out.mkdir(parents=True, exist_ok=True)
    t.write(out / "masses.csv", format="ascii.csv", overwrite=True)
    figures(t, out / "figures")
    rep = report(t, len(rv), int(_bool(rv, "double").sum()), a.teff_min, a.teff_max)
    (out / "masses_report.md").write_text(rep)
    print(rep); print(f"-> {out}/")


if __name__ == "__main__":
    main()
