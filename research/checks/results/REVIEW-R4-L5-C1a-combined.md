# Combined review: R4-L5-C1a (random-SNP comparator for C1a's sign, reading (iv))

Reviewer: fresh reviewer agent (Opus), no part in the design, run, write-up or lead rulings. One combined review per D-40: a correctness section and a Day-side and a critic-side steelman section of equal depth, with the same severity labels. Written 2026-12-10 (local) against `research` at c02cbc3.

Inputs read: the registration docstring and `analyse()` in `research/checks/l5_c1a_randsnp.py` (unchanged since 1c6e983, md5 592baec7 = `l5c1a.host`); the brief with LC-R1..LC-R5 `research/checks/briefs/L5-C1a-analyst.md` (24b4e18, committed before the run); the lead ruling `briefs/L5-C1a-lead-ruling-iv.md`; `R4-L5-C1a.md`; `raw/l5c1a_analysis.txt`, `raw/l5c1a.host`, `raw/l5c1a.out`, the 90 task JSONs; and the 84 local npz arrays (main checkout, uncommitted). The combined npz md5 in `l5c1a.host` (1c283be0..., `md5sum *.npz | md5sum` inside `l5c1a/`) reproduces, so the arrays I read are the run's arrays. Source context: `sources/raw/day/zenodo-18525185.txt` lines 260-263 (not committed).

**All reviewer numbers below are post hoc.** They come from two throwaway scripts in the session scratchpad (not committed; one process, about 300 MB, under 1 min each). Both re-implement S\*, the cells, the labels, the points and the bands from the JSONs and npz without calling `analyse()`.

## Verdict

**Accept after a fix pass. 0 BLOCKER, 0 MAJOR, 12 MINOR, 7 NOTE.**

Every registered number, label, point and band I recomputed matches the printed output exactly. That covers all seven scans (main, (a)-(e), Rd-2), V-iw, V-rep (spot check), A1-A10, the T1 rows, the decomposition, the neutral arm and the cost. The calls CRITIC, SENSITIVE, V-iw FAIL and "escalation does not fire" are what the registration licenses, and they survive a change of bootstrap seed. The MINOR findings are wording, scope or balance fixes. None moves a call.

## 1. Correctness

### What was recomputed and matches (no finding)

| Item | Recomputed (post hoc) | Write-up |
|---|---|---|
| Main band | 23 informative 25-y cells, all DOWN; E_num, E_den, rho and CI identical to 4 s.f. in every cell; 6 points DOWN; CRITIC | same |
| (a) D3 | MIXED: hard s=0.1 const1e4/Gazave/Nelson UNRESOLVED (rho 0.8451/0.8389/0.8243, CI_hi < 1) | same |
| (b) gy20 | CRITIC, medians 0.094-0.743 | same |
| (c) R+ | CRITIC; hard 0.05 cells 0.2305-0.3629, hard 0.1 cells 0.5417-0.5969 | same |
| (d) SFS-tail | MIXED: hard 0.1 two FLAT, two UNRESOLVED; standing 0.05 Nelson UNRESOLVED (CI_hi 1.006) | same |
| (e) two-point | MIXED: UP at hard s=0.001 and 0.003 (rho 2.24-2.56), all other points DOWN | same |
| Rd-2 | MIXED: UP at s=0.03 in both modes (1.351-1.538, CI_lo > 1.3) | same |
| SENSITIVE | `gov in (DAY, CRITIC) and any(sens != gov)`, which is the registered rule (s5) | same |
| V-iw | 6/6 neutral ok; 12/16 sweep ok; standing 0.05: 1.379, 0.787, 0.504, 1.462 | same |
| V-iw split | E_hh comparator/L5 1.73, 0.63, 0.24, 1.81; focal within 1%; L5-numerator rho 0.289, 0.456, 0.432, 0.377 (0.29-0.72 over s >= 0.05) | same |
| V-rep | spot check of 3 tasks (270 sums plus n_wc) against `raw/l5/`: max relative difference 0 | PASS |
| A1-A8, A10 | every value and every hit/miss call as tabled (A6 per cell 0.994/1.036/1.014/0.972; x43.1-x6150; A7 0.823-0.842) | same |
| PH-1 table | every range reproduces (formula, tp v62, tp v66, all rows) | same |
| Reading (ii) | factor cR/uniform = 1/sum_seg_w = 252.4; 54.9-182.5; 53.1-96.8; 8.3 | same |
| Decomposition | s >= 0.05: first factor 0.646-1.38, second 0.337-0.718; A2 basis 0.766-1.13 | same |
| Run integrity | registration 1c6e983 and LC ruling 24b4e18 both precede the launch (05:04:54 UTC 2026-12-11); md5s of the script, modules and depth table in `.host` equal the committed files; launch record 50344a4 committed at 05:07:03 UTC, 2 min after the start (disclosed); analysis md5 40f12207 matches | same |

**SENSITIVE is robust, and not only by the printed intervals.** In (a) and (d) the hard s = 0.1 cells leave DOWN because their point estimate exceeds 0.8 (D3 0.824-0.845; SFS 0.830-0.926). The seed cannot change that. Either sensitivity alone makes the band SENSITIVE, so the (e) questions below cannot affect it.

### Findings

**C1 MINOR: A9's scope is misstated. T1 is printed at every s, and A9 is a full hit.**
- `analyse()` (lines 971-978) prints T1 for every sweep task, and `l5c1a_analysis.txt` lines 553-636 carry all 84.
- Hard mode: D2/R is 0.053-0.70 at s <= 0.01 and exactly 0 at s >= 0.02 in all 24 cells (gy20 included).
- Standing mode: D2/R is 1.12-2.65 at s <= 0.02 and 0.95-1.15 at s >= 0.03, all inside [0.8, 3.0].
- Fix:
  - A9 row: "hit at every s (all 84 cells)".
  - The T1 paragraph: hard "D2 0 at s >= 0.02 (0.05-0.70 below)"; standing "0.95 to 2.65 (1.12-2.65 at s <= 0.02)".
  - Looked-wrong item 6: resolved.

**C2 MINOR: escalation is stated with a reason the registration does not give.**
- s5 and LC-R4 make escalation depend only on a DAY or CRITIC band that is not SENSITIVE. LC-R4 says expressly "whether or not the field value moves".
- The code's line 948 adds `and viw`, which is not registered.
- The result is the same here, because SENSITIVE alone stops escalation. But Result item 3, the A5 call ("through SENSITIVE and V-iw") and "The stop" all cite V-iw as a reason.
- Fix: say "does not fire because the band is SENSITIVE (s5, LC-R4)", and disclose the code's extra `viw` term as an unregistered deviation with no effect on this run.

**C3 MINOR: the stated reason the bootstrap understates uncertainty is wrong.**
- The write-up says the sweep bootstrap "does not include" within-sweep hitchhiker draw noise (lines 71, 243, 261). It does.
- Each npz entry is one kept sweep's sum over its own hitchhiker draws (for example 3,635 entries = n_kept for Gazave standing 0.05). Those draws are independent across sweeps, so resampling sweeps resamples their noise.
- What the data do show is concentration. The top 5 sweeps carry 27-45% of the D2_iw B10 sum at standing 0.05, against about 10% for R.
- The same concentration (top-5 share 31-42%, CV 0.21) is present at hard s = 0.05, where V-iw passes (0.85-1.20).
- So the V-iw miss is consistent with heavy-tailed per-sweep contributions. With a heavy tail, a percentile bootstrap under-covers whenever the sample happens to lack, or happens to hold, a rare very large sweep. That is the defensible reason the intervals may be too narrow.
- Fix: replace the mechanism sentence in those three places. The conclusion ("intervals may understate uncertainty in hitchhiker-heavy cells") can stay.

**C4 MINOR: wrong range in PH-1's "rule C on the bracket".**
- If S\* is chosen from the bracket's numbers, it is v66/Z50 in all 16 s >= 0.05 cells (recomputed). The ratios on that statistic are 1.84-2.60.
- The quoted 1.64 is the v62 minimum, which rule C would not pick.
- No CI was computed for the switched statistic, so "would read UP" is an unverified label.
- Fix: line 191, "UP (1.64 to 2.60)" -> "rho 1.84 to 2.60 on v66/Z50 (labels not computed)". Result item 5, third bullet: the same caveat.

**C5 NOTE: the seed rule deviates from the docstring (answers Looked-wrong 1).**
- The docstring gives the seed as `[.., 5, 29, cell index]`. The code uses `k*100 + cmp_id`, with cmp_id 1 for main, gy20 and SFS, 2 for D3, 3 for R+, 4 for two-point and 5 for Rd-2. That is why the (c) intervals differ from the main intervals.
- I reran with the literal key = k: all seven bands are unchanged.
- Two edge cells flip, and neither changes a band:
  - D3 standing 0.03 Gazave becomes CI [0.210, 1.006], UNRESOLVED, so that point becomes MIXED.
  - SFS standing 0.05 Nelson becomes DOWN.
- Fix: disclose the deviation and the rerun result in one line. Mark (d)'s standing-0.05 MIXED as seed-edge.

**C6 NOTE: S\* tie-break (answers Looked-wrong 5).**
- In 17 tasks all three S\* candidates are exactly 0 on L5's D2. In those tasks `sstar` returns v62/Z50 by list order, which is an unregistered tie rule. Gazave hard 0.003 picks v66/Z50 on a value of 5.67e-63.
- 7 of the 8 UP cells in (e) are tie cells.
- Post hoc, under the bracket at hard s <= 0.003, D2_tp/R_tp is 2.24-2.62 on v62/Z50, 2.25-2.56 on v66/Z50 and 2.76-2.83 on B10. So (e)'s UP points do not depend on the tie rule, and (e) as run is the registered bracket (S\* "chosen per cell from the reproduced L5 numbers").
- Fix: record the tie rule and this robustness in Looked-wrong item 5.

**C7 NOTE: reading (ii) (Looked-wrong 2).**
- The factor is right. Adding post-start new-mutation focal sites to a random-base-pair panel would scale rho_R0 at hard s = 0.1 by about the R+ factor (0.82-0.84): from 163-182 to about 134-153.
- This is immaterial to the sign, and (ii) moves nothing.

**C8 NOTE: V-iw tolerance (Looked-wrong 4).**
- Agreed: [0.8, 1.25] is tighter than the between-draw scatter of this design in hitchhiker-heavy standing cells.
- It is registered and binding. The FAIL stands. Widening the tolerance after the fact would be post hoc.

## 2. Day-side steelman

The strongest honest case for Day:
- The governing comparison was pre-fixed by the audit (Rd-1, R, B10, the formula).
- Every place where that choice is relaxed shows Day's sign somewhere.
- The band that goes against him is not validated.

**D1 MINOR: "such bias" refers back, grammatically, to Rd-2. Rule RD asks for the most defensible reading.**
- The sentence (Z18525185 s9.4, line 261) is: "This could bias toward alleles that are polymorphic in modern Europeans--but such bias would favor detecting recent fixations". The nearest antecedent of "such bias" is the bias toward alleles polymorphic in modern Europeans, which is D_EU.
- The registration made Rd-1 governing within (iv) under rule C before any result existed. That was proper then. But rule RD (owner, 2026-10-11) puts in the field the reading under which the quoted statement is most defensible.
- Under Rd-2 the band is MIXED:
  - UP at s = 0.03 in both modes (1.35-1.54, every CI_lo > 1.3);
  - FLAT at hard s = 0.05 (0.99-1.15);
  - DOWN only at standing s = 0.1.
- The registered mapping for MIXED is "(iv) contested".
- Fix: in the Readings table, mark Rd-2 as the literal antecedent, state why Rd-1 still governs (or let the lead rule), and record both readings' statuses under RD. No field moves either way.

**D2 MINOR: under the bracket the weak-s reversal does not depend on the statistic, and the write-up does not say so.**
- C6 shows that at hard s <= 0.003, under the two-point bracket, the panel gives 2.2-2.8 times R's count on all three candidates, B10 included (2.76-2.83, post hoc). That includes Day's own Q44 value s = 1e-3.
- The write-up attributes the (e) UP to Z50 and the S\* fix, and leaves it as "not analysed" (Open item 3).
- This is Day's strongest weak-s point: it is the regime where L5's own band says the zero carries no information. It is still a bracket and not a bound.
- Standing s <= 0.003 does not reverse: B10 0.73-0.80, Z50 0.01-0.14.
- Fix: add one sentence to PH-2 and to "Who this helps / Day", with both modes stated.

**D3 MINOR: the magnitudes quoted for the critics come from an unvalidated numerator.**
- V-iw failed on D2_iw, the band's numerator. R has no validation target at all (A1 checks only cR).
- "Who this helps / Critic side", first bullet, quotes "rho is 0.21 to 0.72 ... with all upper limits below 1" without the caveat. Result item 1 and the Day bullet carry it.
- The L5-numerator swap keeps the sign but gives different magnitudes (0.29-0.72 against 0.22-0.72), and per C3 the intervals may be too narrow.
- Fix: add "(comparator not validated; V-iw FAIL)" wherever the band's rho range is quoted as a critic result.

**D4 NOTE: credit from T1 (follows from C1).**
- In standing mode the swept site itself is on the panel 1.12-2.65 times as often as on R at s <= 0.02, and 0.95-1.15 times above that (registered A9 rows, printed).
- On a reading where "favor detecting recent fixations" means the fixing site is on the panel, standing-variant sweeps take Day's sign at weak s.
- The cost is stated just as plainly: for new-mutation sweeps the swept site is never on the panel at s >= 0.02.

**D5 NOTE: the LC-R5 attack was made and fails, so LC-R2 stands.**
- LC-R5 asks a fresh reviewer to attack LC-R2 first.
- The next section of the paper (s9.5, lines 262-263: "The clock predicts ~630 fixations per 350 generations. We observe 21.") shows the "absence" is an observed shortfall. "Despite this bias strengthens our conclusion" is an a fortiori inference: a design said to favour detection still found few.
- That inference needs the comparative reading, as LC-R2 says. I found no reading of s9.4 in which "despite this bias" does no inferential work, and no located Day source that states the baseline. LC-R1 is unaffected.

**What the evidence costs Day (stated just as plainly).**
- His registered prediction missed outright: 6 of 6 informative points DOWN, so not even the partial form ("no point DOWN") holds.
- No Rd-1 cell is UP at s >= 0.01 under the main comparison or (a)-(e).
- The only Rd-1 UP cells are at hard s <= 0.003, under a bracket the registration calls "not a proven bound".
- Rd-2's UP points sit where B10 expects about 8-30 events. At s >= 0.05, where the panel registers hundreds to thousands, Rd-2 is FLAT or DOWN, with point estimates below 1 at s = 0.1.
- The intermediate-frequency enrichment Day names is the very mechanism that lowers the B10 count (R_sfs/R 0.34-0.72).

## 3. Critic-side steelman

The strongest honest case for the critics:
- Under every registered variant built on L5's own hitchhiking formula, the sign is below 1 at every s where the panel registers events.
- What makes the band SENSITIVE is magnitude thresholds and one Day-favourable bracket, not a reversal.

**K1 MINOR: in (a)-(d) no cell crosses 1. The row note should say so, because this is registered output and not post hoc.**
- Every informative cell in (a)-(d) has rho < 1 (maximum 0.926, SFS-tail hard 0.1 Nelson).
- The D3 cells that leave DOWN keep CI_hi < 1 (0.927-0.946).
- The SFS-tail cells reach CI_hi above 1 (1.006-1.051, three cells) only after dividing by b = 0.78.
- The lead ruling sends "both sides' descriptive post hoc findings" to the table notes. The strongest critic finding is not post hoc: it is printed registered output.
- Fix: the row (iv) note says "rho < 1 in every formula-based Rd-1 variant at s >= 0.03 (main, (a)-(d)); SENSITIVE through magnitude thresholds ((a), (d)) and the Day-favourable two-point bracket ((e)); comparator not validated". It should be at least as prominent as the post hoc Z50 note.

**K2 MINOR: the registered sensitivity set is tilted against a CRITIC band.**
- A CRITIC band had to survive two brackets that the registration itself calls Day-favourable: (d) "Day-favourable" and (e) "Day-favourable for monomorphy statistics".
- A DAY band would have faced one critic-favourable bracket, (c) R+, which by construction changes only hard mode.
- (a) and (b) are neutral.
- The rule is registered and binds this check. The asymmetry should still be on record wherever SENSITIVE is cited as a ground.
- Fix: one line in "The stop" or in Open, and in the methods ledger at integration.

**K3 MINOR: on the paper's own "fixation event" statistic, the panel registers about 35 times fewer events than a random SNP panel. This is a printed row and it is missing from "Who this helps".**
- The per-statistic table (`l5c1a_analysis.txt` lines 519-551) gives v62/N100 D2/R = 0.0238-0.0305 in every 25-y cell at s >= 0.03, both modes.
- The registration set N100 aside because "the paper's 22,428 N100-type events are not absent". But s9.5 of the same paper argues from "We observe 21". The paper treats its own count of Q107-type "fixations" as the near-absence it reasons from.
- This is a fidelity point that needs no simulation. On the statistic the paper counted, the ascertained panel lowers the count strongly.
- The write-up cites only the neutral arm (6-16 times).
- Day-side counter, recorded: the N100 sweep part includes sampling-only events of far hitchhikers (registration s2), so it is not a clean measure of recent fixations.
- Fix: one bullet under "Critic side" with that caveat, labelled "registered descriptive row, moves nothing".

**K4 MINOR: the Day-side "Who this helps" first bullet is worded beyond its evidence.**
- "The 'favor detecting' mechanism ... is real for a statistic that needs the modern sample monomorphic" is too strong.
- Under L5's formula, Z50 D2/R is below 1 in 12 of 16 s >= 0.05 cells: hard 0.05 0.02-0.13, standing 0.05 0.60-0.89, standing 0.1 0.86-0.98. It is above 1 only at hard s = 0.1 (1.60-1.81 on v62).
- Everywhere else the UP rests on the bracket that the write-up itself places "between" formula and truth.
- Fix: "appears on Z50 at hard s = 0.1 under the formula, and at every s >= 0.05 under the Day-favourable bracket; the sign of Z50 is not determined by this design".

**K5 NOTE: Rd-2's FLAT at hard s = 0.1 has every CI below 1.**
- The four cells are 0.889-0.916 with CI_hi 0.925-0.949. They are FLAT only because the CI lies inside [0.8, 1.25].
- "Above it, the result is FLAT in hard mode" (Day bullet 2) should add "with point estimates below 1 at s = 0.1".

**What the evidence costs the critics (stated just as plainly).**
- C1's specific mechanism ("post-split sites dropped", point 1) does almost nothing at s >= 0.05 (D2/R_sfs 0.65-1.38). The drop is the spectrum shift.
- The band is not validated (V-iw FAIL) and is SENSITIVE. Nothing here licenses `contradicted`.
- Under the bracket, Z50 takes Day's sign at every s >= 0.05 (1.64-2.60).
- Reading (ii) gives Day's sign by 55-182 times.
- Rd-2 gives UP at s = 0.03.

## 4. The lead's ruling on row (iv) (challenge allowed by the ruling)

**L1 MINOR: "not settled" is not in the verdict vocabulary. Grounds 1 and 2 are confirmed; ground 3 does not bear on the row's value.**
- Ground 1 (three of five MIXED) and ground 2 (V-iw FAIL: "band reported, moves nothing") are exactly right; I recomputed both.
- Ground 3 (LC-R4 exempts SENSITIVE from escalation) concerns the review tier, not the row's value.
- The external vocabulary is `supported | contested | contradicted | untestable | pending | n/a`. Since neither stop lets the band move a verdict, the row keeps its pre-run status, "not computed", which is `pending`.
- Recommended: row (iv) `pending` with the K1 note and the post hoc Z50 note.
- If the lead accepts D1 (Rd-2 as the most defensible reading under RD), the registered MIXED mapping gives `contested` instead.
- Either way C1a's field stays `contested`. LC-R3's "'strengthens' unsupported" sentence is not triggered; I agree with the write-up there.

## Counts

| Section | BLOCKER | MAJOR | MINOR | NOTE |
|---|---|---|---|---|
| Correctness | 0 | 0 | 4 (C1-C4) | 4 (C5-C8) |
| Day-side steelman | 0 | 0 | 3 (D1-D3) | 2 (D4, D5) |
| Critic-side steelman | 0 | 0 | 4 (K1-K4) | 1 (K5) |
| Lead ruling | 0 | 0 | 1 (L1) | 0 |
| **Total** | **0** | **0** | **12** | **7** |

## Wrong numbers (old -> right)

- PH-1 "rule C under the bracket" (line 191; Result item 5): "UP (1.64 to 2.60)" -> "rho 1.84 to 2.60, v66/Z50 in all 16 cells; labels not computed".
- A9 row: "T1 is printed only for s >= 0.03; s <= 0.02 not scored" -> "printed at every s; hit in all 84 cells".
- T1 paragraph, hard: "D2 0 in every cell at s >= 0.03" -> "at s >= 0.02 (0.05 to 0.70 times R at s <= 0.01)".
- T1 paragraph, standing: "D2 / R is 0.95 to 1.15" -> "0.95 to 1.15 at s >= 0.03; 1.12 to 2.65 at s <= 0.02".
- Escalation reason (Result item 3; A5 call; "The stop"): "SENSITIVE ... and V-iw failed" -> "SENSITIVE (s5, LC-R4)". V-iw blocks moves, not escalation.
