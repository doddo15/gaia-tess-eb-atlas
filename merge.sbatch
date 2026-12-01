#!/bin/bash
# Step 3: merge the shards (quick; can also be run interactively). Submit with
#   sbatch --dependency=afterany:<array job id> slurm/merge.sbatch
#SBATCH --job-name=ebatlas-merge
#SBATCH --partition=CHANGE_ME
#SBATCH --time=00:30:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --output=logs/%x-%j.out

set -euo pipefail
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate ebatlas
cd "$SLURM_SUBMIT_DIR"
export MPLBACKEND=Agg
python scripts/05_merge_refit.py data/tebc_refit.csv
