# Mutual inclinations of TESS EB triples (24 EBs)

- Outer astrometric orbits (confirmed + candidates, one per EB, inner pair not ellipsoidal): 241
- Epoch astrometry: yes
- i_m is folded to [0°, 90°]: astrometry leaves each node uncertain by 180°, so prograde and retrograde configurations are not told apart.

Epoch astrometry: one along-scan position per transit with the DR4 orbit catalog's cuts (level 'transit'); 24515 transits read, 19612 kept.
- fewer than 3 AF CCDs used by AGIS: 3529
- fewer than 3 valid CCDs without ccd_proc_flags bits 4 or 6: 1214
- flagged multipeak: 124
- fewer than 3 CCDs within 5 sigma of the transit median: 27
- flagged blended: 9
Error scale: k = 1 (gaiamock not installed) (241 sources)

- nss_multiple_orbits columns: solution_id, source_id, solution_type, subtype, bit_index, correlations, obj_func_value, gof, significance, efficiency, bic, flags, rv_used, astrometric_jitter, astrometric_jitter_error, astrometric_n_obs_al, astrometric_n_good_obs_al, rv_n_obs_primary, rv_n_good_obs_primary, rv_n_obs_secondary, rv_n_good_obs_secondary, ra, ra_error, dec, dec_error, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, a_thiele_innes, a_thiele_innes_error, b_thiele_innes, b_thiele_innes_error, f_thiele_innes, f_thiele_innes_error, g_thiele_innes, g_thiele_innes_error, period, period_error, t_periastron, t_periastron_error, arg_periastron, arg_periastron_error, eccentricity, eccentricity_error, inclination, inclination_error, semi_major_axis, semi_major_axis_error, pos_ascending_node, pos_ascending_node_error, semi_amplitude_primary, semi_amplitude_primary_error, semi_amplitude_secondary, semi_amplitude_secondary_error, tuwe, tuwe_uncertainty_rescaled, a_thiele_innes2, a_thiele_innes2_error, b_thiele_innes2, b_thiele_innes2_error, f_thiele_innes2, f_thiele_innes2_error, g_thiele_innes2, g_thiele_innes2_error, period2, period2_error, t_periastron2, t_periastron2_error, arg_periastron2, arg_periastron2_error, eccentricity2, eccentricity2_error, inclination2, inclination2_error, semi_major_axis2, semi_major_axis2_error, pos_ascending_node2, pos_ascending_node2_error, semi_amplitude_primary2, semi_amplitude_primary2_error, acceleration_ra, acceleration_ra_error, acceleration_dec, acceleration_dec_error, derivative_acceleration_ra, derivative_acceleration_ra_error, derivative_acceleration_dec, derivative_acceleration_dec_error, center_of_mass_velocity, center_of_mass_velocity_error, first_derivative_velocity, first_derivative_velocity_error, second_derivative_velocity, second_derivative_velocity_error, third_derivative_velocity, third_derivative_velocity_error, fourth_derivative_velocity, fourth_derivative_velocity_error, velocity_scan_angle_sine1, velocity_scan_angle_sine1_error, velocity_scan_angle_cosine1, velocity_scan_angle_cosine1_error, velocity_scan_angle_sine2, velocity_scan_angle_sine2_error, velocity_scan_angle_cosine2, velocity_scan_angle_cosine2_error, degree_of_trend, largest_gap_in_phase, conf_spectro_period, f_statistics, mass_function, sb2_orth_corr_coeff, n_sucessive_empty_bins, n_edge_observations, n_significant_periods, highest_peaks_ratio, bootstrap_probability, bootstrap_probability2
- gaia_pair: 1 EBs
- epoch_fit: 6 EBs
- multiple: 20 EBs
- Check: where Gaia published the inner orbit, the edge-on fit's Ω1 differs from Gaia's by a median 3° (1 EBs; within 20°: 100%)
- Left out of the statistics: 17 fits with no i_m or an implied |B−β| above 0.6 (a wobble larger than two stars can make: the fit took up something else, e.g. a mis-modelled outer orbit, or the parallax is wrong). Listed below, not counted.

## Distribution (one value per EB)

- 9 EBs; median i_m 15°; below 10°: 22% (isotropic 1.5%); below 20°: 56% (isotropic 6%); 40–60° (Kozai–Lidov range): 22% (isotropic 27%)
- KS against isotropic (cos i_m uniform): D = 0.63, p = 0.0007

## Per EB

| eb_id | method | P1 (d) | P2 (d) | morphology | Ω1 (°) | i2 (°) | Ω2 (°) | i_m (°) | α1 (mas) | α1/σ | implied \|B−β\| |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC426541180.01 | multiple | 4.698 | 365 | detached | 78 ± nan | 94 | 75 | 3 (3–3) | nan | nan | nan |
| TIC166624433.01 | multiple | 2.483 | 180 | detached | 149 ± nan | 83 | 147 | 3 (3–3) | nan | nan | nan |
| TIC455769191.01 | epoch_fit | 4.542 | 117 | detached | 71 ± 8 | 83 | 74 | 11 (5–17) | 0.095 | 7 | 0.26 |
| TIC371839073.01 | gaia_pair | 3.796 | 131 | detached | 168 ± 3 | 94 | 162 | 13 (7–20) | nan | nan | nan |
| TIC371839073.01 | epoch_fit | 3.796 | 131 | detached | 171 ± 4 | 94 | 162 | 13 (7–20) | 0.100 | 8 | 0.24 |
| TIC167756615.01 | epoch_fit | 19.181 | 935 | detached | 171 ± 6 | 77 | 168 | 15 (9–22) | 0.151 | 8 | 0.31 |
| TIC116417661.01 | epoch_fit | 2.278 | 352 | detached | 43 ± 7 | 92 | 10 | 33 (26–40) | 0.079 | 5 | 0.30 |
| TIC409934687.01 | epoch_fit | 5.873 | 662 | detached | 145 ± 7 | 106 | 115 | 34 (27–41) | 0.077 | 7 | 0.21 |
| TIC237069277.01 | epoch_fit | 2.900 | 2270 | detached | 56 ± 7 | 71 | 94 | 42 (35–49) | 0.063 | 7 | 0.53 |
| TIC415469752.01 | multiple | 42.631 | 1784 | detached | 49 ± nan | 109 | 99 | 51 (51–51) | nan | nan | nan |
| TIC270204401.01 | multiple | 2.238 | 1193 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC409934687.01 | multiple | 5.873 | 667 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC434479378.01 | multiple | 1.566 | 190 | ellipsoidal | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC24972851.01 | multiple | 4.022 | 1611 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC423524230.01 | multiple | 2.581 | 132 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC63192395.01 | multiple | 3.065 | 183 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC265274458.01 | multiple | 2.998 | 57 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC455769191.01 | multiple | 4.542 | 117 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC396134795.01 | multiple | 2.589 | 1328 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC229804573.01 | multiple | 1.464 | 724 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC316317026.01 | multiple | 3.551 | 1552 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC150388753.01 | multiple | 1.414 | 1064 | ellipsoidal | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC38215399.01 | multiple | 2.434 | 869 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC418292424.01 | multiple | 3.364 | 1358 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC77320223.01 | multiple | 8.606 | 208 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC143171265.01 | multiple | 1.141 | 169 | overcontact | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC265613590.01 | multiple | 4.818 | 796 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |

Epoch fits kept: α1/σ ≥ 5, implied |B−β| ≤ 0.6 and the free-phase cosine terms below half the sine ones. implied |B−β| = α1 / (a1 · parallax): the secondary's mass share minus its light share; values above ~0.5 are unphysical for two stars and flag a bad fit or a wrong parallax.

