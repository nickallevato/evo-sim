# Brief: judge-arguments pilot (D-75 rollout step 3, part 1 of 2)

**Gap item:** `owner` (D-75, EVOA-144). No exit-gap field moves; no claim verdict field moves. Step 2 is approved (EVOA-145, commit 48f9f84). Part 2 of step 3 is one fresh combined review (D-40) of this pilot, as the next task; do not write it here.

**Deliverable:** the first judgements, made with the skill `judge-arguments` exactly as written, on this fixed input (no backlog slice in the pilot):
- 2026-12-13 digest: no source map was added (no arguments). Write "none" for it in the table.
- 2026-12-16 digest (maps `crisis-2026-12-14`, `dembski-denton-2026-12-13`, `gorillas-2026-12-15`): judgeable rows AR-4947c5, AR-db478e (Dembski, ally), AR-fab6cf (Day, relay). Rows AR-df1dfe, AR-82be88, AR-2ba86e, AR-fd77a0 are rhetoric-tagged: list them as "RH, not judged", no entry.
- M-933's arguments: AR-0092fd, AR-747d91, AR-6f3e6a (Day, `naughty-2026-12-06`).
Check these ids with `arg_map.py show` first; if one is gone, follow the alias and say so.

Output:
1. Six entries in `docs/research/math/judgements.yaml` (schema in its header), same fields, wording and depth for every side (hard rule 1).
2. A "Judged this week" table appended to `docs/digest/2026-12-16.md` (columns as in the skill), covering all of the rows above, with the rhetoric rows marked as not judged.
3. Regenerated `arguments.yaml` / `ARGUMENTS.md` showing "judged: 6 of 1,789" (or the current count).
4. Any no-CPU maths the skill calls for: a new record `docs/research/math/records/M-NNN.py` + `.json` per `MATH-TEAM.md`, with its object appended to `objects.yaml`. A CPU object is appended to `compute-manifest.md` and its argument is `not-yet-computed`. Reuse an existing object under the dedup rule before you open one.
5. In the report, one line per argument where the judgement disagrees with a load-bearing node verdict and the material is pre-freeze (dated up to 2026-12-11, D-60). These lines are for the owner card. Only M-933's three are pre-freeze (source dated 12-06). The three 12-16 rows are post-freeze, so they go in the digest appendix only.

**Allowed paths:** `docs/research/math/judgements.yaml`; `docs/research/math/arguments.yaml`; `docs/research/math/ARGUMENTS.md`; `docs/digest/2026-12-16.md` (append the table only); new files `docs/research/math/records/M-NNN.py` and `.json` (new ids only); `docs/research/math/objects.yaml` (append only); `docs/research/math/compute-manifest.md` (append only). Anything else is out of scope. If a gate needs another generated file regenerated, stop and report which one.

**Skill:** `judge-arguments` (`.claude/skills/judge-arguments/SKILL.md`). Follow `docs/research/math/MATH-TEAM.md` and the verdict rule in `AGENTS.md`.

**Budget:** at most 3 commits; 2 fix passes left. Local only, seconds of CPU per record; no host runs and no simulations.

**Stop when:** the deliverable is committed and `arg_map.py index` (rc 0), `math_map.py --lint`, `research/checks/lint_research.py` and `exit_gap.py --lint` pass; OR an input is missing (report it); OR the work would touch a path outside the list.

**Not in scope:** the combined review (next task); the backlog slice; editing source maps, claim files or verdict fields; `cards`; the weekly-digest skill; routine settings; changing the skill or `arg_map.py`. If the skill is unclear or wrong at some point, keep to its wording and report the problem in one line. That is a pilot finding.

**Commit trailer:** `Gap: owner` (body cites D-75) plus the attribution lines your issue gives you. Explicit paths only, never `git add -A`, never `--no-verify`. Report ≤300 words: commits, the six judgements (one line each: id, side, implied, math_support, record), the pre-freeze disagreement lines, skill problems found, gates.
