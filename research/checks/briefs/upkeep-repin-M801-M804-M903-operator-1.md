# Brief: re-pin three math records to current parameters.yaml (operator; D-76)

Lead, 2026-12-26 (EVOA-157). `arg_map.py test vox-day --run` shows 4 record FAILs from three records. Each asserts, via `held(PY, ...)`, the exact old text of a `docs/research/parameters.yaml` line. D-50 4a (c5dde2f, 2026-12-10) added note/locator/quote fields to those lines; the values (300; 1.1e-8) and `source:` keys did not change. Owner approved the fix (D-76).

## Gap item
`owner` (D-76). No verdict, value or tier field moves.

## Deliverable
One commit in which `M-801`, `M-804`, `M-903` pass:
1. `docs/research/math/records/M-801.py` l.110 and `M-903.py` l.79: replace the stale `gens_per_substitution` pin with substrings that are in the current line 180, e.g. `gens_per_substitution: {value: 300` and `source: Haldane1957` and `verified: "via Nunney2003"` (separate `held()` calls are fine; keep `PARAM =` bound if later code uses it). Pattern: `M-807.py` l.58.
2. `M-804.py` l.70: same for `keightley_2012` (line 80): pin `keightley_2012: {value: 1.1e-8` and `source: Keightley2012`. Drop the "abstract only" text from the pin (the line now says full text held since D-45).
3. Run each record with `--write` (`research/.venv/bin/python -I docs/research/math/records/M-XXX.py --write`), then without it; commit the regenerated `.json` only if it changed.
4. Confirm `research/.venv/bin/python -I research/tools/arg_map.py test vox-day --run` and `... test zach-hancock --run` show 0 record FAIL. Run `research/tools/math_trace.py` lint/check if the records README names one as a gate.

## Allowed paths
- `docs/research/math/records/M-801.py`, `M-801.json`
- `docs/research/math/records/M-804.py`, `M-804.json`
- `docs/research/math/records/M-903.py`, `M-903.json`

## Skill
none needed beyond this brief (small upkeep edit; no review, D-40 spot-check class).

## Budget
1 commit (2 at most). Local only: each record is one process, seconds. No host runs.

## Stop when
The commit is pushed to `origin research` and the tests show 0 record FAIL; OR a record fails for any reason other than the pin (a value or computed number differs): stop, commit nothing, report the assertion.

## Not in scope
`parameters.yaml`, objects.yaml, docstrings or prose that mention "abstract only" (list them in the report, one line, do not edit), other records, renders (`tree.html`, `ledger.html`), counts, board, master push. No `git add -A`.

## Commit trailer
Message says "post hoc pin update, values unchanged (D-76)". Final block: `Gap: owner` plus the attribution lines your issue gives you, no blank lines inside it. Report ≤300 words: commit, before/after FAIL counts, any "abstract only" mentions found.
