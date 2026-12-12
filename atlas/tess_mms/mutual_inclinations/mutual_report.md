# Mutual inclinations of TESS EB triples (3 EBs)

- Outer astrometric orbits (confirmed + candidates, one per EB, inner pair not ellipsoidal): 76
- Epoch astrometry: yes
- i_m is folded to [0°, 90°]: astrometry leaves each node uncertain by 180°, so prograde and retrograde configurations are not told apart.

- nss_multiple_orbits columns: solution_id, source_id, solution_type, subtype, bit_index, correlations, obj_func_value, gof, significance, efficiency, bic, flags, rv_used, astrometric_jitter, astrometric_jitter_error, astrometric_n_obs_al, astrometric_n_good_obs_al, rv_n_obs_primary, rv_n_good_obs_primary, rv_n_obs_secondary, rv_n_good_obs_secondary, ra, ra_error, dec, dec_error, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, a_thiele_innes, a_thiele_innes_error, b_thiele_innes, b_thiele_innes_error, f_thiele_innes, f_thiele_innes_error, g_thiele_innes, g_thiele_innes_error, period, period_error, t_periastron, t_periastron_error, arg_periastron, arg_periastron_error, eccentricity, eccentricity_error, inclination, inclination_error, semi_major_axis, semi_major_axis_error, pos_ascending_node, pos_ascending_node_error, semi_amplitude_primary, semi_amplitude_primary_error, semi_amplitude_secondary, semi_amplitude_secondary_error, tuwe, tuwe_uncertainty_rescaled, a_thiele_innes2, a_thiele_innes2_error, b_thiele_innes2, b_thiele_innes2_error, f_thiele_innes2, f_thiele_innes2_error, g_thiele_innes2, g_thiele_innes2_error, period2, period2_error, t_periastron2, t_periastron2_error, arg_periastron2, arg_periastron2_error, eccentricity2, eccentricity2_error, inclination2, inclination2_error, semi_major_axis2, semi_major_axis2_error, pos_ascending_node2, pos_ascending_node2_error, semi_amplitude_primary2, semi_amplitude_primary2_error, acceleration_ra, acceleration_ra_error, acceleration_dec, acceleration_dec_error, derivative_acceleration_ra, derivative_acceleration_ra_error, derivative_acceleration_dec, derivative_acceleration_dec_error, center_of_mass_velocity, center_of_mass_velocity_error, first_derivative_velocity, first_derivative_velocity_error, second_derivative_velocity, second_derivative_velocity_error, third_derivative_velocity, third_derivative_velocity_error, fourth_derivative_velocity, fourth_derivative_velocity_error, velocity_scan_angle_sine1, velocity_scan_angle_sine1_error, velocity_scan_angle_cosine1, velocity_scan_angle_cosine1_error, velocity_scan_angle_sine2, velocity_scan_angle_sine2_error, velocity_scan_angle_cosine2, velocity_scan_angle_cosine2_error, degree_of_trend, largest_gap_in_phase, conf_spectro_period, f_statistics, mass_function, sb2_orth_corr_coeff, n_sucessive_empty_bins, n_edge_observations, n_significant_periods, highest_peaks_ratio, bootstrap_probability, bootstrap_probability2
- gaia_pair: 0 EBs
- epoch_fit: 3 EBs
- multiple: 0 EBs
- Left out of the statistics: 1 fits with no i_m or an implied |B−β| above 0.6 (a wobble larger than two stars can make: the fit took up something else, e.g. a mis-modelled outer orbit, or the parallax is wrong). Listed below, not counted.

## Per EB

| eb_id | method | P1 (d) | P2 (d) | morphology | Ω1 (°) | i2 (°) | Ω2 (°) | i_m (°) | α1 (mas) | α1/σ | implied \|B−β\| |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC235726293.01 | epoch_fit | 1.955 | 117 | detached | 2 ± 4 | 94 | 8 | 9 (5–14) | 0.206 | 11 | 0.50 |
| TIC51254771.01 | epoch_fit | 1.299 | 1349 | detached | 122 ± 8 | 84 | 131 | 14 (7–20) | 0.336 | 6 | 2.89 |
| TIC404450020.01 | epoch_fit | 0.312 | 144 | unknown | 14 ± 10 | 72 | 25 | 23 (15–29) | 0.055 | 5 | 0.58 |

Epoch fits kept: α1/σ ≥ 4, implied |B−β| ≤ 0.6 and the free-phase cosine terms below half the sine ones. implied |B−β| = α1 / (a1 · parallax): the secondary's mass share minus its light share; values above ~0.5 are unphysical for two stars and flag a bad fit or a wrong parallax.

