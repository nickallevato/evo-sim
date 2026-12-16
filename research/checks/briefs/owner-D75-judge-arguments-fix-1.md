# Brief: fix pass 1 on the judge-arguments pilot (D-75 rollout step 3, fix 1 of 2)

**Gap item:** `owner` (D-75, EVOA-144). No exit-gap field moves; no claim verdict field moves. Part 1 (EVOA-146, 23af6ad) and the combined review (EVOA-147, 59cc4f1, `research/checks/results/REVIEW-D75-pilot-combined.md`) are approved. The review's pass line is "yes after fixes". After this pass, the lead checks it. If it is clean, rollout step 4 (the Monday routine step) comes next. Do not start step 4 here.

**Lead rulings on the review's four skill findings (final; apply them as written):**
- **(a) Missing lookup: open an object.** Accept the review's five conditions: dedup check stated in `note`; `statement` worded as the test with its null; `resolution: lookup`, `status: blocked`, `blocked_on` naming the input; not in `compute-manifest.md`; same route on every side. **No `new_claim:` on post-freeze objects.** Drop it from M-938 (C5).
  - **Amended 2026-12-16 (EVOA-148):** `math_map.py --lint` requires `used_by` or `new_claim` on every object, so the line above cannot pass the gate. Replace it: a post-freeze object keeps `new_claim:`, and its value starts with "post-freeze (D-60), appendix only:" (the review's C5 alternative). It proposes no hierarchy node. Apply this to M-938 and the new object. No tool change.
- **(b) "If there truly is none":** accept. Add the review's test to step 1: `none` only if the conclusion holds or fails whatever value any quantity takes. A comparative or adequacy term ("more", "closer", "enough", "failed to", "can't") implies an inequality.
- **(c) A judgement citing an object the source-map row does not list:** allowed. The `note` must say "source-map row lists no object". The `arg_map.py show` change is not in scope (idea, not queued).
- **(d) Stale "M-933 still open":** leave the 12-13 digest as it is. Append one dated line to the 12-16 digest: "Correction 2026-12-16: M-933 was settled 2026-12-15 (840e972)."

**Deliverable: one fix pass that answers every finding in the review:**
1. **C1 / D3 / K4 (MAJOR):** under ruling (a), open a lookup object for AR-db478e (dd@L5), at the same depth as M-938. Write the test with its null, and block it on the essay "An Unresolved Crisis" being held. Re-point AR-db478e's `record` to it, and give its `implied` line the named test. If you find a real dedup argument for M-934 instead, state it in the note and keep M-934. Then say which you chose and why in the report.
2. **C2 / D1 / K2:** AR-747d91 note lists the four sub-readings (a1, a2, b-strict, b-loose), each with its value. Name (a1) as the most defensible reading and mark it "supports, trivially (one species-wide count)". Put "premise fails" only on (a2).
3. **C3:** reword the "about 7%" clause as the review's fix gives it (d_XY not held; π-scale, one held locus).
4. **C4 / D4:** M-938's test, AR-fab6cf's `implied` and the digest cell. Closer to *Gorilla* than to *Pan* and to every hominin lineage, beyond the ILS rate. Name tract length as the second question. Mark "absent outside Africa" as the relay's premise, not part of the test.
5. **C5:** prefix M-938's `new_claim:` with "post-freeze (D-60), appendix only:" (ruling a, as amended).
6. **D2:** quote gor@L1 ("Well, that's a bit awkward, if it turns out to be true.") in the AR-fab6cf note and in M-938's Day position.
7. **K1:** AR-0092fd note: the sentence's consequent ("same under the skin … nonsense") is outside the mapped quote and is not tested. M-933 does not hold d_XY.
8. **(c):** add "source-map row lists no object" to the notes of every judgement whose `record` the row does not list.
9. **(d):** the correction line in the 12-16 digest.
10. **Skill text:** apply rulings (a), (b) and (c) to `.claude/skills/judge-arguments/SKILL.md`, one or two lines each. Keep it short.
11. Update the 12-16 digest's "Judged this week" table to match.

**Allowed paths:** `docs/research/math/judgements.yaml`; `docs/research/math/objects.yaml` (edit M-938; append one new object); `docs/research/math/arguments.yaml` and `docs/research/math/ARGUMENTS.md` (regenerate only); `docs/digest/2026-12-16.md` (the "Judged this week" table and one appended correction line only); `.claude/skills/judge-arguments/SKILL.md`. Nothing else. If a gate needs another file, stop and report which one.

**Skill:** `judge-arguments` (as amended by item 10), `docs/research/math/MATH-TEAM.md`, the verdict rule in `AGENTS.md`. Same fields, wording and depth on every side (hard rule 1).

**Budget:** at most 2 commits. This uses fix pass 1 of 2. Local only, seconds of CPU. No host runs, no simulations.

**Stop when:** committed and pushed to `research`, with `arg_map.py index` (rc 0), `math_map.py --lint`, `research/checks/lint_research.py` and `exit_gap.py --lint` passing; OR an input is missing (report it); OR the work would touch a path outside the list.

**Not in scope:** rollout step 4; the backlog slice; `arg_map.py` or other tooling; source maps, claim files, verdict fields; the 12-13 digest; routine settings.

**Commit trailer:** `Gap: owner` (body cites D-75) plus the attribution lines your issue gives you. Explicit paths only, never `git add -A`, never `--no-verify`. Report ≤300 words: commits, one line per review finding (fixed / how), the C1 route chosen, gates.
