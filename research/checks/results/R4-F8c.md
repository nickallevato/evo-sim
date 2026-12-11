# R4 F8c / M-105: is the fixation time with overlapping generations the discrete time divided by d (Day), or the Ne-scaled diffusion time at the per-generation s (Hancock)?

Status: write-up, reviewed (`REVIEW-R4-F8c-combined.md`: 0 BLOCKER, 2 MAJOR, 8 MINOR, changes requested); fix pass 2026-12-11 applied (see "Review resolution" at the end; lead's ruling in `research/checks/briefs/F8c-fix-pass.md`). Gap: owner (D-49 W7; roadmap F8; `docs/research/math/compute-manifest.md` part 2, row M-105). No claim file, ledger, `objects.yaml` or other shared file is edited here; integration is later.

## Files
- Script and registration: `research/checks/f8c_m105_overlap_sweep.py`, commit `bd1ff93` (2026-12-10 22:15:29 -0700), md5 `27ca397e…adf01b9`. The docstring holds model, grid, statistics, exhaustive bands, the audit's numeric predictions A1-A5, each side's prediction, verdict moves and the materiality ceiling. No later commit touches the script, `wf.py` (md5 `fd3967f5…`) or `wf_hc.py` (md5 `1b05d9c2…`); the md5s in `raw/f8c_m105.host` match the committed files.
- Host smoke and launch record: `research/checks/results/raw/f8c_hostsmoke.out`, commit `2dd4b51` (22:34:25 -0700).
- Raw main run: `research/checks/results/raw/f8c_m105.out` (md5 `83759d54…`), `f8c_m105.json` (md5 `9dcf1cd2…`), `f8c_m105.host`; commit `c3338be` (23:14:45 -0700). Main launched 2026-12-11 05:34:18 UTC (22:34 -0700), 19 minutes after registration.
- Post hoc numbers below (z distances, Day's 14,648 against the diffusion, readings applied to Day's and Duffy's numbers) were computed by this write-up from the committed JSON with a throwaway script that imports `wf.py`; it recomputes every printed rho_obs to four decimals (all six match). Labelled post hoc and descriptive; nothing registered depends on them.
- Fix pass (post hoc): `research/checks/f8c_posthoc_fixpass.py`, commit `e087daa` (committed before its run), md5 `4f85a5eb…`; output `research/checks/results/raw/f8c_posthoc_fixpass.out`, commit `b7eb3b0`, md5 `38cfd352…`. Reads only the committed JSON and calls `wf.diffusion_cond_fix_time`; workstation, one process, seconds.
- evo005 re-fetch (fix pass, read-only): https://voxday.net/2026/10/21/erika-and-the-evo-avengers-005/ fetched 2026-12-11T06:24:53Z, HTTP 200, 84,983 bytes, into `sources/raw/refresh-2026-12-11/evo005/page.html` (gitignored, untrusted, grepped only), sha256 `c7acb774dec29d4ae233888384ac052ae9c97cfa8608fba100cb5bff76d68fca`. The held copy of 2026-11-01 is on no host.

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

Post hoc (fix pass, C1/C5): the registered "exactly 25%" is measured on the corrected number (1/d - 1). R1 measures the move on the author's stated number (test case B5c, "+46% and +72% over his 40M"): on Day's stated d = 0.80, dropping "/ d" moves 18,310 to 14,648, i.e. by **20.0%** (21.1% at the audit's d = 0.789). The registered conclusion (no A4c field moves) stands and is more robust on this base.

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

The Day-side prediction missed in all four cells where it could be tested; the critic-side prediction hit in all four. The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32). Both side rows here rest on a quote (Duffy reading Day's slide, GG-47; Hancock, A4e q2), so none is labelled as the audit's construction. The audit's five numeric predictions all hit. The Day-side misses are not marginal (post hoc, descriptive: observed rho_obs lies 20.6, 35.9, 39.6 and 10.4 SE below rho_D in the four cells, and within 0.2-1.5 SE of rho_C).

## What it means (post hoc, descriptive; not registered)
- **Headline (fix pass, K2):** under the per-generation reading of s, dividing by d is not supported (V3: the Day-side prediction missed all three cells by 20-40 SE); under the hazard reading it overstates Day's own drift-dominated case (2Ns = 3) by 16%. Under R1 neither moves an A4c field: on Day's stated basis the "/ d" step moves his 18,310 by 20.0%, under the 25% threshold.
- **Per-generation reading of s** (V3): in an age-structured population the fixation time from one copy is the discrete-generation diffusion time at the measured Ne, to within 2.1% (rho_obs 0.979-1.011). Dividing by d overstates it by rho_D / rho_obs = 1.255-1.294 (25-29% on the corrected base). Overlap is fully absorbed by measuring Ne in generations of length T, as Hancock's GG-18 says.
- **Hazard reading of s** (V1): the slowdown is real but is not 1/d at Day's own 2Ns = 3: rho_obs 1.0926 (about 9% slower), against 1.2674 for Day's division, an overstatement of 16.0% (rho_D / rho_obs = 1.160; registration's estimate "about 15%"). At strong selection (2Ns 30, 300) the hazard-scale slowdown is 1.215 and 1.241, within 2-4% of 1/d and of rho_C alike (non-discriminating). The standard account (s_gen = 0.778 s per generation plus Ne scaling) reproduces all three V1 cells to within 0.7 SE. Credit (fix pass, D1): the conversion s_gen = 0.7783 s is Day's d acting on s to within 1.4% ((s_gen/s)/d = 0.986, as R4-H-C2 found deterministically); Ne scaling alone with s taken as given (rho = 1) misses all three V1 cells (5.5, 24.8 and 29.6 SE above 1, all more than 5% from 1). In V1 the overlap factor is Day's; his error is where he applies it (to the time rather than to s), which matters only where drift dominates.
- **Applied to Day's own number** (post hoc arithmetic, assuming the cell's rho transfers from Ne 719 to Ne 1e4 at fixed 2Ns, as diffusion scaling says; fix pass C2 gives both statistics for both readings):

  | Reading | Statistic | 14,648 x rho | 18,310 above it (corrected base) | 18,310 above it (stated base) |
  |---|---|---|---|---|
  | per-generation (V3 2Ns 3) | rho_C 1.0005 | 14,655 | 24.9% | **20.0%** |
  | per-generation (V3 2Ns 3) | rho_obs 0.9791 | 14,342 | 27.7% | 21.7% |
  | hazard (V1 2Ns 3) | rho_C 1.1038 | 16,168 | 13.25% | **11.7%** |
  | hazard (V1 2Ns 3) | rho_obs 1.0926 | 16,004 | 14.4% | 12.6% |

  The ledger uses rho_C on the stated base (bold): V3 2Ns 3's rho_obs is within 1.5 SE of rho_C and the registered moves are on bands, not point estimates. On the stated base every combination is 11.7-21.7%, under the R1 threshold; only corrected-base figures with rho_obs (27.7%) or the audit's own d (26.7%) exceed 25%, and neither is the author's basis (C5).
- **Neutral half of M-105** (fix pass C4, post hoc, descriptive): evo005 also says "The neutral baseline of 40,000 becomes 50,000" (4 Ne / 0.80). The N0 cell measured the neutral conditional time from one copy at t/(4 Ne_hat) = 1.0224 (40,000 x 1.0224 = 40,896), not 1/d = 1.25. No registered move covers it, so nothing moves. Caveat: E2 uses Ne_hat calibrated on the same model, so this shows Ne scaling is consistent, not an independent test of what Day's Ne is (D4).
- Applied to Duffy's slide (GG-47 / A4c; post hoc, and an extrapolation: 20 generations to fixation implies 2Ns far above 300): per-generation reading 20 x about 1.01 = about 20 generations; hazard reading at strong selection 20 x 1.215-1.241 = 24.3-24.8 generations, rising toward the deterministic limit 20 x 1.285 = 25.7 (s/s_gen). "Approximately 25" is approximately right under the hazard reading, by extrapolation from non-discriminating cells (K5); not "supported".

## Verdict moves (as licensed by the registration; proposals only)
1. M-105: tier T4 (registered: "the result sets M-105's tier to T4").
2. A4c: no verdict field moves (registered materiality ceiling: 25.0% is not more than 25%; post hoc, on R1's stated base the move is 20.0%, 21.1% at the audit's d; C1, C5). Readings (rule RD), as ruled by the lead (fix-pass brief, D1 and K1) and per D3 / K5; proposals for integration:
   | Statement | Reading | Cell(s) | Band | /d needed? | Note |
   |---|---|---|---|---|---|
   | evo005 sentence (M-105) | **per-generation s (field reading, K1)** | V3 x3 | C | no; "/ d" moves the stated 18,310 by 20.0% | slip ledger: factor 1.25, moves 18,310 by 20.0% (21.1% at d 0.789), under R1's 25% (registered move "V3 in C") |
   | evo005 sentence (M-105) | hazard-scale s (recorded beside it) | V1 2Ns 3 (Day's case) | C | partly; the overlap factor belongs on s (d x s, Day's own step); "/ d" on the time overstates by 16.0% | slip ledger (registered move "V1 2Ns 3 in C") |
   | A4c (Duffy's "80% efficiency" slide) | **hazard-scale s (field reading, D3)** | V1 2Ns 30, 300 | ND-consistent | factor 1.22-1.24 vs 1.27 | "approximately right under the hazard reading, by extrapolation from non-discriminating cells" (K5); rule U keeps A4c internal unscored |
   | A4c (Duffy's slide) | per-generation s (recorded beside it) | V3 x3 | C | no; about 20 generations | descriptive |

   Why the two statements take different field readings (rule RD, said explicitly): the evo005 sentence's "empirical s" is derived in the same post from a scaled N_e s (Tataru et al., N_e s about 12, divided by N_e = 10,000, then weighted to 1.5e-4), which is a per-generation s by construction (K1; the re-fetch has these sentences verbatim, see Review resolution). Duffy's slide says "selection operates at 80% efficiency", a factor on s, which is the hazard reading (D3). R4-H-C2's point that Day's book defines s on the hazard scale is the Day-side reason the hazard reading is recorded beside the evo005 field reading.
3. Registered moves not triggered: "V3 in D" (point for Day in A4c and M-107) did not occur; no N, ND-neither or engine failure, so M-013 is not reopened.
4. M-107 (Hancock's Ne-scaling statement): the registered failure condition ("Hancock's Ne-scaling statement then fails at this table") did not occur. Fix pass (D1, review ruling 4): no further credit to A4e / M-107; the V1 cells give no support to A4f's "no equivalent term in population genetics" under the hazard reading.

## Run disclosures
- **Host and workers:** registered for na-workhorse at 6 workers; run on **builder** at **3 workers**, beside the L5-C1a run, per owner decision D-49. This is a resources change only: each cell draws its own child seed from `SeedSequence(20261210).spawn(10)` in grid order, so the results do not depend on worker count or completion order. Script, `wf.py` and `wf_hc.py` md5s on the host match the committed files.
- **Cost:** wall 2,304 s (38:24), total cell CPU 6,827.5 s (1.90 CPU-h) against an estimate of about 2.3 CPU-h and about 40 min at 6 workers. Per-cell RSS 53-96 MB; `/usr/bin/time` maximum RSS 98.6 MB; registered estimate about 150 MB per worker. Largest cells: V1_B100_2Ns3 1,880 s, cal_B1000 1,671 s, V3_B100_2Ns3 1,470 s. Exit status 0.
- **Host smoke** (`--hostsmoke`, 3 workers, registered B and s, tiny targets, years capped at 3,000): 572.9 s wall, 1,360.7 s CPU, RSS 52-54 MB, 150-245 s CPU per new-start cell. By design no cell reached a fixation: the three calibration cells had all 4 replicates censored; each new-start cell ran its 200,000-replicate cap with 0 fixations and 1,978-4,453 censored, the rest lost before the cap. Its "FAIL" and "miss" lines are artefacts of the cap and are not results.
- Stopping: every main cell reached its fixation target before its cap (N0 807 of 800 at 480,000 reps; selection cells 1,011-1,531 fixations). Overshoot is from whole batches.

## Who this helps
**Day side**
- Under the hazard reading, overlap does slow fixation, in the direction Day says, in every V1 cell (rho_obs 1.09-1.24 > 1).
- (Fix pass, D1.) Under the hazard reading the V1 band-C result rests on Day's own step: the conversion of s to a per-generation coefficient is d x s to within 1.4% (s_gen/s = 0.7783 against d = 0.789; R4-H-C2). Ne scaling alone, with s taken as given, misses all three V1 cells (5.5-29.6 SE above rho = 1). The overlap factor is real and is his; his error is applying it to the time instead of to s, which costs 16% at his 2Ns = 3 and 2-4% at strong selection.
- (Fix pass, D2.) The registration could not score Day where his factor fits: the two strong-selection hazard cells were non-discriminating by construction, and neither side had a prediction there. There his factor is within 2-4% (rho_obs 1.215, 1.241 against 1/d 1.267), and the deterministic limit s/s_gen = 1.285 is within 1.4% of 1/d (post hoc). A Day-side hit in that regime was unreachable.
- At strong selection under the hazard reading, Duffy's slide example (20 to about 25 generations; A4c) is approximately right, by extrapolation from non-discriminating cells (D3, K5).
- The "/ d" step moves his stated 18,310 by 20-22% (20.0% on rho_C, 21.7% on rho_obs; per-generation reading); R1 needs more than 25%, so no A4c verdict moves against him. (Fix pass C3: the earlier "at most 25.0% of his stated number" was wrong twice; see Both.)

**Critic side**
- The standard account predicted every discriminating cell (4/4 in band C, within 0.2-1.5 SE of rho_C) and both non-discriminating cells (within 0.4 SE). Credit (fix pass, D1): Hancock's GG-18 (scale Ne for overlap) is the whole account in V3; in V1 the critic credit is for the diffusion form (Ne in generations) only, and the hazard-to-generation conversion of s is Day's d x s, not GG-18's.
- (Fix pass, K1, K2.) Day's own derivation makes his "empirical s" a per-generation coefficient (N_e s about 12 from Tataru et al., divided by N_e), so the per-generation reading is the most defensible one for the evo005 sentence. Under it the "/ d" step is double counting: the Day-side prediction missed all three V3 cells by 20-40 SE (and V1 2Ns 3 by 10 SE); rho_obs 0.98-1.01.
- Under the hazard reading, Day's division overstates his own drift-dominated case by about 16%.
- R4-H-C2's deterministic result (factor 1 for per-generation s; d x s for hazard s) carries over to the stochastic phase once Ne is measured in generations: the overlap correction is double counting when Ne is already an effective, generation-scaled size.
- (Fix pass, C4.) The neutral half of M-105 ("40,000 becomes 50,000") is not borne out in the model: the neutral conditional time is 4 Ne_hat to within 2.2%, not 4 Ne / d (post hoc, descriptive, no move; same-model Ne_hat caveat).
- Cost to the critics (fix pass, K4): Hancock's GG-18 taken alone does not predict the hazard arm, and A4f's "there is no equivalent term in population genetics" sits poorly with V1, where the needed conversion is d x s to within 1.4%. The critics are right that Ne scaling handles overlap for a per-generation s; they are not shown right that d has no role.

**Both / the audit's own errors**
- All five audit predictions hit; no engine band failed; no censoring in the main run.
- (Fix pass, C6 / K3; post hoc, outside M-105.) At Day's own 2Ns = 3 the Kimura-Ohta conditional time from one copy at Ne = 1e4 is 28,898 generations (1.97 x 14,648; 35,857 if his s were the homozygote coefficient). Both ways: against Day, his (2/s) ln(2 Ne s) is a deterministic sweep time used outside its range (it needs 2Ns much greater than 1), off by about 2x on a number he states; for Day, the correction lengthens the time per fixation, in the direction of his argument. Routed to M-103 / M-601 (whether it is an R1 error needs M-103's own conclusion and downstream numbers; whether conditional time is even rate-limiting is M-601's question); no move here.
- Audit error (fix pass C1, C3): the registration and the write-up measured the R1 move on the corrected number ("exactly 25%", "24.9%", "at the R1 threshold", "at most 25.0% of his stated number"). R1 measures on the stated number: 20.0%. The "at most" was also wrong on its own base (27.7% with rho_obs). Corrected above; registered wording kept, corrections labelled post hoc.
- Audit error (fix pass C2): the first draft applied rho_C to one reading and rho_obs to the other; all four combinations are now printed.
- Audit error (fix pass D1): the first draft credited the whole V1 result to Hancock's GG-18, which contains no hazard-to-generation conversion of s.
- Registration slip: the docstring's locators differ from the quote files (GG-47 cited as `gg1@01:14:35`; quotes file has t=01:14:43; claim A4c cites DU-01 at t=00:25:11 for the same sentence), and its paraphrase of the slide reads "Kimura's" where the caption reads "Kamura's". No number depends on it.
- The evo005 source-map row carries locator `evo005@LNone` (no line number); the quote is verbatim in the map but unlocated. The re-fetch (2026-12-11) has it verbatim, directly after "And all of this is before taking overlapping generations into account."
- The registration names na-workhorse at 6 workers; the run used builder at 3 (D-49). Resources only.
- The host record summarises the host smoke as "every cell censored/0 fixations"; only the calibration cells were fully censored (see disclosures). No result depends on it.
- 2Ns labels: at B = 1000 the measured Ne_hat is 4.0% below N_eq_pred, so the "2Ns 300" cell is 2Ne_hat s = 288; the registration anticipated this (E1 relabels, does not gate).

## Open
1. Transfer from simulated sizes (Ne_hat 719 and 6,887) to Day's Ne = 1e4 rests on diffusion scaling at fixed 2Ns; not tested here for the simulated ratio (the review checked that the reference rho_C transfers: 1.1035 at Ne 1e4 against 1.1038 at Ne 719 in V1).
2. Haploid clonal model; Day's case is diploid humans with recombination. The genic (additive) diffusion is the comparison in both; dominance is not modelled.
3. Reading of s: settled for the fields by the lead's ruling (fix pass): per-generation for the evo005 sentence (K1), hazard for A4c's slide (D3), both readings recorded with verdicts. M-013 (whether published aDNA s values are per generation) is a different question and stays open.
4. Post hoc: Day's 14,648 is the deterministic sweep time; at 2Ns = 3 the conditional diffusion time is 28,898 generations (p = 1/2N, Ne 1e4). Routed to M-103 / M-601, framed both ways (see Both); outside this check.
5. (Closed by the fix pass: rule RD choice, see Verdict moves 2.)
6. (Closed by the fix pass: no A4e / M-107 credit beyond the registered failure condition not occurring.)

## Things that looked wrong (for the review)
- Materiality uses Day's stated 0.80 (18,310 / 14,648 = 1.2500 exactly). On the audit's own life table d = 0.789 and 1/d = 1.267 (26.7%), which would exceed 25%; the registration measures against the author's stated numbers (R1), which this write-up follows. A reviewer may want this stated in the claim file. (Answered by the review, C5: R1 uses Day's 0.80; on the stated base the move is 20.0%, 21.1% at 0.789; the 26.7% is a corrected-base figure on the audit's basis.)
- The V3_B100_2Ns3 cell sits 1.5 SE below rho_C (0.9791 vs 1.0005) and the N0 time ratio is 1.0224; both are inside their bands, but a small downward bias of the conditional time at 2Ns 3 relative to the diffusion cannot be excluded at this sample size.
- The registration's critic prediction covers only discriminating cells, so the two V1 strong-selection cells, where Day's factor is closest, score for neither side.

## Review resolution (fix pass, 2026-12-11)
Review: `REVIEW-R4-F8c-combined.md` (0 BLOCKER, 2 MAJOR, 8 MINOR, 8 NOTE; every registered number reproduced). Lead's ruling: `research/checks/briefs/F8c-fix-pass.md` (D1 and K1 together, rule RD; R1 wording; 28,898 out of scope; evo005 clause-(ii) check). Post hoc numbers: `f8c_posthoc_fixpass.py` (`e087daa`, committed before its run) and `raw/f8c_posthoc_fixpass.out` (`b7eb3b0`); they reproduce the review's numbers except two last-digit roundings noted below. No registered wording is changed; no verdict value changes; everything is a proposal for integration.

| Id | Sev | Resolution | What changed |
|---|---|---|---|
| D1 | MAJOR | **Accepted** (lead's ruling). Under the hazard reading the V1 band C rests on Day's d acting on s: s_gen/s = 0.7783 = 0.986 d. Ne scaling alone (rho = 1) misses all three V1 cells: 5.5, 24.8, 29.6 SE above 1 (review: 24.6, 29.5; the difference is SE rounding, and every cell is also more than 5% from 1). Critic credit in V1 is for the diffusion form only. | "What it means" (hazard bullet), Day side (new bullet), Critic side (credit reworded), Verdict moves 4, Both (audit error). The registered critic hit stands as scored (band C). |
| K1 | MAJOR | **Accepted** (lead's ruling). Per-generation s is the field reading for the evo005 sentence: Day derives his "empirical s" from Tataru et al.'s N_e s ≈ 12 divided by N_e. Re-fetch confirms verbatim: "Tataru et al. estimated that less than 0.5% of new amino acid mutations are beneficial, with a scaled selection strength of N_e·s ≈ 12." / "For human N_e ≈ 10,000, that gives s+ ≈ 0.0012 for the beneficial mutations that do arise." / "0.875 × 0 + 0.125 × 0.0012 = 1.5 × 10⁻⁴ s ≈ 0.00015." Hazard reading recorded beside it. | Verdict moves 2 (readings table with field readings and the RD reason), Critic side, Open 3. |
| C1 | MINOR | **Accepted** (lead's R1 wording). On Day's stated 0.80, dropping "/ d" moves 18,310 by 20.0% (21.1% at d 0.789). "25.0%, at the R1 threshold" replaced. No A4c field moves. | Post hoc paragraph under "What was registered"; readings table; Both (audit error). |
| C2 | MINOR | **Accepted.** All four combinations printed: per-generation 14,655 (rho_C) / 14,342 (rho_obs); hazard 16,168 / 16,004; stated base 20.0 / 21.7 / 11.7 / 12.6%; corrected base 24.9 / 27.7 / 13.25 / 14.4% (review: 13.2; the exact value is 13.250%). Ledger uses rho_C on the stated base. | "What it means" table. |
| C3 | MINOR | **Accepted.** Now "the / d step moves his stated 18,310 by 20-22%; R1 needs more than 25%". | Day side bullet; Both (audit error). |
| C4 | MINOR | **Accepted.** Neutral half: t/(4 Ne_hat) = 1.0224 against 1/d = 1.25 (40,896 vs Day's 50,000); descriptive, no move, same-model caveat. The re-fetch shows the sentence "The neutral baseline of 40,000 becomes 50,000." follows the 18,310 sentence. | "What it means", Critic side. |
| D2 | MINOR | **Accepted.** Day-side bullet: strong-selection hazard cells non-discriminating by construction; factor within 2-4% of 1/d; deterministic limit 1.2847 within 1.4% of 1/d (post hoc). | Day side. |
| D3 | MINOR | **Accepted** (consistent with K1, which names it; no steelman conflict). A4c's slide takes the hazard reading as field reading, per-generation beside it, with K5's wording. | Verdict moves 2 table. |
| K2 | MINOR | **Accepted.** "What it means" now leads with the scorecard result, then the R1 sentence. | "What it means" headline bullet. |
| K3 | MINOR | **Accepted** (with C6 and the lead's ruling). The 28,898 point moved from Day side to Both, framed both ways, routed to M-103 / M-601, post hoc, no move. | Both; Open 4. |

NOTEs: C5 applied (R1 at Day's 0.80; 26.7% is corrected-base on the audit's basis). C6 applied (28,898.1 and 35,857.2 reproduced). C6a already disclosed. C7: evo005 clause-(ii) check done on the re-fetch (sha256 `c7acb774dec29d4ae233888384ac052ae9c97cfa8608fba100cb5bff76d68fca`). The 18,310 sentence is followed by "The neutral baseline of 40,000 becomes 50,000." (a parallel use of the same 0.80 factor on 4 N_e, not a number derived from 18,310) and "And the weighted average across all fixations, where 87.5% are neutral, gets even worse." (no number). No number in the post body is derived from 18,310, so R1 clause (ii) has nothing to measure; the move stays 20.0%. The quote is verbatim in the re-fetch; the source map's `evo005@LNone` locator can be given as "the sentence after 'And all of this is before taking overlapping generations into account.'" at integration. D4: already stated (Ne_hat conditioning; breeding-count reading not tested); kept. D5: the costs to Day are in Critic side and Both. K4: added to Critic side as a cost to the critics. K5: wording applied ("approximately right ... by extrapolation from non-discriminating cells", not "supported").

Proposals for integration (operator; this pass edits no shared file): M-105 tier T4; A4c no field moves; slip ledger entry "factor 1.25; moves the stated 18,310 by 20.0% (21.1% at d 0.789); under R1's 25%", per-generation reading as the evo005 field reading with the hazard reading beside it; A4c readings table with the hazard field reading (D3/K5) and a `reading-dependent:` comment; M-103 / M-601 open note for the 28,898 diffusion time, both ways; no A4e / M-107 credit beyond the registered failure condition.
