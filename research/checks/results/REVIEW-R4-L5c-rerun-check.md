# REVIEW R4-L5c rerun: D-54 check of the post hoc two-date rerun (combined, D-40)

Reviewer: a fresh reviewer instance, 2026-12-12. It did not write the registration, the fix, the run, the write-up or the first review. Brief: `research/checks/briefs/L5c-rerun-check.md` (9802c19).

Inputs:
- the first review `REVIEW-R4-L5c-combined.md` (3103a15);
- the fix dc15167 (`l5c_ph2_stage2.py` s9, `run_cell`, `v_cond2_setting`);
- the rerun outputs 08a22bf (`raw/l5c_fix_analysis.txt`, `raw/l5c_fix/*.json`, `raw/l5c_fix.host`);
- the registered outputs `raw/l5c/*.json`;
- `R4-L5c.md` through 0aa31b7;
- claim C, rows R-a and R-b, and R4-L5 s9a.

Severity labels: BLOCKER / MAJOR / MINOR / NOTE. **All reviewer numbers are post hoc.** Scratch scripts were kept outside the repo and run with `research/.venv/bin/python -I`:
- (R1) a re-implementation of `lim`, `rv` and `band` over the 38 rerun jsons: every reading, ci99, gy20, PH-2, PCB, per-cell looseness, and monotonicity in s. One process, 13 MB, 7 s, local.
- (R2) a key-by-key diff of the 25 registered jsons against the rerun jsons (V-repro). Local, under 1 s.
- (R3) V-cond2 at the registered full sizes (R1 = 200,000, R2 = 100,000). It used the dc15167 code unchanged (md5 dad43298…, the same as `l5c_fix.host`) and the repo's parents. It ran on **builder**, took 8.3 s and peaked at 618 MB. The scratch directory was then removed, and nothing was committed from the host.

## 1. Correctness

### Integrity (checked)
- **md5s.** All 42 entries in `l5c_fix.host` match the local files (`md5sum -c`). The script md5 on the host is dad4329808e9…, which is the dc15167 blob.
- **Commit order.** The rerun was launched at 19:10:59 UTC, after dc15167 (12:09:47 -0700 = 19:09:47 UTC). The extension (plan 5650e2c) was aborted at 19:10:50 UTC with 1 of 13 cells done, and its output is unused.
- **Reproduction.** (R1) reproduces every value the analysis prints:
  - every band and its U_B max (0.02746, 2.209e-5, 0.01335 at 1e-3; 0.9873, 0.2071, 2.218 at 3e-3; 1.935e4, 1.287e4, 6.215e4 at 1e-2);
  - the ci99 and gy20 labels, k\* (2, 2, 1), and V-pos (635.6; 1.359e4);
  - the four PH-2 ratios (3,372; 3.409e10; 1,865; 5.913e47) and the B10 minimum ratio (8.897e11);
  - PCB (14.13; 8.522e-4; 39.66; 1.502e-38) and bracket/PCB (0.101; 3.69e3; 0.0419; 1.65e39).
- **V-repro holds.** (R2) found 0 differences in the 25 cells, over:
  - all of `checks`, `focal_S`, `focal_P`, `bracket`, `mech` and `overlap`;
  - every `hh` key except B1-B10;
  - every meta key except `secs` and `rss_mb`;
  - the P-form `pcb` keys.

  `pcb_1date` equals the registered `pcb` for all three candidates. So the rerun is the reviewed computation with only the bound changed.

### Is the two-date bound a valid upper bound for kept-sweep counts? Yes (derived)
1. **Dynamics.** With y1' = y1 - r(1 - xs)D + eps1 and y0' = y0 + r xs D + eps0, telescoping f_T = x_T y1_T + (1 - x_T) y0_T gives exactly f_T - f_tau = (x_T - x_tau) D_tau + M + r sum_t (y0_t - y1_t)(x_T - xs_t), with M = sum_t [x_T eps1_t + (1 - x_T) eps0_t]. The selection-and-recombination algebra also checks: the update is f' = f + (x' - x)D - r(x' - xs)D + noise.
2. **The tail inequality.** Given the whole focal path, the eps terms are conditionally centred. Each is an average of n' Bernoullis (proxy 1/(4n')), and the weights x_T are fixed by the path. The kept condition depends on the focal path only, so it changes nothing here. Hence P(f_T >= f_tau + A_tau + z) <= exp(-z^2 / 2Vc_tau) for each tau, and E[M(f_T) | F_tau] <= G_tau(f_tau + A_tau).
3. **Pooling (the C-1 point).** Bin(n7, f7) + Bin(n6, f6) stochastically dominates Bin(n7 + n6, min(f7, f6)). So the pooled Neolithic tail is <= N(min(f7, f6)) <= N(f7) + N(f6) for each draw. Then E[Npool M(f_T)] <= E[N(f7) G_7] + E[N(f6) G_6], for each allele and averaged over draws. `build_tab` stores the draw-joint E_draws[N(u) G(v)] (Nt[m, u] G[V, m, w]), so averaging per draw is legitimate.
4. **Grid rounding is conservative.** N is taken at the grid point below u (N decreasing). G is taken at the grid point at or above u + A, and V is rounded up by `searchsorted` (left) on VG.
5. **PCB.** PCB takes a sup over the state at each date with |D| <= 1, so it is valid for any tau-state law.

The fix (dc15167 l.818-827 and l.933-945) implements exactly this.

### Findings

**C-1 MAJOR: the s mapping. The settled CRITIC is not at Q44's s, and "Day's own s_Day = 5e-4" is wrong.**
- **What the rerun settles.** It settles CRITIC at s_L5 = 1e-3, which is s_Day = 5e-4. Q44's s = 0.001 is s_Day, so in the model's units it is s_L5 = 2e-3 (R4-L5 s9a; claim C row R-a reads "0.002 / 0.001"). That value is **not in the grid**.
- **The registration predates s9a.** Its "Row R-a (s = 1e-3)" (docstring s6; a8ce294 at 09:29, s9a at 12:56) labels the grid point s_L5 = 1e-3 as Q44's value, under the convention since withdrawn.
- **Wrong text in the write-up.** "Who this helps (post hoc), Critics" says "at Day's own s_Day = 5e-4". Day never gives 5e-4. Line 8 quotes PH-2 as "at Day's own Q44 value s = 1e-3"; that 1e-3 is in L5 units.
- **What does hold.** PH-2 itself was computed at s_L5 = 1e-3, so it is tested like-for-like.
- **Fix:**
  - Replace the phrase with "at s_L5 = 1e-3 (s_Day 5e-4, half of Q44's value)".
  - Add an s9a note to the PH-2 quote.
  - State that Q44's own s (s_L5 = 2e-3) lies between a settled CRITIC (1e-3) and an unsettled s (3e-3). U_B rises with s in every main cell and reading on this grid (R1: 0 non-monotone cells). That is descriptive, not a settlement.

**C-2 MAJOR: superseded results stand uncorrected in the most prominent places.**
- **What stands.** "Result in brief" and the body still give the registered run's one-date results with no pointer to the post hoc section:
  - "Nothing is settled at any s";
  - "V-pos FAILED";
  - "gy20 NOT RUN";
  - "PH-2 … EXCLUDED … by 8.7e4x … 1.1e62x";
  - "bracket / PCB = 0.90";
  - "U_B max 0.001355";
  - the critic bullet "The mechanism the bracket needs does not occur". C-5's resolution says this "should read" otherwise, but it is unedited.
- **Why it matters.** The one-date U_B and PCB are not bounds (C-1 of the first review). The fix-pass skill corrects numbers in place, and a reader of the first screen gets invalid figures.
- **Fix:** add a dated post hoc banner under the title and at the head of "Result in brief". It should give each superseded figure old -> new (list at the end) and say that registered text and scores are kept for the record. Also make C-5's edit to the critic bullet.

**C-3 MINOR: "at 3e-3 the readings now disagree" (C-1 resolution) and "unsettled 3e-3" (D-1) misattribute.**
- The readings already disagreed in the registered run: Rd-P-90 was MIXED at 2.218, an unchanged value.
- What the two-date term did at 3e-3 is make Rd-S SENSITIVE. It went from 0.1617 to 0.9873, which is CRITIC by 1.3%, and MIXED under ci99 (1.055) and gy20 (7.261).
- The rerun table's "unsettled (readings disagree)" omits this second ground.
- **Fix:** "3e-3: readings disagree (as before) and Rd-S is now SENSITIVE".

**C-4 MINOR: "MIXED at 1e-2 is bound looseness, not evidence of events" is half established, and one number is stale.**
- **"Not evidence of events" is right.** E_X <= 4.4e-28 in every main cell, and the largest move is 0.46.
- **"Bound looseness" is not shown.** The explicit count's upper side is unreliable by the registration's own terms (s3).
  - A cell simulates 3.6e5 to 6.5e5 links. A per-link rate near the CRITIC threshold (2e-8 to 8e-8 per link, registration s4) would usually produce no simulated event.
  - So E_X cannot tell 0 from a count near 1 at 1e-2.
  - The bound's measured looseness where events exist (s = 0.05) is about 3e4. That is the same order as U_B at 1e-2 (706 to 1.9e4).
  - MIXED here means "this instrument cannot decide", in both directions.
- **Stale number.** "about 1.4e4-fold at s = 0.05" is the one-date figure. With the two-date bound it is 3.1e4 (S\* E_B 2.94e7 / S\* E_X 954.9), and 8.6e3 to 3.7e4 per candidate.
- **Fix:** "MIXED: neither band can be certified; no simulated event; the bound exceeds the explicit count about 3e4-fold where events exist (s = 0.05)".

**C-5 MINOR: V-cond2 at full size is not in the record. The reviewer ran it: PASS.**
- **Why it is missing.** The rerun had no gate, so `v_cond()` (gate stage, l.1600) never ran with V-cond2. The only record is the localsmoke result in the dc15167 message.
- **The other gate validations.** Their code is unchanged, and V-repro confirms identical non-bound values, so the registered gate results carry over. "Gate passed" (s6 settled condition) therefore holds by carry-over plus (R3).
- **(R3) results, post hoc:**

| Setting | Kept | Pooled | Two-date bound (diff, 3 SE) | One-date bound (diff, 3 SE) | Verdict |
|---|---|---|---|---|---|
| 0 | 540 | 0.1635 | 1.106 (diff -0.943) | 0.1061 (diff +0.0573, 3 SE 0.0399) | one-date **exceeded**: teeth ok |
| 1 | 32,770 | 7.54e-4 | 0.2039 | not stated | two-date held |
| 2 | 556 | 0.01012 | 0.695 | not stated | two-date held |

  The teeth margin is modest (1.4 times 3 SE). The bound's validity rests on the derivation above, not on V-cond2.
- **Fix:** cite these lines in the rerun section.

**C-6 MINOR: post hoc rescoring is not separated from registered scores.**
- The rerun bullet "A1-A9 hit" includes A6. s9 listed only A2, A7, A9, A10, the critic clause, PH-2 and V-order for re-scoring. A6 is now a hit only because s = 0.1 ran post hoc.
- **Fix:** "registered scores stand (A6 MISS, A10 MISS, both sides MISS); post hoc re-scores: A2 hit (Rd-S 0.987 at 3e-3, margin 1.3%), A6 hit, A7 hit (min 1,865), A9 hit, A10 MISS (k\* 2)".

**C-7 NOTE: importance shares.**
- The sweep sample keeps the one-date shares, but the 7,500 BP term now dominates E_B. E_B two-date / one-date (v62 Z50) is 4.9 to 5.5e3 outside Nelson (99 in Gazave) and up to 3.5e17 in Nelson.
- Hansen-Hurwitz stays unbiased (the defensive half gives q_j >= 0.5 / n_kept), but heavy tails could hide.
- In the cells that set the labels, the visible spread is small: Gazave hard 1e-3 has se/est 0.14 and p95/est 1.26; Gazave standing 3e-3 has 0.15 and 1.23.
- The 1e-3 margins are 36x (Rd-S), 4.5e4x (Rd-P-fix) and 75x (Rd-P-90) in the main set, and 7.1x, 800x and 4.9x under gy20. They are robust to that spread. The 3e-3 Rd-S CRITIC is not, and it is SENSITIVE anyway.

**C-8 NOTE: s9's V-repro of the 13 extension cells is moot** (aborted, unused). Say so in one line.

**C-9 NOTE: C-3 / MA-32 handling is correct.**
- The PCB values are verified: Gravel hard 0.0326 and Nelson hard 4.89e-18 at 1e-3; Nelson hard 6.7e-7 at 3e-3.
- The Day prediction is a conjunction over all four hard cells, so it is unreachable as a whole and is not tallied.
- The critic miss (Rd-P-90 MIXED at 3e-3) stands: CRITIC was not shown unreachable there.

**C-10 NOTE: open items.**
- **C-5 / K-4.** E_B on the TP-law states is still not computed. It does not bear on the registered PH-2 placement, which uses U_B. It decides only whether const1e4 and Gazave are excluded even when the bracket's tau-law is granted.
- **C-7 to C-9 and K-5.** These are engaged only by "noted". Nothing in them changes with the rerun, except that K-5's predictions came true: A2's Rd-S margin is thin, PCB no longer excludes Gazave, and k\* fell to 2.

## 2. Day-side steelman

**D-1 MAJOR (= C-1): R-a is not settled at Day's s.**
- Q44's s is s_L5 = 2e-3, and the grid has no cell there.
- "Settled CRITIC" belongs to a value half of Day's, and calling it "Day's own" puts a number in Day's mouth.
- The neighbour above (3e-3) is unsettled, and its Rd-P-90 reading (the closest to Q55's "<10% … to fixed (>90%)" wording, and robust under ci99 and gy20) is MIXED.
- **Fix:** R-a's comment must not say "settled by R4 L5c".

**D-2 MAJOR: under the registered mirror, R-b keeps `contradicted` only because 3e-3 is unsettled.**
- Registration s6: "all three settled with different labels -> `contested`".
- 1e-3 is CRITIC and 1e-2 is MIXED. So **any** settlement at 3e-3, CRITIC or MIXED, would move R-b to `contested` (scoped).
- Under RD the robust readings at 3e-3 are Rd-P-fix CRITIC and Rd-P-90 MIXED. Either one, if ruled to govern, gives `contested`.
- The write-up's "R-b no move" is correct, but it does not say this.
- The post hoc relabel "MIXED = bound looseness" (C-4) would discount the one settled label that points to `contested`. The registration gives MIXED that consequence, and the relabel is not established.
- **Fix:** state both facts in the rerun section and in the R-b proposal.

**D-3 MINOR: the overlap scope is substantive, not a footnote.**
- k\* fell from 3 to 2 with the corrected bound: two superposed same-sign pushes already take U_B above 1 at 1e-3.
- The audit's own k_tight is 34.9 (Nelson hard), 17 times k\*.
- **Fix:** "settled CRITIC" must carry "independent sweeps" in the same sentence wherever it is shown (B-R21 style).

**D-4 MINOR: the PH-2 exclusion of const1e4 and Gazave rests on the model's tau-state law.**
- A law-free bound leaves them open: bracket/PCB is 0.101 and 0.042.
- The route that could close or confirm this (E_B on TP-law states, K-4) was asked for and not run.
- D-3's wording is fair. Keep "under the model's LD law" attached wherever "all four EXCLUDED" appears.

**D-5 NOTE: what the evidence costs Day.**
- Under every tau-state law, the model's window dynamics cannot give DAY in Gravel hard or Nelson hard at s_L5 <= 3e-3 (PCB < 3).
- The explicit count saw no event in any weak-s cell.
- At s_L5 = 1e-3 every reading, ci99 and gy20 is CRITIC.
- PH-2 was the audit's construct, so its exclusion does not touch Day's statements.

## 3. Critic-side steelman

**K-1 MAJOR (= C-2): the headline still says "Nothing is settled".**
- Post hoc, s_L5 = 1e-3 is settled CRITIC under every reading, ci99 and gy20, with the margins in C-7. Gravel and Nelson's PH-2 figures are excluded by a law-free bound (3.7e3; 1.6e39).
- Like-for-like: a settled DAY would lead the write-up.
- **Fix:** put the post hoc banner first (C-2).

**K-2 MINOR: the bracket around Q44 favours CRITIC descriptively.**
- At s_L5 = 2e-3, U_B is monotone in s in all 8 main cells and every reading (R1).
- 1e-3 is CRITIC with margins of 36x or more, and at 3e-3 two of three readings are CRITIC under ci95.
- This is not a settlement (D-1), but it should be stated next to D-1, so that "not settled at Q44" is not read as evidence for Day.

**K-3 MINOR: MIXED as instrument failure.**
- Rd-P-90 MIXED at 3e-3 (2.22) and MIXED at 1e-2 come from a bound loose by about 3e4 where events exist. The explicit count sees nothing there.
- s6 maps MIXED to `contested`, which turns an undecided instrument into a verdict value. That is a design choice the critics can contest, as the Day side can contest the one-sided use of E_X.
- The lead should rule on it once, in the R-b decision.

**K-4 NOTE: findings against the critics.**
- The critic-side prediction misses (reachable).
- A2 hits by 1.3%.
- PCB no longer excludes Gazave.
- Every CRITIC label is scoped "independent sweeps".

## Recommended field outcomes (the lead rules)
- **R-a: value `contradicted` (scoped), unchanged.** The comment should not say "settled by R4 L5c". Suggested: "L5c (post hoc rerun) settles CRITIC at s_L5 = 1e-3 (s_Day 5e-4) under every reading, independent sweeps; Q44's s_L5 = 2e-3 is not in the grid; 3e-3 is unsettled". Settling R-a needs a registered cell set at s_L5 = 2e-3.
- **R-b: value `contradicted` (scoped), unchanged; no move** (registered: 3e-3 is unsettled). Record with it that any settlement at 3e-3 would give `contested` under s6 (D-2), and that MIXED here is an undecided instrument (C-4, K-3).
- **PH-2: "Both / the audit's own errors" (the registered rule, which uses U_B, governs).** Use D-3's wording: excluded under the model's LD law (independent sweeps), and by a law-free bound for Gravel and Nelson only. Correct its s to s_L5 = 1e-3 (s_Day 5e-4). PCB does not govern: no move rests on it (s3).
- C, C1, C1a: no move.

## Counts
- Correctness: 0 BLOCKER, 2 MAJOR (C-1, C-2), 4 MINOR (C-3 to C-6), 4 NOTE (C-7 to C-10).
- Day side: 2 MAJOR (D-1 = C-1, D-2), 2 MINOR, 1 NOTE.
- Critic side: 1 MAJOR (K-1 = C-2), 2 MINOR, 1 NOTE.

## Wrong or superseded numbers (old -> right)

| Where | Old | Right |
|---|---|---|
| Who this helps (post hoc) | "Day's own s_Day = 5e-4" | s_L5 1e-3 = s_Day 5e-4; Q44 = s_Day 1e-3 = s_L5 2e-3 |
| Rerun bullet, MIXED | "about 1.4e4-fold" at s = 0.05 | 3.1e4 (two-date; 8.6e3 to 3.7e4 per candidate) |
| Result in brief 1 | "Nothing is settled at any s", "V-pos FAILED" | 1e-3 settled CRITIC; V-pos PASS (post hoc) |
| Result in brief 3 | Rd-S U_B max 0.001355 (1e-3), 0.1617 (3e-3) and 1551 (1e-2); Rd-S at 3e-3 not shown SENSITIVE | 0.02746, 0.9873 (SENSITIVE) and 1.935e4 |
| Result in brief 4 | PH-2 ratios 8.7e4 / 4.1e12 / 1.8e5 / 1.1e62; B10 min 4.9e16 | 3,372 / 3.409e10 / 1,865 / 5.913e47; 8.897e11 |
| Result in brief 4 | "bracket / PCB = 0.90" (const1e4 only not excluded) | 0.101 (const1e4) and 0.042 (Gazave) |
| C-1 resolution, D-1 | 3e-3 "now disagree" / "unsettled" by C-1 | it already disagreed; C-1 made Rd-S SENSITIVE |
| Rerun "Predictions" | "A1-A9 hit" | registered: A6 MISS; post hoc: A6 hit |

**Verdict: changes requested (wording and record only).** No number that sets a label is wrong. No finding moves a verdict value.
