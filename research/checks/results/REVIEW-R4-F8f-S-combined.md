# Combined review: R4-F8f-S (Arm S, soft selection at N = 1e4), D-40

Reviewer: one fresh reviewer agent, 2026-12-12. I did not author the registration, the run or the write-up. Brief `research/checks/briefs/F8f-S-review.md` (05dae54). Gap: owner.
Inputs: `results/R4-F8f-S.md` (9bca26b); registration `f8f_m604_scale_load.py` at c2a8853 (s0-s7, `s_cells`, `k0_soft`, `summarize_s`, `window_band`, `crossing`, `analyse_s`, `score`, `reach`); post hoc diffs c2a8853..943e7e8 and 943e7e8..3e0079b; raw `results/raw/f8f_S_*` as committed in 091cfb2; F8a S1/S2 rows from `raw/f8a_main.jsonl`. Arm L was read only for context (format, K8).
Method: a stdlib-only scratch re-implementation (own Kimura u, own Simpson integral for the DFE's E[u], own SE, window, band, SUM, CC and crossing rules). It does not import project code. One local process, 14 MB, under 1 s. A second scratch script runs four small post hoc reach runs through the registered engine `soft_map_run` (one process, 48 MB, 15 s per call; see K1). Every number labelled "post hoc" is mine. None is a registered quantity.

Severity counts: correctness 1 MAJOR, 4 MINOR, 5 NOTE; Day-side 1 MAJOR, 2 MINOR, 3 NOTE; critic-side 0 MAJOR, 3 MINOR, 3 NOTE. No BLOCKER.

## Part 1. Correctness (review-correctness)

### Integrity, recomputed
- md5s of the six raw files equal the collection block of `f8f_S_chain.host`. The c2a8853 script md5 `0ce68724…` matches the first host block, and `git show 943e7e8:…` md5 `b6b6c8fb…` matches the relaunch block. The c2a8853..943e7e8 diff on the script is the comment, `WALL_MAX_H_ARM` and the one comparison in `gate()`. 943e7e8..3e0079b changes only `WALL_MAX_H_ARM["L"]` and adds a comment.
- Order (UTC): c2a8853 15:13:28; host record 15:14:35; hostsmoke start 15:15:02 (l.2, -0700); smoke end about 16:27:29 (4347 s); 943e7e8 16:30:07; relaunch record 16:30:17; main start 16:30:44 (header `start` 1797006644.87); main end 07:59:34 on 12-12 (start + 55730 s). The main run used the 943e7e8 file. Its engines, bands, predictions and `score()` are those of c2a8853.
- 65 task lines, stage `main`, one host, each (label, rep) once. Each `rate` = n_fix / T_obs. T: S10 MU8 2525, S03 MU16 4179, all others at Tmin.

### Recompute (post hoc)
Every R_int, SE, R +- 2 SE, n_mid and n_seg in the write-up's results table matches mine to the printed precision. So do both windows' membership, all eight family bands (S-C under (a) and (b)), SUM-C (a) and (b), CC-C (max S10 n_mid 4692.4), the crossing (lo 2938.8, hi 4692.4, n_mid* 3526.25, X-same), SP day-band (0.4230 < 0.5, n_mid 323.2) and SN crit-band (0.9018). The DFE E[u] from my integral is 0.0196073, equal to `f8a.mean_u_dfe` at the printed precision (SD MU16 k0 0.3137). PS1-PS8 recomputed: 0.937 / 0.892; 8.09 / 8.35 / 7.93; 0.556 and X-same; 0.653 < 0.892 < 0.966; S-C and 0.823; 0.423 with 323; 0.9018; 3.90. All hit, as printed. DAY-S(a)/(b) miss and CRIT-S(a)/(b) hit, as printed. Every registered Arm S prediction is scored as registered, against the exact s4 wording. The smoke is not scored. Run disclosures check out: CPU 89.94 h, peak RSS 679 MB (SN), wall +4.2% on 14.85 h, n_seg/n_mid 3.89-4.33 (S10), F8a ratios 2.85-3.26, F8a interpolated crossing 3744.

### Rulings on "Looked wrong" 1-5
1. **Smoke prediction line:** presentation only. It is correctly unscored. See K4 for the code path behind its `DAY-S(b)=hit`.
2. **(b) reachability:** see K1. Score both as registered. The write-up's "same caveat, symmetrically" is wrong.
3. **"No result value seen":** unverifiable, and immaterial to any band. See K5 for the framing of the counterfactual.
4. **N comparison at fixed 2N U_b:** acceptable as stated. It is the axis the window is defined on.
5. **Comment timestamp:** already Arm L K8. Nothing new.

### Findings
**K1 MAJOR: the (b) reachability caveat is not symmetric, and MA-32 is not met in-run for the Day band under (b).** s5 REACHABILITY requires "each side's band must be reachable in each arm's metric". MA-32's remedy is "a registered pre-check or a stated in-run control". Under (b), neither the in-run control SP (n_seg 1472) nor the reach run S_day (n_seg 1020) lies in [230, 690]. The critic band under (b) needs no control, because it is the observed outcome (all four families S-C). So under (b) the test was not shown able to fail for Day, while the critic outcome is shown by the result itself. The asymmetry runs one way, against Day. It is the MA-32 pattern again, though weaker than F8a's hard arm, because the band exists on this engine. *Post hoc reviewer reach* (`soft_map_run`, M 1000, s 0.01, burn 700 + T 500, 2 reps, seeds `SeedSequence([4242, int(10 L), MU, rep])`; small N and short burn, indicative only):

| map | MU | R_int +- SE | R + 2 SE | n_mid | n_seg | (b) Day band |
|---|---|---|---|---|---|---|
| line1.5 | 16 | 0.707 +- 0.025 | 0.758 | 110 | 307 | no |
| line1.5 | 32 | 0.513 +- 0.005 | 0.522 | 194 | 570 | no (just) |
| line0.5 | 32 | 0.410 +- 0.035 | 0.480 | 139 | 484 | **yes** |
| line0.1 | 24 | 0.263 +- 0.027 | 0.318 | 76 | 336 | **yes** |

So the Day band under (b) is reachable on this engine, but only on maps of 0.5 M or less at M 1000, not on SP's 1.5 M map, and it was not shown at N = 1e4. *Fix (write-up):* (i) delete "same caveat, symmetrically". State that under (b) the critic band was observed and the Day band was not shown reachable in-run, and add the reach table above, labelled reviewer post hoc. (ii) Keep the tally as registered: DAY-S(b) miss, CRIT-S(b) hit. Mark both "(b): Day band shown reachable only post hoc, on maps ≤ 0.5 M at M 1000". (iii) Proposed 2 is licensed by s6 as worded, because the PS6 proviso is met. It must carry "low severity: MA-32 not met in-run under (b)" and be ranked below Proposed 1. The lead rules whether it is proposed at all (see the conflict between D1 and C1).

**K2 MINOR: wrong numbers in the N-comparison table and its echoes.** These are post hoc, recomputed from both raw files. MU128: change -0.010 -> **-0.009** (0.8209 -> 0.8115), z -1.1 -> **-1.2**. MU512: z -5.7 -> **-4.9**. MU1024: z -5.4 -> **-5.7**. "about 5.5 combined SE at MU 512-1024" (twice) -> **"4.9 and 5.7"**. Relative drop "0.6-3.2%" (three places, including the draft comment) -> **0.7-3.3%** (-0.66% to -3.26%). "at most 3%" (Settles; Who this helps, critics) -> **at most 3.3%**. The rows for MU 32 and 64 and the SP difference (-0.024) are right. *Fix:* replace them.

**K3 MINOR: the finish time is in the wrong time zone.** "finished 2026-12-12 00:59 UTC" -> **07:59 UTC (00:59 -0700)**. Start 16:30:44Z + 55730 s = 07:59:34Z, and the host's log stamps are -0700. The same error is in the 091cfb2 message and in the collection line of `f8f_S_chain.host`. Those are not the write-up's to edit. Note the error beside them as Arm L did for its own host note.

**K4 MINOR: the smoke flip has a code-path cause the write-up omits.** `window_band` treats an undefined SE (one replicate) as 0 for S-D, but requires a finite SE for S-C. So a one-rep smoke can print S-D and can never print S-C. Together with the non-steady state, this is why l.23 shows S-D under (b) for S10 (R 0.347 at n_seg 518) and S03 (R 0.000), and why l.43 shows `DAY-S(b)=hit`. `SP_day_band` does not do this (NaN fails its comparison), so the code is inconsistent with itself. Main is unaffected, since every cell has 3-4 reps. *Fix:* add one sentence to "Both / the audit's own errors": registered code, a Day-favourable asymmetry for single-rep cells, no effect on any scored band.

**K5 MINOR: the 943e7e8 counterfactual is not the registered alternative.** At drop level 3 the gate still projected 10.89 h > 5.0 h (l.47). So s7's registered path was not "the drop order applied in full". It was a further, unregistered lead shrink ("the lead shrinks the grid in a separate post hoc commit"). The write-up's counterfactual (bands and SUMs unchanged, crossing X-U, PS3 miss) is right for drop level 3, recomputed. But the real alternative left more room for discretion than the cap lift did. *Fix:* say so. Running every registered cell was the least discretionary option. That is why the unverifiable "no result value seen" (Looked wrong 3) does not matter for any band.

**K6 NOTE:** the smoke's s = 0.01 shortfall is plausibly what the write-up says. The conditional fixation time with the Euler term, 2(ln Ms + 0.577)/s ≈ 1176 generations, sits right at the 1200 burn. The explanation is asserted rather than shown, but it is not needed for any score.

**K7 NOTE: SD has a small non-steady-state bias.** With burn 3000, the classes with s ≲ 0.003 (conditional sojourn ≳ 3100 generations) are not yet at steady state. They carry about 3.7% of E[u], so SD's R_int is biased low by about 1-2% (post hoc estimate), in Day's direction. No band is affected: the lowest SD window value is 0.817.

**K8 NOTE: robustness to t-quantiles.** With t(0.975, df) in place of 2 (4.30 for 3 reps, 3.18 for 4), every window cell keeps S-C (lowest 0.636, S30 MU64), and SP keeps the Day band (0.428). PS7 would miss (0.849). PS7 is registered on 2 SE, so the hit stands, and its 0.002 margin is already disclosed.

**K9 NOTE: the proposed moves check against s6 and MA-31.** Moves 1, 3 and 4 are exactly what s6 licenses, with its stated provisos and scope. Move 2: see K1. The mirror moves are symmetric in the registration (SUM-D/SUM-C each with the other side's control proviso, CC-D/CC-C both at low severity, X-* no move). MA-33 is handled the same for both sides: (a), (b) and (c) give the same band, so the open owner question does not change Arm S's outcome. R1 in Proposed 1 is right: 3526 / 230 = 15.3x, with the bracket 12.8-20.4x.

**K10 NOTE:** the remaining descriptive numbers check out: n_mid / MU 8.7 -> 4.6 (S10), 7.6 -> 6.0 (S30), 7.5 -> 6.2 (SD); n_seg crossing 12128-20297; per-rep ranges 0.408-0.415 and 0.951-1.055; the S30 and SD MU32 n_mid both 220.8; F8a's (b) at MU 32, n_seg 761.

## Part 2. Day-side steelman (review-steelman)

Day's position at its strongest: interference among simultaneous sweeps is real, and his "active zone" names it. The audit's metric, threshold and window are its own, and under reading (b) it never showed it could have found him right.

**D1 MAJOR: (b) should not count as a test against Day yet.** This is the K1 fact, argued for the stronger remedy. MA-32 exists because four of six earlier checks had Day-side outcomes that could not be reached. The F8a precedent turned a critic band whose Day band was unreachable (hard H-C) into H-U with no move. Here, under (b), no registered control or pre-check put the Day band inside the n_seg window, and the only (b) Day band ever printed (the smoke) came from a code path that cannot print the critic band (K4). The reviewer's post hoc reach shows the band at M 1000 only, on maps 3-15x shorter than SP. *Fix:* report DAY-S(b) as "miss, reachability not shown in-run" in the tally. Count it separately from DAY-S(a), as the RD rule counts reading-dependent verdicts. Make Proposed 2 comment-only (no move) until a registered (b) control at N = 1e4 exists. *What this costs Day:* nothing in (a). The (a) test met ST-05 in-run, and the (b) outcome is far from his band (lowest R - 2 SE 0.860).

**D2 MINOR: the 0.5 threshold is the audit's operationalisation.** Q26 says variance falls "below the threshold required for effective selection". R_int is a selection-efficacy ratio, and 0.5 is the audit's falsifier (F2 l.32), fixed in advance for both sides. The B66 gloss says so, but the draft comment does not. A reader could take "contradicted" to mean "no interference near 230", whereas the (a) window shows R_int 0.65-0.99 (post hoc: at an unregistered 0.9 bar, S10 MU64, S30 MU64 and SD MU64 would all fall below). *Fix:* in the draft comment, say "no collapse to half the independent-sites throughput (R_int < 0.5, the audit's F2 l.32 falsifier)" and keep the "interference is real" sentence beside it. *What it costs Day:* his word is "hard limit". A 1-35% throughput loss in the (a) window is not a hard limit under any reading of those words, so this point changes the wording, not the band.

**D3 MINOR: the N effect is largest where the Day band lives, and the write-up gives no size for it.** SP (line1.5) fell from 0.443 to 0.419: -5.5% relative, about 6.9 combined SE (post hoc). That is about twice the largest S10 change. The write-up gives -0.024 with no SE or relative size. *Fix:* add both to the comparison table and to the Day-side bullet on short maps.

**D4 NOTE: credit balance.** The Day credits are as prominent as the critics' (four bullets against five, and the draft comment carries "interference is real and grows with load and s"). The s brackets help Day's mechanism (PS4, R 0.653 at s 0.03). But Day's own s is 0.01 (Z18167588 s6.1, quoted in s1), and at his s the window margin is widest. Larger s is the audit's bracket, not his number.

**D5 NOTE: what the evidence costs Day.** It is a model of his kind at roughly human N_e, on a map biased his way (one line, 22 added junctions of linkage), at his own s. It puts the throughput crossing at 12.8-20.4x his 230, and the count keeps rising with supply (CC-C). The N trend has his sign but is null inside the window (z -0.4, -0.6).

**D6 NOTE:** the SD bias (K7) runs in Day's direction and changes nothing. It gives him no credit.

## Part 3. Critic-side steelman (review-steelman)

The critics' position at its strongest: the registered falsifier is met with margin, under both count readings, at the N closest to human N_e, on a map that favours Day. The write-up hedges this more than it would hedge a Day outcome.

**C1 MINOR: Proposed 2 is licensed as worded and should stay a move.** s6 states the SUM-C proviso as "SP reached the Day band (PS6)", and s5 names SP as Arm S's Day-band control without restricting it to one reading. Both are met. The reviewer's reach (K1) shows that the (b) Day band exists on this engine. So the band was reachable in principle, and the gap is where the control was placed, not that the test was impossible (unlike F8a hard, where the identity pinned R_int to 1). *Fix:* keep Proposed 2 as a move at low severity, with K1's caveat. Do not make it comment-only. *Finding against the critics:* the reach shows the (b) Day band only on maps ≤ 0.5 M at M 1000. At N = 1e4 it is unshown.

**C2 MINOR: "Low severity of the soft outcome" conflates predictability with severity.** Severity (ST-05) asks whether the test could have failed. Under (a) it could, because the Day band was reached in-run on the same engine, N and supply. The audit's correct forecast from F8a reflects prior evidence, not a weak test. A like-for-like SUM-D outcome, with eight audit misses, would not have been called low severity. *Fix:* reword as "(a) met ST-05 in-run; the outcome was anticipated from F8a; the new information is N = 1e4, the s brackets and reading (b)". Keep "low severity" only for (b) (K1) and CC (registered).

**C3 MINOR: the Day credit on short maps omits the supply density.** "If sweeps are confined to short effective maps … the mechanism Day names operates" leaves out that SP puts the whole genome-wide supply (MU 64) on one 1.5 M group. That is 24.5x the per-Morgan density of the human-map cell, comparable to MU ≈ 1570 on 36.8 M, which is beyond the grid's crossing. The claim file's F8a comment already words this as "if the whole beneficial supply sat on that one group". *Fix:* use the same wording here.

**C4 NOTE: under a pipeline-capacity reading there is no plateau.** Post hoc and unregistered: absolute S10 throughput rises at every step, 0.156 -> 8.36 fixations per generation from MU 8 to MU 1024, with a local exponent of 0.57 at 512 -> 1024. If "hard limit on pipeline capacity" (F2#q1) is read as a ceiling on absolute throughput, the grid finds none. This is descriptive only, but the claim comment could list it beside reading (d).

**C5 NOTE: inside the window the N trend is null.** At MU 32 and 64 the N 1000 -> 1e4 change is z -0.4 and -0.6. The significant shifts (z -4.9, -5.7) are at MU 512-1024, 4-7x above the window's top. The Day-side bullet ("the sign is Day's") should say this.

**C6 NOTE: findings against the critics' own side.** F2#q2 (Good et al. 2017) describes long-term evolution experiments in asexual E. coli populations, where clonal interference is strong. That is my reading of the source; I did not re-fetch it. It supports "many simultaneous competing sweeps", not R_int ≥ 0.5 under recombination. The CRIT-S hit belongs to the audit's construction (B66 gloss), not to Good et al., and the claim comment must not credit the source with it. AR-17b727 is a relay (rule U). The run supports its direction (recombination raises R_int: SN 0.948 against SP 0.419), but R_int is below 1 in every human-map cell, so recombination does not restore independence.

## Conflict between the steelman sections
- **Proposed 2 ((b) move):** D1 says comment-only until a registered (b) control exists at N = 1e4. C1 says a move as worded, at low severity. The lead rules once in the fix-pass brief. My correctness position (K1) is that s6 licenses the move as worded and MA-32 is not met in-run, so whichever way the lead rules, the severity label and the caveat are required.
- **Severity wording:** C2 (reword "low severity" for (a)) and D2 (state the 0.5 threshold as the audit's) do not conflict. Both can be applied.

## Closing
Counts: correctness MAJOR 1 (K1), MINOR 4 (K2-K5), NOTE 5 (K6-K10); Day-side MAJOR 1 (D1), MINOR 2 (D2, D3), NOTE 3 (D4-D6); critic-side MINOR 3 (C1-C3), NOTE 3 (C4-C6). No BLOCKER.
Wrong numbers (old -> right): MU128 change -0.010 -> -0.009; MU128 z -1.1 -> -1.2; MU512 z -5.7 -> -4.9; MU1024 z -5.4 -> -5.7; "about 5.5 combined SE" -> "4.9 and 5.7"; "0.6-3.2%" -> "0.7-3.3%"; "at most 3%" -> "at most 3.3%"; finish "2026-12-12 00:59 UTC" -> "07:59 UTC (00:59 -0700)".
Verdict: every band, every prediction score and the crossing stand. Proposed 1 (SUM-C (a)), 3 (CC-C, low severity) and 4 (X-same, no move) are licensed by s6 and R1 as written. Proposed 2 is licensed as worded only with K1's caveat and severity, and the lead rules between D1 and C1. Fix pass: K1-K5, D1-D3, C1-C3.
