# Brief: X-TRACE step 1: settle the nine open math objects that need no CPU (analyst)

Lead, 2026-12-15 (EVOA-141, owner question "do we need a weekly math routine to initiate this?"). Done line (D-74): `DONE.md` test M passes at LOW (`research/tools/done_tests.py`). Today M is 136/164 at LOW. The 28 short: 11 open, 14 blocked on owner/outside inputs, 3 load-bearing dynamic objects below T3 (M-112, M-216, M-912). This step takes the open objects that are a derivation or a lookup.

## Gap item
X-TRACE. Moves object `status` (open -> resolved, or -> blocked with a named input) on math objects only. No verdict field moves.

## Deliverable
The nine open objects M-921, M-922, M-923, M-924, M-933, M-934, M-935, M-936, M-937 each settled per `docs/research/math/MATH-TEAM.md` "Taking a card", step 3.1 (`settle`) only:
- derivation or lookup done, with a record `docs/research/math/records/M-NNN.py` (+ `.json`) that asserts the values (pattern: `records/M-801.py`, `held_raw()` for quotes against raw text), status `resolved`, tier ≥ 1; or
- if an input is missing, status `blocked` with `blocked_on:` naming the exact text or data (owner fetch list), not worked around.
Both sides' readings of each object are recorded where the statement is a speaker's claim (hard rule 1); quotes verbatim with locators (hard rule 2).
Then regenerate: `math_trace.py --write`, `arg_map.py index`, `arg_map.py cards`, and run `done_tests.py`; put the M line before/after in the report.

## Allowed paths
- `docs/research/math/objects.yaml`
- `docs/research/math/records/M-92[1-4].*`, `docs/research/math/records/M-93[3-7].*`
- `docs/research/math/annotations/` (new files only)
- `docs/research/parameters.yaml` (new keys only, `verified: false`)
- generated: `docs/research/math/TRACEABILITY.md`, `ARGUMENTS.md`, `arguments.yaml`, `WORKLIST.md`, `worklist/`, `tree.html`, `ledger.html`, `notebook.html`, `ledger/`

## Skill
No skill file covers card work; the procedure is `docs/research/math/MATH-TEAM.md` (whole file is short; read it). Arithmetic and lookups: seeded spot check, no review (D-40).

## Budget
5 commits max (one per object or a small group). No fix passes involved. Local only: each record runs in seconds (<500 MB, <1 min). Anything that needs a simulation stops (M-301, M-505, M-604 are not in this step).

## Stop when
All nine are resolved or blocked with a named input and the generated files are committed and pushed to `origin research`; OR settling an object would move a verdict field (stop on that object, report it); OR the work would touch a path outside the list.

## Not in scope
`link`, `papers`, `search`, `variables`, `reproduce`, `sim` gaps; M-112/M-216/M-912 (T3, next step); the 14 blocked objects; the 32 unmapped arguments (C2); the sensitivity table (C4); `REMAINING.md`; claim files; QUEUE/RESULTS/board. Ideas go in one line in the report.

## Commit trailer
`Gap: X-TRACE` plus the attribution lines your issue gives you. Explicit paths, never `git add -A`, never `--no-verify`. Report ≤300 words: commits, a table (object, result, record, input named if blocked), `done_tests.py` M line before/after.
