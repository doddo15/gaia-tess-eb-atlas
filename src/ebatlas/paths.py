"""Where every catalog's files live: one layout for all catalogs, picked with `--name`.

Layout (since Dec 2026; scripts/migrate_layout.py moves files from the old TEBC-centred names):

    data/<name>/catalog...           the catalog export (TEBC: catalog.csv; M&Ms: catalog/ with Tables 1-3)
    data/<name>/dr3_xmatch.ecsv      01      data/<name>/dr4_xmatch.ecsv   06 / prefetch_dr4
    data/<name>/refit.csv            04/05   (+ refit_timings.csv, refit_sectors.csv, refit_summary.png)
    data/<name>/refit_graded.csv     07      data/<name>/dr3_properties.ecsv   09
    data/<name>/dr4_<table>.ecsv     11 (Gaia orbit solutions for this catalog's sources)
    data/<name>/dr4_targets.csv      export_dr4_targets
    atlas/<name>/                    02 / ebatlas-build: pages, summary.csv, triage/, orbits/, rv/
    runs/<name>/                     refit_diagnostics/, refit_oc/, verify_dr3/, dr4_prelim/, vetting/
    vetting/<name>/                  labels_<vetter>.csv and vetting_report.md (committed)

Shared by every catalog (keyed by TIC or Gaia ID): cache/tess/, cache/dr3_epoch_photometry/,
cache/dr4_epoch_photometry/, cache/dr4_epoch_rvs/, data/dr3_noise_curve.ecsv.

Adding a catalog: a reader in catalogs.READERS and one entry in CATALOGS below.

    from ebatlas.paths import catalog_paths
    catalog_paths("tess_mms").refit_graded        # 'data/tess_mms/refit_graded.csv'

In a script:

    ap = argparse.ArgumentParser(); ap.add_argument("--refit", default=None)
    add_name_argument(ap)
    a = ap.parse_args()
    fill_defaults(a, refit="refit_graded")    # a.refit = catalog_paths(a.name).refit_graded if not given

From a shell script:  python -m ebatlas.paths tess_mms atlas_dir     # prints atlas/tess_mms
"""
from __future__ import annotations

from dataclasses import dataclass, fields

# name -> what the pipeline needs to know about the catalog. `input` is relative to data/<name>/.
CATALOGS = {
    "tebc": dict(input="catalog.csv", title="TESS Eclipsing Binary Catalog (Prša et al. 2022)",
                 morphology=True),
    "tess_mms": dict(input="catalog", title="TESS M&M eclipsing binaries (Oddo et al. 2026, ApJ 996, 82)",
                     morphology=False),
}
CATALOG_INPUTS = {n: f"data/{n}/{c['input']}" for n, c in CATALOGS.items()}
CATALOG_NAMES = tuple(CATALOGS)

SHARED = dict(tess_cache="cache/tess", dr3_epoch_cache="cache/dr3_epoch_photometry",
              dr4_epoch_cache="cache/dr4_epoch_photometry", rv_cache="cache/dr4_epoch_rvs",
              noise_curve="data/dr3_noise_curve.ecsv")


@dataclass(frozen=True)
class CatalogPaths:
    name: str
    title: str
    has_morphology: bool    # catalog gives a morphology coefficient (TEBC yes, M&Ms no)
    data_dir: str           # data/<name>
    catalog: str            # catalog export (file or folder)
    dr3_xmatch: str         # 01 stage-1 TIC -> DR3
    dr4_xmatch: str         # 06 step 1 / prefetch_dr4: DR3 -> DR4
    refit: str              # 04/05 merged refit
    refit_timings: str
    refit_sectors: str
    refit_summary: str
    refit_graded: str       # 07
    dr3_properties: str     # 09 (first run)
    orbit_cache_dir: str    # 11: <dir>/<prefix><table>.ecsv
    orbit_cache_prefix: str
    dr4_targets: str        # export_dr4_targets
    atlas_dir: str          # 02 / ebatlas-build --release dr4: atlas/<name>
    atlas_dr4_dir: str      # same as atlas_dir (old field name, kept for scripts that use it)
    runs_dir: str           # runs/<name>
    diagnostics_dir: str    # 08
    diagnostics: str
    refit_oc_dir: str       # 04: per-EB O-C figures
    verify_dr3_dir: str     # 03
    dr4_prelim_dir: str     # 06
    vetting_queue_dir: str  # 10 queue (not committed)
    vetting_dir: str        # 10 labels and report (committed)


def catalog_paths(name="tebc"):
    """Default files for catalog `name` (see CATALOGS)."""
    if name not in CATALOGS:
        raise ValueError(f"unknown catalog {name!r}; known: {', '.join(CATALOG_NAMES)}")
    c, d, r, at = CATALOGS[name], f"data/{name}", f"runs/{name}", f"atlas/{name}"
    return CatalogPaths(
        name=name, title=c["title"], has_morphology=c["morphology"], data_dir=d, catalog=CATALOG_INPUTS[name],
        dr3_xmatch=f"{d}/dr3_xmatch.ecsv", dr4_xmatch=f"{d}/dr4_xmatch.ecsv",
        refit=f"{d}/refit.csv", refit_timings=f"{d}/refit_timings.csv", refit_sectors=f"{d}/refit_sectors.csv",
        refit_summary=f"{d}/refit_summary.png", refit_graded=f"{d}/refit_graded.csv",
        dr3_properties=f"{d}/dr3_properties.ecsv", orbit_cache_dir=d, orbit_cache_prefix="dr4_",
        dr4_targets=f"{d}/dr4_targets.csv", atlas_dir=at, atlas_dr4_dir=at, runs_dir=r,
        diagnostics_dir=f"{r}/refit_diagnostics", diagnostics=f"{r}/refit_diagnostics/refit_diagnostics.csv",
        refit_oc_dir=f"{r}/refit_oc", verify_dr3_dir=f"{r}/verify_dr3", dr4_prelim_dir=f"{r}/dr4_prelim",
        vetting_queue_dir=f"{r}/vetting", vetting_dir=f"vetting/{name}",
    )


def add_name_argument(parser):
    """Add --name (default tebc) to an argparse parser."""
    parser.add_argument("--name", default="tebc", choices=CATALOG_NAMES,
                        help="catalog; sets the default input and output files (data/<name>/, atlas/<name>/, "
                             "runs/<name>/; see src/ebatlas/paths.py). Paths given explicitly override these.")
    return parser


def fill_defaults(args, **fields_):
    """For each attr=field, set args.<attr> to catalog_paths(args.name).<field> (or a SHARED path)
    if it is None. Returns the CatalogPaths."""
    p = catalog_paths(args.name)
    for attr, field in fields_.items():
        if getattr(args, attr, None) is None:
            setattr(args, attr, SHARED[field] if field in SHARED else getattr(p, field))
    return p


def main(argv=None):
    """python -m ebatlas.paths <name> [field]: print one path (for shell scripts) or all of them."""
    import sys
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] not in CATALOGS:
        raise SystemExit(f"usage: python -m ebatlas.paths <{'|'.join(CATALOG_NAMES)}> [field]")
    p = catalog_paths(argv[0])
    if len(argv) > 1:
        if argv[1] in SHARED:
            print(SHARED[argv[1]])
        elif argv[1] in {f.name for f in fields(p)}:
            print(getattr(p, argv[1]))
        else:
            raise SystemExit(f"unknown field {argv[1]!r}")
    else:
        for f in fields(p):
            print(f"{f.name:20s} {getattr(p, f.name)}")


if __name__ == "__main__":
    main()
