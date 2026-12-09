# Refitting a catalog's ephemerides on the cluster

Downloads happen on your desktop; the cluster only refits from the copied cache (offline).
The commands below are for TEBC. For another catalog, add `--name <catalog>` to the Python
commands and submit with `CATALOG=<catalog> bash slurm/submit_all.sh`. Every catalog's files
live in `data/<catalog>/` (see `src/ebatlas/paths.py`), so the same rsync lines work with the name swapped.

| Step | Where | Command |
|---|---|---|
| 1. Download TESS light curves (resumable) | desktop | `python scripts/04_refit.py --download-only --workers 4` |
| 2. Check the cache is complete | desktop | `python scripts/check_tess_cache.py` |
| 3. Copy cache + catalog to the cluster | desktop | `rsync -av --partial cache/tess/ <cluster>:<repo>/cache/tess/` and `rsync -av data/tebc/ <cluster>:<repo>/data/tebc/` |
| 4. Submit refit array + merge | cluster | `bash slurm/submit_all.sh` |
| 5. Copy results home | desktop | `rsync -av <cluster>:<repo>/data/tebc/refit* data/tebc/` |

Logs go to `slurm_logs/`. Environment activation lives in `slurm/_env.sh` (miniconda3 module +
`source activate ebatlas`). If the merge reports `not_downloaded` or `error` rows: repeat steps
1-3 (only missing targets download, only new files copy), then `bash slurm/submit_all.sh` again;
finished EBs are skipped. `download.sbatch` is an optional alternative to step 1.
