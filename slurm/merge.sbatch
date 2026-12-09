#!/bin/bash
# Merge the shard outputs into data/<catalog>/refit.csv (+ refit_timings, refit_sectors, refit_summary.png).
#SBATCH --job-name=ebatlas-merge
#SBATCH --output=slurm_logs/ebatlas_merge_%j.out
#SBATCH --error=slurm_logs/ebatlas_merge_%j.err
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=00:30:00

set -o pipefail
source slurm/_env.sh
python -u scripts/05_merge_refit.py --name "$CATALOG"
