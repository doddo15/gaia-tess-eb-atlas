#!/usr/bin/env bash
# Release day. Before running: confirm DR4_XMATCH (crossmatch.py) and DR4_DATALINK
# (dr4_photometry.py) against the published schema, then try --limit 10 first.
# Uses graded refit ephemerides (grades A/B; run scripts/07_grade_refit.py first), catalog ones elsewhere.
# TEBC by default (-> atlas_dr4/); another catalog with CATALOG=<name>, e.g.
#   CATALOG=tess_mms bash scripts/02_release_day.sh --limit 10     # -> atlas_tess_mms_dr4/
set -euo pipefail
NAME="${CATALOG:-tebc}"
if [[ "$NAME" == tebc ]]; then OUT=atlas_dr4/; else OUT="atlas_${NAME}_dr4/"; fi
ebatlas-build --name "$NAME" --release dr4 \
    --xmatch "data/${NAME}_dr3_xmatch.ecsv" --refit "data/${NAME}_refit_graded.csv" --out "$OUT" "$@"
