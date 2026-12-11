# R4 F8d / M-126: is gene flow "a structural hindrance to the pace of fixation"?

Status: write-up, awaiting the combined review (D-40). Gap: owner (D-49 W7, roadmap F8). No claim file or shared ledger is edited here; integration is later.

## Files
- Script and registration: `research/checks/f8d_m126_island.py`, commit `adb7838` (2026-12-10 22:18:11 -0700 = 05:18:11 UTC), docstring = spec, predictions, bands, verdict moves, materiality. No later commit touches the script. md5 `fc3f492e96e4c14d23c0cb8ffb06d14d` (matches the host record); `wf.py` md5 `fd3967f5d7eecc5c30f133c6e4235597` (matches; last changed `36a7ff9`, long before).
- Raw: `research/checks/results/raw/f8d_m126.out` (md5 `f5e9151f…`), `f8d_m126.json` (md5 `10eb7fec…`), `f8d_m126.host`, `f8d_hostsmoke.out`; committed in `e00bf70`.
- Target object: M-126 (`docs/research/math/objects.yaml`; no claim node). Quotes as registered:
  - Day, gene-flow@L3 (voxday.net "Neutral Drift and Gene Flow", 2026-11-08; source map `docs/research/math/sources/gene-flow.md`): "gene flow not only doesn't help, it is a structural hindrance to the pace of fixation by both natural selection and neutral substitution." RH tag in the source map: dialectic. The map records Day's own steps: P "within a structured species a species-wide substitution needs migrants to spread an allele between demes", I "limited gene flow adds a stage".
  - Day & Athos, Z22129121 §The Third Objection, 2026-08-27 (B7 q1, claim B7, fidelity `accurate`): "Maruyama's invariance principle (1970, 1974) holds that under conservative migration the neutral substitution rate is exactly μ and the neutral fixation probability exactly 1/(2N)".
  - The held raw page of the gene-flow post is not on this workstation; the quote is taken from the committed source map, not re-checked against raw text in this write-up.

## Run disclosures (resources only)
- **Host:** `builder.allevato.io`, not na-workhorse as the docstring's launch lines name. **Workers:** 3, not 6, run beside L5-C1a. Owner D-49 (builder venv gets the pinned research packages; "do it all"). Disclosed in `raw/f8d_m126.host`: "registration names na-workhorse/6 workers: resources only".
- Why it cannot move a number: each of the 20 cells draws from its own `SeedSequence(20261211).spawn(20)` child, and the analysis keys records by cell name, so worker count and completion order do not enter the results. The numpy version on builder is not written into `.host` (it is the pinned set per D-49); see "Looked wrong".
- Timing: registration commit 05:18:11 UTC; main run start recorded 05:19:34 UTC, finished 05:24:39 UTC. The host smoke ran before the main (registered order); its file was committed together with the main outputs.
- Resources: wall 291.3 s, total CPU 813.0 s (estimate was about 20 CPU-min = 1,200 s), largest per-worker RSS 46 MB, `time -v` max RSS 79.6 MB (estimate under 100 MB per worker). Most expensive cell Nn_4nm0.2, 246.3 CPU-s. Exit status 0. No replicate censored in any cell.

## Host smoke (`f8d_hostsmoke.out`, not scored)
Tiny targets (Nd 8 reps, 5,000 new copies) and a 20 N_T generation cap. Printed, exactly: "engine bands: FAIL (no verdict move)" (G1 FAIL at 4nm0.2, 4nm1, 4nm20 with 0/8 fixations; G2 S4_pan time 1.055, FAIL); 6 censored replicates. This is expected at these sample sizes and the cap; the registration gives the host smoke no pass criterion ("read it, then launch the main"). Its band lines are not evidence for or against anything.

## Results (main run, REGISTERED analysis, lines as printed)
Engine bands:
```
G1 Nd_4nm0.2: P_fix=0.0985 +- 0.0047 (target 0.1) -> pass
G1 Nd_4nm1: P_fix=0.0958 +- 0.0047 (target 0.1) -> pass
G1 Nd_4nm5: P_fix=0.1017 +- 0.0048 (target 0.1) -> pass
G1 Nd_4nm20: P_fix=0.0953 +- 0.0046 (target 0.1) -> pass
G1 Nd_pan: P_fix=0.0993 +- 0.0047 (target 0.1) -> pass
G2 Nn_pan: t=4002 +- 48 vs diffusion 3999 -> pass
G2 S4_pan: P_fix=0.00393 +- 0.00007 vs Kimura 0.00399 (pass); t=2502 vs diffusion 2510 (0.997; pass)
G2 S20_pan: P_fix=0.01965 +- 0.00031 vs Kimura 0.01980 (pass); t=845 vs diffusion 847 (0.997; pass)
engine bands: pass
```

Cells (r_P = rate ratio, r_T = conditional-time ratio, both against the panmictic cell; L = registered latency factor):

| Cell | P_fix | r_P (tol) | band_P | t (gen) | r_T | band_T | n_fix / n | L |
|---|---|---|---|---|---|---|---|---|
| Nn_4nm0.2 | 0.00049 | 0.981 (0.100) | invariant | 21979 | 5.491 | longer | 2011/4100000 | 5.050 |
| Nn_4nm1 | 0.000494 | 0.989 (0.100) | invariant | 7477 | 1.868 | longer | 2002/4050000 | 1.810 |
| Nn_4nm5 | 0.000496 | 0.992 (0.100) | invariant | 4765 | 1.190 | similar | 2008/4050000 | 1.162 |
| Nn_4nm20 | 0.000508 | 1.017 (0.100) | invariant | 4206 | 1.051 | similar | 2008/3950000 | 1.040 |
| Nn_pan | 0.000503 | 1.006 (0.100) | invariant | 4002 | 1.000 | similar | 2011/4000000 | - |
| S4_4nm0.2 | 0.00408 | 1.039 (0.100) | invariant | 13033 | 5.209 | longer | 3059/750000 | 5.050 |
| S4_4nm1 | 0.00402 | 1.023 (0.100) | invariant | 4608 | 1.842 | longer | 3012/750000 | 1.810 |
| S4_4nm5 | 0.00411 | 1.048 (0.100) | invariant | 2961 | 1.183 | similar | 3085/750000 | 1.162 |
| S4_4nm20 | 0.00397 | 1.012 (0.100) | invariant | 2626 | 1.049 | similar | 3178/800000 | 1.040 |
| S4_pan | 0.00393 | 1.000 (0.100) | invariant | 2502 | 1.000 | similar | 3141/800000 | - |
| S20_4nm0.2 | 0.02 | 1.019 (0.100) | invariant | 3821 | 4.525 | longer | 3004/150000 | 5.050 |
| S20_4nm1 | 0.0203 | 1.032 (0.100) | invariant | 1482 | 1.755 | longer | 4055/200000 | 1.810 |
| S20_4nm5 | 0.0196 | 0.995 (0.100) | invariant | 982 | 1.163 | similar | 3913/200000 | 1.162 |
| S20_4nm20 | 0.0195 | 0.990 (0.100) | invariant | 887 | 1.050 | similar | 3893/200000 | 1.040 |
| S20_pan | 0.0197 | 1.000 (0.100) | invariant | 845 | 1.000 | similar | 3931/200000 | - |

All cells: censored 0.

Summary lines, exactly as printed:
```
R-rate: critic; R-latency: Day; R-flow: refuted (['flow speeds', 'flow speeds', 'flow speeds'])
A2 hit; A3 hit; A4 hit; A5 hit; A6 hit
Day-side prediction (R-rate Day, R-latency Day): miss; critic-side (R-rate critic): hit
```

## Predictions versus results (every registered prediction)
| # | Side | Registered prediction | Result | Score |
|---|---|---|---|---|
| D1 | Day | R-rate "Day": some S4/S20/Nn cell at 4nm ≤ 1 "slower" | No cell slower; lowest r_P at 4nm ≤ 1 is Nn_4nm0.2 0.981 (tol 0.100); selected cells 1.019-1.039 | **miss** |
| D2 | Day | R-latency "Day": every class "longer" at 4nm 0.2 and 1 | r_T 5.491, 5.209, 4.525 (0.2); 1.868, 1.842, 1.755 (1); all ≥ 1.25 | **hit** |
| D | Day | Conjunction as printed (D1 and D2) | "miss" | **miss** (D1 fails; D2 holds) |
| C1 | Critic | R-rate "critic": every r_P of every cell invariant | 15/15 invariant, r_P 0.981-1.048 | **hit** |
| C2 | Critic | Latency not disputed (critics also predict longer; band cannot separate sides) | R-latency "Day" | consistent; not a separating test (registered) |
| A1 | Audit | G1 and G2 hold | "engine bands: pass" (A1 is not printed by name) | **hit** |
| A2 | Audit | Nn r_P invariant at every m | 0.981, 0.989, 0.992, 1.017 | **hit** |
| A3 | Audit | S4, S20 invariant at 4nm ≥ 1; at 4nm 0.2 within [0.85, 1.15] | invariant at 1, 5, 20; 1.039 and 1.019 at 0.2 | **hit** |
| A4 | Audit | Nn r_T in L(m) × [0.85, 1.15] | r_T/L 1.087, 1.032, 1.024, 1.010 (post hoc arithmetic of printed values) | **hit** |
| A5 | Audit | S4, S20 r_T in L(m) × [0.75, 1.25] | S4 r_T/L 1.032, 1.018, 1.018, 1.009; S20 0.896, 0.970, 1.001, 1.009 | **hit** |
| A6 | Audit | R-flow "refuted", R-latency "Day", R-rate "critic" | all three as predicted | **hit** |

The neutral rate cell (Nn) is registered as an engine check, not a test of Day (Maruyama invariance is a theorem); the separating part of D1 versus C1 is the selected classes S4 and S20.

Severity note (registered reachability): D1 was reachable for S4/S20 through finite-D or strong-F_ST effects at 4nm 0.2 (F_ST about 0.80 by the registered formula). It did not occur; the selected r_P at 4nm 0.2 are above 1, not below.

## Post hoc, descriptive only (computed from `f8d_m126.json`; no band or verdict depends on these)
- r_P standard errors 0.022-0.027; 3 SE 0.066-0.080, so every tol_P is the 0.10 floor. The rate bands therefore cannot see a change under about 10%; R1 materiality starts at 25%, so the resolution is adequate for a verdict move.
- R-flow differences t(4nm 20) - t(4nm 1): Nn -3,272 (SE 106, z -30.9); S4 -1,983 (SE 40, z -49.6); S20 -595 (SE 6, z -92.4).
- At 4nm = 5 the r_T band reads "similar" but the excess is clear: Nn 1.190 (SE 0.021), S4 1.183 (0.012), S20 1.163 (0.006), each about 9-27 SE above 1 and within 2.4% of L = 1.162. Structure lengthens latency at every m tested, by close to the registered L(m).
- S4 structured r_P are all above 1 (1.012-1.048); against Kimura's u instead of the simulated panmictic cell (which sits 1.5% below u): 1.023, 1.008, 1.030, 0.995. No cell is outside its band; if there is a structure effect on P_fix here it is upward, not downward.
- Nd mean absorption times (neutral, one deme fixed at start): 6,883 (4nm 0.2), 2,474 (1), 1,561 (5), 1,373 (20), 1,291 (pan) generations.

## Proposed verdict moves (only those the docstring licenses; the lead and review rule)
M-126 has no claim node; no verdict field moves.
1. Set M-126 tier to **T4**.
2. M-126 readings table (rule RD; all three recorded, none chosen by this write-up):

| Reading | Registered outcome | Licensed text |
|---|---|---|
| R-rate (structure lowers substitution rate) | "critic" | Day's sentence fails under the rate reading, the only reading that bears on the accounting gap; reason: his own B7 q1 (Maruyama invariance), here confirmed for neutral and for soft genic selection at 2N_T s = 4 and 20 |
| R-latency (structure lengthens origin-to-fixation time) | "Day" | Day's direction holds under the latency reading; both sides agree; it moves an empty-start count only (M-201), at most (L - 1) x 4 N_T generations once |
| R-flow (more gene flow slows fixation, literal subject) | "refuted" | The literal reading fails: more gene flow speeds species-wide fixation |

3. R-rate "Day" did not occur, so the registered "lead decides whether to open a node" branch is not triggered. Engine bands passed, so the "no move" branch is not triggered.

For the RD field rule, the reading under which the quoted sentence is most defensible is R-latency, which matches the mechanism Day states in the same post ("limited gene flow adds a stage"). The registration fixes that only R-rate moves a count. Both facts go in the table; the lead rules on the wording.

## What this does and does not settle
It settles, for a 10-deme soft-selection island model with conservative migration: the substitution rate (supply x P_fix) does not fall with structure for neutral or additive beneficial alleles over 4nm 0.2-20, and the time to species-wide fixation rises by about 1/(1 - F_ST). It cannot say (registered): the real migration rates and deme structure of the human and chimpanzee lineages (variables_missing), hard selection, isolation by distance, or post-split gene flow between diverging lineages (K4), which is the second half of Day's position in M-126 ("between diverging lineages gene flow erases differences") and is untested here.

## Who this helps
**Day side**
- R-latency holds, strongly: species-wide fixation takes 1.8-1.9x as long at 4nm = 1 and 4.5-5.5x at 4nm = 0.2, in all three classes. His stated mechanism ("a species-wide substitution needs migrants to spread an allele between demes"; "limited gene flow adds a stage") is confirmed in direction and close to the registered size (r_T/L 0.90-1.09).
- The critic position on M-126 said a latency effect "is not held" in any file. It is now held, and it runs in Day's direction. Post hoc, the lengthening is visible even at 4nm = 5 (16-19%).
- The model families in which his rate reading could still hold are untested here and are listed in the registration's limits (hard selection, isolation by distance, unequal or non-conservative demes), and the post-split half of his claim is untested.

**Critic side**
- R-rate is invariant in all 15 cells (r_P 0.981-1.048, all within the 0.10 tolerance), including both selected classes at F_ST about 0.80. Under the only reading that changes a substitution count, structure does not slow the pace, as Day's own B7 q1 states for the neutral case.
- The literal reading fails clearly: more gene flow shortens fixation time in every class (z -31 to -92 for 4nm 1 to 20). Whatever hinders fixation here is too little gene flow, not gene flow.
- The latency effect that does exist adds a one-time transit to an empty-start count (M-201); it does not change the steady-state rate.

**Both / the audit's own errors**
- The registration's audit predictions A1-A6 all hit; with A2 a theorem, the parts of this check that could have failed were D1/C1 in S4 and S20 at strong structure and the size bands A4/A5.
- The docstring's arithmetic: G2 reference "= 3,996" but the code prints 3,999; L(20) written 1.041 where 1 + 81/2000 = 1.0405 (printed 1.040). Neither moves a band.
- Host and worker count differ from the registration's launch lines (disclosed, resources only); numpy version not written into `.host`.
- The registered latency band labels the 16-19% lengthening at 4nm = 5 "similar"; the label understates a real effect that runs in Day's direction (descriptive only, no move).
- The compute manifest cites the registration as `ba67cf9`, which is not in the `research` history; `adb7838` (same script content, same timestamp) is.

## Open
- The rate claim under hard selection, extinction-recolonization, unequal deme sizes, asymmetric (non-conservative) migration and dominance other than additive: none tested; each could move P_fix in either direction.
- Post-split gene flow between diverging lineages (K4), the second half of Day's M-126 position.
- The size of the M-201 empty-start shift for real human/chimpanzee structure needs migration and deme parameters the audit does not hold.
- Whether the gene-flow@L3 quote matches the held raw page (not available on this workstation; the source map is the only copy checked).

## Looked wrong (for the review to rule on)
- Manifest commit id `ba67cf9` versus registration `adb7838` (see above).
- Docstring arithmetic slips 3,996 vs 3,999 and 1.041 vs 1.0405.
- The printed Day-side line scores only the conjunction ("miss"); the registration lists two Day predictions, scored separately here (D1 miss, D2 hit).
- A1 is not printed by name; it is read from "engine bands: pass".
- Host smoke engine bands FAIL by design at tiny sample sizes; the registration gives it no criterion, so it neither gated nor should gate the main run.
- `.host` lacks the numpy version; results depend on the numpy bit stream only through the pinned version.
