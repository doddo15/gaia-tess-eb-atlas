"""Look at triaged atlas pages by eye and keep track of the verdicts.

    python scripts/10_vetting.py queue                     # TEBC: atlas/tebc -> runs/tebc/vetting/
    python scripts/10_vetting.py queue --per-class 40 --controls 40
    python scripts/10_vetting.py summary                   # merge vetting/tebc/labels_*.csv
    python scripts/10_vetting.py queue --name tess_mms     # another catalog

queue: from <atlas>/triage/triage.csv (scripts/09), a blind, shuffled queue of the classes worth a
look plus random 'consistent' controls (runs/<name>/vetting/queue.csv, which also records the auto class),
and runs/<name>/vetting/vetting.html. Open the page in a browser, label with buttons or keys 1-9/0,
then 'Download labels CSV' and save it as vetting/labels_<your name>.csv (commit that file; it
holds only IDs and labels). 'Load labels CSV' resumes.
summary: merges every vetting/labels_*.csv, compares labels with the triage classes, writes
vetting/vetting_report.md. Label vocabulary and scheme: src/ebatlas/vetting.py.
"""
import argparse
from pathlib import Path

from astropy.table import Table

from ebatlas.paths import add_name_argument, fill_defaults
from ebatlas.vetting import VET_CLASSES, make_queue, read_labels, vetting_page, vetting_summary

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("action", choices=["queue", "summary"])
ap.add_argument("atlas", nargs="?", help="atlas folder (pages and triage/triage.csv; default atlas/<name>)")
ap.add_argument("--triage", help="default <atlas>/triage/triage.csv")
ap.add_argument("--classes", default=",".join(VET_CLASSES))
ap.add_argument("--per-class", type=int, help="at most this many per class (random)")
ap.add_argument("--controls", type=int, help="random 'consistent' controls (default 15%% of the rest, >= 20)")
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--vetter", default="")
ap.add_argument("--queue-dir", default=None, help="default runs/<name>/vetting")
ap.add_argument("--labels-dir", default=None, help="default vetting/<name> (committed)")
add_name_argument(ap)
a = ap.parse_args()
fill_defaults(a, atlas="atlas_dir", queue_dir="vetting_queue_dir", labels_dir="vetting_dir")

atlas = Path(a.atlas)
tri = Table.read(a.triage or atlas / "triage" / "triage.csv", format="ascii.csv")
if a.action == "queue":
    q = make_queue(tri, classes=tuple(c.strip() for c in a.classes.split(",") if c.strip()),
                   n_controls=a.controls, per_class=a.per_class, seed=a.seed)
    d = Path(a.queue_dir); d.mkdir(parents=True, exist_ok=True)
    q.write(d / "queue.csv", format="ascii.csv", overwrite=True)
    page = vetting_page(q, atlas, d / "vetting.html", vetter=a.vetter)
    Path(a.labels_dir).mkdir(parents=True, exist_ok=True)
    print(f"{len(q)} pages queued ({int(q['is_control'].sum())} controls) -> {page}")
    print(f"open it in a browser; save the downloaded CSV as {a.labels_dir}/labels_<name>.csv")
else:
    files = sorted(Path(a.labels_dir).glob("labels_*.csv"))
    if not files:
        raise SystemExit(f"no {a.labels_dir}/labels_*.csv yet")
    text = vetting_summary(tri, read_labels(files))
    (Path(a.labels_dir) / "vetting_report.md").write_text(text)
    print(text)