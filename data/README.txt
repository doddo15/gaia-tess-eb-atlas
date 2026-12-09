data/ is not in git. Layout (src/ebatlas/paths.py):
  data/<catalog>/catalog.csv (or catalog/ for catalogs published as several tables), then every
  table derived from it: dr3_xmatch.ecsv, dr4_xmatch.ecsv, refit*.csv, refit_graded.csv,
  dr3_properties.ecsv, dr4_<orbit table>.ecsv, dr4_targets.csv
  data/dr3_noise_curve.ecsv is shared by all catalogs.
Catalog exports: TEBC (Prsa et al. 2022) -> data/tebc/catalog.csv;
TESS M&Ms (Oddo et al. 2026, ApJ 996, 82; Tables 1-3, Table 1 from the erratum) -> data/tess_mms/catalog/.
`python scripts/check_data.py` lists what is here; scripts/migrate_layout.py moves files from the old names.
