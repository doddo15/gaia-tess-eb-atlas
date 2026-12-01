#!/bin/bash
# OPTIONAL: download on the cluster instead of locally (your plan is to download locally and
# copy the cache over, so this is normally not used). Compute nodes can reach MAST here.
#SBATCH --job-name=ebatlas-dl
#SBATCH --output=slurm_logs/ebatlas_dl_%j.out
#SBATCH --error=slurm_logs/ebatlas_dl_%j.err
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=24:00:00

set -o pipefail
source slurm/_env.sh
python -u scripts/04_refit_tebc.py data/TEBC.csv data/tebc_refit.csv \
    --download-only --workers 4 --tess-cache "$TESS_CACHE"
