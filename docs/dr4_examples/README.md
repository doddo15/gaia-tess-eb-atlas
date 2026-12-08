# DR4 atlas examples

Made Dec 07, 2026 with `scripts/export_examples.py` from an early atlas run (`ebatlas-build ... --cached-only`) on the 525 TEBC EBs whose DR4 epoch photometry had been downloaded so far. Counts will change as the full atlas fills in.

Each page: TESS light curve folded on the refit ephemeris with the Gaia DR4 epochs on top (row 1), zooms on the primary and secondary eclipse (row 2), and the Gaia photometry against time (row 3).

## Counts so far

```
EBs with DR4 epoch photometry in this atlas: 525
  reliable ephemeris (max phase sigma < 0.01): 479
  of those, primary eclipse clearly caught: 280 (58%)
  ... and the secondary too: 208
  no epoch even possibly in primary (>= 40 epochs): 24
  caught but not in Gaia DR4 vari_eclipsing_binary: 102
  caught, with in-eclipse transits Gaia flagged as outliers: 189
```

## Examples

| page | what it shows | grade | P (d) | Gaia epochs | in primary (secure) | primary depth S/N | max phase σ |
|---|---|---|---|---|---|---|---|
| [TIC138971570.01](caught__TIC138971570.01.png) | primary eclipse clearly caught | A | 1.5018 | 88 | 6 | 422.5 | 0.0067 |
| [TIC346541355.01](caught__TIC346541355.01.png) | primary eclipse clearly caught | A | 8.1612 | 59 | 3 | 404.0 | 0.0002 |
| [TIC158713903.01](both__TIC158713903.01.png) | both eclipses caught | A | 3.5943 | 167 | 11 | 226.4 | 0.0001 |
| [TIC150361911.01](both__TIC150361911.01.png) | both eclipses caught | A | 2.4939 | 74 | 3 | 134.6 | 0.0004 |
| [TIC124350360.01](missed__TIC124350360.01.png) | Gaia never landed in primary eclipse | A | 17.1163 | 136 | 0 | – | 0.0000 |
| [TIC13684720.01](missed__TIC13684720.01.png) | Gaia never landed in primary eclipse | A | 12.4380 | 108 | 0 | – | 0.0001 |
| [TIC139721086.01](not_in_gaia_eb__TIC139721086.01.png) | caught, but not in Gaia's EB table | A | 8.9737 | 86 | 4 | 166.2 | 0.0000 |
| [TIC160328766.01](not_in_gaia_eb__TIC160328766.01.png) | caught, but not in Gaia's EB table | A | 10.3176 | 112 | 4 | 162.6 | 0.0000 |
| [TIC11119600.01](outlier__TIC11119600.01.png) | Gaia flagged in-eclipse transits as outliers | A | 1.2212 | 100 | 23 | 185.1 | 0.0002 |
| [TIC106309554.01](outlier__TIC106309554.01.png) | Gaia flagged in-eclipse transits as outliers | A | 1.1031 | 184 | 47 | 42.4 | 0.0024 |

## Acknowledgements

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. It includes data collected by the TESS mission, funded by NASA's Science Mission Directorate. Ephemerides start from the TESS Eclipsing Binary Catalog (Prša et al. 2022), refit with all TESS sectors.
