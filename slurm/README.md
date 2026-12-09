# Refitting all TEBC ephemerides on the cluster

Downloads happen on your desktop; the cluster only refits from the copied cache (offline).
The commands below are for TEBC. For another catalog, add `--name <catalog>` to the Python
commands and submit with `CATALOG=<catalog> bash slurm/submit_all.sh` (e.g. `tess_mms`: copy
`data/tess_mms/` over instead of `data/TEBC.csv`; results come back as `data/tess_mms_refit*`).

| Step | Where | Command |
|---|---|---|
| 1. Download TESS light curves (resumable) | desktop | `python scripts/04_refit_tebc.py data/TEBC.csv data/tebc_refit.csv --download-only --workers 4` |
| 2. Check the cache is complete | desktop | `python scripts/check_tess_cache.py data/TEBC.csv cache/tess` |
| 3. Copy cache + catalog to the cluster | desktop | `rsync -av --partial cache/tess/ <cluster>:<repo>/cache/tess/` and `rsync -av data/TEBC.csv <cluster>:<repo>/data/` |
| 4. Submit refit array + merge | cluster | `bash slurm/submit_all.sh` |
| 5. Copy results home | desktop | `rsync -av <cluster>:<repo>/data/tebc_refit* data/` |

Logs go to `slurm_logs/`. Environment activation lives in `slurm/_env.sh` (miniconda3 module +
`source activate ebatlas`). If the merge reports `not_downloaded` or `error` rows: repeat steps
1-3 (only missing targets download, only new files copy), then `bash slurm/submit_all.sh` again;
finished EBs are skipped. `download.sbatch` is an optional alternative to step 1.
