# Combined review: R4 E6 external (D-40)

**Reviewed:** `research/checks/results/R4-E6-external.md` and `raw/e6_strict/` (77aa933) against the registration `research/checks/e6_strict_count.py` (208d6d4), the earlier gate `R4-E6-external-feasibility.md` (cf577ae), the fetch note `docs/research/sources/fetch-2026-12-11-H5-E6-H8.md` and claim `docs/research/claims/E6-strict-vs-95-counts.md`. Brief: `research/checks/briefs/E6-review.md` (734df2b). Reviewer: one fresh reviewer, no part in the work. Skills: review-correctness (section A), review-steelman, Day side (B) and critic side (C), in one file (D-40). Fetched files (Good's wrapper, `parse_file.py.txt`, `tree.json`, the data files, Day's paper) were read or grepped as text and never executed. Numbers marked *post hoc* are the reviewer's own: one rerun of the registered script and one reviewer parser (`python -I`, each under 2 s and 63 MB), plus `python3 -c` arithmetic.

## A. Correctness

### A.0 Recompute (all match)

| Item | Write-up / raw | Recomputed |
|---|---|---|
| Rerun of `e6_strict_count.py --stage all` on the same inputs | `e6_strict.out`, `e6_strict.json` | identical (apart from the timestamp line); 1.5 s, 63 MB RSS |
| Final-state counts per population, from a separate reviewer parser (rows 10+ of each haplotype file; rows 6+ of each well-mixed file) | S1, FM_final, W1, S3, n_mut columns | identical in all 12; PB* (state 8) at the final time is 0 everywhere, so S3 = S2 + W1 = 12,662 |
| S1 dev | 0.1860, band C | 1,022/5,496 = 0.18595 |
| FM added in Ara+1 / Ara+3 | 43 + 979 = 1,022 | same |
| Post hoc minor-clade final frequency (row 3) | 0.004, 0.001, 0.025, 0.054, 0.070, 0.089, 0.277, 0.363, 0.391 | 0.0039, 0.0010, 0.0249, 0.0536, 0.0697, 0.0886, 0.2771, 0.3630, 0.3908 |
| Script md5 at run | 2156b572... | the same as the file at 208d6d4 and HEAD; no later commit touches it |
| Order | "pushed before the main run" | `origin/research` at 208d6d4 at 13:38:01 -0700 (reflog). Run at 20:38:05Z = 13:38:05 -0700. Outputs committed in 77aa933 |
| Input versions | commit hash not recorded (caveat 3) | *post hoc:* the git blob sha1 of each of the 12 inputs, of the wrapper and of the October `parse_file.py.txt` (987f9b39) equals its entry in the 2026-12-11 `tree.json`. The October well-mixed files and code are therefore the same versions as the December tree |

**State mapping.** "State 2 = FB" holds. Wrapper l.135-145 writes the rows in this order: times, fmajors, fminors, `hard_ns` for 0, 5-8, 1, 2, 3, 4. Then l.146-158 writes one `Ls` row per mutation. V1 confirms this order in all nine files. `parse_file.py.txt` l.974 gives `'FB':2,'FM':3,'Fm':4`, and l.979 gives `ANCESTRAL_FIXED = FB`. Day's own text (point 1 below) uses the same indices: state 2 is "every cell carries the mutation", state 3 is "fixed in the surviving major branch", and "states 3 or 4" are within-lineage. The haplotype rows come from `parse_annotated_timecourse` with `only_passed=True` (l.891, 936-964). That includes PASS mutations with 5 or fewer good time points, whose A and D are zeroed (wrapper l.44-49). Day's PASS column counts the same set (point 1). **No wrong numbers.**

### A.1 Findings

**MAJOR-1. The Z23105291 text and its workbook are held, and the write-up says they are not.**
Evidence: `sources/raw/day/zenodo-23105291.pdf` (sha256 fe55acd1..., identical to `bib-day.md` l.55), `zenodo-23105291.txt`, and `zenodo-23105291-f2.xlsx` (f8f37a80..., identical to l.56) have been on the workstation since 2026-10-07. Registration l.28-29, caveat 1 of the write-up and the feasibility note's "Missing inputs (2)" all say otherwise. With the text, the definition can be checked directly rather than through the claim paraphrase:
- Z23105291, 2026-10-02, p.2, "Primary definition of fixation": "Operationally this is the authors' haplotype-model state 2 at the final sampled time point" … "In the two populations whose minor branch fell below 1% and stayed there (Ara+1 from generation 52,000; Ara+3 from generation 30,000), a mutation fixed in the surviving major branch (state 3) is also a whole-population fixation".
- p.2, "Source": "For each population we use three files: … the well-mixed state time-course … and the haplotype state time-course".
- p.4, "Reconciliation": "The whole-population counts match the authors' haplotype state-2 assignments exactly for all twelve populations under the stated endpoint convention."

The claim file's Formal statement is therefore a faithful paraphrase. S2 is the text's own rule, and the check tests a reconciliation that Day states himself.
*Post hoc:* Table 1 (p.3) PASS and Gens columns equal `n_mut` and the last time in all 12 files (totals 34,118 and 723,000).
The band and the move do not change. The licence gets stronger.
Fix: replace caveat 1 with the quotes above (hard rule 2: verbatim, with locators). Base the fidelity move on the text. Add to "audit's own errors" that the 2026-11-26 search missed `sources/raw/day/`.

**MINOR-1. The move's scope must name the stand-in explicitly (B-R21).**
Evidence: Day names the haplotype file for all twelve populations (p.2). For Ara+2, Ara+4 and Ara-3 (935 of 5,496, 17.0%), the audit counted F in Good's *well-mixed* calls instead. Day also lists those calls as an input. V3 (66, 73) was known before registration (R4-L6, quoted in registration l.78), so it is a consistency check, not a severe test. Among the three, only Ara-3 was new: R4-L6 had 747 at 60K, and the final value is 796. The three clade files exist in the tree (blobs 241b976f, 39728b22, 5b1e5327).
Fix: scope = "9 of 12 populations (4,561 strict) from the clade calls Day cites; Ara+2, Ara+4, Ara-3 (935) agree with Good's well-mixed calls, Day's own file for these not read".

**MINOR-2. "His description of the method holds" claims more than was tested.**
Tested: per-population strict and within-lineage counts at the final state.
Not tested:
- the dating rule ("first generation of the final contiguous run");
- the clone-genome validation ("4,025 of 4,119", p.4);
- the naive 8,679;
- the event and interval section.

Fix: limit the sentence, and the fidelity scope, to the counts.

**MINOR-3. The critic bullet "G_f is therefore rule-dependent" hangs on the FM/extinction choice, which does not move G_f.**
N5 = 189 under both S1 and S2 (`e6_strict.out`), because Ara+1 and Ara+3 are mutators. *Post hoc:* N5 stays 189 for any extinction cut below 5.36% (Ara-5's minor clade). G_f's rule dependence comes from strict vs naive vs within-lineage counting (claim file: 824 / 1,322 / 1,587 / 523).
Fix: reword the bullet so it rests on that dependence and not on the extinction cut.

**MINOR-4. The critic "hit" (S3 ≥ 6,870), and PA5, are not tests.**
Under band A, S3 = strict + within-lineage is the sum of Day's own two published columns. Day's own definition separates these columns (p.2).
Fix: mark the prediction "descriptive; follows from Table 1; credits neither side".

**MINOR-5. S1 is presented as a reading. The text rules it out.**
"S1 is in band C (dev 0.186)" and the critic bullet "'State 2' alone gives 4,474 (−18.6%)" treat S1 as a reading of Day's rule. Pp.1-2 state the Ara+1/Ara+3 addition, so S1 is an audit variant and not a plausible reading under rule RD.
Fix: say so wherever S1 appears.

**NOTE-1 (MA-31).** The registered D-band escape ("unless S1 lands in A or B", §8) was a Day-favourable clause with no critic mirror. Under rule RD it would have been unlicensed, given the text. It was not used here, because the result was band A.

**NOTE-2 (MA-32). Both sides' bands were reachable.**
- Day's band A was reached.
- The critic bands C and D needed only one plausible failure before the run, a wrong index (S1 alone lands in C) or wrong Table 1 numbers.

No reachability pre-check was registered, but none was needed.

**NOTE-3.** The smoke output was not committed. The claim that the smoke was blind therefore rests on the code: l.312-319 print shapes only.

**NOTE-4.** The match is on counts, not identities. The workbook lists the state and generation of every one of the 34,118 PASS mutations (p.4), so a per-mutation match is possible. The registration does not require one.

**NOTE-5. External stays `pending`, correctly** (§8). The result shows that Day reproduced Good's model calls. It does not show that those calls are true, and Day says so himself on p.2: "not a direct per-cell observation".

## B. Day-side steelman

**D-1 (MINOR). The credit given is smaller than what the data show.**
Post hoc, from the held text and files:
- Day's own stated reconciliation (p.4) is confirmed.
- His PASS counts (34,118) and endpoints (723,000) match in all 12 populations.
- His two extinction dates match Good's fminor series exactly. Ara+1 is below 1% from 52,000 and Ara+3 from 30,000; the maxima after those dates are 0.0048 and 0.0077.

This is about as clean as a fidelity result gets.
Fix: list these points under "Who this helps: Day".

**D-2 (MINOR). The phrase "The cut … is the author's own" makes a stated rule sound discretionary.**
The 1% rule is published (p.2) and applied as published. *Post hoc:* any cut between 0.39% and 2.49% selects the same pair of populations. The addition also cuts against Day's own thesis. It adds 1,022 fixations to the mutators, which makes the fixation rate faster, and leaves the non-mutator G_f unchanged (MINOR-3). It is not a self-serving choice.
Fix: reword.

**D-3 (NOTE).** Day's text supports the critics' descriptive S3 "hit" (MINOR-4). The within-lineage sweeps are reported in their own column and called "real biological events" (p.3).

**D-4 (NOTE).** There is a route to external for Day's side. He gives an independent test, the clone genomes, and the annotated files the audit holds carry the clone columns (p.2: "generation index ≥ 10⁶"). The write-up should name this test as what would move external.

**What it costs Day.**
- 5,496 is the output of Good's model. Day concedes this (p.2).
- The count is one of several definitions: Good's own fixed set gives 12,662.
- External stays `pending`.

## C. Critic-side steelman

**C-1 (MINOR). The size of the extinction cut's effect is not stated.**
*Post hoc:* set the cut just above each next minor clade in turn. S2 becomes:
- 6,371 with Ara-2 at 2.49% (+15.9%, band C);
- 6,452 with Ara-5 at 5.36%;
- 7,106 with Ara+6 at 6.97%;
- 7,165 with Ara-6 at 8.86% (+30.4%).

At the 5.36% and 8.86% steps, N5 becomes 270 and 329, so G_f becomes 1,111 and 912. The ranking of the populations is robust. The 1%-to-2.5% line is still a judgement, and Ara-2's 875 FM mutations are carried by about 97.5% of the population.
Fix: add these bounds to the post hoc note.

**C-2 (MINOR). Reproducing 1,587 does not make it the rate MITTENS needs.**
Within-lineage sweeps are fixations along a line of descent. *Post hoc, descriptive:* the non-mutator count along the majority lineage (FB+FM at final) is 386. That gives a mean of 77.2 and 777 gen/fix, against 1,587. The write-up's Day bullet ("189 → 1,587 … come exactly from the cited public data") is true, but it can be read as settling which rate applies.
Fix: one sentence under "Critics" saying that this is an external/A2 question that the result leaves open.

**C-3 (NOTE).** The stand-in (MINOR-1) weighs mostly on Ara-3: 796, or 14.5% of the total. For that population the result reads "Good's other model agrees", not "Day's file reproduced".

**C-4 (NOTE).** The critics' only "hit" is not a test (MINOR-4). It should not be offered as balance.

**Against the critics' side.** No named critic has addressed Z23105291. The audit's own critic band missed cleanly, and its premise, that the strict column is not a faithful extraction, is refuted for at least 9 of 12 populations. The audit's own error (MAJOR-1) cost Day a fidelity check that could have been run from 2026-10-07 for the definition question.

## Counts

| Section | BLOCKER | MAJOR | MINOR | NOTE |
|---|---|---|---|---|
| A Correctness | 0 | 1 | 5 | 5 |
| B Day side | 0 | 0 | 2 | 2 |
| C Critic side | 0 | 0 | 2 | 2 |

**Wrong numbers:** none. **Wrong facts:** "Z23105291 text is not held" (registration l.28-29, write-up caveat 1, feasibility note) → held since 2026-10-07 (MAJOR-1).

**Verdict on proposed moves:**
- Fidelity `unverifiable` → `accurate` is licensed (band A, registration §8). It needs the scope from MINOR-1 and MINOR-2 and the textual basis from MAJOR-1.
- External `pending` is correct.

**Status:** changes requested (one MAJOR, which is documentary only).
