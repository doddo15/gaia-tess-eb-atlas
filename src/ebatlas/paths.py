"""Default file names per catalog, so every script runs on any catalog with `--name`.

TEBC keeps the names it has always had (data/TEBC.csv, data/tebc_refit.csv, atlas_dr4/, ...).
Another catalog gets the same files with its own prefix (data/tess_mms_refit.csv,
atlas_tess_mms_dr4/, ...). Paths given on the command line still win over these defaults.

    from ebatlas.paths import catalog_paths
    p = catalog_paths("tess_mms")
    p.catalog          # data/tess_mms   (folder holding the three published tables)
    p.refit_graded     # data/tess_mms_refit_graded.csv

In a script:

    ap = argparse.ArgumentParser(); ap.add_argument("--refit", default=None)
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, refit="refit_graded")    # a.refit = catalog_paths(a.name).refit_graded if not given
"""
from __future__ import annotations

from dataclasses import dataclass

# catalog name -> input file (or folder) under data/. Names match catalogs.READERS.
CATALOG_INPUTS = {
    "tebc": "data/TEBC.csv",          # Prsa et al. 2022 export
    "tess_mms": "data/tess_mms",      # Oddo et al. 2026 (ApJ 996, 82): folder with Tables 1-3
}
CATALOG_NAMES = tuple(CATALOG_INPUTS)


@dataclass(frozen=True)
class CatalogPaths:
    name: str
    catalog: str            # catalog export (file or folder)
    dr3_xmatch: str         # 01 stage-1 TIC -> DR3
    dr4_xmatch: str         # 06 step 1 / prefetch_dr4: DR3 -> DR4
    refit: str              # 04/05 merged refit (timings and sectors sit next to it)
    refit_timings: str
    refit_sectors: str
    refit_graded: str       # 07
    dr3_properties: str     # 09 (first run)
    diagnostics_dir: str    # 08
    diagnostics: str
    verify_dr3_dir: str     # 03
    dr4_prelim_dir: str     # 06
    atlas_dr4_dir: str      # 02 / ebatlas-build --release dr4
    dr4_targets: str        # export_dr4_targets.py
    orbit_cache_prefix: str  # 11: <cache-dir>/<prefix><table>.ecsv (the cache holds one catalog's sources)


def catalog_paths(name="tebc"):
    """Default files for catalog `name` (see CATALOG_INPUTS)."""
    if name not in CATALOG_INPUTS:
        raise ValueError(f"unknown catalog {name!r}; known: {', '.join(CATALOG_NAMES)}")
    tebc = name == "tebc"
    runs = "runs/" if tebc else f"runs/{name}_"
    return CatalogPaths(
        name=name, catalog=CATALOG_INPUTS[name],
        dr3_xmatch=f"data/{name}_dr3_xmatch.ecsv", dr4_xmatch=f"data/{name}_dr4_xmatch.ecsv",
        refit=f"data/{name}_refit.csv", refit_timings=f"data/{name}_refit_timings.csv",
        refit_sectors=f"data/{name}_refit_sectors.csv", refit_graded=f"data/{name}_refit_graded.csv",
        dr3_properties=f"data/{name}_dr3_properties.ecsv",
        diagnostics_dir=f"{runs}refit_diagnostics", diagnostics=f"{runs}refit_diagnostics/refit_diagnostics.csv",
        verify_dr3_dir="verify_dr3" if tebc else f"verify_dr3_{name}",
        dr4_prelim_dir=f"{runs}dr4_prelim",
        atlas_dr4_dir="atlas_dr4" if tebc else f"atlas_{name}_dr4",
        dr4_targets="dr4_targets.csv" if tebc else f"dr4_targets_{name}.csv",
        orbit_cache_prefix="dr4_" if tebc else f"{name}_dr4_",
    )


def add_name_argument(parser):
    """Add --name (default tebc) to an argparse parser."""
    parser.add_argument("--name", default="tebc", choices=CATALOG_NAMES,
                        help="catalog; sets the default input and output files (tebc: data/TEBC.csv, "
                             "data/tebc_*; tess_mms: data/tess_mms/, data/tess_mms_*). Paths given "
                             "explicitly override these.")
    return parser


def fill_defaults(args, **fields):
    """For each attr=field, set args.<attr> to catalog_paths(args.name).<field> if it is None.
    Returns the CatalogPaths."""
    p = catalog_paths(args.name)
    for attr, field in fields.items():
        if getattr(args, attr, None) is None:
            setattr(args, attr, getattr(p, field))
    return p
