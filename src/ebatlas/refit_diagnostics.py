"""Fit-quality diagnostics for the graded TESS refit, beyond the O-C plot and the A/B/C grade.

The grade (refit_grade.py) measures the rms O-C as a fraction of the orbit. What matters for
Gaia is the drift relative to the eclipse width, and the phase uncertainty at the DR4 epochs
(2014-2020, mostly before TESS, so every ephemeris is extrapolated backwards). This module
recomputes the same robust fit 07 grades on and adds, per EB:

  chi2_red_formal     timings vs the linear ephemeris, formal errors only (are the errors honest?)
  jitter_s_robust     fitted ML timing jitter (s); jitter_ratio = jitter / median formal error
  rms_over_width      rms O-C (phase) / primary eclipse width (phase)
  max_oc_over_width   largest |O-C| of a kept timing / primary width
  sig_phase_dr4_*     1-sigma phase uncertainty at DR4 start/mid/end (full covariance, jitter in);
                      sig_dr4_over_width = the worse of start/end / primary width
  dbic_quad           BIC(linear) - BIC(quadratic) on kept timings (> 10: strong curvature)
  sector_ok_frac      timed sectors / sectors tried; main_failure = commonest failure status
  period_ratio        refit / catalog period (alias check near 0.5, 2, 1.5, 2/3)
  rms_dof_corr        rms O-C corrected for the 2 fitted parameters (the grade's rms is biased low
                      for few timings: zero for 2, x0.58 for 3, x0.71 for 4); grade_dof_corr
                      regrades on it, 'B?' for 2 timings (untestable)
  eclipse_minutes     primary width x period
  flags               short codes for anything to look at by eye (see FLAGS)

Thresholds are in TH. Takes seconds; no TESS data needed.
"""
from __future__ import annotations

import numpy as np
from astropy.table import Table

from .ephemeris_fit import linear_fit
from .planning import DR4_END_BTJD, DR4_START_BTJD
from .refit_grade import grade, robust_ephemeris

GRADES = ["A", "B", "C"]
GCOL = {"A": "forestgreen", "B": "dodgerblue", "C": "firebrick"}

TH = dict(few_kept=4, rms_w=0.05, sig_w=0.10, dbic=10.0, sector_ok=0.5, depth=0.10, alias_tol=0.01,
          width_floor_coeff=0.02, min_eclipse_min_short=5.0, zero_jit_chi2=4.0, rescue_max_width=0.35)

FLAGS = {
    "few_timings": "A/B with <= 4 kept timings (rms barely tested)",
    "two_timings": "A/B with exactly 2 timings (rms is 0 by construction; errors are formal only)",
    "rms>5%width": "A/B whose rms O-C exceeds 5% of the eclipse width",
    "dr4_phase>10%width": "A/B whose DR4 phase sigma exceeds 10% of the eclipse width",
    "curvature": "A/B where a quadratic ephemeris is strongly preferred (dBIC > 10)",
    "most_sectors_failed": "A/B with under half of the tried sectors timed",
    "variable_depth": "A/B with depth_scale_spread > 0.10",
    "no_width": "A/B without a measured primary width",
    "width_implausible": "P < 1 d and an eclipse shorter than 5 min (width measurement failed)",
    "width_below_floor": "width < 0.02 P^(-2/3), narrower than a grazing low-mass pair (check the width)",
    "zero_jitter": ">= 4 timings, chi2_red > 4 but fitted jitter 0 (should not happen after the Dec 7, 2026 jitter_ml fix)",
    "period_alias": "refit/catalog period near 0.5, 2, 1.5 or 2/3",
}


def _f(row, col):
    try:
        v = row[col]
    except KeyError:
        return np.nan
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def _bic(fit, n):
    return float(np.sum((fit["resid"] / fit["err_eff"]) ** 2)) + len(fit["p"]) * np.log(n)


def diagnose(graded, timings, sectors=None):
    """One row per EB of `graded` (07 output) with the columns described in the module docstring."""
    tid = np.asarray(timings["eb_id"]).astype(str)
    by_t = {k: timings[tid == k] for k in np.unique(tid)}
    if sectors is not None:
        sid = np.asarray(sectors["eb_id"]).astype(str)
        sst = np.asarray(sectors["status"]).astype(str)
    mid_btjd = 0.5 * (DR4_START_BTJD + DR4_END_BTJD)
    rows = []
    for row in graded:
        eb = str(row["eb_id"]); g = str(row["refit_grade"])
        d = dict(eb_id=eb, grade=g, period=_f(row, "refit_period"), cat_period=_f(row, "cat_period"),
                 width=_f(row, "primary_width"), n_timings=int(row["n_timings"]), n_kept=int(row["n_timings_kept"]),
                 rms_oc_phase=_f(row, "rms_oc_phase"), baseline_days=_f(row, "baseline_days"),
                 depth_scale_spread=_f(row, "depth_scale_spread"), quad_snr=_f(row, "quad_snr"))
        if sectors is not None:
            st = sst[sid == eb]
            d["n_sectors_tried"] = int(len(st))
            d["sector_ok_frac"] = float(np.mean(st == "ok")) if len(st) else np.nan
            bad = st[st != "ok"]
            if len(bad):
                u, c = np.unique(bad, return_counts=True); d["main_failure"] = str(u[np.argmax(c)])
            else:
                d["main_failure"] = ""
        else:
            d.update(n_sectors_tried=0, sector_ok_frac=np.nan, main_failure="")
        for k in ("chi2_red_formal", "jitter_s_robust", "jitter_ratio", "rms_over_width", "max_oc_over_width",
                  "sig_phase_dr4_start", "sig_phase_dr4_mid", "sig_phase_dr4_end", "sig_dr4_over_width", "dbic_quad"):
            d[k] = np.nan
        d["period_ratio"] = d["period"] / d["cat_period"] if d["cat_period"] > 0 else np.nan
        tab = by_t.get(eb)
        if g != "-" and tab is not None and len(tab) >= 2:
            E = np.asarray(tab["E"], float); T = np.asarray(tab["T"], float); err = np.asarray(tab["T_err"], float)
            k = robust_ephemeris(E, T, err)["keep"]
            fit = linear_fit(E[k], T[k], err[k], jitter=k.sum() >= 4)
            P = float(fit["p"][1])
            if fit["dof"] > 0:
                d["chi2_red_formal"] = fit["chi2"] / fit["dof"]
            d["jitter_s_robust"] = fit["jitter"] * 86400
            d["jitter_ratio"] = fit["jitter"] / np.median(err[k])
            if d["width"] > 0:
                d["rms_over_width"] = d["rms_oc_phase"] / d["width"]
                d["max_oc_over_width"] = float(np.max(np.abs(fit["resid"] / P))) / d["width"]
            Tref = fit["p"][0]                                   # time of epoch Eref; cov is about Eref
            for name, t in (("start", DR4_START_BTJD), ("mid", mid_btjd), ("end", DR4_END_BTJD)):
                J = np.array([1.0, (t - Tref) / P])
                d[f"sig_phase_dr4_{name}"] = float(np.sqrt(J @ fit["cov"][:2, :2] @ J) / P)
            if d["width"] > 0:
                d["sig_dr4_over_width"] = max(d["sig_phase_dr4_start"], d["sig_phase_dr4_end"]) / d["width"]
            if k.sum() >= 5:
                q = linear_fit(E[k], T[k], fit["err_eff"], quadratic=True, jitter=False)
                lin = linear_fit(E[k], T[k], fit["err_eff"], jitter=False)
                d["dbic_quad"] = _bic(lin, k.sum()) - _bic(q, k.sum())
        n_k = d["n_kept"]
        d["rms_dof_corr"] = d["rms_oc_phase"] * np.sqrt(n_k / (n_k - 2)) if n_k > 2 else np.nan
        if n_k > 2 and g in ("A", "B", "C"):
            d["grade_dof_corr"] = grade(d["rms_dof_corr"], n_k / max(d["n_timings"], 1), n_k)
        else:
            d["grade_dof_corr"] = "B?" if g in ("A", "B") else g
        d["eclipse_minutes"] = d["width"] * d["period"] * 1440 if d["width"] > 0 else np.nan
        d["flags"] = ";".join(_flags(d, g))
        rows.append(d)
    return Table(rows=rows)


def _flags(d, g):
    f = []
    w, P = d["width"], d["period"]
    if w > 0 and P > 0:
        if P < 1 and d["eclipse_minutes"] < TH["min_eclipse_min_short"]:
            f.append("width_implausible")
        if w < TH["width_floor_coeff"] * P ** (-2 / 3):
            f.append("width_below_floor")
    if d["n_kept"] >= 4 and d["jitter_s_robust"] == 0 and d["chi2_red_formal"] > TH["zero_jit_chi2"]:
        f.append("zero_jitter")
    if g in ("A", "B"):
        if d["n_kept"] == 2: f.append("two_timings")
        elif d["n_kept"] <= TH["few_kept"]: f.append("few_timings")
        if d["rms_over_width"] > TH["rms_w"]: f.append("rms>5%width")
        if d["sig_dr4_over_width"] > TH["sig_w"]: f.append("dr4_phase>10%width")
        if d["dbic_quad"] > TH["dbic"]: f.append("curvature")
        if d["sector_ok_frac"] < TH["sector_ok"]: f.append("most_sectors_failed")
        if d["depth_scale_spread"] > TH["depth"]: f.append("variable_depth")
        if not (w > 0): f.append("no_width")
    pr = d["period_ratio"]
    if np.isfinite(pr) and any(abs(pr / a - 1) < TH["alias_tol"] for a in (0.5, 2.0, 1.5, 2 / 3)):
        f.append("period_alias")
    return f


def _has(t, flag):
    return np.array([flag in str(x).split(";") for x in t["flags"]])


def disagreements(t):
    """Masks: A/B whose drift or DR4 sigma exceeds 10% of the width (>= 3 timings), and
    C whose rms is under 10% of a non-ellipsoidal width (candidates to rescue)."""
    g = np.asarray(t["grade"]).astype(str); nk = np.asarray(t["n_kept"])
    rw = np.asarray(t["rms_over_width"], float); sw = np.asarray(t["sig_dr4_over_width"], float)
    w = np.asarray(t["width"], float)
    bad_ab = np.isin(g, ["A", "B"]) & ((rw > 0.1) | (sw > 0.1)) & (nk > 2)
    rescue_c = (g == "C") & (rw < 0.1) & (nk >= 3) & (w <= TH["rescue_max_width"])
    return bad_ab, rescue_c


def clean_core(t):
    """Grade A, >= 5 timings, not in the disagreement list, plausible width, jitter fitted."""
    g = np.asarray(t["grade"]).astype(str)
    bad_ab, _ = disagreements(t)
    w = np.asarray(t["width"], float)
    return ((g == "A") & (np.asarray(t["n_kept"]) >= 5) & ~bad_ab & (w > 0)
            & ~_has(t, "width_below_floor") & ~_has(t, "zero_jitter"))


def figures(t, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    g = np.asarray(t["grade"]).astype(str)
    nk = np.asarray(t["n_kept"])
    FLOOR = 3e-5
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
    for G in GRADES:
        m = (g == G) & (np.asarray(t["width"], float) > 0)
        two = m & (nk <= 2); rest = m & (nk > 2)
        ax[0].scatter(t["width"][rest], np.maximum(t["rms_oc_phase"][rest], FLOOR), s=10, c=GCOL[G], label=f"{G} ({rest.sum()})", alpha=0.7)
        ax[1].scatter(t["width"][rest], t["sig_phase_dr4_mid"][rest], s=10, c=GCOL[G], alpha=0.7)
        if two.any():
            lab = f"{G}, only 2 timings ({two.sum()})"
            ax[0].scatter(t["width"][two], np.full(two.sum(), FLOOR), s=14, facecolors="none", edgecolors=GCOL[G], label=lab)
            ax[1].scatter(t["width"][two], t["sig_phase_dr4_mid"][two], s=14, facecolors="none", edgecolors=GCOL[G],
                          label=lab + "\n(no jitter: sigma too small)")
    w = np.logspace(-3, 0, 50)
    for a in ax:
        a.set_xscale("log"); a.set_yscale("log"); a.set_xlabel("primary eclipse width (phase)")
        a.plot(w, 0.05 * w, "k--", lw=1, label="5% of width")
        a.plot(w, 0.10 * w, "k:", lw=1, label="10% of width")
    ax[0].axhline(0.005, c=GCOL["A"], lw=0.8); ax[0].axhline(0.02, c=GCOL["B"], lw=0.8)
    ax[0].axhline(FLOOR, c="0.6", lw=0.6)
    ax[0].text(1.1e-3, FLOOR * 1.3, "2 timings: rms is 0 by construction", fontsize=7, color="0.4")
    ax[0].set_ylabel("rms O-C (phase)  [what the grade uses]"); ax[0].legend(fontsize=7, loc="upper left")
    ax[0].set_title("Grade cuts (horizontal) vs eclipse-relative cuts (diagonal)", fontsize=10)
    ax[1].set_ylabel("1-sigma phase uncertainty at DR4 mid"); ax[1].legend(fontsize=7, loc="upper left")
    ax[1].set_title("Ephemeris precision where Gaia observed", fontsize=10)
    fig.savefig(out / "diag_grade_vs_width.png", dpi=130); plt.close(fig)

    cols = [("chi2_red_formal", "chi2_red (formal errors)", True), ("jitter_ratio", "jitter / formal error", True),
            ("n_kept", "timings kept", True), ("rms_over_width", "rms O-C / eclipse width (>= 3 timings)", True),
            ("sig_dr4_over_width", "DR4 phase sigma / eclipse width", True), ("sector_ok_frac", "fraction of sectors timed", False)]
    fig, axs = plt.subplots(2, 3, figsize=(12, 6.4), constrained_layout=True)
    rng = np.random.default_rng(0)
    for a, (c, lab, lg) in zip(axs.flat, cols):
        data = []
        for G in GRADES:
            sel = (g == G) & ((nk > 2) if c == "rms_over_width" else True)
            v = np.asarray(t[c][sel], float); v = v[np.isfinite(v) & ((v > 0) if lg else True)]
            data.append(v)
        a.boxplot(data, tick_labels=GRADES, showfliers=True, flierprops=dict(ms=2))
        for i, (G, v) in enumerate(zip(GRADES, data)):
            a.scatter(rng.normal(i + 1, 0.06, len(v)), v, s=3, c=GCOL[G], alpha=0.4)
        if lg: a.set_yscale("log")
        a.set_title(lab, fontsize=10)
    axs[0, 0].axhline(1, c="k", lw=0.8)
    axs[1, 0].axhline(TH["rms_w"], c="k", ls="--", lw=0.8); axs[1, 1].axhline(TH["sig_w"], c="k", ls="--", lw=0.8)
    fig.suptitle("Diagnostics by refit grade")
    fig.savefig(out / "diag_by_grade.png", dpi=130); plt.close(fig)


def report(t):
    """Markdown summary of a diagnose() table."""
    g = np.asarray(t["grade"]).astype(str); nk = np.asarray(t["n_kept"])
    L = []; p = L.append
    p(f"# Refit diagnostics: {len(t)} EBs"); p("")
    p("Thresholds: " + ", ".join(f"{k}={v}" for k, v in TH.items())); p("")
    p("| grade | N | median chi2_red | median jitter/err | median n_kept | median rms/width | median DR4 sigma/width | flagged |")
    p("|---|---|---|---|---|---|---|---|")
    for G in GRADES:
        m = g == G
        med = lambda c: np.nanmedian(np.asarray(t[c][m], float)) if m.any() else np.nan
        nf = int(np.sum([bool(f) for f in t["flags"][m]]))
        p(f"| {G} | {m.sum()} | {med('chi2_red_formal'):.1f} | {med('jitter_ratio'):.1f} | {med('n_kept'):.0f} | "
          f"{med('rms_over_width'):.3f} | {med('sig_dr4_over_width'):.3f} | {nf} ({nf / max(m.sum(), 1):.0%}) |")
    core = clean_core(t)
    p(""); p(f"**Clean core** (grade A, >= 5 timings, drift and DR4 sigma < 10% of width, plausible width, jitter fitted): {core.sum()}")
    p(""); p("## Flag counts (flags are defined in refit_diagnostics.FLAGS)")
    for G in ("A", "B", "C"):
        ff = [f for f, gg in zip(t["flags"], g) if gg == G and f]
        a = np.concatenate([str(f).split(";") for f in ff]) if ff else np.array([])
        u, c = np.unique(a, return_counts=True)
        p(f"- grade {G}: " + ", ".join(f"{x} {n}" for x, n in sorted(zip(u, c), key=lambda z: -z[1])))
    p(""); p("## How many timings the grades rest on")
    for G in GRADES:
        m = g == G
        p(f"- {G}: 2 timings {np.sum(m & (nk == 2))}, 3 {np.sum(m & (nk == 3))}, 4 {np.sum(m & (nk == 4))}, >=5 {np.sum(m & (nk >= 5))}")
    p(""); p("## Regrade with dof-corrected rms (rms*sqrt(n/(n-2)); 2 timings = 'B?', untestable)")
    gd = np.asarray(t["grade_dof_corr"]).astype(str)
    for G in GRADES:
        u, c = np.unique(gd[g == G], return_counts=True)
        p(f"- was {G}: " + ", ".join(f"{x} {n}" for x, n in zip(u, c)))
    bad_ab, rescue_c = disagreements(t)
    p(""); p(f"## Grade A/B where the drift or the DR4 phase sigma exceeds 10% of the eclipse width ({bad_ab.sum()})")
    p("| eb_id | grade | P (d) | width | rms O-C | rms/width | DR4 sigma/width | kept | flags |"); p("|---|---|---|---|---|---|---|---|---|")
    for r in t[bad_ab]:
        p(f"| {r['eb_id']} | {r['grade']} | {r['period']:.4f} | {r['width']:.4f} | {r['rms_oc_phase']:.4f} | {r['rms_over_width']:.2f} | "
          f"{r['sig_dr4_over_width']:.2f} | {r['n_kept']}/{r['n_timings']} | {r['flags']} |")
    p(""); p(f"## Grade C with rms under 10% of the eclipse width, width <= {TH['rescue_max_width']} (candidates to rescue; {rescue_c.sum()})")
    for r in t[rescue_c]:
        p(f"- {r['eb_id']}: P {r['period']:.4f}, width {r['width']:.3f}, rms {r['rms_oc_phase']:.4f} "
          f"({r['rms_over_width']:.2f} of width), kept {r['n_kept']}/{r['n_timings']}")
    for flag, title in (("width_implausible", "Implausible eclipse widths (P < 1 d, eclipse shorter than 5 min)"),
                        ("width_below_floor", "Widths below the physical floor 0.02 P^(-2/3)"),
                        ("zero_jitter", "Zero fitted jitter despite chi2_red > 4")):
        m = _has(t, flag)
        p(""); p(f"## {title} ({m.sum()})")
        for r in t[m]:
            p(f"- {r['eb_id']} ({r['grade']}): P {r['period']:.4f} d, width {r['width']:.4f} -> {r['eclipse_minutes']:.1f} min, "
              f"chi2_red {r['chi2_red_formal']:.1f}, jitter {r['jitter_s_robust']:.0f} s")
    return "\n".join(L) + "\n"