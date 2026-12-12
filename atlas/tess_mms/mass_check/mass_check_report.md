# Gaia DR4 orbit masses against the tess_mms catalog's masses

Catalog masses: the catalog's m1, m2; fractional error 0.1 where none is given.
Inclinations: Gaia's eclipsing solution, else the eclipse prior (cos i uniform below (R1+R2)/a). Ratios are Gaia / catalog; scatter is 1.4826 × MAD of ln ratio; 'scatter Gaia σ leaves' is √(scatter² − median Gaia σ²), what the catalog masses (or errors Gaia underestimates) must supply.

## From catalog to usable SB2 orbits

| step | EBs |
|---|---|
| catalog EBs | 1291 |
| with a DR4 source | 1260 |
| ... and catalog masses | 1260 |
| DR4 has_all_source_rvs_rv | 1256 |
| DR4 has_all_source_rvs_vbroad | 33 |
| DR4 has_rvs | 1256 |
| DR4 has_epoch_rv | 1257 |
| DR4 has_epoch_rvs | 1257 |
| in nss_two_body_orbit (cross-match) | 204 |
| in rvs_two_body_orbit (cross-match) | 2 |
| with a Gaia solution that has a K (either table) | 7 |
| with a double-lined solution | 0 |
| with a usable double-lined solution | 0 |

- TESS periods: catalog (no graded refit yet)
- hosts: no triage yet, every host 'unknown'
- nss_two_body_orbit: cache data/tess_mms/dr4_nss_two_body_orbit.ecsv
- rvs_two_body_orbit: cache data/tess_mms/dr4_rvs_two_body_orbit.ecsv
- nss_masses: mirror data/tess_mms/mirror/nss_masses.parquet
- step-12 fits: atlas/tess_mms/rv/rv_fits.csv (0 double-lined, unflagged, on catalog EBs)

## Solutions with a semi-amplitude on catalog EBs

| table | solution type | N | on TESS period (usable) | shared TESS signal | other period |
|---|---|---|---|---|---|
| nss_two_body_orbit | AstroSpectroSB1 | 2 | 1 | 0 | 1 |
| nss_two_body_orbit | SB1 | 3 | 2 | 0 | 0 |
| rvs_two_body_orbit | RVS | 2 | 0 | 0 | 2 |

## Double-lined, usable: 0 solutions

## Single-lined, usable: 3 solutions

- K / K(heavier star) predicted from the catalog masses: median 0.717 (16–84%: 0.615–0.811). Near 1: Gaia saw one star's lines; well below 1 in near-twins: both stars' lines blended into one, an SB2 Gaia could not split.

## Gaia's own masses (nss_masses)

- 110 rows on catalog EBs; methods: ASTROSPECTROSB1_M1 2, ORBITAL_LIA_M1 1, ORBITAL_M1 104, SB1_M1 3

| quantity | N | median Gaia / catalog | scatter (ln) | median Gaia σ (ln) | χ²ν, Gaia σ only | scatter Gaia σ leaves | within 1σ / 3σ (both σ) |
|---|---|---|---|---|---|---|---|
| M1 + M2 | 7 | 1.040 ± 0.189 | 0.321 | 0.070 | 15.7 | 0.313 | 43% / 71% |

## Columns found

- nss_two_body_orbit: solution_type=solution_type, period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, k2=semi_amplitude_secondary, k2_error=semi_amplitude_secondary_error, mass_ratio=mass_ratio, inclination=inclination, significance=significance, goodness_of_fit=gof, t_periastron=t_periastron, node=pos_ascending_node, a0=semi_major_axis, parallax=parallax, flags=flags, mass_ratio_error=mass_ratio_error, inclination_error=inclination_error, n_rv1=rv_n_good_obs_primary, n_rv2=rv_n_good_obs_secondary, gof=gof
- rvs_two_body_orbit: solution_type=None, period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, k2=None, k2_error=None, mass_ratio=None, inclination=inclination, significance=None, goodness_of_fit=None, t_periastron=t_periastron, node=None, a0=None, parallax=None, flags=None, mass_ratio_error=None, inclination_error=inclination_error, n_rv1=rv_nb_combined_transits, n_rv2=None, gof=None
- nss_masses: m1=m1, m1_lower=m1_lower, m1_upper=m1_upper, m2=m2, m2_lower=m2_lower, m2_upper=m2_upper, method=combination_method
