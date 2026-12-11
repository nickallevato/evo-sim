# REVIEW R4-L5c (PH-2 stage 2: explicit two-locus count, kept-sweep bound): combined review (D-40)

Reviewer: a fresh reviewer instance, 2026-12-11. It did not author the registration, the run or the write-up. Brief: `research/checks/briefs/L5c-review.md` (e749e0b). Inputs:
- the write-up `R4-L5c.md` (bf039d5);
- the registration `research/checks/l5c_ph2_stage2.py` (a8ce294; post hoc e6d3b6f);
- the raw outputs `results/raw/l5c/*.json`, `l5c_{gate,main,hostsmoke,chain}.out`, `l5c_analysis.txt` and `l5c.host`;
- for context, `R4-L5b.md` and `REVIEW-R4-L5b-combined.md`;
- the parents `l5_adna_power.py` (event_probs, design_params) and `l5b_ph2_weak_s.py` (s3, neo_tab).

The post hoc extension running on na-workhorse (plan 5650e2c) is not reviewed here.

All reviewer numbers are **post hoc**. Each was computed locally as one process (under 150 MB and 1 s), with `research/.venv/bin/python -I`, by scripts kept outside the repo:
- (R1) an independent re-implementation of `lim`, `reading_vals`, `band`, k\*, PH-2 and B10, run over the 25 cell jsons;
- (R2) a replica of the gate's `proj` and `makespan`, fed C1a's meta and `l5c_plan.json`;
- (R3) `build_tab` and `sup_lookup`, imported unchanged and run at two synthetic V values (C-1);
- (R4) a binomial calculation of the pooled Neolithic tail (C-1).

Severity: BLOCKER / MAJOR / MINOR / NOTE.

## 1. Correctness

### Integrity (checked)
- **Script:** the md5 of the working copy is `efe8c0f8…`, the same as the relaunch record in `l5c.host` (17:11:30 UTC). The fix e6d3b6f was committed at 17:11:20 UTC, before the relaunch. The registration a8ce294 (16:29 UTC) predates the first launch record (16:30:44 UTC).
- **Fix diff:** `_json_np` plus two `default=` arguments. No computation changed.
- **Output md5s:** all seven listed in `l5c.host` match (`analysis`, `gate`, `main`, `hostsmoke`, `chain`, `plan.json`, `tables.npz`). The 25 cell jsons have no md5 in the host file; git (d9bdfe6) is their only record (NOTE).
- **Recompute (R1):** it reproduces exactly:
  - every band line under ci95 and ci99;
  - k\* (3, 2, 1), max k_tight (34.94, 41.66, 39.67) and the per-cell k\* and k_tight of Open 2 (5 of 8 and 2 of 8);
  - the four PH-2 ratios, bracket / PCB (0.899, 1.341), and k needed with U_B at k = 2 and 3;
  - B10: 16 of 16, minimum 4.864e16;
  - V-pos 635.6;
  - every row of the per-cell table, including max jump, focal net and n_jump_ge_085 = 0.
- **Prediction scores:** all twelve match `l5c_analysis.txt` and the code (l.1292-1317), as worded.
- **Bound algebra (s3), derived independently:** write g_t = x_T y1_t + (1 - x_T) y0_t. One step gives g' - g = x_T eps1 + (1 - x_T) eps0 + r (y0 - y1)(x_T - xs), and g_tau - f_tau = (x_T - x_tau) D_tau. Given the focal path, the SNP draws are conditionally binomial, so the kept-path conditioning is exact. **The tail inequality is correct.** This is the repair of L5b's C-1, and it holds.

### Findings

**C-1 BLOCKER: U_B (Rd-S) and PCB omit the 7,500 BP date of Day's pooled Neolithic sample, so neither is an upper bound on the count as coded.**
- **What the event uses.** `l5.event_probs` (l.344) pools the two dates: k = Bin(n7, f7) + Bin(c6, f6), and the event needs q = k / nn below the threshold. On v62, 54% of the expected Neolithic chromosomes come from the 7,500 BP bin: 310.9 against 265.6 (`design_params`, post hoc). The proportions are the same on v66 and blog.
- **What E_B uses.** E_B (l.874-875) evaluates `eb_lookup(tab, f6, A6, Vw[6])`. That is N at f6 alone, with the shift and variance of the 6,500 BP window. PCB (l.758-762) uses only A6 and V6.
- **The registered premise misquotes its source.** Docstring s3 says "(L5b s3: … pooled Neolithic tail <= N(f6))". L5b s3 (l.75-78) applies N "at the smaller of the two dates' frequencies" and sums TB over both dates. N_pooled(f7, f6) <= N(f6) holds only if f7 >= f6. Counter-example: with f7 = 0 and f6 = 0.6, the pooled tail is 1, while N(0.6) is about 6e-7.
- **Size, post hoc (R4).** With n7 = 311, n6 = 266, f7 = f6 + N(0, σ²) and σ the 40-generation drift at 2N = 2e4, E[N_pooled] / N(f6) is 2.4, 21, 1.4e3 and 2.7e4 at f6 = 0.55, 0.60, 0.65 and 0.70.
- **A valid repair** is per link and allele: N(f7) G_{V7}(f7 + A7) + N(f6) G_{V6}(f6 + A6). It holds because N(min(f7, f6)) <= N(f7) + N(f6), and each date's term bounds the future given that date's state.
- **How much the repair adds, post hoc (R3).** The registered tables give the ratio (τ6 + τ7 term) / τ6 term at the same A, with V7 = V6 × 300/260:
  - at V6 = 0.0035 (const1e4-like): 27.7, 19.5 and 10.3 at A = 0, 0.03 and 0.1;
  - at V6 = 0.0002 (Nelson-like): 4.4e3, 1.6e3 and 271.

  Real V7/V6 is larger on kept paths (x is lower in the extra 40 generations) and A7 >= A6, so these ratios are lower ends.
- **Likely consequences.** These are estimates, not numbers of record:
  - Rd-S at 3e-3 (U_B max 0.1617, Gazave standing) becomes MIXED, so **A2 becomes a miss**. The readings at 3e-3 still disagree.
  - The 1e-3 labels survive: Rd-S would need a factor above 740, and Rd-P is unaffected.
  - PH-2 stays EXCLUDED and A7 holds: the smallest margin is 8.7e4.
  - PCB rises by about 10-30x in const1e4 and Gazave. Neither PH-2 figure is then excluded by the law-free bound, and the Gazave 1.34x margin is gone.
  - k\* at 1e-3 probably falls to 2, because U_B at k = 2 is 0.122 and 0.132 before the factor. A10 stays a miss.
- **Not affected.** The Rd-P bounds take a union over both dates (l.867-868), so Rd-P-fix and Rd-P-90 are valid as printed.
- **No validation could catch it.** V-cond tests only the tail inequality, with no sampling in it. V-order is vacuous here: E_X is about 0 at s <= 1e-2, and in the s = 0.05 control U_B / E_X_hat = 1.345e7 / 954.9 = 1.4e4.
- **Why BLOCKER.** The check exists to supply a bound valid for these counts, which is L5b's C-1 repaired. The write-up states that validity in Result 4 and in both sides' bullets. The one registered consequence, recording PH-2 under "audit's own errors", rests on it.
- **Fix:**
  - Run a post hoc recompute that adds the τ = 7,500 BP term to B1..B10 and to PCB (sum over both dates, as L5b's TB did). The code already holds f7, sA[7] and Vw[7]. The main cells must be rerun, because per-link values are not stored.
  - Until then, replace "valid bound" and "EXCLUDED" with "exceeds the one-date path bound U_B (7,500 BP term omitted; review C-1)".
  - Re-score A2, A7, A9, A10 and the critic clause post hoc next to the registered scores.
  - The lead may downgrade this finding once the recompute confirms the PH-2 margin.

**C-2 MAJOR: the 13 cells were dropped by a code factor that the registration does not contain, not by "the registered order".**
- **The mismatch.** Docstring s8: "wall per cell = 1.5 x [2 h secs_l5 + SNP-generations / throughput + 60 s] … SNP-generations = M_DRAW x 2 (hh / kept) x T_hi". The code (l.1486) is `gens = mdraw * 2 * lps * m["T_hi"] * 3`.
- **Replica check (R2).** The replica reproduces the printed plan (38 cells, W 3, 10.63 h; 26 cells 7.70 h; 25 cells at W 5, 4.58 h).
- **Under the registered formula**, all 38 cells at W = 3 project **4.95 h <= 5 h**. The gate would have passed with nothing dropped, and V-pos and gy20 would have been evaluated.
- **Measured against actual walls**, projected / actual has a median of 4.2 with the factor and 2.0 without it.
- **What lifted W.** The step from 7.70 h to 4.58 h came mostly from W rising from 3 to 5, not from one fewer cell. The RSS rule charges the single largest light cell to every light slot: the s = 0.1 control, at 2,456 MB projected.
- **Fix:**
  - In Result 2, the Run record and "Both", state the cause: an unregistered ×3 in the projection, plus the s8 drop order.
  - In Open 1, note that the dropped cells are the ones the registered formula would have run. They are still not blind now, and the label is for the lead.

**C-3 MAJOR: "both bands were reachable in principle" is wrong in the model at s <= 3e-3 (MA-32).**
- **The bound.** PCB is a sup over tau-states, computed in pass 1, and E_X <= PCB.
- **At 1e-3**, PCB is below 3 in 4 of 8 main cells: Gravel hard 0.000798, Gravel standing 0.276, Nelson hard 5.77e-24 and Nelson standing 1.35. **At 3e-3** it is 0.849, 0.605, 1.16e-13 and 0.622 in the same cells.
- **So DAY could not occur at s <= 3e-3.** The Day-side prediction ("L_X >= 3 in all four hard cells at 1e-3") could not hold in Gravel or Nelson hard.
- **C-1 does not change this.** The factor needed is above 3,700 in Gravel hard, against the estimated 10-30.
- **Where the write-up's reachability came from.** It rested on BRK, the bracket's own totals, whose jumps A5 itself predicted absent. This is a property of the model's window dynamics, not a design artefact, but the tally rule (MA-32) still applies.
- **Fix:**
  - Replace the sentence with: "DAY was reachable by design only if links moved as the bracket has them move. Post hoc, the law-free PCB shows DAY unreachable in the model at s <= 3e-3 (4 of 8 cells below 3)."
  - Mark the Day-side miss "unreachable in the model (post hoc)" and keep it out of side tallies.

**C-4 MINOR: the gate-crash window allowed a blind amendment, and the record understates what was printed.**
- **What was known before main.** The e6d3b6f docstring says the crashed gate printed "validations, timings and the cost plan". The plan printed before `json.dump` (l.1528-1538). So before main it was known that s = 0.1 would be dropped, which made V-pos unpassable and A6 a miss by construction.
- **The amendment that was available.** No result value had been seen, so a labelled pre-main amendment was open: take s = 0.1 out of the drop list, or apply C-2's formula. It was not taken.
- **Record discrepancies.** The commit subject says "printed timings only" (Looked wrong 8: the docstring is the accurate one). The `_json_np` docstring is stamped 17:15 UTC but sits in a commit made at 17:11:20 UTC.
- **Fix:** one sentence under "Both".

**C-5 MINOR: A8 and the critic bullet treat E_X^TP = 0 as showing the bracket's tau-law produces no events.**
- **Why that does not follow.** E_X^TP is a point estimate whose upper side is unreliable, as the write-up itself says. The rigorous counterpart, PCB, does not exclude the const1e4 bracket (0.90), and after C-1 probably not Gazave either.
- **What A8 does and does not establish.** "Its jumps, not its tau-law, made PH-2" is a hypothesis A8 is consistent with; A8 does not establish it.
- **Fix:**
  - Qualify the critic bullet "The mechanism the bracket needs does not occur".
  - For a rigorous version, evaluate E_B on the simulated TP-law tau-states in the C-1 rerun (post hoc). That bound is valid for the bracket's tau-law under the model's dynamics.

**C-6 MINOR: two statements are slightly wrong.**
- "L_X min is 0 in every reading at every s" is not exact: at 1e-2, Rd-F has L_X min 2.71e-57.
- "(post hoc comparison: >= 6,900x per cell)" is a cross-cell ratio: the minimum BRK (9.43, const1e4 standing) over the maximum U_B (0.00136, const1e4 hard). The per-cell minimum of bracket S\* / U_B at 1e-3 is 1.73e4 (Gazave standing).

**C-7 NOTE: memory.**
- Workers use `maxtasksperchild=1`, so per-cell RSS is per task, and the 5,658 MB for Nelson_standing_s0.001 is credible.
- The projection scales memory by n_kept, which is not that cell's driver.
- hostsmoke's "children peak RSS 0 MB" is an artefact: forkserver workers are not children of the main process (Looked wrong 7 confirmed).
- This is host safety only.

**C-8 NOTE: V-cond.**
- **Teeth.** The teeth come from setting 1 with D = 1 and a kept rise of at least 0.6, where TB fails almost by construction. That shows it detects L5b's C-1, not other bound defects such as C-1 here.
- **Depth.** V-cond probes tails of 0.0077 and above, while the bands use per-link tails of about 1e-8 and below. The deep tail rests on the algebra, which holds (see Integrity).
- **Label.** The printed label "PCB mean bound" is the E_B form (Looked wrong 5 confirmed).

**C-9 NOTE: mirror table (MA-31) and readings (MA-33).**
- The R-a and R-b moves are symmetric per label.
- Because R-a already holds `contradicted`, this check can only move R-a toward Day or leave it. That is structural, not a tilt.
- The C-field asymmetry is argued in s6, but its "R-c governs" ground is stale (Open 5). Nothing turns on it.
- Leaving the readings unranked is correct.

**Rulings on "Looked wrong":**
1. Confirmed: labels as computed, not credited.
2. Equivalent.
3. The score stands. Tally it as a miss of the audit's design (C-4).
4. As registered.
5. Confirmed.
6. See C-7.
7. Confirmed.
8. See C-4.

## 2. Day-side steelman

**D-1 MAJOR (C-1, Day's direction): every effect of the bound error cuts toward Day.** Once the 7,500 BP term is restored:
- Rd-S at 3e-3 is likely MIXED, not CRITIC.
- The law-free PCB likely excludes neither the const1e4 nor the Gazave PH-2 figure.
- Two superposed pushes, not three, likely suffice for const1e4 and Gazave.

"A bound valid under kept-sweep conditioning" is currently stated more strongly than the code delivers. Fix: as C-1, then restate the Day-side caveats with the corrected numbers.

**D-2 MAJOR (C-3): the "Day side miss" belongs to an audit construct that the model could not produce.** The prediction is the audit's steelman of PH-2, an audit figure, not Day's claim. The write-up says so, but "Both" still leads with "The Day clause missed outright". The law-free PCB shows the outcome was impossible at s <= 3e-3 (C-3). Fix: mark it unreachable in the model, keep it out of any Day tally, and drop "outright".

**D-3 MINOR: the PH-2 exclusion depends on the model.**
- **What "audit's own error" rests on:** the WF model's tau-state law (a founder Bernoulli(p) state, hard sweeps from one chromosome, the two-point law at standing onset) and independent sweeps.
- **What the law-free bound shows:** it excludes only Gravel and Nelson.
- **Fix:** word the record as "exceeds the model's count bound under the model's LD law (independent sweeps); a law-free bound excludes Gravel and Nelson only". Keep the existing sentence that Day's own statements are unaffected.

**D-4 MINOR: the Day-favourable sensitivity was dropped first, by an unregistered factor.**
- gy20 heads the drop order and never ran (C-2). Under s5, INCOMPLETE means no move, so no verdict is harmed. But L5c has not tested Day's 20-year generations, and L5b's gy20 evidence went with TB (L5b C-1).
- **Fix:** give the cause (C-2) in the Day bullet.

**D-5 NOTE: the two bands use different instruments.** DAY rests on a Monte Carlo lower limit, which can only miss events; CRITIC rests on an analytic bound. Each is conservative for its own side, and PCB makes the difference moot here (C-3).

**What the evidence costs Day (stated plainly):**
- E_X is 0 in all four hard cells at his s = 1e-3, and no simulated link moved >= 0.85 between dates (maximum 0.377 at s <= 3e-3).
- At 1e-3, every reading is CRITIC as computed. Rd-P is valid as printed, with margins of 75x (Rd-P-90) and 4.5e4x (Rd-P-fix). Rd-S survives any plausible C-1 factor.
- The law-free PCB excludes the Gravel and Nelson PH-2 figures for every tau-law (bracket / PCB 8.9e5 and 4e55, post hoc).
- The bracket's counts are not the model's counts at his s.

## 3. Critic-side steelman

**K-1 MAJOR (C-2): "nothing settled" at Day's own s is procedural, not evidential.**
- **The headline gives no cause.** "Nothing is settled at any s" leads the write-up.
- **The cause** is an unregistered ×3 factor and the audit's own drop order. Under the registered formula all 38 cells would have run.
- **The 1e-3 margins** under every reading: 75x (Rd-P-90, valid), 4.5e4x (Rd-P-fix, valid) and 740x (Rd-S, before a C-1 factor of about 10-30).
- **Like for like:** a DAY outcome blocked by the audit's own code would be flagged in the first sentence.
- **Fix:** add the cause and the 1e-3 margins to Result 1, labelling the margins post hoc.

**K-2 MINOR: the MIXED labels are bound looseness, but are filed as Day credit.**
- **Where:** the Day bullet says "at Q55's own threshold … s = 3e-3 is MIXED … they leave the question open".
- **Why that is looseness:** the explicit counts are 0 there, and at s = 0.05 the bound exceeds the explicit count 1.4e4-fold (post hoc).
- **Fix:** "the bound is too loose to certify a zero here; no simulated event; not evidence of events".

**K-3 MINOR: the law-free exclusions are missing.** For Gravel and Nelson, PH-2 exceeds PCB by 8.9e5 and 4e55 (post hoc). That exclusion holds under every tau-law, including the bracket's. A C-1 factor would have to exceed 8.9e5 to undo it. Fix: add it to the Critic side.

**K-4 MINOR (C-5):** the critics' rigorous route to "the jumps, not the tau-law, made PH-2" is E_B evaluated on the TP-law states. Ask for it in the rerun.

**K-5 NOTE: findings against the critics.**
- C-1 probably costs A2 and the Rd-S CRITIC at 3e-3.
- PCB does not exclude const1e4, and after C-1 probably not Gazave.
- The overlap scope ("independent sweeps") binds the critic labels too.
- Overlap also brings interference that lowers hitchhiking (L5b K-4). The write-up has this.

## Counts
- Correctness: 1 BLOCKER (C-1), 2 MAJOR (C-2, C-3), 3 MINOR (C-4 to C-6), 3 NOTE (C-7 to C-9).
- Day side: 2 MAJOR (D-1 = C-1; D-2 = C-3), 2 MINOR, 1 NOTE.
- Critic side: 1 MAJOR (K-1 = C-2), 3 MINOR, 1 NOTE.

**Wrong numbers (old -> right):**
- "L_X min is 0 in every reading at every s" -> 0, except Rd-F at 1e-2: 2.71e-57.
- "≥ 6,900x per cell" -> per-cell minimum 1.73e4. The 6,934 is a cross-cell ratio.
- Every U_B, PCB and PH-2 ratio is a one-date figure, understated by the omitted 7,500 BP term (C-1). Right values need the post hoc rerun.

**Verdict: changes requested.** No verdict value moves under any finding. The fix pass reruns the main cells post hoc with the two-date bound (C-1), states the cause of the drops (C-2) and the in-model unreachability of DAY (C-3), and rewords the PH-2 record until the recompute confirms it.
