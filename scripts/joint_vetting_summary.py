"""What the by-eye verdicts on step 20's fits add up to: one disposition per EB, a report, and the
outer-orbit figures redrawn by verdict.

    python scripts/joint_vetting_summary.py                 # reads vetting/<name>/joint_*_<vetter>.csv
    python scripts/joint_vetting_summary.py --vetter dom

Reads the sheets joint_vetting.py wrote (new, gaia, disagree, near; 'clean' is their union and is skipped)
with step 20's fits.csv and periodogram.csv. A note containing CBTS ('could be the same') on a fit whose
period differs from Gaia's outer orbit counts as agreeing with Gaia: the coverage cannot tell them apart.

One fit per EB (the best verdict: good, then unsure, then bad; a periodogram start before a Gaia start),
and for good fits the evidence behind it:
  tess+gaia   the TESS eclipse times and Gaia data (or Gaia's own outer orbit) see the same orbit: the
              physical model, or an eclipse-time fit at the period of Gaia's orbit
  gaia        Gaia data only (astrometry and/or RVs), with or without Gaia's own orbit at that period
  tess        TESS eclipse times only, no Gaia orbit
Unsure fits are candidates, bad fits are rejected. 'new' = the EB has no Gaia outer orbit.

Masses (good physical-model fits, M3 not set by the prior): 'sb2' when the EB mass comes from SB2 radial
velocities (Gaia's inner SB2 orbit or our step-12 fit), 'dynamical' when the fit itself pins M12 (its
posterior narrower than half its prior: mostly Gaia RVs of the third star, which with the eclipse times
give the outer mass ratio), else 'assumed' (M12 is the Teff guess; only M3 is measured).

Mutual inclinations: step 20's (good fits whose EB wobble gives the inner node) and step 18's
(atlas/<name>/mutual_inclinations/mutual.csv if present; one per EB, gaia_pair, then multiple, then
epoch_fit; physical fits only; EBs judged bad left out), step 20's first where both exist.

Writes vetting/<name>/joint_dispositions_<vetter>.csv (one row per EB), vetting/<name>/joint_mutual_inclinations_
<vetter>.csv, vetting/<name>/joint_vetting_report.md, and atlas/<name>/joint/figures/vetted_<plot>_<version>.png/.pdf:
plots p1_p2, p2_e, m3_p2 (physical model), gaia_p2 (ours against Gaia's outer period); versions 'all' (bad
very faint), 'nobad', 'good'; and vetted_m12_m3 (good physical fits by mass class), vetted_cos_i_out (|cos i|
of good outer orbits against random orientations: the eclipsing pairs are edge-on, so small |cos i| means
nearly coplanar), vetted_mutual_inclination (the merged mutual inclinations against random orientations).
"""
import argparse
import csv
import importlib.util
from pathlib import Path

import numpy as np

from ebatlas.paths import add_name_argument, catalog_paths

ROOT = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("s20", ROOT / "20_joint_search.py")
s20 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(s20)
f_ = s20._f

SHEETS = ("new", "gaia", "disagree", "near")
RANK = {"good": 0, "unsure": 1, "bad": 2}
FIELDS = ("eb_id", "key", "verdict", "evidence", "known", "sheet", "model", "seen_by", "converged", "P2_d", "P2_lo_d",
          "P2_hi_d", "e", "gaia_P2_d", "M3", "M3_lo", "M3_hi", "M12", "M12_lo", "M12_hi", "m12_source", "mass_class",
          "rv_star", "i_deg", "i_lo_deg", "i_hi_deg", "i_m_deg", "i_m_lo_deg", "i_m_hi_deg", "dBIC", "flags", "notes")
MUTUAL_FIELDS = ("eb_id", "source", "method", "i_m_deg", "i_m_lo_deg", "i_m_hi_deg", "P2_d", "verdict", "step18_i_m_deg")
STEP18_ORDER = ("gaia_pair", "multiple", "epoch_fit")


TENSION_SIGMA = 3.0          # a fit that pulls M12 further than this from its prior is in trouble, not a measurement


def mass_class(r):
    """How M12 is known in a physical-model fit whose M3 is measured ('' otherwise): 'sb2' (SB2 radial
    velocities), 'dynamical' (Gaia's RVs of a known star, the EB's or the third's, give the velocity scale,
    and the fit pins M12 to under half its prior width), 'tension' (the fit pulls M12 more than
    TENSION_SIGMA prior widths from its prior: model trouble, e.g. TIC99013269 at 0.11 Msun), else 'assumed'
    (M12 is the prior; only M3 is measured). RVs of unknown star carry no scale, so a narrow M12 with them
    comes from the priors and stays 'assumed'."""
    if (r.get("model") != "physical" or "M3" in s20._txt(r.get("prior_dominated"))
            or not np.isfinite(f_(r.get("M3"))) or not np.isfinite(f_(r.get("M12")))):
        return ""
    src = str(r.get("m12_source") or "")
    sig = s20.MASS_SIG.get(src, 0.2)
    z = np.log(f_(r.get("M12")) / f_(r.get("m12_prior"))) / sig
    if np.isfinite(z) and abs(z) > TENSION_SIGMA:
        return "tension"
    if src in ("Gaia inner SB2", "our RV fit"):
        return "sb2"
    half = (np.log(f_(r.get("M12_hi"))) - np.log(f_(r.get("M12_lo")))) / 2
    return "dynamical" if (half < 0.5 * sig and str(r.get("rv_star")) in ("eb", "tertiary")) else "assumed"


def read_marks(vdir, vetter):
    """{fit key: (sheet, verdict, notes)} from every sheet with a verdict."""
    marks = {}
    for s in SHEETS:
        p = vdir / f"joint_{s}_{vetter}.csv"
        if not p.exists():
            continue
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                v = (r.get("verdict") or "").strip().lower()
                if v in RANK:
                    marks[r["key"]] = (s, v, (r.get("notes") or "").strip())
    return marks


def dispositions(fits, rows, marks):
    """One row per vetted EB."""
    pg = {str(r["eb_id"]): r for r in rows}
    gaia_eb = {e for e, r in pg.items() if np.isfinite(f_(r.get("gaia_P2")))} | \
              {str(r["eb_id"]) for r in fits if r.get("start") == "gaia"}
    best = {}
    for r in fits:
        if r["key"] not in marks:
            continue
        sheet, v, notes = marks[r["key"]]
        order = (RANK[v], r.get("start") != "periodogram")
        if r["eb_id"] not in best or order < best[r["eb_id"]][0]:
            best[r["eb_id"]] = (order, r, sheet, v, notes)
    out = []
    for eb, (_, r, sheet, v, notes) in sorted(best.items()):
        basis = str(r.get("model_basis") or "")
        gp = f_(pg.get(eb, {}).get("gaia_P2"))
        agrees = (r.get("start") == "gaia" or sheet == "gaia" or "CBTS" in notes.upper()
                  or (np.isfinite(gp) and abs(f_(r["P"]) / gp - 1) < 0.05))
        tess = "timing" in basis
        gaia_data = "astrometry" in basis or "rv" in basis
        evidence = ("tess+gaia" if (r.get("model") == "physical" or (tess and (gaia_data or agrees)))
                    else "tess" if tess else "gaia") if v == "good" else ""
        out.append(dict(eb_id=eb, key=r["key"], verdict=v, evidence=evidence, known=eb in gaia_eb, sheet=sheet,
                        model=r.get("model"), seen_by=basis, converged=s20._true(r.get("converged")),
                        P2_d=f_(r["P"]), P2_lo_d=f_(r.get("P_lo")), P2_hi_d=f_(r.get("P_hi")), e=f_(r.get("e")),
                        gaia_P2_d=gp, M3=f_(r.get("M3")), M3_lo=f_(r.get("M3_lo")), M3_hi=f_(r.get("M3_hi")),
                        M12=f_(r.get("M12")), M12_lo=f_(r.get("M12_lo")), M12_hi=f_(r.get("M12_hi")),
                        m12_source=r.get("m12_source") or "", mass_class=mass_class(r) if v == "good" else "",
                        rv_star=r.get("rv_star") or "", i_deg=f_(r.get("i_deg")), i_lo_deg=f_(r.get("i_deg_lo")),
                        i_hi_deg=f_(r.get("i_deg_hi")), i_m_deg=f_(r.get("i_m_deg")), i_m_lo_deg=f_(r.get("i_m_deg_lo")),
                        i_m_hi_deg=f_(r.get("i_m_deg_hi")),
                        dBIC=f_(r.get("dBIC")), flags=s20._txt(pg.get(eb, {}).get("flags")), notes=notes,
                        P1=f_(r.get("P1")), basis=basis, start=r.get("start")))
    return out


def mutual_inclinations(d, step18_rows):
    """One mutual inclination per EB: step 20's for good fits that measure it, else step 18's (physical, one
    per EB by STEP18_ORDER), leaving out EBs judged bad. step18_i_m_deg keeps step 18's value for comparison."""
    by = {x["eb_id"]: x for x in d}
    s18 = {}
    for r in step18_rows:
        if not (np.isfinite(f_(r.get("i_m_deg"))) and s20._true(r.get("physical", True))):
            continue
        m = str(r.get("method"))
        rank = STEP18_ORDER.index(m) if m in STEP18_ORDER else len(STEP18_ORDER)
        if r["eb_id"] not in s18 or rank < s18[r["eb_id"]][0]:
            s18[r["eb_id"]] = (rank, r)
    out = []
    for eb in sorted(set(s18) | {x["eb_id"] for x in d}):
        x, r18 = by.get(eb), s18.get(eb, (None, None))[1]
        if x is not None and x["verdict"] == "bad":
            continue
        v18 = f_(r18.get("i_m_deg")) if r18 else np.nan
        if x is not None and x["verdict"] == "good" and np.isfinite(x["i_m_deg"]):
            out.append(dict(eb_id=eb, source="step 20", method="joint fit", i_m_deg=x["i_m_deg"], i_m_lo_deg=x["i_m_lo_deg"],
                            i_m_hi_deg=x["i_m_hi_deg"], P2_d=x["P2_d"], verdict="good", step18_i_m_deg=v18))
        elif r18:
            out.append(dict(eb_id=eb, source="step 18", method=r18.get("method"), i_m_deg=v18,
                            i_m_lo_deg=f_(r18.get("i_m_lo")), i_m_hi_deg=f_(r18.get("i_m_hi")), P2_d=f_(r18.get("P2")),
                            verdict=x["verdict"] if x else "not vetted", step18_i_m_deg=v18))
    return out


def outer_inclinations(d):
    """|cos i| of good outer orbits that measure i (physical model, or a Keplerian fit with the astrometric
    signal), and the subset found without eclipse times (free of the light-time selection towards edge-on)."""
    keep = [x for x in d if x["verdict"] == "good" and np.isfinite(x["i_deg"])
            and (x["model"] == "physical" or "astrometry" in x["basis"])]
    c = np.abs(np.cos(np.radians([x["i_deg"] for x in keep])))
    no_t = np.array(["timing" not in x["basis"] and x["model"] != "physical" for x in keep], bool)
    return c, no_t


def report(d, marks, fits, mutual=()):
    """Markdown: verdicts per sheet, dispositions by evidence, and how often each kind of fit was good."""
    by_key = {r["key"]: r for r in fits}
    L = ["# Step 20: what the by-eye vetting says", "",
         "Verdicts per sheet (fits):", "", "| sheet | good | unsure | bad |", "|---|---|---|---|"]
    for s in SHEETS:
        v = [m[1] for m in marks.values() if m[0] == s]
        if v:
            L.append(f"| {s} | {v.count('good')} | {v.count('unsure')} | {v.count('bad')} |")
    cbts = sum("CBTS" in m[2].upper() for m in marks.values())
    L += ["", f"{cbts} fits noted CBTS ('could be the same' orbit as Gaia's, which the coverage cannot rule in or "
          "out) count as agreeing with Gaia.", "",
          "One disposition per EB (its best-judged fit). Good fits by evidence: tess+gaia, TESS eclipse times and Gaia "
          "data (or Gaia's own orbit) see the same orbit; gaia, Gaia data only; tess, eclipse times only. 'new': no Gaia "
          "outer orbit for the EB.", "",
          "| disposition | EBs | new | with a Gaia outer orbit |", "|---|---|---|---|"]
    rows_ = [("good, tess+gaia", lambda x: x["verdict"] == "good" and x["evidence"] == "tess+gaia"),
             ("good, gaia", lambda x: x["verdict"] == "good" and x["evidence"] == "gaia"),
             ("good, tess", lambda x: x["verdict"] == "good" and x["evidence"] == "tess"),
             ("unsure (candidate)", lambda x: x["verdict"] == "unsure"),
             ("bad (rejected)", lambda x: x["verdict"] == "bad")]
    for lab, sel in rows_:
        s = [x for x in d if sel(x)]
        L.append(f"| {lab} | {len(s)} | {sum(not x['known'] for x in s)} | {sum(x['known'] for x in s)} |")
    nc = sum(x["verdict"] == "good" and not x["converged"] for x in d)
    L += ["", f"{nc} good EBs come from fits that did not converge (the 'near' sheet): their periods hold, their "
          "uncertainties are not reliable.", "",
          "How often a vetted fit was judged good (all sheets, fits), by what the pipeline knew:", "",
          "| split | value | fits | good | unsure | bad | good % |", "|---|---|---|---|---|---|---|"]
    vf = [(by_key[k], m) for k, m in marks.items() if k in by_key]

    def split(name, fn):
        groups = {}
        for r, m in vf:
            groups.setdefault(fn(r), []).append(m[1])
        for val, vs in sorted(groups.items(), key=lambda x: str(x[0])):
            n = len(vs)
            L.append(f"| {name} | {val} | {n} | {vs.count('good')} | {vs.count('unsure')} | {vs.count('bad')} | "
                     f"{100 * vs.count('good') / n:.0f} |")
    split("model", lambda r: r.get("model"))
    split("data sets with the signal", lambda r: r.get("model_basis") or "none")
    split("Delta BIC", lambda r: "< 30" if f_(r.get("dBIC")) < 30 else "30-100" if f_(r.get("dBIC")) < 100
          else "100-1000" if f_(r.get("dBIC")) < 1000 else "> 1000")
    from ebatlas.triples import ks_uniform
    mc = [x for x in d if x["mass_class"]]
    both = sorted((x for x in mc if x["mass_class"] in ("sb2", "dynamical")), key=lambda x: (x["mass_class"], x["eb_id"]))
    L += ["", "## Masses (good physical-model fits, M3 measured)", "",
          f"{len(mc)} fits: M12 from SB2 RVs {sum(x['mass_class'] == 'sb2' for x in mc)}; M12 pinned by the fit, with "
          f"Gaia's RVs of a known star giving the velocity scale, {sum(x['mass_class'] == 'dynamical' for x in mc)} (the "
          f"third star's RVs in {sum(x['mass_class'] == 'dynamical' and x['rv_star'] == 'tertiary' for x in mc)}); M12 the "
          f"assumed value {sum(x['mass_class'] == 'assumed' for x in mc)} (only M3 measured); M12 pulled more than "
          f"{TENSION_SIGMA:g} prior widths from its prior {sum(x['mass_class'] == 'tension' for x in mc)} (model trouble, "
          "left out of the figure: " + (", ".join(f"{x['eb_id']} ({x['M12']:.2f} Msun)" for x in mc if x["mass_class"] == "tension")
                                        or "none") + "). Both masses measured:", "",
          "| eb_id | mass class | M12 source | P2 (d) | M12 (Msun) | M3 (Msun) | M3/M12 | converged |", "|---|---|---|---|---|---|---|---|"]
    for x in both:
        L.append(f"| {x['eb_id']} | {x['mass_class']} | {x['m12_source']} | {x['P2_d']:.1f} | {x['M12']:.2f} [{x['M12_lo']:.2f}, "
                 f"{x['M12_hi']:.2f}] | {x['M3']:.2f} [{x['M3_lo']:.2f}, {x['M3_hi']:.2f}] | {x['M3'] / x['M12']:.2f} | "
                 f"{x['converged']} |")
    c, no_t = outer_inclinations(d)
    L += ["", "## Outer inclinations (good fits that measure i)", "",
          "The eclipsing pairs are edge-on, so |cos i_out| near 0 means a nearly coplanar outer orbit; random orientations "
          "give |cos i| uniform (20% below 0.2). The eclipse times favour edge-on outer orbits (their light-time amplitude "
          "goes as sin i), so the subset found without them is shown too.", "",
          r"| sample | n | median \|cos i\| | \|cos i\| < 0.2 | KS D | KS p (against random) |", "|---|---|---|---|---|---|"]
    for lab, sel in (("all", np.ones(len(c), bool)), ("found without eclipse times", no_t)):
        if sel.sum():
            D, pv = ks_uniform(c[sel])
            L.append(f"| {lab} | {sel.sum()} | {np.median(c[sel]):.2f} | {100 * np.mean(c[sel] < 0.2):.0f}% | {D:.2f} | {pv:.1e} |")
    if mutual:
        im = np.array([m["i_m_deg"] for m in mutual])
        D, pv = ks_uniform(np.cos(np.radians(im)))
        both18 = [m for m in mutual if m["source"] == "step 20" and np.isfinite(m["step18_i_m_deg"])]
        L += ["", "## Mutual inclinations (one per EB)", "",
              f"{len(mutual)} EBs ({sum(m['source'] == 'step 20' for m in mutual)} from step 20's joint fits, "
              f"{sum(m['source'] == 'step 18' for m in mutual)} from step 18); median {np.median(im):.0f} deg; below 10 deg "
              f"{np.mean(im < 10) * 100:.0f}% (random 1.5%), below 20 deg {np.mean(im < 20) * 100:.0f}% (random 6%), 40-60 deg "
              f"{np.mean((im >= 40) & (im <= 60)) * 100:.0f}% (random 27%); KS against random (cos i_m uniform): D = {D:.2f}, "
              f"p = {pv:.1e}. Folded to 0-90 deg: prograde and retrograde are not told apart."
              + (f" Where both steps measured it ({len(both18)} EBs) they differ by a median "
                 f"{np.median([abs(m['i_m_deg'] - m['step18_i_m_deg']) for m in both18]):.0f} deg." if both18 else ""), "",
              "| eb_id | source | method | i_m (deg) | P2 (d) | verdict |", "|---|---|---|---|---|---|"]
        for m in sorted(mutual, key=lambda m: m["i_m_deg"]):
            L.append(f"| {m['eb_id']} | {m['source']} | {m['method']} | {m['i_m_deg']:.0f} ({m['i_m_lo_deg']:.0f}-"
                     f"{m['i_m_hi_deg']:.0f}) | {m['P2_d']:.0f} | {m['verdict']} |")
    return L


def figures(d, out, mutual=()):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    style = {"good": dict(color=ACCENT, alpha=1.0, fill=True), "unsure": dict(color=MUTED, alpha=0.8, fill=False),
             "bad": dict(color=ACCENT2, alpha=0.15, fill=True)}
    versions = {"all": ("good", "unsure", "bad"), "nobad": ("good", "unsure"), "good": ("good",)}
    plots = {
        "p1_p2": (lambda x: x["P1"], lambda x: x["P2_d"], r"$P_1$ (d)", r"$P_2$ (d)", "loglog", lambda x: True),
        "p2_e": (lambda x: x["P2_d"], lambda x: x["e"], r"$P_2$ (d)", r"$e_2$", "logx", lambda x: True),
        "m3_p2": (lambda x: x["P2_d"], lambda x: x["M3"], r"$P_2$ (d)", r"$M_3$ (M$_\odot$)", "loglog",
                  lambda x: x["model"] == "physical"),
        "gaia_p2": (lambda x: x["gaia_P2_d"], lambda x: x["P2_d"], r"Gaia outer period (d)", r"$P_2$, this work (d)",
                    "loglog", lambda x: np.isfinite(x["gaia_P2_d"])),
    }
    written = []
    for name, (fx, fy, xl, yl, scale, keep) in plots.items():
        pts = [x for x in d if keep(x) and np.isfinite(fx(x)) and np.isfinite(fy(x)) and fx(x) > 0
               and (fy(x) > 0 or scale == "logx")]
        if not pts:
            continue
        X, Y = np.array([fx(x) for x in pts]), np.array([fy(x) for x in pts])
        lims = ((X.min() / 1.3, X.max() * 1.3) if scale != "linear" else None,
                (Y.min() / 1.3, Y.max() * 1.3) if scale == "loglog" else (-0.02, max(0.9, Y.max() + 0.05)))
        for ver, show in versions.items():
            fig, ax = new_figure()
            if name == "gaia_p2":
                ax.plot(lims[0], lims[0], color=LIGHT, lw=0.8, zorder=0)
            for v in ("bad", "unsure", "good"):
                if v not in show:
                    continue
                for new in (False, True):
                    sel = [i for i, x in enumerate(pts) if x["verdict"] == v and (not x["known"]) == new]
                    if not sel:
                        continue
                    st = style[v]
                    ax.scatter(X[sel], Y[sel], s=16 if new else 11, marker="^" if new else "o", lw=0.7,
                               facecolors=st["color"] if st["fill"] else "none", edgecolors=st["color"],
                               alpha=st["alpha"], zorder={"bad": 1, "unsure": 2, "good": 3}[v],
                               label=f"{v}{', new' if new else ''} ({len(sel)})")
            if scale in ("loglog", "logx"):
                ax.set_xscale("log")
            if scale == "loglog":
                ax.set_yscale("log")
            ax.set_xlim(*lims[0]); ax.set_ylim(*lims[1])
            ax.set_xlabel(xl); ax.set_ylabel(yl)
            ax.legend(loc="best", fontsize=6.5)
            written.append(save(fig, out / f"vetted_{name}_{ver}"))
    # M12 against M3 by how M12 is known
    mc = [x for x in d if x["mass_class"] in ("assumed", "sb2", "dynamical")]
    if mc:
        fig, ax = new_figure()
        for cls, col, lab in (("assumed", LIGHT, "$M_{12}$ assumed (Teff)"), ("sb2", ACCENT, "$M_{12}$ from SB2 RVs"),
                              ("dynamical", ACCENT2, "$M_{12}$ from the fit")):
            q = [x for x in mc if x["mass_class"] == cls]
            if not q:
                continue
            M12, M3 = np.array([x["M12"] for x in q]), np.array([x["M3"] for x in q])
            y_err = [M3 - np.array([x["M3_lo"] for x in q]), np.array([x["M3_hi"] for x in q]) - M3]
            x_err = None if cls == "assumed" else [M12 - np.array([x["M12_lo"] for x in q]),
                                                   np.array([x["M12_hi"] for x in q]) - M12]
            ax.errorbar(M12, M3, yerr=y_err, xerr=x_err, fmt="o", ms=2.5 if cls == "assumed" else 3.5, color=col,
                        elinewidth=0.6, capsize=0, zorder=1 if cls == "assumed" else 3, label=f"{lab} ({len(q)})")
        lo = min(min(x["M12"] for x in mc), min(x["M3"] for x in mc)) / 1.5
        hi = max(max(x["M12"] for x in mc), max(x["M3"] for x in mc)) * 1.5
        for r, ls in ((1.0, "-"), (0.3, ":")):
            ax.plot([lo, hi], [r * lo, r * hi], color=MUTED, lw=0.7, ls=ls, zorder=0, label=rf"$M_3/M_{{12}} = {r:g}$")
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(max(lo, 0.3), hi); ax.set_ylim(lo, hi)
        ax.set_xlabel(r"$M_{12}$ (M$_\odot$)"); ax.set_ylabel(r"$M_3$ (M$_\odot$)")
        ax.legend(loc="lower right", fontsize=6.5)
        written.append(save(fig, out / "vetted_m12_m3"))
    # outer inclinations against random orientations
    c, no_t = outer_inclinations(d)
    if len(c):
        fig, ax = new_figure()
        ax.plot([0, 1], [0, 1], color=LIGHT, lw=0.8, label="Random orientations")
        for sel, col, lab in ((np.ones(len(c), bool), INK, "All good orbits"), (no_t, ACCENT, "Found without eclipse times")):
            if sel.sum():
                x = np.sort(c[sel])
                ax.step(np.r_[0, x], np.r_[0, np.arange(1, len(x) + 1) / len(x)], where="post", color=col, lw=1.1,
                        label=f"{lab} ({sel.sum()})")
        ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        ax.set_xlabel(r"$|\cos i_{\rm out}|$"); ax.set_ylabel("Cumulative fraction")
        ax.legend(loc="lower right", fontsize=6.5)
        written.append(save(fig, out / "vetted_cos_i_out"))
    if mutual:
        im = np.sort([m["i_m_deg"] for m in mutual])
        fig, ax = new_figure()
        g = np.linspace(0, 90, 181)
        ax.plot(g, 1 - np.cos(np.radians(g)), color=LIGHT, lw=0.8, label="Random orientations")
        ax.step(np.r_[0, im], np.r_[0, np.arange(1, len(im) + 1) / len(im)], where="post", color=INK, lw=1.1,
                label=f"This work ({len(im)})")
        ax.set_xlim(0, 90); ax.set_ylim(0, 1)
        ax.set_xlabel(r"Mutual inclination $i_m$ (deg)"); ax.set_ylabel("Cumulative fraction")
        ax.legend(loc="lower right", fontsize=6.5)
        written.append(save(fig, out / "vetted_mutual_inclination"))
    return written


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_name_argument(ap)
    ap.add_argument("--vetter", default="dom")
    ap.add_argument("--no-figures", action="store_true")
    a = ap.parse_args()
    p = catalog_paths(a.name)
    joint, vdir = Path(p.atlas_dir) / "joint", Path("vetting") / a.name
    fits, rows = s20.read_rows(joint / "fits.csv"), s20.read_rows(joint / "periodogram.csv")
    marks = read_marks(vdir, a.vetter)
    if not marks:
        raise SystemExit(f"no verdicts in {vdir}/joint_*_{a.vetter}.csv: run joint_vetting.py and mark the sheets first")
    d = dispositions(fits, rows, marks)
    with open(vdir / f"joint_dispositions_{a.vetter}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(d)
    m18 = Path(p.atlas_dir) / "mutual_inclinations" / "mutual.csv"
    mutual = mutual_inclinations(d, s20.read_rows(m18) if m18.exists() else [])
    with open(vdir / f"joint_mutual_inclinations_{a.vetter}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MUTUAL_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(mutual)
    if not m18.exists():
        print(f"no {m18}: mutual inclinations from step 20 only")
    (vdir / "joint_vetting_report.md").write_text("\n".join(report(d, marks, fits, mutual)) + "\n")
    print(f"{len(marks)} vetted fits, {len(d)} EBs -> {vdir / f'joint_dispositions_{a.vetter}.csv'}, "
          f"{vdir / 'joint_vetting_report.md'}")
    if not a.no_figures:
        w = figures(d, joint / "figures", mutual)
        print(f"{len(w)} figures -> {joint / 'figures'}/vetted_*")


if __name__ == "__main__":
    main()
