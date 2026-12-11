# R4 F8d / M-126: is gene flow "a structural hindrance to the pace of fixation"?

Status: write-up, fix pass done 2026-12-11 (combined review `REVIEW-R4-F8d-combined.md`, 3 MAJOR, 8 MINOR, 8 NOTE; lead ruling in `research/checks/briefs/F8d-fix-pass.md`); see "Review resolution" at the end. No verdict value changes here; all moves are proposals for integration. Gap: owner (D-49 W7, roadmap F8). No claim file or shared ledger is edited here; integration is later.

## Files
- Script and registration: `research/checks/f8d_m126_island.py`, commit `adb7838` (author date 05:18:11 UTC; committer date 05:19:13 UTC, 21 s before the recorded main start; CR-3), docstring = spec, predictions, bands, verdict moves, materiality. No later commit touches the script. md5 `fc3f492e96e4c14d23c0cb8ffb06d14d` (matches the host record); `wf.py` md5 `fd3967f5d7eecc5c30f133c6e4235597` (matches; last changed `36a7ff9`, long before).
- Raw: `research/checks/results/raw/f8d_m126.out` (md5 `f5e9151f…`), `f8d_m126.json` (md5 `10eb7fec…`), `f8d_m126.host`, `f8d_hostsmoke.out`; committed in `e00bf70`.
- Target object: M-126 (`docs/research/math/objects.yaml`; no claim node). Quotes as registered:
  - Day, gene-flow@L3 (voxday.net "Neutral Drift and Gene Flow", 2026-11-08; source map `docs/research/math/sources/gene-flow.md`): "gene flow not only doesn't help, it is a structural hindrance to the pace of fixation by both natural selection and neutral substitution." RH tag in the source map: dialectic. The map records Day's own steps: P "within a structured species a species-wide substitution needs migrants to spread an allele between demes", I "limited gene flow adds a stage".
  - Day & Athos, Z22129121 §The Third Objection, 2026-08-27 (B7 q1, claim B7, fidelity `accurate`): "Maruyama's invariance principle (1970, 1974) holds that under conservative migration the neutral substitution rate is exactly μ and the neutral fixation probability exactly 1/(2N)".
  - **Gene-flow quote: not re-checked against held text** (CR-7). The held copy named in the source map (`sources/raw/refresh-2026-11-08/p-neutral-drift-and-gene-flow/`, sha256 `5f4f31b6…`) is not on this workstation, na-workhorse or builder (fix pass 2026-12-11: directory absent on all three; a grep of all of `sources/raw/` on this workstation for "structural hindrance" finds no Day text). The quote is the source map's, not re-checked against raw text; it must be grepped on the machine that holds `body.txt` before integration.

## Run disclosures (resources only)
- **Host:** `builder.allevato.io`, not na-workhorse as the docstring's launch lines name. **Workers:** 3, not 6, run beside L5-C1a. Owner D-49 (builder venv gets the pinned research packages; "do it all"). Disclosed in `raw/f8d_m126.host`: "registration names na-workhorse/6 workers: resources only".
- Why it cannot move a number: each of the 20 cells draws from its own `SeedSequence(20261211).spawn(20)` child, and the analysis keys records by cell name, so worker count and completion order do not enter the results. The numpy version on builder is not written into `.host` (it is the pinned set per D-49); see "Looked wrong".
- Timing: registration commit 05:18:11 UTC author date, 05:19:13 UTC committer date (fix pass, CR-3); main run start recorded 05:19:34 UTC, finished 05:24:39 UTC. The host smoke ran before the main (registered order); its file was committed together with the main outputs. Fix pass (CR-3): the host smoke's launch time and the md5 of the file it ran are not recorded in `.host`, so whether the smoke ran on the committed bytes cannot be shown; the registration's "commit and push first" is likewise not evidenced (no push time recorded). The main ran the committed bytes (md5 match), so no number changes.
- Post hoc (fix pass, CR-8): builder's `research/.venv` numpy read 2026-12-11 is 2.5.3, the version pinned in `research/requirements.txt`. That it was the same at run time is assumed (no record from the run itself).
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
The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32).

| # | Side | Registered prediction | Result | Score |
|---|---|---|---|---|
| D1 | Day | R-rate "Day": some S4/S20/Nn cell at 4nm ≤ 1 "slower" | No cell slower; lowest r_P at 4nm ≤ 1 is Nn_4nm0.2 0.981 (tol 0.100); selected cells 1.019-1.039 | **miss** |
| D2 | Day | R-latency "Day": every class "longer" at 4nm 0.2 and 1 | r_T 5.491, 5.209, 4.525 (0.2); 1.868, 1.842, 1.755 (1); all ≥ 1.25 | **hit** |
| D | Day | Conjunction as printed (D1 and D2) | "miss" | **miss** (D1 fails; D2 holds) |
| C1 | Critic (audit's construction from the M-126 position) | R-rate "critic": every r_P of every cell invariant | 15/15 invariant, r_P 0.981-1.048 | **hit** |
| C2 | Critic (audit's construction) | Latency not disputed (critics also predict longer; band cannot separate sides) | R-latency "Day" | consistent; not a separating test (registered) |
| A1 | Audit | G1 and G2 hold | "engine bands: pass" (A1 is not printed by name) | **hit** |
| A2 | Audit | Nn r_P invariant at every m | 0.981, 0.989, 0.992, 1.017 | **hit** |
| A3 | Audit | S4, S20 invariant at 4nm ≥ 1; at 4nm 0.2 within [0.85, 1.15] | invariant at 1, 5, 20; 1.039 and 1.019 at 0.2 | **hit** |
| A4 | Audit | Nn r_T in L(m) × [0.85, 1.15] | r_T/L 1.087, 1.032, 1.024, 1.010 (post hoc arithmetic of printed values) | **hit** |
| A5 | Audit | S4, S20 r_T in L(m) × [0.75, 1.25] | S4 r_T/L 1.032, 1.018, 1.018, 1.009; S20 0.896, 0.970, 1.001, 1.009 | **hit** |
| A6 | Audit | R-flow "refuted", R-latency "Day", R-rate "critic" | all three as predicted | **hit** |

The neutral rate cell (Nn) is registered as an engine check, not a test of Day (Maruyama invariance is a theorem); the separating part of D1 versus C1 is the selected classes S4 and S20.

Severity note (registered reachability): D1 was reachable for S4/S20 through finite-D or strong-F_ST effects at 4nm 0.2 (F_ST about 0.80 by the registered formula). It did not occur; the selected r_P at 4nm 0.2 are above 1, not below.

Fix pass (DS-1, post hoc): that note overstates the D1 test's severity. The model (soft, additive (genic) selection, conservative island migration, no extinction) is the domain of Maruyama's invariance result, which the registration itself uses ("Under the many-demes diffusion N_e s_e = N_T s, so P_fix is unchanged"). Held text, Weissman and Barton 2012 (PLoS Genet, `sources/raw/sources/dl-gap04-wb2012/WB2012.txt`, sha256 `3dc1cdb6…`, line 202), citing Maruyama 1970 and 1971: "[56], [57] showed that with conservative migration, and in which each deme contributes according to its size, the fixation probability of a favorable allele is unaffected by population structure." So the S4/S20 rate cells confirm that result inside its domain; the part not pinned by theory is the size of finite-D, finite-s departures at 2N_T s = 4-20 and D = 10, which is what A3 measured (none beyond 0.10). The regimes where Day's rate reading could hold (extinction-recolonization, hard selection with local extinction, non-additive dominance, source-sink migration) were left out by the audit's choice of model, not by him.

## Post hoc, descriptive only (computed from `f8d_m126.json`; no band or verdict depends on these)
- r_P standard errors 0.022-0.027; 3 SE 0.066-0.080, so every tol_P is the 0.10 floor. The rate bands therefore cannot see a change under about 10%; R1 materiality starts at 25%, so the resolution is adequate for a verdict move.
- R-flow differences t(4nm 20) - t(4nm 1): Nn -3,272 (SE 106, z -30.9); S4 -1,983 (SE 40, z -49.6); S20 -595 (SE 6, z -92.4).
- At 4nm = 5 the r_T band reads "similar" but the excess is clear: Nn 1.190 (SE 0.021), S4 1.183 (0.012), S20 1.163 (0.006), each about 9-27 SE above 1 and within 2.4% of L = 1.162. Structure lengthens latency at every m tested, by close to the registered L(m).
- S4 structured r_P are all above 1 (1.012-1.048); against Kimura's u instead of the simulated panmictic cell (which sits 1.7% below u, 0.96 SE): 1.021, 1.006, 1.030, 0.995 (corrected in the fix pass, CR-1; computed from the json, not from rounded printed P_fix). The four S4 r_P share one denominator (S4_pan), so their common excess over 1 is mostly one draw of the panmictic cell, not four independent upward signals. The data show no structure effect on P_fix at the 0.10 resolution and no significant one below it.
- Nd mean absorption times (neutral, one deme fixed at start): 6,883 (4nm 0.2), 2,474 (1), 1,561 (5), 1,373 (20), 1,291 (pan) generations.

## Proposed verdict moves (only those the docstring licenses; the lead and review rule)
M-126 has no claim node; no verdict field moves.
1. Set M-126 tier to **T4**.
2. M-126 readings table as registered (rule RD; licensed text is the registration's wording and stays as registered; the fix-pass table below supersedes it as the proposal):

| Reading | Registered outcome | Licensed text |
|---|---|---|
| R-rate (structure lowers substitution rate) | "critic" | Day's sentence fails under the rate reading, the only reading that bears on the accounting gap; reason: his own B7 q1 (Maruyama invariance), here confirmed for neutral and for soft genic selection at 2N_T s = 4 and 20 |
| R-latency (structure lengthens origin-to-fixation time) | "Day" | Day's direction holds under the latency reading; both sides agree; it moves an empty-start count only (M-201), at most (L - 1) x 4 N_T generations once |
| R-flow (more gene flow slows fixation, literal subject) | "refuted" | The literal reading fails: more gene flow speeds species-wide fixation |

3. R-rate "Day" did not occur, so the registered "lead decides whether to open a node" branch is not triggered. Engine bands passed, so the "no move" branch is not triggered.

For the RD field rule, the reading under which the quoted sentence is most defensible is R-latency, which matches the mechanism Day states in the same post ("limited gene flow adds a stage"). The registration fixes that only R-rate moves the steady-state rate (CR-2: the registration's own next sentence says latency shifts an empty-start count). Both facts go in the table; the lead rules on the wording.

**Readings table after the fix pass (lead ruling 2026-12-11, rule RD; proposal for integration, no verdict field moves here).** The lead's two latency readings map onto the registered ones: L-a = R-latency, L-b = R-flow (the literal subject). All plausible readings are reported; the field takes L-a.

| Reading | Run result | Proposed verdict | Scope, materiality, caveats |
|---|---|---|---|
| R-rate: structure lowers the substitution rate | r_P 0.981-1.048, 15/15 invariant | Critic hit (registered outcome "critic"). Under this reading the first clause ("gene flow not only doesn't help") holds: gene flow does not raise the substitution rate at any m (r_P 0.98-1.05 from 4nm 0.2 to panmixia); the second clause ("structural hindrance") fails (DS-3). Under this reading the post also contradicts Day's own B7 q1 ("the neutral substitution rate is exactly μ") (CS-6). | For soft, additive selection with conservative migration and no extinction, the domain of Maruyama's result; untested where that result does not hold (DS-1). Barton 1993 (fetched, see Review resolution) shows random extinction and recolonization "can greatly reduce the chance that a weakly selected allele will be fixed". |
| L-a (= R-latency): "limited gene flow adds a stage, so fixation takes longer" | r_T 1.76-1.87 at 4nm 1, 4.53-5.49 at 4nm 0.2, 1.16-1.19 at 4nm 5, in all three classes | Supported inside the model's scope. **Field reading** (rule RD: the reading under which the sentence is most defensible). | Post hoc materiality (DS-2): material under R1 only when 4nm < ~0.6 (empty start, M-201's T and Ne). Whether human demes were ever that isolated is outside this check (no value in `parameters.yaml`): conditional, not a win for either side. Critic replies beside it (CS-3). The lengthening comes from too little gene flow; L-a credits Day by reading "gene flow" as "dependence on gene flow between demes" (rule C) (CS-1). |
| L-b (= R-flow): "gene flow itself is a hindrance" (literal subject) | More gene flow shortens fixation in every class (z -31 to -92, 4nm 1 vs 20). At m = 0 a new mutation in deme 0 can never reach the other demes, so species-wide fixation is impossible: gene flow is necessary for it (CS-4). | External: contradicted. Internal: candidate non-sequitur (rule N) on Day's own step I -> C: the premise ("a species-wide substitution needs migrants to spread an allele between demes") and inference ("limited gene flow adds a stage") make too little gene flow the obstacle; the conclusion names gene flow, the remedy, as the hindrance (CS-1). | Needs no model scope beyond migration being the only route between demes. |

`reading-dependent:` M-126 field reading L-a (supported, inside model scope, materiality conditional on 4nm < ~0.6); under L-b contradicted, with a rule N candidate on I -> C; under R-rate a critic hit, scoped to the Maruyama domain. Count as a reading-dependent verdict.

## What this does and does not settle
It settles, for a 10-deme island model with soft, additive selection, conservative migration and no extinction: the substitution rate (supply x P_fix) does not fall with structure for neutral or additive beneficial alleles over 4nm 0.2-20, and the time to species-wide fixation rises by about 1/(1 - F_ST). It cannot say (registered): the real migration rates and deme structure of the human and chimpanzee lineages (variables_missing), hard selection, isolation by distance, or post-split gene flow between diverging lineages (K4), which is the second half of Day's position in M-126 ("between diverging lineages gene flow erases differences") and is untested here.

Post hoc (fix pass, DS-2; arithmetic of printed neutral-class r_T, no band depends on it): under M-201's empty-start count E[F] ~ μL(T - 4Ne) with T = 252,000 and Ne = 1e4 (`parameters.yaml`, `verified: false`), replacing 4Ne by r_T x 4Ne adds (r_T - 1) x 40,000 generations of delay: 179,640 at 4nm 0.2 (84.7% of the panmictic count's window T - 4Ne = 212,000), 34,720 at 4nm 1 (16.4%), 7,600 at 4nm 5 (3.6%), 2,040 at 4nm 20 (1.0%). With the registered L(m) = 1 + 0.81/4nm, the R1 threshold (25%) is crossed when 4nm < 0.611 (F_ST > 0.570 by the registered formula). So L-a is material under R1 iff 4nm < ~0.6 with an empty start and Ne = 1e4; real structure is unknown (variables_missing).

Critic reply, recorded beside it (CS-3, post hoc): (a) Ne = 1e4 is a diversity-scale figure; if it was estimated from a structured population it is already the structured Ne, and in the island model the species-wide Ne is about N_T/(1 - F_ST) = N_T x L (standard island-model result; from memory, not verified here), so multiplying 4Ne by L again double-counts the latency and the extra delay would be near zero. Which Ne the 1e4 is, is not recorded. (b) The empty-start premise is itself contested in M-201's critic position ("the premise is the empty start ... (R4 B1c/B4a)"). (c) The latency is a one-time transit; it does not touch the rate.

## Who this helps
**Day side**
- R-latency holds, strongly: species-wide fixation takes 1.8-1.9x as long at 4nm = 1 and 4.5-5.5x at 4nm = 0.2, in all three classes. His stated mechanism ("a species-wide substitution needs migrants to spread an allele between demes"; "limited gene flow adds a stage") is confirmed in direction and close to the registered size (r_T/L 0.90-1.09).
- Post hoc, the lengthening is visible even at 4nm = 5 (16-19%).
- Post hoc (DS-2): under M-201's empty-start count with Ne = 1e4, the latency reading moves his count by more than 25% when 4nm < ~0.6 and by about 16% at 4nm = 1; conditional on structure no file holds (critic reply CS-3 beside it).
- Under the rate reading the first clause of his sentence ("gene flow not only doesn't help") holds: gene flow does not raise the substitution rate at any m (DS-3).

**Critic side**
- R-rate is invariant in all 15 cells (r_P 0.981-1.048, all within the 0.10 tolerance), including both selected classes at F_ST about 0.80. Under the only reading that changes the steady-state rate, structure does not slow the pace, as Day's own B7 q1 states for the neutral case (CR-2: the latency reading changes an empty-start count, by the amount in DS-2). Under the rate reading the post contradicts his own paper (CS-6).
- The literal reading fails clearly: more gene flow shortens fixation time in every class (z -31 to -92 for 4nm 1 to 20). Whatever hinders fixation here is too little gene flow, not gene flow. At m = 0 species-wide fixation of a new mutation is impossible, so gene flow is necessary for it (CS-4). Day's own step from "limited gene flow adds a stage" to "gene flow is a hindrance" is a candidate non-sequitur (rule N) under the literal reading (CS-1).
- The latency effect that does exist adds a one-time transit to an empty-start count (M-201); it does not change the steady-state rate. If Ne = 1e4 is a structured-population diversity estimate, the extra delay is already inside 4Ne (CS-3).

**Both / the audit's own errors**
- No file held a latency computation for structured populations (M-126's critic position: "a latency effect is not held (no structured-population fixation time in any held file)", an audit coverage note); it is now held; no side disputed its direction (registered C2) (CS-2).
- The registration's audit predictions A1-A6 all hit; with A2 a theorem, the parts of this check that could have failed were D1/C1 in S4 and S20 at strong structure and the size bands A4/A5. Fix pass (DS-1): the S4/S20 rate cells sit inside the domain of Maruyama's invariance result (which the registration itself invokes), so D1 there tested the size of finite-D, finite-s departures, not Day independently; the registered severity note overstated it. The regimes where Day's rate reading could hold were left out by the audit's choice of model.
- The write-up's first draft gave S4 r_P against u as 1.023 and 1.008 and S4_pan "1.5% below u"; the json gives 1.021, 1.006 and 1.7% (CR-1, corrected).
- The write-up's first draft called R-rate "the only reading that changes a substitution count" while the registration says latency shifts an empty-start count (CR-2, corrected).
- The docstring's arithmetic: G2 reference "= 3,996" but the code prints 3,999. It does not move a band. (The first draft also listed L(20) "1.041" as a slip; it is not: 1.0405 rounds half-up to 1.041. Withdrawn, CR-4.)
- Host and worker count differ from the registration's launch lines (disclosed, resources only); numpy version not written into `.host`.
- The registered latency band labels the 16-19% lengthening at 4nm = 5 "similar"; the label understates a real effect that runs in Day's direction (descriptive only, no move).
- The compute manifest cited the registration as `ba67cf9`, which is not in the `research` history; resolved: it now cites `adb7838` (commit 291280d) (CR-5).
- The gene-flow@L3 quote has not been checked against the held raw page (hard rule 2; CR-7).

## Open
- The rate claim under hard selection, extinction-recolonization, unequal deme sizes, asymmetric (non-conservative) migration and dominance other than additive: none tested; each could move P_fix in either direction.
- Post-split gene flow between diverging lineages (K4), the second half of Day's M-126 position.
- The size of the M-201 empty-start shift for real human/chimpanzee structure needs migration and deme parameters the audit does not hold.
- Whether the gene-flow@L3 quote matches the held raw page: not held on the workstation, na-workhorse or builder (fix pass); grep `body.txt` L3 on the machine that holds it before integration (CR-7).
- Which Ne the `parameters.yaml` 1e4 is (panmictic-equivalent or structured diversity Ne): decides whether the DS-2 latency shift is real or double-counted (CS-3).
- Untested families where Day's rate reading could hold: extinction-recolonization, hard selection with local extinction, non-additive dominance, source-sink migration (moved here from "Who this helps Day", CS-5).
- Maruyama's original papers (1970, 1971, 1974) are not held or read; the invariance result is cited through Weissman and Barton 2012 (held) and Barton 1993 (fetched). The additive (genic) condition as Maruyama states it and the 1974 Theor Pop Biol paper are from memory, not verified.

## Looked wrong (for the review to rule on; rulings in the Review resolution)
- Manifest commit id `ba67cf9` versus registration `adb7838` (resolved, CR-5).
- Docstring arithmetic slip 3,996 vs 3,999 (real); 1.041 vs 1.0405 (not a slip, withdrawn, CR-4).
- The printed Day-side line scores only the conjunction ("miss"); the registration lists two Day predictions, scored separately here (D1 miss, D2 hit). The conjunction is the registered score of record (CR-6).
- A1 is not printed by name; it is read from "engine bands: pass".
- Host smoke engine bands FAIL by design at tiny sample sizes; the registration gives it no criterion, so it neither gated nor should gate the main run.
- `.host` lacks the numpy version; results depend on the numpy bit stream only through the pinned version (post hoc: builder 2.5.3 = pin, CR-8).

## Review resolution (fix pass, 2026-12-11)
Review: `REVIEW-R4-F8d-combined.md` (3 MAJOR, 8 MINOR, 8 NOTE; changes requested). Lead ruling on DS-2/DS-4 versus CS-1/CS-3: `research/checks/briefs/F8d-fix-pass.md`, applied as written. No new simulation; the post hoc items are arithmetic on the committed json and printed values (workstation, one process, under 1 s). Registered wording (predictions, bands, licensed text, printed lines) is unchanged; additions are labelled. No verdict value changes; every move is a proposal for integration.

### Sources checked in this pass
- **Maruyama invariance (DS-1).** The reviewer's citation (Maruyama 1970, Genet Res 15:221; 1974, Theor Pop Biol 5:148) was from memory. Maruyama's own texts are not held (`sources/raw/sources/abs/Maruyama1970.txt` is the PubMed record without an abstract) and the Cambridge page did not answer. Verified through two secondary texts instead:
  - Held: Weissman and Barton 2012, PLoS Genet 8:e1002740, `sources/raw/sources/dl-gap04-wb2012/WB2012.txt` (sha256 `3dc1cdb61db2ff575e63b540ff56f95414d1c34625161ab830bf8c0e507647ef`), line 202: "[56], [57] showed that with conservative migration, and in which each deme contributes according to its size, the fixation probability of a favorable allele is unaffected by population structure." Refs [56] Maruyama 1970 Genet Res 15:221-225; [57] Maruyama 1971 "An invariant property of a structured population", Genet Res 18:81-84.
  - Fetched 2026-12-11 (legal open PDF on cambridge.org, read-only; not committed; sha256 `67abb741bc759ef921e1ded9801242f03e587b7721bf8edf48ecc2e34b57c12d`): Barton 1993, "The probability of fixation of a favoured allele in a subdivided population", Genet Res 62:149-157, https://cambridge.org/core/services/aop-cambridge-core/content/view/3257B4AEC7044AFE40436C2DC15FBC4C/S0016672300031748a.pdf . p. 149: "It is usually assumed, following Maruyama (1970), that the fixation probability is independent of population subdivision, and that subdivision therefore has no influence on the accumulation of alleles that are everywhere favourable. In this note, I show that random extinction and recolonization can greatly reduce the chance that a weakly selected allele will be fixed." p. 151: "Maruyama's (1970) result was derived using the diffusion approximation, and so does not hold exactly in small populations, and with strong selection."
  - So: invariance of P_fix of a favoured allele under conservative migration is verified (secondary, verbatim); its known exception, extinction-recolonization, is verified. Not verified: the "genic (additive)" condition as Maruyama states it and the 1974 Theor Pop Biol paper (cited "from memory, not verified"). The write-up cites Maruyama 1970 and 1971 through these two texts, not 1974.
- **Gene-flow quote (CR-7).** The held copy named by the source map is not on the workstation, na-workhorse or builder (directory `sources/raw/refresh-2026-11-08/` absent on all three). Marked "not re-checked against held text" in Files and Open.

### MAJOR
- **DS-1, accepted.** Scope (soft, additive selection; conservative migration; no extinction) added to the R-rate row, the "settles" sentence and the severity discussion; a post hoc paragraph after the registered severity note says the S4/S20 rate cells confirm Maruyama's result inside its domain (the registration itself invokes it: "N_e s_e = N_T s, so P_fix is unchanged") and that only the size of finite-D departures was open (A3). The Maruyama citation is verified through held and fetched secondary text as above. Outcome "critic" unchanged.
- **DS-2, accepted (post hoc).** Materiality arithmetic added under "What this does and does not settle" and in the L-a row: extra delay 179,640 / 34,720 / 7,600 / 2,040 generations (84.7% / 16.4% / 3.6% / 1.0% of 212,000) at 4nm 0.2 / 1 / 5 / 20; R1 threshold at 4nm < 0.611 (F_ST > 0.570). Per the ruling: whether human demes were that isolated is outside this check; conditional, not a win for either side.
- **CS-1, accepted per the ruling.** L-b (= R-flow) row records "contradicted" and a rule N candidate on Day's own step I -> C (the conclusion names the remedy as the obstacle). L-a row carries the CS-1 caveat that the lengthening comes from too little gene flow and that L-a rests on a rule C reading of "gene flow". The field reading is L-a with a `reading-dependent:` note (also answers DS-4).

### MINOR
- **CR-1, accepted.** 1.023 -> 1.021, 1.008 -> 1.006, 1.5% -> 1.7% (0.96 SE), recomputed from the json (S4_pan / u = 0.9832); shared-denominator caveat added; "upward" sentence replaced by "no effect at the 0.10 resolution and no significant one below it".
- **CR-2, accepted.** "only reading that changes a substitution count" -> "only reading that changes the steady-state rate", with the empty-start count pointed to DS-2. The registered licensed text in the as-registered table stays as registered.
- **CR-7, accepted in part.** Check attempted on three hosts; copy not held; quote marked "not re-checked against held text" and the grep left as an integration precondition in Open.
- **DS-3, accepted.** R-rate row: first clause holds, second fails; also a Day bullet.
- **DS-4, accepted per the ruling.** Field reading stated plainly as L-a under rule RD, with all readings and verdicts reported.
- **CS-2, accepted.** "Not held" bullet removed from the Day side; restated under "Both / the audit's own errors" as a coverage note with registered C2.
- **CS-3, accepted (post hoc).** Replies (a) Ne double-count, (b) empty start contested (M-201 critic position quoted), (c) one-time transit recorded beside DS-2. The island-model Ne = N_T/(1 - F_ST) step is from memory, not verified, and labelled so; which Ne the 1e4 is goes to Open.
- **CS-4, accepted.** m = 0 sentence added to the L-b row and the critic bullet (follows from the registered update p -> (1 - m) p + m pbar: at m = 0 every deme other than deme 0 stays at k = 0; m = 0 is not a grid cell, so this is model logic, not a run result).

### NOTE
- CR-3: committer date and the unrecorded smoke md5 / push stated in Files and Run disclosures. CR-4: L(20) item withdrawn. CR-5: marked resolved. CR-6: conjunction kept as score of record. CR-8: builder numpy 2.5.3 = pin (post hoc, read now). DS-5: no move, kept descriptive. CS-5: untested families moved to Open. CS-6: added to the R-rate row and the critic bullet.

### Numbers changed
S4 r_P against u at 4nm 0.2 and 1 (1.023 -> 1.021, 1.008 -> 1.006); S4_pan below u (1.5% -> 1.7%). New post hoc numbers: DS-2 delays, shares and the 4nm 0.611 threshold. No registered number, band, hit/miss call or verdict outcome changed.
