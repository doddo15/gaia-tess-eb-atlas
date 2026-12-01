#!/bin/bash
# Step 2: refit from the cache on compute nodes (no internet needed). One array task per shard;
# NSHARDS must equal the number of array tasks (0..NSHARDS-1).
#SBATCH --job-name=ebatlas-refit
#SBATCH --partition=CHANGE_ME
#SBATCH --array=0-49%25                  # 50 shards, at most 25 running at once
#SBATCH --time=04:00:00                  # ~90 EBs per task; resumable if it times out
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --output=logs/%x-%A_%a.out

set -euo pipefail
NSHARDS=50
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate ebatlas
cd "$SLURM_SUBMIT_DIR"
# one BLAS thread per process: --workers already uses the allocated cores
export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR="${TMPDIR:-/tmp}/mpl-$SLURM_JOB_ID-$SLURM_ARRAY_TASK_ID"

python scripts/04_refit_tebc.py data/TEBC.csv data/tebc_refit.csv \
    --offline --workers "$SLURM_CPUS_PER_TASK" --tess-cache "${TESS_CACHE:-cache/tess}" \
    --shard "$SLURM_ARRAY_TASK_ID" --nshards "$NSHARDS" --oc-dir runs/refit_oc/
