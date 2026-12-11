# Math team: how to work the cards

Set up 2026-12-10 under D-44. The math is done by a separate agent team, **slowly, one card at a time, as issues come up**. It is not a campaign. This file is the whole procedure. `AGENTS.md` (hard rules, one agent at a time, compute limits) still applies.

## The queue
- `WORKLIST.md` lists one card per math object short of the standard (README, "Traceability standard"). Load-bearing cards come first, then small before large.
- Each card, `worklist/M-NNN.md`, states the object, its current tier and rooting, its gaps, the arguments (`AR-` ids) that rest on it, and what closes each gap.
- Regenerate after every change:
  ```sh
  research/.venv/bin/python -I research/tools/math_trace.py --write
  research/.venv/bin/python -I research/tools/arg_map.py index
  research/.venv/bin/python -I research/tools/arg_map.py cards
  ```
- When an issue comes up (a new argument in the weekly digest, a review, an owner question), trace it first with `arg_map.py show <AR-id | M-id | node>`. If its maths has a card, work that card. If not, the digest's new object gets a card on the next `cards` run.

## Taking a card
1. **Pick** the top card no other agent holds (one agent per shared file: `objects.yaml`, records, `parameters.yaml`).
2. **Test first:** `arg_map.py test M-NNN --run`. It re-runs the record in seconds. A FAIL is fixed before anything else.
3. **Close the gaps in this order.** Each is small and committed on its own.
   1. `settle`: open or blocked object. Settle it (derivation or lookup) or put the blocker on the owner card.
   2. `link`: add `evidence: [R4-...]`, but only after reading the R4 section that tests this object's statement. If it doesn't test it, say so in the commit and leave the gap.
   3. `papers`, `search`: start from `literature-candidates.md`. Add bib-literature rows and verbatim quotes with locators (hard rule 2). Papers not held go on the owner fetch list (no paywall bypass, hard rule 6). Record the search, including "none found".
   4. `variables`: `parameters.yaml` keys. New keys get a source and `verified: false` until checked against raw text.
   5. `reproduce`: extend the record so it asserts the paper's own equation or table values. This is a local derivation in seconds; it is not compute.
   6. `sim`: only when the owner frees CPU. `design-check` (both sides' bands reachable, pre-registered), then `run-on-host` on na-workhorse. Queue and costs: `compute-manifest.md`.
4. **Verify:** run `test` again and regenerate the generated files. The card disappears when its gaps are gone.
5. **Commit** with explicit paths, trailer `Gap: <item>` (X-TRACE once approved; until then `owner` citing D-44). Review per D-40: math-map work and lookups get a seeded spot check, not a review.

## Lessons from the pilot (F2, 2026-12-10: M-801, M-219, M-203)
- **Worktrees:** the venv is not in a worktree. Symlink `research/.venv` to the main checkout's for the session (do not commit it), or the commit hook and `arg_map test` fail.
- **Quotes against raw text:** `sources/raw/` is gitignored and lives in the main checkout. Use a `held_raw()` helper that checks the quote against the raw file and pins its sha256 (pattern in `records/M-801.py`), not `held()`, which only sees tracked files.
- **Applying `literature:`:** the key already exists on most objects after the map passes. Annotation files that change it carry the object's whole `literature` block and are applied with `apply_annotations.py --replace`.
- **R3 needs every `math` paper held.** A classic that isn't held (Haldane 1957, Kimura 1983) keeps an object at R2 even when the record reproduces a held paper. Either move the unheld paper to `related` with a reason, or add it to the fetch list.
- **Cost:** about 3 cards in 10 minutes of agent time; each record runs in seconds.

## Never
- Move a verdict field from a card. Card work changes the rooting of the maths, not the verdicts. A finding that would move a verdict goes on an owner card and through a check.
- Run simulations on the workstation, or more than 11 busy processes on na-workhorse.
- Edit generated files (`TRACEABILITY.md`, `ARGUMENTS.md`, `arguments.yaml`, `WORKLIST.md`, `worklist/`) by hand.
