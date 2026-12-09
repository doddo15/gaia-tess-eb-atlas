#!/usr/bin/env bash
# Release day. Before running: confirm DR4_XMATCH (crossmatch.py) and DR4_DATALINK
# (dr4_photometry.py) against the published schema, then try --limit 10 first.
# Uses graded refit ephemerides (grades A/B; run scripts/07_grade_refit.py first), catalog ones elsewhere.
# TEBC by default (-> atlas/tebc/); another catalog with CATALOG=<name>, e.g.
#   CATALOG=tess_mms bash scripts/02_release_day.sh --limit 10     # -> atlas/tess_mms/
# File names come from src/ebatlas/paths.py.
set -euo pipefail
NAME="${CATALOG:-tebc}"
path() { python -m ebatlas.paths "$NAME" "$1"; }
ebatlas-build --name "$NAME" --release dr4 \
    --xmatch "$(path dr3_xmatch)" --refit "$(path refit_graded)" --out "$(path atlas_dir)" "$@"
