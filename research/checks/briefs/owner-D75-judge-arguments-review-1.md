# Brief: combined review of the judge-arguments pilot (D-75 rollout step 3, part 2 of 2)

**Gap item:** `owner` (D-75, EVOA-144). No exit-gap field moves; no claim verdict field moves. Part 1 is approved (EVOA-146, commit 23af6ad, brief `owner-D75-judge-arguments-analyst-2.md`). If this review passes, rollout step 4 (the Monday routine step) comes next. Do not start it here.

**Deliverable:** one fresh combined review (D-40), `research/checks/results/REVIEW-D75-pilot-combined.md`, of the six judgements in `docs/research/math/judgements.yaml` (AR-4947c5, AR-db478e, AR-fab6cf, AR-0092fd, AR-747d91, AR-6f3e6a), the new object M-938 in `objects.yaml`, and the "Judged this week" table in `docs/digest/2026-12-16.md`. Sections:
1. **Correctness:** for each judgement, check `implied` against the quoted source text (`arg_map.py show <id>`, the source map, `sources/quotes-*` by id). Check `arithmetic` and `math_support` against the skill and the verdict rule (R1, C, RD, U). For each RD note, check that every plausible reading is listed and that the most defensible reading is named. For the three M-933 rows, check the claims made about the M-933 record (`records/M-933.py`/`.json`; re-run it locally if it runs in seconds) and check the "about 7%" figure. Check that M-938 is a valid, non-duplicate object under the dedup rule.
2. **Day-side steelman** and 3. **critic-side steelman**, of equal depth (hard rule 1). Is any judgement too generous or too harsh to one side, compared with how the same fields are used for the other? AR-db478e is an ally row. Is it judged at the same depth as Day's relay?
4. **Rule on the pilot's four skill findings**, each as a reviewer recommendation (the lead rules once): (a) a missing *lookup* in the implied maths: open an object (as with M-938) or note it only; (b) a test for "if there truly is none"; (c) a judgement citing an object that the source-map row does not list (M-934 on AR-db478e); (d) the stale "M-933 still open" line in the 12-13/12-16 digests.
Severity labels BLOCKER/MAJOR/MINOR/NOTE. End with one line: does the pilot pass, so that rollout step 4 can start (yes / yes after fixes / no)?

**Allowed paths:** `research/checks/results/REVIEW-D75-pilot-combined.md` (new). Nothing else. Do not fix what you find; the fixes go in a fix pass.

**Skill:** `review-correctness` + `review-steelman` (one file, D-40). Read `.claude/skills/judge-arguments/SKILL.md`, `docs/research/math/MATH-TEAM.md` and the verdict rule in `AGENTS.md` for the standard.

**Budget:** 1 commit; 2 fix passes left for the pilot. Local only, seconds of CPU. No host runs, no simulations.

**Stop when:** the review is committed and pushed to `research`; OR an input is missing (report it); OR the work would touch another path.

**Not in scope:** fixing judgements; editing the skill, `arg_map.py`, source maps, claim files or digests; the backlog slice; routine settings; a review of the step-2 tooling.

**Commit trailer:** `Gap: owner` (body cites D-75) plus the attribution lines your issue gives you, as one final block after a blank line. Explicit paths, never `git add -A`, never `--no-verify`. Report ≤300 words: commit, findings by severity (one line each), the four recommendations, the pass line.
