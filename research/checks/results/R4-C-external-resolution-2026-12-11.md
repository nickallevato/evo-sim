# Claim C external: review resolution (fix pass, 2026-12-11)

Analyst, skill `fix-pass`, brief `research/checks/briefs/C-external-fix-pass.md` (1395d27). This file answers, by id, every BLOCKER, MAJOR and MINOR of the D-54 fresh check `REVIEW-R4-C-external-ruling-check-3.md` (2341686; 1 BLOCKER, 3 MAJOR, 5 MINOR, 3 NOTE). It also answers EVO-82 (`research/checks/REVIEW-R4-L5-C-ruling-check-2.md`, a2ce060) BLOCKER-5, MAJOR-1, MAJOR-2 and MAJOR-7. The lead's six rulings in the brief are applied as written. No new run and no script. The only new numbers are halvings and doublings of committed figures (the s convention).

**Files changed:** `docs/research/claims/C-adna-zero-fixations.md` (front matter, Statement, R4 L5 resolution paragraph and Readings table, L5b note); `research/checks/results/R4-L5.md` (status-line note, new sections 9a "s convention" and 9b "L-R11 and L-R12 grounds withdrawn", both post hoc). Not touched: REVIEW.md, QUEUE.md, RESULTS.md, README, HANDOFF, gap-blockers, board, argmap, quotes files, ledgers (integration does those).

**On the value.** The fix-pass skill says a fix pass changes no verdict value. The brief's ruling 4 sets claim C `verdicts.external: contradicted` in this pass, and the brief governs. The move is the lead's ruling, applied here; integration still does the counts, defeaters and board.

## The value, plainly

`contested` → **`contradicted`, scoped, reading-dependent.** **This moves against Day.** The ground is D-54 F-7. Q276 says the zero "decisively favors the MITTENS prediction over the Modern Synthesis expectation" (blog 2026-01-14, ¶6). The mainstream model's own expectation on the zero statistics is about zero under every reading of the 15,556: at most 4.7e-31 as mapped, at most 0.36 in any cell with its strong class moved to s = 0.1, and at most 7.2e-3 with the open PH-2 bracket scaled to F = 4.49.

*The Day-side steelman's strongest point, beside it (D-54 §3 points 1-2):* the post uses one word, "fixation", for both sides of its test. Day applies "~1,600 generations per fixation under strong selection" to the 20 million. In L5's units that is s about 0.025, inside the crossover interval at the post's own 20-y clock. On that reading (R-d′) the zero does exclude the comparator as Day attributes it, and the audit's earlier grounds for refusing the reading were wrong. What the point does not reach: under R-d′, Q275 attributes to the Modern Synthesis about 15,500 strong within-window crossings per window. The mainstream model does not hold that: its coding strong class is about 1.26 per window.

## D-54 fresh check (REVIEW-R4-C-external-ruling-check-3.md)

**F-1 (BLOCKER, upholds EVO-82 BLOCKER-5). Accepted (lead ruling 1).** The grounds of L-R11 (1-3) and L-R12 (both bullets) are withdrawn in R4-L5 section 9b and in claim C's "Resolved 2026-12-11" line. L-R1 is recorded as no precedent. The chain L-R11 → L-R14 → L-R15 falls with them, and so do its "no reading-dependence" and "-1". The value survives on F-7, not on those grounds. Audit's own error; both sides are affected.

**F-2 (MAJOR, s convention). Accepted (lead ruling 3; the lead verified both conventions, and I checked `l5_adna_power.py` l.217 and Q45's text).** s_L5 = 2 s_Day is stated once in R4-L5 section 9a (post hoc), with a conversion table. R-a, R-b, the gap and L-R11 ground 1 are restated there in both units. Claim C's Readings table gives every s in both units. Consequences, both sides: Day's 0.01 is the gap (s_L5 0.02), not R-b. The 1,600 figure is 0.025, not "below s\*". L-R13's 0.03 threshold is 0.015 in Day's units. One line also states that L5c's s grid is in L5 units (ruling 6; L5c imports `l5.sel`).

**F-3 (MAJOR, the shown value had no live ground). Accepted.** The field's route is now stated: RD as written (ruling 2), outcomes 1, 2 and 3a, all `contradicted`. The withdrawn "R-c governs" and "extended" grounds are marked as superseded, and the YAML stale-grounds comment of e487f2c is gone. The `verdict_scope` line was rewritten from D-54 §5.

**F-7 (MAJOR, the symmetric ground). Accepted.** It is the stated ground in claim C's front-matter comment, scope line and resolution paragraph, and in the Readings table's Q275 and Q276 columns.

**F-4 (MINOR, R-d′'s textual hook). Accepted.** R-d′ is stated as source-supplied through the post's single sense of "fixation", with Q275 at ¶4 and Q55 joined by "To test these competing predictions" (¶5; exact substring checked 2026-12-11). Its floor is 0.025 / 0.0126 in 350 generations. It is admitted under T3.

**F-5 (MINOR, EVO-82's L-R1 wording). Accepted.** R4-L5 9b uses the check's words: "L-R1 applied no reading rule; its effect went against Day, but not through RD."

**F-6 (MINOR, L-R12 bullet 1 right about one argument, wrong to stop there). Accepted.** The first-sentence RD test is now run on the quoted pair (claim C, outcomes 1-4).

**F-8 (MINOR, Q275/Q276 missing from Statement). Accepted (ruling 5).** Both quotes are filed verbatim in claim C's Statement, each with its locator (¶4, ¶6), date (2026-01-14), Q id and RH tag. Both were checked as exact substrings of the held text.

**F-9 (MINOR, give both clocks). Accepted.** The scope line and the Readings table give s\* at 25 y (0.03-0.05) and at the post's 20 y ((0.02, 0.03]), in both units. M10 is given at 25 y and 20 y.

**Wrong numbers (D-54 §6). Accepted.** The "s ≈ 0.012 below s\*" figure becomes 0.025 in L5 units (9a). "Day's 0.01" as R-b becomes the gap. The L-R13 threshold is 0.015 in Day's units. The floor is 0.0126 / 0.0157 in Day's units. The mainstream remap "0.023 to 0.32" is a range of medians, with a cell maximum of 0.36 (9a, last bullet).

**NOTEs.** F-10 (shared root): recorded in the scope line and in a "Shared root" sentence in claim C. F-11 (raw corpus present): used to check Q275/Q276 here. Filing the §7.5 / s = 0.01 sentences verbatim in quotes-day is left to integration. F-12: the value does not rest on R-a or R-b, as stated in the claim C comment.

## EVO-82 (REVIEW-R4-L5-C-ruling-check-2.md)

**BLOCKER-5. Accepted as D-54 F-1 states it (ruling 1).** It defeats the grounds, not the value. See F-1 above.

**MAJOR-1 (ground 1 misstates the corpus). Accepted.** Ground 1 is withdrawn with L-R11. In place of one test chosen at the boundary, the three admissibility tests T1 / T2 / T3 are recorded in claim C with their outcomes. The value is `contradicted` under each. Under T1 it is not reading-dependent; under T2 / T3 it is. §7.5's 0.014-0.19 (0.028-0.38 in L5 units) is recorded in the R-d row as concessive, on another object.

**MAJOR-2 (ground 3 circular; L-R13's third reopen condition fired). Accepted.** Ground 3, L-R12's second bullet and R4-L5 l.400's "outside the regime of the model that produced the number" are withdrawn (9b). The firing is recorded there, with EVO-82 MINOR-3's corrected numbers (42,251; 120-184x at 25 y, 96-147x at 20 y) in case they are cited again.

**MAJOR-7 (admissible set drawn at the verdict boundary). Accepted.** Each test is applied once to R-a, R-b, the gap and R-d alike (claim C Readings table, "Admitted under"). After F-2 the gap's s_L5 = 0.02 is Day's own 0.01, so it is sourced under T2. Only its hard-mode 0.03-0.05 part has no source except §7.5 or the 1,600. The field no longer depends on where the admissible set is cut (F-7).

## For the lead and integration (not done here)

- **Which test.** The brief records T1 / T2 / T3 and keeps C in the reading-dependent count (ruling 4). That is the T2 / T3 outcome. The brief does not name a test, so the claim file records all three and states that the count follows T2 / T3, which is the check's T3 recommendation. If the lead means T1, the count falls by one.
- **Integration.** REVIEW.md entry for this pass. Counts in HANDOFF, README and the argmap README (C external stays reading-dependent; the value is now `contradicted`). Defeaters d467-d469, which encode the old readings. The §7.5 and s = 0.01 sentences of Z18167588 go into quotes-day verbatim (the raw text is now held, F-11). The board, after the field moved (scope_guard).
- **Alternative outcome recorded:** under MA-33's "record both, neither sets the field" (not the rule as written), the value would be `contested`.

## Who this helps

*Day:* the asymmetric grounds (L-R11 / L-R12) are withdrawn, and the false L-R1 precedent with them. The unit correction puts his "strong selection" figure at the crossover. R-d′ is recorded as source-supplied, with its own `supported` verdict against the attributed comparator, and the claim stays reading-dependent. *Critics:* the value moves to `contradicted` on a ground that holds under every reading and every admissibility test, and it does not depend on L5c. *Both / the audit's own errors:* the factor-2 s convention went unchecked across five rulings and two reviews. The shown value carried withdrawn grounds for eight weeks. A ruling cited a precedent that applied no reading rule. EVO-82 misdescribed claim C's Statement.
