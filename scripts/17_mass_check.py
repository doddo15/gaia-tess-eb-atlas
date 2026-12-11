"""Are Gaia DR4's double-lined orbits good enough to weigh these stars? Gaia masses against the catalog's.

    python scripts/17_mass_check.py --name tess_mms                  # M&Ms: SED masses from Table 3
    python scripts/17_mass_check.py --name tess_mms --mass-err 0.05  # assumed fractional error of those
    python scripts/17_mass_check.py --name tess_mms --masses sed_posteriors.csv --inclinations lc_fits.csv
    python scripts/17_mass_check.py --name tess_mms --cached-only    # no archive calls

Needs only the DR3->DR4 cross-match (data/<name>/dr4_xmatch.ecsv: 06 --xmatch-only, or the mirror
import) and the catalog's masses (m1, m2 columns, or --masses with eb_id or tic_id, m1, m2 and
optionally m1_err, m2_err). No refit, atlas or triage is needed; each is used if present (refit:
TESS periods; triage: hosts Gaia does not see are left out; step 12's rv_fits.csv: our own epoch-RV
fits on the TESS ephemeris, compared too).

Gaia solutions come from the same per-catalog cache step 11 and the mirror import write
(data/<name>/dr4_nss_two_body_orbit.ecsv, dr4_rvs_two_body_orbit.ecsv); missing ones are fetched for
every DR4 ID of the catalog (--refresh fetches again; a cache made by step 11 holds only the
triaged sources). gaiadr4.nss_masses is read from data/<name>/mirror/nss_masses.parquet or
data/<name>/dr4_nss_masses.ecsv, else fetched (a failure only skips that comparison).

What it measures (see src/ebatlas/mass_check.py):
  - Gaia masses against catalog masses, label-free (total; heavier vs heavier; q <= 1), with the
    inclination from Gaia's eclipsing solution, your --inclinations file, or the eclipse prior;
  - Gaia K against the K the catalog masses predict (also for single-lined solutions);
  - Gaia's precision sigma_M/M, and whether Gaia's errors explain the scatter of Gaia/catalog
    (chi2_nu with Gaia's errors alone, and the extra scatter they leave);
  - all of it split by Teff, G, period and number of RV epochs, plus Gaia's RVS template Teff where
    the epoch-RV cache or the mirror has it.

Usable solutions: period matches TESS (Gaia P = 1x or 2x TESS), not a TESS signal shared by
neighbouring TICs, not on a host the triage calls the wrong star.

Writes atlas/<name>/mass_check/: mass_check.csv (one row per Gaia solution with a K on a catalog
EB), mass_check_report.md and figures/ (png + pdf): mtot_gaia_vs_catalog, masses_gaia_vs_catalog,
q_gaia_vs_catalog, ratio_vs_teff, ratio_vs_gmag, ratio_vs_period, precision_cdf, k_ratio and, with
step-12 fits, ours_vs_catalog.
"""
import argparse
from pathlib import Path

import numpy as np
from astropy.table import Table, vstack

from ebatlas.catalogs import apply_refit, load_catalog
from ebatlas.dr4_subset import dr4_ids_by_eb
from ebatlas.mass_check import (EXTRA_COLUMNS, compare, eb_table, mc_masses, cos_i_max,
                                nss_masses_table, ratio_stats, usable, _found, _log_pull)
from ebatlas.orbits import fetch_orbit_solutions, found_columns
from ebatlas.paths import add_name_argument, fill_defaults

TABLES = ("nss_two_body_orbit", "rvs_two_body_orbit")


def _truthy(c):
    return np.isin(np.char.lower(np.asarray(np.ma.filled(c, False)).astype(str)), ("true", "1"))


def _f(t, c):
    if c not in t.colnames:
        return np.full(len(t), np.nan)
    return np.asarray(np.ma.filled(np.ma.asarray(t[c], dtype=float), np.nan), float)


def load_solutions(table, ids, cache, cached_only, refresh, schema, members=None):
    """(solutions or None, note). Fetches for `ids` when there is no cache (or with refresh)."""
    sol = Table.read(cache) if cache.exists() and not refresh else None
    if sol is not None and len(sol):
        note = f"cache {cache}"
        if members is not None:
            have = set(int(x) for x in sol["source_id"])
            miss = members - have
            if miss:
                note += f"; {len(miss)} sources the cross-match puts in {table} are not in it (run with --refresh)"
        return sol, note
    if cached_only:
        return None, f"no cache ({cache}) and --cached-only"
    ask = sorted(members) if members else sorted(ids)
    if not ask:
        return Table(), "no sources to ask for"
    print(f"  querying {schema}.{table} for {len(ask)} sources ...")
    sol, how = fetch_orbit_solutions(ask, table, schema)
    if sol is None:
        return None, f"query failed ({how}); nothing cached"
    sol.write(cache, overwrite=True)
    return sol, f"fetched as {how} -> {cache}"


def gaia_side_extras(t, rv_cache, mirror):
    """Gaia RVS template Teff (epoch-RV DOUBLE files, else gaia_source in the mirror) and G_RVS."""
    t["template_teff1"] = np.full(len(t), np.nan)
    t["template_teff2"] = np.full(len(t), np.nan)
    t["grvs_mag"] = np.full(len(t), np.nan)
    for i, sid in enumerate(np.asarray(t["dr4_source_id"], np.int64)):
        f = Path(rv_cache) / f"{sid}_double.ecsv"
        if f.exists():
            try:
                d = Table.read(f)
                for k in ("1", "2"):
                    if f"template_teff{k}" in d.colnames:
                        t[f"template_teff{k}"][i] = np.nanmedian(_f(d, f"template_teff{k}"))
                if "grvs_mag" in d.colnames:
                    t["grvs_mag"][i] = np.nanmedian(_f(d, "grvs_mag"))
            except Exception:
                pass
    gs = Path(mirror) / "gaia_source.parquet"
    if gs.exists():
        try:
            from ebatlas.gaia_mirror import read_parquet
            g = read_parquet(gs)
            by = {int(s): j for j, s in enumerate(g["source_id"])}
            for col, src in (("template_teff1", "rv_template_teff"), ("grvs_mag", "grvs_mag")):
                if src in g.colnames:
                    v = _f(g, src)
                    for i, sid in enumerate(np.asarray(t["dr4_source_id"], np.int64)):
                        if not np.isfinite(t[col][i]) and int(sid) in by:
                            t[col][i] = v[by[int(sid)]]
        except Exception as exc:                     # pyarrow missing, odd file: the extras are optional
            print(f"  gaia_source extras skipped: {exc}")


def load_nss_masses(ids, paths, mirror, cache_dir, cached_only, schema):
    pq = Path(mirror) / "nss_masses.parquet"
    if pq.exists():
        try:
            from ebatlas.gaia_mirror import read_parquet
            return read_parquet(pq), f"mirror {pq}"
        except Exception as exc:
            return None, f"mirror {pq} unreadable ({exc})"
    cache = Path(cache_dir) / f"{paths.orbit_cache_prefix}nss_masses.ecsv"
    if cache.exists():
        return Table.read(cache), f"cache {cache}"
    if cached_only or not ids:
        return None, "not cached"
    sol, how = fetch_orbit_solutions(sorted(ids), "nss_masses", schema)
    if sol is None:
        return None, f"query failed ({how})"
    sol.write(cache, overwrite=True)
    return sol, f"fetched as {how} -> {cache}"


def our_fits(rv_fits, ebs):
    """Step 12's double-lined, unflagged fits (star 1 = eclipsed at primary eclipse = catalog m1)."""
    rv = Table.read(rv_fits, format="ascii.csv")
    if "double" not in rv.colnames or "good" not in rv.colnames:
        return Table()
    rv = rv[_truthy(rv["double"]) & _truthy(rv["good"])]
    by = {str(r["eb_id"]): r for r in ebs}
    rows = []
    for i, r in enumerate(rv):
        e = by.get(str(r["eb_id"]))
        if e is None:
            continue
        P = float(r["period_used"])
        cim, _ = cos_i_max(P, e["cat_m1"] + e["cat_m2"], e["r1"], e["r2"], e["primary_width"])
        inc = float(r["inclination"]) if "inclination" in rv.colnames and np.isfinite(float(r["inclination"])) else e["user_inc"]
        mc = mc_masses(P, float(r["e"]), np.nan, float(r["k1"]), float(r["k1_err"]), float(r["k2"]),
                       float(r["k2_err"]), inc=inc, cimax=cim, seed=i)
        d = dict(eb_id=str(r["eb_id"]), ours_m1=mc.get("m1", np.nan), ours_m1_err=mc.get("m1_err", np.nan),
                 ours_m2=mc.get("m2", np.nan), ours_m2_err=mc.get("m2_err", np.nan),
                 ours_mtot=mc.get("mtot", np.nan), ours_mtot_err=mc.get("mtot_err", np.nan),
                 cat_m1=e["cat_m1"], cat_m1_err=e["cat_m1_err"], cat_m2=e["cat_m2"], cat_m2_err=e["cat_m2_err"],
                 teff=e["teff"], gmag=e["gmag"], shared_signal=bool(e["shared_signal"]))
        for k, g, sg, c, sc in (("m1", d["ours_m1"], d["ours_m1_err"], e["cat_m1"], e["cat_m1_err"]),
                                ("m2", d["ours_m2"], d["ours_m2_err"], e["cat_m2"], e["cat_m2_err"]),
                                ("mtot", d["ours_mtot"], d["ours_mtot_err"], e["cat_m1"] + e["cat_m2"],
                                 float(np.hypot(e["cat_m1_err"], e["cat_m2_err"])))):
            lr, s = _log_pull(np.float64(g), np.float64(sg), np.float64(c), np.float64(sc))
            d[f"ratio_{k}"] = float(np.exp(lr)) if np.isfinite(lr) else np.nan
            d[f"lnratio_{k}_err"] = float(s)
            d[f"lnratio_{k}_err_gaia"] = float(sg / g) if g > 0 else np.nan
        rows.append(d)
    return Table(rows=rows) if rows else Table()


# ------------------------------------------------------------------------------------- report
def _fmt_stats(s):
    if not s.get("n"):
        return "| 0 | – | – | – | – | – | – |"
    return (f"| {s['n']} | {s['median']:.3f} ± {s['median_err']:.3f} | {s['scatter']:.3f} | {s['gaia_err']:.3f} | "
            f"{s['chi2nu_gaia']:.1f} | {s['extra_scatter']:.3f} | {s['within_1sigma']:.0%} / {s['within_3sigma']:.0%} |")


STATS_HEAD = ["| N | median Gaia / catalog | scatter (ln) | median Gaia σ (ln) | χ²ν, Gaia σ only | scatter Gaia σ "
              "leaves | within 1σ / 3σ (both σ) |", "|---|---|---|---|---|---|---|"]


def _bins(x, edges, fmt):
    labels, masks = [], []
    lo = [-np.inf] + list(edges)
    hi = list(edges) + [np.inf]
    for a, b in zip(lo, hi):
        labels.append(f"< {fmt(b)}" if a == -np.inf else f"≥ {fmt(a)}" if b == np.inf else f"{fmt(a)}–{fmt(b)}")
        masks.append((x >= a) & (x < b))
    return labels, masks


def report(t, ebs, funnel, notes, sb2_use, nss, ours, a, found):
    L = [f"# Gaia DR4 orbit masses against the {a.name} catalog's masses", ""]
    L += ["Catalog masses: " + (f"`{a.masses}`" if a.masses else "the catalog's m1, m2") +
          (f"; fractional error {a.mass_err:g} where none is given." if a.mass_err else "."),
          "Inclinations: Gaia's eclipsing solution, else " + (f"`{a.inclinations}`, else " if a.inclinations else "") +
          "the eclipse prior (cos i uniform below (R1+R2)/a). Ratios are Gaia / catalog; scatter is 1.4826 × MAD "
          "of ln ratio; 'scatter Gaia σ leaves' is √(scatter² − median Gaia σ²), what the catalog masses (or "
          "errors Gaia underestimates) must supply.", ""]
    L += ["## From catalog to usable SB2 orbits", "", "| step | EBs |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in funnel]
    L += [""] + [f"- {n}" for n in notes] + [""]
    if not len(t):
        L += ["No Gaia solution with a semi-amplitude on any catalog EB.", ""]
        return "\n".join(L) + "\n"
    use = usable(t)
    st = np.asarray(t["solution_type"]).astype(str)
    L += ["## Solutions with a semi-amplitude on catalog EBs", "",
          "| table | solution type | N | on TESS period (usable) | shared TESS signal | other period |", "|---|---|---|---|---|---|"]
    tb = np.asarray(t["table"]).astype(str)
    for key in sorted(set(zip(tb, st))):
        k = (tb == key[0]) & (st == key[1])
        L.append(f"| {key[0]} | {key[1]} | {k.sum()} | {(k & use).sum()} | {(k & np.asarray(t['shared_signal'], bool)).sum()} | "
                 f"{(k & (np.asarray(t['period_relation']).astype(str) != 'match')).sum()} |")
    s = t[sb2_use]
    L += ["", f"## Double-lined, usable: {len(s)} solutions", ""]
    if len(s):
        ph, pl = np.asarray(s["gaia_prec_heavy"], float), np.asarray(s["gaia_prec_light"], float)
        L += ["### Precision (Gaia's own errors, true masses)", "",
              f"- Heavier star σM/M median {100 * np.nanmedian(ph):.1f}% (16–84%: {100 * np.nanpercentile(ph, 16):.1f}–"
              f"{100 * np.nanpercentile(ph, 84):.1f}%); lighter {100 * np.nanmedian(pl):.1f}% "
              f"({100 * np.nanpercentile(pl, 16):.1f}–{100 * np.nanpercentile(pl, 84):.1f}%).", "",
              "| σM/M better than | heavier | lighter | both |", "|---|---|---|---|"]
        for lim in (0.02, 0.05, 0.10, 0.20, 0.50):
            L.append(f"| {100 * lim:g}% | {np.sum(ph < lim)} ({np.mean(ph < lim):.0%}) | {np.sum(pl < lim)} "
                     f"({np.mean(pl < lim):.0%}) | {np.sum((ph < lim) & (pl < lim))} |")
        inc_src = np.asarray(s["incl_source"]).astype(str)
        L += ["", "- Inclination from: " + ", ".join(f"{k} {np.sum(inc_src == k)}" for k in sorted(set(inc_src))) +
              f"; median sin³i {np.nanmedian(_f(s, 'gaia_sin3i')):.3f}.",
              f"- Gaia's primary is the heavier star in {np.sum(np.asarray(s['gaia_primary_heavier']).astype(str) == 'yes')}"
              f" of {len(s)} (the comparison below does not depend on the labels).",
              f"- K2 from Gaia's mass ratio (combined solutions): {np.sum(np.asarray(s['k2_from_q'], bool))}.", ""]
        precise = (ph < a.precise) & (pl < a.precise)
        L += ["### Accuracy: Gaia / catalog", "", "All usable double-lined solutions:", "",
              "| quantity " + STATS_HEAD[0], "|---" + STATS_HEAD[1]]
        for k, lab in (("mtot", "M1 + M2"), ("heavy", "heavier star"), ("light", "lighter star")):
            L.append(f"| {lab} " + _fmt_stats(ratio_stats(s[f"ratio_{k}"], s[f"lnratio_{k}_err_gaia"], s[f"lnratio_{k}_err"])))
        L += ["", f"Precise ones only (both σM/M < {100 * a.precise:g}%): {precise.sum()}", "",
              "| quantity " + STATS_HEAD[0], "|---" + STATS_HEAD[1]]
        for k, lab in (("mtot", "M1 + M2"), ("heavy", "heavier star"), ("light", "lighter star")):
            L.append(f"| {lab} " + _fmt_stats(ratio_stats(s[f"ratio_{k}"][precise], s[f"lnratio_{k}_err_gaia"][precise],
                                                         s[f"lnratio_{k}_err"][precise])))
        dq = np.asarray(s["gaia_q"], float) - np.asarray(s["cat_q"], float)
        kq = np.isfinite(dq)
        if kq.any():
            L += ["", f"- Mass ratio (q ≤ 1): Gaia − catalog median {np.median(dq[kq]):+.3f}, scatter "
                  f"{1.4826 * np.median(np.abs(dq[kq] - np.median(dq[kq]))):.3f} ({kq.sum()} solutions). q is K1/K2: "
                  "blending pulls both K down and leaves q, a wrong mass scale moves M with q right."]
        kh, kl = np.asarray(s["k_ratio_heavy"], float), np.asarray(s["k_ratio_light"], float)
        if np.isfinite(kh).any():
            L.append(f"- K / K predicted from the catalog masses: heavier star median {np.nanmedian(kh):.3f}, lighter "
                     f"{np.nanmedian(kl):.3f} (masses go as K³: a 5% K shortfall is a 15% mass shortfall).")
        L += ["", "### Splits (M1 + M2, all usable double-lined)", ""]
        for title, x, edges, fmt in (
                ("catalog Teff of the primary (K)", _f(s, "teff"), (3300, 3600, 3900), lambda v: f"{v:.0f}"),
                ("Gaia RVS template Teff (K)", _f(s, "template_teff1"), (3500, 4000), lambda v: f"{v:.0f}"),
                ("G (mag)", _f(s, "gmag"), (12, 13, 14, 15), lambda v: f"{v:g}"),
                ("Gaia period (d)", _f(s, "gaia_period"), (1, 3, 10), lambda v: f"{v:g}"),
                ("RV epochs, primary", _f(s, "n_rv1"), (15, 25, 40), lambda v: f"{v:.0f}"),
                ("solution significance", _f(s, "significance"), (10, 30), lambda v: f"{v:g}")):
            if not np.isfinite(x).any():
                L += [f"- {title}: not available", ""]
                continue
            L += [f"By {title}:", "", "| bin | median σM/M (heavier) " + STATS_HEAD[0],
                  "|---|---" + STATS_HEAD[1]]
            for lab, m in zip(*_bins(x, edges, fmt)):
                m = m & np.isfinite(x)
                if m.any():
                    L.append(f"| {lab} | {100 * np.nanmedian(ph[m]):.1f}% " +
                             _fmt_stats(ratio_stats(s['ratio_mtot'][m], s['lnratio_mtot_err_gaia'][m], s['lnratio_mtot_err'][m])))
            L.append("")
    sgl = use & ~np.asarray(t["double_lined"], bool)
    if sgl.any():
        kr = _f(t, "k_ratio_single")[sgl]
        L += [f"## Single-lined, usable: {sgl.sum()} solutions", "",
              f"- K / K(heavier star) predicted from the catalog masses: median {np.nanmedian(kr):.3f} "
              f"(16–84%: {np.nanpercentile(kr, 16):.3f}–{np.nanpercentile(kr, 84):.3f}). Near 1: Gaia saw one star's "
              "lines; well below 1 in near-twins: both stars' lines blended into one, an SB2 Gaia could not split.", ""]
    if nss is not None and len(nss):
        L += ["## Gaia's own masses (nss_masses)", ""]
        k = np.isfinite(_f(nss, "ratio_mtot"))
        L += [f"- {len(nss)} rows on catalog EBs; methods: " +
              ", ".join(f"{m} {np.sum(np.asarray(nss['nss_method']).astype(str) == m)}" for m in sorted(set(np.asarray(nss['nss_method']).astype(str)))),
              "", "| quantity " + STATS_HEAD[0], "|---" + STATS_HEAD[1],
              "| M1 + M2 " + _fmt_stats(ratio_stats(nss["ratio_mtot"][k], nss["lnratio_mtot_err_gaia"][k], nss["lnratio_mtot_err"][k])), ""]
    if ours is not None and len(ours):
        k = ~np.asarray(ours["shared_signal"], bool)
        L += [f"## Our step-12 fits (Gaia epoch RVs on the TESS ephemeris): {k.sum()} double-lined, unflagged", "",
              "Labels are TESS's here (star 1 is eclipsed at primary eclipse), so star 1 is compared with catalog m1. "
              "'Gaia' in the header means our fit to Gaia's epoch RVs.", "",
              "| quantity " + STATS_HEAD[0], "|---" + STATS_HEAD[1]]
        for q, lab in (("mtot", "M1 + M2"), ("m1", "star 1"), ("m2", "star 2")):
            L.append(f"| {lab} " + _fmt_stats(ratio_stats(ours[f"ratio_{q}"][k], ours[f"lnratio_{q}_err_gaia"][k],
                                                         ours[f"lnratio_{q}_err"][k])))
        L.append("")
    L += ["## Columns found", ""]
    for tbl, f in found.items():
        L.append(f"- {tbl}: " + ", ".join(f"{k}={v}" for k, v in f.items()))
    if len(s):
        L += ["", "## Usable double-lined solutions", "",
              "| EB | type | P (d) | Teff | G | M1+M2 Gaia | catalog | ratio | σM/M heavier | q Gaia / cat | K/Kpred |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in s[np.argsort(_f(s, "teff"))][:80]:
            L.append(f"| {r['eb_id']} | {r['solution_type']} | {r['gaia_period']:.4f} | {r['teff']:.0f} | {r['gmag']:.2f} | "
                     f"{r['gaia_mtot']:.3f} ± {r['gaia_mtot_err']:.3f} | {r['cat_mtot']:.3f} | {r['ratio_mtot']:.2f} | "
                     f"{100 * r['gaia_prec_heavy']:.1f}% | {r['gaia_q']:.2f} / {r['cat_q']:.2f} | {r['k_ratio_heavy']:.2f} |")
        if len(s) > 80:
            L.append(f"\n({len(s) - 80} more in mass_check.csv)")
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------------------------ figures
def figures(s, sgl, ours, out):
    from ebatlas.figstyle import ACCENT, ACCENT2, INK, LIGHT, MUTED, new_figure, save
    out = Path(out)
    written = []
    ecl = np.char.startswith(np.asarray(s["solution_type"]).astype(str), "Eclipsing") if len(s) else np.zeros(0, bool)

    def one_to_one(ax, hi):
        ax.plot([0, hi], [0, hi], color=LIGHT, lw=0.8, zorder=0)
        ax.set_xlim(0, hi); ax.set_ylim(0, hi); ax.set_aspect("equal")

    if len(s):
        x, y = _f(s, "cat_mtot"), _f(s, "gaia_mtot")
        hi = np.nanmax(np.r_[x, y, 0.5]) * 1.1
        fig, ax = new_figure(3.2, 3.2)
        one_to_one(ax, hi)
        for k, c, lab in ((~ecl, INK, "SB2"), (ecl, ACCENT, "EclipsingSpectroSB2")):
            if k.any():
                ax.errorbar(x[k], y[k], _f(s, "gaia_mtot_err")[k], _f(s, "cat_mtot_err")[k], fmt="o", ms=2.5, color=c,
                            elinewidth=0.5, capsize=0, label=f"{lab} ({k.sum()})")
        ax.set_xlabel(r"Catalog $M_1 + M_2$ ($M_\odot$)"); ax.set_ylabel(r"Gaia $M_1 + M_2$ ($M_\odot$)")
        ax.legend(loc="upper left")
        written.append(save(fig, out / "mtot_gaia_vs_catalog"))

        fig, ax = new_figure(3.2, 3.2)
        xs = np.r_[_f(s, "cat_m_heavy"), _f(s, "cat_m_light")]
        hi = np.nanmax(np.r_[xs, _f(s, "gaia_m_heavy"), _f(s, "gaia_m_light"), 0.3]) * 1.1
        one_to_one(ax, hi)
        ax.errorbar(_f(s, "cat_m_heavy"), _f(s, "gaia_m_heavy"), _f(s, "gaia_m_heavy_err"), _f(s, "cat_m_heavy_err"),
                    fmt="o", ms=2.5, color=INK, elinewidth=0.5, capsize=0, label="Heavier")
        ax.errorbar(_f(s, "cat_m_light"), _f(s, "gaia_m_light"), _f(s, "gaia_m_light_err"), _f(s, "cat_m_light_err"),
                    fmt="o", ms=2.5, mfc="none", color=ACCENT, elinewidth=0.5, capsize=0, label="Lighter")
        ax.set_xlabel(r"Catalog mass ($M_\odot$)"); ax.set_ylabel(r"Gaia mass ($M_\odot$)")
        ax.legend(loc="upper left")
        written.append(save(fig, out / "masses_gaia_vs_catalog"))

        fig, ax = new_figure(3.2, 3.2)
        one_to_one(ax, 1.05)
        ax.scatter(_f(s, "cat_q"), _f(s, "gaia_q"), s=8, color=INK, lw=0)
        ax.set_xlabel(r"Catalog $q$"); ax.set_ylabel(r"Gaia $q = K_1/K_2$ (≤ 1)")
        written.append(save(fig, out / "q_gaia_vs_catalog"))

        for col, lab, stem, log in (("teff", r"Catalog $T_\mathrm{eff}$ (K)", "ratio_vs_teff", False),
                                    ("gmag", r"$G$ (mag)", "ratio_vs_gmag", False),
                                    ("gaia_period", "Period (d)", "ratio_vs_period", True)):
            fig, ax = new_figure()
            r = _f(s, "ratio_mtot")
            ax.axhline(1, color=LIGHT, lw=0.8, zorder=0)
            ax.errorbar(_f(s, col), r, r * _f(s, "lnratio_mtot_err_gaia"), fmt="o", ms=2.5, color=INK, elinewidth=0.5,
                        capsize=0)
            if log:
                ax.set_xscale("log")
            ax.set_xlabel(lab); ax.set_ylabel(r"Gaia / catalog $M_1 + M_2$")
            ax.set_ylim(max(0, np.nanmin(np.r_[r, 0.5]) * 0.9), np.nanmax(np.r_[r, 1.5]) * 1.1)
            written.append(save(fig, out / stem))

        fig, ax = new_figure()
        for col, c, lab in (("gaia_prec_heavy", INK, "Heavier"), ("gaia_prec_light", ACCENT, "Lighter")):
            v = np.sort(100 * _f(s, col)[np.isfinite(_f(s, col))])
            if len(v):
                ax.step(v, np.arange(1, len(v) + 1) / len(v), where="post", color=c, lw=1.3, label=lab)
        for xv in (5, 10, 20):
            ax.axvline(xv, color=LIGHT, lw=0.6, ls=":", zorder=0)
        ax.set_xscale("log"); ax.set_ylim(0, 1)
        ax.set_xlabel(r"Gaia $\sigma_M / M$ (%)"); ax.set_ylabel("Cumulative fraction")
        ax.legend(loc="lower right")
        written.append(save(fig, out / "precision_cdf"))

    kh = _f(s, "k_ratio_heavy") if len(s) else np.zeros(0)
    kl = _f(s, "k_ratio_light") if len(s) else np.zeros(0)
    k1 = _f(sgl, "k_ratio_single") if len(sgl) else np.zeros(0)
    if np.isfinite(np.r_[kh, kl, k1]).any():
        fig, ax = new_figure()
        bins = np.linspace(0, 1.6, 33)
        for v, c, lab, kw in ((kh, INK, "SB2 heavier", {}), (kl, ACCENT, "SB2 lighter", {}),
                              (k1, ACCENT2, "single-lined", dict(ls="--"))):
            v = v[np.isfinite(v)]
            if len(v):
                ax.hist(np.clip(v, 0, 1.59), bins, histtype="step", color=c, lw=1.2, label=f"{lab} ({len(v)})", **kw)
        ax.axvline(1, color=MUTED, lw=0.8, zorder=0)
        ax.set_xlabel(r"Gaia $K$ / $K$ from catalog masses"); ax.set_ylabel("Solutions")
        ax.legend(loc="upper left")
        written.append(save(fig, out / "k_ratio"))

    if ours is not None and len(ours):
        fig, ax = new_figure(3.2, 3.2)
        x, y = _f(ours, "cat_m1") + _f(ours, "cat_m2"), _f(ours, "ours_mtot")
        one_to_one(ax, np.nanmax(np.r_[x, y, 0.5]) * 1.1)
        ax.errorbar(x, y, _f(ours, "ours_mtot_err"), fmt="o", ms=2.5, color=INK, elinewidth=0.5, capsize=0)
        ax.set_xlabel(r"Catalog $M_1 + M_2$ ($M_\odot$)"); ax.set_ylabel(r"Our epoch-RV fit $M_1 + M_2$ ($M_\odot$)")
        written.append(save(fig, out / "ours_vs_catalog"))
    return written


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--catalog", default=None, help="catalog file or folder (default from --name)")
    ap.add_argument("--refit", default=None, help="graded refit, used if present (TESS periods)")
    ap.add_argument("--dr4-xmatch", default=None)
    ap.add_argument("--dr3-xmatch", default=None, help="stage-1 file, if the catalog has no DR3 IDs")
    ap.add_argument("--cache-dir", default=None, help="orbit-solution cache, default data/<name> (shared with 11)")
    ap.add_argument("--mirror", default=None, help="mirror tables, default data/<name>/mirror")
    ap.add_argument("--rv-cache", default="cache/dr4_epoch_rvs", help="epoch-RV cache (template Teff)")
    ap.add_argument("--atlas", default=None, help="default atlas/<name> (triage, rv fits, output)")
    ap.add_argument("--out", default=None, help="default <atlas>/mass_check")
    ap.add_argument("--masses", default=None, help="CSV: eb_id or tic_id, m1, m2[, m1_err, m2_err] (overrides the catalog)")
    ap.add_argument("--mass-err", type=float, default=0.10, help="fractional catalog-mass error where none is given")
    ap.add_argument("--inclinations", default=None, help="CSV: eb_id or tic_id, inc[, inc_err] in degrees")
    ap.add_argument("--precise", type=float, default=0.10, help="sigma_M/M below which a Gaia mass counts as precise")
    ap.add_argument("--schema", default="gaiadr4")
    ap.add_argument("--cached-only", action="store_true", help="no archive calls")
    ap.add_argument("--refresh", action="store_true", help="fetch the orbit solutions again")
    add_name_argument(ap)
    a = ap.parse_args()
    paths = fill_defaults(a, catalog="catalog", refit="refit_graded", dr4_xmatch="dr4_xmatch", dr3_xmatch="dr3_xmatch",
                          cache_dir="orbit_cache_dir", atlas="atlas_dir")
    a.mirror = a.mirror or f"{paths.data_dir}/mirror"
    atlas = Path(a.atlas)
    out = Path(a.out) if a.out else atlas / "mass_check"
    out.mkdir(parents=True, exist_ok=True)

    cat = load_catalog(a.catalog, a.name)
    notes = []
    if Path(a.refit).exists():
        cat = apply_refit(cat, a.refit)
        notes.append(f"TESS periods: refit where graded A/B ({a.refit}), catalog elsewhere")
    else:
        notes.append("TESS periods: catalog (no graded refit yet)")
    if not Path(a.dr4_xmatch).exists():
        raise SystemExit(f"{a.dr4_xmatch} not found: run 06_dr4_subset.py --name {a.name} --xmatch-only "
                         "(or gaia_mirror.py import) first")
    xm4 = Table.read(a.dr4_xmatch)
    xm3 = Table.read(a.dr3_xmatch) if Path(a.dr3_xmatch).exists() else None
    ids = dr4_ids_by_eb(cat, xm4, xm3)
    triage = {}
    tri = atlas / "triage" / "triage.csv"
    if tri.exists():
        tt = Table.read(tri, format="ascii.csv")
        triage = {str(e): str(c) for e, c in zip(tt["eb_id"], tt["class"])}
        notes.append(f"hosts: triage {tri} ({len(triage)} EBs)")
    else:
        notes.append("hosts: no triage yet, every host 'unknown'")
    masses = Table.read(a.masses, format="ascii.csv") if a.masses else None
    incs = Table.read(a.inclinations, format="ascii.csv") if a.inclinations else None
    ebs = eb_table(cat, ids, masses, a.mass_err, incs, triage)
    has_m = np.isfinite(_f(ebs, "cat_m1")) & np.isfinite(_f(ebs, "cat_m2")) if len(ebs) else np.zeros(0, bool)
    if len(ebs) and not has_m.any():
        raise SystemExit("no catalog masses: give --masses (eb_id or tic_id, m1, m2)")

    want = set(ids.values())
    funnel = [("catalog EBs", len(cat)), ("with a DR4 source", len(ids)), ("... and catalog masses", int(has_m.sum()))]
    for c in xm4.colnames:
        if c.startswith("flag_has_") and "rv" in c:
            yes = set(int(s) for s in xm4["dr4_source_id"][_truthy(xm4[c])] if not np.ma.is_masked(s))
            funnel.append((f"DR4 {c[5:]}", sum(1 for v in ids.values() if v in yes)))
    members = {}
    for tbl in TABLES:
        c = f"in_{tbl}"
        if c in xm4.colnames and not np.all(np.ma.getmaskarray(xm4[c])):
            yes = set(int(s) for s in xm4["dr4_source_id"][_truthy(xm4[c])] if not np.ma.is_masked(s))
            members[tbl] = yes & want
            funnel.append((f"in {tbl} (cross-match)", sum(1 for v in ids.values() if v in yes)))

    parts, found = [], {}
    for tbl in TABLES:
        cache = Path(a.cache_dir) / f"{paths.orbit_cache_prefix}{tbl}.ecsv"
        sol, note = load_solutions(tbl, want, cache, a.cached_only, a.refresh, a.schema, members.get(tbl))
        notes.append(f"{tbl}: {note}")
        print(f"  {tbl}: {note}")
        if sol is None or not len(sol):
            continue
        sol = sol[np.isin(np.asarray(sol["source_id"], np.int64), list(want))]
        found[tbl] = {**found_columns(sol), **_found(sol, EXTRA_COLUMNS)}
        part = compare(sol, ebs, tbl)
        if len(part):
            parts.append(part)
    t = vstack(parts, metadata_conflicts="silent") if parts else Table()
    if len(t):
        gaia_side_extras(t, a.rv_cache, a.mirror)
        t["usable"] = usable(t)
        dbl = np.asarray(t["double_lined"], bool)
        ok = t["usable"]
        st = np.asarray(t["solution_type"]).astype(str)
        sp = len(set(np.asarray(t["eb_id"]).astype(str)[np.char.find(st, "SB2") >= 0]))
        funnel += [("with a Gaia solution that has a K (either table)", len(set(np.asarray(t["eb_id"]).astype(str)))),
                   ("with a double-lined solution", sp),
                   ("with a usable double-lined solution", len(set(np.asarray(t["eb_id"]).astype(str)[dbl & ok])))]
    sb2_use = (np.asarray(t["double_lined"], bool) & np.asarray(t["usable"], bool)) if len(t) else np.zeros(0, bool)
    # one row per EB for the statistics: the eclipsing solution if there is one, else the most significant
    if sb2_use.any():
        order = np.lexsort((-_f(t, "significance"), ~np.char.startswith(np.asarray(t["solution_type"]).astype(str), "Eclipsing")))
        seen, keep = set(), np.zeros(len(t), bool)
        for i in order:
            if sb2_use[i] and str(t["eb_id"][i]) not in seen:
                seen.add(str(t["eb_id"][i])); keep[i] = True
        sb2_use = keep

    nss = None
    raw, note = load_nss_masses(want, paths, a.mirror, a.cache_dir, a.cached_only, a.schema)
    notes.append(f"nss_masses: {note}")
    if raw is not None and len(raw):
        nm, f = nss_masses_table(raw)
        found["nss_masses"] = f
        if f.get("m1") and len(ebs):
            by = {int(r["dr4_source_id"]): r for r in ebs}
            rows = []
            for r in nm:
                e = by.get(int(r["source_id"]))
                if e is None or str(e["eb_id"]) in ("",):
                    continue
                g, sg = r["nss_m1"] + r["nss_m2"], float(np.hypot(r["nss_m1_err"], r["nss_m2_err"]))
                c, sc = e["cat_m1"] + e["cat_m2"], float(np.hypot(e["cat_m1_err"], e["cat_m2_err"]))
                lr, s_ = _log_pull(np.float64(g), np.float64(sg), np.float64(c), np.float64(sc))
                rows.append(dict(eb_id=str(e["eb_id"]), dr4_source_id=int(r["source_id"]), nss_m1=r["nss_m1"],
                                 nss_m1_err=r["nss_m1_err"], nss_m2=r["nss_m2"], nss_m2_err=r["nss_m2_err"],
                                 nss_method=r["nss_method"], cat_mtot=c, ratio_mtot=float(np.exp(lr)) if np.isfinite(lr) else np.nan,
                                 lnratio_mtot_err=float(s_), lnratio_mtot_err_gaia=float(sg / g) if g > 0 else np.nan))
            nss = Table(rows=rows) if rows else None
            if nss is not None:
                nss.write(out / "nss_masses_vs_catalog.csv", format="ascii.csv", overwrite=True)

    ours = None
    rvf = atlas / "rv" / "rv_fits.csv"
    if rvf.exists() and len(ebs):
        ours = our_fits(rvf, ebs)
        notes.append(f"step-12 fits: {rvf} ({len(ours)} double-lined, unflagged, on catalog EBs)")

    if len(t):
        t.write(out / "mass_check.csv", format="ascii.csv", overwrite=True)
    sgl = t[np.asarray(t["usable"], bool) & ~np.asarray(t["double_lined"], bool)] if len(t) else Table()
    figures(t[sb2_use] if len(t) else Table(), sgl, ours, out / "figures")
    rep = report(t, ebs, funnel, notes, sb2_use, nss, ours, a, found)
    (out / "mass_check_report.md").write_text(rep)
    print(rep)
    print(f"-> {out}/")


if __name__ == "__main__":
    main()
