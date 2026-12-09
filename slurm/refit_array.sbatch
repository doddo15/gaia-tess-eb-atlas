#!/bin/bash
# Refit every catalog ephemeris (TEBC unless CATALOG is set) from the TESS cache, offline.
# One array task per shard; NSHARDS must equal the number of array tasks (0..NSHARDS-1).
#SBATCH --job-name=ebatlas-refit
#SBATCH --output=slurm_logs/ebatlas_refit_%A_%a.out
#SBATCH --error=slurm_logs/ebatlas_refit_%A_%a.err
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
# 50 shards (~92 EBs each), at most 25 running at once
#SBATCH --array=0-49%25
# Measured on your desktop: mean ~50 s per EB including downloads, so ~20 min per shard on
# 4 cores; 2 h leaves room for continuous-viewing-zone targets (up to ~17 min each).
#SBATCH --time=02:00:00

set -o pipefail   # not -u: conda's activation scripts use unset variables
NSHARDS=50
source slurm/_env.sh
echo "Array ${SLURM_ARRAY_JOB_ID} task ${SLURM_ARRAY_TASK_ID} on $(hostname), catalog ${CATALOG}, cache ${TESS_CACHE}"
if [[ "$CATALOG" == tebc ]]; then OC=runs/refit_oc/; else OC="runs/${CATALOG}_refit_oc/"; fi
python -u scripts/04_refit_tebc.py --name "$CATALOG" \
    --offline --workers "$SLURM_CPUS_PER_TASK" --tess-cache "$TESS_CACHE" \
    --shard "$SLURM_ARRAY_TASK_ID" --nshards "$NSHARDS" --oc-dir "$OC"
