# Brief: weekly judge-arguments run (D-75 rollout steps 4 and 5, standing brief)

**Gap item:** `owner` (D-75, EVOA-144). No exit-gap field moves; no claim verdict field moves. The pilot passed: step 3 part 1 (EVOA-146, 23af6ad), combined review (EVOA-147, 59cc4f1, "yes after fixes"), fix pass 1 (EVOA-148, 7063827, approved by the Lead 2026-12-16: all paths allowed, gates pass, review items C1-C5, D1-D4, K1-K4 and rulings (a)-(d) answered). This brief is reused every week. The Monday "Weekly loop restart" routine creates one Analyst issue that points here.

**Deliverable:** run the skill `judge-arguments` exactly as written on:
1. every argument in the newest `docs/digest/YYYY-MM-DD.md` that has no "Judged this week" table yet. If that digest added no source map, write "none" in the table.
2. the backlog slice of 25 (rollout step 5). First (owner, 2026-12-27): arguments on the objects listed in "Maths the guide needs" in `docs/research/BUILD-LIST.md`. Then the skill's order: arguments on objects with a `new_claim:` proposal, then dialectic arguments with no object, then arguments with no node. Skip ids already in `judgements.yaml`. When the backlog is empty, say so in the report.

Output: the entries in `docs/research/math/judgements.yaml`; the "Judged this week" table appended to the newest digest (backlog rows under a "Backlog" sub-heading, same columns); the regenerated `arguments.yaml` / `ARGUMENTS.md` showing the new "judged: N of M"; any no-CPU records and objects the skill calls for.

**Allowed paths:** `docs/research/math/judgements.yaml`; `docs/research/math/arguments.yaml`; `docs/research/math/ARGUMENTS.md`; the newest `docs/digest/YYYY-MM-DD.md` (append the table only, plus a one-line correction where a judgement shows the digest's own note is stale); new files `docs/research/math/records/M-NNN.py` and `.json` (new ids only); `docs/research/math/objects.yaml` (append only, except `used_by` or status on objects this run resolves); `docs/research/math/compute-manifest.md` (append only). Anything else is out of scope. If a gate needs another file regenerated, stop and report which one.

**Budget:** at most 3 commits; 2 fix passes. Local only, seconds of CPU per record; no host runs and no simulations.

**Stop when:** the deliverable is committed and `arg_map.py index` (rc 0), `math_map.py --lint`, `research/checks/lint_research.py` and `exit_gap.py --lint` pass; OR an input is missing (report it); OR the work would touch a path outside the list.

**Not in scope:** editing source maps, claim files or verdict fields; the weekly-digest skill; routine settings; changing the skill or `arg_map.py`. If the skill is unclear or wrong, keep to its wording and report the problem in one line. The Lead rules on it in the next week's issue.

**Commit trailer:** `Gap: owner` (body cites D-75) plus the attribution lines your issue gives you. Explicit paths only, never `git add -A`, never `--no-verify`. Report ≤300 words: commits; counts (judged, RH skipped, by math_support value, by side); new records and objects; one line per pre-freeze argument (dated up to 2026-12-11, D-60) whose judgement disagrees with a load-bearing node verdict (these go on the owner card); skill problems found; gates.
