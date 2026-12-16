# Brief: judge-arguments skill and fields (D-75 rollout step 2)

**Gap item:** `owner` (D-75, EVOA-144). No exit-gap field moves; no claim verdict field moves. Plan: EVOA-144 document `plan` rev 1, summarised in `docs/research/DECISIONS.md` D-75.

**Deliverable:** one commit set that makes argument-level math judgement possible:
1. New skill `.claude/skills/judge-arguments/SKILL.md`, **at most 40 lines**, with the five steps of D-75: derive the implied maths (the quantity or inequality that must hold for the conclusion to follow; `implied: none` + one-line reason when there truly is none; reuse an object under the existing dedup rule), check coverage (`arg_map.py show`: record / variant / missing), do the maths only when it needs no CPU (record `M-NNN.py` + `.json` per `docs/research/math/MATH-TEAM.md`, seeded spot check; CPU objects to `compute-manifest.md`), judge (`arithmetic:` holds | error | n/a under R1, C, RD; `math_support:` supports | does-not-support | depends-on-reading | not-yet-computed | no-maths, with record id), route (pre-freeze disagreement with a load-bearing node verdict: one line for the owner card + normal check; post-freeze (D-60): digest appendix only). Same fields, wording and depth for both sides (hard rule 1); rhetoric rows keep RH and are not judged. Output: a "Judged this week" table in the digest file (argument, speaker, side, implied maths, record, arithmetic, math support). Input per run: the newest digest's arguments plus a backlog slice of 25 (order: the `new_claim:` proposals, the no-object arguments, the arguments with no node).
2. `research/tools/arg_map.py`: carry `implied` and `math_support` (plus `arithmetic`, already carried) into `arguments.yaml`, and print a coverage line "judged: N of M" in the generated `ARGUMENTS.md`. **Every existing source-map row must parse exactly as before**: today a 9th `|` cell is read as a pipe inside the quote (`parse_sources`, `len(c) > 8`). Either make the parser header-aware (only maps whose header names the new columns get them) or keep the judgements in a sidecar `docs/research/math/judgements.yaml` keyed by AR id. Pick one, say why in the report. Proof: after `arg_map.py index`, the diff of `arguments.yaml` changes no existing field of any existing row.
3. `docs/research/math/README.md`: document the two fields in the schema section (and the sidecar, if chosen), in ≤10 lines.
4. Regenerated `docs/research/math/ARGUMENTS.md` / `arguments.yaml` showing "judged: 0 of 1,782" (or the current count).

**Allowed paths:** `.claude/skills/judge-arguments/SKILL.md`; `research/tools/arg_map.py`; `docs/research/math/README.md`; `docs/research/math/ARGUMENTS.md`; `docs/research/math/arguments.yaml`; `docs/research/math/judgements.yaml` (only if the sidecar is chosen). Anything else is out of scope.

**Skill:** none exists for this yet; this task writes it. Follow `docs/research/math/MATH-TEAM.md` and the verdict rule in `AGENTS.md`.

**Budget:** at most 3 commits; 2 fix passes left. Local only, seconds of CPU (`arg_map.py index`/`test`); no host runs.

**Stop when:** the deliverable is committed and `research/.venv/bin/python -I research/tools/arg_map.py test` plus `research/tools/lint_research.py` and `exit_gap.py --lint` pass; OR an input is missing (report it); OR the work would touch a path outside the list.

**Not in scope:** judging any argument (that is the pilot, step 3); editing source maps or digests; records; routine settings; the weekly-digest skill; any claim file or verdict field; new rules beyond D-75. Ideas go in one line in the report.

**Commit trailer:** `Gap: owner` (body cites D-75) plus the attribution lines your issue gives you. Explicit paths only, never `git add -A`, never `--no-verify`. Report ≤300 words: commits, the parser choice, the "judged" line, gates.
