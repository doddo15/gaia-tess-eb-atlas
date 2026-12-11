# Gaia DR4 orbit solutions for tess_mms EBs: 249 (solution, EB) pairs

- nss_two_body_orbit: 204 sources (the cross-match memberships say 204)
  - columns used: solution_type=solution_type, period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, k2=semi_amplitude_secondary, k2_error=semi_amplitude_secondary_error, mass_ratio=mass_ratio, inclination=inclination, significance=significance, goodness_of_fit=gof, t_periastron=t_periastron, node=pos_ascending_node, a0=semi_major_axis, parallax=parallax, flags=flags
  - all columns: solution_id, source_id, solution_type, original_solution_types, subtype, bit_index, obj_func_value, gof, significance, efficiency, bic, flags, correlations, astrometric_n_obs_al, astrometric_n_good_obs_al, ra, ra_error, dec, dec_error, parallax, parallax_error, pmra, pmra_error, pmdec, pmdec_error, period, period_error, t_periastron, t_periastron_error, eccentricity, eccentricity_error, inclination, inclination_error, arg_periastron, arg_periastron_error, pos_ascending_node, pos_ascending_node_error, semi_major_axis, semi_major_axis_error, a_thiele_innes, a_thiele_innes_error, b_thiele_innes, b_thiele_innes_error, f_thiele_innes, f_thiele_innes_error, g_thiele_innes, g_thiele_innes_error, astrometric_jitter, astrometric_jitter_error, ref_flux_g, flux_factor_cms_vim, flux_factor_cms_vim_error, tuwe_uncertainty_rescaled, tuwe, rv_used, rv_used_in_astrometry, rv_n_obs_primary, rv_n_good_obs_primary, rv_n_obs_secondary, rv_n_good_obs_secondary, center_of_mass_velocity, center_of_mass_velocity_error, semi_amplitude_primary, semi_amplitude_primary_error, semi_amplitude_secondary, semi_amplitude_secondary_error, velocity_scan_angle_sine1, velocity_scan_angle_sine1_error, velocity_scan_angle_cosine1, velocity_scan_angle_cosine1_error, velocity_scan_angle_sine2, velocity_scan_angle_sine2_error, velocity_scan_angle_cosine2, velocity_scan_angle_cosine2_error, largest_gap_in_phase, conf_spectro_period, f_statistics, mass_function, sb2_orth_corr_coeff, n_sucessive_empty_bins, n_edge_observations, n_significant_periods, highest_peaks_ratio, bootstrap_probability, phot_g_n_obs, phot_g_n_good_obs, esinw, esinw_error, ecosw, ecosw_error, mass_ratio, mass_ratio_error, fill_factor_primary, fill_factor_primary_error, fill_factor_secondary, fill_factor_secondary_error, temperature_primary, temperature_primary_error, temperature_secondary, temperature_secondary_error, temperature_ratio, temperature_ratio_error, temperature_ratio_definition, r_pole_sum, r_l1_point_sum, r_sphere_sum, eclipse_time_primary, eclipse_time_secondary, eclipse_duration_primary, eclipse_duration_secondary, g_luminosity_ratio, g_rank, bp_rank, rp_rank
- rvs_two_body_orbit: 2 sources (the cross-match memberships say 2)
  - columns used: period=period, period_error=period_error, eccentricity=eccentricity, eccentricity_error=eccentricity_error, omega=arg_periastron, gamma=center_of_mass_velocity, k1=semi_amplitude_primary, k1_error=semi_amplitude_primary_error, inclination=inclination, t_periastron=t_periastron; not found: solution_type, k2, k2_error, mass_ratio, significance, goodness_of_fit, node, a0, parallax, flags
  - all columns: solution_id, source_id, rv_nb_combined_transits, rv_nb_deblended_transits, center_of_mass_velocity, center_of_mass_velocity_error, semi_amplitude_primary, semi_amplitude_primary_error, period, period_error, t_periastron, t_periastron_error, center_of_mass_vel_semi_ampl_corr, max_line_integral, max_line_integral_error, eccentricity, eccentricity_error, arg_periastron, arg_periastron_error, inclination, inclination_error

Host: *confirmed* = the triage sees the TESS eclipse in Gaia (consistent, deeper, shallower); *wrong star* = off target; *unknown* = the photometry cannot tell (mostly not_covered: too few Gaia points in eclipse, common for the long periods RV orbits favour).
Period: *match* = Gaia P equals TESS P or a simple multiple (within 1% or 3σ); *outer* = Gaia P more than 5× TESS P (an outer orbit, i.e. a third body, or a spurious solution); *other* = neither.

| table | solution type | N | host confirmed / unknown / wrong star | period match (×1 / other alias) | outer | other | both K |
|---|---|---|---|---|---|---|---|
| nss_two_body_orbit | AstroSpectroSB1 | 2 | 0 / 2 / 0 | 1 (1 / 0) | 1 | 0 | 0 |
| nss_two_body_orbit | EclipsingBinary | 102 | 0 / 102 / 0 | 100 (88 / 12) | 0 | 2 | 0 |
| nss_two_body_orbit | Orbital | 83 | 0 / 83 / 0 | 1 (1 / 0) | 81 | 1 | 0 |
| nss_two_body_orbit | OrbitalAlternative | 44 | 0 / 44 / 0 | 7 (5 / 2) | 37 | 0 | 0 |
| nss_two_body_orbit | OrbitalPoorlyConstrained | 13 | 0 / 13 / 0 | 0 (0 / 0) | 13 | 0 | 0 |
| nss_two_body_orbit | SB1 | 3 | 0 / 3 / 0 | 3 (2 / 1) | 0 | 0 | 0 |
| rvs_two_body_orbit | RVS | 2 | 0 / 2 / 0 | 0 (0 / 0) | 2 | 0 | 0 |

Period relation by triage class:

| triage class | match | outer | other |
|---|---|---|---|
| not_triaged | 112 | 134 | 3 |

## Period matches TESS, host not ruled out (epoch-RV refit targets): 112

First 60 (double-lined first, then by Gaia significance); all of them are in orbits.csv.

| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC236387002.01 | 1303675097215915264 | 14.4017 | 7.2012 | 0.500 | 0.362 | 10.7 | nan | nan | nan | 0.000748 | not_triaged |
| TIC142588954.01 | 1080288664125447424 | 41.0324 | 41.0207 | 1.000 | 0.278 | nan | nan | nan | nan | nan | not_triaged |
| TIC142588954.01 | 1080288664125447424 | 41.0324 | 41.0119 | 1.000 | 0.278 | 19.2 | nan | nan | nan | 0.0269 | not_triaged |
| TIC236387002.01 | 1303675097215915264 | 14.4017 | 7.2042 | 0.500 | 0.303 | nan | nan | nan | nan | nan | not_triaged |
| TIC429326013.01 | 3551910607736786816 | 0.7773 | 0.7773 | 1.000 | 0.058 | 60.5 | nan | nan | nan | 0.0177 | not_triaged |
| TIC188043856.01 | 5455592086448314496 | 10.7342 | 10.7363 | 1.000 | 0.203 | nan | nan | nan | nan | nan | not_triaged |
| TIC219225507.01 | 4830261237744785408 | 22.3440 | 22.3493 | 1.000 | 0.206 | 32.2 | nan | nan | nan | 0.0723 | not_triaged |
| TIC188043856.01 | 5455592086448314496 | 10.7342 | 10.7363 | 1.000 | 0.201 | nan | nan | nan | nan | nan | not_triaged |
| TIC209456799.01 | 5058804419024715776 | 3.6946 | 3.6941 | 1.000 | 0.055 | nan | nan | nan | nan | nan | not_triaged |
| TIC147469424.01 | 4952432956868994944 | 5.5131 | 5.5107 | 1.000 | 0.001 | nan | nan | nan | nan | nan | not_triaged |
| TIC311234639.01 | 1636502837516468864 | 58.5027 | 29.2953 | 0.501 | 0.618 | nan | nan | nan | nan | nan | not_triaged |
| TIC270275404.01 | 6357798963958598272 | 5.2608 | 5.2588 | 1.000 | 0.409 | nan | nan | nan | nan | nan | not_triaged |
| TIC113647994.01 | 6738452054160421504 | 0.7445 | 0.3722 | 0.500 | 0.260 | nan | nan | nan | nan | nan | not_triaged |
| TIC114809014.01 | 2337110993899783552 | 2.4515 | 1.2258 | 0.500 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC118010925.01 | 6651927670242125568 | 1.4596 | 0.7298 | 0.500 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC137960201.01 | 125832547385764608 | 0.7219 | 0.7218 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC138547461.01 | 3439461973016924800 | 0.5215 | 0.5215 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC147283100.01 | 6563460621069146240 | 0.8223 | 0.4112 | 0.500 | 0.204 | nan | nan | nan | nan | nan | not_triaged |
| TIC152069106.01 | 2341429566336342144 | 0.9115 | 0.9115 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC152825734.01 | 6543142367741479552 | 1.0842 | 1.0842 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC15323997.01 | 1847262139772781184 | 0.8987 | 0.8987 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC154844452.01 | 6603027646505231744 | 1.5698 | 1.5698 | 1.000 | 0.325 | nan | nan | nan | nan | nan | not_triaged |
| TIC155147123.01 | 783978526776035200 | 0.8023 | 0.8023 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC158456056.01 | 5394040188574855168 | 1.7104 | 1.7104 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC158636511.01 | 4916167833569708928 | 1.2838 | 1.2838 | 1.000 | 0.253 | nan | nan | nan | nan | nan | not_triaged |
| TIC162492287.01 | 1403613080614076928 | 0.5683 | 0.5683 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC165407465.01 | 1503770755884281344 | 1.5875 | 1.5875 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC166282532.01 | 6659341367907236736 | 0.4785 | 0.4785 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC167452587.01 | 2486305822616419072 | 0.3200 | 0.3200 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC169252381.01 | 3777247471374680064 | 1.1451 | 0.5726 | 0.500 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC170750388.01 | 4872533336664079232 | 0.5738 | 0.5738 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC17436458.01 | 1323663363910758656 | 0.9713 | 0.9713 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC174830869.01 | 3457386039775311872 | 0.4182 | 0.4182 | 1.000 | 0.067 | nan | nan | nan | nan | nan | not_triaged |
| TIC175411356.01 | 6548831928098309120 | 1.4542 | 1.4542 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC18033544.01 | 1896174326850138624 | 0.4745 | 0.4746 | 1.000 | 0.036 | nan | nan | nan | nan | nan | not_triaged |
| TIC188464850.01 | 719966849594086400 | 1.7842 | 1.7842 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC196691743.01 | 373182359661775488 | 0.7349 | 0.7350 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC198152576.01 | 1499350684780991616 | 0.4547 | 0.4547 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC200467347.01 | 1983641095319078144 | 2.4571 | 2.4593 | 1.001 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC206363134.01 | 6497503014462967040 | 0.9565 | 0.9565 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC21537816.01 | 4808634531221454592 | 2.2883 | 2.2883 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC220501232.01 | 6493920221464025856 | 3.2218 | 3.2218 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC231086066.01 | 4653300201383496576 | 0.3242 | 0.3242 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC23221200.01 | 5181710337036686848 | 1.3713 | 1.3713 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC232636248.01 | 2147802373230396800 | 0.3308 | 0.3307 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC233089927.01 | 2161024893906539136 | 0.6195 | 0.6195 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC234351107.01 | 3142963028907383936 | 0.3734 | 0.3734 | 1.000 | 0.086 | nan | nan | nan | nan | nan | not_triaged |
| TIC235385233.01 | 3157535715504578944 | 0.4096 | 0.4096 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC240871299.01 | 401783921276657152 | 2.5613 | 2.5626 | 1.001 | 0.065 | nan | nan | nan | nan | nan | not_triaged |
| TIC245002119.01 | 6080774638525828608 | 0.5810 | 0.5810 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC250131338.01 | 3252605057117991552 | 0.6609 | 0.6609 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC252304087.01 | 283736779506027904 | 0.5549 | 0.5549 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC252601488.01 | 1989081375777042816 | 0.4193 | 0.4192 | 1.000 | 0.079 | nan | nan | nan | nan | nan | not_triaged |
| TIC25681445.01 | 2806799988800914816 | 0.4822 | 0.4822 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC261541936.01 | 6380793497306639232 | 0.2475 | 0.2475 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC262547537.01 | 4935678289447158656 | 4.0285 | 4.0285 | 1.000 | 0.258 | nan | nan | nan | nan | nan | not_triaged |
| TIC263999548.01 | 3156337247829775872 | 0.5115 | 0.5115 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC267253153.01 | 5572837512442707840 | 1.6649 | 1.6649 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |
| TIC267687708.01 | 361418890914024320 | 0.4185 | 0.4185 | 1.000 | 0.104 | nan | nan | nan | nan | nan | not_triaged |
| TIC273241709.01 | 2079336952408224512 | 0.5741 | 0.5741 | 1.000 | 0.000 | nan | nan | nan | nan | nan | not_triaged |

## Gaia period > 5× TESS: outer-orbit candidates: 134

First 60 (double-lined first, then by Gaia significance); all of them are in orbits.csv.

| eb_id | DR4 source | P TESS (d) | P Gaia (d) | ratio | e | K1 | K2 | M1 sin³i | M2 sin³i | f(M) | class |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TIC23177901.01 | 4591830663796330624 | 1.7904 | 538.5088 | 300.783 | 0.247 | nan | nan | nan | nan | nan | not_triaged |
| TIC23177901.01 | 4591830663796330624 | 1.7904 | 538.5071 | 300.782 | 0.247 | nan | nan | nan | nan | nan | not_triaged |
| TIC52280468.01 | 5583372517465364352 | 1.1365 | 551.5979 | 485.341 | 0.120 | nan | nan | nan | nan | nan | not_triaged |
| TIC337470211.01 | 2202055163171084160 | 1.3238 | 1547.4199 | 1168.918 | 0.234 | nan | nan | nan | nan | nan | not_triaged |
| TIC52280468.01 | 5583372517465364352 | 1.1365 | 551.7018 | 485.432 | 0.108 | nan | nan | nan | nan | nan | not_triaged |
| TIC177653671.01 | 3052929587993510400 | 9.6779 | 1500.9129 | 155.086 | 0.114 | nan | nan | nan | nan | nan | not_triaged |
| TIC177653671.01 | 3052929587993510400 | 9.6779 | 1500.5779 | 155.052 | 0.114 | nan | nan | nan | nan | nan | not_triaged |
| TIC235726293.01 | 4536561787682686464 | 1.9550 | 117.2563 | 59.977 | 0.406 | 31.0 | nan | nan | nan | 0.276 | not_triaged |
| TIC1527118.01 | 4825370025909003008 | 0.5318 | 1186.6448 | 2231.437 | 0.263 | nan | nan | nan | nan | nan | not_triaged |
| TIC235726293.01 | 4536561787682686464 | 1.9550 | 117.2163 | 59.957 | 0.404 | nan | nan | nan | nan | nan | not_triaged |
| TIC1527118.01 | 4825370025909003008 | 0.5318 | 1186.6252 | 2231.400 | 0.263 | nan | nan | nan | nan | nan | not_triaged |
| TIC459216424.01 | 1685984640337208960 | 1.2701 | 806.3348 | 634.874 | 0.176 | nan | nan | nan | nan | nan | not_triaged |
| TIC311555090.01 | 264058029628824448 | 2.8335 | 1487.1707 | 524.858 | 0.459 | nan | nan | nan | nan | nan | not_triaged |
| TIC470675234.01 | 2304853521764661504 | 9.9858 | 427.6337 | 42.824 | 0.060 | nan | nan | nan | nan | nan | not_triaged |
| TIC404450020.01 | 6355286408090324736 | 0.3118 | 143.8835 | 461.411 | 0.058 | nan | nan | nan | nan | nan | not_triaged |
| TIC311555090.01 | 264058029628824448 | 2.8335 | 1488.0481 | 525.168 | 0.458 | nan | nan | nan | nan | nan | not_triaged |
| TIC404450020.01 | 6355286408090324736 | 0.3118 | 143.8845 | 461.414 | 0.058 | nan | nan | nan | nan | nan | not_triaged |
| TIC134226331.01 | 5559311698356635648 | 5.2007 | 1001.5526 | 192.581 | 0.128 | nan | nan | nan | nan | nan | not_triaged |
| TIC323011102.01 | 2277635592455626880 | 2.7431 | 1254.1745 | 457.208 | 0.104 | nan | nan | nan | nan | nan | not_triaged |
| TIC146708996.01 | 4755162119666268288 | 1.7686 | 996.6343 | 563.513 | 0.057 | nan | nan | nan | nan | nan | not_triaged |
| TIC429326013.01 | 3551910607736786816 | 0.7773 | 362.1401 | 465.880 | 0.468 | nan | nan | nan | nan | nan | not_triaged |
| TIC335795708.01 | 2218229116650064512 | 0.8679 | 1836.5618 | 2115.984 | 0.306 | nan | nan | nan | nan | nan | not_triaged |
| TIC418337130.01 | 5770780391769867520 | 2.7239 | 1542.1398 | 566.158 | 0.298 | nan | nan | nan | nan | nan | not_triaged |
| TIC73349256.01 | 1090411798964925056 | 2.7319 | 258.8853 | 94.764 | 0.152 | nan | nan | nan | nan | nan | not_triaged |
| TIC157472440.01 | 4608727649251412864 | 3.2184 | 1191.2328 | 370.130 | 0.229 | nan | nan | nan | nan | nan | not_triaged |
| TIC71213561.01 | 1028960845704998144 | 2.6426 | 1702.1096 | 644.096 | 0.153 | nan | nan | nan | nan | nan | not_triaged |
| TIC429326013.01 | 3551910607736786816 | 0.7773 | 362.1378 | 465.877 | 0.468 | nan | nan | nan | nan | nan | not_triaged |
| TIC150431617.01 | 5481615224574800128 | 0.6540 | 1045.3652 | 1598.498 | 0.415 | nan | nan | nan | nan | nan | not_triaged |
| TIC71213561.01 | 1028960845704998144 | 2.6426 | 1701.5486 | 643.884 | 0.153 | nan | nan | nan | nan | nan | not_triaged |
| TIC279148155.01 | 5881878173442542976 | 3.0279 | 522.7164 | 172.633 | 0.121 | nan | nan | nan | nan | nan | not_triaged |
| TIC34380001.01 | 5411474354193435904 | 1.2630 | 399.1857 | 316.060 | 0.506 | nan | nan | nan | nan | nan | not_triaged |
| TIC150431617.01 | 5481615224574800128 | 0.6540 | 1045.3212 | 1598.431 | 0.415 | nan | nan | nan | nan | nan | not_triaged |
| TIC34380001.01 | 5411474354193435904 | 1.2630 | 399.2284 | 316.094 | 0.510 | nan | nan | nan | nan | nan | not_triaged |
| TIC440863085.01 | 6226056610293841792 | 11.3696 | 1014.6985 | 89.247 | 0.434 | nan | nan | nan | nan | nan | not_triaged |
| TIC326104140.01 | 2344938863854565888 | 6.7641 | 1371.9547 | 202.828 | 0.700 | nan | nan | nan | nan | nan | not_triaged |
| TIC178952820.01 | 4891526266162961280 | 0.3424 | 787.7360 | 2300.577 | 0.224 | nan | nan | nan | nan | nan | not_triaged |
| TIC79376773.01 | 2922506893096762240 | 2.0722 | 1974.3480 | 952.776 | 0.821 | nan | nan | nan | nan | nan | not_triaged |
| TIC453943842.01 | 5244655281795602304 | 0.4976 | 1125.3179 | 2261.446 | 0.173 | nan | nan | nan | nan | nan | not_triaged |
| TIC170891827.01 | 5758659650460071552 | 1.3278 | 925.4566 | 696.980 | 0.454 | nan | nan | nan | nan | nan | not_triaged |
| TIC396813774.01 | 1104190260207188608 | 1.4754 | 1493.7247 | 1012.446 | 0.401 | nan | nan | nan | nan | nan | not_triaged |
| TIC79376773.01 | 2922506893096762240 | 2.0722 | 1974.3710 | 952.787 | 0.821 | nan | nan | nan | nan | nan | not_triaged |
| TIC152825734.01 | 6543142367741479552 | 1.0842 | 810.6703 | 747.707 | 0.709 | nan | nan | nan | nan | nan | not_triaged |
| TIC152825734.01 | 6543142367741479552 | 1.0842 | 810.6620 | 747.699 | 0.709 | nan | nan | nan | nan | nan | not_triaged |
| TIC49090604.01 | 5450381397764824320 | 2.3162 | 472.3665 | 203.937 | 0.265 | nan | nan | nan | nan | nan | not_triaged |
| TIC453943842.01 | 5244655281795602304 | 0.4976 | 1125.3354 | 2261.481 | 0.173 | nan | nan | nan | nan | nan | not_triaged |
| TIC46880405.01 | 5741921956749387776 | 2.9216 | 500.3250 | 171.252 | 0.127 | nan | nan | nan | nan | nan | not_triaged |
| TIC381805454.01 | 141636549566297344 | 2.1607 | 1672.7591 | 774.182 | 0.381 | nan | nan | nan | nan | nan | not_triaged |
| TIC316835674.01 | 2987308947333040896 | 0.5553 | 319.4138 | 575.167 | 0.414 | nan | nan | nan | nan | nan | not_triaged |
| TIC148675222.01 | 785631470710436480 | 1.0444 | 715.1663 | 684.768 | 0.668 | nan | nan | nan | nan | nan | not_triaged |
| TIC88616571.01 | 1798731002191087872 | 4.0751 | 595.5348 | 146.138 | 0.276 | nan | nan | nan | nan | nan | not_triaged |
| TIC364543797.01 | 5807660863629808640 | 1.5029 | 1155.7803 | 769.055 | 0.391 | nan | nan | nan | nan | nan | not_triaged |
| TIC354672205.01 | 4938509050852020608 | 1.3741 | 1197.0899 | 871.201 | 0.355 | nan | nan | nan | nan | nan | not_triaged |
| TIC88616571.01 | 1798731002191087872 | 4.0751 | 595.5207 | 146.135 | 0.277 | nan | nan | nan | nan | nan | not_triaged |
| TIC51254771.01 | 5754527170367808256 | 1.2986 | 1348.6872 | 1038.573 | 0.481 | nan | nan | nan | nan | nan | not_triaged |
| TIC170891827.01 | 5758659650460071552 | 1.3278 | 930.6140 | 700.864 | 0.345 | nan | nan | nan | nan | nan | not_triaged |
| TIC347763982.01 | 507241483116751488 | 3.1001 | 703.6958 | 226.989 | 0.413 | nan | nan | nan | nan | nan | not_triaged |
| TIC147283100.01 | 6563460621069146240 | 0.8223 | 330.2094 | 401.561 | 0.242 | nan | nan | nan | nan | nan | not_triaged |
| TIC365050914.01 | 2188705511456309120 | 1.8007 | 212.8661 | 118.210 | 0.479 | nan | nan | nan | nan | nan | not_triaged |
| TIC365050914.01 | 2188705511456309120 | 1.8007 | 212.8708 | 118.213 | 0.478 | nan | nan | nan | nan | nan | not_triaged |
| TIC76282710.01 | 6210589372207557888 | 22.6968 | 975.0473 | 42.960 | 0.626 | nan | nan | nan | nan | nan | not_triaged |

## On EBs the triage calls off target (RVs may be of another star): 0

