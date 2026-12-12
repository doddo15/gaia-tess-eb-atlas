# Gaia orbits on TESS EBs: inner pairs, third bodies, alignment (249 solution–EB pairs, 204 EBs)

- t_periastron zero point: gaia_source.ref_epoch = J2017.5. Astrometric semi_major_axis taken as the photocentre a0 in mas.
- Predicted light time: from K where Gaia measured one (exact for the star whose lines Gaia measured), else from the photocentre orbit (a lower limit if the EB gives most of the light; sign arbitrary, Gaia gives the node in [0°, 180°)).
- One Gaia source often has several solutions (Orbital, OrbitalAlternative, AstroSpectroSB1, RVS): counts below are per solution *and* per EB; the alignment test uses one orbit per EB.

| class | solutions | EBs | meaning |
|---|---|---|---|
| inner | 112 | 109 | the eclipsing pair's own orbit (P = TESS P or a simple multiple) |
| outer_confirmed | 0 | 0 | third body; TESS eclipse times follow Gaia's orbit |
| outer_candidate | 104 | 76 | third body: stable, not an alias, timing test not decisive |
| outer_suspect | 27 | 23 | near a scanning alias, beyond the baseline, low significance, or timing amplitude no orbit allows |
| outer_unstable | 3 | 2 | too close to the inner pair to be a stable third body: not this EB's companion |
| outer_contradicted | 0 | 0 | TESS timings rule out the predicted light-time effect |
| other_star | 0 | 0 | the triage says Gaia does not see the eclipsing star |
| unrelated | 3 | 3 | period neither a TESS multiple nor long enough for a third body |

## Outer vs inner orbits (confirmed + candidates, per solution)

- P_out / P_in: median 469, 16–84% 128–1022
- P_out: median 780 d; e_out median 0.34
- third-body mass (astrometric, dark-companion; wrong where the third star gives most of the light): median 0.12 M☉ (EB masses: catalog 104)

## How often does a tight binary have a Gaia outer orbit?

EBs with a confirmed or candidate outer orbit, out of every EB Gaia observed (triage, off-target ones removed). Gaia finds outer orbits of roughly 100-2000 d around stars bright and near enough, so these are lower limits on the tertiary fraction; the trend with P1 is the result.

| P1 (d) | EBs | with an outer orbit | % |
|---|---|---|---|
| 0.2–0.6 | 154 | 16 | 10.4 ± 2.5 |
| 0.6–1 | 139 | 5 | 3.6 ± 1.6 |
| 1–2 | 276 | 24 | 8.7 ± 1.7 |
| 2–3 | 200 | 14 | 7.0 ± 1.8 |
| 3–5 | 220 | 8 | 3.6 ± 1.3 |
| 5–10 | 202 | 6 | 3.0 ± 1.2 |
| 10–30 | 87 | 3 | 3.4 ± 2.0 |

By the inner pair's morphology (TEBC morph_coeff; Matijevič et al. 2012 classes): where the classes overlap in period, a difference is the morphology, not the period.

| P1 (d) | detached | semidetached | overcontact |
|---|---|---|---|
| 0.2–0.6 | 8.7 ± 4.2 (46) | – | 5.3 ± 5.3 (19) |
| 0.6–1 | 3.7 ± 1.8 (108) | – | – |
| 1–2 | 8.7 ± 1.8 (254) | – | – |
| 2–3 | 7.4 ± 1.9 (190) | – | – |
| 3–5 | 3.7 ± 1.3 (218) | – | – |
| 5–10 | 3.0 ± 1.2 (199) | – | – |
| 10–30 | 2.4 ± 1.7 (84) | – | – |

## Alignment of outer orbits with the eclipsing pairs (one astrometric orbit per EB)

- Ellipsoidal inner pairs (morph_coeff > 0.8) left out: they need not be edge-on (0 EBs).
- 76 EBs (from 102 solutions); median |cos i_out| 0.18 (isotropic 0.50); within ~12° of edge-on: 51% (isotropic 20%)
- KS against isotropic: D = 0.37, p = 7.6e-10
- KS against isotropic orbits through Gaia's fit noise at each orbit's significance (noise favours edge-on; this null has median 0.49, 20% edge-on): D = 0.37, p = 1.3e-09
- No control sample: Gaia's own detection preference is not measured. Run with --control before quoting this.
- Mixture fit (aligned + isotropic): 48% (40%–54%) nearly coplanar, spread σ ≈ 6° (4–8°); with the noisy-isotropic null: 46% (40%–54%) nearly coplanar, spread σ ≈ 6° (4–8°)
- P_out < 1000 d: 48 EBs, median |cos i_out| 0.15, edge-on 56%, p(isotropic) = 8.3e-08; 52% (42%–60%) nearly coplanar, spread σ ≈ 4° (4–8°)
- P_out >= 1000 d: 28 EBs, median |cos i_out| 0.23, edge-on 43%, p(isotropic) = 0.0076; 100% (60%–100%) nearly coplanar, spread σ ≈ 40° (26–52°)
- P_out / P_in < 300: 27 EBs, median |cos i_out| 0.08, edge-on 67%, p(isotropic) = 4e-07; 66% (54%–74%) nearly coplanar, spread σ ≈ 4° (2–6°)
- P_out / P_in >= 300: 49 EBs, median |cos i_out| 0.22, edge-on 43%, p(isotropic) = 0.00024; 38% (28%–48%) nearly coplanar, spread σ ≈ 8° (4–14°)
- e_out < 0.3: 34 EBs, median |cos i_out| 0.22, edge-on 44%, p(isotropic) = 0.001; 44% (32%–64%) nearly coplanar, spread σ ≈ 10° (4–24°)
- e_out >= 0.3: 42 EBs, median |cos i_out| 0.13, edge-on 57%, p(isotropic) = 3.9e-07; 52% (42%–60%) nearly coplanar, spread σ ≈ 4° (4–6°)
- significance >= 20: 25 EBs, median |cos i_out| 0.16, edge-on 52%, p(isotropic) = 0.0019; 42% (30%–54%) nearly coplanar, spread σ ≈ 2° (2–6°)
- inner pair detached: 60 EBs, median |cos i_out| 0.15, edge-on 55%, p(isotropic) = 8.6e-09; 48% (40%–56%) nearly coplanar, spread σ ≈ 4° (2–6°)
- Per system only a lower limit exists: |90° − i_out| (column min_mutual_inc), since the inner orbit's orientation on the sky is unknown.

## Confirmed third bodies: 0 solutions on 0 EBs


O−C pages: 0 (pages/). Every row and reason: triples.csv.

