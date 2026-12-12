# REVIEW R4-L5d: combined review (correctness, Day-side steelman, critic-side steelman; D-40)

Reviewer: a fresh reviewer instance, 2026-12-12. It did not write the design, the registration, the run or the write-up. Brief: `research/checks/briefs/L5d-review.md` (e62e734). Skills: review-correctness, review-steelman (both sides in one file, as D-40 directs).

Inputs:
- the write-up `R4-L5d.md` (239d047);
- the registration b360c92 (`l5d_day_s.py`, docstring sections 1 to 8);
- the outputs `raw/l5d_main.out`, `raw/l5d_analysis.txt`, `raw/l5d_chain.out`, `raw/l5d/*.json` (e02d523), `raw/l5d/c1a/*.json` and the host file `raw/l5d.host` (9860e2c);
- the L5c fix-run jsons `raw/l5c_fix/` (08a22bf), the parent at dc15167, and claim C rows R-a and R-b.

Severity labels: BLOCKER / MAJOR / MINOR / NOTE. **All reviewer numbers are post hoc.** Two scratch scripts were kept outside the repo. Each was piped over ssh to `research/.venv/bin/python -I -` on **builder**, so it wrote nothing on the host, and each ran in a few seconds as one process. The workstation did no computation.
- (R1) A re-implementation of `lim`, `reading_vals`, `band`, `cell_valid`, the settled rule, k\*, E_X, PCB, C1a's D2 formula, route_meta and V-repro-pos. It reads only the jsons and does not import l5c's analyse code. It also gives the fix-run projections and the per-cell trend in s.
- (R2) Arithmetic on printed numbers: margins, the 22-year interpolation, per-cell projections, and est ± 3 SE.

## 1. Correctness

### Integrity (checked)
- **md5 chain.** The four parents have the same md5 at HEAD, at dc15167 and at b360c92, and these equal `PARENT_MD5` and `l5d.host`:
  - l5c dad43298…, last touched at dc15167;
  - l5b 0f801f2f…;
  - C1a 592baec7…;
  - L5 89607a4b….

  The script bb73868c… equals the b360c92 blob, and it is the only commit that touches the script. On builder, the script, the four parents, the 14 cell jsons, the 12 stage C jsons, the npz and the three logs all match `l5d.host`. Locally, all 29 committed outputs match it.
- **Commit order.** The registration was committed at 18:31:49 -0700 (01:31:49Z), and the run started at 01:32:15Z, 26 s later. The run ended at 02:39:30Z with `l5d-exit 0`.
- **The two runtime patches** (lines 266-286, "the only two patches"). I checked that there is no third: the only other assignments to parent attributes are the `l5b.C1A_DIR` swap inside the route, which is part of the route patch.
  - The first patch extends `l5c.KIDX` with 12 new keys, and asserts that none of them collides with an existing key. Each json's `meta.k` equals its KNEW value: 1000 to 1011 in CELLS_D order, from const1e4 hard (1000) to Gravel_gy20 standing (1011).
  - The second patch replaces `l5b.c1a_json` by a router that is active only when |s - 2e-3| < 1e-15. l5c calls `l5b.c1a_json` through the module attribute (lines 799, 1007, 1246-1263), and l5b's internal calls resolve the global, so the patch reaches every caller. The forkserver children re-run the module top level, so each worker carries the patches.
  - The evidence that the patches did what they say: route_meta and replay_meta are true in all 12 cells at 2e-3 (recomputed: n_wc, n_kept, entries, passes and k are equal), and V-repro-pos holds at both controls. The controls go through the unpatched path, and their jsons equal L5c's fix-run jsons in every compared field.
- **Recomputation.** (R1) reproduces every printed value:
  - all four readings' bands, U_B maxima and ci99 maxima (0.1149, 0.1386; 6.963e-5, 8.232e-5; 0.07087, 0.08697; 4.949e-63);
  - the gy20 maxima (1.698, 7.293e-3, 1.928, 8.689e-60);
  - the SENSITIVE flags (Rd-S and Rd-P-90 true; Rd-P-fix and Rd-F false), agreement (true), V-pos (635.6; 1.359e4) and settled (False);
  - k\* = 2 (B1 max 0.1149, B2 max 64.5) and max k_tight 39.49;
  - every per-cell E_X, L_X, U_B, PCB, D2, bracket and mech value in the table;
  - every projection and ratio in the post hoc sections (2.29, 102, 4.74; gy20 0.999, 11.1, 2.45);
  - the margins (8.70, 7.22, 1.44e4, 1.21e4, 137, 14.1, 11.5), 280 and 318 generations, and 39.8x for Gazave hard.
- **Scores.** Recomputed against the wording in s3:
  - P1-P9 all hit;
  - the Day-side line hits;
  - the critic-side line misses;
  - the DAY band is unreachable in-run (PCB Nelson hard 3.08e-13 < 3).

  No score in the write-up is wrong.
- **Settled / unsettled.** The s4 rule requires that the three readings agree, that none is SENSITIVE or INCOMPLETE, and that V-pos passed. The first and third conditions hold. The second fails, because Rd-S and Rd-P-90 are CRITIC in the base set and MIXED under gy20. "Not settled" is exactly what s4 gives, and "no move" on R-a is exactly what s6 licenses for an unsettled result.

### Rulings asked for in the brief
- **(a) P5 "reaches 0.85": it means a link jump, scored correctly as a count.** P5 copies L5c's A5. A5's own registration context (l5c docstring s4, Day side) defines the quantity: "stage D's whole-population jumps of 0.85 to 0.95 between dates (A5 measures them)". So "no link reaches 0.85" means that no link's between-date population change is 0.85 or more. That is `n_jump_ge_085 == 0`, which is what the code tests, and which is 0 in all 12 cells (`n_jump_ge_05` is also 0 everywhere). Two consequences:
  - Under this reading, P5's second clause adds no teeth. It is implied by the first (max jump < 0.5), so it could not have failed alone (finding C-4).
  - A frequency reading (a link's frequency is at least 0.85 at some date) cannot be scored from the committed outputs, because the jsons hold no per-link frequencies. It is also not the quantity the instrument was built to measure.
- **(b) The MIXED at const1e4_gy20 standing is properly unsettled.** The band rule (s4) uses L_X only for DAY and U_B only for CRITIC, so the explicit count E_X = 8.7e-60 has no role in separating CRITIC from MIXED. Treating the label as CRITIC because E_X is about 0 would use E_X as a CRITIC certificate. The registration does not allow that, and doing it now would be post hoc. The label means what K-3's wording says: "not distinguishable from about one event". The write-up does, however, describe the two breaches as though they had the same origin, and they do not (finding C-3).
- **(c) Q44's 22-year generation bears on no registered call.** Every label, score and move comes from the gy 25 base and the gy20 sensitivity, as s4 registered them. Only the unscored line "Day in his own terms" uses 22 y (318 generations), and it does so correctly. A 22-year cell would be a new registered check. My post hoc interpolation (finding K-3) is descriptive and can move nothing.
- **(d) The projections' 2.3x to 100x overestimate bears on no registered call.** Projections appear only as reachability evidence in s3 and s5a. Every score is a band label or a fixed interval (P1's [0.05, 1]), and s5b, which closes 3e-3, uses the fix run's own 3e-3 estimates, not projections. The (R1)/(R2) diagnosis has two parts:
  - **Steep, convex rise in log s between 2e-3 and 3e-3.** Gazave standing goes from 0.115 to 0.987 under Rd-S, and from 2e-5 to 0.207 under Rd-P-fix. ptail is a tail probability, so a log-linear interpolation overshoots, most of all for Rd-P-fix (102x).
  - **Per-cell Monte Carlo noise from fresh draws, in both directions.** const1e4_gy20 standing was under-projected (1.12 against 1.70), and const1e4_gy20 hard was over-projected (1.70 against 0.419; 4.79x under Rd-P-90).

  So "coincidence" (Looked wrong 5) is the right word for the gy20 Rd-S match. P3, the thin-margin prediction, hit through a cell that the projection underestimated.

### Findings
- **C-1 (MINOR). The Files table and "Looked wrong" 1 are stale.** They say that the 12 stage C jsons are "not committed and have no md5 in `l5d.host`". Commit 9860e2c (19:47:13, 18 s after the write-up's 239d047) committed all 12, and added their md5s to `l5d.host` under "added post collection by lead". All 12 match builder's copies and the local files. **Fix:** change the Files row to "committed 9860e2c; md5 in `l5d.host` (added at collection by the lead; builder copies identical)". Turn Looked wrong 1 into a resolved note: the docstring s8 requirement is now met, and the md5s were recorded after the run, not by the run.
- **C-2 (NOTE). The smoke log overwrite in Looked wrong 2 is resolved.** The working tree is clean at e62e734, so `raw/l5d_smoke_host.out` equals its b360c92 version. **Fix:** add "working tree restored; the committed b360c92 version is the record".
- **C-3 (MINOR). The two gy20 breaches have different origins, and the write-up attributes both to the bound being "too loose".** Result 2 says "The MIXED labels come from the bound being too loose to certify", and "Why 2e-3 is not settled" says "exceeded 1.70x". In const1e4_gy20 standing (R1, scaled cell totals):
  - **Rd-S** is governed by B1|v66|Z50, est 0.800, SE 0.450, p95 1.698. The bound's own Hansen-Hurwitz point estimate is below 1. The MIXED comes from the Monte Carlo upper limit of the bound (the bootstrap p95; est + 1.645 SE = 1.54), not from the bound exceeding 1. Under s5b's test, both CRITIC (est - 3 SE < 1) and MIXED are reachable with more draws.
  - **Rd-P-90** is governed by BP|Pz9, est 1.436, SE 0.279, p95 1.928. Here the bound's point estimate is 1.56 SE above 1, so this is bound slack and not sampling.

  **Fix:** state both facts in Result 2 and in "Why 2e-3 is not settled". The Rd-S breach is about 1.7x at the Monte Carlo upper limit, with point estimate 0.80. The Rd-P-90 breach is the bound itself, with point estimate 1.44. Because of Rd-P-90, the unsettled call does not hang on Monte Carlo noise.
- **C-4 (NOTE). P5's 0.85 clause adds no teeth.** Under the registered jump reading (ruling (a)), it is implied by max jump < 0.5. **Fix:** in Looked wrong 3, record ruling (a) and the redundancy. The score stays a hit.
- **C-5 (NOTE). The Day-side line checks 12 cells, not 14** (Looked wrong 4). The code's `complete` covers the main and gy20 cells only, not the two controls. (R1) confirms that all 14 are valid, so the score is unaffected. **Fix:** none needed beyond the note already in the write-up.
- **C-6 (NOTE). The Run record compares unlike quantities.** "Nelson hard set the makespan: 2,583 s wall (projected 4,197 s) plus 1,407 s in stage C" sets the stage X wall alone against a projection that covers the whole cell (s8a: "per cell ... to 4,197 s (Nelson hard)", stage C + X). The like-for-like figures are 3,990 s actual against 4,197 s projected. **Fix:** reword.
- **C-7 (NOTE). The registered s6 phrase is ambiguous.** The write-up quotes it under R-b: "a MIXED or SENSITIVE adds a second non-CRITIC point at or below Day's s". At s_L5 2e-3 (Q44's s), the R-b set has no other non-CRITIC point at or below 2e-3, since 1e-3 is CRITIC. "Second" only makes sense if "Day's s" means his 0.01 (s_L5 0.02). **Fix:** quote it as registered, and record the plain set beside R-b: {1e-3 CRITIC, 2e-3 unsettled (SENSITIVE), 3e-3 unsettled, 1e-2 MIXED}.

No wrong number. Old -> right: none (C-6 is a pairing error, not a wrong value: 2,583 vs 4,197 -> 3,990 vs 4,197).

## 2. Day-side steelman

Argued for Day as far as the evidence allows; costs recorded.

- **D-1 (MINOR). Rd-P-90's MIXED is robust, and the write-up does not say so.** Under C-3, Rd-P-90's gy20 bound has a point estimate of 1.44 (1.56 SE above 1). That is the stronger half of the Day-side hit, because more draws would probably leave it MIXED. The write-up presents both breaches as thin ("small: 1.70x and 1.93x above the line") and as bound slack, without separating the robust one from the one that rests on Monte Carlo noise. **Fix:** in the Day section, state that Rd-P-90's breach is in the bound's point estimate and not in its sampling, so the unsettled call does not rest on one bootstrap tail.
- **D-2 (NOTE). The base generation time is the audit's choice, not Day's.** Q44 says "T = 22 years"; the base uses 25 (L5's grid). The registration already makes gy20 a sensitivity that blocks settlement, which serves Day's position, and the write-up says so under Open. No unregistered credit is owed. The ratio from gy 25 to gy 20 is large and systematic in the const1e4 standing cell: 36x at 1e-3, 32x at 2e-3 and 25x at 3e-3 under Rd-S (R1). So the label at Q44's s turns on the generation time, and on that axis Day's own value sits between the two points that were run.
- **D-3 (NOTE). The DAY band's unreachability rests on Nelson hard,** a demography that is not Q44's ("N_e = 10,000", constant). The requirement covers all 8 main cells for both bands, so the rule is symmetric, and here the point is moot: L_X is 0 in the const1e4 cells too (PCB 407 and 1.37e3 there, so the law-free bound does not exclude DAY in Day's own demography). **Fix:** none. Recorded so that "unreachable" is not read as "unreachable in Day's parameterisation".
- **D-4 (NOTE). The audit's construction, not Day's.** The Day-side line that hit is the audit's construction (B66). Day did not predict an unsettled bound, and the write-up labels this correctly. The credit is that the audit cannot certify, at Q44's own s, the critics' reading that the zero is expected. It is not that Day's zero is surprising.
- **D-5 (NOTE). The projections did not cut against Day.** The overestimates (ruling (d)) made the Day-side line look more reachable before the run, not less. Nothing post hoc in the write-up works against Day without a label: the margins, the governing-cell table and the projection ratios are all marked post hoc.
- **What the evidence costs Day (recorded with equal prominence):**
  - The explicit count finds no event at his own s in any cell (L_X 0; E_X at most 1.67e-40 in the main set).
  - The C1a formula leg is about 0 at his s (D2 at most 4.95e-63; P9, registered, hit).
  - Rd-F is 4.9e-63, the largest link move is 0.31, and the DAY band is out of reach.
  - His own Q44 numbers (19,800 generations per fixation against 280 to 318 in the window) predict the focal zero.
  - MIXED means "undecided", not "events expected".
  - Post hoc, my interpolation to his T = 22 y lands in CRITIC (K-3).

## 3. Critic-side steelman

Argued for the critics as far as the evidence allows; costs recorded.

- **K-1 (MINOR). One Day-side bullet understates what L5d established at Q44's own s.** The bullet says that `contradicted` on R-a "still rests on L5c's settlement at half of Day's s (s_L5 1e-3), not on Day's s". L5d registered and hit two predictions at Q44's s itself:
  - P4: the explicit count E_X is below 0.01 in every main cell (actual at most 1.67e-40);
  - P9: C1a's formula D2 is below 1e-10 in every main cell (actual at most 4.95e-63).

  R-a's original ground (R4-L5 s9a, "E = 0 in every cell at both" neighbours) now holds at 2e-3 directly. What stays open at Q44's s is only the bound's certification. **Fix:** reword the bullet, for example: "rests on the formula and explicit count at Q44's s (P4, P9) and on L5c's certified bound at half of Day's s; the bound is not certified at Day's s".
- **K-2 (MINOR). The headline gives Rd-S's gy20 MIXED more weight than its evidence carries.** The table, Result 1 and the Day bullets give "MIXED (1.698)" and "exceeded 1.70x" with no qualifier. The bound's point estimate in that cell is 0.80, below the line (C-3). The breach is the bootstrap p95 of an estimate with SE 0.45 from M_DRAW 1,200. A like-for-like Day-favourable result that rested on one bootstrap tail would be described as fragile. **Fix:** the same as C-3. Add "(point estimate 0.80; MIXED at the Monte Carlo upper limit)" wherever Rd-S gy20 1.698 is stated as a breach.
- **K-3 (NOTE). The cell nearest Day's T is not Day's T** (post hoc, unregistered, moves nothing). The Day bullet says the breaking cell is "the one nearest Day's own parameters" (gy20, 2 y from Q44's 22; gy 25 is 3 y away). That is true on T alone. Interpolating const1e4's U_B log-linearly between gy 25 and gy 20, by generation count (weight 0.545) or by years (weight 0.6), gives at 22 y:
  - Rd-S standing 0.35 to 0.42 and hard 0.085 to 0.10;
  - Rd-P-90 standing 0.21 to 0.28 and hard 0.16 to 0.20.

  All are CRITIC by 2.4x or more. The set maximum would still be const1e4 standing, since Gazave standing (0.115, at 25 y in both sets) is below it. The interpolation is crude: one interval, Monte Carlo upper limits, fresh draws per cell. It is not a result and cannot move R-a. **Fix:** in the Day bullet or under Open, add one line: "post hoc interpolation to 22 y lands in CRITIC (0.35-0.42 Rd-S); not registered; no move".
- **K-4 (NOTE). The critic-side MISS belongs to the audit's construction.** No critic predicted settlement at 2e-3 (s3, "no critic computed this"), and the write-up says so. Every base and ci99 label is CRITIC, including const1e4 at 25 y, the cell with Day's own N_e (0.0124 hard, 0.0525 standing). That deserves the prominence the write-up gives it, and it gets it.
- **K-5 (NOTE). No hedging asymmetry found.** The write-up proposes exactly the registered move (none), does not narrow the registered wording, and does not credit Day with anything resting on the audit's own missed prediction. The critic-side line missed on SENSITIVE, a strict and symmetric condition: a DAY label would need the same.
- **What the evidence costs the critics (recorded with equal prominence):**
  - The bound is not certified at Q44's s under two of three readings. R-a cannot be called "settled", and its "provisional" stays.
  - Rd-P-90's breach is in the bound's point estimate (1.44), not in noise, so more replicates would probably not rescue settlement.
  - Under the registered mapping, R-b's `contradicted` survives only because 3e-3 cannot be settled (D-2).
  - The C1a brackets at Q44's s are 2.2 to 41 in the hard cells. They are excluded under the registered rule, but they are not zero.

## Recommended dispositions (the lead rules once)
- **R-a: no move.** `contradicted` (scoped), provisional, comment without "settled". Record beside it the registered labels (Rd-S CRITIC / ci99 CRITIC / gy20 MIXED 1.698; Rd-P-fix CRITIC throughout, gy20 7.29e-3; Rd-P-90 CRITIC / ci99 CRITIC / gy20 MIXED 1.928; Rd-F CRITIC), scope "independent sweeps", and two clarifications:
  - Rd-S's gy20 breach is at the Monte Carlo upper limit (point estimate 0.80); Rd-P-90's is in the bound itself (1.44).
  - The explicit count and C1a's formula are about 0 at Q44's s (P4, P9).

  Do not use the post hoc 22-year interpolation for anything beyond a descriptive line.
- **R-b: no move,** as registered for every L5d outcome. Record the plain set {1e-3 CRITIC, 2e-3 unsettled (SENSITIVE), 3e-3 unsettled, 1e-2 MIXED} and D-2 (C-7).
- **C external field, C1, C1a, PH-2: no move.**
- The write-up needs a light fix pass (C-1, C-3/K-2, C-6, K-1, D-1). No score or proposed move changes.

## Counts
Correctness: 0 BLOCKER, 0 MAJOR, 2 MINOR (C-1, C-3), 5 NOTE. Day-side steelman: 0 BLOCKER, 0 MAJOR, 1 MINOR, 4 NOTE. Critic-side steelman: 0 BLOCKER, 0 MAJOR, 2 MINOR, 3 NOTE. Total: 0 / 0 / 5 / 12. Wrong numbers: none.
