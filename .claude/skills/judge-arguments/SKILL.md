---
name: judge-arguments
description: Weekly step after the digest (Analyst, D-75). For each argument, derive the maths it implies, check its coverage in the math map, do the maths when it needs no CPU, and judge it with two argument-level fields (arithmetic, math_support). Moves no claim verdict field.
---
# Judge arguments by their maths (owner, 2026-12-16, D-75)

**Input:** every argument (`AR-` id) in the newest `docs/digest/YYYY-MM-DD.md`, plus a backlog slice of 25, in this order: arguments on objects with a `new_claim:` proposal; dialectic arguments with no object (`ARGUMENTS.md`, "map gap"); arguments with no node. Skip ids already in `judgements.yaml`. Rhetoric rows keep their RH tag and are not judged.

For each argument:
1. **Derive the implied maths:** the quantity or inequality that must hold for the conclusion to follow, also when the speaker states no number. One line. If there truly is none, write `implied: "none: <one-line reason>"`. Reuse an existing object under the dedup rule (`docs/research/math/README.md`); only an input differs: `variant_of`.
2. **Check coverage:** `research/.venv/bin/python -I research/tools/arg_map.py show AR-xxxxxx`. Is the implied maths a recorded object (record), a variant of one, or missing?
3. **Do the maths only if it needs no CPU** (local, seconds): record `docs/research/math/records/M-NNN.py` + `.json` per `docs/research/math/MATH-TEAM.md`, seeded spot check, no review. A simulation or regression object goes to `compute-manifest.md` instead, and the argument is `not-yet-computed`.
4. **Judge** in `docs/research/math/judgements.yaml` (schema in its header):
   - `arithmetic: holds | error | n/a` under the verdict rule (AGENTS.md): R1 materiality (a slip that moves nothing goes to the slip ledger, not `error`), C (most charitable reading), RD (reading-dependent: record every plausible reading in `note`).
   - `math_support: supports | does-not-support | depends-on-reading | not-yet-computed | no-maths`, with `record:` the record or open object id (omit only for `no-maths`).
   - Same fields, same wording, same depth for Day, critics and allies (hard rule 1). Judge the maths, not the person.
5. **Route:**
   - Pre-freeze material (dated up to 2026-12-11, D-60) whose judgement disagrees with a load-bearing node verdict: one line for the owner card, then a normal check (design-check). Never edit the claim file.
   - Post-freeze material: the digest appendix only; it moves no R5 verdict.

**Output:** a "Judged this week" table appended to the digest file:
```
## Judged this week
| Argument | Speaker | Side | Implied maths | Record | Arithmetic | Math support |
```
Then `arg_map.py index` (must exit 0: it validates `judgements.yaml` and prints "judged: N of M" in `ARGUMENTS.md`), `math_map.py --lint`, `lint_research.py`, `exit_gap.py --lint`.

**Commit** with explicit paths, `Gap: owner` (body cites D-75) plus the attribution lines.

**Never:** move a claim verdict field, edit a source map or a claim file, run simulations, judge a rhetoric row, or add a rule D-75 does not state.
