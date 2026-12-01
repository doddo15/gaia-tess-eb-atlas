#!/bin/bash
# Step 1: fill the TESS cache. Needs INTERNET: submit to a partition whose nodes can reach
# MAST (often called "transfer", "dtn" or "data"); ask your admins which one, or run the same
# python command on a login node inside tmux/screen if your cluster allows that.
#SBATCH --job-name=ebatlas-dl
#SBATCH --partition=CHANGE_ME            # a partition with internet access
#SBATCH --time=24:00:00                  # resumable: if it times out, just resubmit
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --output=logs/%x-%j.out

set -euo pipefail
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate ebatlas
cd "$SLURM_SUBMIT_DIR"
export MPLBACKEND=Agg OMP_NUM_THREADS=1

python scripts/04_refit_tebc.py data/TEBC.csv data/tebc_refit.csv \
    --download-only --workers 4 --tess-cache "${TESS_CACHE:-cache/tess}"
