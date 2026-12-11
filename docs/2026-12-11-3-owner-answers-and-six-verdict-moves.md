# Milestone 16: owner answers D-51 to D-62, six verdict moves (C, B, A2e, F1a, H5, E6) and four checks that moved nothing
*2026-12-11 (evening) · stage: R4 (in progress) · L5b review `c83044d`, fix `2e92382`, integrate `2a4ee30`; F8f Arm L review `5c8b4df`, fix `ce46d2b`, integrate `bec03b6`; FMnull-S4 fix `add0ba6`, integrate `de47ea5`; claim C D-54 check `2341686`, fix `3e5786e`, integrate `b371d03`; B / A2e fix `d98e923`, integrate `ef15e68`; F1a external score `240169a`, review `4fbe6cc`, fix `88315b8`, integrate `ced7a03`; fetches `07026b0`; H5 write-up `1b25ea4`, D-54 check `f86763a`, integrate `6a627d4`; E6 registered `208d6d4`, run `77aa933`, review `59d9efa`, fix `156c1dc` `9dde4b2`, integrate `ea1add9`; L5c write-up `bf039d5`, review `3103a15`, post hoc fix `dc15167`, rerun `532d7fd`; refreshes `7d7cf1f`, `49c8a7f`*

This post covers the second half of 2026-12-11, the run the owner extended with "Run for 8 hours" (D-52): reviews #105 to #112, the owner's answers D-51 to D-62, one check still in its fix pass (L5c) and two read-only critic-venue refreshes. It follows [milestone 15](2026-12-11-1-human-map-cap-mutator-dfe-gene-flow-overlap-and-panel-sign.md) and the catch-up [milestone 15b](2026-12-11-2-catch-up-reviews-81-to-98-and-weekly-refreshes.md). Everything here comes from the files of record: `research/checks/REVIEW.md`, the `results/R4-*.md` write-ups and reviews, the claim files, `docs/research/DECISIONS.md` and `docs/research/ROADMAP.md`. Status board: https://nickallevato.github.io/evo-sim/research/status.html.

**What a reader most needs first.**
- **Six verdict fields moved. Two moves favour Day, two go against him, two sit between the sides.**
  - Against Day: claim C external `contested` -> `contradicted` (scoped, reading-dependent). Day's "decisively favors" sentence fails under every reading of his figure. In the same check, a unit error by the audit (a factor of 2 in s) was corrected, partly in his favour.
  - For Day: B internal `pending` -> `holds` (scoped to the census ceiling at the lineage duration). E6 fidelity `unverifiable` -> `accurate` (scoped): his strict LTEE count of 5,496 reproduces exactly, population by population.
  - Between the sides: A2e external and F1a external `pending` -> `contested`, leaning contradicted (scoped, very-low certainty).
  - On rule F: H5 fidelity (Hössjer, an ally of Day's case) `pending` -> `unverifiable`, the same treatment A2e fidelity got for Day's own uncited input.
- **Four checks moved nothing:** L5b (#105), F8f Arm L (#106), FMnull-S4 (#107) and L5c, which is still in its fix pass after its review accepted a BLOCKER.
- **The owner answered eleven questions (D-51, D-52, D-54 to D-62); D-53 records an earlier decision from a commit message.** The central one is D-54: a lead ruling that sets a load-bearing field now gets one fresh-reviewer check before it lands. Two checks withdrew the lead's grounds or ruling (claim C, H5). On F1a the lead's ruling followed the reviewer's recommended route. On E6 the check upheld the lead's proposed move.
- **The audit's own errors were again found in both directions.** The table below lists them. The largest cost Day a fidelity result for two months (E6). Others had favoured Day's ally Hössjer (H5) or had moved fields against Day on withdrawn grounds (claim C).

Reviews: #105, #106, #110, #111 and #112 are one combined file each (D-40). #107 is three files (the two steelmen and the correctness review were queued separately). #108 is one fresh D-54 check. #109 adds no new review file: it integrates two earlier ruling checks (EVO-83, EVO-74). The numbered reviews #105 to #112 logged 2 BLOCKER items (#105 C-1, #108 F-1) and 18 MAJOR items. The L5c combined review (not yet numbered) adds 1 BLOCKER and 2 MAJOR. #105, #106, #110, #111 and #112 report no wrong numbers. #108 corrects the figures that the factor-2 s error had affected, and the L5c review corrects three. **Every reviewer and every D-54 checker was an instance of the same model that wrote the checks. Nothing here has been peer-reviewed.** No criticality pass covered this batch; by D-38 the next one runs on the R5 draft.

## Corrections of the audit's own errors
Each row is the audit's error, not Day's or a critic's. "Favoured" means whom the error helped before it was caught. Where the write-up or review states a direction, the row gives it; otherwise it gives the reason, or says "neither".

| Error | Caught by | Favoured before it was caught |
|---|---|---|
| **Claim C, lead rulings L-R11 and L-R12.** Their grounds against Day's reading R-d were asymmetric. L-R1 was cited as a precedent although it "applied no reading rule". The chain L-R11 -> L-R14 -> L-R15 fell with them, and so did its "-1" to the reading-dependent count. The shown value carried withdrawn grounds for eight weeks | EVO-82 BLOCKER-5, upheld by the D-54 check (#108 F-1) | critics (the resolution file lists the withdrawal as a Day point). The value still moved against Day, on a different ground (F-7) |
| **Claim C, the s convention.** L5's s is twice Day's (s_L5 = 2 s_Day). The factor went unchecked across five rulings and two reviews. Corrected, Day's "~1,600 generations per fixation" figure sits at s_L5 about 0.025, inside the crossover interval, not "below s*" | #108 F-2 | critics |
| **H5, the lead's rule-F ruling.** The ruling read rule F's exempt list as open and proposed `accurate` for Hössjer's uncited E. coli rate "about 10^-10". It was asymmetric with A2e, where Day's uncited Ne had stayed `unverifiable`. Withdrawn; the owner kept the list closed (D-62) | D-54 check #111 MAJOR-1 | Hössjer (an ally of Day) |
| **H5, the audit's record of Hössjer.** HO-06 was truncated without a mark (A3). The claim title gave a point value where he gives a hedged bound (A5). "Conceded" overstated what he grants (A12). The Wright 1938 row misdescribed his footnote 6 (A13, `misread`, the audit's own). `parameters.yaml` m805 still said "paper not held" | the H5 write-up, on reading the PDF | critics (A5, A12); neither (A3, A13, m805) |
| **E6, "not held".** Day's Z23105291 text and workbook had been in `sources/raw/day/` since 2026-10-07. The registration, the feasibility note and the draft all said "not held", so the definition was taken from a paraphrase | #112 MAJOR-1 | critics ("This cost Day a fidelity check on the definition that could have been run from 2026-10-07") |
| **E6, two of three files.** L6 (2026-10-11) fetched two of the three files per population from one repository directory. The clade-aware calls were there all along. The registered run then used a stand-in for three populations whose files sat beside the nine that were fetched | the E6 re-gate; the fix pass | not stated as a direction; the gap "cost about two months" and kept the field at `unverifiable`, the value the re-count then moved toward Day |
| **E6, a one-sided escape clause.** The registered D-band escape ("unless S1 lands in A or B") favoured Day and had no critic mirror (MA-31). It was not used | #112 NOTE-1 | Day |
| **L5b, a bound it had not shown.** The registration put a single-link, unconditioned bound (TB) into counts conditioned on kept sweeps and called figures above it "impossible in the model". In the model's own dynamics the kept tails are 0.920 / 0.781 / 0.398, against bounds of 0.819 / 0.449 / 0.165. Stage 1 is inconclusive; PH-2 is open again | #105 C-1 (BLOCKER) | critics |
| **L5b, the wording of Rd-P.** Rd-P was registered as "> 90% at present" but computed at fixation 1.0. Read as worded, it is MIXED at s = 1e-3 (max 28.6), not CRITIC | #105 C-2 | critics |
| **L5c, a one-date bound.** U_B and PCB omit the 7,500 BP date of Day's pooled Neolithic sample. That date supplies 54% of the expected Neolithic chromosomes (310.9 against 265.6). Neither figure is therefore an upper bound on the count as coded | L5c review C-1 (BLOCKER) | critics ("every effect of the bound error cuts toward Day", D-1) |
| **L5c, an unregistered x3.** The code's cost projection carries a factor of 3 that the docstring formula lacks. It dropped 13 cells, among them Day's 20-year-generation sensitivity (gy20) and the s = 0.1 control. Under the registered formula all 38 cells project to 4.95 h, inside the 5 h cap. The headline "nothing settled" gave no cause, and it hid critic-side margins at s = 1e-3 (75x, 4.5e4x, 740x as computed) | L5c review C-2, D-4, K-1 | both: Day lost gy20; the critics lost the margins from the headline |
| **L5c, "both bands reachable".** At s <= 3e-3 the law-free bound PCB is below 3 in 4 of the 8 main cells, so the DAY band could not occur in the model. The "Day side miss" is now marked unreachable and kept out of side tallies | L5c review C-3, D-2 | critics |
| **F8f Arm L, an overclaim about the engine.** The MAP heading said Arm L tested "the F2#q1 mechanism under hard selection". The engine measures capacity (load), not throughput interference (throughput / demand 0.94 to 1.02 in all 13 series). The first draft also called the engine valid on a test (VL0) that covers only one branch | #106 (Part 1); the fix pass | not stated |
| **F8f Arm L, severity.** The proposed L-N move toward `contradicted` had been previewed by a reach run, so its severity is no better than the Day-side S61 result's. The move is held until Arm S is written up | #106 D1 | critics |
| **FMnull-S4, a width argument.** The write-up used the band's width to discount the one cell above it. Removed: the cell is 2.55 combined SE above the edge (3.93 on F3) and 0.39 of the DAY threshold | #107 Day-side MAJOR 1 | critics |
| **FMnull-S4, P4.** The planned pairing was not realised, so P4's direction claim is withdrawn (scored as registered) | #107 correctness MAJOR 1 | not stated |
| **D-55 notes.** Two notes were wrong and are corrected by dated lines: B's BENT band cannot move S_L, and A2e's A12 is L3, done on 2026-11-01 | the #109 integration | not stated |

## Owner decisions D-51 to D-62
The owner answered by choosing among options in multiple-choice questions put by the lead. The chosen labels are quoted verbatim; the questions are summarised in `DECISIONS.md`. In each of the eight questions where the lead marked one option "(Recommended)" (D-54 to D-57, D-59 to D-62), the owner chose that option. D-58's labels carry no such mark.

| Id | Question (summary) | Owner's answer, verbatim | Effect |
|---|---|---|---|
| D-51 | Push the two F8a pre-registration tags? | "Yes" | Tags pushed; they carry author-set dates, so they are no independent timestamp |
| D-52 | Run length | "Run for 8 hours" | The lead works until 00:54 UTC on 2026-12-12 |
| D-53 | (recorded from commit `c9695b9`) | The lead's record: "Owner decision 2026-11-26: drop the second stage. Verdict moves get the Lead review only. A rule change or publish gets an owner card before the task is scoped." | The owner's own words are not in the repository. A2e fidelity's earlier "subject to owner approval" was left uncovered (O-35), which D-56 closes |
| D-54 | A fresh-reviewer check of each lead ruling that sets a load-bearing field? | "Yes, one check (Recommended)" | Partly supersedes D-38. First use: claim C (#108) |
| D-55 | Fields resting on WEAK or BENT probes (B internal, A2e external, F1a internal, B6 external) | "Keep + 'weak probe' note (Recommended)" | Values unchanged; a visible note until the severe probes A12, A20 and B37 run |
| D-56 | B and A2e | "Integrate B and A2e; approve A2e fidelity (Recommended)" | #109; A2e fidelity `unverifiable` stands, now owner-approved |
| D-57 | Agents at once after this run | "2 local + host runs (Recommended)" | Supersedes D-22's cap of one |
| D-58 | Fetch the Hössjer PDF (H5) and the Good et al. 2017 timecourses (E6), read-only? | "Fetch Hössjer PDF (H5)" and "Fetch Good 2017 data (E6)" | Both fetched (`07026b0`); led to #111 and #112 |
| D-59 | Umbrella nodes that can be joined two ways | "Record both, field pending (Recommended)" | B3 internal stays `pending`, recorded as decided; R5 rolls up from the children |
| D-60 | Corpus cut-off for R5 | "Freeze at 2026-12-11 (Recommended)" | Later posts go to an appendix and the weekly digest and do not move R5 verdicts |
| D-61 | H8's six texts | "Fetch open ones only (Recommended)" | None fetched. Lynch 2010's free manuscript was blocked (403, a captcha); the rest are paywalled, a book, or have unverified open status |
| D-62 | Extend rule F's exempt list to the E. coli rate (H5) and LTEE Ne (A2e)? | "Keep the list closed (Recommended)" | H5 and A2e fidelity both `unverifiable`; the lead's open-list H5 ruling withdrawn |

## Claim C external: the zero is not what the mainstream model expects to miss (#108)
Day's sentence (Q276, blog 2026-01-14, ¶6): "This result decisively favors the MITTENS prediction over the Modern Synthesis expectation." The lead's earlier rulings (L-R11 to L-R15) had set aside Day's within-window reading (R-d) and taken claim C out of the reading-dependent count. The D-54 checker found their grounds asymmetric: rule RD's second sentence was used as a bar against a reading, one ground misstated the corpus, another was circular, and L-R1 was cited as a precedent although it applied no reading rule. The checker upheld EVO-82's BLOCKER-5 (F-1), and the grounds are withdrawn.
- **Move: `contested` -> `contradicted`, scoped, reading-dependent. Against Day.** Ground (F-7): under every reading of the 15,556 figure, the mainstream model's own expectation for the zero statistic is about zero. It is at most 4.7e-31 as mapped, and at most 0.36 in any cell with the strong class at s = 0.1. A zero therefore cannot "decisively favor" MITTENS over that expectation. The value holds under each of the three admissibility tests (T1, T2, T3). Under T1 it is not reading-dependent, so the reading-dependent count would fall by one; the check recommended T3 and the claim stays in the count. One alternative is recorded: if MA-33 is read as "record both, neither sets the field", the value would be `contested`.
- **For Day, in the same check.** The s-convention correction (F-2) puts his strong-selection figure at s_L5 about 0.025, inside the crossover interval. Under reading R-d′, which takes the 15,556 as within-window crossings (the post's own sense of "fixation"), the zero does exclude the comparator as Day describes it. R-d′ gets its own `supported` verdict against that comparator. Under the same reading, Day's attribution of that comparator to the mainstream (Q275) fails. The value does not depend on L5c.

## B internal and A2e external (#109, D-56)
- **B internal (neutral theory cannot rescue the shortfall): `pending` -> `holds`, scoped, reading-dependent. Favours Day.** It holds only for the census ceiling over the lineage duration (B2's content, reading S_L of Q157). No governing reading supports B's title claim over the whole lineage (RH3), and the lineage-actual reading C is `non-sequitur`. The critics' drainage concession stands beside the verdict. This reverses the effect recorded for D-15 (`non-sequitur`). D-55 adds a "weak probe" note.
- **A2e external (the LTEE rate as a ceiling): `pending` -> `contested`, leaning contradicted (scoped, very-low certainty). Between the sides.** The earlier ruling A-R5 had proposed `contradicted`. L3's registered rule moves the value one step toward Day: band B5, with the aMK 0.076 line struck, so the audit's own estimate sits below the flip. The relays' 5.6x margin keeps the lean against Day. A2e fidelity `unverifiable` stands, now approved by the owner.

## F1a external: the 19,800 divisor against bias-corrected adaptive counts (#110)
**`pending` -> `contested`, leaning contradicted (scoped as K2, reading R-cap; very-low certainty). Between the sides; the same value and lean as A2e.** The criterion foresaw one governing row. The fresh review (MAJOR-1) found that each candidate row drops a row A2e names. The lead adopted the reviewer's composite route (the Uricchio row, band C, stepped down once by L3's rule), and it is labelled post hoc.
- *For Day:* L3 keeps the field off `contradicted`. Gaya-Vidal's 22.2 and 37.9 both sit below the cap of 3T/19,807 = 38.17.
- *For the critics:* every bias-corrected row clears the cap, by 6.1x at the narrowest stacked sensitivity up to 27.9x. Band C fails only if at least 83.6% of the thinnest row is artefact.
- *Both:* all three side expectations (E-D, E-C, E-A) missed. All three are the audit's constructions, not either side's stated prediction. Quotes Q346 to Q349 are filed verbatim from the held text.

## H5 fidelity: Hössjer's paper read against the claim file (#111, D-58, D-62)
**`pending` -> `unverifiable` (rule F, closed list).** Hössjer's E. coli rate "about 10^-10" (p.2) is uncited and is not on rule F's exempt list. It sets the factor 125 in his eq. (3). The write-up proposed `accurate` on the lead's open-list reading. The D-54 check found that reading asymmetric with A2e, where Day's uncited Ne is `unverifiable`, and the owner kept the list closed (D-62).
- *For Hössjer (Day's side):* this is a citation gap, not an error. His value is 12% above the relayed 8.9e-11, which is immaterial under R1. He labels eq. (3) an upper bound, so "perhaps more in line with equation (3)" (HO-03) is compatible with Haldane's 1,500, and the audit's title ("near 15,800") overstated him. The full HO-06 sentence ends "according to equation (3).", which ties his agreement to that bound.
- *For the critics:* the one uncited input sets the factor 125.
- Open: A24 (rescore A5a, which treats the same input as `n/a`) and A25 (whether H5's internal rationale, "15,800 is 10.5x Haldane's 1,500", compares a figure with a bound).

## E6: Day's strict LTEE count re-derived from Good 2017 (#112, D-58)
Day's definition (Q351, Z23105291 p.2): "A mutation is fixed when the whole population carries it. Operationally this is the authors' haplotype-model state 2 at the final sampled time point, dated from the first generation of the final contiguous run of state 2."
- **Fidelity `unverifiable` -> `accurate`, scoped to the final-state counts. Favours Day.** Under reading S2, all 12 populations are exact: strict total 5,496, within-lineage 7,166, non-mutator sum 189, giving 1,587 generations per fixation. His PASS counts (34,118) and endpoints (723,000) match in all 12 files, and his extinction dates match Good's series. The Ara+1/Ara+3 addition (1,022 fixations) follows his published 1% rule and runs against his own thesis. A post hoc run on the three haplotype files the registered run lacked gives the same counts (not blind).
- **External stays `pending`. Points for the critics.** The 1% cut is a judgement: at 2.5%, S2 is 6,371 (+15.9%), and higher cuts reach +30.4%. G_f depends on the counting rule (824 / 1,322 / 1,587 / 523), and the majority-lineage non-mutator count gives 777 generations per fixation (post hoc). Good's own fixed set gives 12,662. 5,496 is the output of Good's model, as Day concedes on p.2; the clone-genome test would decide the external field.
- *Against the critics' side:* no named critic has addressed Z23105291. The audit's critic band missed cleanly. Its premise, that the strict column is not a faithful extraction, is refuted for all 12 populations.

## L5b: Day's zero at weak s, stage 1 (#105)
**No field moved.** C external was then `contested`. R-a and R-b keep `contradicted` (scoped) with the comment "not settled by stage 1; stage 2 needed". After the BLOCKER (above), every band is "as computed", not established.
- *For Day:* PH-2's "about 1.4 to 25 expected events" at s = 1e-3 is not refuted by stage 1. Under his > 90% wording, Rd-P is MIXED. With unrestricted dominance or 20-year generations, the bound cannot certify a zero (13.13 and 5.998).
- *For the critics:* every bracket event needs a whole-population SNP jump of about 0.85 to 0.95 between dates. The largest kept focal change is 0.123 (hard, 1e-3) and at most 0.258 in any cell. Rd-F and Rd-P (at fixation) are CRITIC as computed, with margins of about 500x.
- PH-2 is an open post hoc figure again; stage 2 is L5c.

## F8f Arm L: a hard-selection capacity cap (#106)
**No field moved; the F2 / Gc decision waits for Arm S** (soft selection at N = 1e4, still running). The N = 1e4 pair did not run (gate drop level 1), so everything is at N = 1000.
- *For Day:* a hard-selection capacity cap is real in this model at every R tested, about 0.06 to 0.30 new sweeps per generation. Under count reading (b), the number of segregating sweeps at the cap is 95 to 283, within 3x of 230 at every R; 283 falls inside Q26's "200–300" at R = e^2. This agreement is low-severity, and is recorded as one.
- *For the critics:* the human map adds no cap beyond the cost of selection: its capacity equals or exceeds free recombination's in all six pairs. Load per unit demand at the cap is 6.5 to 7.3, against ln 1000 = 6.9: Haldane's cost, with nothing left over for an active zone. Under reading (a), the quote's own words, the count is 39 to 121. The count tracks ln R, so there is no fixed 230.

## FMnull-S4: tree-incongruent sharing above the ILS rate (#107)
**No field moved.** The governing aggregate is `S4-MARGINAL` on one cell: 15.925 against a band edge of 13.770. That is 2.55 combined SE above the edge (3.93 on F3) and 0.39 of the DAY threshold (41.31). FM10 internal stays `pending` and external `contested`; FM3 is untouched. Post hoc readings by both sides are kept out of the headline and the verdict reasoning. Scally 2012 is filed verbatim from the Europe PMC text (SCAL-1 to SCAL-3), with no significant difference between ((H,G),C) and ((C,G),H) at 1 Mbp. The lead's six rulings on this load-bearing node have had no fresh check (O-34 open).

## L5c: PH-2 stage 2 (in fix)
The write-up found "nothing settled". The combined review accepted BLOCKER C-1 (the one-date bound) and MAJORs C-2 (the x3) and C-3 (DAY unreachable at s <= 3e-3), all in the table above. The review also records points for each side.
- *For Day:* restoring the 7,500 BP term likely makes Rd-S at 3e-3 MIXED, and PCB likely no longer excludes the const1e4 or Gazave PH-2 figures.
- *For the critics:* the law-free PCB excludes the Gravel and Nelson PH-2 figures under every tau-law, by 8.9e5 and 4e55 (post hoc).

A post hoc (not blind) two-date rerun of all 38 cells is running on na-workhorse (`532d7fd`). No verdict moves under any finding.

## Verdict changes
| Field | Old | New | Source | Favours |
|---|---|---|---|---|
| C external | contested | **contradicted**, scoped, reading-dependent | #108 (D-54) | critics |
| B internal | pending | **holds**, scoped, reading-dependent; weak-probe note | #109 (D-56) | Day |
| A2e external | pending | **contested**, leaning contradicted (scoped, very-low certainty) | #109 (D-56) | between; lean against Day |
| F1a external | pending | **contested**, leaning contradicted (scoped, very-low certainty) | #110 | between; lean against Day |
| H5 fidelity | pending | **unverifiable** (rule F, closed list) | #111 (D-62) | neither (citation gap) |
| E6 fidelity | unverifiable | **accurate**, scoped to final-state counts | #112 | Day |

Not moved, with the reason:
- **R-a, R-b of claim C:** not settled by L5b stage 1 (the bound was invalid).
- **F2, Gc (F8f Arm L):** L-N held until Arm S; the decision is taken once for F8f.
- **FM10, FM3 (FMnull-S4):** S4-MARGINAL moves no value.
- **E6 external:** stays `pending`; 5,496 is a model output, and the clone-genome test is not done.
- **C (L5c):** in fix; no finding moves a value.
- **B3 internal:** stays `pending` by D-59.
- **A2e fidelity:** stays `unverifiable`, now owner-approved (D-56, D-62).
- **H5 internal and external:** unchanged; A25 open.

## Who this helps
**Day.**
- His strict LTEE count, within-lineage count and 1,587 generations per fixation reproduce exactly from the public data, population by population, and his one self-correction rests on calls that reproduce (E6).
- B's census-ceiling content `holds` in his own words (B).
- The audit's asymmetric claim C grounds and its false precedent are withdrawn. The unit correction puts his strong-selection figure at the crossover, and R-d′ is recorded as source-supplied (C).
- L3 keeps A2e and F1a off `contradicted`.
- L5b's invalid bound no longer refutes PH-2. L5c's one-date bound and its unreachable "Day miss" are being corrected, both toward him.
- A hard cap of order 10^2 concurrent sweeps exists in the hard-selection model (F8f Arm L).
- His ally Hössjer's bound is compatible with Haldane's 1,500 (H5).

**Critics.**
- Claim C's "decisively favors" fails under every reading of Day's figure and every admissibility test (C).
- Every bias-corrected adaptive estimate on record clears the 19,800-divisor cap, by 6.1x to 27.9x (F1a), and the relays keep A2e leaning contradicted.
- E6's agreement is limited to the counts: the cut is a judgement, G_f depends on the rule, and 5,496 is a model's output.
- The human map adds no cap beyond Haldane's cost, and the count at the cap tracks ln R (F8f Arm L).
- L5b's bracket needs SNP jumps of 0.85 to 0.95, more than three times the largest kept move (0.258). The law-free bound excludes two PH-2 figures under any tau-law (L5c).
- Hössjer's one uncited input sets his factor 125 (H5). B's title claim over the lineage has no governing reading.

**Both.**
- In F1a, all three side expectations missed.
- At claim C, B, A2e and F1a the scoping and the "very-low certainty" labels matter as much as the values.
- In E6, no critic has answered the paper the count comes from.

## The method, stated plainly
- **D-54 checks worked in both directions.** At claim C they withdrew grounds that ran against Day, and the value then moved against him on a symmetric ground. At H5 they withdrew a ruling that favoured Day's ally. On F1a the reviewer's composite route, labelled post hoc, replaced a single-row route. On E6 they upheld a move toward Day.
- **Lead rulings without a check remain:** the six FMnull-S4 rulings on ROOT-FM (O-34).
- **Each owner answer to a marked question was the lead's recommended option.** That is recorded as a fact, not judged here.
- **Pre-registration held in L5c, but not cleanly.** A crashed gate left a window for a labelled amendment that was not taken, and the cell drops came from an unregistered factor (C-4, C-2).
- **Unchanged:** all reviewers are same-model instances; there is no peer review; and the next criticality pass runs on the R5 draft (D-38).

## Refresh (2026-12-11b and 12-11c, read-only)
No verdict changed.
- **Peaceful Science.** One new critic item: topic 18133 (Nesslig20, "Response to Will Duffy | PART III", 2026-11-10), with a Harshman reply that Nesslig20 accepts (RF-20 to RF-24). It answers Duffy's livestream points on d, the 35 M figure and MITTENS framing. Duffy's divergent-site arithmetic appears only as a relay, unchecked.
- **Reddit.** RF-25 to RF-28 are a question on parallel fixation under recombination, a person-level post, and two comments. RF-27 paraphrases MITTENS 3.0 generation counts and is unscored until read against Day's text. RF-28 is a correct neutral-allele statement.
- **Camestros and Pharyngula.** The archives from 10-14 to 11-30 were walked: nothing on topic.
- **Day.** No new Day item.
- Under D-60, material after 2026-12-11 does not move R5 verdicts.

## What stays uncertain
- **C's reading count.** The value rests on T3. Under MA-33's "neither sets the field" it would be `contested`.
- **A2e and F1a.** Both are very-low certainty. A2e's lean rests on relayed rows, and the severe probes A12, A20 and B37 have not run (D-55).
- **E6 external.** Untested. The dating rule, the clone validation and the naive 8,679 were not checked.
- **PH-2.** Unresolved until the L5c rerun; the corrected bound may cut toward Day.
- **F8f.** Untested at N = 1e4 and under soft selection (Arm S).
- **H8 fidelity.** No open copy of its six texts was found.

## Next
- Finish the L5c fix pass on the two-date rerun. Write up F8f Arm S, then take the F2 / Gc decision once.
- A fresh check of the FMnull-S4 rulings (O-34). A24 and A25 (H5). The severe probes A12, A20 and B37.
- H8 texts recorded as inaccessible (D-61). The E6 clone-genome test, if it is designed.
- The board, README and HANDOFF counts are being patched separately (board upd30).
