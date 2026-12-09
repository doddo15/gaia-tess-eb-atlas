"""Download a few DataLink products and show their real layout (needs network).

    python scripts/inspect_datalink.py --xmatch data/tebc/dr3_xmatch.ecsv
    python scripts/inspect_datalink.py --ids 1234567890123 --release "Gaia DR3" --type EPOCH_PHOTOMETRY
    python scripts/inspect_datalink.py --zip data/datalink_samples/datalink_output_*.zip   # offline

For each data structure it saves the archive's raw zip under data/datalink_samples/,
prints every table's columns, and tries the ebatlas reader on it. Paste the output
(or send one zip) when a format changes. A dropped connection is retried (--retries, with
growing pauses). --zip describes zips already downloaded, with no network: every file's
columns, and for VOTables the declared FIELDs straight from the XML, so a file astropy refuses
to parse is still described.
"""
import argparse
import io
import os
import re
import time
import zipfile
from pathlib import Path

import numpy as np
from astropy.table import Table

from ebatlas import datalink
from ebatlas.gaia_epochs import parse_dr3_result

ap = argparse.ArgumentParser()
ap.add_argument("--ids", nargs="*", type=int, default=None)
ap.add_argument("--xmatch", default=None, help="take 2 DR3 IDs with epoch photometry from the stage-1 file")
ap.add_argument("--dr4-xmatch", default=None,
                help="take 2 DR4 IDs with epoch photometry from data/tebc/dr4_xmatch.ecsv (use with --release 'Gaia DR4')")
ap.add_argument("--release", default="Gaia DR3"); ap.add_argument("--type", default="EPOCH_PHOTOMETRY")
ap.add_argument("--out", default="data/datalink_samples")
ap.add_argument("--retries", type=int, default=3, help="attempts per data structure on dropped connections")
ap.add_argument("--zip", nargs="*", help="describe these downloaded zips instead of querying")
a = ap.parse_args()


def show_table(key, t):
    print(f"-- {key}: {len(t)} rows")
    for c in t.colnames:
        v = t[c][0] if len(t) else None
        shape = np.shape(v) if v is not None else ()
        unit = f" [{t[c].unit}]" if getattr(t[c], "unit", None) else ""
        print(f"   {c:32s} {str(t[c].dtype):10s} first={str(v)[:60]!r}{'  shape=' + str(shape) if shape else ''}{unit}")


def describe_zip(path):
    print(f"\n===== {path} =====")
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            data = z.read(name)
            low = name.lower()
            if low.endswith((".xml", ".vot", ".votable")):
                text = data.decode("utf-8", "replace")
                fields = re.findall(r"<FIELD\b([^>]*)>", text)
                print(f"-- {name}: {len(fields)} FIELDs declared, {text.count('<TR>')} TABLEDATA rows")
                for f in fields:
                    at = dict(re.findall(r'(\w+)="([^"]*)"', f))
                    print(f"   {at.get('name', '?'):32s} {at.get('datatype', ''):8s} arraysize={at.get('arraysize', '-'):6s} "
                          f"unit={at.get('unit', '-')}")
                try:
                    from astropy.io.votable import parse
                    for i, vt in enumerate(parse(io.BytesIO(data)).iter_tables()):
                        show_table(f"{name} [table {i}, astropy]", vt.to_table())
                except Exception as exc:
                    print(f"   astropy cannot parse it: {str(exc).splitlines()[0][:160]}")
            elif low.endswith((".fits", ".fit", ".fits.gz")):
                show_table(name, Table.read(io.BytesIO(data), format="fits"))
            elif low.endswith((".csv", ".ecsv")):
                show_table(name, Table.read(data.decode(), format="ascii.ecsv" if low.endswith(".ecsv") else "ascii.csv"))
            else:
                print(f"-- {name}: {len(data)} bytes (not a table format I know)")


if a.zip:
    for z in a.zip:
        describe_zip(z)
    raise SystemExit

ids = a.ids
if not ids and a.dr4_xmatch:
    x4 = Table.read(a.dr4_xmatch)
    ok = np.array([str(v).lower() in ("true", "1") for v in x4["has_epoch_photometry"]])
    ids = [int(x) for x in x4["dr4_source_id"][ok][:2]]
if not ids:
    xm = Table.read(a.xmatch)
    ok = np.array([str(v).lower() in ("true", "1") for v in xm["dr3_has_epoch_photometry"]]) & (xm["dr3_source_id"] > 0)
    ids = [int(x) for x in xm["dr3_source_id"][ok][:2]]
print("source ids:", ids)

out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
here = os.getcwd()
for structure in datalink.STRUCTURES:
    print(f"\n===== {a.release} {a.type} {structure} =====")
    from astroquery.gaia import Gaia
    res = None
    for attempt in range(a.retries):
        os.chdir(out)
        try:
            res = Gaia.load_data(ids=ids, data_release=a.release, retrieval_type=a.type, data_structure=structure,
                                 format="votable", valid_data=False, dump_to_file=True, overwrite_output_file=True)
            break
        except Exception as exc:
            msg = str(exc).splitlines()[:2]
            transient = re.search(r"closed connection|reset|timed? ?out|\b5\d\d\b|429|RemoteDisconnected", str(exc), re.I)
            if not transient or attempt == a.retries - 1:
                print("REFUSED:", msg); break
            print(f"   dropped ({msg[0][:80]}); retry {attempt + 1}/{a.retries - 1} in {20 * (attempt + 1)} s")
            time.sleep(20 * (attempt + 1))
        finally:
            os.chdir(here)
    if res is None:
        continue
    if isinstance(res, tuple):                     # astroquery >= 0.4.12 with dump_to_file: (tables, zip path)
        res, zpath = res
        print(f"   zip: {zpath}")
    if not res:
        print("   (no tables returned: no such product for these IDs?)")
    for key, t in datalink.iter_tables(res):
        show_table(key, t)
    if a.type == "EPOCH_PHOTOMETRY" and "DR4" in a.release:
        from ebatlas.dr4_photometry import standardize_dr4
        try:
            for key, t in datalink.iter_tables(res):
                for sid, sub in datalink.split_by_source(t, key).items():
                    std = standardize_dr4(sub)
                    print(f"   ebatlas DR4 reader OK: {sid}: {len(std)} rows, bands {sorted(set(std['band']))}, "
                          f"{int(std['rejected'].sum())} rejected")
        except Exception as exc:
            print("   ebatlas DR4 reader FAILED:", exc)
    if a.type == "EPOCH_PHOTOMETRY" and "DR3" in a.release:
        try:
            parsed = parse_dr3_result(res)
            for sid, std in parsed.items():
                print(f"   ebatlas reader OK: {sid}: {len(std)} rows, bands {sorted(set(std['band']))}")
        except Exception as exc:
            print("   ebatlas reader FAILED:", exc)
print(f"\nraw zips saved in {out}/")