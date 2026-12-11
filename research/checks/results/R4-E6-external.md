# R4 E6 external: strict LTEE fixation counts re-derived from Good 2017's clade-HMM calls

**Brief** `briefs/E6-regate.md` (3b3a765; D-58). Analyst, 2026-12-11. **Registered** `research/checks/e6_strict_count.py`, 208d6d4 (pushed before the main run; smoke was shape-only). **Run** local workstation (na-garage), one process, < 1 s, 63 MB; script md5 and input sha256 checks in `raw/e6_strict/e6_strict.out`; JSON in `raw/e6_strict/e6_strict.json`. Replaces the failed gate `R4-E6-external-feasibility.md` (cf577ae). **Review** `REVIEW-R4-E6-external-combined.md` (59d9efa; 0 BLOCKER / 1 MAJOR / 9 MINOR / 9 NOTE; no wrong numbers). **Fix pass** 2026-12-11, brief `briefs/E6-fix-pass.md` (8c51331): post hoc script `research/checks/e6_strict_posthoc.py` (156c1dc, pushed before it ran), outputs `raw/e6_strict_posthoc/`. Status: fix-passed, for integration. No verdict field moves here; the lead rules.

## Source text (added in the fix pass; MAJOR-1)
Z23105291 (Vox Day and Claude Athos, Zenodo, 2026-10-02) is held: `sources/raw/day/zenodo-23105291.pdf` (sha256 fe55acd1…, equal to `bib-day.md`), its text and the workbook `zenodo-23105291-f2.xlsx` (f8f37a80…), all on the workstation since 2026-10-07. The registration (l.28-29), this write-up's draft and the feasibility note said it was not held. That was the audit's own error (see "Both / the audit's own errors"). The registration text is left as registered; the correction is here.
- p.2, "Source": "For each population we use three files: the annotated time-course (per-mutation pooled allele counts and read depths), the well-mixed state time-course (the authors' model ignoring lineages), and the haplotype state time-course (the authors' lineage-aware model)."
- p.2, "Primary definition of fixation": "A mutation is fixed when the whole population carries it. Operationally this is the authors' haplotype-model state 2 at the final sampled time point, dated from the first generation of the final contiguous run of state 2. State 2 is the authors' lineage-aware inference that every cell carries the mutation, not a direct per-cell observation […] In the two populations whose minor branch fell below 1% and stayed there (Ara+1 from generation 52,000; Ara+3 from generation 30,000), a mutation fixed in the surviving major branch (state 3) is also a whole-population fixation, dated from the generation of minor-branch extinction, never backdated to its earlier sweep of the major branch. A mutation fixed within one of two persisting lineages (states 3 or 4) is not a whole-population fixation; it is recorded separately as a within-lineage sweep."
- p.3: "The within-lineage sweeps are real biological events and are preserved in a separate column; they are simply not fixations of the population."
- p.4, "Reconciliation": "The whole-population counts match the authors' haplotype state-2 assignments exactly for all twelve populations under the stated endpoint convention."

So the claim file's Formal statement is a faithful paraphrase of the text, S2 is the text's own rule, and the check tests a reconciliation Day states himself. (Page locators from the form feeds in the held text: p.2 = l.49-91, p.3 = l.93-136, p.4 = l.138-175.)

## Inputs
- 9 `<pop>_haplotype_timecourse.txt` files (Ara+1, +3, +5, +6, Ara-1, -2, -4, -5, -6), fetched 2026-12-11 from github.com/benjaminhgood/LTEE-metagenomic `data_files/` (hashes in `docs/research/sources/fetch-2026-12-11-H5-E6-H8.md`, asserted at run time).
- Ara+2, Ara+4, Ara-3, registered run: the haplotype files were not fetched. The well-mixed state files held since 2026-10-11 (copied from builder; sha256 match `raw/l6_data.sha256`) stood in for them. Day lists the well-mixed file among his inputs (p.2), but his definition uses the haplotype file for all twelve populations. All three have zero clades (Table 1 within-lineage 0). V3 (66, 73) was known before registration from R4-L6, so it is a consistency check, not a severe test; only Ara-3 (796 at final; R4-L6 had 747 at 60K) was new.
- **Post hoc (fix pass):** the three haplotype files for Ara+2, Ara+4, Ara-3 were fetched 2026-12-11 (D-58; curl, read-only, new dir `sources/raw/E6-hap3-2026-12-11/`; HTTP 200). sha256: p2 `ef70020e4c5e73a0391840abbff6155e87590516c5206c712f7ab8bf27062975`, p4 `ac18f2a1a0c0f839c388d04174a82560c7550855c20368eb2a2e413e49a65269`, m3 `94279c74ecc45c2a97351f46a1e3faf915049c171a64cfdec797ea0dc15aaac4`. Their git blob sha1s (241b976f, 39728b22, 5b1e5327) equal the 2026-12-11 `tree.json` entries.
- Nothing fetched was executed. The wrapper and `parse_file.py` were read as text.

## What "state 2" is (brief item 1)
`calculate_clade_hmm_wrapper.py` l.135-158 writes each haplotype file in this order: times, fmajor, fminor, six count rows (states 0, 5-8, 1, 2, 3, 4), then one decoded state path `Ls` per PASS mutation. `parse_file.py` l.974 has `clade_hmm_states = {'A':0,'E':1,'FB':2,'FM':3,'Fm':4,'PB':5,'PM':6,'Pm':7,'PB*':8}`, and l.979 has `ANCESTRAL_FIXED = FB`. **State 2 is FB:** fixed on the basal branch, so carried by both lineages. Good's own wider "fixed" set (l.986) is {FB, FM, Fm, PB*}. Day's text uses the same indices (p.2, quoted above).

## Validation (pre-registered gate; all pass)
| test | result |
|---|---|
| V0 shape (12 files) | pass |
| V1 the count rows match a recount of the state paths at every time point (12 files) | pass |
| V2 FB at final: Ara-5 / Ara-6 / Ara+5 = 9 / 27 / 14 | 9 / 27 / 14, exact |
| V3 well-mixed F at final: Ara+2 / Ara+4 = 66 / 73 | 66 / 73, exact |

Smoke observations (not scored). The 12 last sample times sum to 723,000, which is Q56's population-generations. Ara+2 has 174 mutation rows ending at 60,500, which matches Q59's PASS count and endpoint.

## Results (primary reading S2: FB at final, plus FM at final in Ara+1 and Ara+3)
| pop | S1 (FB only; audit variant) | **S2** | Table 1 strict | W (within-lineage) | Table 1 within | S3 (Good's fixed set) |
|---|---|---|---|---|---|---|
| Ara+2* | 66 | 66 | 66 | 0 | 0 | 66 |
| Ara+4* | 73 | 73 | 73 | 0 | 0 | 73 |
| Ara+5 | 14 | 14 | 14 | 105 | 105 | 119 |
| Ara-5 | 9 | 9 | 9 | 173 | 173 | 182 |
| Ara-6 | 27 | 27 | 27 | 107 | 107 | 134 |
| Ara+1 | 55 | 98 | 98 | 50 | 50 | 148 |
| Ara+3 | 593 | 1,572 | 1,572 | 447 | 447 | 2,019 |
| Ara+6 | 1,601 | 1,601 | 1,601 | 1,756 | 1,756 | 3,357 |
| Ara-1 | 268 | 268 | 268 | 1,692 | 1,692 | 1,960 |
| Ara-2 | 94 | 94 | 94 | 1,816 | 1,816 | 1,910 |
| Ara-3* | 796 | 796 | 796 | 0 | 0 | 796 |
| Ara-4 | 878 | 878 | 878 | 1,020 | 1,020 | 1,898 |
| **total** | 4,474 | **5,496** | 5,496 | 7,166 | 7,166 | 12,662 |

\* well-mixed stand-in in the registered run; the post hoc run below gives the same numbers from the haplotype files. Non-mutator sum N5 = 189, which is Table 1's figure, so the 1,587 gen/fix strict G_f is reproduced. **Band A under S2** (all 12 exact). Both within-lineage readings, W1 and W2, give 7,166 and match Table 1 exactly in all 12 populations. S3 = strict + within-lineage exactly.

S1 is in band C (dev 0.186), but S1 is an audit variant, not a plausible reading of Day's rule: pp.1-2 state the Ara+1/Ara+3 addition, so the text rules S1 out under rule RD (fix pass, MINOR-5).

## Post hoc rerun on the three haplotype files (fix pass; not registered)
`e6_strict_posthoc.py` (156c1dc, committed and pushed before it ran, predictions in its docstring) loads the unchanged registered script (md5 2156b572…, asserted) and calls its own functions on all 12 haplotype files, with no stand-in. Local, 1.6 s, 63 MB. Output `raw/e6_strict_posthoc/e6_strict_posthoc.out`.

| | Ara+2 | Ara+4 | Ara-3 |
|---|---|---|---|
| haplotype FB at final (Day's file) | 66 | 73 | 796 |
| well-mixed F at final (registered stand-in) | 66 | 73 | 796 |
| Table 1 strict | 66 | 73 | 796 |
| W1 / W2 (Table 1 within 0) | 0 / 0 | 0 / 0 | 0 / 0 |

V0 and V1 pass in all 12 files. 12-population S2 = 5,496, N5 = 189, every population exact (band A); S1 4,474; S3 12,662; W1 = W2 = 7,166; PASS rows 34,118; last times sum to 723,000. Predictions: Day **hit**; critic (any of the three differs) **miss**; audit, all six **hit**. This run was not blind (the registered stand-in values were known), so it closes the scope gap but is not a severe test. That is why it is labelled post hoc.

## Predictions
| who | prediction | result |
|---|---|---|
| Day | band A under S2 | **hit** |
| Critic (audit's steelman) | band C or D under S2 | **miss** |
| Critic, descriptive | S3 ≥ 6,870 | 12,662. *Fix pass:* descriptive. It follows from Table 1 (S3 = strict + within, Day's own two columns, p.2-3) and credits neither side; it is not a test (MINOR-4, C-4). |
| PA1-PA6 (audit) | V0/V1 pass; V2/V3 exact; band A; S1 < S2 with S1 in band B/C/D; S3 ≥ 6,870; W2 within 6,449-7,883 | all hit. PA5 is descriptive in the same way as the critic's S3 line (MINOR-4). |

## Proposed moves (the lead rules; fields move only at integration)
E6 fidelity goes from `unverifiable` to **`accurate`** (band A, registration §8). Basis: Day's own text, p.2 definition and p.4 reconciliation (quoted above). Scope, as corrected in the fix pass (MINOR-1, MINOR-2): **the per-population strict and within-lineage counts of Table 1, and N5 = 189, at the final state**. In the registered run, 9 of 12 populations (4,561 strict) came from the haplotype files Day cites, and Ara+2, Ara+4, Ara-3 (935, 17.0%) came from Good's well-mixed calls as a stand-in. A post hoc run on Day's own haplotype files for those three gives the same counts. Not tested: the dating rule ("first generation of the final contiguous run"), the clone-genome validation ("4,025 of 4,119", p.4), the naive 8,679, and the event and interval section.

External stays **`pending`**. The result shows that Day reproduced Good's model calls. It does not show that those calls are true, and Day says so himself (p.2: "not a direct per-cell observation"). The test that would move external is the one Day names: the clone genomes (p.2, "generation index ≥ 10⁶"; p.4, 4,025 of 4,119), whose columns are in the annotated files the audit holds (D-4).

## Post hoc observations (not registered)
- Read with `sed` from row 3 of the files (write-up draft): the final minor-clade frequency is 0.004 in Ara+1 and 0.001 in Ara+3. These are the two populations where FM is added. Elsewhere it is 0.025 (Ara-2), 0.054 (Ara-5), 0.070 (Ara+6), 0.089 (Ara-6), 0.277 (Ara-4), 0.363 (Ara+5) and 0.391 (Ara-1).
- *Reviewer's post hoc bounds (C-1, D-2; kept as the reviewer's, labelled):* any extinction cut between 0.39% and 2.49% selects the same pair (Ara+1, Ara+3). With the cut set just above each next minor clade, S2 becomes 6,371 (Ara-2 at 2.49%, +15.9%), 6,452 (Ara-5 at 5.36%), 7,106 (Ara+6 at 6.97%), 7,165 (Ara-6 at 8.86%, +30.4%). N5 stays 189 for any cut below 5.36%; at 5.36% and 8.86% it becomes 270 and 329, so G_f becomes 1,111 and 912.
- *Reviewer's post hoc, descriptive (C-2):* the non-mutator count along the majority lineage (FB + FM at final) is 386 (189 + 57 + 81 + 59, from the FM_final column of `e6_strict_posthoc.out`), a mean of 77.2 per population and 777 gen/fix, against 1,587 strict.
- *Reviewer's post hoc (D-1):* Day's two extinction dates match Good's fminor series (Ara+1 below 1% from 52,000, Ara+3 from 30,000; maxima afterwards 0.0048 and 0.0077).

## Who this helps
- **Day.**
  - Z23105291's strict count (5,496), its within-lineage count (7,166) and the non-mutator sum (189 → 1,587 gen/fix) come exactly from the cited public data, population by population.
  - His stated reconciliation (p.4) is confirmed for all twelve populations from the haplotype files he names: nine in the registered run and three post hoc.
  - His PASS counts (34,118) and endpoints (723,000) match in all 12 files. His two extinction dates match Good's fminor series (reviewer, D-1).
  - The Ara+1/Ara+3 addition follows a rule he published (p.2, the 1% rule) and applied as published. It also runs against his own thesis: it adds 1,022 fixations to two mutators, which makes the fixation rate faster, and leaves the non-mutator G_f unchanged (D-2, MINOR-3).
  - His self-correction away from the earlier ≥95% figure (Z23003785) rests on calls that reproduce.
  - This is limited to the counts. The dating rule, the clone validation and the naive 8,679 were not tested (MINOR-2).
- **Critics.**
  - The strict count is one definition among several that the source supports, and Z23105291's abstract says so itself. Good's own fixed set gives 12,662.
  - G_f depends on which counting rule is used: 824 / 1,322 / 1,587 / 523 (claim file; strict vs naive vs within-lineage). The 1% extinction cut does not drive it: N5 is 189 under S1 and S2 alike, because Ara+1 and Ara+3 are mutators (MINOR-3).
  - The 1% line is still a judgement. A cut at 2.5% would also bring in Ara-2, whose 875 FM mutations are carried by about 97.5% of the population: S2 would be 6,371 (+15.9%), and higher cuts reach +30.4% (reviewer's post hoc bounds, C-1).
  - Reproducing 1,587 does not settle which rate MITTENS needs. Within-lineage sweeps are fixations along a line of descent, and the majority-lineage non-mutator count gives 777 gen/fix (reviewer's post hoc, C-2). That is an external/A2 question the result leaves open.
  - 5,496 is the output of Good's model, as Day concedes (p.2). External stays `pending`.
  - Against the critics' side: no named critic has addressed Z23105291. The audit's own critic band missed cleanly, and its premise, that the strict column is not a faithful extraction, is refuted for all 12 populations (9 registered, 3 post hoc).
- **Both / the audit's own errors.**
  - The gate failed on 2026-11-26 because L6 (2026-10-11) fetched only two of the three files per population from the same repo directory. The clade-aware calls were there all along, and the gap cost about two months.
  - The feasibility note's claim that the well-mixed F "cannot stand in" was right for clade populations. For the three zero-clade populations, V3 and the post hoc run confirm the stand-in exactly.
  - *(Fix pass, MAJOR-1)* The Z23105291 text and workbook have been held in `sources/raw/day/` since 2026-10-07. The 2026-11-26 search missed that directory, and the registration (l.28-29), the feasibility note and this draft's caveat 1 all said "not held". So the definition was taken from the claim paraphrase, when the text could have been checked directly. This cost Day a fidelity check on the definition that could have been run from 2026-10-07.
  - *(Fix pass)* The registered run used a stand-in for three populations whose files sat in the same repo directory as the nine that were fetched.
  - *(NOTE-1, MA-31)* The registered D-band escape ("unless S1 lands in A or B") was a Day-favourable clause with no critic mirror. Given the text, it would have been unlicensed under rule RD. It was not used.

## Caveats (corrected in the fix pass)
1. ~~The Z23105291 text is not held.~~ Wrong; corrected (MAJOR-1). The text is held, and the definition is now quoted from p.2.
2. Ara+2, Ara+4 and Ara-3 used well-mixed F in the registered run. The post hoc run on their haplotype files gives identical counts. This closes the scope gap, but not under pre-registration.
3. The repo commit hash was not recorded at fetch. The reviewer's post hoc check found the git blob sha1 of every input equal to its 2026-12-11 `tree.json` entry, and the same holds for the three post hoc files.
4. The match is on counts, not mutation identities (NOTE-4). The workbook lists state and generation per PASS mutation, so a per-mutation match is possible. The registration did not require one.

## Review resolution (fix pass, 2026-12-11)
Lead rulings (brief 8c51331): MAJOR-1 accepted; fetch the stand-in files and rerun post hoc; keep the reviewer's extinction-cut bounds labelled; external stays `pending`.

| id | resolution | what changed |
|---|---|---|
| MAJOR-1 | **accepted** | New "Source text" section quotes p.2 (Source; Primary definition), p.3 and p.4 (Reconciliation) verbatim, with locators. Caveat 1 is struck. The fidelity move now rests on the text. The missed `sources/raw/day/` search is entered under the audit's own errors. The registration text is unchanged and the correction lives here. Reviewer's post hoc Table 1 PASS/Gens match (34,118; 723,000) reproduced in `e6_strict_posthoc.out`. |
| MINOR-1 | **accepted, and gap closed post hoc** | The scope names the stand-in (9 of 12, 4,561; 935 via well-mixed). Per the ruling, the three haplotype files were fetched and run post hoc: 66 / 73 / 796, W = 0, all equal to Table 1 and to the stand-in. |
| MINOR-2 | **accepted** | "His description of the method holds" is removed. Day's credit and the fidelity scope are limited to the final-state counts. The untested items are listed. |
| MINOR-3 | **accepted** | The G_f bullet now rests on the strict / naive / within-lineage dependence (824 / 1,322 / 1,587 / 523). It states that N5 = 189 under S1 and S2, so the extinction cut does not move G_f. |
| MINOR-4 | **accepted** | The critic S3 line and PA5 are marked descriptive: they follow from Table 1 and credit neither side. |
| MINOR-5 | **accepted** | S1 is called an audit variant ruled out by pp.1-2 in the results note and the table header. The critic bullet no longer cites "state 2 alone gives 4,474". |
| D-1 | **accepted** | The reconciliation, the PASS/endpoint match and the extinction dates are listed under "Who this helps: Day". |
| D-2 | **accepted** | "The cut … is the author's own" is replaced: the 1% rule is published and applied as published, the 0.39%-2.49% range selects the same pair, and the addition runs against Day's thesis. |
| C-1 | **accepted** | The reviewer's bounds (6,371 … 7,165; N5 270 / 329; G_f 1,111 / 912) are added as the reviewer's post hoc numbers, labelled, and summarised in the critics' bullet. |
| C-2 | **accepted** | One sentence under Critics: reproducing 1,587 does not settle which rate applies (an external/A2 question). The 386 / 777 figures are cited as the reviewer's post hoc numbers. |
| NOTE-1 | noted | Entered under the audit's own errors. |
| NOTE-2 | noted | No change. Both sides' bands were reachable. |
| NOTE-3 | noted | The smoke output was not committed. The blind-smoke claim rests on the code (l.312-319 prints shapes only). |
| NOTE-4 | noted | Caveat 4. |
| NOTE-5 | noted | External stays `pending`, and the text says why. |
| D-3 | noted | The p.3 "real biological events" quote is in "Source text". |
| D-4 | noted | The clone-genome test is named as the route that would move external. |
| C-3 | noted | It no longer applies after the post hoc run: Ara-3's own haplotype file gives 796. |
| C-4 | noted | Same as MINOR-4. |

No verdict value changes in this fix pass. Everything above is a proposal for integration.
