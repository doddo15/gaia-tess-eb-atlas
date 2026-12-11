# Gaia DR4 orbit solutions for tebc EBs: 2925 (solution, EB) pairs

- nss_two_body_orbit: 2148 sources (the cross-match memberships say 2148)
  - columns used: solution_type=solution_type, period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, k2=semi_amplitude_secondary, k2_error=semi_amplitude_secondary_error, mass_ratio=mass_ratio, inclination=inclination, significance=significance, goodness_of_fit=gof, t_periastron=t_periastron, node=pos_ascending_node, a0=semi_major_axis, parallax=parallax, flags=flags
  - all columns: solution_id, source_id, solution_type, original_solution_types, subtype, bit_index, obj_func_value, gof, significance, efficiency, bic, flags, correlations, astrometric_n_obs_al, astrometric_n_good_obs_al, ra, ra_error, dec, dec_error, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, period, period_error, t_periastron, t_periastron_error, eccentricity, eccentricity_error, inclination, inclination_error, arg_periastron, arg_periastron_error, pos_ascending_node, pos_ascending_node_error, semi_major_axis, semi_major_axis_error, a_thiele_innes, a_thiele_innes_error, b_thiele_innes, b_thiele_innes_error, f_thiele_innes, f_thiele_innes_error, g_thiele_innes, g_thiele_innes_error, astrometric_jitter, astrometric_jitter_error, ref_flux_g, flux_factor_cms_vim, flux_factor_cms_vim_error, tuwe_uncertainty_rescaled, tuwe, rv_used, rv_used_in_astrometry, rv_n_obs_primary, rv_n_good_obs_primary, rv_n_obs_secondary, rv_n_good_obs_secondary, center_of_mass_velocity, center_of_mass_velocity_error, semi_amplitude_primary, semi_amplitude_primary_error, semi_amplitude_secondary, semi_amplitude_secondary_error, velocity_scan_angle_sine1, velocity_scan_angle_sine1_error, velocity_scan_angle_cosine1, velocity_scan_angle_cosine1_error, velocity_scan_angle_sine2, velocity_scan_angle_sine2_error, velocity_scan_angle_cosine2, velocity_scan_angle_cosine2_error, largest_gap_in_phase, conf_spectro_period, f_statistics, mass_function, sb2_orth_corr_coeff, n_sucessive_empty_bins, n_edge_observations, n_significant_periods, highest_peaks_ratio, bootstrap_probability, phot_g_n_obs, phot_g_n_good_obs, esinw, esinw_error, ecosw, ecosw_error, mass_ratio, mass_ratio_error, fill_factor_primary, fill_factor_primary_error, fill_factor_secondary, fill_factor_secondary_error, temperature_primary, temperature_primary_error, temperature_secondary, temperature_secondary_error, temperature_ratio, temperature_ratio_error, temperature_ratio_definition, r_pole_sum, r_l1_point_sum, r_sphere_sum, eclipse_time_primary, eclipse_time_secondary, eclipse_duration_primary, eclipse_duration_secondary, g_luminosity_ratio, g_rank, bp_rank, rp_rank
- rvs_two_body_orbit: 168 sources (the cross-match memberships say 168)
  - columns used: period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, inclination=inclination, t_periastron=t_periastron; not found: solution_type, k2, k2_error, mass_ratio, significance, goodness_of_fit, node, a0, parallax, flags
  - all columns: solution_id, source_id, rv_nb_combined_transits, rv_nb_deblended_transits, center_of_mass_velocity, center_of_mass_velocity_error, semi_amplitude_primary, semi_amplitude_primary_error, period, period_error, t_periastron, t_periastron_error, center_of_mass_vel_semi_ampl_corr, max_line_integral, max_line_integral_error, eccentricity, eccentricity_error, arg_periastron, arg_periastron_error, inclination, inclination_error

Host: *confirmed* = the triage sees the TESS eclipse in Gaia (consistent, deeper, shallower); *wrong star* = off target; *unknown* = the photometry cannot tell (mostly not_covered: too few Gaia points in eclipse, common for the long periods RV orbits favour).
Period: *match* = Gaia P equals TESS P or a simple multiple (within 1% or 3σ); *outer* = Gaia P more than 5× TESS P (an outer orbit, i.e. a third body, or a spurious solution); *other* = neither.

| table | solution type | N | host confirmed / unknown / wrong star | period match (×1 / other alias) | outer | other | both K |
|---|---|---|---|---|---|---|---|
| nss_two_body_orbit | AstroSpectroSB1 | 113 | 30 / 72 / 11 | 52 (48 / 4) | 55 | 6 | 0 |
| nss_two_body_orbit | AstroSpectroSB2 | 11 | 4 / 6 / 1 | 10 (8 / 2) | 1 | 0 | 11 |
| nss_two_body_orbit | EclipsingBinary | 424 | 401 / 13 / 10 | 420 (381 / 39) | 0 | 4 | 0 |
| nss_two_body_orbit | EclipsingSpectroSB1 | 262 | 257 / 3 / 2 | 262 (260 / 2) | 0 | 0 | 0 |
| nss_two_body_orbit | EclipsingSpectroSB2 | 79 | 76 / 2 / 1 | 78 (70 / 8) | 0 | 1 | 79 |
| nss_two_body_orbit | Orbital | 383 | 242 / 111 / 30 | 33 (31 / 2) | 336 | 14 | 0 |
| nss_two_body_orbit | OrbitalAlternative | 381 | 176 / 174 / 31 | 175 (164 / 11) | 175 | 31 | 0 |
| nss_two_body_orbit | OrbitalPoorlyConstrained | 42 | 32 / 9 / 1 | 0 (0 / 0) | 42 | 0 | 0 |
| nss_two_body_orbit | SB1 | 775 | 436 / 322 / 17 | 689 (663 / 26) | 41 | 45 | 0 |
| nss_two_body_orbit | SB1ScanAngleK1 | 12 | 2 / 10 / 0 | 8 (7 / 1) | 3 | 1 | 0 |
| nss_two_body_orbit | SB2 | 261 | 198 / 58 / 5 | 250 (226 / 24) | 4 | 7 | 261 |
| nss_two_body_orbit | SB2ScanAngleK1 | 4 | 2 / 2 / 0 | 3 (3 / 0) | 1 | 0 | 4 |
| nss_two_body_orbit | VIMO | 10 | 9 / 1 / 0 | 0 (0 / 0) | 10 | 0 | 0 |
| rvs_two_body_orbit | RVS | 168 | 58 / 91 / 19 | 36 (36 / 0) | 124 | 8 | 0 |

Period relation by triage class:

| triage class | match | outer | other |
|---|---|---|---|
| consistent | 1371 | 390 | 30 |
| deeper_in_gaia | 35 | 17 | 0 |
| ephemeris_unreliable | 39 | 47 | 13 |
| not_covered | 489 | 162 | 40 |
| off_target | 26 | 90 | 12 |
| phase_offset | 7 | 6 | 2 |
| shallower_in_gaia | 33 | 45 | 2 |
| tess_fold_bad | 16 | 35 | 18 |

## Period matches TESS, host not ruled out (epoch-RV refit targets): 1990

First 60 (double-lined first, then by Gaia significance); all of them are in orbits.csv.

| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC149861542.01 | 5092516888640338560 | 3.6587 | 3.6586 | 1.000 | 0.000 | 105.6 | 106.5 | 1.81 | 1.80 | nan | consistent |
| TIC348517784.01 | 455772347387763840 | 2.1110 | 4.2220 | 2.000 | 0.000 | 89.4 | 90.7 | 1.29 | 1.27 | nan | consistent |
| TIC258314976.01 | 6144511953192701440 | 4.9664 | 4.9664 | 1.000 | 0.000 | 106.8 | 83.0 | 1.54 | 1.98 | nan | consistent |
| TIC349444267.01 | 4564326827101392000 | 7.4579 | 7.4578 | 1.000 | 0.139 | 84.9 | 85.9 | 1.88 | 1.86 | nan | consistent |
| TIC357358259.01 | 1450355965609917568 | 2.4959 | 4.9918 | 2.000 | 0.001 | 90.7 | 92.7 | 1.61 | 1.58 | nan | consistent |
| TIC65628544.01 | 1994714276926012416 | 12.1562 | 12.1562 | 1.000 | 0.310 | 71.3 | 71.9 | 1.59 | 1.58 | nan | not_covered |
| TIC139699256.01 | 6466658483488677376 | 5.9526 | 5.9526 | 1.000 | 0.061 | 90.0 | 91.7 | 1.86 | 1.82 | nan | consistent |
| TIC48356677.01 | 2144465183642116864 | 10.7615 | 10.7616 | 1.000 | 0.034 | 62.0 | 64.2 | 1.14 | 1.10 | nan | consistent |
| TIC26489741.01 | 2130074878538748032 | 4.9336 | 4.9336 | 1.000 | 0.003 | 81.8 | 84.0 | 1.18 | 1.15 | nan | consistent |
| TIC9054370.01 | 2435808861325313792 | 3.1900 | 3.1900 | 1.000 | 0.004 | 93.4 | 101.3 | 1.27 | 1.17 | nan | not_covered |
| TIC207080350.01 | 6582445957064044032 | 9.1071 | 9.1071 | 1.000 | 0.316 | 74.9 | 77.4 | 1.45 | 1.40 | nan | consistent |
| TIC24588623.01 | 4821916597325270272 | 2.7403 | 2.7403 | 1.000 | 0.159 | 105.4 | 105.9 | 1.29 | 1.29 | nan | consistent |
| TIC11491822.01 | 997809280404484480 | 9.9451 | 9.9451 | 1.000 | 0.080 | 65.2 | 86.5 | 2.03 | 1.53 | nan | consistent |
| TIC369283035.01 | 545022111391193344 | 9.5347 | 9.5347 | 1.000 | 0.214 | 72.6 | 74.8 | 1.50 | 1.45 | nan | not_covered |
| TIC79548760.01 | 4846434710191672320 | 7.9720 | 7.9720 | 1.000 | 0.211 | 75.6 | 78.0 | 1.42 | 1.37 | nan | consistent |
| TIC141268467.01 | 4648210527690481152 | 4.1811 | 4.1811 | 1.000 | 0.002 | 87.8 | 90.6 | 1.25 | 1.21 | nan | consistent |
| TIC266394699.01 | 247213477138737920 | 5.7752 | 5.7752 | 1.000 | 0.008 | 86.6 | 87.1 | 1.57 | 1.56 | nan | consistent |
| TIC172933154.01 | 707830470310008064 | 5.7872 | 5.7872 | 1.000 | 0.001 | 77.7 | 79.1 | 1.17 | 1.15 | nan | consistent |
| TIC139721086.01 | 6465881953401435776 | 8.9737 | 8.9737 | 1.000 | 0.280 | 67.0 | 76.0 | 1.28 | 1.13 | nan | consistent |
| TIC346627403.01 | 135618956787005568 | 3.0097 | 3.0097 | 1.000 | 0.010 | 95.0 | 110.1 | 1.44 | 1.25 | nan | consistent |
| TIC55497281.01 | 4677731006145097984 | 14.9053 | 14.9053 | 1.000 | 0.198 | 57.3 | 57.4 | 1.10 | 1.10 | nan | consistent |
| TIC102691227.01 | 5415821204685809536 | 2.4197 | 2.4197 | 1.000 | 0.007 | 103.3 | 109.2 | 1.24 | 1.17 | nan | consistent |
| TIC49003142.01 | 5449508316812645248 | 2.5029 | 5.0059 | 2.000 | 0.000 | 81.7 | 79.0 | 1.06 | 1.10 | nan | consistent |
| TIC279741942.01 | 4722668561767782912 | 14.2161 | 14.2164 | 1.000 | 0.372 | 64.9 | 65.0 | 1.29 | 1.29 | nan | consistent |
| TIC62702862.01 | 3446495274022737024 | 2.1517 | 2.1516 | 1.000 | 0.005 | 118.7 | 128.0 | 1.74 | 1.61 | nan | consistent |
| TIC323143096.01 | 2283626831313777536 | 8.4393 | 8.4394 | 1.000 | 0.004 | 77.0 | 80.2 | 1.73 | 1.66 | nan | consistent |
| TIC178858648.01 | 4891425312955606144 | 8.9465 | 8.9464 | 1.000 | 0.017 | 70.7 | 73.5 | 1.42 | 1.36 | nan | not_covered |
| TIC112099606.01 | 6173448694052752384 | 10.2870 | 10.2870 | 1.000 | 0.168 | 77.4 | 77.4 | 1.89 | 1.89 | nan | consistent |
| TIC273792220.01 | 4713123529528076288 | 1.9879 | 1.9879 | 1.000 | 0.005 | 97.3 | 113.1 | 1.03 | 0.89 | nan | consistent |
| TIC37435039.01 | 5648046341168575616 | 3.1986 | 3.1986 | 1.000 | 0.004 | 96.6 | 97.1 | 1.21 | 1.20 | nan | consistent |
| TIC117544915.01 | 6544034106030789120 | 2.9685 | 2.9685 | 1.000 | 0.000 | 103.7 | 107.7 | 1.48 | 1.42 | nan | consistent |
| TIC98853987.01 | 5152756553745197952 | 2.7284 | 2.7284 | 1.000 | 0.000 | 115.5 | 101.0 | 1.34 | 1.53 | nan | consistent |
| TIC126944775.01 | 6580038335837487744 | 2.6959 | 2.6959 | 1.000 | 0.003 | 109.8 | 114.1 | 1.60 | 1.54 | nan | consistent |
| TIC274039311.01 | 3268891057706416768 | 4.5516 | 9.1034 | 2.000 | 0.028 | 65.9 | 74.5 | 1.38 | 1.22 | nan | consistent |
| TIC160104585.01 | 1854218440609038592 | 4.8617 | 4.8617 | 1.000 | 0.001 | 78.3 | 83.0 | 1.09 | 1.02 | nan | consistent |
| TIC427398881.01 | 3216893434843528320 | 13.5497 | 13.5497 | 1.000 | 0.208 | 64.0 | 66.7 | 1.50 | 1.44 | nan | consistent |
| TIC459190726.01 | 4033312635583498496 | 4.1083 | 8.2165 | 2.000 | 0.004 | 69.3 | 70.0 | 1.16 | 1.14 | nan | consistent |
| TIC373128383.01 | 537573538591031040 | 2.0868 | 2.0868 | 1.000 | 0.142 | 133.9 | 134.6 | 2.04 | 2.02 | nan | consistent |
| TIC92594505.01 | 6780640865072438656 | 22.8700 | 11.4349 | 0.500 | 0.461 | 69.1 | 73.0 | 1.22 | 1.16 | nan | not_covered |
| TIC119461266.01 | 3002394006353377152 | 2.9463 | 2.9463 | 1.000 | 0.000 | 110.4 | 114.3 | 1.76 | 1.70 | nan | consistent |
| TIC323292655.01 | 5209024611054646272 | 1.6699 | 1.6699 | 1.000 | 0.000 | 135.3 | 135.0 | 1.71 | 1.71 | nan | consistent |
| TIC129409890.01 | 1928855351478724736 | 7.3515 | 7.3516 | 1.000 | 0.285 | 93.5 | 95.5 | 2.29 | 2.24 | nan | consistent |
| TIC239052494.01 | 189291376380052992 | 3.0818 | 3.0817 | 1.000 | 0.009 | 89.6 | 101.2 | 1.18 | 1.04 | nan | consistent |
| TIC191933664.01 | 954726772696225536 | 9.8154 | 9.8154 | 1.000 | 0.002 | 59.4 | 62.4 | 0.94 | 0.90 | nan | not_covered |
| TIC57258016.01 | 1356474921186845952 | 19.6985 | 19.6985 | 1.000 | 0.570 | 71.7 | 72.9 | 1.73 | 1.70 | nan | consistent |
| TIC420116962.01 | 1962909425622345728 | 1.9832 | 1.9832 | 1.000 | 0.000 | 110.2 | 116.6 | 1.23 | 1.16 | nan | consistent |
| TIC181862539.01 | 3528976341368900096 | 3.1445 | 3.1445 | 1.000 | 0.087 | 94.8 | 125.2 | 1.95 | 1.48 | nan | deeper_in_gaia |
| TIC60658382.01 | 5745846869663201024 | 7.7505 | 7.7505 | 1.000 | 0.098 | 70.2 | 92.2 | 1.92 | 1.47 | nan | consistent |
| TIC172171873.01 | 3436234803310568448 | 2.5250 | 2.5250 | 1.000 | 0.000 | 124.4 | 117.8 | 1.81 | 1.91 | nan | consistent |
| TIC116991977.01 | 435997252803241856 | 1.9009 | 1.9009 | 1.000 | 0.000 | 113.4 | 123.1 | 1.36 | 1.25 | nan | consistent |
| TIC365694569.01 | 3338858441485062144 | 9.0351 | 9.0352 | 1.000 | 0.009 | 61.5 | 71.9 | 1.20 | 1.02 | nan | consistent |
| TIC259126645.01 | 2261658485914111744 | 3.2613 | 3.2613 | 1.000 | 0.009 | 92.6 | 102.6 | 1.32 | 1.19 | nan | consistent |
| TIC229776076.01 | 2265323776643747456 | 11.2110 | 11.2109 | 1.000 | 0.386 | 71.6 | 73.9 | 1.42 | 1.38 | nan | consistent |
| TIC80929740.01 | 1081697791355588480 | 4.7387 | 4.7387 | 1.000 | 0.006 | 81.3 | 82.2 | 1.08 | 1.07 | nan | consistent |
| TIC2020964.01 | 5652692052671506304 | 2.9422 | 5.8844 | 2.000 | 0.000 | 83.1 | 92.9 | 1.75 | 1.57 | nan | consistent |
| TIC20239565.01 | 1391620123173966720 | 6.0211 | 6.0211 | 1.000 | 0.002 | 70.9 | 76.3 | 1.03 | 0.96 | nan | not_covered |
| TIC356015357.01 | 1636916769284880768 | 11.2595 | 11.2595 | 1.000 | 0.370 | 71.5 | 79.7 | 1.70 | 1.53 | nan | consistent |
| TIC55489734.01 | 3034641239288494592 | 13.0146 | 13.0143 | 1.000 | 0.290 | 70.3 | 79.2 | 2.09 | 1.86 | nan | consistent |
| TIC302668828.01 | 854252365061712128 | 5.5076 | 5.5077 | 1.000 | 0.010 | 76.3 | 77.7 | 1.05 | 1.03 | nan | consistent |
| TIC458842028.01 | 515378590717908736 | 7.7125 | 7.7125 | 1.000 | 0.008 | 75.5 | 76.6 | 1.42 | 1.40 | nan | not_covered |

## Gaia period > 5× TESS: outer-orbit candidates: 702

First 60 (double-lined first, then by Gaia significance); all of them are in orbits.csv.

| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC118271404.01 | 6648949604337601152 | 0.3998 | 9.4302 | 23.590 | 0.115 | 51.5 | 59.8 | 0.71 | 0.61 | nan | ephemeris_unreliable |
| TIC115771549.01 | 1903064897503736832 | 9.4366 | 50.8932 | 5.393 | 0.473 | 25.6 | 27.0 | 0.27 | 0.26 | nan | not_covered |
| TIC173077938.01 | 5560786452691131776 | 0.6485 | 10.6404 | 16.408 | 0.387 | 33.7 | 41.2 | 0.20 | 0.16 | nan | not_covered |
| TIC301063488.01 | 1826324586571571712 | 7.3583 | 73.3176 | 9.964 | 0.300 | 15.3 | 34.7 | 0.57 | 0.25 | nan | ephemeris_unreliable |
| TIC140346195.01 | 3323573340072861056 | 1.7291 | 60.9440 | 35.247 | 0.711 | 35.3 | 43.9 | 0.60 | 0.49 | nan | tess_fold_bad |
| TIC76989773.01 | 6551292978718711168 | 3.5383 | 1194.7740 | 337.668 | 0.187 | nan | nan | nan | nan | nan | not_covered |
| TIC359676320.01 | 2154547739627847424 | 0.4976 | 1699.3947 | 3415.246 | 0.361 | nan | nan | nan | nan | nan | not_covered |
| TIC76989773.01 | 6551292978718711168 | 3.5383 | 1194.9584 | 337.720 | 0.187 | 12.0 | nan | nan | nan | 0.201 | not_covered |
| TIC435715608.01 | 2027915439305429504 | 2.3892 | 1815.5747 | 759.895 | 0.127 | 11.8 | nan | nan | nan | 0.299 | consistent |
| TIC286031430.01 | 272818079284597760 | 0.3170 | 121.0888 | 381.984 | 0.016 | 31.0 | nan | nan | nan | 0.375 | ephemeris_unreliable |
| TIC415345299.01 | 5708895268854889728 | 3.1863 | 908.2615 | 285.055 | 0.085 | nan | nan | nan | nan | nan | not_covered |
| TIC415345299.01 | 5708895268854889728 | 3.1863 | 908.2591 | 285.054 | 0.085 | 5.2 | nan | nan | nan | 0.0132 | not_covered |
| TIC121945407.01 | 2101454419072479488 | 0.9057 | 45.4717 | 50.207 | 0.002 | 37.2 | nan | nan | nan | 0.243 | not_covered |
| TIC435715608.01 | 2027915439305429504 | 2.3892 | 1814.2851 | 759.355 | 0.125 | nan | nan | nan | nan | nan | consistent |
| TIC172193428.01 | 2895678087817846912 | 2.9413 | 929.5696 | 316.046 | 0.398 | nan | nan | nan | nan | nan | shallower_in_gaia |
| TIC172193428.01 | 2895678087817846912 | 2.9413 | 929.5688 | 316.045 | 0.398 | nan | nan | nan | nan | nan | shallower_in_gaia |
| TIC229804573.01 | 6410494364389396992 | 1.4641 | 723.6309 | 494.262 | 0.206 | nan | nan | nan | nan | nan | consistent |
| TIC55339898.01 | 1007573321616646656 | 0.7196 | 869.2568 | 1207.921 | 0.330 | nan | nan | nan | nan | nan | shallower_in_gaia |
| TIC229804573.01 | 6410494364389396992 | 1.4641 | 723.6342 | 494.264 | 0.206 | nan | nan | nan | nan | nan | consistent |
| TIC55339898.01 | 1007573321616646656 | 0.7196 | 869.2889 | 1207.966 | 0.330 | 13.6 | nan | nan | nan | 0.19 | shallower_in_gaia |
| TIC377251803.01 | 2141452143824959232 | 0.5714 | 1308.9914 | 2290.972 | 0.231 | nan | nan | nan | nan | nan | consistent |
| TIC327259175.01 | 399154714096802304 | 2.1742 | 1205.0838 | 554.274 | 0.378 | nan | nan | nan | nan | nan | not_covered |
| TIC44631957.01 | 320524407049379840 | 15.3114 | 722.1017 | 47.161 | 0.051 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC44631957.01 | 320524407049379840 | 15.3114 | 722.1017 | 47.161 | 0.051 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC143848624.01 | 5533824194196565504 | 5.4326 | 1226.2391 | 225.720 | 0.408 | nan | nan | nan | nan | nan | not_covered |
| TIC143848624.01 | 5533824194196565504 | 5.4326 | 1226.2280 | 225.717 | 0.408 | nan | nan | nan | nan | nan | not_covered |
| TIC327259175.01 | 399154714096802304 | 2.1742 | 1205.0692 | 554.267 | 0.378 | nan | nan | nan | nan | nan | not_covered |
| TIC316317026.01 | 1586825459065755264 | 3.5507 | 1657.5881 | 466.829 | 0.111 | nan | nan | nan | nan | nan | consistent |
| TIC320536498.01 | 3147156085219036160 | 0.4106 | 1083.3266 | 2638.261 | 0.681 | nan | nan | nan | nan | nan | consistent |
| TIC270507305.01 | 5210891547437609856 | 1.2283 | 1366.3763 | 1112.448 | 0.382 | nan | nan | nan | nan | nan | shallower_in_gaia |
| TIC270507305.01 | 5210891547437609856 | 1.2283 | 1366.4621 | 1112.518 | 0.382 | 15.9 | nan | nan | nan | 0.452 | shallower_in_gaia |
| TIC410654298.01 | 5236430419447179776 | 20.1213 | 169.5155 | 8.425 | 0.400 | 5.9 | nan | nan | nan | 0.00284 | ephemeris_unreliable |
| TIC123625970.01 | 2917460993713363968 | 0.3171 | 1725.7395 | 5441.814 | 0.568 | nan | nan | nan | nan | nan | consistent |
| TIC123625970.01 | 2917460993713363968 | 0.3171 | 1722.8938 | 5432.841 | 0.571 | 10.8 | nan | nan | nan | 0.123 | consistent |
| TIC193822785.01 | 1349910664971031680 | 0.9668 | 545.7119 | 564.452 | 0.334 | 19.1 | nan | nan | nan | 0.332 | shallower_in_gaia |
| TIC265613590.01 | 6509024934249557376 | 4.8180 | 793.3304 | 164.659 | 0.251 | nan | nan | nan | nan | nan | not_covered |
| TIC296449358.01 | 5312285623555090048 | 0.3351 | 307.3649 | 917.133 | 0.483 | nan | nan | nan | nan | nan | consistent |
| TIC353650675.01 | 4515222225512143616 | 1.2462 | 1214.8944 | 974.905 | 0.398 | nan | nan | nan | nan | nan | consistent |
| TIC410654298.01 | 5236430419447179776 | 20.1213 | 169.5091 | 8.424 | 0.401 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC150388753.01 | 1576336496092854784 | 1.4135 | 995.4174 | 704.211 | 0.064 | nan | nan | nan | nan | nan | consistent |
| TIC320536498.01 | 3147156085219036160 | 0.4106 | 1083.3096 | 2638.220 | 0.681 | nan | nan | nan | nan | nan | consistent |
| TIC353650675.01 | 4515222225512143616 | 1.2462 | 1214.8618 | 974.879 | 0.398 | nan | nan | nan | nan | nan | consistent |
| TIC296449358.01 | 5312285623555090048 | 0.3351 | 307.3637 | 917.130 | 0.483 | nan | nan | nan | nan | nan | consistent |
| TIC139703005.01 | 4899255076991501568 | 0.3319 | 762.5732 | 2297.405 | 0.186 | nan | nan | nan | nan | nan | consistent |
| TIC150388753.01 | 1576336496092854784 | 1.4135 | 995.4118 | 704.207 | 0.064 | nan | nan | nan | nan | nan | consistent |
| TIC468162834.01 | 5237097238888164992 | 2.6221 | 1459.1139 | 556.475 | 0.457 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC139703005.01 | 4899255076991501568 | 0.3319 | 762.5771 | 2297.416 | 0.186 | nan | nan | nan | nan | nan | consistent |
| TIC24704862.01 | 4697659516960103168 | 17.2005 | 1092.4022 | 63.510 | 0.077 | nan | nan | nan | nan | nan | tess_fold_bad |
| TIC396339551.01 | 545632512142648704 | 0.2516 | 157.6682 | 626.745 | 0.052 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC468162834.01 | 5237097238888164992 | 2.6221 | 1459.1145 | 556.475 | 0.457 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC32551761.01 | 2455527640297608320 | 1.0850 | 995.1006 | 917.135 | 0.152 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC24704862.01 | 4697659516960103168 | 17.2005 | 1092.3592 | 63.507 | 0.086 | nan | nan | nan | nan | nan | tess_fold_bad |
| TIC396339551.01 | 545632512142648704 | 0.2516 | 157.6683 | 626.746 | 0.052 | nan | nan | nan | nan | nan | ephemeris_unreliable |
| TIC396134795.01 | 2879521967035566208 | 2.5885 | 1424.6321 | 550.362 | 0.165 | nan | nan | nan | nan | nan | consistent |
| TIC349762699.01 | 5287311660019170816 | 31.3984 | 991.0174 | 31.563 | 0.078 | nan | nan | nan | nan | nan | not_covered |
| TIC156091346.01 | 203211262307324160 | 2.3155 | 257.2961 | 111.119 | 0.552 | 25.8 | nan | nan | nan | 0.264 | ephemeris_unreliable |
| TIC149583965.01 | 1443130765466321536 | 0.4628 | 927.4020 | 2003.952 | 0.500 | nan | nan | nan | nan | nan | shallower_in_gaia |
| TIC49671442.01 | 2899784282711149312 | 4.2004 | 2084.2764 | 496.208 | 0.207 | 3.7 | nan | nan | nan | 0.0104 | not_covered |
| TIC366972961.01 | 2280705669439649920 | 2.5127 | 1445.4524 | 575.259 | 0.211 | nan | nan | nan | nan | nan | consistent |
| TIC49671442.01 | 2899784282711149312 | 4.2004 | 2085.1260 | 496.410 | 0.207 | nan | nan | nan | nan | nan | not_covered |

## On EBs the triage calls off target (RVs may be of another star): 128

First 60 (double-lined first, then by Gaia significance); all of them are in orbits.csv.

| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC48084398.01 | 2143847086310207104 | 2.1218 | 4.2436 | 2.000 | 0.000 | 98.6 | 99.6 | 1.72 | 1.70 | nan | off_target |
| TIC443174527.01 | 3006628461849601664 | 9.4253 | 9.3706 | 0.994 | 0.121 | 69.1 | 69.6 | 1.27 | 1.26 | nan | off_target |
| TIC140627676.01 | 500972789364298112 | 0.2492 | 0.4983 | 2.000 | 0.000 | 107.2 | 237.9 | 1.46 | 0.66 | nan | off_target |
| TIC381948745.01 | 4764373175248905600 | 1.5958 | 3.1915 | 2.000 | 0.014 | 86.8 | 107.3 | 1.34 | 1.08 | nan | off_target |
| TIC126446153.01 | 5601635474337751808 | 4.2105 | 4.2103 | 1.000 | 0.085 | 86.5 | 93.5 | 1.31 | 1.21 | nan | off_target |
| TIC219346326.01 | 4785503589711841408 | 0.4257 | 1097.5736 | 2578.020 | 0.463 | 13.9 | 15.2 | 1.02 | 0.93 | nan | off_target |
| TIC161668117.01 | 1588760492153772672 | 15.6909 | 15.6414 | 0.997 | 0.134 | 46.4 | 85.1 | 2.32 | 1.27 | nan | off_target |
| TIC140867345.01 | 502193625229265152 | 12.0207 | 1716.5425 | 142.799 | 0.485 | nan | nan | nan | nan | nan | off_target |
| TIC140867345.01 | 502193625229265152 | 12.0207 | 1716.0845 | 142.761 | 0.485 | 5.6 | nan | nan | nan | 0.0204 | off_target |
| TIC139188326.01 | 6539594415522080512 | 0.5884 | 12.3307 | 20.957 | 0.086 | 25.4 | nan | nan | nan | 0.0206 | off_target |
| TIC229771234.01 | 2256124884409480448 | 0.8210 | 1455.0501 | 1772.389 | 0.170 | nan | nan | nan | nan | nan | off_target |
| TIC394657952.01 | 5200940898488873472 | 0.8724 | 554.2893 | 635.373 | 0.407 | nan | nan | nan | nan | nan | off_target |
| TIC229771234.01 | 2256124884409480448 | 0.8210 | 1455.0391 | 1772.376 | 0.170 | nan | nan | nan | nan | nan | off_target |
| TIC394657952.01 | 5200940898488873472 | 0.8724 | 554.2921 | 635.376 | 0.408 | nan | nan | nan | nan | nan | off_target |
| TIC53603189.01 | 2920996679510801408 | 0.4188 | 1764.5540 | 4213.819 | 0.536 | nan | nan | nan | nan | nan | off_target |
| TIC52641431.01 | 5582652161254701056 | 1.6705 | 787.6247 | 471.486 | 0.202 | nan | nan | nan | nan | nan | off_target |
| TIC53603189.01 | 2920996679510801408 | 0.4188 | 1765.7685 | 4216.719 | 0.536 | nan | nan | nan | nan | nan | off_target |
| TIC24733359.01 | 5437474574366697088 | 0.3785 | 688.8227 | 1819.682 | 0.586 | nan | nan | nan | nan | nan | off_target |
| TIC24733359.01 | 5437474574366697088 | 0.3785 | 688.9270 | 1819.957 | 0.589 | nan | nan | nan | nan | nan | off_target |
| TIC365198355.01 | 3711751114191482112 | 0.5587 | 1837.4526 | 3288.580 | 0.406 | 5.3 | nan | nan | nan | 0.0221 | off_target |
| TIC354385277.01 | 2231600346273572096 | 2.9461 | 2236.9175 | 759.287 | 0.204 | nan | nan | nan | nan | nan | off_target |
| TIC31690845.01 | 6757990478870886784 | 0.5995 | 627.2204 | 1046.203 | 0.134 | nan | nan | nan | nan | nan | off_target |
| TIC13976604.01 | 2061101758218122112 | 3.2055 | 1028.4801 | 320.844 | 0.280 | nan | nan | nan | nan | nan | off_target |
| TIC354385277.01 | 2231600346273572096 | 2.9461 | 2237.2682 | 759.406 | 0.204 | nan | nan | nan | nan | nan | off_target |
| TIC22120766.01 | 5660174366736228096 | 2.4967 | 2.5283 | 1.013 | 0.028 | 59.8 | nan | nan | nan | 0.0559 | off_target |
| TIC256368884.01 | 2237562963470789248 | 4.1992 | 732.2547 | 174.380 | 0.405 | nan | nan | nan | nan | nan | off_target |
| TIC219346326.01 | 4785503589711841408 | 0.4257 | 1076.6453 | 2528.863 | 0.432 | nan | nan | nan | nan | nan | off_target |
| TIC255904363.01 | 1823754924801867648 | 0.4190 | 771.4688 | 1841.137 | 0.466 | nan | nan | nan | nan | nan | off_target |
| TIC255904363.01 | 1823754924801867648 | 0.4190 | 771.4795 | 1841.163 | 0.466 | nan | nan | nan | nan | nan | off_target |
| TIC118389230.01 | 131038391345067520 | 4.2744 | 3.7576 | 0.879 | 0.007 | 20.8 | nan | nan | nan | 0.00349 | off_target |
| TIC453059861.01 | 3847410439374323712 | 0.7721 | 1134.7012 | 1469.717 | 0.766 | nan | nan | nan | nan | nan | off_target |
| TIC239661117.01 | 176083355511692032 | 0.3835 | 163.6950 | 426.828 | 0.336 | nan | nan | nan | nan | nan | off_target |
| TIC377192658.01 | 2153474753718586112 | 1.8172 | 8.4496 | 4.650 | 0.145 | 27.1 | nan | nan | nan | 0.0169 | off_target |
| TIC24733359.01 | 5437474574366697088 | 0.3785 | 689.7130 | 1822.034 | 0.619 | 20.4 | nan | nan | nan | 0.294 | off_target |
| TIC239661117.01 | 176083355511692032 | 0.3835 | 163.7118 | 426.872 | 0.341 | 15.7 | nan | nan | nan | 0.0543 | off_target |
| TIC55999432.01 | 3198281103870644864 | 1.8548 | 1.9458 | 1.049 | 0.021 | 58.3 | nan | nan | nan | 0.0398 | off_target |
| TIC173756896.01 | 5586613362352603904 | 11.3423 | 1342.9039 | 118.398 | 0.619 | nan | nan | nan | nan | nan | off_target |
| TIC453059861.01 | 3847410439374323712 | 0.7721 | 1134.6580 | 1469.661 | 0.766 | nan | nan | nan | nan | nan | off_target |
| TIC281728276.01 | 4921052482695107712 | 0.2734 | 3655.4121 | 13371.903 | 0.593 | 5.2 | nan | nan | nan | 0.0275 | off_target |
| TIC173756896.01 | 5586613362352603904 | 11.3423 | 1343.0178 | 118.408 | 0.619 | nan | nan | nan | nan | nan | off_target |
| TIC29706981.01 | 2043448579337328512 | 0.5228 | 398.1864 | 761.600 | 0.475 | nan | nan | nan | nan | nan | off_target |
| TIC363149298.01 | 5309666243252657024 | 3.1756 | 25.7995 | 8.124 | 0.454 | nan | nan | nan | nan | nan | off_target |
| TIC29706981.01 | 2043448579337328512 | 0.5228 | 398.1867 | 761.600 | 0.474 | nan | nan | nan | nan | nan | off_target |
| TIC276914715.01 | 2183544747478297600 | 1.0520 | 2.1041 | 2.000 | 0.000 | 88.9 | nan | nan | nan | 0.153 | off_target |
| TIC363149298.01 | 5309666243252657024 | 3.1756 | 25.8078 | 8.127 | 0.448 | 29.8 | nan | nan | nan | 0.0508 | off_target |
| TIC379806358.01 | 5804949605393192064 | 0.4308 | 33.3994 | 77.531 | 0.188 | 13.7 | nan | nan | nan | 0.00844 | off_target |
| TIC379806358.01 | 5804949605393192064 | 0.4308 | 33.4052 | 77.545 | 0.291 | nan | nan | nan | nan | nan | off_target |
| TIC213514265.01 | 5925704054055721984 | 2.3278 | 71.9096 | 30.891 | 0.521 | 21.3 | nan | nan | nan | 0.0448 | off_target |
| TIC160648169.01 | 1951377232273343104 | 5.7750 | 5718.6752 | 990.249 | 0.871 | nan | nan | nan | nan | nan | off_target |
| TIC281728276.01 | 4921052482695107712 | 0.2734 | 3571.6255 | 13065.402 | 0.587 | nan | nan | nan | nan | nan | off_target |
| TIC319936861.01 | 5333579556013463936 | 2.0907 | 1271.5042 | 608.169 | 0.414 | nan | nan | nan | nan | nan | off_target |
| TIC160648169.01 | 1951377232273343104 | 5.7750 | 5712.3282 | 989.150 | 0.871 | nan | nan | nan | nan | nan | off_target |
| TIC314527844.01 | 5934736920094523904 | 2.9480 | 51.5571 | 17.489 | 0.444 | 31.0 | nan | nan | nan | 0.114 | off_target |
| TIC192201543.01 | 951064127664812032 | 17.5516 | 16.3515 | 0.932 | 0.559 | 34.3 | nan | nan | nan | 0.0389 | off_target |
| TIC149030418.01 | 5999024986946599808 | 1.7407 | 242.5512 | 139.343 | 0.371 | nan | nan | nan | nan | nan | off_target |
| TIC67813700.01 | 1290779067067890304 | 0.7174 | 2502.4744 | 3488.423 | 0.366 | 2.9 | nan | nan | nan | 0.00505 | off_target |
| TIC86182628.01 | 3925963363993879552 | 26.3981 | 29.5441 | 1.119 | 0.143 | 23.0 | nan | nan | nan | 0.0362 | off_target |
| TIC260192157.01 | 5499144566657095168 | 4.3714 | 2386.7763 | 545.997 | 0.348 | nan | nan | nan | nan | nan | off_target |
| TIC213514265.01 | 5925704054055721984 | 2.3278 | 71.8778 | 30.877 | 0.509 | nan | nan | nan | nan | nan | off_target |
| TIC149030418.01 | 5999024986946599808 | 1.7407 | 242.5650 | 139.351 | 0.369 | nan | nan | nan | nan | nan | off_target |
