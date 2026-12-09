# Sourced by every sbatch script: activate the environment the same way everywhere.
# Matches your other cluster project: conda via the miniconda3 module, logs in slurm_logs/.

module load miniconda3
source activate ebatlas            # created once with: conda env create -f environment.yml
                                   # (or the full path: /users/doddo/miniconda3/envs/ebatlas)

cd "$SLURM_SUBMIT_DIR"             # always submit from the repo root
mkdir -p slurm_logs runs

# Which catalog the jobs refit: tebc (default) or e.g. tess_mms. Set it when submitting:
#   CATALOG=tess_mms bash slurm/submit_all.sh       (sbatch passes the environment on)
export CATALOG="${CATALOG:-tebc}"

# Where the TESS light curves you copied over live (default: inside the repo, gitignored).
export TESS_CACHE="${TESS_CACHE:-cache/tess}"

# One BLAS thread per Python process: --workers already uses the allocated cores.
export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR="${TMPDIR:-/tmp}/mpl-${SLURM_JOB_ID:-local}-${SLURM_ARRAY_TASK_ID:-0}"
