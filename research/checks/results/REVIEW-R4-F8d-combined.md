# REVIEW R4 F8d / M-126: combined review (D-40)

Reviewer: fresh reviewer agent (did none of the F8d work), 2026-12-10/11. Gap: owner.
Inputs: write-up `research/checks/results/R4-F8d.md` (c0f99c1); registration `research/checks/f8d_m126_island.py` at `adb7838`; raw `results/raw/f8d_m126.{json,out,host}`, `f8d_hostsmoke.out` (e00bf70); `docs/research/math/objects.yaml` (M-126, M-201), `math/sources/gene-flow.md`, `parameters.yaml`, claim B7.
Method: one local recomputation of every statistic from `f8d_m126.json` with an independent script (scratch, not committed; `research/.venv/bin/python -I`, under 1 s, under 100 MB), calling only `wf.kimura_u` and `wf.diffusion_cond_fix_time` for the references. Every number of mine below that is not in the registration is **post hoc**.

**Verdict: changes requested** (3 MAJOR: two Day-side, one critic-side; none in correctness). The registered calls are all right; the MAJORs are about what the write-up says the result means.

## Part 1. Correctness

### Run integrity (recomputed)
| Item | Write-up | Recomputed | OK |
|---|---|---|---|
| Script md5 at `adb7838` | fc3f492e… | `git show adb7838:…` → fc3f492e96e4c14d23c0cb8ffb06d14d = `.host` | yes |
| `wf.py` md5; last change | fd3967f5…; 36a7ff9 | same; 36a7ff9 | yes |
| json / out md5 | 10eb7fec… / f5e9151f… | same | yes |
| Later commits touching the script | none | none (`git log` lists adb7838 only) | yes |
| Registration before main | 05:18:11 UTC | author date 05:18:11, **committer date 05:19:13**; main start 05:19:34 | yes (see CR-3) |
| Printed analysis lines = json `lines` | — | all 27 lines identical | yes |
| CPU, RSS, censored | 813.0 s, 46 MB/worker, 79.6 MB, 0 | 812.96 s, 46.25 MB, 0 in every cell | yes |
| Host smoke facts | G1 FAIL ×3 (0/8), S4_pan t 1.055 FAIL, 6 censored | same (2+3+1 censored) | yes |

### Registered statistics (recomputed from json)
Engine bands: G1 z = -0.32, -0.91, +0.37, -1.02, -0.16 (all within 3 SE of 0.1); G2 Nn_pan t = 4,002.5 ± 47.5 vs 3,999.0 (z 0.07); S4_pan P_fix z = -0.96 vs u = 0.003993, t ratio 0.9969; S20_pan z = -0.47, t ratio 0.9971. All pass. Every cell value in the write-up's table (P_fix, r_P, tol, band_P, t, r_T, band_T, n_fix/n, L) reproduces to the printed digits. R-flow Δ (z): Nn -3,271.7 (-30.9), S4 -1,982.6 (-49.6), S20 -595.5 (-92.4). R-rate "critic", R-latency "Day", R-flow "refuted"; A2-A6 hit; printed Day conjunction miss, critic hit. A4 r_T/L 1.087, 1.032, 1.024, 1.010; A5 S4 1.032, 1.018, 1.018, 1.009; S20 0.896, 0.970, 1.001, 1.009: all inside their bands. Every hit/miss call in "Predictions versus results" matches the registered wording. The verdict moves proposed (T4, three-row readings table, the "lead decides" and "no move" branches not triggered) are exactly what the docstring licenses.

### Findings
**CR-1 MINOR. Wrong post hoc numbers (S4 against Kimura u).** The write-up gives S4 structured r_P against u as "1.023, 1.008, 1.030, 0.995" and says S4_pan "sits 1.5% below u". From the json: 1.0214, 1.0057, 1.0300, 0.9948, and S4_pan / u = 0.9832, i.e. 1.7% below (z -0.96). The first two were evidently computed from rounded printed P_fix. Fix: replace with 1.021, 1.006, 1.030, 0.995 and "1.7% below u (0.96 SE)". Add: the four S4 r_P share one denominator (S4_pan), so their common excess over 1 is mostly one draw of the panmictic cell, not four independent upward signals; the sentence "if there is a structure effect on P_fix here it is upward" should say the data show no effect at the 0.10 resolution and no significant one below it.

**CR-2 MINOR. "Only reading that changes a count" contradicts the registration's own materiality text.** The registration says "only R-rate moves a count" and in the next sentence "Latency shifts an empty-start count by the extra transit once (M-201)". The write-up carries both: the readings table says R-rate is "the only reading that bears on the accounting gap", the critic bullet says "Under the only reading that changes a substitution count, structure does not slow the pace", while the R-latency row says it "moves an empty-start count". Fix: say "the only reading that changes the steady-state rate"; the latency reading changes an empty-start count, by an amount quantified in DS-2.

**CR-3 NOTE. Registration timestamp.** Cite the committer date (05:19:13 UTC), not the author date; it is 21 s before the recorded main start. Pre-registration holds either way, but the host smoke launch time is not recorded, so whether the smoke ran on the committed file cannot be shown (its md5 is not in `.host`). The registration's "commit and push first" is not evidenced. Fix: state both facts in "Run disclosures"; no number changes (the main ran the committed bytes).

**CR-4 NOTE. Docstring "slips".** 3,996 vs 3,999 is real (wf gives 3,999.0); G2 used the computed value, so no band moves. "L(20) written 1.041 where … 1.0405" is not a slip: 1.0405 rounds half-up to 1.041. Fix: drop the second item.

**CR-5 NOTE. Stale "looked wrong" item.** The manifest now cites `adb7838` (compute-manifest.md line 144, commit 291280d). Fix: mark resolved.

**CR-6 NOTE. D1/D2 split.** The registered printed score is the conjunction (miss). Reporting D1 miss / D2 hit separately is a fair decomposition and is labelled; keep the conjunction as the registered score of record.

**CR-7 MINOR. Quote not checked against raw text (hard rule 2).** The gene-flow@L3 sentence is the target of every verdict line and comes only from the source map. I confirmed the held copy (`sources/raw/refresh-2026-11-08/p-neutral-drift-and-gene-flow/`) is not on this workstation either. B7 q1 matches the claim file verbatim. Fix: before integration, grep `body.txt` L3 on the machine that holds it (sha256 in the source map) and record the check; until then keep the write-up's caveat in "Open".

**CR-8 NOTE.** numpy version is not in `.host`; seeded draws are reproducible only given the version. Fix: add the builder numpy version as a post hoc line.

## Part 2. Day-side steelman

What the evidence gives Day, at full strength: his stated mechanism ("a species-wide substitution needs migrants to spread an allele between demes"; "limited gene flow adds a stage") is confirmed in direction and close to the registered size in all three classes, at 4nm 0.2 to 5 (r_T 1.16 to 5.49, 9 to 120 SE above 1). That point was held in no file before (M-126 critic position: "a latency effect is not held"). What it costs him: under the rate reading his sentence fails in every cell, as his own paper (B7 q1) says it should for neutral alleles; under the literal reading it fails at z -31 to -92.

**DS-1 MAJOR. The selected-class rate test sits inside a theorem's domain; its severity is overstated and its scope is dropped where the verdict travels.** The model is soft selection, genic (additive) fitness, conservative island migration, no extinction. For that model Maruyama (1970, Genet Res 15:221; 1974, Theor Pop Biol 5:148), the very sources Day cites in B7 q1 and the object lists, give P_fix independent of structure for genic selection as well as neutral alleles (weak-selection result; from memory, not fetched here: verify before relying on it). The registration's reachability note ("finite-D and strong-F_ST effects can move it") and the write-up's "the parts of this check that could have failed were D1/C1 in S4 and S20 at strong structure" therefore overstate how severe the D1 test was: S4/S20 invariance is a confirmation of the theorem in its own domain, not an independent test of Day. The regimes where his rate reading could hold (extinction-recolonization, hard selection with local extinction, non-additive dominance, source-sink migration; Whitlock 2003 and Barton 1993 are already in the candidates list) were left out by the audit's choice of model, not his. Yet the licensed R-rate text, "Day's sentence fails under the rate reading", is unscoped in the readings table. Fix: (a) in the severity note and "Who this helps", say the S4/S20 rate cells confirm Maruyama invariance inside its domain (the only part not pinned by theory is the size of departures at 2N_T s = 4-20 and D = 10, which is what A3 measured); (b) in the readings-table R-rate row, add "for soft, additive selection with conservative migration (the domain of Maruyama's result); untested where that result does not hold"; (c) leave the outcome "critic" unchanged.

**DS-2 MAJOR. The latency reading's materiality is asserted, not computed, and under M-201's own figures it is material at strong structure.** The write-up treats latency as moving "an empty-start count only … once" and so as not bearing on the gap. R1 is a number. Post hoc arithmetic (mine, M-201 statement: E[F] ~ μL(T - 4Ne), T = 252,000; Ne = 1e4 from `parameters.yaml`, `verified: false`): replacing 4Ne by the measured structured time r_T x 4Ne adds (r_T - 1) x 40,000 generations of delay: 4nm 0.2: 179,600 (85% of the panmictic count's window T - 4Ne = 212,000); 4nm 1: 34,700 (16%); 4nm 5: 7,600 (3.6%); 4nm 20: 2,000 (1.0%). With the registered L(m), the R1 threshold (25%) is crossed when 4nm < 0.61 (F_ST > about 0.57). So under the empty-start premise the latency reading moves Day's count by more than 25% at strong structure and by about 16% at 4nm = 1. Fix: add this as a labelled post hoc line in "What this does and does not settle" and in the R-latency row: "material under R1 iff 4nm < ~0.6 with an empty start and Ne = 1e4; real structure unknown (variables_missing)". The critic reply (CS-3) belongs next to it.

**DS-3 MINOR. Half of the sentence holds under the rate reading, and the write-up does not say so.** "gene flow not only doesn't help": under R-rate, gene flow does not raise the substitution rate at any m (r_P 0.98-1.05 from 4nm 0.2 to panmixia). Whatever critic or reader suggested that gene flow could close the accounting gap is answered by the same invariance that sinks "hindrance". The readings table records only that the sentence "fails". Fix: in the R-rate row, "first clause ('doesn't help') holds; second clause ('hindrance') fails", in the same row and type.

**DS-4 MINOR. Rule RD on the field reading should be stated, not deferred silently.** The write-up itself finds R-latency the reading under which the sentence is most defensible; rule RD says a field takes that reading. The registration's "only R-rate bears on the gap" is a materiality claim, not a reading choice, and DS-2 shows it is conditional. Fix: say plainly that under RD the field reading would be R-latency ("holds", with the CS-1 caveat recorded as a second reading), and that the R-rate failure is the rate-reading verdict; let the lead rule.

**DS-5 NOTE.** The latency band labels 4nm = 5 "similar" while r_T is 1.16-1.19 at 9-27 SE; the write-up already flags this. Agreed: keep as descriptive, no move.

Cost to Day, stated as prominently: under the rate reading he is wrong in all 15 cells by his own cited principle, and the literal reading (more gene flow hinders) is wrong at every m and in every class.

## Part 3. Critic-side steelman

What the evidence gives the critics, at full strength: the only steady-state effect that matters for a substitution count, the rate, is invariant in every class, including F_ST about 0.80; Day's own paper states this for the neutral case; more gene flow shortens fixation in every class at z -31 to -92. What it costs them: the M-126 critic position had no latency result, and the latency effect that now exists runs in Day's direction, of the registered size.

**CS-1 MAJOR. The R-latency credit inverts the sentence's subject; rule N should be tried on Day's own step.** The sentence says gene flow is the hindrance. What the run shows is that *limited* gene flow lengthens species-wide fixation and *more* gene flow shortens it. The source map records Day's own chain: P "needs migrants to spread an allele between demes", I "limited gene flow adds a stage", C "[gene flow] slows fixation". The premise and inference are confirmed; the conclusion names the remedy as the obstacle. "Day's direction holds under the latency reading" credits the premise to the conclusion. Reading "gene flow" as "dependence on gene flow / population structure" is plausible (rule C), so R-latency stays a reading; but the write-up's sentence "the reading under which the quoted sentence is most defensible is R-latency, which matches the mechanism Day states" lets the lead give the field a "holds" without seeing that the step I -> C is a candidate non-sequitur against his own material (rule N). Fix: in the R-latency row write "premise confirmed (structure lengthens latency); the conclusion's subject is inverted: the lengthening comes from too little gene flow" and record rule N on I -> C as a second reading with its own verdict (RD: all plausible readings reported).

**CS-2 MINOR. "Not held" is turned into a Day win over critics.** "The critic position on M-126 said a latency effect 'is not held' in any file. It is now held, and it runs in Day's direction." "Not held" in objects.yaml is the audit's file-coverage note ("no structured-population fixation time in any held file"), and the registration itself says critics predict longer latency too (C2: "the band cannot separate sides"). Fix: "no file held a latency computation; it is now held; no side disputed its direction" and move it out of the side-scoring bullets.

**CS-3 MINOR. The latency materiality (DS-2) has a strong reply that must sit beside it.** (a) Ne = 1e4 is a diversity-scale figure; a diversity-based Ne of a structured population is already the structured (coalescent) Ne, larger than N_T by about 1/(1 - F_ST) in the island model, so multiplying 4Ne by L again double-counts the latency. (b) The empty-start premise itself is contested in M-201's critic position (R4 B1c/B4a). (c) The latency is a one-time transit; it does not touch the rate. Fix: record these with DS-2, both labelled post hoc.

**CS-4 MINOR. The literal reading fails without simulation; the write-up understates it.** At m = 0 a new mutation in deme 0 can never reach the other demes (the code's migration step is skipped and k stays 0 there), so species-wide fixation has probability zero: with no gene flow there is no species-wide fixation at all. The R-flow failure is not just "clear" on a grid of 4nm 1 vs 20; it is total at the limit. Fix: one sentence in the R-flow row: "at m = 0 species-wide fixation of a new mutation is impossible, so gene flow is necessary for it".

**CS-5 NOTE. "Who this helps Day", third bullet.** Listing untested model families as a Day point is not credit from the evidence; it is the audit's limits list. Fix: move it to "Open" (where it already appears) or label it "untested, could go either way".

**CS-6 NOTE.** Rule N self-consistency is also available without simulation: the post's "hindrance to the pace of … neutral substitution" sits against his own B7 q1 ("the neutral substitution rate is exactly μ"). The write-up uses B7 q1 as the reason; it may say outright that, under the rate reading, the post contradicts his paper.

Finding against the critics' own side, stated as prominently: the latency effect is real, of about 1/(1 - F_ST), visible even at 4nm = 5, and is the effect Day's mechanism names; critics had nothing on file for it.

## Counts
| Section | BLOCKER | MAJOR | MINOR | NOTE |
|---|---|---|---|---|
| Correctness | 0 | 0 | 3 (CR-1, 2, 7) | 5 (CR-3, 4, 5, 6, 8) |
| Day-side | 0 | 2 (DS-1, 2) | 2 (DS-3, 4) | 1 (DS-5) |
| Critic-side | 0 | 1 (CS-1) | 3 (CS-2, 3, 4) | 2 (CS-5, 6) |
| Total | 0 | 3 | 8 | 8 |

## Wrong numbers (old -> right)
- S4_4nm0.2 r_P against u: 1.023 -> 1.021
- S4_4nm1 r_P against u: 1.008 -> 1.006
- S4_pan below u: 1.5% -> 1.7% (z -0.96)
- Docstring L(20) "1.041": not wrong (1.0405 rounds to 1.041); remove from the slip list.
