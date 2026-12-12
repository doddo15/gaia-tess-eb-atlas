"""Velocities straight from the RVS epoch spectra, with the TESS ephemeris fixing every transit's phase.

    python scripts/19_rvs_spectra.py --name tess_mms --refit none              # every M&M with spectra
    python scripts/19_rvs_spectra.py --name tess_mms --refit none --eb TIC429326013.01 --pages 1
    python scripts/19_rvs_spectra.py --name tess_mms --refit none --limit 50  # a first look

For M dwarfs Gaia's own pipeline gives few orbits (7 of 1,260 M&Ms with a semi-amplitude, none
double-lined), but it publishes transit spectra for nearly all of them. Each has too little
signal for a velocity of its own (S/N ~ 4 per pixel at G = 13.8), so this step fits all transits
of a source at once (src/ebatlas/rvs_spectra.py): the stars' spectra are solved from the data,
only the semi-amplitudes are searched, and models are compared by leave-one-out cross-validation
(each transit predicted from spectra solved without it), so more freedom wins only if it predicts
unseen transits better. Per EB:
  - single-lined: best K and the detection dchi2 (K = 0 against the best K);
  - for detections (dchi2 > --detect): a phase-offset scan (about 0 if the TESS ephemeris holds at
    Gaia's epochs, 2014-2020), a jackknife error on K, and the double-lined fits (star 2 sharing
    star 1's spectrum at light ratios 0.25-1, and two free spectra) on a K1-K2 grid, plus the
    fit at the semi-amplitudes the catalog masses predict;
  - a verdict: no_signal, single_lined, double_lined, ephemeris_off (best phase offset > 0.05 and
    dchi2 > 9 at offset 0). Double-lined needs three things, each by --sb2-margin (25): better than
    single-lined, better than a second spectrum that does not move (third light: a static
    companion's lines also improve on single-lined), and K2 constrained (the K1-K2 surface not
    flat along K2; the first M&M tried improved on single-lined by 19 with K2 unconstrained).
Double-lined fits give M sin^3 i for both stars (orbits.msini3), compared with the catalog
masses as in step 17. K of single-lined fits is compared with the K the catalog masses predict
for the heavier star: blended twin lines give less.

Transits inside the TESS eclipses are left out; circular orbits; the ephemeris is the catalog's
unless a graded refit is given (for the M&Ms use --refit none: the Dec 11 refit is suspect).
Resumable: finished EBs are kept in rvs_fits.csv and skipped (--redo to start over). Speed: about
2 ms per model evaluation, so ~1 s per EB without a detection and ~30 s with one.

Writes atlas/<name>/rvs_spectra/: rvs_fits.csv, rvs_report.md, figures/ (k_ratio_vs_g,
detection_vs_g, masses_vs_catalog; png + pdf), pages/<eb_id>.png (--pages N: the N strongest).
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas import rvs_spectra as R
from ebatlas.catalogs import apply_refit, load_catalog
from ebatlas.dr4_subset import dr4_ids_by_eb
from ebatlas.mass_check import predicted_k
from ebatlas.orbits import msini3
from ebatlas.paths import add_name_argument, fill_defaults

VERDICTS = ("no_signal", "single_lined", "double_lined", "ephemeris_off", "too_few_transits")


def num(r, c):
    try:
        v = float(r[c])
    except (KeyError, TypeError, ValueError):
        return np.nan
    return v if np.isfinite(v) else np.nan


def fit_one(spec, row, a):
    """All tests for one EB; returns (result dict, OrbitFit or None, sb2 result or None)."""
    P, t0 = num(row, "period"), num(row, "t0_btjd")
    ph = R.phases(spec["btjd"], P, t0)
    ecl = R.eclipse_mask(ph, num(row, "primary_width"), num(row, "secondary_phase"), num(row, "secondary_width"))
    keep = ~ecl & np.any(np.isfinite(spec["flux"]), axis=1)
    m1, m2 = num(row, "m1"), num(row, "m2")
    kh, kl = predicted_k(P, max(m1, m2), min(m1, m2)) if np.isfinite(m1 + m2) else (np.nan, np.nan)
    d = dict(n_transits=len(ph), n_used=int(keep.sum()), n_in_eclipse=int(ecl.sum()),
             frac_contaminated=float(np.mean(np.asarray(spec.get("is_contaminated", np.zeros(len(ph))), bool))),
             mean_ccds=float(np.nanmean(np.asarray(spec.get("combined_ccds", np.full(len(ph), np.nan)), float))),
             snr_median=float(np.nanmedian(spec["flux"][keep] / spec["flux_err"][keep])) if keep.any() else np.nan,
             k_pred_heavy=float(kh), k_pred_light=float(kl))
    nan_keys = ("k_sb1", "dchi2_detect", "k_sb1_err", "dphase_best", "dchi2_phase0", "sb2_model", "k1_sb2", "k2_sb2",
                "dchi2_sb2", "dchi2_static", "k2_constraint", "dchi2_catalog_k", "m1_sin3i", "m2_sin3i")
    d.update({k: (np.nan if k != "sb2_model" else "") for k in nan_keys})
    if keep.sum() < a.min_transits:
        d["verdict"] = "too_few_transits"
        return d, None, None
    fit = R.OrbitFit(spec["flux"][keep], spec["flux_err"][keep], ph[keep])
    s1 = R.sb1_scan(fit, np.arange(0.0, a.k_max + 1, 2.0))
    d.update(k_sb1=s1["k_sb1"], dchi2_detect=s1["dchi2_detect"])
    if s1["dchi2_detect"] < a.detect:
        d["verdict"] = "no_signal"
        return d, fit, None
    ps = R.phase_scan(fit, K=np.arange(0.0, a.k_max + 1, 8.0), dphase=np.arange(-0.5, 0.5, 0.05))
    d.update(dphase_best=ps["dphase_best"], dchi2_phase0=ps["dchi2_phase0"])
    if a.jackknife:
        d["k_sb1_err"] = R.jackknife_k(fit, np.arange(0.0, a.k_max + 1, 4.0))
    step = a.sb2_step
    sb2 = R.sb2_scan(fit, K1=np.arange(20.0, a.k_max + 1, step), K2=np.arange(20.0, 1.2 * a.k_max + 1, step))
    best = sb2["models"][sb2["best_model"]]
    d.update(sb2_model=sb2["best_model"], k1_sb2=best["k1"], k2_sb2=best["k2"], dchi2_sb2=best["chi2"] - s1["chi2_sb1"])
    if np.isfinite(kh):
        d["dchi2_catalog_k"] = R.chi2_at(fit, kh, kl) - s1["chi2_sb1"]
    # a second spectrum that does not move (third light) explains some data as well as a second star
    d["dchi2_static"] = min(fit.chi2(k, 0.0, al) for k in np.arange(20.0, a.k_max + 1, step)
                            for al in (0.25, 0.5, 1.0)) - s1["chi2_sb1"]
    prof2 = best["grid"].min(axis=0)
    d["k2_constraint"] = float(np.max(prof2) - np.min(prof2))     # how much K2 matters at all
    if abs(d["dphase_best"]) > 0.05 and d["dchi2_phase0"] > 9:
        d["verdict"] = "ephemeris_off"
    elif (d["dchi2_sb2"] < -a.sb2_margin and d["dchi2_sb2"] < d["dchi2_static"] - a.sb2_margin
          and d["k2_constraint"] > a.sb2_margin):
        d["verdict"] = "double_lined"
        ma, mb = msini3(P, best["k1"], best["k2"], 0.0)
        d.update(m1_sin3i=float(ma), m2_sin3i=float(mb))
    else:
        d["verdict"] = "single_lined"
    return d, fit, sb2


def page(eb, d, fit, sb2, out):
    from ebatlas.figstyle import ACCENT, INK, MUTED, new_figure, save
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.4))
    K = np.arange(0.0, 201.0, 2.0)
    prof = np.array([fit.chi2(k) for k in K]); axs[0].plot(K, prof - prof.min(), color=INK)
    for v, c, lab in ((d["k_pred_heavy"], ACCENT, "catalog masses, heavier"), (d["k_pred_light"], MUTED, "lighter")):
        if np.isfinite(v):
            axs[0].axvline(v, color=c, ls="--", lw=0.9, label=lab)
    axs[0].set_xlabel(r"$K$ single-lined (km s$^{-1}$)"); axs[0].set_ylabel(r"$\Delta\chi^2$ (leave-one-out)")
    axs[0].legend(frameon=False, fontsize=7)
    if sb2 is not None:
        g = sb2["models"][sb2["best_model"]]["grid"]
        im = axs[1].imshow(g - g.min(), origin="lower", aspect="auto", cmap="viridis_r", vmax=200,
                           extent=[sb2["K2"][0], sb2["K2"][-1], sb2["K1"][0], sb2["K1"][-1]])
        if np.isfinite(d["k_pred_heavy"]):
            axs[1].plot([d["k_pred_light"]], [d["k_pred_heavy"]], "r*", ms=10)
        axs[1].set_xlabel(r"$K_2$"); axs[1].set_ylabel(r"$K_1$"); fig.colorbar(im, ax=axs[1], label=r"$\Delta\chi^2$")
        axs[1].set_title(f"double-lined [{sb2['best_model']}]: {d['dchi2_sb2']:+.0f} vs single", fontsize=8)
    fig.suptitle(f"{eb}: {d['verdict']}, n = {d['n_used']}, S/N {d['snr_median']:.1f}", fontsize=9)
    fig.tight_layout()
    save(fig, out)


def report(t, a):
    L = [f"# Velocities from Gaia DR4 RVS epoch spectra: {a.name}", "",
         f"Leave-one-out fits with the TESS ephemeris (src/ebatlas/rvs_spectra.py). Detection: dchi2 > {a.detect:g}; "
         f"double-lined: better than single-lined by > {a.sb2_margin:g}. Ephemeris: "
         + ("catalog" if not Path(a.refit).exists() else f"graded refit {a.refit}") + ".", "",
         "| verdict | EBs |", "|---|---|"]
    v = np.asarray(t["verdict"]).astype(str)
    L += [f"| {x} | {np.sum(v == x)} |" for x in VERDICTS]
    g = np.asarray(t["gmag"], float)
    L += ["", "By G:", "", "| G | EBs | detected | double-lined | median S/N per pixel | median K / K(heavier, catalog) |",
          "|---|---|---|---|---|---|"]
    edges = [-np.inf, 12, 13, 14, 15, 16, np.inf]
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (g >= lo) & (g < hi)
        if not m.any():
            continue
        det = m & np.isin(v, ("single_lined", "double_lined", "ephemeris_off"))
        kr = np.asarray(t["k_sb1"], float)[det] / np.asarray(t["k_pred_heavy"], float)[det]
        lab = f"< {hi:g}" if lo == -np.inf else f"≥ {lo:g}" if hi == np.inf else f"{lo:g}–{hi:g}"
        L.append(f"| {lab} | {m.sum()} | {det.sum()} | {np.sum(m & (v == 'double_lined'))} | "
                 f"{np.nanmedian(np.asarray(t['snr_median'], float)[m]):.1f} | "
                 f"{np.nanmedian(kr) if np.isfinite(kr).any() else np.nan:.2f} |")
    db = t[v == "double_lined"]
    if len(db):
        r = (np.asarray(db["m1_sin3i"], float) + np.asarray(db["m2_sin3i"], float)) / \
            (np.asarray(db["m1"], float) + np.asarray(db["m2"], float))
        L += ["", f"Double-lined: {len(db)}; (M1+M2) sin³i / catalog M1+M2 median {np.nanmedian(r):.2f} "
              f"(16–84%: {np.nanpercentile(r, 16):.2f}–{np.nanpercentile(r, 84):.2f}).", "",
              "| EB | G | K1 | K2 | model | dchi2 vs single | M1 sin³i | M2 sin³i | catalog M1 | catalog M2 |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for x in db[np.argsort(np.asarray(db["dchi2_sb2"], float))][:60]:
            L.append(f"| {x['eb_id']} | {x['gmag']:.2f} | {x['k1_sb2']:.0f} | {x['k2_sb2']:.0f} | {x['sb2_model']} | "
                     f"{x['dchi2_sb2']:.0f} | {x['m1_sin3i']:.3f} | {x['m2_sin3i']:.3f} | {x['m1']:.3f} | {x['m2']:.3f} |")
    det = t[np.isin(v, ("single_lined", "double_lined", "ephemeris_off"))]
    if len(det):
        L += ["", "Strongest detections:", "",
              "| EB | G | n | K single | ± | K(heavier, catalog) | detect dchi2 | phase offset | double-lined dchi2 | at catalog K | verdict |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for x in det[np.argsort(-np.asarray(det["dchi2_detect"], float))][:60]:
            L.append(f"| {x['eb_id']} | {x['gmag']:.2f} | {x['n_used']} | {x['k_sb1']:.0f} | {x['k_sb1_err']:.0f} | "
                     f"{x['k_pred_heavy']:.0f} | {x['dchi2_detect']:.0f} | {x['dphase_best']:+.2f} | {x['dchi2_sb2']:+.0f} | "
                     f"{x['dchi2_catalog_k']:+.0f} | {x['verdict']} |")
    return "\n".join(L) + "\n"


def figures(t, out):
    from ebatlas.figstyle import ACCENT, INK, LIGHT, MUTED, binomial_err, new_figure, save
    v = np.asarray(t["verdict"]).astype(str)
    g = np.asarray(t["gmag"], float)
    det = np.isin(v, ("single_lined", "double_lined", "ephemeris_off"))
    if det.any():
        fig, ax = new_figure()
        kr = np.asarray(t["k_sb1"], float) / np.asarray(t["k_pred_heavy"], float)
        ax.axhline(1, color=LIGHT, lw=0.8, zorder=0)
        for m, c, lab in ((det & (v != "double_lined"), INK, "single-lined"), (v == "double_lined", ACCENT, "double-lined")):
            if m.any():
                ax.errorbar(g[m], kr[m], np.asarray(t["k_sb1_err"], float)[m] / np.asarray(t["k_pred_heavy"], float)[m],
                            fmt="o", ms=2.5, color=c, elinewidth=0.5, capsize=0, label=lab)
        ax.set_xlabel(r"$G$ (mag)"); ax.set_ylabel(r"$K$ (single-lined) / $K_{\rm heavier}$ (catalog masses)")
        ax.legend(loc="upper left")
        save(fig, out / "k_ratio_vs_g")
    fig, ax = new_figure()
    edges = np.arange(np.floor(np.nanmin(g)), np.ceil(np.nanmax(g)) + 0.5, 0.5) if np.isfinite(g).any() else np.array([0, 1])
    c = 0.5 * (edges[1:] + edges[:-1])
    for m, col, lab in ((det, INK, "velocity detected"), (v == "double_lined", ACCENT, "double-lined")):
        k = np.array([np.sum(m & (g >= a) & (g < b)) for a, b in zip(edges[:-1], edges[1:])])
        n = np.array([np.sum((g >= a) & (g < b)) for a, b in zip(edges[:-1], edges[1:])])
        ok = n > 0
        ax.errorbar(c[ok], k[ok] / n[ok], [binomial_err(x, y) for x, y in zip(k[ok], n[ok])], fmt="o-", ms=3,
                    color=col, lw=0.8, capsize=0, label=lab)
    ax.set_xlabel(r"$G$ (mag)"); ax.set_ylabel("Fraction of EBs"); ax.set_ylim(0, 1.05); ax.legend(loc="upper right")
    save(fig, out / "detection_vs_g")
    db = t[v == "double_lined"]
    if len(db):
        fig, ax = new_figure(3.2, 3.2)
        x = np.r_[np.asarray(db["m1"], float), np.asarray(db["m2"], float)]
        y = np.r_[np.asarray(db["m1_sin3i"], float), np.asarray(db["m2_sin3i"], float)]
        hi = np.nanmax(np.r_[x, y, 0.3]) * 1.1
        ax.plot([0, hi], [0, hi], color=LIGHT, lw=0.8)
        ax.scatter(np.asarray(db["m1"], float), np.asarray(db["m1_sin3i"], float), s=10, color=INK, label="star 1")
        ax.scatter(np.asarray(db["m2"], float), np.asarray(db["m2_sin3i"], float), s=10, facecolor="none",
                   edgecolor=ACCENT, label="star 2")
        ax.set_xlim(0, hi); ax.set_ylim(0, hi); ax.set_aspect("equal")
        ax.set_xlabel(r"Catalog mass ($M_\odot$)"); ax.set_ylabel(r"$M\sin^3 i$ from RVS spectra ($M_\odot$)")
        ax.legend(loc="upper left")
        save(fig, out / "masses_vs_catalog")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--catalog", default=None)
    ap.add_argument("--refit", default=None, help="graded refit; 'none' for catalog ephemerides")
    ap.add_argument("--dr4-xmatch", default=None)
    ap.add_argument("--dr3-xmatch", default=None)
    ap.add_argument("--spectra", default=None, help="default data/<name>/mirror/rvs_epoch_spectrum.parquet")
    ap.add_argument("--out", default=None, help="default atlas/<name>/rvs_spectra")
    ap.add_argument("--eb", nargs="*", help="only these eb_ids")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--min-transits", type=int, default=10)
    ap.add_argument("--detect", type=float, default=25.0, help="leave-one-out dchi2 for a velocity detection")
    ap.add_argument("--sb2-margin", type=float, default=25.0,
                    help="dchi2 by which double-lined must beat single-lined and a static third spectrum, and by which K2 must matter")
    ap.add_argument("--sb2-step", type=float, default=8.0, help="K1-K2 grid step (km/s)")
    ap.add_argument("--k-max", type=float, default=200.0)
    ap.add_argument("--no-jackknife", dest="jackknife", action="store_false")
    ap.add_argument("--pages", type=int, default=0, help="pages for the N strongest detections")
    ap.add_argument("--batch", type=int, default=100, help="sources read from the parquet at a time")
    ap.add_argument("--redo", action="store_true")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, catalog="catalog", refit="refit_graded", dr4_xmatch="dr4_xmatch", dr3_xmatch="dr3_xmatch",
                          atlas="atlas_dir")
    spectra = Path(a.spectra or f"{paths.data_dir}/mirror/rvs_epoch_spectrum.parquet")
    out = Path(a.out or Path(a.atlas) / "rvs_spectra")
    (out / "figures").mkdir(parents=True, exist_ok=True)
    if not spectra.exists():
        raise SystemExit(f"{spectra} not found: mirror_extract.py --heavy (or --products rvs_epoch_spectrum), then gaia_mirror.py import")
    cat = load_catalog(a.catalog, a.name)
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
    xm3 = Table.read(a.dr3_xmatch) if Path(a.dr3_xmatch).exists() else None
    ids = dr4_ids_by_eb(cat, Table.read(a.dr4_xmatch), xm3)
    rows = [r for r in cat if str(r["eb_id"]) in ids and (not a.eb or str(r["eb_id"]) in a.eb)]
    if a.limit:
        rows = rows[:a.limit]
    res_file = out / "rvs_fits.csv"
    done = {}
    if res_file.exists() and not a.redo:
        old = Table.read(res_file, format="ascii.csv")
        done = {str(r["eb_id"]): {c: r[c] for c in old.colnames} for r in old}
    todo = [r for r in rows if str(r["eb_id"]) not in done]
    print(f"rvs spectra: {len(rows)} EBs with a DR4 source, {len(done)} done before, {len(todo)} to fit")
    results = dict(done)
    keep_pages = []
    for b in range(0, len(todo), a.batch):
        chunk = todo[b:b + a.batch]
        spec = R.read_epoch_spectra(spectra, ids={ids[str(r["eb_id"])] for r in chunk})
        for r in chunk:
            eb, sid = str(r["eb_id"]), ids[str(r["eb_id"])]
            base = dict(eb_id=eb, tic_id=int(r["tic_id"]), dr4_source_id=sid, period=num(r, "period"),
                        gmag=num(r, "gmag"), teff=num(r, "teff"), m1=num(r, "m1"), m2=num(r, "m2"),
                        catalog_flags=str(r["mms_flags"]) if "mms_flags" in cat.colnames else "")
            if sid not in spec:
                results[eb] = {**base, "verdict": "too_few_transits", "n_transits": 0}
                continue
            try:
                d, fit, sb2 = fit_one(spec[sid], r, a)
            except Exception as exc:
                print(f"  {eb}: failed ({exc})"); continue
            results[eb] = {**base, **d}
            if fit is not None and d["verdict"] != "no_signal":
                keep_pages.append((d["dchi2_detect"], eb, d, fit, sb2))
            print(f"  {eb}: {d['verdict']} K {d['k_sb1']:.0f} (detect {d['dchi2_detect']:.0f})", flush=True)
        first = ["eb_id", "tic_id", "dr4_source_id", "period", "gmag", "teff", "m1", "m2", "verdict"]
        cols = first + sorted({c for v in results.values() for c in v} - set(first))
        Table(rows=[{c: v.get(c, np.nan) for c in cols} for v in results.values()]).write(res_file, format="ascii.csv",
                                                                                           overwrite=True)
    if not results:
        raise SystemExit("no EB had spectra")
    t = Table.read(res_file, format="ascii.csv")
    for c in ("k_sb1_err", "dphase_best", "dchi2_sb2", "dchi2_catalog_k", "k1_sb2", "k2_sb2", "m1_sin3i", "m2_sin3i"):
        if c not in t.colnames:
            t[c] = np.full(len(t), np.nan)
    if "sb2_model" not in t.colnames:
        t["sb2_model"] = [""] * len(t)
    figures(t, out / "figures")
    if a.pages:
        (out / "pages").mkdir(exist_ok=True)
        for _, eb, d, fit, sb2 in sorted(keep_pages, key=lambda x: -x[0])[:a.pages]:
            page(eb, d, fit, sb2, out / "pages" / eb.replace(".", "_"))
    rep = report(t, a)
    (out / "rvs_report.md").write_text(rep)
    print(rep)
    print(f"-> {out}/")


if __name__ == "__main__":
    main()
