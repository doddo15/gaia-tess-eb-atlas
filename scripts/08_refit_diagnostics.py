"""Fit-quality diagnostics for the graded TESS refit, beyond the O-C plot and the A/B/C grade.

    python 08_refit_diagnostics.py data/tebc_refit_graded.csv [out_dir]

Reads <graded>, and data/tebc_refit_timings.csv / _sectors.csv next to the *ungraded* summary
(same folder as the graded file, or pass --timings/--sectors). No TESS data needed; seconds.

Per EB (kept timings of the same robust clipped fit that 07 grades on):
  chi2_red_formal   timings vs the linear ephemeris, formal errors only (are the errors honest?)
  jitter_ratio      fitted ML jitter / median formal timing error
  rms_over_width    rms O-C (phase) / primary eclipse width (phase): drift in units of the eclipse
  max_oc_over_width largest |O-C| of a kept timing / primary width
  sig_phase_dr4     1-sigma phase uncertainty of the robust ephemeris at DR4 start/mid/end
                    (full covariance, jitter included); and / primary width
  dbic_quad         BIC(linear) - BIC(quadratic) on kept timings (> 10: strong curvature)
  sector_ok_frac    timed sectors / sectors attempted; dominant failure status
  period_ratio      refit / catalog period (alias check near 0.5, 2, 1.5, 2/3)
  rms_dof_corr      rms O-C corrected for the 2 fitted parameters (the grade's rms is biased low
                    for few timings: zero for 2, x0.58 for 3, x0.71 for 4); grade_dof_corr regrades on it
  eclipse_minutes   primary width x period; < 5 min at P < 1 d means the width measurement failed
  flags             short codes for anything that should make you look by eye
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.table import Table

from ebatlas.ephemeris_fit import linear_fit
from ebatlas.planning import DR4_START_BTJD, DR4_END_BTJD
from ebatlas.refit_grade import grade, robust_ephemeris

GRADES = ["A", "B", "C"]
GCOL = {"A": "forestgreen", "B": "dodgerblue", "C": "firebrick"}

# Thresholds for the "look at this" flags (tunable; printed in the report)
TH = dict(few_kept=4, rms_w=0.05, sig_w=0.10, dbic=10.0, sector_ok=0.5, depth=0.10, alias_tol=0.01)


def _bic(fit, n):
    k = len(fit["p"])
    chi2 = float(np.sum((fit["resid"] / fit["err_eff"]) ** 2))
    return chi2 + k * np.log(n)


def diagnose(graded, timings, sectors):
    by_t = {k: timings[np.asarray(timings["eb_id"]).astype(str) == k] for k in np.unique(np.asarray(timings["eb_id"]).astype(str))}
    sec_ids = np.asarray(sectors["eb_id"]).astype(str)
    sec_status = np.asarray(sectors["status"]).astype(str)
    rows = []
    for row in graded:
        eb = str(row["eb_id"]); g = str(row["refit_grade"])
        d = dict(eb_id=eb, grade=g, period=float(row["refit_period"]), cat_period=float(row["cat_period"]),
                 width=float(row["primary_width"]), n_timings=int(row["n_timings"]), n_kept=int(row["n_timings_kept"]),
                 rms_oc_phase=float(row["rms_oc_phase"]), baseline_days=float(row["baseline_days"]),
                 depth_scale_spread=float(row["depth_scale_spread"]), quad_snr=float(row["quad_snr"]))
        m = sec_ids == eb
        st = sec_status[m]
        d["n_sectors_tried"] = int(m.sum())
        d["sector_ok_frac"] = float(np.mean(st == "ok")) if m.any() else np.nan
        bad = st[st != "ok"]
        if len(bad):
            u, c = np.unique(bad, return_counts=True); d["main_failure"] = str(u[np.argmax(c)])
        else:
            d["main_failure"] = ""
        for k in ("chi2_red_formal", "jitter_s_robust", "jitter_ratio", "rms_over_width", "max_oc_over_width",
                  "sig_phase_dr4_start", "sig_phase_dr4_mid", "sig_phase_dr4_end", "sig_dr4_over_width", "dbic_quad",
                  "period_ratio"):
            d[k] = np.nan
        d["period_ratio"] = d["period"] / d["cat_period"] if d["cat_period"] > 0 else np.nan
        tab = by_t.get(eb)
        if g != "-" and tab is not None and len(tab) >= 2:
            E = np.asarray(tab["E"], float); T = np.asarray(tab["T"], float); err = np.asarray(tab["T_err"], float)
            r = robust_ephemeris(E, T, err)
            k = r["keep"]
            fit = linear_fit(E[k], T[k], err[k], jitter=k.sum() >= 4)
            P = float(fit["p"][1])
            if fit["dof"] > 0:
                d["chi2_red_formal"] = fit["chi2"] / fit["dof"]
            d["jitter_s_robust"] = fit["jitter"] * 86400
            d["jitter_ratio"] = fit["jitter"] / np.median(err[k])
            oc = fit["resid"] / P
            if d["width"] > 0:
                d["rms_over_width"] = d["rms_oc_phase"] / d["width"]
                d["max_oc_over_width"] = float(np.max(np.abs(oc))) / d["width"]
            # covariance is about Eref; convert BTJD -> epochs from Eref
            Tref = fit["p"][0]
            for name, t in (("start", DR4_START_BTJD), ("mid", 0.5 * (DR4_START_BTJD + DR4_END_BTJD)), ("end", DR4_END_BTJD)):
                x = (t - Tref) / P
                J = np.array([1.0, x])
                d[f"sig_phase_dr4_{name}"] = float(np.sqrt(J @ fit["cov"][:2, :2] @ J) / P)
            if d["width"] > 0:
                d["sig_dr4_over_width"] = max(d["sig_phase_dr4_start"], d["sig_phase_dr4_end"]) / d["width"]
            if k.sum() >= 5:
                q = linear_fit(E[k], T[k], fit["err_eff"], quadratic=True, jitter=False)
                lin = linear_fit(E[k], T[k], fit["err_eff"], jitter=False)
                d["dbic_quad"] = _bic(lin, k.sum()) - _bic(q, k.sum())
        n_k = d["n_kept"]
        d["rms_dof_corr"] = d["rms_oc_phase"] * np.sqrt(n_k / (n_k - 2)) if n_k > 2 else np.nan
        d["grade_dof_corr"] = (grade(d["rms_dof_corr"], n_k / d["n_timings"], n_k) if n_k > 2
                               else ("B?" if g in ("A", "B") else g))
        d["eclipse_minutes"] = d["width"] * d["period"] * 1440 if d["width"] > 0 else np.nan
        flags = []
        if d["period"] < 1 and d["eclipse_minutes"] < 5:
            flags.append("width_implausible")
        if g in ("A", "B"):
            if d["n_kept"] <= TH["few_kept"]: flags.append("few_timings")
            if d["rms_over_width"] > TH["rms_w"]: flags.append("rms>5%width")
            if d["sig_dr4_over_width"] > TH["sig_w"]: flags.append("dr4_phase>10%width")
            if d["dbic_quad"] > TH["dbic"]: flags.append("curvature")
            if d["sector_ok_frac"] < TH["sector_ok"]: flags.append("most_sectors_failed")
            if d["depth_scale_spread"] > TH["depth"]: flags.append("variable_depth")
            if d["width"] <= 0 or not np.isfinite(d["width"]): flags.append("no_width")
        pr = d["period_ratio"]
        if np.isfinite(pr) and any(abs(pr / a - 1) < TH["alias_tol"] for a in (0.5, 2.0, 1.5, 2 / 3)):
            flags.append("period_alias")
        d["flags"] = ";".join(flags)
        rows.append(d)
    return Table(rows=rows)


def figures(t, out):
    g = np.asarray(t["grade"]).astype(str)
    # 1. What the grade is measuring against what matters for Gaia
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
    nk = np.asarray(t["n_kept"])
    FLOOR = 3e-5
    for G in GRADES:
        m = (g == G) & (np.asarray(t["width"]) > 0)
        two = m & (nk <= 2); rest = m & (nk > 2)
        ax[0].scatter(t["width"][rest], np.maximum(t["rms_oc_phase"][rest], FLOOR), s=10, c=GCOL[G], label=f"{G} ({rest.sum()})", alpha=0.7)
        ax[1].scatter(t["width"][rest], t["sig_phase_dr4_mid"][rest], s=10, c=GCOL[G], alpha=0.7)
        if two.any():
            lab = f"{G}, only 2 timings ({two.sum()})"
            ax[0].scatter(t["width"][two], np.full(two.sum(), FLOOR), s=14, facecolors="none", edgecolors=GCOL[G], label=lab)
            ax[1].scatter(t["width"][two], t["sig_phase_dr4_mid"][two], s=14, facecolors="none", edgecolors=GCOL[G], label=lab + "\n(no jitter: σ too small)")
    ax[0].axhline(FLOOR, c="0.6", lw=0.6); ax[0].text(1.1e-3, FLOOR * 1.3, "2 timings: rms is 0 by construction", fontsize=7, color="0.4")
    ax[1].legend(fontsize=7, loc="upper left")
    w = np.logspace(-3, 0, 50)
    for a in ax:
        a.set_xscale("log"); a.set_yscale("log"); a.set_xlabel("primary eclipse width (phase)")
        a.plot(w, 0.05 * w, "k--", lw=1, label="5% of width")
        a.plot(w, 0.10 * w, "k:", lw=1, label="10% of width")
    ax[0].axhline(0.005, c=GCOL["A"], lw=0.8); ax[0].axhline(0.02, c=GCOL["B"], lw=0.8)
    ax[0].set_ylabel("rms O−C (phase)  [what the grade uses]"); ax[0].legend(fontsize=7, loc="upper left")
    ax[0].set_title("Grade cuts (horizontal) vs eclipse-relative cuts (diagonal)", fontsize=10)
    ax[1].set_ylabel("1σ phase uncertainty at DR4 mid"); ax[1].set_title("Ephemeris precision where Gaia observed", fontsize=10)
    fig.savefig(out / "diag_grade_vs_width.png", dpi=130); plt.close(fig)

    # 2. Distributions of each diagnostic by grade
    cols = [("chi2_red_formal", "χ²ν (formal errors)", True), ("jitter_ratio", "jitter / formal error", True),
            ("n_kept", "timings kept", True), ("rms_over_width", "rms O−C / eclipse width (≥3 timings)", True),
            ("sig_dr4_over_width", "DR4 phase σ / eclipse width", True), ("sector_ok_frac", "fraction of sectors timed", False)]
    fig, axs = plt.subplots(2, 3, figsize=(12, 6.4), constrained_layout=True)
    for a, (c, lab, lg) in zip(axs.flat, cols):
        data = []
        for G in GRADES:
            sel = (g == G) & ((np.asarray(t["n_kept"]) > 2) if c in ("rms_over_width",) else True)
            v = np.asarray(t[c][sel], float); v = v[np.isfinite(v) & ((v > 0) if lg else True)]
            data.append(v)
        a.boxplot(data, tick_labels=GRADES, showfliers=True, flierprops=dict(ms=2))
        for i, (G, v) in enumerate(zip(GRADES, data)):
            a.scatter(np.random.default_rng(0).normal(i + 1, 0.06, len(v)), v, s=3, c=GCOL[G], alpha=0.4)
        if lg: a.set_yscale("log")
        a.set_title(lab, fontsize=10)
    axs[0, 0].axhline(1, c="k", lw=0.8)
    axs[1, 0].axhline(TH["rms_w"], c="k", ls="--", lw=0.8); axs[1, 1].axhline(TH["sig_w"], c="k", ls="--", lw=0.8)
    fig.suptitle("Diagnostics by refit grade")
    fig.savefig(out / "diag_by_grade.png", dpi=130); plt.close(fig)


def report(t, out):
    g = np.asarray(t["grade"]).astype(str)
    L = []
    p = lambda s="": L.append(s)
    p(f"# Refit diagnostics: {len(t)} EBs")
    p(); p("Thresholds: " + ", ".join(f"{k}={v}" for k, v in TH.items()))
    p(); p("| grade | N | median χ²ν | median jitter/err | median n_kept | median rms/width | median DR4σ/width | flagged |")
    p("|---|---|---|---|---|---|---|---|")
    for G in GRADES:
        m = g == G
        med = lambda c: np.nanmedian(np.asarray(t[c][m], float))
        nf = np.sum([bool(f) for f in t["flags"][m]])
        p(f"| {G} | {m.sum()} | {med('chi2_red_formal'):.1f} | {med('jitter_ratio'):.1f} | {med('n_kept'):.0f} | "
          f"{med('rms_over_width'):.3f} | {med('sig_dr4_over_width'):.3f} | {nf} ({nf / max(m.sum(), 1):.0%}) |")
    p(); p("## Flag counts among grade A / B")
    fl = [f for f, G in zip(t["flags"], g) if G in "AB" and f]
    allf = np.concatenate([f.split(";") for f in fl]) if fl else np.array([])
    for G in ("A", "B"):
        ff = [f for f, gg in zip(t["flags"], g) if gg == G and f]
        a = np.concatenate([f.split(";") for f in ff]) if ff else np.array([])
        u, c = np.unique(a, return_counts=True)
        p(f"- grade {G}: " + ", ".join(f"{x} {n}" for x, n in sorted(zip(u, c), key=lambda z: -z[1])))
    nk = np.asarray(t["n_kept"])
    p(); p("## How many timings the grades rest on")
    for G in GRADES:
        m = g == G
        p(f"- {G}: 2 timings {np.sum(m & (nk == 2))}, 3 {np.sum(m & (nk == 3))}, 4 {np.sum(m & (nk == 4))}, ≥5 {np.sum(m & (nk >= 5))}")
    p(); p("## Regrade with dof-corrected rms (rms·sqrt(n/(n−2)); 2 timings = 'B?', untestable)")
    gd = np.asarray(t["grade_dof_corr"]).astype(str)
    for G in GRADES:
        u, c = np.unique(gd[g == G], return_counts=True)
        p(f"- was {G}: " + ", ".join(f"{x} {n}" for x, n in zip(u, c)))
    rw = np.asarray(t["rms_over_width"], float); sw = np.asarray(t["sig_dr4_over_width"], float)
    p(); p("## Grade A/B where the drift or the DR4 phase σ exceeds 10% of the eclipse width")
    p("| eb_id | grade | P (d) | width | rms O−C | rms/width | DR4 σ/width | kept | flags |"); p("|---|---|---|---|---|---|---|---|---|")
    for r in t[np.isin(g, ["A", "B"]) & ((rw > 0.1) | (sw > 0.1)) & (nk > 2)]:
        p(f"| {r['eb_id']} | {r['grade']} | {r['period']:.4f} | {r['width']:.4f} | {r['rms_oc_phase']:.4f} | {r['rms_over_width']:.2f} | "
          f"{r['sig_dr4_over_width']:.2f} | {r['n_kept']}/{r['n_timings']} | {r['flags']} |")
    p(); p("## Grade C where the rms is under 10% of the eclipse width (candidates to rescue)")
    for r in t[(g == "C") & (rw < 0.1) & (nk >= 3)]:
        p(f"- {r['eb_id']}: P {r['period']:.4f}, width {r['width']:.3f}, rms {r['rms_oc_phase']:.4f} ({r['rms_over_width']:.2f} of width), kept {r['n_kept']}/{r['n_timings']}")
    p(); p("## Implausible eclipse widths (P < 1 d, eclipse shorter than 5 min)")
    for r in t[np.array(["width_implausible" in f for f in t["flags"]])]:
        p(f"- {r['eb_id']} ({r['grade']}): P {r['period']:.4f} d, width {r['width']:.4f} → {r['eclipse_minutes']:.1f} min")
    (out / "diag_report.md").write_text("\n".join(L) + "\n")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("graded"); ap.add_argument("out", nargs="?", default="runs/refit_diagnostics")
    ap.add_argument("--timings"); ap.add_argument("--sectors")
    a = ap.parse_args()
    src = Path(a.graded); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stem = src.stem.replace("_graded", "")
    tim = Path(a.timings) if a.timings else src.with_name(stem + "_timings.csv")
    sec = Path(a.sectors) if a.sectors else src.with_name(stem + "_sectors.csv")
    graded = Table.read(src, format="ascii.csv")
    t = diagnose(graded, Table.read(tim, format="ascii.csv"), Table.read(sec, format="ascii.csv"))
    t.write(out / "refit_diagnostics.csv", format="ascii.csv", overwrite=True)
    figures(t, out)
    print(report(t, out))


if __name__ == "__main__":
    main()