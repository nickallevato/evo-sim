# Combined review: R4-F8e (DFE-mean sensitivity of F8a's M-505 arm)

Reviewer: fresh reviewer agent, 2026-12-11; did no part of F8e. One file per D-40: correctness, then a Day-side and a critic-side steelman of equal depth, same labels (BLOCKER / MAJOR / MINOR / NOTE). Brief: `research/checks/briefs/F8e-review.md` (7e92c77). Gap: owner.

Inputs: `R4-F8e.md` (6a5e5cf); registration `f8e_m505_dfe.py` (33f744e); raw `f8e_*`; F8a registration `f8a_m505_m604.py` (s2 arm D, l.54, l.162). Block R reviewed only as a rule statement (brief); no F8a main number is used.

**Method.** Recomputed from `f8e_main.jsonl` with my own script (outside the repo, not importing the check script; own E[u] by midpoint integration, 400 000 points, plus the s_max point mass). All numbers marked *(review, post hoc)* are mine and are descriptive only: no band or verdict depends on them.

## Correctness

**Verified (no finding).** Every md5 in `f8e_chain.host` matches: the six raw files and the five code files. The only commit touching the script is 33f744e. 104 task lines, one header (`nproc 6, anchor True`), 26 cells x n = 4, reps 0-3, T and burn as in s2. E[u] = 0.0060252 / 0.0196269 / 0.0549573 (matches s2). Every rate, k0, R_int, exponent, SE and fold ratio in the write-up's tables reproduces to the printed digits. Decisive pair: a = 0.9659 +- 0.0021, 0.8682 +- 0.0050, 0.7186 +- 0.0068. d = 0.2473, se_d = 0.0071, d - 2 se_d = 0.2331, so E-C. PE4 |diff| = 0.1787, SE 0.0328. The per-replicate ranges, 16.02 CPU-h, 584 MB peak (line36.8 320 at 0.003), the gate line, the -17% / +11% and -50% / +57% shifts and the reachability lines all reproduce. Every hit and miss matches `score()` and the s3 wording. Quotes E7#q1, E7#q3 and Q134 re-grepped in `sources/raw/day/`: as the write-up says. GGR-37 matches `quotes-critics.md` l.906. The smoke a = 0.866 is at `f8a_hostsmoke.out` l.94.

**C-1 MAJOR. The E-C direction is attributed to linkage, but the in-run clonal controls show the same direction.** The write-up says "Interference falls as effects shrink on a recombining map, which is the linkage mechanism the audit steelmanned for the critics. The post hoc matched-k0 comparison shows it is not only fewer sweeps per generation" ("Who this helps", critic bullet 2). It also says "Recombination, not supply, sets the sublinearity" (PE7 bullet). Direction by mode, d = a(0.003) - a(0.03) *(review, post hoc)*:

| mode | 0.32 -> 32 | 3.2 -> 320 |
|---|---|---|
| line36.8 | 0.069 +- 0.013 | 0.247 +- 0.007 |
| line1.5 | 0.192 +- 0.018 | 0.271 +- 0.007 |
| clonal | 0.179 +- 0.033 | 0.169 +- 0.018 |

The direction appears with no recombination at all, at about 70% of the decisive d. The part that is specific to linkage (line36.8 d minus clonal d) is +0.078 +- 0.020 on the decisive pair and -0.110 +- 0.035 on the 0.32 -> 32 pair. The matched-k0 test points the same way clonally: R_int 0.119 against 0.049 (z = 7.9). So that test shows smaller effects interfere less *in every mode*, not a linkage effect. Also, at mean 0.03 line1.5 is below clonal on 3.2 -> 320 (0.531 against 0.634), which "recombination sets the sublinearity" does not cover. **Fix:** keep the registered score and s5's mechanical licence (E-C, CRIT-E2 hit). Reword the two bullets: "the direction appears in every mode, including clonal; linkage adds about +0.08 on the decisive pair and nothing on the 0.32 -> 32 pair". Drop "Recombination, not supply, sets the sublinearity", or replace it with "map length lowers a at fixed mean (PE7); the DFE mean moves a in every mode". Add the table above as post hoc.

**C-2 MINOR. Wrong number.** Matched k0, low end: "by about 1.4 combined SE". In fact (0.978 - 0.941) / sqrt(0.019^2 + 0.030^2) = **1.04**. Fix in place.

**C-3 MINOR. The smoke explanation is wrong for PE4 and PE6.** The write-up says these "differ from main because with one replicate there is no SE". Neither prediction uses an SE. The smoke PE6 missed on a point value: R_int(line36.8, 3.2, 0.003) = 0.830 (l.51). The smoke PE4 missed on the noisy clonal cell. Only CRIT-E2 (E-0) is driven by the missing SE. Also not disclosed: the smoke printed Day-band reachability `'m0.003': 'shown'` (l.75), from the same noisy clonal cell (R_int 2.075, 4 fixations), and main does not reproduce it. Fix: correct the sentence and add the smoke reachability line.

**C-4 MINOR. Unit mismatch.** "Mean 0.003 has M s = 6, which is more drift than Q44's N_e s = 10" compares 2N s with N_e s. Like for like: N s = 3 against 10, or 2N s = 6 against 20. The conclusion is unchanged. The registration s2 mixes the same units. Fix: state it like for like, and note that the anchor (N s = 10) is the cell matched to Q44.

**C-5 MINOR. PE4 hit, but its rationale failed.** PE4's stated reason was "without recombination ... the mean matters little". The clonal d (0.179) is larger than the line36.8 d on the same pair (0.069) (C-1). Fix: add to "the audit's own errors" next to the narrow-margin point.

**C-6 NOTE. Push-before-launch is confirmable ("Looked wrong" 3).** The local remote-tracking reflog records `33f744e refs/remotes/origin/research@{2026-12-10 23:53:42 -0700}: update by push`, which is 06:53:42 UTC, 8 s before the host record (06:53:50 UTC). This is the client's record, not a server log. Fix: cite it.

**C-7 NOTE.** "All four md5s checked": all eleven listed match. Wrong count, 4 -> 11.

**C-8 NOTE. R_int > 1 ("Looked wrong" 2).** k0 = MU x E[u] with u = (1-e^{-2s})/(1-e^{-2Ms}), the same as the code (`mean_u_dfe`, truncation `min(Exp, s_max)` in `wf_f2.sim` l.91-93). The three cells are 1.020 +- 0.029, 1.019 +- 0.023 and 1.004 +- 0.007, all within 1 SE. No issue. A one-line statement of the normalisation is enough.

**C-9 NOTE.** "R1 ... is triggered for the audit's own numbers": R1 is defined for an author's slip. Say "by the R1 25% yardstick" instead.

**C-10 NOTE. Block R as written is correct.** In `compare()`, R-ROBUST needs L3 == L8 and L30 == L8. F8e's L3 = A-C and L30 = A-M, so R-ROBUST cannot occur, and the three mappings stated follow from the code. The `|z| >= 2.5` fallback re-scores all predictions, but only PE5 depends on a(0.01). That is consistent with the write-up.

## Day-side steelman

**D-1 MAJOR. The prediction table and the tally "Day 0/2" carry neither qualifier the write-up itself finds.** (a) **DAY-E2** encodes reading R1 (cross-DFE) of Q134. The held text (`zenodo-23003785.txt` l.274-280) is plainly temporal: "The early phase captures large-effect beneficial mutations ... As those are exhausted ... the first 10,000 generations produce 12.6 fixations ... the last 10,000 produce 8.6". The cross-DFE use comes from the audit's own note in `quotes-day.md` l.959, not from Day. Under RD, R2 is the most defensible reading, and under R2 F8e does not test the statement. (b) **DAY-E1**: ST-05 reachability failed at the scored mean. No clonal or line1.5 pair reaches a <= 0.65 at 0.003 (lowest 0.731). So at this N and mean the engine produces no LTEE-like regime in any mode, and the miss says nothing about transfer to recombining genomes. Both points are in "Who this helps" and "Readings", but not in the scored table, which is what gets copied downstream. **Fix:** keep both scores as registered (changing them would be post hoc). Add to the rows: DAY-E1 "miss; Day band not reached in any mode at this mean (reachability not met)"; DAY-E2 "miss under reading R1 only; R2 (most defensible) not tested". Tally: "Day 0/2 (both qualified)". The ruling on "Looked wrong" 1: the miss keeps its registered score but not its registered weight as transfer evidence.

**D-2 MINOR. The Day-matched cell is not credited.** The cell that matches Day's own scaled selection is the anchor (N s = 10 = Q44's N_e s). It gives A-M, 0.868 +- 0.005 (54.5x), not A-C. The critic band is reached only at the mean with more drift than Day's case (C-4). Fix: add this to "Who this helps", Day side.

**D-3 MINOR. The GGR-37 credit rests on a model input.** Per-mutation fixation probability depends on s by construction (Kimura u(s) in the engine and in k0), so "borne out" is not a test outcome. That "the supply exponent depends on the DFE" is the audit's finding, not GGR-37's claim. Fix: "consistent with" GGR-37, and say the per-mutation dependence is a model assumption.

**D-4 MINOR. The qualifier is applied to one side only.** The write-up hedges DAY-E1's miss as "weak evidence" because the 0.003 regime is not LTEE-like. The same fact limits CRIT-E1 as transfer evidence: at 0.003 even clonal gives A-M (0.804), so part of the near-linearity is the regime, not recombination (C-1). Fix: put the same qualifier on CRIT-E1's credit bullet.

**D-5 NOTE. What it costs Day.** R1 of Q134 fails in every mode, including the clonal, LTEE-like one (clonal d = 0.169 +- 0.018, about 9 se) *(review, post hoc)*. So if R1 were Day's meaning, it fails without any linkage argument. What Day keeps: a < 1 in every cell (E7#q3, qualitative); Day's band reached at 0.03 (line1.5 0.531, clonal 0.552 / 0.634); the audit's own exponent moves 27x -> 85x on an unsourced input.

## Critic-side steelman

**K-1 MINOR. One A-C result in the critics' favour is not reported.** On the lower-supply pair 0.32 -> 32 the 36.8 M line is A-C resolved at *both* bracket means: 0.992 +- 0.012 and 0.924 +- 0.007 (0.924 - 2 x 0.0067 = 0.911 >= 0.90). Only the high-supply decisive pair (F8a's choice) drops to A-M at 0.03. The anchor was not run on that pair, so this is not a Block R statement. Fix: one line in "Who this helps", critic side, labelled secondary pair.

**K-2 MINOR. The Day bullet "reachable in a *recombining* model" needs its map.** The cell is line1.5, a 1.5 M map, about 25x shorter than the 36.8 M map the check calls human. In that pair it is *more* sublinear than clonal (0.531 against 0.634), so it is not evidence that recombination fails to rescue throughput. On the 36.8 M map no cell at either mean reaches a <= 0.65 (lowest 0.719). Fix: name the map and add the 36.8 M fact.

**K-3 MINOR. Do not discount DAY-E1 after the result.** The registrant chose the 0.003 mean as the scored arm and asserted reachability in s4. Narrowing DAY-E1 after seeing the result is the post hoc move the process forbids. Fix: consistent with D-1. The score stands, and the qualifier is stated once and applied to CRIT-E1 too (D-4), not only to Day's miss.

**K-4 NOTE. What it costs the critics.** E-C is not a linkage effect in this run (C-1). CRIT-E2 is the audit's steelman, not a quoted critic claim ("Looked wrong" 4: agreed, credit the audit's steelman). The A-C result at 0.003 sits at N s = 3, below Day's 10. The Day-matched anchor is A-M.

**K-5 NOTE. A fidelity point that needs no simulation.** The M-505 critic summary cites R4-F2-A (free recombination, a = 1.00). F8e's 36.8 M line at 0.003, 0.32 -> 32, gives 0.992 +- 0.012, consistent with it.

## Rulings on "Looked wrong"
1. DAY-E1 keeps its registered score. Its weight as transfer evidence is qualified, the same as CRIT-E1's (D-1, D-4, K-3).
2. R_int > 1: no issue (C-8).
3. The push came before the launch (C-6).
4. CRIT-E2 credit goes to the audit's steelman (K-4).

## Counts
| section | BLOCKER | MAJOR | MINOR | NOTE |
|---|---|---|---|---|
| Correctness | 0 | 1 | 4 | 5 |
| Day side | 0 | 1 | 3 | 1 |
| Critic side | 0 | 0 | 3 | 2 |
| **Total** | 0 | 2 | 10 | 8 |

Wrong numbers (old -> right): matched-k0 low-end gap "about 1.4 combined SE" -> 1.04; "all four md5s" -> all eleven. No table value, score or band is wrong.
