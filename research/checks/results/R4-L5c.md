# R4 L5c (PH-2 stage 2): an explicit two-locus count of Day's zero-reported statistics at weak s, with a bound valid under kept-sweep conditioning

> **Post hoc banner (fix pass phase 3, 2026-12-12; D-70).** The headline results below ("Result in brief") are those of the **post hoc two-date rerun** (fix dc15167, outputs 08a22bf). The registered run's one-date U_B and PCB are **not bounds** (first review C-1) and are superseded; its text and scores are kept for the record in "Registered run (historical)" and in the sections marked REGISTERED. Each superseded figure is listed old -> new at the head of "Result in brief". s is in L5 units throughout unless marked s_Day (s_Day = s_L5 / 2, R4-L5 s9a). Nothing here moves a verdict value; all moves are proposals, ruled by the lead (D-70).

Claim C (`docs/research/claims/C-adna-zero-fixations.md`), rows R-a (s = 1e-3, Q44; post hoc s9a note: this "1e-3" is s_L5 = 1e-3 = s_Day 5e-4 under the convention since withdrawn; Q44's own s_Day 1e-3 is s_L5 2e-3, which is not in the grid, rerun-check C-1) and R-b (any s <= 1e-2) of its Readings table, and the audit's own post hoc figure PH-2 (R4-L5-C1a). Statements under test (verbatim, `sources/quotes-day.md`), tagged **dialectic** as in R4-L5:
- Q53 (Z23046531 p.6, 2026-09-29): "Across 1.14 million autosomal loci and 7,000 years of European prehistory, zero alleles moved from below 50% starting frequency to regional fixation, and zero moved from below 10% to fixation, in either run."
- Q55 (blog 2026-01-14, para 5): "The observed fixation count was zero. Not a single allele in 1.2 million crossed from rare (<10% frequency) to fixed (>90% frequency) in seven thousand years."
- Q44 (blog 2026-01-19, para 5): "... s = 0.001 (selection coefficient, Zeng et al 2021) t ≈ 19,800 generations per fixation".

The audit's own figure under test is PH-2 (R4-L5-C1a, post hoc): "Under the Day-favourable bracket, at Day's own Q44 value s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25 expected events" (D2_tp Z50 v62, hard: 1.428 / 3.148 / 1.663 / 24.71 for const1e4 / Gravel / Gazave / Nelson). *(Post hoc s9a note, rerun-check C-1: PH-2's "s = 1e-3" is in L5 units, s_L5 = 1e-3 = s_Day 5e-4, half of Q44's value. Q44's s_Day 0.001 is s_L5 2e-3. PH-2 was computed and is tested at s_L5 = 1e-3, so the test is like-for-like; the phrase "Day's own Q44 value" in the quoted figure is wrong.)*

## Result in brief

**Everything in this "Result in brief" is post hoc (rerun of the corrected two-date bound, not blind; fix dc15167 written after the registered results and the first review were seen).** The registered run's brief is kept below, unedited, as "Registered run (historical)".

Superseded figures (old, registered one-date run -> new, post hoc two-date rerun):

| Where | Old | New |
|---|---|---|
| Settlement | "Nothing is settled at any s" | s_L5 1e-3: settled CRITIC (independent sweeps); 3e-3 unsettled; 1e-2 settled MIXED |
| V-pos | FAILED (s = 0.1 not run) | PASS (635.6 at 0.05; 1.359e4 at 0.1) |
| gy20 | NOT RUN | ran at every s |
| Rd-S U_B max, 1e-3 / 3e-3 / 1e-2 | 0.001355 / 0.1617 / 1551 | 0.02746 / 0.9873 (SENSITIVE) / 1.935e4 |
| PH-2 ratios bracket / U_B (const1e4 / Gravel / Gazave / Nelson) | 8.736e4 / 4.097e12 / 1.8e5 / 1.083e62 | 3,372 / 3.409e10 / 1,865 / 5.913e47 |
| B10 min ratio | 4.864e16 | 8.897e11 |
| bracket / PCB | 0.90 (const1e4 only not excluded) | 0.101 (const1e4), 0.042 (Gazave) not excluded; Gravel 3.69e3, Nelson 1.65e39 excluded |
| k\* at 1e-3 | 3 | 2 |
| bound / explicit count at s = 0.05 | about 1.4e4 | about 3.1e4 (8.6e3 to 3.7e4 per candidate) |

1. **s_L5 = 1e-3 (s_Day 5e-4): settled CRITIC for independent sweeps, under every reading, ci99 and gy20.** U_B max 0.02746 (Rd-S), 2.209e-5 (Rd-P-fix), 0.01335 (Rd-P-90), 2.571e-60 (Rd-F); L_X min 0. Margins 36x, 4.5e4x and 75x (ci95), and 7.1x, 800x and 4.9x under gy20 (rerun-check C-7). Scope: the overlap rule fired (k\* 2, max k_tight 34.9, Nelson hard), so the label holds for independent sweeps only (rerun-check D-3).
2. **This is not Q44's s.** Q44's s_Day 0.001 is s_L5 = 2e-3, which is not in the grid. It lies between a settled CRITIC (1e-3, independent sweeps) and an unsettled s (3e-3). Descriptively, U_B rises with s in all 8 main cells and every reading on this grid (reviewer recompute R1: 0 non-monotone cells), and at 3e-3 two of three agreement readings are CRITIC under ci95 (rerun-check K-2). That is a description, not a settlement: settling R-a at Q44's s needs a registered cell set at s_L5 = 2e-3 (rerun-check D-1).
3. **s_L5 = 3e-3 (s_Day 1.5e-3): unsettled, on two grounds.** The readings disagree, as they already did in the registered run (Rd-P-90 MIXED, U_B 2.218, unchanged). And the two-date term made Rd-S SENSITIVE: CRITIC at ci95 by 1.3% (0.9873), MIXED under ci99 (1.055) and gy20 (7.261) (rerun-check C-3). Rd-P-fix is CRITIC (0.2071).
4. **s_L5 = 1e-2 (s_Day 5e-3): settled MIXED.** U_B max 1.935e4 (Rd-S), 1.287e4 (Rd-P-fix), 6.215e4 (Rd-P-90). MIXED here means neither band can be certified; it is not evidence of events. E_X <= 4.4e-28 in every main cell (largest link move 0.46, none >= 0.85). But the explicit count cannot tell 0 from about one event at 1e-2 (a cell simulates 3.6e5 to 6.5e5 links; rates near the CRITIC threshold would usually give no simulated event), and where events exist (s = 0.05) the bound exceeds the explicit count about 3.1e4-fold. So MIXED at 1e-2 is "not distinguishable from about one event", in both directions (rerun-check C-4, K-3).
5. **Validity.** All 38 cells ran. V-pos PASS (L_X 635.6 at s = 0.05; 1.359e4 at s = 0.1). V-repro: every non-bound quantity is identical to the registered run (fix-pass analyst and reviewer R2, 0 differences in 25 cells). The two-date bound is a valid upper bound for kept-sweep counts (derivation in `REVIEW-R4-L5c-rerun-check.md` s1). V-cond2 at full registered size, run by the rerun-check reviewer on builder: PASS, with teeth (the one-date bound exceeded by 0.0573 against 3 SE 0.0399; table in the rerun section).
6. **PH-2 (the audit's own figure): EXCLUDED in all four demographies under the model's LD law (independent sweeps); a law-free bound excludes Gravel and Nelson only.** Ratios bracket / U_B 3,372 (const1e4), 3.409e10 (Gravel), 1,865 (Gazave), 5.913e47 (Nelson); B10 blog brackets at s <= 3e-3: 16 of 16 above U_B, smallest by 8.897e11. bracket / PCB is 0.101 (const1e4) and 0.042 (Gazave), so the law-free bound does not exclude those two. The registered rule (U_B) governs, not PCB (no move rests on PCB, s3). PH-2 goes under "Both / the audit's own errors" (lead ruling D-70); Day's own statements are unaffected.
7. **Proposed moves (lead rulings D-70; none changes a value).**
   - **R-a:** `contradicted` (scoped), unchanged. The comment must not say "settled by R4 L5c". Proposed: "L5c (post hoc rerun) settles CRITIC at s_L5 = 1e-3 (s_Day 5e-4) under every reading, independent sweeps; Q44's s_L5 = 2e-3 is not in the grid; 3e-3 is unsettled".
   - **R-b:** `contradicted` (scoped), unchanged, no move (3e-3 unsettled). Recorded with it (rerun-check D-2): under the registered mirror s6 ("all three settled with different labels -> `contested`"), 1e-3 is CRITIC and 1e-2 is MIXED, so **any** settlement at 3e-3, CRITIC or MIXED, would move R-b to `contested` (scoped). `contradicted` survives only because 3e-3 is unsettled.
   - **C, C1, C1a:** no move.
8. **Predictions.** Registered scores stand: Day side MISS, critic side MISS, A1 to A5 and A7 to A9 hit, **A6 MISS, A10 MISS**. Post hoc re-scores (rerun, not registered): A2 hit (Rd-S 0.9873 at 3e-3, margin 1.3%), A6 hit (s = 0.1 now run), A7 hit (min ratio 1,865), A9 hit, A10 MISS (k\* 2). Under MA-32 the Day-side miss is not tallied where DAY was unreachable (first review C-3).

### Registered run (historical; one-date bound, superseded)

The registered run's brief, unedited except for this heading. Its U_B, PCB, PH-2 ratios and settlement reasons are superseded by the rerun above (first review C-1, C-2).

1. **Nothing is settled at any s, so the registration licenses no verdict move.** Each s fails on at least two of the settling conditions in s6:
   - **V-pos FAILED** at every s. Its control s = 0.1 was **not run**, because the gate's registered cost fallback dropped it (see 2). The control that did run, s = 0.05, gave L_X = 635.6 against the 3 required.
   - The **gy20 sensitivity was NOT RUN** (INCOMPLETE in s5's terms) at every s.
   - At s = 3e-3 the **readings also disagree**: Rd-P-90 gives MIXED, the others CRITIC.

   Under s7, a failed V-pos means "no DAY band is credited anywhere (and no CRITIC band, both sides alike)". So the band labels below are **as computed, not credited**. R-a and R-b keep `contradicted` (scoped) with "not settled". The C field, C1 and C1a do not move.
2. **Why 13 of 38 cells were not run (registered order, mechanical).** The gate projected 10.63 h for all 38 cells at W = 3, against the 5 h cap. It then dropped cells in the registered order:
   - gy20 at 1e-2: 9.66 h
   - gy20 at 3e-3: 8.67 h
   - gy20 at 1e-3: 7.70 h
   - control s = 0.1: 4.58 h. The light-cell RSS projection fell from 2,456 to 1,458 MB, which allowed W = 5.

   25 cells ran (24 main, plus the s = 0.05 control). The main run took 5,054 s (1.40 h), against the projected 4.58 h.
3. **Bands as computed** (all from validated main cells; V-order true in all 25):

   | s | Rd-S | Rd-P-fix | Rd-P-90 | Rd-F |
   |---|---|---|---|---|
   | 1e-3 | CRITIC (U_B max 0.001355) | CRITIC (2.209e-05) | CRITIC (0.01335) | CRITIC (2.571e-60) |
   | 3e-3 | CRITIC (0.1617) | CRITIC (0.2071) | MIXED (2.218) | CRITIC |
   | 1e-2 | MIXED (1551) | MIXED (1.287e4) | MIXED (6.215e4) | CRITIC |

   L_X min is 0 in every reading at every s, so DAY is not reached anywhere. ci99 gives the same labels everywhere. The readings are not ranked (MA-33 is open).
4. **PH-2: all four figures EXCLUDED against U_B, by 8.7e4x (const1e4), 4.1e12x (Gravel), 1.8e5x (Gazave) and 1.1e62x (Nelson).** The 16 B10 blog brackets at s <= 3e-3 are all above U_B, the smallest by 4.9e16x. Unlike L5b's withdrawn TB claim, U_B is a bound built for counts summed over **kept** sweeps:
   - It conditions on the realized focal path and on the realized LD at 6,500 BP.
   - V-cond passed in all three settings, and it had teeth: TB failed on the same kept paths at z >= 0.10.

   Per s6, PH-2 is recorded under "Both / the audit's own errors": an audit post hoc figure read a bracket as a count. Two caveats belong with it:
   - **Independent sweeps only.** The overlap rule fired. Under 3 superposed pushes, the const1e4 and Gazave figures are within U_B.
   - **The model's own tau-state law.** PCB, which is valid for every tau-law including the bracket's two-point law, does not exclude the const1e4 figure (bracket / PCB = 0.90). Both caveats are post hoc and below.
5. **The explicit count sees nothing at weak s.** E_X <= 3.3e-35 in every main cell at s <= 3e-3, and L_X = 0 in all four hard cells at s = 1e-3. No simulated link moved >= 0.85 between sampling dates in any cell. The largest move was 0.377 at s <= 3e-3 and 0.462 at 1e-2.
6. **Predictions:**
   - Day side **miss**. Critic side **miss**, on one sub-clause: Rd-P-90 at 3e-3 is MIXED.
   - A1 to A5 and A7 to A9 hit.
   - A6 **miss**: s = 0.1 was not run.
   - A10 **miss**: overlap is not bounded (max k_tight 34.9 >= k\* = 3).

## Files

- Registration `research/checks/l5c_ph2_stage2.py`, a8ce294 (2026-12-11 09:29 -0700; script alone, before any real-size run). Post hoc e6d3b6f (10:11 -0700) is a JSON serialisation fix only (`_json_np`; diff checked: two `default=` arguments and the helper). Run md5 efe8c0f8… matches the working tree.
- Raw outputs, all in `research/checks/results/raw/`; md5s are in `l5c.host`, and the five checked here match:
  - `l5c_hostsmoke.out`, `l5c_gate.out`, `l5c_main.out`, `l5c_analysis.txt`, `l5c_chain.out`
  - `l5c/l5c_plan.json`, plus 25 cell jsons `l5c/l5c_<cell>.json`
  - `l5c/l5c_tables.npz`: local only, md5 a4806fc3…
- Host: builder (`l5c.host`), W = 5 from the gate plan, RAM argument 7 GB.
- Parents, imported unchanged: L5 (0e6da82), L5-C1a (1c6e983), L5b (7f56d86).

## What was registered (summary; the docstring governs)

The registration replays L5-C1a's own forward passes with their seeds (V-replay), so the kept sweeps, n_wc and the scale are C1a's. It draws C1a's linked SNPs by C1a's law and simulates each sampled link exactly along the realized focal path with a two-locus Wright-Fisher step. Given the path, this is exact, because a neutral SNP does not change the focal's law. Objects:
- **E_X** is the explicit expected count. Only its lower limit is reliable, so it is used for DAY.
- **E_B** is the path-conditional bound, averaged over the simulated tau-states. Its shift is A = (x_T - x_tau) D_tau + r sum |x_T - xs_t|, with a sub-Gaussian tail in Vc. It is used for CRITIC (U_B is its upper limit).
- **PCB** is the same bound taken as a sup over the tau-state. It is valid for every tau-law and is reported only.
- **E_X^TP and E_X^F** are window-only explicit counts from the bracket's two-point tau-law and from the formula's mean law.

Estimation is Hansen-Hurwitz over 1,200 sampled kept sweeps per cell, with one-sided 95% limits.

Bands: DAY needs L_X >= 3 in all 8 main cells, and CRITIC needs U_B <= 1 in all 8. The same form applies to both sides.

Readings (rule RD; not ranked, MA-33 open):
- **Rd-S:** sample statistics Z50 v62, Z50 v66 and B10 blog.
- **Rd-P-fix:** fixation at 1.0.
- **Rd-P-90:** > 90% at present (the Q55 threshold; L5b review C-2).
- **Rd-F:** focal sites only. It is reported but is not part of the agreement test.

Sensitivities are gy20 and ci99. "Settled" at an s needs all of these:
- the readings agree;
- not SENSITIVE;
- not INCOMPLETE or INVALID;
- the gate and V-pos passed.

The mirror move table is in s6 (MA-31). Side predictions and A1 to A10 are criterion-only, not blind (s8 disclosure).

## Run record

- **Hostsmoke:** every one of the 38 cells completed at smoke sizes ("hostsmoke cells ok in 71.1s").
- **Gate, first launch:** crashed in `json.dump` on a numpy bool. Per the e6d3b6f docstring, it had printed only validations, timings and the cost plan, with no result value. The fix is serialisation only, and it was committed before main.
- **Gate relaunch (as printed):** every validation PASS (next section). Anchors: const1e4_hard_s0.01 pass 1 took 25.2 s at 144 MB, and Nelson_standing_s0.01 took 27.7 s at 212 MB. Explicit simulation ran at 5.83e6 SNP-generations/s. The plan steps were:

  | Plan step | Cells | W | Projected makespan |
  |---|---|---|---|
  | None (all) | 38 | 3 | 10.63 h |
  | ('gy20', 0.01) | 34 | 3 | 9.66 h |
  | ('gy20', 0.003) | 30 | 3 | 8.67 h |
  | ('gy20', 0.001) | 26 | 3 | 7.70 h |
  | ('pos', 0.1) | 25 | 5 | 4.58 h |

  The gate ended "GATE PASS (55.2s)".
- **Main:** 25 cells, "main done, 5053.9s", no error lines. The largest cell was Nelson_standing_s0.001 at 3,512 s wall and **5,658 MB RSS**. The gate's projected heavy-cell peak was 1,406 MB (see Looked wrong 6).
- **Chain:** `chain-exit 1` at 17:04:55 (the crashed gate), then `chain-exit 0` at 18:36:42 UTC.

## Validations (REGISTERED)

| Validation | Result (as printed) |
|---|---|
| V-keys | 38 C1a jsons; PH-2 figures within 0.1%: PASS |
| V-replay (reduced, 4 cells) | identical (const1e4 hard and standing 3e-3, Nelson hard 1e-2, Gravel standing 1e-3): PASS |
| V-replay-full (anchors) | replay vs meta True for both anchors: PASS |
| V-neutral | r = 0: mean 0.4993, var 0.04511 vs WF 0.04534. r = 0.01: mean 0.4989, var 0.04519 vs WF 0.04534. PASS |
| V-LD | mean D_T 0.1331 vs (1 - r)^T 0.1326; r = 0 tracking ok: PASS |
| **V-cond** (the C-1 test) | Setting 1 (kept 517 of 200,000): every z and both directions within the bound. Empirical tails reach at most 0.2070 (dir -1, z = 0.05) against bound 0.9673, and 0.0077 against 0.3031 at z = 0.30. **Teeth ok:** TB was exceeded on the kept paths at z = 0.10 to 0.30 (0.9420 vs 0.8187 up to 0.4391 vs 0.1653) and held only at z = 0.05. Setting 2 (kept 32,890) and setting 3 (kept 524, random y1 and y0): all ok. PASS |
| V-tab | monotone, sup >= value, for all three candidates: PASS |
| Per cell: replay_meta, path, links | True in all 25 cells |
| V-order (E_X_hat <= U_B) | True in all 25 cells |
| **V-pos** (A6) | s = 0.05: L_X (S\*) 635.6 (>= 3). s = 0.1: **cell not run** (dropped by the gate). **FAIL** |

V-cond tests validity, not tightness. Its margins are wide (factor 4.7 to 39 in setting 1, direction -1). It is the test that would have caught L5b's C-1, and here its teeth fired.

## Results (REGISTERED, lines as printed in `l5c_analysis.txt`)

*Historical (post hoc note, 2026-12-12): the U_B, PCB and PH-2 ratios in this section come from the one-date bound, which is not a valid bound for kept-sweep counts (first review C-1). They are superseded by the rerun section at the end; the lines are kept as printed for the record.*

### Bands per s
```
s=0.001  Rd-S      CRITIC    L_X min 0  U_B max 0.001355  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.001  Rd-P-fix  CRITIC    L_X min 0  U_B max 2.209e-05  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.001  Rd-P-90   CRITIC    L_X min 0  U_B max 0.01335  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.001  Rd-F      CRITIC    L_X min 0  U_B max 2.571e-60  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.001  overlap: k* 3, max k_tight 34.9, max weighted links per panel SNP 280 -> independent sweeps
s=0.001  readings agree: True; settled: False
s=0.003  Rd-S      CRITIC    L_X min 0  U_B max 0.1617  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.003  Rd-P-fix  CRITIC    L_X min 0  U_B max 0.2071  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.003  Rd-P-90   MIXED     L_X min 0  U_B max 2.218  sens {'ci99': 'MIXED', 'gy20': 'NOT RUN'}
s=0.003  Rd-F      CRITIC    L_X min 0  U_B max 7.676e-59  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.003  overlap: k* 2, max k_tight 41.7, max weighted links per panel SNP 333 -> independent sweeps
s=0.003  readings agree: False; settled: False
s=0.01   Rd-S      MIXED     L_X min 0  U_B max 1551  sens {'ci99': 'MIXED', 'gy20': 'NOT RUN'}
s=0.01   Rd-P-fix  MIXED     L_X min 0  U_B max 1.287e+04  sens {'ci99': 'MIXED', 'gy20': 'NOT RUN'}
s=0.01   Rd-P-90   MIXED     L_X min 0  U_B max 6.215e+04  sens {'ci99': 'MIXED', 'gy20': 'NOT RUN'}
s=0.01   Rd-F      CRITIC    L_X min 2.71e-57  U_B max 1.042e-30  sens {'ci99': 'CRITIC', 'gy20': 'NOT RUN'}
s=0.01   overlap: k* 1, max k_tight 39.7, max weighted links per panel SNP 317 -> independent sweeps
s=0.01   readings agree: True; settled: False
```
These labels are as computed. Under s7, V-pos failed, so no DAY or CRITIC band is credited at any s.

### PH-2 and the B10 brackets (printed)
```
const1e4  bracket 1.428  E_X 0 (L 0)  E_X^TP 0  U_B 1.634e-05  PCB 1.589  ratio bracket/U_B 8.736e+04 -> EXCLUDED
Gravel    bracket 3.148  E_X 0 (L 0)  E_X^TP 0  U_B 7.685e-13  PCB 3.523e-06  ratio bracket/U_B 4.097e+12 -> EXCLUDED
Gazave    bracket 1.663  E_X 0 (L 0)  E_X^TP 0  U_B 9.235e-06  PCB 1.24  ratio bracket/U_B 1.8e+05 -> EXCLUDED
Nelson    bracket 24.71  E_X 0 (L 0)  E_X^TP 0  U_B 2.282e-61  PCB 6.06e-55  ratio bracket/U_B 1.083e+62 -> EXCLUDED
B10 blog brackets at s <= 3e-3: 16 of 16 above U_B; min ratio 4.864e+16
```

### Per main cell (S\* over candidates; cell totals including the focal part; printed, rounded here)

| Cell | E_X | L_X | U_B | PCB | E_X^TP | max jump | max focal net |
|---|---|---|---|---|---|---|---|
| const1e4 hard 1e-3 | 0 | 0 | 0.00136 | 6.62 | 0 | 0.246 | 0.219 |
| const1e4 standing 1e-3 | 0 | 0 | 0.000538 | 6.73 | 0 | 0.246 | 0.224 |
| Gravel hard 1e-3 | 0 | 0 | 1.06e-08 | 0.000798 | 0 | 0.197 | 0.169 |
| Gravel standing 1e-3 | 0 | 0 | 2.65e-09 | 0.276 | 0 | 0.167 | 0.178 |
| Gazave hard 1e-3 | 0 | 0 | 0.000901 | 5.06 | 0 | 0.301 | 0.240 |
| Gazave standing 1e-3 | 2.57e-60 | 2.57e-60 | 0.000607 | 7.34 | 2.57e-60 | 0.269 | 0.308 |
| Nelson hard 1e-3 | 0 | 0 | 3.42e-29 | 5.77e-24 | 0 | 0.076 | 0.073 |
| Nelson standing 1e-3 | 0 | 0 | 1.18e-28 | 1.35 | 0 | 0.059 | 0.053 |
| const1e4 hard 3e-3 | 0 | 0 | 0.00651 | 478 | 0 | 0.255 | 0.264 |
| const1e4 standing 3e-3 | 9.1e-64 | 9.1e-64 | 0.0382 | 695 | 3.16e-60 | 0.298 | 0.311 |
| Gravel hard 3e-3 | 0 | 0 | 2.92e-06 | 0.849 | 0 | 0.212 | 0.212 |
| Gravel standing 3e-3 | 0 | 0 | 6.43e-06 | 0.605 | 0 | 0.233 | 0.234 |
| Gazave hard 3e-3 | 0 | 0 | 0.0122 | 257 | 0 | 0.300 | 0.271 |
| Gazave standing 3e-3 | 3.32e-35 | 0 | 0.162 | 340 | 3.11e-38 | 0.377 | 0.359 |
| Nelson hard 3e-3 | 0 | 0 | 1.71e-25 | 1.16e-13 | 0 | 0.121 | 0.132 |
| Nelson standing 3e-3 | 0 | 0 | 6.61e-24 | 0.622 | 0 | 0.089 | 0.111 |
| const1e4 hard 1e-2 | 4.99e-30 | 0 | 1.55e3 | 2.28e6 | 7.9e-30 | 0.462 | 0.511 |
| const1e4 standing 1e-2 | 5.31e-32 | 5.31e-32 | 216 | 9.26e5 | 5.98e-32 | 0.461 | 0.494 |
| Gravel hard 1e-2 | 2.38e-46 | 2.32e-46 | 200 | 2.49e6 | 7.19e-44 | 0.414 | 0.429 |
| Gravel standing 1e-2 | 1.16e-42 | 1.16e-42 | 25.9 | 8.85e5 | 1.16e-42 | 0.405 | 0.462 |
| Gazave hard 1e-2 | 7.42e-35 | 0 | 848 | 3.03e6 | 8.78e-39 | 0.459 | 0.548 |
| Gazave standing 1e-2 | 4.37e-28 | 1.97e-46 | 135 | 1.21e6 | 1.04e-30 | 0.442 | 0.474 |
| Nelson hard 1e-2 | 1.04e-56 | 0 | 8.09 | 1e7 | 1.71e-56 | 0.354 | 0.366 |
| Nelson standing 1e-2 | 2.41e-50 | 2.41e-50 | 0.152 | 3.68e6 | 2.41e-50 | 0.351 | 0.383 |

No cell has a link jump >= 0.85 (`n_jump_ge_085` = 0 in all 24).

## Predictions versus results (every registered prediction)

The predictions scored here are the audit's construction from each side's position. Neither side prediction is taken from that side's own quote: the Day-side prediction is the audit's steelman of PH-2, an audit figure. A tally does not count checks where a side's band was unreachable (MA-32). Here both bands were reachable in principle: the registered BRK pre-check gave DAY at every s, and localsmoke showed CRITIC reachable. Scores are as printed and are not rescored. All are criterion-only, not blind (s8).

| Id | Registered prediction (short) | Result | Score |
|---|---|---|---|
| **Day side** (audit's construction; not a Day quote) | L_X (S\*) >= 3 in all four hard main cells at 1e-3 under Rd-S, and the 1e-3 Rd-S band not CRITIC | L_X = 0 in all four. Band CRITIC (as computed) | **miss** |
| **Critic side** (audit's construction; not a critic quote) | Rd-S, Rd-P-fix and Rd-P-90 all CRITIC at 1e-3 and at 3e-3, and every PH-2 figure EXCLUDED | Five of six labels CRITIC. **Rd-P-90 at 3e-3 MIXED** (U_B 2.218, Gazave standing). PH-2: 4 of 4 EXCLUDED | **miss** |
| A1 | E_X_hat (S\*) < 0.01 in every main cell at s <= 3e-3 | max 3.32e-35 | hit |
| A2 | Rd-S CRITIC at 1e-3 and 3e-3 | CRITIC, CRITIC (U_B max 0.001355, 0.1617) | hit |
| A3 | Rd-S at 1e-2 MIXED | MIXED (U_B max 1551) | hit |
| A4 | Rd-P-90 at 1e-3 CRITIC | CRITIC (U_B max 0.01335; L5b's TB gave MIXED, 28.6) | hit |
| A5 | Every main cell at s <= 3e-3: max link move between dates < 0.5, none reaches 0.85 | max 0.377 (Gazave standing 3e-3); 0 links >= 0.85 | hit |
| A6 | V-pos: max_S L_X >= 3 at s = 0.05 **and** at s = 0.1 (const1e4 hard) | 635.6 at 0.05; s = 0.1 not run (gate drop) | **miss** |
| A7 | Every PH-2 figure EXCLUDED by >= 10x | min ratio 8.736e4 (const1e4) | hit |
| A8 | E_X^TP_hat (S\*) < 0.1 in every main hard cell at 1e-3 | 0 in all four | hit |
| A9 | PCB (S\*) > 1 in at least one main cell at 1e-3 | > 1 in 5 of 8 (max 7.34, Gazave standing) | hit |
| A10 | Overlap at 1e-3: k\* >= 3 and k_tight < k\* | k\* = 3; max k_tight 34.9 (Nelson hard) | **miss** |

Scoring notes:
- **Day side.** Both clauses fail. The second clause is read on the computed label, which s7 does not credit. The first clause fails on L_X alone, so the miss holds either way. V-pos's failure does not rescue it. The pipeline is not blind to events: the s = 0.05 control returned L_X = 635.6.
- **Critic side.** The one failing sub-clause is Rd-P-90 at 3e-3, which is Q55's own > 90% threshold. It fails under ci99 too (2.496). Every other clause held as computed. Because no CRITIC band is credited (s7), even the holding clauses are labels as computed.
- **A6.** Half of it is unscorable rather than failed. As worded, "any part missed = miss", so the script's MISS stands. The cause is the audit's own registration (see Both).
- **A10.** k\* >= 3 holds; k_tight < k\* fails. The rule pools across cells: max k_tight comes from Nelson hard, while k\* is set by the cells with the largest U_B (const1e4, Gazave). A per-cell reading, post hoc, is in Open 2.

## Why nothing is settled (exactly)

*Registered run (historical). Post hoc, the rerun ran all 38 cells and V-pos passed; s_L5 1e-3 settles CRITIC (independent sweeps), 3e-3 stays unsettled (readings disagree, and Rd-S is now SENSITIVE), 1e-2 settles MIXED. See "Result in brief".*

s6: settled = the readings agree (Rd-S, Rd-P-fix, Rd-P-90), not SENSITIVE, not INCOMPLETE or INVALID, and the gate and V-pos passed. In the code, `settled` requires `vpos`, and `incomplete` is true when the gy20 sensitivity is "NOT RUN".

| s | Readings agree | ci99 | gy20 | V-pos | Settled | Reasons, each sufficient |
|---|---|---|---|---|---|---|
| 1e-3 | yes (CRITIC) | same | NOT RUN | FAIL | no | V-pos; gy20 incomplete |
| 3e-3 | **no** (Rd-P-90 MIXED) | same | NOT RUN | FAIL | no | readings; V-pos; gy20 incomplete |
| 1e-2 | yes (MIXED) | same | NOT RUN | FAIL | no | V-pos; gy20 incomplete |

Both registered gaps come from the same plan step sequence. The gy20 cells (12) and the s = 0.1 control were the first four entries in the registered drop order. The gate reached the fourth to fit the 5 h cap. The overlap rule ("independent sweeps") is a scope, not a settling condition, and it fired at every s.

## Stop: what the registration licenses (proposed moves only; the lead rules)

The script prints, and this write-up proposes, the following:
- **R-a (s = 1e-3):** no move (unsettled). It keeps `contradicted` (scoped). Every reading's label is recorded above: CRITIC under Rd-S, Rd-P-fix, Rd-P-90 and Rd-F, as computed and not credited. The lead rules under RD (MA-33 open). Proposed comment: "not settled by R4 L5c (V-pos control s = 0.1 and gy20 sensitivity not run; labels as computed CRITIC under all readings, independent sweeps)".
  - *Post hoc (D-70, rerun-check D-1):* superseded by the rerun proposal in "Result in brief" 7: "L5c (post hoc rerun) settles CRITIC at s_L5 = 1e-3 (s_Day 5e-4) under every reading, independent sweeps; Q44's s_L5 = 2e-3 is not in the grid; 3e-3 is unsettled". It does not say "settled by R4 L5c": the registered "R-a (s = 1e-3)" labels s_L5 1e-3 as Q44's value under the convention withdrawn in R4-L5 s9a.
- **R-b (s <= 1e-2):** no move (unsettled at 1e-3, 3e-3 and 1e-2).
  - *Post hoc (D-70, rerun-check D-2):* still no move (unsettled at 3e-3). Under s6, 1e-3 settled CRITIC (independent sweeps) and 1e-2 settled MIXED, so any settlement at 3e-3 would move R-b to `contested` (scoped); `contradicted` survives only because 3e-3 is unsettled.
- **C external field:** no move. **C1, C1a:** no move.
- **PH-2:** all four EXCLUDED, so it goes under "Both / the audit's own errors" (s6). *Post hoc:* still all four EXCLUDED under the two-date U_B, under the model's LD law (independent sweeps); a law-free bound excludes Gravel and Nelson only.

The mirror moves (MA-31), as registered, are listed for completeness. None fires, because nothing is settled:

| Settled outcome | R-a | R-b | C field |
|---|---|---|---|
| DAY | `supported` (scoped) | that value, if all three s agree | proposal: re-derive R-c |
| CRITIC | `contradicted` (scoped; value unchanged; "settled by R4 L5c") | as R-a | no move (argued in s6: CRITIC at s <= 1e-2 confirms R-c's premise and says nothing about s >= s\*) |
| MIXED | `contested` (scoped) | as R-a | no move |
| CONFLICT | no move | no move | no move |

The script proposes none of these. *(Post hoc note: in the rerun, R-a's CRITIC row would carry "settled by R4 L5c", but the lead ruled (D-70) that R-a's comment must not say so, because the settled s is s_L5 1e-3, not Q44's s_L5 2e-3.)*

**R1 materiality.** No verdict value moves, and no Day or critic figure is corrected, so R1 has nothing to score for either side. PH-2 is an audit post hoc figure, not an author's statement. Recording it is s6's registered consequence, not an R1 slip.

## Consequences for other files (proposed only; the operator edits, one at a time)

*Post hoc (2026-12-12): the registered proposals below carry the superseded one-date figures. The proposals for integration are: claim C rows R-a and R-b as in "Result in brief" 7; R4-L5-C1a PH-2 note: "R4 L5c (post hoc two-date rerun, 2026-12-12): the four s_L5 = 1e-3 (s_Day 5e-4) Z50 v62 bracket counts lie above the conditioned bound U_B by 1,865x to 5.9e47x under the model's LD law (independent sweeps); a law-free bound excludes the Gravel and Nelson figures only; the explicit count is 0 in all four cells. PH-2 read a bracket as a count (audit's own error)." ROADMAP B71: stage 2 rerun ran all 38 cells; 1e-3 settled CRITIC (independent sweeps), 3e-3 unsettled, 1e-2 settled MIXED.*

- **Claim C, rows R-a and R-b:** the "not settled" comment above, replacing "stage 2 needed" with the stage-2 status.
- **R4-L5-C1a.md, PH-2 paragraph and the "PH-2 bears on L5" bullet.** Proposed dated note: "R4 L5c (2026-12-11): the four s = 1e-3 Z50 v62 bracket counts lie above the conditioned bound U_B (built for kept-sweep counts; V-cond passed with teeth) by 8.7e4x to 1.1e62x, and the explicit count is 0 in all four cells. PH-2 read a bracket as a count (audit's own error, independent sweeps). Under 3 superposed pushes the const1e4 and Gazave figures are within U_B, and PCB (valid for every tau-law) does not exclude the const1e4 figure."
- **ROADMAP B71:** stage 2 ran; nothing settled (V-pos s = 0.1 and gy20 not run). Whether to run the 13 dropped cells is for the lead.

## Who this helps

*The bullets in this section are the registered run's (historical figures; one-date bound). The post hoc rerun's balance is in "Who this helps (post hoc)" at the end.*

### Day side
- **No verdict moves against him, and nothing is settled at any s (registered).** R-a and R-b stay "not settled". The Day-favourable gy20 sensitivity was not run at any s, so the result has not been tested against 20-year generations.
- **At Q55's own threshold (> 90%), s = 3e-3 is MIXED (registered).** The bound does not certify a zero expectation there (U_B 2.218 in Gazave standing; 2.496 under ci99). At s = 1e-2 every population and sample reading is MIXED, with U_B up to 6.2e4. These are bounds, not counts, but they leave the question open at those s.
- **The overlap rule fires at every s (registered; A10 miss).** At F_DAY, max k_tight is 34.9 to 41.7 tightly linked kept sweeps per panel SNP (Nelson), at or above k\* (3, 2, 1). Every label therefore holds for independent sweeps only, the scope R-d already carries. F_DAY is Day's own rate, so under his premise the independence assumption is strained.
- **PH-2's exclusion is not robust to superposed pushes (post hoc, descriptive).** The smallest k at which U_B(v62 Z50) reaches the bracket, with each cell's own k_tight:

  | Cell | k needed | U_B at k = 2 / 3 | Own k_tight |
  |---|---|---|---|
  | const1e4 | 3 | 0.122 / 31.4 | 2.12 |
  | Gazave | 3 | 0.132 / 16.8 | 2.32 |
  | Gravel | 5 | | 4.33 |
  | Nelson | > 10 | | 34.9 |

  In const1e4 and Gazave the expected tight-linked count per SNP (about 2.1 to 2.3) is close to the 3 needed. This is not a count: k pushes all aligned with the allele is a worst case.
- **PH-2's const1e4 exclusion rests on the model's own tau-state law (post hoc, descriptive).** PCB is valid for every tau-state law, including the bracket's two-point law. It is 1.589 against the bracket's 1.428 (bracket / PCB 0.90), so it does not exclude that figure. In Gazave the PCB margin is only 1.34x. The exclusion by E_B uses the tau-states the explicit simulation produced: founder state Bernoulli(p), hard sweeps from one chromosome. A9 (registered) predicted exactly that PCB alone would not certify CRITIC.
- **Not reached (registered, both sides).** These lie outside the model:
  - admixture and migration, which can move Holocene frequencies a lot;
  - Hill-Robertson interference beyond the k-push bound;
  - genotype error and capture heterogeneity;
  - non-additive dominance.

### Critic side
- **The explicit count of Day's statistics at weak s is zero (registered).** E_X <= 3.3e-35 in all 16 main cells at s <= 3e-3 (A1). L_X = 0 in all four hard cells at s_L5 = 1e-3 (s_Day 5e-4; post hoc s9a correction of "Day's s", rerun-check C-1), against the registered DAY threshold of 3 (Day-side miss). The pipeline does find events where the model has them: the s = 0.05 control gave L_X = 635.6.
- **A bound valid under kept-sweep conditioning puts every reading at s = 1e-3 far below 1 (registered; as computed, not credited under s7).** U_B max is 0.00136 (Rd-S), 2.2e-5 (Rd-P-fix) and 0.0134 (Rd-P-90), in every main cell, and the labels are unchanged under ci99. At s = 3e-3, Rd-S and Rd-P-fix are CRITIC (0.162, 0.207). This is the conditioning L5b's TB lacked, tested with teeth by V-cond.
- **The bracket's figures are excluded by the conditioned bound (registered; A7).** The four PH-2 figures are excluded by 8.7e4x to 1.1e62x, and all 16 B10 blog brackets at s <= 3e-3 by at least 4.9e16x. For the rest of the bracket: the registered BRK pre-check gave bracket S\* totals of at least 9.43 in every main cell at 1e-3, while U_B is at most 0.00136 (post hoc comparison: >= 6,900x per cell).
- **No simulated event; the bracket's tau-law is not excluded by a law-free bound for const1e4 or Gazave (registered A5, A8; heading corrected post hoc per first review C-5, was "The mechanism the bracket needs does not occur").** At full size, no simulated link moved >= 0.85 between sampling dates in any cell; the maximum was 0.377 at s <= 3e-3 and 0.462 at 1e-2. With the bracket's own tau-law and the model's window dynamics, E_X^TP = 0 in all four hard cells at 1e-3. This replaces L5b's reduced-size stage D evidence with a full-size one. E_X^TP is an explicit count, so only its lower side is reliable.
- **Overlap cuts both ways (L5b review K-4, still applies).** The bracket figures were computed for independent sweeps too, and overlapping sweeps interfere, which lowers hitchhiking.

### Both / the audit's own errors
- **PH-2 read a bracket as a count (registered consequence, s6; audit's own error).** R4-L5-C1a's post hoc PH-2 put "about 1.4 to 25 expected events" on Day's Z50 zero at s = 1e-3. Against a bound designed for the kept-sweep conditioning, all four figures are excluded. This differs from L5b's TB claim, which was withdrawn (review C-1) because TB ignored that conditioning: E_B conditions on the realized focal path and LD, and V-cond showed it holds on kept paths where TB fails. The exclusion holds for independent sweeps and under the model's tau-state law (Day side, above). It pointed toward Day; Day's own statements are unaffected.
  - *Post hoc (rerun, D-70):* the registered U_B rule governs, not PCB. Corrected s: PH-2 is at s_L5 = 1e-3 (s_Day 5e-4), not "Day's own Q44 value" (Q44 is s_L5 2e-3). Wording (rerun-check D-3, D-4): PH-2 exceeds the model's count bound under the model's LD law (independent sweeps), by 1,865x to 5.9e47x; a law-free bound excludes Gravel and Nelson only.
- **The registration's cost fallback disabled its own validation (audit's own design error).** V-pos needs both controls, and s7 withholds every band if it fails. Yet s8's drop order put control s = 0.1 among the cells the gate may drop, ahead of the M_DRAW cuts. Once the gate reached step ('pos', 0.1), V-pos was unpassable, A6 was a miss by construction, and no band could be credited at any s, whatever the main cells showed.
- **The gate's projection was pessimistic on time and optimistic on memory (post hoc).** Main took 1.40 h against the projected 4.58 h, about 3.3x. At that ratio, the 38-cell plan's 10.63 h would have been about 3.2 h, inside the cap, so the drops may not have been needed. On memory, Nelson_standing_s0.001 peaked at 5,658 MB against a projected heavy peak of 1,406 MB, on a 7.9 GB host running W = 5. The run did not fail.
- **Missed audit predictions: A6 (above) and A10 (overlap not bounded: max k_tight 34.9 >= k\* = 3).** L5b had already shown the overlap proxy above k\*, so A10 was a risky prediction, and it missed.
- **Both side predictions missed, but not alike.** The Day clause missed outright: L_X = 0 against 3, and the BRK pre-check had given DAY at every s. The critic clause missed on one of seven sub-parts, Rd-P-90 at 3e-3, by 2.2x. Both were criterion-only and written after reading the bracket figures and L5b's kept-path table.
- **Weak or near-certain tests (for the review).**
  - A1 and A8 can fail only through events the explicit count happens to see, since the upper side of E_X is unreliable by design. They are weak against a too-low count.
  - A9 was a low-risk prediction. PCB takes the sup over tau-states, and localsmoke's worst synthetic state already gave 4.6e-8 per link, against the 2.2e-8 to 7.7e-8 per link that U_B <= 1 needs outside Nelson.
  - V-cond checks validity with wide margins; it does not check tightness.
- **Gate crash (bug, fixed post hoc before main).** JSON serialisation of numpy scalars (e6d3b6f). No computation, cell, seed or prediction changed (diff checked).

## Open
1. **Settling needs the 13 dropped cells** (12 gy20 cells, plus control s = 0.1). Run under the registered rules, they would decide V-pos and the gy20 sensitivity at every s. If V-pos passed and gy20 matched, s = 1e-3 would settle CRITIC. Under s6 that leaves R-a's value unchanged (`contradicted`, scoped, "independent sweeps"), with the comment "settled by R4 L5c". s = 3e-3 would stay unsettled (readings disagree), and s = 1e-2 would settle MIXED. This is conditional only. Whether to run them, and under what amendment label, is for the lead.
   *Post hoc: superseded. The rerun ran all 38 cells (post hoc, not registered); see "Result in brief". R-a's comment does not say "settled by R4 L5c" (D-70). Settling R-a at Q44's own s needs a registered cell set at s_L5 = 2e-3 (rerun-check D-1).*
2. **The overlap rule pools across cells.** Post hoc, per cell at 1e-3: own k_tight is below own k\* in 5 of 8 cells (const1e4 and Gazave hard and standing, Gravel standing). It is not below in Gravel hard (4.33 vs 4), Nelson hard (34.9 vs 10) or Nelson standing (34.5 vs > 10). At 3e-3, 2 of 8 are below (const1e4 standing 1.87 vs 2; Gazave standing 1.79 vs 2). The registered rule is the governing one. The true distribution of aligned pushes is not stored.
3. **Which reading governs at s = 3e-3** (Rd-P-90 MIXED vs Rd-S and Rd-P-fix CRITIC): blocked on MA-33.
4. **Tau-law dependence of PH-2's exclusion** in const1e4 (PCB does not exclude) and Gazave (1.34x under PCB). It is not tested which tau-law is right beyond the model's own.
5. **C field grounds.** s6's C-field argument assumes "R-c governs". Claim C's scope comment carries a lead note that this ground is stale (K-2 / L-R2; ROADMAP B72, EVO-82). No field move is proposed here, so nothing turns on it now.

## Looked wrong (for the review to rule on)
1. **Band labels are printed although V-pos failed.** s7 says that if V-pos fails, no DAY or CRITIC band is credited. The analyse output still prints CRITIC and MIXED labels. The script's `settled` honours s7, and this write-up reports the labels as "as computed, not credited". Confirm that reading.
2. **gy20 is printed "NOT RUN", not the band label INCOMPLETE** as s5 words it. The consequence (no move) is the same.
3. **A6 is scored MISS for a part that was not run.** As worded ("any part missed = miss"), this is correct, but it records a design gap as a failed prediction.
4. **A10 and the overlap rule compare across cells** (max k_tight from Nelson, k\* from const1e4 and Gazave). As registered, but conservative for both sides' labels alike (Open 2).
5. **The V-cond printout labels its bound "PCB mean bound".** The code (lines 1045-1050) uses the signed shift with the simulated D at the start, which is the E_B form, not the sup-over-state PCB. This is a label only. E_B is the form the registration says V-cond tests.
6. **RSS projection.** Nelson_standing_s0.001 peaked at 5.66 GB against a projected heavy peak of 1.41 GB, on a 7.9 GB host. A host-safety point for the operator, not a result.
7. **hostsmoke prints "children peak RSS 0 MB".** This looks like a measurement that did not capture the worker processes.
8. **Disclosure wording.** The brief says the crashed gate "printed timings only". The e6d3b6f docstring says "validations, timings and the cost plan (no result value)". Both say no result value was seen.

## Appendix: post hoc recompute (descriptive; the analyst, 2026-12-11)

The analyst wrote an independent re-implementation of `lim`, `reading_vals` and `band` (constants copied from the script: z 1.645 / 2.326, percentiles 5/95 and 1/99, LO = 1, HI = 3). It reads the 25 cell jsons. It ran as one local process, under 1 s and under 100 MB. It reproduces, to the printed precision:
- every band line (labels, L_X min, U_B max) at all three s, under ci95 and ci99;
- k\* (3, 2, 1) and max k_tight (34.94, 41.66, 39.67; all Nelson hard);
- the four PH-2 ratios (8.736e4, 4.097e12, 1.8e5, 1.083e62);
- the B10 count (16 of 16) and its minimum ratio (4.864e16, at const1e4 standing 3e-3);
- V-pos s = 0.05, L_X 635.6, with the s = 0.1 file absent.

It also finds which cell sets each U_B maximum:
- s = 1e-3: Rd-S const1e4 hard; Rd-P-fix and Rd-P-90 Gazave hard.
- s = 3e-3: Gazave standing in every reading.
- s = 1e-2: Rd-S and Rd-P-fix const1e4 hard; Rd-P-90 Gazave hard.

Other values it computed: Rd-P-90 U_B at 3e-3 per cell (the post hoc values used above), the PH-2 ratios against PCB and under k pushes (Day-side table above), and per-cell overlap (Open 2).

Core of the recompute:
```python
def lim(c, key, side, ci):
    h = c["hh"][key]; z = ZQ[ci]; lo, hi = PQ[ci]
    return min(h["est"] - z*h["se"], h["p%d" % lo]) if side == "lo" else max(h["est"] + z*h["se"], h["p%d" % hi])
def rv(c, rd, ci="ci95", k=1):          # (L_X, U_B) at S* for one cell and reading
    sc = c["meta"]["scale"]
    if rd == "Rd-S":
        return (max(sc*(lim(c, "X|"+ck, "lo", ci) + c["focal_S"][ck]) for ck in CKEY),
                max(sc*(lim(c, "B%d|%s" % (k, ck), "hi", ci) + c["focal_S"][ck]) for ck in CKEY))
    if rd in READ_P:                    # Rd-P-fix: Pz1, Pb9; Rd-P-90: Pz9, Pb9
        return (max(sc*(lim(c, "XP|"+p, "lo", ci) + c["focal_P"][p]) for p in READ_P[rd]),
                max(sc*(lim(c, "BP|"+p, "hi", ci) + c["focal_P"][p]) for p in READ_P[rd]))
    v = max(sc*c["focal_S"][ck] for ck in CKEY); return v, v
def band(lx, ub):
    d = all(x >= 3 for x in lx); cr = all(u <= 1 for u in ub)
    return "CONFLICT" if d and cr else "DAY" if d else "CRITIC" if cr else "MIXED"
# PH-2: ratio = bracket['v62|Z50'] / (scale * (lim(B1|v62|Z50, hi, ci95) + focal_S)), hard, s = 1e-3
# PH-2 vs PCB: bracket / (scale * (pcb['v62|Z50'] + focal_S)); under k pushes: B<k>|v62|Z50 in place of B1
```

## Post hoc rerun (two-date bound) and Review resolution (fix pass, 2026-12-12)

**Everything in this section is post hoc, not blind.** The code fix dc15167 (two-date bound per C-1, V-cond2) was written after the reviewed results and review 3103a15 were seen. Rerun outputs: 08a22bf (`raw/l5c_fix_analysis.txt`, `raw/l5c_fix/*.json`, `raw/l5c_fix.host`; na-workhorse). The registered sections above are unchanged; nothing here edits a verdict field. All moves are proposals; the lead rules.

### Rerun results (post hoc)
- **Cells:** 38 of 38 (no drops; the x3 cost factor of C-2 no longer applied). Validations replay_meta, path, links and V-order true in every cell. **V-pos: PASS** (L_X at s = 0.05: 635.6; at s = 0.1: 1.359e4).
- **V-repro (fix-pass analyst, 2026-12-12, local diff of the 25 reviewed cell jsons in `raw/l5c/` against `raw/l5c_fix/`):** every non-bound quantity is identical: `hh` entries X, XP, TP, F, BP; `focal_S`, `focal_P`, `bracket`, `mech`, `overlap`, `checks`, `pcb` entries Pb9/Pz1/Pz9, and all run-shape meta. Only the bound entries (`hh` B1-B10, `pcb` v62|Z50, v66|Z50, blog|B10) and timings/RSS differ. So the rerun changes the bound only, as intended.
- **Readings per s (s in L5 units; Day's units s_Day = s_L5 / 2, R4-L5 s9a):**

| s_L5 (s_Day) | Rd-S | Rd-P-fix | Rd-P-90 | Rd-F | settled? |
|---|---|---|---|---|---|
| 1e-3 (5e-4) | CRITIC, U_B max 0.0275 | CRITIC, 2.21e-5 | CRITIC, 0.0134 | CRITIC | **settled CRITIC** (independent sweeps) |
| 3e-3 (1.5e-3) | CRITIC, 0.987 (ci99 1.055 / gy20 7.261: MIXED) | CRITIC, 0.207 | MIXED, 2.22 | CRITIC | **unsettled** (readings disagree, as before; and Rd-S now SENSITIVE) |
| 1e-2 (5e-3) | MIXED, 1.94e4 | MIXED, 1.29e4 | MIXED, 6.22e4 | CRITIC | **settled MIXED** |
| controls 0.05, 0.1 (0.025, 0.05) | V-pos only | | | | |

  L_X min is 0 in every reading at 1e-3 and 3e-3; at 1e-2, Rd-F L_X min is 2.71e-57 (C-6). Independent sweeps at every s (k* 1-2; max weighted links per panel SNP 280-333). gy20 ran in all three main s and agrees with the headline label at 1e-3 and 1e-2.
- **Predictions.** Registered scores stand (A6 MISS, A10 MISS, both sides MISS). Post hoc re-scores of the rerun (as printed by the script, not registered): A2 hit (Rd-S 0.987 at 3e-3, margin 1.3%), A6 hit (s = 0.1 now run), A7 hit (min 1,865), A9 hit, A10 MISS (k\* 2); A1, A3 to A5 and A8 hit unchanged. The Day miss is not tallied under MA-32 where DAY was unreachable (C-3 below). *(Corrected in phase 3, rerun-check C-6; was "A1-A9 hit", which mixed the post hoc A6 hit into the registered scores.)*
- **Script proposals (mirror table s6):** R-a `contradicted` (scoped; value unchanged; assumes independent sweeps); R-b no move (unsettled at s_L5 = 3e-3); C, C1, C1a no move. Lead rulings (D-70): R-a's comment must not say "settled by R4 L5c" (the settled s is s_L5 1e-3 = s_Day 5e-4, not Q44's s_L5 2e-3); R-b stays `contradicted` (scoped) only because 3e-3 is unsettled: any settlement there, CRITIC or MIXED, would give `contested` under s6 (rerun-check D-2).
- **MIXED at 1e-2: neither band can be certified; no simulated event; the bound exceeds the explicit count about 3.1e4-fold where events exist (s = 0.05; 8.6e3 to 3.7e4 per candidate).** Explicit counts at 1e-2 are 0 to 4.4e-28, but a cell simulates only 3.6e5 to 6.5e5 links, so the count cannot tell 0 from about one event. MIXED here is "not distinguishable from about one event", in both directions. *(Corrected in phase 3, rerun-check C-4; was "bound looseness, not evidence of events" with the one-date figure 1.4e4.)*
- **V-cond2 at full registered size (R1 = 200,000, R2 = 100,000), post hoc, run by the rerun-check reviewer on builder** (dc15167 code unchanged, md5 dad43298…; 8.3 s, 618 MB; nothing committed from the host). The rerun had no gate, so `v_cond()` never ran V-cond2 at full size; this is its record (rerun-check C-5):

  | Setting | Kept | Pooled | Two-date bound | One-date bound (diff, 3 SE) | Verdict |
  |---|---|---|---|---|---|
  | 0 | 540 | 0.1635 | 1.106 (diff -0.943) | 0.1061 (diff +0.0573, 3 SE 0.0399) | one-date **exceeded**: teeth ok |
  | 1 | 32,770 | 7.54e-4 | 0.2039 | not stated | two-date held |
  | 2 | 556 | 0.01012 | 0.695 | not stated | two-date held |

  **PASS.** The teeth margin is modest (0.057 vs 3 SE 0.040, about 1.4x). The bound's validity rests on the derivation (rerun-check s1), not on V-cond2. The other gate validations carry over: their code is unchanged and V-repro confirms identical non-bound values.
- **The 13-cell extension (plan 5650e2c) was aborted with 1 of 13 cells done; its output is unused, so s9's V-repro of those cells is moot** (rerun-check C-8).

### PH-2 under the corrected bound (post hoc)
Bracket Z50 v62, hard, s_L5 = 1e-3 (s_Day = 5e-4): const1e4 1.428 vs U_B 4.2e-4 (ratio 3,372); Gravel 3.148 vs 9.2e-11 (3.4e10); Gazave 1.663 vs 8.9e-4 (1,865); Nelson 24.71 vs 4.2e-47 (5.9e47). **All four EXCLUDED** by the two-date U_B, under the model's LD law (independent sweeps; the registered U_B rule governs, not PCB, D-70); B10 blog brackets at s <= 3e-3: 16 of 16 above U_B (min ratio 8.9e11). Explicit E_X and E_X^TP are 0 in all four. **Law-free (PCB, two-date):** Gravel (PCB 8.5e-4, ratio 3.7e3) and Nelson (1.5e-38) are excluded under any tau-law; const1e4 (PCB 14.1) and Gazave (39.7) are not. Proposed wording (D-3): "PH-2 exceeds the model's count bound under the model's LD law (independent sweeps); a law-free bound excludes Gravel and Nelson only." Day's own statements are unaffected; PH-2 is the audit's construct, so it goes under "Both / the audit's own errors".

### Review resolution (every finding by id)
- **C-1 BLOCKER: accepted, fixed.** dc15167 adds the 7,500 BP term per link and allele, N(f7) G_V7(f7 + A7) + N(f6) G_V6(f6 + A6), and the same to PCB; V-cond2 tests it. Effect seen: at 1e-3 Rd-S U_B max rose to 0.0275 (registered run: 0.00136 cross-cell), still CRITIC; at 3e-3 the readings disagree (as they already did in the registered run) and Rd-S is now SENSITIVE (0.9873; ci99 1.055, gy20 7.261) (corrected in phase 3, rerun-check C-3; was "at 3e-3 the readings now disagree"). Rd-P was valid before and is unchanged in kind.
- **C-2 MAJOR: accepted.** The 13 cells were dropped by the code's x3 factor in `gens` (l.1486), which the registration (s8) does not contain, not by the registered order. Recorded here; the rerun ran all 38 cells. The reviewed run's "INCOMPLETE" was procedural.
- **C-3 MAJOR: accepted (MA-32).** Under the two-date PCB, DAY (L_X >= 3) was unreachable in Gravel hard (PCB 0.0326) and Nelson hard (4.9e-18) at 1e-3 and in Nelson hard (6.7e-7) at 3e-3. The Day-side prediction (all four hard cells at 1e-3) could not hold there; its miss is not tallied as a Day miss. "Both bands reachable in principle" is withdrawn.
- **C-4 MINOR: accepted.** Before main, the crashed gate had printed the cost plan, so the drop of s = 0.1 (and thus V-pos failing, A6 missing by construction) was known; a labelled pre-main amendment was available and not taken. The commit subject "printed timings only" understates this; the `_json_np` timestamp (17:15) postdates its commit (17:11:20). Recorded under "Both / the audit's own errors".
- **C-5 MINOR: accepted.** E_X^TP = 0 is a point estimate; "its jumps, not its tau-law, made PH-2" is a hypothesis A8 is consistent with, not a finding. The critic bullet "The mechanism the bracket needs does not occur" should read "no simulated event; the bracket's tau-law is not excluded by a law-free bound for const1e4 or Gazave". E_B on TP-law states was not added to this rerun (open; one line in the report).
- **C-6 MINOR: accepted.** Rd-F L_X min at 1e-2 is 2.71e-57 (fixed above). The ">= 6,900x per cell" was a cross-cell ratio; the per-cell minimum at 1e-3 was 1.73e4 (Gazave standing) in the reviewed run; superseded by the PH-2 ratios above.
- **C-7, C-8, C-9 NOTE: noted.** Memory and V-cond notes stand (V-cond2 now covers the two-date term); mirror table and readings: R-b is reported with every reading's label, lead rules under RD.
- **D-1 MAJOR: accepted.** The bound error cut toward the critics (bound too small); the corrected bound raised U_B and made Rd-S SENSITIVE at 3e-3, which was already unsettled because the readings disagreed (corrected in phase 3, rerun-check C-3; was "unsettled 3e-3"). Credited to Day's side.
- **D-2 MAJOR: accepted** (with C-3): the Day-side miss is not tallied where DAY was unreachable.
- **D-3 MINOR: accepted;** wording above.
- **D-4 MINOR: accepted.** gy20 was dropped first by the unregistered factor (C-2). Post hoc it ran and agrees with the headline labels; L5c's gy20 is now tested in the model.
- **D-5 NOTE: noted.** DAY rests on an MC lower limit, CRITIC on an analytic bound; the asymmetry is stated.
- **K-1 MAJOR: accepted.** "Nothing settled" in the reviewed run was procedural (C-2). Post hoc, 1e-3 (s_Day 5e-4) is settled CRITIC for independent sweeps, with U_B max 0.0275 / 2.2e-5 / 0.0134 across Rd-S / Rd-P-fix / Rd-P-90.
- **K-2 MINOR: accepted in part;** no simulated event at 1e-2 (wording above). "Bound looseness" was downgraded in phase 3 to "not distinguishable from about one event" (rerun-check C-4).
- **K-3 MINOR: accepted;** law-free exclusions of Gravel and Nelson added (PH-2 section).
- **K-4 MINOR: in part.** Requested route (E_B on TP-law states) not computed in this rerun; open.
- **K-5 NOTE: noted.**

### Review resolution, phase 3 (rerun check `REVIEW-R4-L5c-rerun-check.md`, e0acd78; fix pass 2026-12-12)

Lead rulings applied (D-70, adopting the check's recommendations): R-a stays `contradicted` (scoped) and its comment does not say "settled by R4 L5c"; R-b stays `contradicted` (scoped), no move, with D-2 recorded beside it; PH-2 goes under "Both / the audit's own errors", the registered U_B rule governs (not PCB), D-3 wording, PH-2's s corrected. No new computation in this phase; all numbers below are the rerun's printed values or the rerun-check reviewer's (post hoc).

- **C-1 MAJOR: accepted, fixed.** s mapping stated wherever s appears with Day's name: s_L5 1e-3 = s_Day 5e-4; Q44's s_Day 0.001 = s_L5 2e-3, not in the grid. "Day's own s_Day = 5e-4" struck (post hoc "Who this helps"); "Day's s = 1e-3" corrected in the registered critic bullet (marked); s9a notes added to the claim-row line and to the PH-2 quote (the quote is kept verbatim). Q44's s placed between settled CRITIC (1e-3) and unsettled 3e-3 with the monotonicity stated as descriptive ("Result in brief" 2).
- **C-2 MAJOR: accepted, fixed.** Post hoc banner under the title. "Result in brief" rewritten to the rerun's results with a post hoc label and an old -> new table of every superseded figure; the registered brief kept unedited as "Registered run (historical)". Historical notes added to the REGISTERED results, "Why nothing is settled", the Stop proposals, "Consequences" (new proposals given), "Who this helps" and Open 1. The first review's C-5 critic-bullet change is applied (heading replaced, old heading quoted).
- **C-3 MINOR: accepted, fixed.** The 3e-3 disagreement predates the fix (Rd-P-90 MIXED 2.218 in both runs); the fix made Rd-S SENSITIVE (0.1617 -> 0.9873; ci99 1.055, gy20 7.261). Corrected in the rerun table, the phase-2 C-1 and D-1 resolutions (marked) and "Result in brief" 3.
- **C-4 MINOR: accepted, fixed.** "Bound looseness" downgraded to "not distinguishable from about one event"; 1.4e4 -> 3.1e4 (8.6e3 to 3.7e4 per candidate). Phase-2 K-2 resolution changed to "in part".
- **C-5 MINOR: accepted.** The reviewer's full-size V-cond2 (builder, PASS, teeth margin 0.057 vs 3 SE 0.040) recorded in the rerun section, with carry-over of the other gate validations.
- **C-6 MINOR: accepted, fixed.** Registered scores (A6 MISS, A10 MISS, both sides MISS) separated from post hoc re-scores (A2, A6, A7, A9 hit; A10 MISS).
- **C-7 NOTE: noted.** The 1e-3 margins (36x / 4.5e4x / 75x; gy20 7.1x / 800x / 4.9x) are quoted in "Result in brief" 1; the 3e-3 Rd-S CRITIC is SENSITIVE and not relied on.
- **C-8 NOTE: accepted;** one line in the rerun section (extension aborted, unused; its V-repro moot).
- **C-9 NOTE: noted;** the MA-32 handling stands.
- **C-10 NOTE: noted.** E_B on TP-law states (first review C-5 / K-4) remains open; it does not bear on the registered PH-2 placement (U_B). First-review C-7 to C-9 and K-5 unchanged.
- **D-1 MAJOR (= C-1): accepted.** R-a's proposed comment no longer says "settled by R4 L5c" (lead ruling); settling R-a at Q44's s needs a registered cell set at s_L5 = 2e-3. Recorded in "Result in brief" 2 and 7 and in the Stop section.
- **D-2 MAJOR: accepted.** Recorded beside R-b in "Result in brief" 7, the Stop section and the rerun proposals: any settlement at 3e-3, CRITIC or MIXED, would give `contested` under s6; `contradicted` survives only because 3e-3 is unsettled. The downgrade of the MIXED relabel (C-4) removes the discount D-2 objected to.
- **D-3 MINOR: accepted.** "Independent sweeps" now stands in the same sentence as every "settled CRITIC" in this file's post hoc text (brief, rerun table, proposals, post hoc "Who this helps"). k\* fell 3 -> 2; k_tight 34.9 (Nelson hard).
- **D-4 MINOR: accepted.** "Under the model's LD law (independent sweeps)" attached wherever "all four EXCLUDED" is stated post hoc; the law-free bound's exclusions (Gravel, Nelson only) stated alongside.
- **D-5 NOTE: noted;** carried into "Who this helps (post hoc)".
- **K-1 MAJOR (= C-2): accepted;** the banner and rewritten "Result in brief" lead with the settled CRITIC at s_L5 1e-3 (independent sweeps).
- **K-2 MINOR: accepted;** the descriptive bracket around Q44 stated next to D-1 ("Result in brief" 2).
- **K-3 MINOR: recorded, not ruled.** The critics' point (s6 maps MIXED, an undecided instrument, to `contested`) and the Day side's mirror point (the one-sided use of E_X) are both recorded; the D-70 rulings keep R-b at `contradicted` on the registered ground (3e-3 unsettled) and do not rule on the MIXED -> `contested` mapping itself. Reported to the lead.
- **K-4 NOTE: noted;** carried into "Who this helps (post hoc)".

### Who this helps (post hoc)
- **Critics:** at s_L5 = 1e-3 (s_Day 5e-4, half of Q44's value), all readings bound the count below 1 (settled CRITIC, independent sweeps); Q44's own s (s_L5 2e-3) lies between this settled CRITIC and the unsettled 3e-3, with U_B monotone in s (descriptive, rerun-check K-2); PH-2 is excluded in all four demographies under the model's LD law and in Gravel and Nelson by a law-free bound.
- **Day:** the audit's original bound was invalid in the critics' favour (C-1, D-1); the corrected bound leaves s_Day = 1.5e-3 unsettled (Rd-P-90 MIXED, and Rd-S now SENSITIVE: MIXED under ci99 and gy20) and 5e-3 MIXED; the Day-side miss was partly unreachable (C-3), and gy20 was dropped by an audit coding error (C-2, D-4). Q44's own s (s_L5 2e-3) is not settled (rerun-check D-1). Under s6 any settlement at 3e-3 would move R-b to `contested` (D-2). Every CRITIC label holds for independent sweeps only, and two superposed same-sign pushes already take U_B above 1 at 1e-3 (k\* 2; D-3). The law-free bound does not exclude PH-2's const1e4 and Gazave figures (D-4).
- **Both / the audit's own errors:** C-1 (one-date bound), C-2 (unregistered x3 factor), C-4 (blind amendment not taken; record understated), C-6, and PH-2 (the audit's own steelman construct) excluded under the model's LD law (independent sweeps; Gravel and Nelson also by a law-free bound), at s_L5 1e-3 = s_Day 5e-4, not "Day's own Q44 value". Phase 3 (rerun check): the phase-2 write-in mislabelled s_L5 1e-3 as "Day's own" s (C-1); it left the superseded one-date results as the headline (C-2); it misattributed the 3e-3 disagreement to the fix (C-3); it overstated MIXED as "bound looseness" with a stale 1.4e4 (C-4); it folded the post hoc A6 hit into the registered scores (C-6). The registration itself labelled s_L5 1e-3 as Q44's value, a convention withdrawn in R4-L5 s9a after the registration.
