# R4 F8c / M-105: is the fixation time with overlapping generations the discrete time divided by d (Day), or the Ne-scaled diffusion time at the per-generation s (Hancock)?

Status: write-up, not yet reviewed. Gap: owner (D-49 W7; roadmap F8; `docs/research/math/compute-manifest.md` part 2, row M-105). No claim file, ledger, `objects.yaml` or other shared file is edited here; integration is later.

## Files
- Script and registration: `research/checks/f8c_m105_overlap_sweep.py`, commit `bd1ff93` (2026-12-10 22:15:29 -0700), md5 `27ca397e…adf01b9`. The docstring holds model, grid, statistics, exhaustive bands, the audit's numeric predictions A1-A5, each side's prediction, verdict moves and the materiality ceiling. No later commit touches the script, `wf.py` (md5 `fd3967f5…`) or `wf_hc.py` (md5 `1b05d9c2…`); the md5s in `raw/f8c_m105.host` match the committed files.
- Host smoke and launch record: `research/checks/results/raw/f8c_hostsmoke.out`, commit `2dd4b51` (22:34:25 -0700).
- Raw main run: `research/checks/results/raw/f8c_m105.out` (md5 `83759d54…`), `f8c_m105.json` (md5 `9dcf1cd2…`), `f8c_m105.host`; commit `c3338be` (23:14:45 -0700). Main launched 2026-12-11 05:34:18 UTC (22:34 -0700), 19 minutes after registration.
- Post hoc numbers below (z distances, Day's 14,648 against the diffusion, readings applied to Day's and Duffy's numbers) were computed by this write-up from the committed JSON with a throwaway script that imports `wf.py`; it recomputes every printed rho_obs to four decimals (all six match). Labelled post hoc and descriptive; nothing registered depends on them.

## Target and quotes
Object M-105 (used by A4c; `docs/research/math/ARGUMENTS.md` row M-105). Quotes as carried in the registration and the source maps:
- Day, evo005 (voxday.net "Erika and the Evo-Avengers 005", 2026-10-21; source-map locator printed as `evo005@LNone`): "Incorporating d means the 14,648-generation fixation time at the empirical s for N_e = 10,000 becomes roughly 18,310 generations." RH: dialectic. Arithmetic: 18,310 / 14,648 = 1.2500, i.e. Day's d = 0.80; and 14,648 = (2/s) ln(2 Ne s) at s = 1.5e-4, Ne = 1e4 (post hoc check: 14,648.16).
- Day, evo006@L44: "The only innovation on my part is to provide the necessary time-weighted correction for overlapping generations". RH: dialectic.
- Duffy, reading Day's slide (GG-47, Gutsick Gibbon stream, t=01:14:43; previous caption line "If Kamura's formula gives a fixation time of 20 generations assuming complete replacement each generation, the actual"): "fixation time in a population where selection operates at 80% efficiency will take approximately 25 generations". Claim A4c carries the same sentence as DU-01 (t=00:25:11). Secondhand relay (rule U: not scored internal).
- Hancock, GG-18 (A4e q2, 2026-10-03, t=00:48:29): "And you just scale that effective population size by the slowdown of drift due to overlapping generations."

Settled context (registration): R4-H-C2 showed, deterministic phase only, that d x s is exact for a hazard-scale s and the factor is 1 for a per-generation s. Day's case is 2 Ne s = 3, where drift dominates. This check adds the stochastic phase from one new copy.

## What was registered
Model: haploid clonal age-class model (ages 0-44) on the Siler e0 = 32 table, fertility flat 15-44, R0 = 1; T = 29.7087 y, Day's d on this table 0.7890 (1/d = 1.2674), Vk = 2.0715; exactly B newborns a year. Arms: V0 neutral; V1 hazard scale (mutant hazard mu(x)(1 - s)); V3 per-generation scale (mutant fecundity b(x)(1 + s)). Grid: calibration cells for Ne_hat at B = 20, 100, 1000; N0 neutral new-copy cell at B = 20; V1 and V3 at (B 100, 2Ns 3), (B 100, 2Ns 30), (B 1000, 2Ns 300).

Statistic: rho_obs = mean conditional fixation time / t_ref(s_nom), t_ref the Kimura-Ohta conditional time at the measured Ne_hat. rho_D = 1/d = 1.2674 (Day). rho_C = t_ref(s_gen) / t_ref(s_nom), s_gen = ln(R0_B / R0_A) (Hancock / standard: Ne scaling plus per-generation s). tau = max(0.05, 3 SE_rel). Bands: non-discriminating if |rho_D - rho_C| < 2 tau x mean (ND-consistent / ND-neither); otherwise C, D or N (below / between / above). Engine bands E1 (label check, not gating) and E2 (gating).

Predictions:
- **Day side:** band D in the three V3 cells (per-generation s) and in V1 2Ns 3 (his own case). Registered as reachable: V3 lands in D if overlap slows per-generation selection beyond what Ne absorbs; V1 2Ns 3 lands in D if the division holds in the drift-dominated regime.
- **Critic side (Hancock):** band C in every discriminating cell.
- **Audit:** A1 E1 holds; A2 E2 holds; A3 V3 all C with rho_obs in [0.95, 1.07]; A4 V1 2Ns 3 C with rho_obs in [1.03, 1.17]; A5 V1 2Ns 30 and 300 ND-consistent.

Materiality ceiling (registered): at Day's d = 0.80 the division changes the time by exactly 25%; R1 needs more than 25%, so no band can flip an A4c field by itself. The result sets M-105's tier to T4 and fills A4c's readings table (rule RD).

## Results (REGISTERED, lines as printed)
```
life table e0=32.0: T=29.7087 y, Day d=0.7890 (1/d=1.2674), Vk=2.0715
E1 B=20: Ne_hat=140.9 +- 2.4 (N_eq_pred 143.4; ratio 0.982) censored=0 -> pass
E1 B=100: Ne_hat=718.9 +- 12.1 (N_eq_pred 717.1; ratio 1.003) censored=0 -> pass
E1 B=1000: Ne_hat=6887.0 +- 243.5 (N_eq_pred 7170.8; ratio 0.960) censored=0 -> pass
E2 N0: P_fix x B T = 0.9990 (z=-0.03); t_fix/(4 Ne_hat) = 1.0224 (n_fix 807, censored 0) -> pass
engine bands: pass
V1_B100_2Ns30: s=0.020918 s_gen=0.016282 2Ne_hat s=30.08 n_fix=1242/80000 cens=0 rho_obs=1.2153 (SE_rel 0.0072, tau 0.050) rho_C=1.2145 rho_D=1.2674 -> ND-consistent
V1_B1000_2Ns300: s=0.020918 s_gen=0.016282 2Ne_hat s=288.13 n_fix=1011/65000 cens=0 rho_obs=1.2413 (SE_rel 0.0066, tau 0.050) rho_C=1.2384 rho_D=1.2674 -> ND-consistent
V3_B100_2Ns30: s=0.020918 s_gen=0.020702 2Ne_hat s=30.08 n_fix=1175/60000 cens=0 rho_obs=1.0097 (SE_rel 0.0071, tau 0.050) rho_C=1.0081 rho_D=1.2674 -> C
V3_B1000_2Ns300: s=0.020918 s_gen=0.020702 2Ne_hat s=288.13 n_fix=1053/55000 cens=0 rho_obs=1.0107 (SE_rel 0.0064, tau 0.050) rho_C=1.0089 rho_D=1.2674 -> C
V1_B100_2Ns3: s=0.0020918 s_gen=0.0016281 2Ne_hat s=3.01 n_fix=1530/980000 cens=0 rho_obs=1.0926 (SE_rel 0.0154, tau 0.050) rho_C=1.1038 rho_D=1.2674 -> C
V3_B100_2Ns3: s=0.0020918 s_gen=0.0020896 2Ne_hat s=3.01 n_fix=1531/780000 cens=0 rho_obs=0.9791 (SE_rel 0.0143, tau 0.050) rho_C=1.0005 rho_D=1.2674 -> C
A3 (V3 all C, rho in [0.95,1.07]): hit
A4 (V1 2Ns3 C, rho in [1.03,1.17]): hit
A5 (V1 2Ns30/300 ND-consistent): hit
Day-side prediction (D in V3 cells and V1 2Ns3): bands ['C', 'C', 'C', 'C']
```
No replicate was censored in any main cell. All four discriminating cells are discriminating with tau at its floor 0.05 (every SE_rel is under 0.017).

## Scorecard (every registered prediction)
| Prediction | Cell(s) | Registered | Observed (printed) | Score |
|---|---|---|---|---|
| Day: D | V3_B100_2Ns3 | D (rho near 1.267) | rho_obs 0.9791, band C | **miss** |
| Day: D | V3_B100_2Ns30 | D | rho_obs 1.0097, band C | **miss** |
| Day: D | V3_B1000_2Ns300 | D | rho_obs 1.0107, band C | **miss** |
| Day: D | V1_B100_2Ns3 (Day's own 2Ns) | D | rho_obs 1.0926, band C | **miss** |
| Critic (Hancock): C in every discriminating cell | the four cells above | C | C, C, C, C | **hit** (4/4) |
| Critic: non-discriminating cells | V1 2Ns 30, 300 | no prediction (not discriminating) | ND-consistent; rho_obs within 0.4 SE of rho_C | n/a |
| A1 E1 within 15% | B 20, 100, 1000 | [0.85, 1.15] | 0.982, 1.003, 0.960 | hit |
| A2 E2 | N0 | z within 3; ratio in [0.90, 1.10] | z = -0.03; 1.0224 | hit |
| A3 | V3 x3 | C and rho in [0.95, 1.07] | C, C, C; 0.9791, 1.0097, 1.0107 | hit |
| A4 | V1 2Ns 3 | C and rho in [1.03, 1.17] | C; 1.0926 | hit |
| A5 | V1 2Ns 30, 300 | ND-consistent | ND-consistent, ND-consistent | hit |

The Day-side prediction missed in all four cells where it could be tested; the critic-side prediction hit in all four. The audit's five numeric predictions all hit. The Day-side misses are not marginal (post hoc, descriptive: observed rho_obs lies 20.6, 35.9, 39.6 and 10.4 SE below rho_D in the four cells, and within 0.2-1.5 SE of rho_C).

## What it means (post hoc, descriptive; not registered)
- **Per-generation reading of s** (V3): in an age-structured population the fixation time from one copy is the discrete-generation diffusion time at the measured Ne, to within 2.1% (rho_obs 0.979-1.011). Dividing by d overstates it by rho_D / rho_obs = 1.255-1.294 (25-29%). Overlap is fully absorbed by measuring Ne in generations of length T, as Hancock's GG-18 says.
- **Hazard reading of s** (V1): the slowdown is real but is not 1/d at Day's own 2Ns = 3: rho_obs 1.0926 (about 9% slower), against 1.2674 for Day's division, an overstatement of 16.0% (rho_D / rho_obs = 1.160; registration's estimate "about 15%"). At strong selection (2Ns 30, 300) the hazard-scale slowdown is 1.215 and 1.241, within 2-4% of 1/d and of rho_C alike (non-discriminating). The standard account (s_gen = 0.778 s per generation plus Ne scaling) reproduces all three V1 cells to within 0.7 SE.
- Applied to Day's own number (post hoc arithmetic, assuming the cell's rho transfers from Ne 719 to Ne 1e4 at fixed 2Ns, as diffusion scaling says): per-generation reading 14,648 x 1.0005 (rho_C) = 14,655 generations; hazard reading 14,648 x 1.0926 = 16,004; Day: 18,310. Day's figure exceeds them by 24.9% and 14.4%. Neither exceeds the R1 threshold of 25%.
- Applied to Duffy's slide (GG-47 / A4c; post hoc, and an extrapolation: 20 generations to fixation implies 2Ns far above 300): per-generation reading 20 x about 1.01 = about 20 generations; hazard reading at strong selection 20 x 1.215-1.241 = 24.3-24.8 generations, i.e. "approximately 25" holds under the hazard reading at strong selection.

## Verdict moves (as licensed by the registration; proposals only)
1. M-105: tier T4 (registered: "the result sets M-105's tier to T4").
2. A4c: no verdict field moves (registered materiality ceiling: 25.0% is not more than 25%). Fill A4c's readings table (rule RD) with two readings:
   | Reading | Cell(s) | Band | /d needed? | Note |
   |---|---|---|---|---|
   | per-generation s | V3 x3 | C | no; /d overstates by 25% | slip ledger, 25.0% at the R1 threshold (registered move "V3 in C") |
   | hazard-scale s | V1 2Ns 3 (Day's evo005 case) | C | partly; /d overstates by about 15% (16.0% observed) | slip ledger (registered move "V1 2Ns 3 in C") |
   | hazard-scale s, strong selection | V1 2Ns 30, 300 | ND-consistent | factor 1.22-1.24 vs 1.27 | no registered move; descriptive support for Duffy's "about 25" under this reading |
   The registration licenses the slip-ledger entries for both readings. Which reading is "most defensible" for the field (rule RD) is for the reviewer and integrator; the write-up notes that for Duffy's 20-to-25 example the hazard reading at strong selection makes the statement approximately true, while for Day's evo005 sentence (2Ns = 3) neither reading reproduces 18,310.
3. Registered moves not triggered: "V3 in D" (point for Day in A4c and M-107) did not occur; no N, ND-neither or engine failure, so M-013 is not reopened.
4. M-107 (Hancock's Ne-scaling statement): the registered failure condition ("Hancock's Ne-scaling statement then fails at this table") did not occur. Any credit to A4e / M-107 beyond that is not a registered move and is left to the reviewer.

## Run disclosures
- **Host and workers:** registered for na-workhorse at 6 workers; run on **builder** at **3 workers**, beside the L5-C1a run, per owner decision D-49. This is a resources change only: each cell draws its own child seed from `SeedSequence(20261210).spawn(10)` in grid order, so the results do not depend on worker count or completion order. Script, `wf.py` and `wf_hc.py` md5s on the host match the committed files.
- **Cost:** wall 2,304 s (38:24), total cell CPU 6,827.5 s (1.90 CPU-h) against an estimate of about 2.3 CPU-h and about 40 min at 6 workers. Per-cell RSS 53-96 MB; `/usr/bin/time` maximum RSS 98.6 MB; registered estimate about 150 MB per worker. Largest cells: V1_B100_2Ns3 1,880 s, cal_B1000 1,671 s, V3_B100_2Ns3 1,470 s. Exit status 0.
- **Host smoke** (`--hostsmoke`, 3 workers, registered B and s, tiny targets, years capped at 3,000): 572.9 s wall, 1,360.7 s CPU, RSS 52-54 MB, 150-245 s CPU per new-start cell. By design no cell reached a fixation: the three calibration cells had all 4 replicates censored; each new-start cell ran its 200,000-replicate cap with 0 fixations and 1,978-4,453 censored, the rest lost before the cap. Its "FAIL" and "miss" lines are artefacts of the cap and are not results.
- Stopping: every main cell reached its fixation target before its cap (N0 807 of 800 at 480,000 reps; selection cells 1,011-1,531 fixations). Overshoot is from whole batches.

## Who this helps
**Day side**
- Under the hazard reading, overlap does slow fixation, in the direction Day says, in every V1 cell (rho_obs 1.09-1.24 > 1).
- At strong selection under the hazard reading, Day's factor is close: 1.215 and 1.241 against 1/d = 1.267 (ND-consistent). Duffy's slide example (20 to about 25 generations) is approximately right under that reading.
- Day's base number 14,648 is the deterministic (2/s) ln(2Ns); the overstatement found here is at most 25.0% of his stated number and does not reach R1 materiality, so no A4c verdict moves against him.
- Post hoc and outside M-105 (see Open): at his own 2Ns = 3 the Kimura-Ohta conditional time from one copy at Ne = 1e4 is 28,898 generations, about twice his 14,648; if anything, his base formula understates the time in that regime.

**Critic side**
- Hancock's account (GG-18: scale Ne for overlap; use the per-generation s) predicted every discriminating cell (4/4 in band C, within 0.2-1.5 SE of rho_C) and both non-discriminating cells (within 0.4 SE).
- Day's division by d is not needed for a per-generation s (V3, rho_obs 0.98-1.01) and overstates his own drift-dominated case under the hazard reading by about 16%. The Day-side prediction missed in all four testable cells, by 10-40 SE.
- R4-H-C2's deterministic result (factor 1 for per-generation s; d x s for hazard s) carries over to the stochastic phase once Ne is measured in generations: the overlap correction is double counting when Ne is already an effective, generation-scaled size.

**Both / the audit's own errors**
- All five audit predictions hit; no engine band failed; no censoring in the main run.
- Registration slip: the docstring's locators differ from the quote files (GG-47 cited as `gg1@01:14:35`; quotes file has t=01:14:43; claim A4c cites DU-01 at t=00:25:11 for the same sentence), and its paraphrase of the slide reads "Kimura's" where the caption reads "Kamura's". No number depends on it.
- The evo005 source-map row carries locator `evo005@LNone` (no line number); the quote is verbatim in the map but unlocated.
- The registration names na-workhorse at 6 workers; the run used builder at 3 (D-49). Resources only.
- The host record summarises the host smoke as "every cell censored/0 fixations"; only the calibration cells were fully censored (see disclosures). No result depends on it.
- 2Ns labels: at B = 1000 the measured Ne_hat is 4.0% below N_eq_pred, so the "2Ns 300" cell is 2Ne_hat s = 288; the registration anticipated this (E1 relabels, does not gate).

## Open
1. Transfer from simulated sizes (Ne_hat 719 and 6,887) to Day's Ne = 1e4 rests on diffusion scaling at fixed 2Ns; not tested here.
2. Haploid clonal model; Day's case is diploid humans with recombination. The genic (additive) diffusion is the comparison in both; dominance is not modelled.
3. Which reading of s (per generation or hazard) Day intends is not retrieved (M-013); the result is reported for both.
4. Post hoc: Day's 14,648 is the deterministic sweep time; at 2Ns = 3 the conditional diffusion time is about 28,898 generations (p = 1/2N, Ne 1e4). Whether that matters for M-103 / M-601 is outside this check.
5. Rule RD choice of the most defensible reading for A4c's field (hazard at strong selection for Duffy's example vs Day's evo005 case at 2Ns 3) is left to the review.
6. M-107 / A4e credit beyond the registered failure condition is not licensed here.

## Things that looked wrong (for the review)
- Materiality uses Day's stated 0.80 (18,310 / 14,648 = 1.2500 exactly). On the audit's own life table d = 0.789 and 1/d = 1.267 (26.7%), which would exceed 25%; the registration measures against the author's stated numbers (R1), which this write-up follows. A reviewer may want this stated in the claim file.
- The V3_B100_2Ns3 cell sits 1.5 SE below rho_C (0.9791 vs 1.0005) and the N0 time ratio is 1.0224; both are inside their bands, but a small downward bias of the conditional time at 2Ns 3 relative to the diffusion cannot be excluded at this sample size.
- The registration's critic prediction covers only discriminating cells, so the two V1 strong-selection cells, where Day's factor is closest, score for neither side.
