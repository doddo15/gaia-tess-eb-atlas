#!/usr/bin/env bash
# Release day. Before running: confirm DR4_XMATCH (crossmatch.py) and DR4_DATALINK
# (dr4_photometry.py) against the published schema, then try --limit 10 first.
# Uses graded refit ephemerides (grades A/B; run scripts/07_grade_refit.py first), catalog ones elsewhere.
set -euo pipefail
ebatlas-build data/TEBC.csv --catalog tebc --release dr4 \
    --xmatch data/tebc_dr3_xmatch.ecsv --refit data/tebc_refit_graded.csv --out atlas_dr4/ "$@"
