"""Visual vetting of atlas pages: a blind queue, a local labelling page, and agreement with triage.

Scheme
  * One labels file per vetter, vetting/labels_<name>.csv (small text, safe to commit), columns
    eb_id, label, confidence (1 low .. 3 sure), vetter, date, notes. A later row for the same
    eb_id and vetter replaces an earlier one.
  * Labels come from a fixed vocabulary (LABELS), so counts and agreement are computable.
  * The queue is blind: the page shows the atlas page only, never the automatic class. It holds
    every EB in the classes worth a look plus random controls from 'consistent', shuffled together,
    so the agreement table also measures how often 'consistent' hides a problem.
  * vetting_summary() merges all labels files and compares them with the triage classes.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from astropy.table import Table

LABELS = {
    "good": "Gaia and TESS agree; ephemeris fine",
    "off_target": "TESS eclipses, Gaia flat: eclipse on another source",
    "diluted_in_tess": "Gaia eclipse deeper than TESS (TESS blended)",
    "ephemeris_wrong": "eclipses at the wrong phase in Gaia and/or TESS",
    "period_wrong": "wrong period (half/double/alias): the folds overlay two different eclipses",
    "gaia_noisy": "Gaia photometry too scattered to judge",
    "tess_problem": "TESS light curve or template looks wrong (systematics, blending, bad sector)",
    "not_an_eb": "not an eclipsing binary (ellipsoidal, spots, pulsation, ...)",
    "interesting": "something worth a closer look (say what in notes)",
    "unsure": "cannot tell",
}
# labels that confirm each triage class (a class is a triage, not a diagnosis: for the problem
# classes any of several labels confirms it). Set from the first vetting round, Dec 8, 2026.
EXPECTED = {"consistent": {"good"},
            "deeper_in_gaia": {"diluted_in_tess"},
            "shallower_in_gaia": {"tess_problem", "off_target", "diluted_in_tess"},
            "off_target": {"off_target"},
            "phase_offset": {"ephemeris_wrong", "period_wrong", "interesting"},
            "ephemeris_unreliable": {"ephemeris_wrong", "period_wrong", "tess_problem", "off_target", "not_an_eb"},
            "tess_fold_bad": {"tess_problem", "ephemeris_wrong", "period_wrong", "not_an_eb", "off_target"},
            "not_covered": {"unsure"}}
VET_CLASSES = ("deeper_in_gaia", "shallower_in_gaia", "off_target", "phase_offset", "ephemeris_unreliable",
               "tess_fold_bad")


def make_queue(triage, classes=VET_CLASSES, n_controls=None, control_frac=0.15, per_class=None, seed=0):
    """Blind queue: EBs in `classes` (at most `per_class` each, random) plus random 'consistent'
    controls (n_controls, default control_frac of the flagged count, at least 20), shuffled."""
    rng = np.random.default_rng(seed)
    cls = np.asarray(triage["class"]).astype(str); eb = np.asarray(triage["eb_id"]).astype(str)
    picked = []
    for c in classes:
        idx = np.where(cls == c)[0]
        if per_class and len(idx) > per_class:
            idx = rng.choice(idx, per_class, replace=False)
        picked += list(idx)
    cons = np.where(cls == "consistent")[0]
    n_c = n_controls if n_controls is not None else max(20, int(round(control_frac * len(picked))))
    ctrl = list(rng.choice(cons, min(n_c, len(cons)), replace=False)) if len(cons) else []
    idx = np.array(picked + ctrl, int)
    rng.shuffle(idx)
    return Table({"position": np.arange(1, len(idx) + 1), "eb_id": eb[idx],
                  "is_control": np.isin(idx, ctrl), "auto_class": cls[idx]})


def vetting_page(queue, atlas_dir, out_html, vetter=""):
    """Write a self-contained local HTML page for labelling the queue's atlas pages.

    Open it in a browser from the folder it is written to (it loads the PNGs by relative path).
    Labels are kept in the browser while you work and exported with 'Download labels CSV';
    'Load labels CSV' resumes from a file. The auto class is not shown.
    """
    import os
    out_html = Path(out_html); out_html.parent.mkdir(parents=True, exist_ok=True)
    rel = os.path.relpath(Path(atlas_dir), out_html.parent)
    items = [{"eb": str(e), "img": f"{rel}/{e}.png".replace(os.sep, "/")} for e in queue["eb_id"]]
    html = _PAGE.replace("__ITEMS__", json.dumps(items)).replace("__LABELS__", json.dumps(LABELS)) \
                .replace("__VETTER__", json.dumps(vetter)).replace("__KEY__", json.dumps(f"ebatlas-vet-{out_html.stem}"))
    out_html.write_text(html)
    return out_html


def read_labels(paths):
    """All labels files -> one table, latest row per (eb_id, vetter)."""
    import csv
    cols = ("eb_id", "label", "confidence", "vetter", "date", "notes")
    rows = []
    for p in paths:
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                if r.get("eb_id"):
                    rows.append([str(r.get(c) or "") for c in cols])
    if not rows:
        return Table(names=cols, dtype=[str] * 6)
    t = Table(rows=rows, names=cols, dtype=[str] * 6)
    seen, keep = set(), []
    for i in range(len(t) - 1, -1, -1):
        k = (t["eb_id"][i], t["vetter"][i])
        if k not in seen:
            seen.add(k); keep.append(i)
    return t[sorted(keep)]


def vetting_summary(triage, labels):
    """Markdown: label counts, and auto class against human label (controls separately)."""
    by_cls = {str(e): str(c) for e, c in zip(triage["eb_id"], triage["class"])}
    lab = np.asarray(labels["label"]).astype(str)
    L = [f"# Vetting: {len(labels)} labels from {len(set(labels['vetter']))} vetter(s)", "", "## Labels", ""]
    for k in LABELS:
        n = int(np.sum(lab == k))
        if n:
            L.append(f"- {k}: {n}")
    unknown = sorted(set(lab) - set(LABELS))
    if unknown:
        L.append(f"- (not in the vocabulary: {', '.join(unknown)})")
    classes = sorted({by_cls.get(str(e), "?") for e in labels["eb_id"]})
    cols = [k for k in LABELS if np.any(lab == k)]
    L += ["", "## Auto class (rows) against vetted label (columns)", "",
          "| class | " + " | ".join(cols) + " | N | agrees | problem found |", "|---" * (len(cols) + 4) + "|"]
    for c in classes:
        m = np.array([by_cls.get(str(e), "?") == c for e in labels["eb_id"]])
        exp = EXPECTED.get(c)
        decided = m & (lab != "unsure")
        agree = f"{np.mean(np.isin(lab[decided], sorted(exp))):.0%}" if exp and decided.any() else "–"
        prob = f"{np.mean(lab[decided] != 'good'):.0%}" if decided.any() else "–"
        L.append(f"| {c} | " + " | ".join(str(int(np.sum(m & (lab == k)))) for k in cols)
                 + f" | {int(m.sum())} | {agree} | {prob} |")
    L += ["", "'agrees' = share of decided labels (not 'unsure') among those the class predicts (vetting.EXPECTED); "
          "'problem found' = share not labelled good. For 'consistent' (the controls) 'problem found' estimates how "
          "often the automatic triage misses a problem; for the problem classes it is the triage's hit rate.", ""]
    return "\n".join(L)


_PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>ebatlas vetting</title>
<style>
 body{font-family:system-ui,-apple-system,sans-serif;margin:0;color:#191919;background:#fff}
 header{display:flex;gap:16px;align-items:center;padding:10px 16px;border-bottom:1px solid #ddd;position:sticky;top:0;background:#fff}
 header b{font-size:18px} #prog{color:#666}
 main{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:16px;padding:16px}
 img{max-width:100%;border:1px solid #eee}
 .lab{display:block;width:100%;text-align:left;margin:3px 0;padding:6px 8px;border:1px solid #ccc;border-radius:6px;background:#fafafa;cursor:pointer;font-size:14px}
 .lab.on{background:#257de0;color:#fff;border-color:#257de0}
 .lab small{color:inherit;opacity:.75;display:block;font-size:11px}
 textarea,input{width:100%;box-sizing:border-box;font:inherit;padding:6px;border:1px solid #ccc;border-radius:6px}
 .row{display:flex;gap:6px;margin:8px 0} .row button{flex:1;padding:6px;border:1px solid #ccc;border-radius:6px;background:#fff;cursor:pointer}
 .conf button.on{background:#191919;color:#fff}
 .muted{color:#666;font-size:12px}
</style></head><body>
<header><b id="eb"></b><span id="prog"></span>
 <span style="margin-left:auto"></span>
 <label class="muted">vetter <input id="vetter" style="width:120px"></label>
 <button id="dl">Download labels CSV</button>
 <label class="muted">Load labels CSV <input type="file" id="ld" accept=".csv" style="width:180px"></label>
</header>
<main><div><img id="img" alt="atlas page"></div>
<aside>
 <div id="labels"></div>
 <div class="muted">confidence</div>
 <div class="row conf"><button data-c="1">1 low</button><button data-c="2">2</button><button data-c="3">3 sure</button></div>
 <textarea id="notes" rows="3" placeholder="notes (what you see, why)"></textarea>
 <div class="row"><button id="prev">← prev</button><button id="next">next →</button><button id="skip">next unlabelled</button></div>
 <p class="muted">Keys: 1–9, 0 pick a label · ← → move · Esc leaves the notes box · labels stay in this browser until you download them.</p>
</aside></main>
<script>
const ITEMS=__ITEMS__, LABELS=__LABELS__, KEY=__KEY__;
let st={}; try{st=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let vet=localStorage.getItem(KEY+"-vetter")||__VETTER__; let i=0;
const $=id=>document.getElementById(id); $("vetter").value=vet;
const names=Object.keys(LABELS);
$("labels").innerHTML=names.map((k,j)=>`<button class="lab" data-k="${k}"><b>${(j+1)%10} · ${k}</b><small>${LABELS[k]}</small></button>`).join("");
function save(){try{localStorage.setItem(KEY,JSON.stringify(st));localStorage.setItem(KEY+"-vetter",vet)}catch(e){}}
function cur(){const e=ITEMS[i].eb;return st[e]||(st[e]={label:"",confidence:"",notes:"",date:""})}
function show(){const it=ITEMS[i],s=st[it.eb]||{};$("eb").textContent=it.eb;$("img").src=it.img;
 const n=ITEMS.filter(x=>st[x.eb]&&st[x.eb].label).length;$("prog").textContent=`${i+1} / ${ITEMS.length} · ${n} labelled`;
 document.querySelectorAll(".lab").forEach(b=>b.classList.toggle("on",b.dataset.k===s.label));
 document.querySelectorAll(".conf button").forEach(b=>b.classList.toggle("on",b.dataset.c===String(s.confidence||"")));
 $("notes").value=s.notes||""}
function setLabel(k){const s=cur();s.label=k;s.date=new Date().toISOString().slice(0,10);if(!s.confidence)s.confidence="2";save();show()}
document.querySelectorAll(".lab").forEach(b=>b.onclick=()=>setLabel(b.dataset.k));
document.querySelectorAll(".conf button").forEach(b=>b.onclick=()=>{cur().confidence=b.dataset.c;save();show()});
$("notes").oninput=e=>{cur().notes=e.target.value;save()};
$("vetter").oninput=e=>{vet=e.target.value.trim();save()};
$("prev").onclick=()=>{i=Math.max(0,i-1);show()}; $("next").onclick=()=>{i=Math.min(ITEMS.length-1,i+1);show()};
$("skip").onclick=()=>{for(let j=1;j<=ITEMS.length;j++){const k=(i+j)%ITEMS.length;if(!(st[ITEMS[k].eb]&&st[ITEMS[k].eb].label)){i=k;break}}show()};
document.addEventListener("keydown",e=>{if(e.target.tagName==="TEXTAREA"||e.target.tagName==="INPUT"){if(e.key==="Escape")e.target.blur();return}
 if(e.key==="ArrowRight")$("next").click(); else if(e.key==="ArrowLeft")$("prev").click();
 else if(/^[0-9]$/.test(e.key)){const j=(Number(e.key)+9)%10;if(names[j])setLabel(names[j])}});
const q=v=>{v=String(v??"");return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
$("dl").onclick=()=>{if(!vet){alert("Enter your name in 'vetter' first.");return}
 const rows=[["eb_id","label","confidence","vetter","date","notes"]];
 ITEMS.forEach(it=>{const s=st[it.eb];if(s&&s.label)rows.push([it.eb,s.label,s.confidence,vet,s.date,s.notes])});
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([rows.map(r=>r.map(q).join(",")).join("\n")+"\n"],{type:"text/csv"}));
 a.download=`labels_${vet.replace(/[^A-Za-z0-9_-]/g,"_")}.csv`;a.click()};
function parseCSV(t){const out=[];let r=[],f="",qd=false;for(let k=0;k<t.length;k++){const c=t[k];
 if(qd){if(c==='"'){if(t[k+1]==='"'){f+='"';k++}else qd=false}else f+=c}
 else if(c==='"')qd=true; else if(c===","){r.push(f);f=""} else if(c==="\n"){r.push(f);out.push(r);r=[];f=""} else if(c!=="\r")f+=c}
 if(f||r.length){r.push(f);out.push(r)}return out}
$("ld").onchange=e=>{const fr=new FileReader();fr.onload=()=>{const rows=parseCSV(fr.result),h=rows.shift();
 const ix=n=>h.indexOf(n);rows.forEach(r=>{if(!r[ix("eb_id")])return;st[r[ix("eb_id")]]={label:r[ix("label")],confidence:r[ix("confidence")],notes:r[ix("notes")]||"",date:r[ix("date")]||""};
 if(r[ix("vetter")])vet=r[ix("vetter")]});$("vetter").value=vet;save();show()};fr.readAsText(e.target.files[0])};
show();
</script></body></html>
"""