# Epoch-RV fits on TESS ephemerides: 228 EBs (0 double-lined, 228 single-lined)

- Times: auto: 40 strongest short-period systems; capped χ² 11189 with the correction added, 11221 without; 'add' fits better in 21 of 40 -> adding obs_time_bary_corr
- Transits left out: 621 inside TESS eclipses, 0 velocities where the lines are blended, 93 outliers
- Gaia's errors scaled up by a median 4.77 (so the circular fit has χ²ν ≥ 1)
- Eccentric orbit preferred (ΔBIC > 10 with the TESS priors): 1; at the e limit set by the eclipse width (flagged): 0
- Components relabelled (Gaia's primary is eclipsed at the secondary eclipse): 0
- Single-lined fits with K1 < 0 (visible star eclipsed at the secondary eclipse, or times off): 98
- Double-lined fits whose two K have opposite signs (not a clean SB2 fit): 0
- Period doubled (2 × TESS fits better): 0
- Gaia's RVS template cooler than 4000 K for a star (M dwarf; RVS velocities less reliable): 0
- RV curve shifted from the TESS ephemeris (> 0.01 of the orbit, capped Δχ² > 25): 59 (ephemeris off at the Gaia epochs, a time-system problem, or a third body)
- Not flagged (raw χ²ν < 10, no sign problem, e not at its limit): 42

- K1 ours / Gaia's: median 0.990, 16–84% 0.989–0.991 (2 EBs)

## Not flagged, but a K differs from Gaia's by more than 10%: 0


## Flagged fits (not in the mass table): 186

| eb_id | P (d) | e | K1 | K2 | err scale | RV shift (phase) | why | class |
|---|---|---|---|---|---|---|---|---|
| TIC236387002.01 | 14.4017 | 0.000 | -1.1 | nan | 6.5 | -0.164 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC142588954.01 | 41.0324 | 0.209 | 18.5 | nan | 2.4 | +0.044 | RV curve shifted | not_triaged |
| TIC10838766.01 | 1.0983 | 0.000 | -1.2 | nan | 1.3 | -0.192 | K1 < 0 | not_triaged |
| TIC113355522.01 | 2.4459 | 0.000 | 18.0 | nan | 6.1 | -0.192 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC11756637.01 | 4.3064 | 0.000 | 8.3 | nan | 11.6 | -0.220 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC121106484.01 | 1.3021 | 0.000 | 13.6 | nan | 7.0 | +0.132 | raw χ²ν ≥ 10 | not_triaged |
| TIC124777394.01 | 5.9312 | 0.000 | 6.8 | nan | 8.8 | -0.136 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC130572888.01 | 9.6047 | 0.000 | -50.2 | nan | 8.1 | +0.100 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC134197519.01 | 0.4078 | 0.000 | -0.8 | nan | 5.6 | +0.144 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC137708416.01 | 2.9176 | 0.000 | 1.2 | nan | 7.6 | -0.162 | raw χ²ν ≥ 10 | not_triaged |
| TIC139705755.01 | 3.2711 | 0.000 | 2.7 | nan | 4.8 | +0.132 | raw χ²ν ≥ 10 | not_triaged |
| TIC139825941.01 | 3.9517 | 0.000 | -2.6 | nan | 9.6 | -0.122 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC142409400.01 | 1.3869 | 0.000 | 1.1 | nan | 3.6 | +0.172 | raw χ²ν ≥ 10 | not_triaged |
| TIC142541141.01 | 0.5154 | 0.000 | -12.2 | nan | 13.6 | -0.122 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC144700903.01 | 4.6528 | 0.000 | -0.7 | nan | 1.0 | -0.140 | K1 < 0 | not_triaged |
| TIC146321658.01 | 2.9294 | 0.000 | 45.4 | nan | 8.5 | -0.036 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC146712645.01 | 3.0429 | 0.000 | -25.3 | nan | 10.1 | +0.124 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC147469424.01 | 5.5131 | 0.000 | 42.7 | nan | 6.8 | +0.076 | raw χ²ν ≥ 10 | not_triaged |
| TIC147938054.01 | 3.8572 | 0.000 | 42.0 | nan | 9.3 | -0.120 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC147949732.01 | 4.2402 | 0.000 | -2.6 | nan | 1.4 | +0.184 | K1 < 0 | not_triaged |
| TIC147952897.01 | 1.4206 | 0.000 | 16.1 | nan | 10.1 | -0.072 | raw χ²ν ≥ 10 | not_triaged |
| TIC148442084.01 | 2.0951 | 0.000 | -43.0 | nan | 10.6 | -0.046 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC150068381.01 | 1.0683 | 0.000 | 8.2 | nan | 7.0 | -0.184 | raw χ²ν ≥ 10 | not_triaged |
| TIC150431617.01 | 0.6540 | 0.000 | 71.3 | nan | 10.9 | -0.236 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC152825734.01 | 1.0842 | 0.000 | 35.3 | nan | 5.7 | -0.214 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC156407928.01 | 6.6721 | 0.000 | 27.3 | nan | 3.2 | +0.050 | raw χ²ν ≥ 10 | not_triaged |
| TIC157345574.01 | 0.3686 | 0.000 | -7.1 | nan | 27.0 | +0.022 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC157669515.01 | 0.8668 | 0.000 | -49.3 | nan | 10.5 | +0.216 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC159949427.01 | 1.8745 | 0.000 | 26.3 | nan | 4.7 | +0.196 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC161221472.01 | 21.5073 | 0.000 | -12.7 | nan | 12.3 | -0.102 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC165166610.01 | 9.7140 | 0.000 | -23.2 | nan | 7.5 | +0.058 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC165225140.01 | 1.3550 | 0.000 | -16.2 | nan | 4.7 | +0.022 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC165407465.01 | 1.5875 | 0.000 | 23.9 | nan | 11.1 | -0.046 | raw χ²ν ≥ 10 | not_triaged |
| TIC165470799.01 | 1.5653 | 0.000 | 61.4 | nan | 4.4 | +0.078 | raw χ²ν ≥ 10 | not_triaged |
| TIC16773734.01 | 0.7281 | 0.000 | 84.0 | nan | 4.6 | +0.022 | raw χ²ν ≥ 10 | not_triaged |
| TIC169530814.01 | 0.4534 | 0.000 | 25.5 | nan | 8.8 | +0.244 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC170891827.01 | 1.3278 | 0.000 | -16.7 | nan | 2.0 | -0.114 | K1 < 0 | not_triaged |
| TIC171315849.01 | 1.5145 | 0.000 | 39.6 | nan | 7.7 | +0.124 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC172496091.01 | 1.8474 | 0.000 | 50.4 | nan | 4.3 | +0.146 | raw χ²ν ≥ 10 | not_triaged |
| TIC175385241.01 | 5.5603 | 0.000 | -38.2 | nan | 9.5 | +0.230 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC177748552.01 | 3.3454 | 0.000 | -19.7 | nan | 4.8 | +0.202 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC190281718.01 | 3.7460 | 0.000 | -12.3 | nan | 3.1 | +0.004 | K1 < 0 | not_triaged |
| TIC191694822.01 | 5.2933 | 0.000 | 31.3 | nan | 15.5 | +0.000 | raw χ²ν ≥ 10 | not_triaged |
| TIC192626884.01 | 3.6453 | 0.000 | -173.1 | nan | 24.1 | +0.246 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC20039432.01 | 1.9442 | 0.000 | 61.5 | nan | 8.0 | -0.240 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC201177276.01 | 10.9387 | 0.000 | -1.2 | nan | 1.0 | -0.150 | K1 < 0 | not_triaged |
| TIC204546795.01 | 2.3741 | 0.000 | -46.4 | nan | 7.1 | +0.026 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC206540634.01 | 11.6225 | 0.000 | -50.6 | nan | 11.3 | -0.072 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC207394908.01 | 1.3011 | 0.000 | -35.5 | nan | 8.6 | -0.140 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC207441421.01 | 14.0775 | 0.000 | 2.7 | nan | 5.7 | -0.104 | raw χ²ν ≥ 10 | not_triaged |
| TIC208351772.01 | 5.0660 | 0.000 | 0.8 | nan | 5.7 | -0.044 | raw χ²ν ≥ 10 | not_triaged |
| TIC208845804.01 | 0.3032 | 0.000 | -1.9 | nan | 2.6 | -0.164 | K1 < 0 | not_triaged |
| TIC209456799.01 | 3.6946 | 0.000 | 43.8 | nan | 4.5 | +0.012 | raw χ²ν ≥ 10 | not_triaged |
| TIC211170874.01 | 1.8041 | 0.000 | 19.9 | nan | 6.4 | +0.208 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC212383079.01 | 0.6198 | 0.000 | -3.3 | nan | 1.1 | -0.176 | K1 < 0 | not_triaged |
| TIC218983424.01 | 1.8448 | 0.000 | -10.7 | nan | 3.4 | -0.186 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC219695724.01 | 1.9318 | 0.000 | -0.1 | nan | 1.3 | -0.206 | K1 < 0 | not_triaged |
| TIC219889521.01 | 13.6922 | 0.000 | -23.6 | nan | 1.7 | -0.006 | K1 < 0 | not_triaged |
| TIC230118972.01 | 4.1014 | 0.000 | 73.6 | nan | 10.1 | +0.242 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC231017526.01 | 1.6469 | 0.000 | 52.6 | nan | 7.2 | +0.108 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC231086066.01 | 0.3242 | 0.000 | 6.4 | nan | 14.4 | +0.222 | raw χ²ν ≥ 10 | not_triaged |
| TIC23177901.01 | 1.7904 | 0.000 | 58.8 | nan | 5.1 | +0.016 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC23221200.01 | 1.3713 | 0.000 | 14.0 | nan | 4.8 | +0.040 | raw χ²ν ≥ 10 | not_triaged |
| TIC233163632.01 | 0.7857 | 0.000 | 18.9 | nan | 3.5 | -0.080 | raw χ²ν ≥ 10 | not_triaged |
| TIC235726293.01 | 1.9550 | 0.000 | 1.4 | nan | 7.4 | -0.180 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC240642753.01 | 5.8972 | 0.000 | -56.1 | nan | 2.7 | +0.062 | K1 < 0 | not_triaged |
| TIC240775448.01 | 1.9232 | 0.000 | -16.3 | nan | 7.1 | -0.104 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC241841997.01 | 0.9273 | 0.000 | -19.1 | nan | 9.2 | +0.168 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC241884143.01 | 1.0666 | 0.000 | -16.8 | nan | 4.3 | -0.038 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC242423459.01 | 0.6426 | 0.000 | -5.9 | nan | 3.7 | +0.174 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC242594123.01 | 2.5446 | 0.000 | -2.1 | nan | 2.6 | -0.144 | K1 < 0, RV curve shifted | not_triaged |
| TIC24457546.01 | 8.8081 | 0.000 | 0.1 | nan | 7.0 | -0.014 | raw χ²ν ≥ 10 | not_triaged |
| TIC24829814.01 | 1.3468 | 0.000 | 153.0 | nan | 13.2 | +0.070 | raw χ²ν ≥ 10 | not_triaged |
| TIC25475691.01 | 0.7306 | 0.000 | 30.6 | nan | 9.3 | -0.234 | raw χ²ν ≥ 10 | not_triaged |
| TIC257457364.01 | 2.6425 | 0.000 | -34.1 | nan | 5.4 | +0.062 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC258001389.01 | 6.2288 | 0.000 | -0.7 | nan | 1.6 | +0.202 | K1 < 0 | not_triaged |
| TIC261335113.01 | 8.1306 | 0.000 | 15.7 | nan | 10.0 | +0.236 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC269555463.01 | 1.3523 | 0.000 | 63.7 | nan | 7.1 | -0.054 | raw χ²ν ≥ 10 | not_triaged |
| TIC270275404.01 | 5.2608 | 0.000 | 35.4 | nan | 4.1 | +0.016 | raw χ²ν ≥ 10 | not_triaged |
| TIC271371002.01 | 1.5666 | 0.000 | 38.5 | nan | 4.1 | -0.224 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC272040611.01 | 4.5795 | 0.000 | 125.8 | nan | 10.9 | +0.068 | raw χ²ν ≥ 10 | not_triaged |
| TIC278731274.01 | 0.9971 | 0.000 | -0.2 | nan | 4.2 | -0.246 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC281769336.01 | 3.8500 | 0.000 | 10.0 | nan | 6.6 | +0.110 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC285325548.01 | 2.8933 | 0.000 | 60.3 | nan | 3.5 | -0.006 | raw χ²ν ≥ 10 | not_triaged |
| TIC287226429.01 | 9.8542 | 0.000 | 7.5 | nan | 6.6 | +0.012 | raw χ²ν ≥ 10 | not_triaged |
| TIC287352246.01 | 69.1553 | 0.000 | -3.9 | nan | 1.6 | -0.054 | K1 < 0 | not_triaged |
| TIC28754926.01 | 11.6960 | 0.000 | -44.0 | nan | 8.2 | +0.054 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC288093002.01 | 0.4316 | 0.000 | 7.0 | nan | 4.3 | -0.162 | raw χ²ν ≥ 10 | not_triaged |
| TIC289749847.01 | 10.4947 | 0.000 | -11.9 | nan | 11.9 | -0.068 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC294328887.01 | 0.7090 | 0.000 | -32.8 | nan | 14.3 | +0.190 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC297647356.01 | 1.7656 | 0.000 | -0.9 | nan | 1.3 | -0.110 | K1 < 0 | not_triaged |
| TIC299528511.01 | 3.4815 | 0.000 | -3.4 | nan | 2.9 | -0.140 | K1 < 0 | not_triaged |
| TIC299941037.01 | 2.6367 | 0.000 | -0.6 | nan | 2.8 | -0.052 | K1 < 0 | not_triaged |
| TIC302381870.01 | 0.6563 | 0.000 | -6.2 | nan | 9.0 | -0.192 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC303822567.01 | 2.7682 | 0.000 | 15.9 | nan | 9.6 | -0.084 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC304033361.01 | 14.3445 | 0.000 | -23.4 | nan | 3.5 | -0.034 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC307313558.01 | 11.3488 | 0.000 | 15.1 | nan | 2.0 | -0.120 | RV curve shifted | not_triaged |
| TIC310532251.01 | 2.3826 | 0.000 | -7.5 | nan | 1.3 | +0.078 | K1 < 0 | not_triaged |
| TIC311234639.01 | 58.5027 | 0.000 | -8.6 | nan | 2.2 | -0.052 | K1 < 0 | not_triaged |
| TIC320419681.01 | 5.2490 | 0.000 | -6.9 | nan | 10.4 | +0.058 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC32164949.01 | 16.8888 | 0.000 | -1.2 | nan | 1.6 | -0.180 | K1 < 0 | not_triaged |
| TIC322075297.01 | 2.8207 | 0.000 | -1.5 | nan | 3.8 | +0.086 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC323478101.01 | 0.9537 | 0.000 | 34.8 | nan | 14.3 | -0.136 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC328100408.01 | 0.6671 | 0.000 | 18.1 | nan | 3.5 | +0.014 | raw χ²ν ≥ 10 | not_triaged |
| TIC334070778.01 | 9.1529 | 0.000 | -26.6 | nan | 3.2 | +0.030 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC334409011.01 | 6.7528 | 0.000 | 6.8 | nan | 3.6 | +0.248 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC335619654.01 | 4.2941 | 0.000 | -6.6 | nan | 3.8 | +0.096 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC337470211.01 | 1.3238 | 0.000 | -2.6 | nan | 2.6 | +0.214 | K1 < 0, RV curve shifted | not_triaged |
| TIC341544621.01 | 12.2399 | 0.000 | -18.2 | nan | 3.2 | +0.170 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC343895671.01 | 3.0207 | 0.000 | -23.1 | nan | 8.7 | +0.012 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC345506161.01 | 2.2977 | 0.000 | -8.3 | nan | 7.7 | +0.102 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC347327149.01 | 0.9733 | 0.000 | -0.7 | nan | 1.0 | -0.080 | K1 < 0 | not_triaged |
| TIC348293633.01 | 0.5971 | 0.000 | -13.9 | nan | 6.9 | +0.128 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC348538431.01 | 1.7989 | 0.000 | -13.4 | nan | 7.1 | +0.056 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC351865279.01 | 9.3126 | 0.000 | -9.0 | nan | 15.6 | -0.182 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC355461580.01 | 1.4710 | 0.000 | 16.7 | nan | 3.8 | +0.086 | raw χ²ν ≥ 10 | not_triaged |
| TIC355640518.01 | 1.6991 | 0.000 | -94.6 | nan | 9.0 | -0.128 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC356768916.01 | 10.2315 | 0.000 | -38.9 | nan | 11.2 | +0.158 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC358764818.01 | 11.6733 | 0.000 | 14.9 | nan | 5.5 | -0.132 | raw χ²ν ≥ 10 | not_triaged |
| TIC359361449.01 | 2.6309 | 0.000 | 38.7 | nan | 7.9 | +0.216 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC363151957.01 | 1.8545 | 0.000 | 26.9 | nan | 5.5 | +0.154 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC365050914.01 | 1.8007 | 0.000 | 59.9 | nan | 4.7 | -0.006 | raw χ²ν ≥ 10 | not_triaged |
| TIC365783965.01 | 3.4162 | 0.000 | -23.9 | nan | 9.7 | +0.146 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC366072761.01 | 7.6597 | 0.000 | 39.3 | nan | 4.1 | -0.010 | raw χ²ν ≥ 10 | not_triaged |
| TIC366499079.01 | 7.5385 | 0.000 | -16.2 | nan | 5.6 | -0.090 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC366821065.01 | 0.3400 | 0.000 | 22.6 | nan | 3.9 | +0.154 | raw χ²ν ≥ 10 | not_triaged |
| TIC371683265.01 | 1.0863 | 0.000 | -6.2 | nan | 1.8 | -0.168 | K1 < 0 | not_triaged |
| TIC372074795.01 | 0.6393 | 0.000 | -3.0 | nan | 1.3 | -0.250 | K1 < 0 | not_triaged |
| TIC381209465.01 | 0.7402 | 0.000 | 33.4 | nan | 13.3 | -0.090 | raw χ²ν ≥ 10 | not_triaged |
| TIC381805454.01 | 2.1607 | 0.000 | 108.5 | nan | 13.1 | -0.202 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC382602147.01 | 4.2714 | 0.000 | -0.1 | nan | 1.2 | -0.226 | K1 < 0 | not_triaged |
| TIC386643528.01 | 1.4755 | 0.000 | 13.9 | nan | 7.8 | +0.014 | raw χ²ν ≥ 10 | not_triaged |
| TIC393999666.01 | 1.0162 | 0.000 | -0.6 | nan | 1.3 | +0.180 | K1 < 0 | not_triaged |
| TIC394136013.01 | 1.4062 | 0.000 | 28.7 | nan | 8.2 | +0.044 | raw χ²ν ≥ 10 | not_triaged |
| TIC396441547.01 | 2.4233 | 0.000 | -5.8 | nan | 2.2 | +0.248 | K1 < 0 | not_triaged |
| TIC399781021.01 | 3.8596 | 0.000 | 54.2 | nan | 20.3 | +0.200 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC404450020.01 | 0.3118 | 0.000 | 41.9 | nan | 10.8 | -0.076 | raw χ²ν ≥ 10 | not_triaged |
| TIC405661635.01 | 0.9741 | 0.000 | -82.8 | nan | 13.0 | +0.130 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC408474216.01 | 1.9317 | 0.000 | -4.8 | nan | 8.7 | +0.184 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC410238081.01 | 2.1667 | 0.000 | -2.2 | nan | 3.8 | -0.116 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC412066982.01 | 2.4213 | 0.000 | -11.2 | nan | 2.7 | +0.136 | K1 < 0 | not_triaged |
| TIC43452110.01 | 1.2673 | 0.000 | -46.1 | nan | 9.6 | +0.122 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC436158814.01 | 7.2233 | 0.000 | -5.8 | nan | 3.5 | +0.148 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC436579739.01 | 1.1542 | 0.000 | 39.7 | nan | 11.0 | +0.136 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC438786873.01 | 5.7575 | 0.000 | -6.2 | nan | 1.2 | -0.016 | K1 < 0 | not_triaged |
| TIC440488301.01 | 0.7266 | 0.000 | 100.7 | nan | 12.2 | -0.232 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC443024241.01 | 0.8764 | 0.000 | -73.6 | nan | 9.4 | +0.150 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC44736354.01 | 0.3599 | 0.000 | -92.7 | nan | 15.4 | +0.132 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC449353996.01 | 0.9135 | 0.000 | 55.5 | nan | 17.8 | -0.078 | raw χ²ν ≥ 10 | not_triaged |
| TIC44997191.01 | 6.8221 | 0.000 | -6.0 | nan | 5.5 | +0.028 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC451823189.01 | 0.8091 | 0.000 | 31.2 | nan | 6.8 | -0.060 | raw χ²ν ≥ 10 | not_triaged |
| TIC452461960.01 | 9.9490 | 0.000 | -19.5 | nan | 4.8 | -0.108 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC452754683.01 | 2.3411 | 0.000 | -8.9 | nan | 3.9 | -0.038 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC453943842.01 | 0.4976 | 0.000 | -3.2 | nan | 1.0 | +0.152 | K1 < 0 | not_triaged |
| TIC454366433.01 | 0.9507 | 0.000 | -88.8 | nan | 18.6 | +0.086 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC456431849.01 | 5.1052 | 0.000 | 123.5 | nan | 16.2 | +0.166 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC459796660.01 | 9.9650 | 0.000 | 58.8 | nan | 9.2 | -0.112 | raw χ²ν ≥ 10 | not_triaged |
| TIC461497431.01 | 2.3119 | 0.000 | 0.2 | nan | 5.5 | -0.124 | raw χ²ν ≥ 10 | not_triaged |
| TIC466632435.01 | 7.5272 | 0.000 | -11.5 | nan | 8.5 | +0.158 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC469431008.01 | 0.6766 | 0.000 | 76.9 | nan | 8.8 | -0.012 | raw χ²ν ≥ 10 | not_triaged |
| TIC470971921.01 | 0.6844 | 0.000 | -68.3 | nan | 14.8 | -0.006 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC50624148.01 | 0.9605 | 0.000 | 58.1 | nan | 6.1 | -0.174 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC51443408.01 | 4.0832 | 0.000 | 44.4 | nan | 7.3 | +0.040 | raw χ²ν ≥ 10 | not_triaged |
| TIC52280468.01 | 1.1365 | 0.000 | -3.8 | nan | 1.1 | +0.058 | K1 < 0 | not_triaged |
| TIC56241115.01 | 3.7848 | 0.000 | 94.6 | nan | 15.7 | +0.210 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC58464534.01 | 2.8005 | 0.000 | -4.1 | nan | 7.9 | +0.208 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC62424078.01 | 3.9382 | 0.000 | 10.3 | nan | 5.9 | -0.074 | raw χ²ν ≥ 10 | not_triaged |
| TIC62602104.01 | 0.4211 | 0.000 | 80.3 | nan | 8.5 | +0.218 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC69874547.01 | 0.7950 | 0.000 | 58.3 | nan | 5.2 | -0.030 | raw χ²ν ≥ 10 | not_triaged |
| TIC70894798.01 | 6.3675 | 0.000 | -1.4 | nan | 1.0 | +0.080 | K1 < 0 | not_triaged |
| TIC71295366.01 | 0.8711 | 0.000 | 22.3 | nan | 15.0 | -0.050 | raw χ²ν ≥ 10 | not_triaged |
| TIC72729729.01 | 9.0410 | 0.000 | -1.3 | nan | 1.1 | +0.134 | K1 < 0 | not_triaged |
| TIC73040907.01 | 5.5674 | 0.000 | -35.2 | nan | 8.0 | +0.048 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC73640947.01 | 3.8133 | 0.000 | -62.3 | nan | 10.8 | -0.020 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC76282710.01 | 22.6968 | 0.000 | -1.3 | nan | 2.5 | +0.006 | K1 < 0 | not_triaged |
| TIC77951245.01 | 21.4294 | 0.000 | 1.7 | nan | 6.4 | +0.226 | raw χ²ν ≥ 10 | not_triaged |
| TIC78450017.01 | 1.8875 | 0.000 | -3.8 | nan | 4.5 | -0.144 | raw χ²ν ≥ 10, K1 < 0 | not_triaged |
| TIC79376773.01 | 2.0722 | 0.000 | 4.9 | nan | 1.2 | +0.140 | RV curve shifted | not_triaged |
| TIC80881609.01 | 1.4787 | 0.000 | 54.5 | nan | 7.4 | +0.068 | raw χ²ν ≥ 10, RV curve shifted | not_triaged |
| TIC87792922.01 | 1.2012 | 0.000 | 65.9 | nan | 15.2 | -0.198 | raw χ²ν ≥ 10 | not_triaged |
| TIC91542943.01 | 5.3267 | 0.000 | 32.1 | nan | 2.0 | +0.110 | RV curve shifted | not_triaged |
| TIC92304538.01 | 11.6411 | 0.000 | -102.6 | nan | 7.9 | -0.240 | raw χ²ν ≥ 10, K1 < 0, RV curve shifted | not_triaged |
| TIC93681830.01 | 3.7050 | 0.000 | -5.6 | nan | 2.0 | +0.074 | K1 < 0 | not_triaged |
| TIC94993653.01 | 1.2010 | 0.000 | -0.0 | nan | 2.2 | -0.202 | K1 < 0 | not_triaged |
| TIC95112238.01 | 2.7238 | 0.000 | 3.2 | nan | 9.6 | +0.090 | raw χ²ν ≥ 10 | not_triaged |
| TIC99899160.01 | 2.8824 | 0.000 | 17.5 | nan | 13.5 | -0.056 | raw χ²ν ≥ 10 | not_triaged |

## Double-lined masses: 0 EBs

| eb_id | P (d) | e | K1 | K2 | M1 sin³i | M2 sin³i | i (Gaia EB) | M1 | M2 | err scale | pts | class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Masses are M sin³i from the velocities alone; M1, M2 divide by sin³i from Gaia's own eclipsing-binary solution where there is one. Check the page of any system before using its masses.

