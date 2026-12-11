# Mutual inclinations of TESS EB triples (50 EBs)

- Outer astrometric orbits (confirmed + candidates, one per EB, inner pair not ellipsoidal): 241
- Epoch astrometry: yes
- i_m is folded to [0°, 90°]: astrometry leaves each node uncertain by 180°, so prograde and retrograde configurations are not told apart.

- nss_multiple_orbits columns: solution_id, source_id, solution_type, subtype, bit_index, correlations, obj_func_value, gof, significance, efficiency, bic, flags, rv_used, astrometric_jitter, astrometric_jitter_error, astrometric_n_obs_al, astrometric_n_good_obs_al, rv_n_obs_primary, rv_n_good_obs_primary, rv_n_obs_secondary, rv_n_good_obs_secondary, ra, ra_error, dec, dec_error, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, a_thiele_innes, a_thiele_innes_error, b_thiele_innes, b_thiele_innes_error, f_thiele_innes, f_thiele_innes_error, g_thiele_innes, g_thiele_innes_error, period, period_error, t_periastron, t_periastron_error, arg_periastron, arg_periastron_error, eccentricity, eccentricity_error, inclination, inclination_error, semi_major_axis, semi_major_axis_error, pos_ascending_node, pos_ascending_node_error, semi_amplitude_primary, semi_amplitude_primary_error, semi_amplitude_secondary, semi_amplitude_secondary_error, tuwe, tuwe_uncertainty_rescaled, a_thiele_innes2, a_thiele_innes2_error, b_thiele_innes2, b_thiele_innes2_error, f_thiele_innes2, f_thiele_innes2_error, g_thiele_innes2, g_thiele_innes2_error, period2, period2_error, t_periastron2, t_periastron2_error, arg_periastron2, arg_periastron2_error, eccentricity2, eccentricity2_error, inclination2, inclination2_error, semi_major_axis2, semi_major_axis2_error, pos_ascending_node2, pos_ascending_node2_error, semi_amplitude_primary2, semi_amplitude_primary2_error, acceleration_ra, acceleration_ra_error, acceleration_dec, acceleration_dec_error, derivative_acceleration_ra, derivative_acceleration_ra_error, derivative_acceleration_dec, derivative_acceleration_dec_error, center_of_mass_velocity, center_of_mass_velocity_error, first_derivative_velocity, first_derivative_velocity_error, second_derivative_velocity, second_derivative_velocity_error, third_derivative_velocity, third_derivative_velocity_error, fourth_derivative_velocity, fourth_derivative_velocity_error, velocity_scan_angle_sine1, velocity_scan_angle_sine1_error, velocity_scan_angle_cosine1, velocity_scan_angle_cosine1_error, velocity_scan_angle_sine2, velocity_scan_angle_sine2_error, velocity_scan_angle_cosine2, velocity_scan_angle_cosine2_error, degree_of_trend, largest_gap_in_phase, conf_spectro_period, f_statistics, mass_function, sb2_orth_corr_coeff, n_sucessive_empty_bins, n_edge_observations, n_significant_periods, highest_peaks_ratio, bootstrap_probability, bootstrap_probability2
- gaia_pair: 1 EBs
- epoch_fit: 34 EBs
- multiple: 20 EBs
- Check: where Gaia published the inner orbit, the edge-on fit's Ω1 differs from Gaia's by a median 3° (1 EBs; within 20°: 100%)
- Left out of the statistics: 37 fits with no i_m or an implied |B−β| above 0.6 (a wobble larger than two stars can make: the fit took up something else, e.g. a mis-modelled outer orbit, or the parallax is wrong). Listed below, not counted.

## Distribution (one value per EB)

- 17 EBs; median i_m 25°; below 10°: 18% (isotropic 1.5%); below 20°: 41% (isotropic 6%); 40–60° (Kozai–Lidov range): 12% (isotropic 27%)
- KS against isotropic (cos i_m uniform): D = 0.48, p = 0.0004

## Per EB

| eb_id | method | P1 (d) | P2 (d) | morphology | Ω1 (°) | i2 (°) | Ω2 (°) | i_m (°) | α1 (mas) | α1/σ | implied \|B−β\| |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC426541180.01 | multiple | 4.698 | 365 | detached | 78 ± nan | 94 | 75 | 3 (3–3) | nan | nan | nan |
| TIC166624433.01 | multiple | 2.483 | 180 | detached | 149 ± nan | 83 | 147 | 3 (3–3) | nan | nan | nan |
| TIC418292424.01 | epoch_fit | 3.364 | 1348 | detached | 34 ± 5 | 87 | 35 | 7 (4–11) | 0.691 | 12 | 1.89 |
| TIC370678161.01 | epoch_fit | 7.556 | 489 | detached | 5 ± 5 | 94 | 6 | 8 (4–13) | 0.215 | 13 | 0.56 |
| TIC387107961.01 | epoch_fit | 2.715 | 443 | detached | 7 ± 9 | 88 | 1 | 11 (6–17) | 0.078 | 7 | 0.76 |
| TIC5981829.01 | epoch_fit | 1.799 | 1160 | semidetached | 51 ± 5 | 100 | 55 | 12 (6–18) | 0.976 | 12 | 6.66 |
| TIC371839073.01 | gaia_pair | 3.796 | 131 | detached | 168 ± 3 | 94 | 162 | 13 (7–20) | nan | nan | nan |
| TIC371839073.01 | epoch_fit | 3.796 | 131 | detached | 171 ± 4 | 94 | 162 | 14 (7–20) | 0.103 | 8 | 0.24 |
| TIC455769191.01 | epoch_fit | 4.542 | 117 | detached | 64 ± 6 | 83 | 74 | 14 (8–20) | 0.113 | 9 | 0.31 |
| TIC167756615.01 | epoch_fit | 19.181 | 935 | detached | 169 ± 5 | 77 | 168 | 14 (8–21) | 0.136 | 11 | 0.27 |
| TIC435863262.01 | epoch_fit | 3.657 | 902 | detached | 3 ± 9 | 86 | 17 | 15 (8–23) | 0.146 | 7 | 1.22 |
| TIC123042728.01 | epoch_fit | 1.313 | 106 | semidetached | 29 ± 8 | 76 | 25 | 17 (10–23) | 0.148 | 7 | 0.56 |
| TIC284595199.01 | epoch_fit | 3.473 | 255 | detached | 135 ± 8 | 81 | 152 | 20 (13–28) | 0.119 | 8 | 0.38 |
| TIC144598282.01 | epoch_fit | 0.660 | 378 | overcontact | 171 ± 5 | 92 | 151 | 21 (16–26) | 0.069 | 7 | 0.62 |
| TIC255921197.01 | epoch_fit | 0.889 | 1047 | semidetached | 76 ± 8 | 87 | 98 | 23 (16–31) | 0.149 | 7 | 1.90 |
| TIC116417661.01 | epoch_fit | 2.278 | 352 | detached | 34 ± 8 | 92 | 10 | 25 (17–33) | 0.068 | 5 | 0.26 |
| TIC468754960.01 | epoch_fit | 14.498 | 945 | detached | 113 ± 10 | 114 | 116 | 26 (18–35) | 0.035 | 6 | 0.10 |
| TIC281341249.01 | epoch_fit | 4.383 | 946 | detached | 0 ± 8 | 92 | 334 | 27 (19–34) | 0.135 | 6 | 0.73 |
| TIC331947033.01 | epoch_fit | 3.025 | 219 | detached | 37 ± 7 | 93 | 8 | 30 (23–36) | 0.203 | 7 | 0.61 |
| TIC178857934.01 | epoch_fit | 1.427 | 940 | semidetached | 13 ± 6 | 95 | 44 | 31 (25–37) | 0.172 | 7 | 1.35 |
| TIC258351350.01 | epoch_fit | 0.773 | 385 | semidetached | 149 ± 10 | 112 | 125 | 34 (25–42) | 0.103 | 6 | 0.88 |
| TIC333868181.01 | epoch_fit | 15.616 | 2564 | detached | 141 ± 12 | 72 | 107 | 38 (28–48) | 0.068 | 6 | 0.09 |
| TIC409934687.01 | epoch_fit | 5.873 | 662 | detached | 152 ± 7 | 106 | 115 | 40 (33–46) | 0.068 | 8 | 0.18 |
| TIC237069277.01 | epoch_fit | 2.900 | 2270 | detached | 53 ± 9 | 71 | 94 | 45 (37–53) | 0.057 | 6 | 0.48 |
| TIC452955107.01 | epoch_fit | 0.388 | 451 | overcontact | 94 ± 6 | 132 | 69 | 48 (42–54) | 0.202 | 7 | 3.78 |
| TIC415469752.01 | multiple | 42.631 | 1784 | detached | 49 ± nan | 109 | 99 | 51 (51–51) | nan | nan | nan |
| TIC452786194.01 | epoch_fit | 1.020 | 1020 | overcontact | 39 ± 7 | 139 | 60 | 53 (46–60) | 0.297 | 10 | 3.68 |
| TIC412063998.01 | epoch_fit | 0.327 | 722 | overcontact | 136 ± 7 | 107 | 13 | 59 (52–65) | 0.091 | 7 | 2.82 |
| TIC1190662.01 | epoch_fit | 0.888 | 592 | detached | 160 ± 6 | 32 | 170 | 59 (52–66) | 0.326 | 7 | 3.04 |
| TIC169573910.01 | epoch_fit | 1.440 | 340 | semidetached | 85 ± 5 | 139 | 121 | 59 (49–69) | 0.245 | 7 | 2.04 |
| TIC278296621.01 | epoch_fit | 2.501 | 4359 | detached | 135 ± 8 | 53 | 8 | 61 (53–69) | 0.088 | 7 | 0.50 |
| TIC417728778.01 | epoch_fit | 3.431 | 806 | detached | 77 ± 14 | 31 | 94 | 61 (54–68) | 0.058 | 6 | 0.41 |
| TIC38215399.01 | epoch_fit | 2.434 | 873 | detached | 108 ± 3 | 31 | 133 | 63 (56–69) | 0.827 | 8 | 2.00 |
| TIC402918064.01 | epoch_fit | 1.281 | 747 | detached | 170 ± 5 | 136 | 297 | 66 (60–72) | 0.164 | 9 | 0.95 |
| TIC219900027.01 | epoch_fit | 0.515 | 1977 | semidetached | 60 ± 10 | 37 | 10 | 68 (61–75) | 0.104 | 5 | 3.34 |
| TIC150361911.01 | epoch_fit | 2.494 | 2438 | detached | 87 ± 6 | 24 | 147 | 78 (72–85) | 0.277 | 9 | 5.05 |
| TIC354535363.01 | epoch_fit | 1.800 | 381 | detached | 25 ± 15 | 136 | 123 | 82 (73–87) | 0.079 | 5 | 0.64 |
| TIC159636127.01 | epoch_fit | 0.815 | 292 | semidetached | 60 ± 9 | 101 | 323 | 82 (75–88) | 0.129 | 6 | 0.56 |
| TIC150388753.01 | multiple | 1.414 | 1064 | ellipsoidal | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC270204401.01 | multiple | 2.238 | 1193 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC409934687.01 | multiple | 5.873 | 667 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC229804573.01 | multiple | 1.464 | 724 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC77320223.01 | multiple | 8.606 | 208 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC434479378.01 | multiple | 1.566 | 190 | ellipsoidal | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC24972851.01 | multiple | 4.022 | 1611 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC38215399.01 | multiple | 2.434 | 869 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC423524230.01 | multiple | 2.581 | 132 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC143171265.01 | multiple | 1.141 | 169 | overcontact | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC455769191.01 | multiple | 4.542 | 117 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC396134795.01 | multiple | 2.589 | 1328 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC265274458.01 | multiple | 2.998 | 57 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC418292424.01 | multiple | 3.364 | 1358 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC316317026.01 | multiple | 3.551 | 1552 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC63192395.01 | multiple | 3.065 | 183 | semidetached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |
| TIC265613590.01 | multiple | 4.818 | 796 | detached | nan ± nan | nan | nan | nan (nan–nan) | nan | nan | nan |

Epoch fits kept: α1/σ ≥ 5, implied |B−β| ≤ 0.6 and the free-phase cosine terms below half the sine ones. implied |B−β| = α1 / (a1 · parallax): the secondary's mass share minus its light share; values above ~0.5 are unphysical for two stars and flag a bad fit or a wrong parallax.

