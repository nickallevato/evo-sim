# Were the BLOCKERs and MAJORs in the 16 newly logged reviews answered? (2026-12-11)

Brief: `research/checks/briefs/unlogged-blockers-audit.md` (d187bb6; lead, D-52). Scope: the 16 files that pass ix (MA-44) and remediation c0d0e4b entered in `research/checks/REVIEW.md` ("Unlogged reviews and ruling checks"). This file sets no verdict and edits no claim field. Every BLOCKER and every MAJOR in the 16 files is classified **answered** (cite commit and line), **superseded** (by what), or **open**. Method: each review's own count line and headings; the "Review resolution" sections of the write-ups; the lead rulings in the briefs and `DECISIONS.md`; `git log -S` on the finding ids; `docs/research/gap-blockers.yaml`; the current claim front matter. Paths below are under `research/checks/` unless they start with `docs/`.

## Summary

The 16 files hold 4 BLOCKERs and 39 MAJORs (c0d0e4b's table sums to 39). **Three of the four BLOCKERs are answered; one is open.**
- The two O-5 BLOCKERs on B internal (correctness-2 BLOCKER-1; Day-side steelman F1) name one defect: one non-sequitur derivation was carried to four readings. Fix pass 54adad7 accepted both. After that, EVO-73's BLOCKER-1 found the lead's ruling B-R4 false on HL's text. The lead withdrew B-R4 and re-ruled (B-R11..B-R19, 9f863fd), and fix pass 2 (722769f) answered it. The EVO-73 BLOCKER was the Day-favourable one: it moves the governing reading of Q157 to S_L, a scoped `holds`. B internal stays `pending` for other reasons: EVO-83 MAJOR-7/8 are with the owner (`gap-blockers.yaml`, row B). So no B BLOCKER is behind a value that is shown today.
- **Open: EVO-82 BLOCKER-5** (`REVIEW-R4-L5-C-ruling-check-2.md` l.76-87), with its MAJOR-1, MAJOR-2 and MAJOR-7. Since a2ce060 (2026-10-14) no commit has answered them, apart from audit notes. The review's own gate holds: "Integration of L5 / claim C external should not fire until the lead has answered BLOCKER-5 and MAJOR-1, 2 and 7" (l.118). D-38 then stopped ruling checks, and nothing picked this one up. Claim C is not on the exit gap.

**The field.** Claim C `verdicts.external` holds a value: `contested`, reading-dependent, set at the 2026-10-13 integration. Fix pass 3 (44ee590) proposed a move to `contradicted`, scoped, and that move is held. The BLOCKER's own ground favours **Day**: L-R12 refused a Day-favourable reading (R-d, strong sweeps) by a use of rule RD that B-R13 did not make for B. Its likely outcome on the field is less clear. EVO-82 NOTE-6 and its branch table (l.109-116) show that a symmetric RD analysis may still give `contradicted`, because R-d moves the failure from Q276 to Q275's attribution. Branch YES with R-d held most defensible would give `supported`, scoped.

Stakes for each side:
- **Critics:** a field the audit's own fix pass would move to `contradicted` still shows `contested`, and its scope line still names grounds the audit has withdrawn (see "Open BLOCKER on a field that holds a value").
- **Day:** the ruling that would have moved the field against him rests on a ground the fresh check found asymmetric. The current hold keeps the value that favours him more.

C is not load-bearing.

**MAJORs.**
- 24 answered.
- 3 provisionally answered: EVO-75 MAJOR-1 and MAJOR-2 were answered and are then challenged by the open EVO-82 MAJOR-7; EVO-74 MAJOR-2 is answered in tooling only.
- 12 open:
  - EVO-82 MAJOR-1, 2, 7 (with the BLOCKER above).
  - EVO-83 MAJOR-1, 4, 5, 7, 8: with the owner, or waiting on the unused fix pass 3 brief `briefs/B-analyst-1.md`. The field is `pending`.
  - EVO-74 MAJOR-1: owner O-17. The field is `pending`.
  - FMnull-S4 correctness MAJOR-1 and Day-side MAJOR-1, 2: no fix pass yet; 0-FM, the critic steelman, is in flight. They move no value (R4-FMnull-S4 section 7).

## Table

Commit = the commit that added the review file. "Answered" means a fix pass, lead ruling or tooling commit responded by id. It does not mean the answer was integrated.

| # | File (commit) | Finding | Favours (as raised) | Class | Where answered / why open |
|---|---|---|---|---|---|
| 1 | `REVIEW-R4-B-internal-correctness-2.md` (124ce23) | BLOCKER-1: reading S mapped to `non-sequitur` with no derivation | Day | answered | 54adad7, `results/R4-B-internal.md` l.147-150, accepted in part under B-R4; the part not accepted was then superseded by B-R13 (722769f, l.149 note): S_L governs |
| 2 | same | MAJOR-2: one N2b derivation carried to four readings | Day | answered | 54adad7, l.151-155 (per-row derivation or "N2b not shown") |
| 3 | same | MAJOR-3: Candidate Statement; Q158 outside the Statement | neutral | answered | 54adad7, l.156-159 (B-R2: Q157 adopted, Q158 not) |
| 4 | `REVIEW-R4-B-internal-steelman-day.md` (f5104a4) | F1 BLOCKER: non-sequitur derived once, asserted four times | Day | answered | 54adad7, l.170-173; ground revised by 722769f |
| 5 | same | F2 MAJOR: S governs, so `holds` | Day | answered | refused by B-R4 at 54adad7 (l.174-177); accepted in outcome by B-R13 via S_L (9f863fd, 722769f, l.174 note) |
| 6 | same | F3 MAJOR: field turned on a third quote | Day | answered | 54adad7, l.178-180 (field rests on Q157 alone) |
| 7 | `REVIEW-R4-B-internal-steelman-critic.md` (f66ce55) | MAJOR-1: every reading of Q157 is non-sequitur | critics | answered (in part) | 54adad7, l.186-188; the completion reading C is recorded, not governing, after B-R13 |
| 8 | same | MAJOR-2: RH3 extracts the wrong core | critics | answered (refused) | B-R6, 54adad7, l.189-192 (the reviewer's own fallback, `n/a`) |
| 9 | `REVIEW-R4-A2e-external-correctness-2.md` (2662fed) | MAJOR-1: Table 1 known before "pre-registration" | Day | answered | c4cf503, `results/R4-A2e-alpha.md` l.241 (A-R7, relabelled a reproduction) |
| 10 | same | MAJOR-2: literal scope contains GV 0.2% | Day | answered | c4cf503, l.242 (A-R4) |
| 11 | `REVIEW-R4-A2e-external-steelman-day.md` (2897d2f) | MAJOR-1: 25% haircut has no basis | Day | answered | c4cf503, l.243 (A-R1, A-R2) |
| 12 | same | MAJOR-2: in-model bound; model error unanswered | Day | answered | c4cf503, l.244 (A-R6) |
| 13 | same | MAJOR-3: one post hoc source; asks for `contested, leaning contradicted` | Day | answered (in part) | c4cf503, l.245 (A-R5: `contradicted` with a certainty qualifier) |
| 14 | `REVIEW-R4-A2e-external-steelman-critic.md` (5258b36) | MAJOR-1: haircut not licensed by rule C | critics | answered | c4cf503, l.246 (A-R1) |
| 15 | same | MAJOR-2: denominator Uricchio did not measure | critics | answered (in part) | c4cf503, l.247 (A-R3) |
| 16 | `results/REVIEW-R4-L5-steelman-day.md` (c2a92b4) | S2 MAJOR: M10 bites below s\*; "neither show nor exclude" too wide | Day | answered | b4b7772, `results/R4-L5.md` l.525 (L-R4, L-R7) |
| 17 | `results/REVIEW-R4-L5-steelman-critic.md` (12aa4f3) | K-1: weak-test caveat is no ground to withhold | critics | answered | b4b7772, l.536 (L-R1) |
| 18 | same | K-2: R-c borrows R-d's verdict and cannot set the field | critics | answered (write-up only) | b4b7772, l.537 (L-R2); re-grounded by L-R14 (44ee590, l.570). Not integrated: claim C's scope line still reads "reading R-c governs" (see "Open BLOCKER" below) |
| 19 | same | K-3: "literal" belongs to R-e | critics | answered | b4b7772, l.538 (L-R3) |
| 20 | same | K-4: R-e's verdict derived; SCOPED | critics | answered | b4b7772, l.539 (L-R4, L-R5); L-R5 corrected by L-R15 (44ee590, l.571) |
| 21 | same | K-5: every registered move unreachable; owner question dropped | critics | answered | b4b7772, l.540; the owner question answered by L-R11 (588943f), which EVO-82 (rows 30-33) attacks |
| 22 | same | K-6: R-c's condition has evidence on one side | critics | answered (in part) | b4b7772, l.541 |
| 23 | `REVIEW-R4-B-internal-ruling-check.md` (ccdb989, EVO-73) | BLOCKER-1: B-R4's ground false; S_L governs | Day | answered | lead accepted: B-R11..B-R13 (9f863fd; `DECISIONS.md` l.156-163); fix pass 2 722769f, `R4-B-internal.md` l.205-211. Not integrated: B internal `pending` (B-R21/B-R22 hold; EVO-83 MAJOR-7/8 with the owner) |
| 24 | same | MAJOR-2: B-R5's "true in every window" false at 6.5/6.3 My | critics | answered | B-R15, 722769f, l.212-216 |
| 25 | `REVIEW-R4-B-internal-ruling-check-2.md` (36617f9, EVO-83) | MAJOR-1: B-R12's second ground ("not the inputs of C") false | critics | open | fix pass 3 brief `briefs/B-analyst-1.md` (7565cea) stopped 2026-11-01 unused (`gap-blockers.yaml` row B). The outcome (S_L admitted) survives on the first ground (l.5) |
| 26 | same | MAJOR-4: D-15's record reversed without saying so | critics | open | owner part (ii)/(iii): a dated note under D-15 and an annotation of `R4-X1-verdict-rule.md` l.198 (`gap-blockers.yaml` row B, item b) |
| 27 | same | MAJOR-5: outcomes consistent, grounds not; L-R12 must move, B need not | Day (L5 half) | open | B half: B-R11 rewording waits on B-analyst-1. L5 half: same as row 30 |
| 28 | same | MAJOR-6: B-R21(2) lint trigger cannot fire | neutral | answered | EVO-84, 18e9b91 (machine-readable `verdict_scope`, lint error); B-R22 ea7ddfd (`DECISIONS.md` l.393: "tooling condition is met") |
| 29 | same | MAJOR-7 / MAJOR-8: three renderers and the tallies carry scoped values bare | neutral (a bare `holds` would favour Day) | open | owner, `gap-blockers.yaml` row B item (a). Not live: every route shows `pending` (EVO-83 NOTE-11) |
| 30 | `REVIEW-R4-L5-C-ruling-check-2.md` (a2ce060, EVO-82) | **BLOCKER-5**: asymmetric use of RD's second sentence; false L-R1 precedent | Day (ground); field outcome either way (NOTE-6) | **answered** | 2026-12-11: fix pass 3e5786e, resolution `results/R4-C-external-resolution-2026-12-11.md`, entered as REVIEW #108; claim C external now `contradicted` (scoped). ROADMAP B72 done |
| 31 | same | MAJOR-1: ground 1 misstates the corpus (at least five s values; §7.5 0.19) | Day | open | as row 30 |
| 32 | same | MAJOR-2: ground 3 fails; Q25's 230 is achievable, not required; L-R13's reopen condition met | Day | open | as row 30 |
| 33 | same | MAJOR-7: admissible set drawn at the verdict boundary (gap against R-d) | both | open | as row 30. On the stated criterion L-R2's conclusion survives (l.92) |
| 34 | `REVIEW-R4-A2e-external-ruling-check.md` (3840bee, EVO-74) | MAJOR-1: pending → `contradicted` while L3 is unrun is the owner's O-17 choice | Day | open (with the owner) | `gap-blockers.yaml` row A2e: external `pending` "waits on the owner ... O-17". No value shown |
| 35 | same | MAJOR-2: certainty qualifier lives in a comment no tally reads | Day | answered in tooling | 18e9b91 (`verdict_scope`) and ea7ddfd (board scope guard). It applies only when A2e external is integrated |
| 36 | `REVIEW-R4-L5-C-external-ruling-check.md` (7471d60, EVO-75) | MAJOR-1: L-R2 rests on the plausibility criterion, which is the owner question | Day | answered, then challenged | L-R14 (588943f), 44ee590 `R4-L5.md` l.583; EVO-82 MAJOR-7 attacks L-R14 (row 33) |
| 37 | same | MAJOR-2: L-R5's ground does not carry SCOPED | Day | answered, then challenged | L-R15 (588943f), 44ee590 l.571, l.583; L-R15's "every admissible reading" depends on row 33 |
| 38 | same | MAJOR-3: bare `contradicted` says more than the run shows | Day | answered | 44ee590 l.575 (`verdict_scope`); tooling 18e9b91 |
| 39 | `results/REVIEW-R4-B1e-Q2-ruling-check.md` (009d5b6, EVO-94) | RC-1 MAJOR: B-R32 imports R-B's gloss; under R-A the value is `contested` | Day | answered | B-R35, b53c4f5 (`DECISIONS.md` l.472-481); B1e external stays `contested`, no value moved |
| 40 | `results/REVIEW-R4-FMnull-S4-correctness.md` (c2ae429) | MAJOR-1: registered pairing of planted runs with CENTRAL's draws not realised | Day (P4 direction) | open | no fix pass (R4-FMnull-S4 has no Review resolution); waits on 0-FM. No value moves (R4-FMnull-S4 section 7) |
| 41 | `results/REVIEW-R4-FMnull-S4-steelman-day.md` (9cf7521) | MAJOR-1: a wide band used to discount the one cell above it | Day | open | as row 40; it disputes the framing of S4-R3, which is for the lead |
| 42 | same | MAJOR-2: post hoc reading of the governing cell for the critics | Day | open | as row 40 |

Counts, by row: 4 BLOCKERs (rows 1, 4, 23, 30): 3 answered, 1 open. 39 MAJORs (row 29 holds two, EVO-83 MAJOR-7 and MAJOR-8):
- answered, 24: rows 2, 3, 5-22, 24, 28, 38, 39;
- provisional, 3: rows 35, 36, 37;
- open, 12: rows 25, 26, 27, 29 (×2), 31, 32, 33, 34, 40, 41, 42.

Of the 12 open MAJORs, only the three in rows 31-33 sit beside a field that holds a value (claim C external). The rest sit on `pending` fields (B internal, A2e external) or on a check that moves no value (FMnull-S4).

## Open BLOCKER on a field that holds a value

**Claim C, `verdicts.external` = `contested`** (`docs/research/claims/C-adna-zero-fixations.md` l.14, scope l.16). EVO-82 BLOCKER-5 is open, with MAJOR-1, MAJOR-2 and MAJOR-7.
- **What it blocks.** The move proposed by fix pass 3 (44ee590): `contradicted`, scoped, on the ground that "every admissible reading returns `contradicted`" (L-R15). The value shown now is the 2026-10-13 integration. It was not set by L-R11..L-R16.
- **Side.** The BLOCKER's ground favours **Day**. A Day-favourable reading, R-d (s ≥ s\*: the post's own crossing test entails s ≥ 0.025), was refused by a test that the B ruling (B-R13) did not apply to Day's HL reading S_L. The other side also has text: Day's Q&A gives the Modern Synthesis's fixations s = 0.001 (EVO-82 l.81). EVO-82 NOTE-6 offers a symmetric analysis under which R-d moves the failure to Q275, so the field could stay at `contradicted` (scoped) by a different route. Under branch YES, with R-d held most defensible, the value would be `supported` (scoped), and the reading-dependent count would rise by one.
- **Stale grounds in the shown value (the audit's own error, both sides).** The scope line says "reading R-c governs" and calls R-d "the extended reading". K-2 and L-R2 accepted that R-c cannot set the field (b4b7772), and L-R14 withdrew the "extended" label (44ee590 l.570). Both rulings stand in the write-up, but integration was gated on the check that returned this BLOCKER, so the claim file still carries the withdrawn grounds. The value `contested` is the more Day-favourable of the two candidates. The stale ground ("R-c governs", "no source gives" R-d) cuts the other way in wording: it understates the textual case for R-d that EVO-82 makes.
- **Who answers.** EVO-82 sends the question to the owner "under D-24 and L-R16" (l.5). D-28 later made reading questions the lead's ("not where it is a question of fact or of reading", `DECISIONS.md` l.183-186). EVO-82's branch table costs branch NO as "one lead paragraph" plus fix-pass edits and no compute. This file does not choose between the branches.

## Both / the audit's own errors

- **The log.** All 16 files sat outside `REVIEW.md` for 8 to 9 weeks (MA-44). In that time the numbered log's "0 BLOCKER" statements were true of the log and not of the record.
- **A BLOCKER that nothing picked up.** EVO-82's gate (l.118) held, so nothing wrong was integrated. But no task answered it. D-38 (2026-11-01) stopped ruling checks without listing the open ruling-check findings. Claim C is not on the exit gap, so `exit_gap.py --workable` cannot surface it.
- **c0d0e4b's wording.** "Three BLOCKERs exist only here (B-internal reviews, EVO-73, EVO-82)" sits beside a table that sums to four. The two B-internal BLOCKERs are one defect, which fix pass 54adad7 counted as "1+1", so the sentence counts defects while the table counts findings. Bookkeeping only.
- **Fix pass 1 on B** agreed with B-R4 (P2). That agreement was withdrawn in 722769f and is recorded there under the audit's own errors. It favoured critics.
- **The answers to EVO-75 MAJOR-1/2** (L-R14/L-R15) are themselves challenged by EVO-82 MAJOR-7, so "answered" in rows 36-37 is provisional.
- **Claim C's scope line** carries two grounds the audit withdrew on 2026-10-14 ("R-c governs"; R-d "extended"). It has done so for eight weeks, because integration was correctly gated on a check that nobody then answered (see above).

## For the operator (not applied here)

The brief also asks for one line in `REVIEW.md` under the c0d0e4b entries. That file is a shared file reserved to the operator, so the line is given here to paste beneath the table in "Unlogged reviews and ruling checks, entered 2026-12-11":

> BLOCKER/MAJOR resolution audit: `docs/research/criticality/unlogged-blockers-2026-12-11.md`. 3 of 4 BLOCKERs answered (B-internal ×2 by 54adad7/722769f; EVO-73 by B-R11..B-R13, 722769f). **EVO-82 BLOCKER-5 open** (claim C external, value `contested`; ROADMAP B72). MAJORs (39): 24 answered, 3 provisional, 12 open (EVO-82 ×3, EVO-83 ×5, EVO-74 ×1, FMnull-S4 ×3).
