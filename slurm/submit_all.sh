#!/bin/bash
# Submit the refit array, then the merge (which starts when the array ENDS, even if some
# shards failed: the merge reports what is missing). Run from the repo root:
#   bash slurm/submit_all.sh             # cache already copied to the cluster (your plan)
#   bash slurm/submit_all.sh --with-dl   # download on the cluster first (optional)
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
mkdir -p slurm_logs                       # SLURM cannot write logs into a folder that does not exist

cache="${TESS_CACHE:-cache/tess}"
n_npz=$(find "$cache" -maxdepth 1 -name 'TIC*.npz' 2>/dev/null | wc -l)
n_none=$(find "$cache" -maxdepth 1 -name 'TIC*.none' 2>/dev/null | wc -l)
echo "TESS cache ${cache}: ${n_npz} targets with data, ${n_none} with no TESS data"
[[ -f data/TEBC.csv ]] || { echo "ERROR: data/TEBC.csv missing (it is gitignored: copy it over)"; exit 1; }

dep=""
if [[ "${1:-}" == "--with-dl" ]]; then
  dl=$(sbatch --parsable slurm/download.sbatch); echo "download job ${dl}"
  dep="--dependency=afterany:${dl}"
elif (( n_npz == 0 )); then
  echo "ERROR: the cache is empty. Copy it over first, or use --with-dl."; exit 1
fi
arr=$(sbatch --parsable $dep slurm/refit_array.sbatch); arr="${arr%%;*}"; echo "refit array job ${arr}"
mrg=$(sbatch --parsable --dependency=afterany:${arr} slurm/merge.sbatch); echo "merge job ${mrg%%;*}"
echo "watch:   squeue -u \$USER"
echo "details: sacct -j ${arr} --format=JobID,State,Elapsed,MaxRSS"
