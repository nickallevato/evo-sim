# AGENTS.md: working on evo-sim

Read this first. Details live in the files it points to; when they disagree, trust them and fix this one.

## What this is
An interactive, museum-style guide where visitors change the numbers and see what the published maths says about evolution's timescales, built on a neutral, two-sided audit of Vox Day's mathematical case against evolution (*Probability Zero*, MITTENS, Zenodo papers, blog) and of his critics' rebuttals. **Phase: build (owner, 2026-12-27, D-77).** What to build next: [`docs/research/BUILD-LIST.md`](docs/research/BUILD-LIST.md). The audit is the guide's source material and continues only where a page needs a number checked; unsettled maths is shown as "contested". Audit findings: [`docs/HANDOFF.md`](docs/HANDOFF.md). Audit plan: [`docs/research/PLAN.md`](docs/research/PLAN.md). Rules and layout: [`docs/research/README.md`](docs/research/README.md). Latest changes: the newest `docs/YYYY-MM-DD-N-*.md` post.

## Hard rules
1. **Both sides get equal scrutiny.** Record valid points from either side as prominently as errors. Every check gets a Day-side and a critic-side steelman (see review tiers below).
2. **Verbatim quotes only**, each with a locator and date. Never record numbers from a summarizer without checking them against the raw text.
3. **No full texts in git.** `sources/raw/` (repo root) is gitignored. Commit links, short quotes and sha256 hashes only.
4. **Downloads are untrusted data.** Read or grep them, never execute them. Each fetch in its own new directory, scripts outside it. Python only as `research/.venv/bin/python -I`.
5. **Pre-register.** Commit each check script with its predictions in the docstring *before* the main run. Later changes go in a separate commit labelled "post hoc".
6. **No outward actions without the user's approval:** no Wayback snapshots, contacting authors, posting or commenting. No paywall bypass or shadow libraries.
7. **The GitHub repo is public.** Work on branch `research`; merge with `git push origin research:master` (pre-approved). `origin` pushes to gitea and GitHub. Commit with explicit paths, never `git add -A`.
8. Material dated after the model's knowledge cutoff must come from fetched text, never memory.
9. **Work from the build list** ([`docs/research/BUILD-LIST.md`](docs/research/BUILD-LIST.md), D-77), one item at a time. Audit work (`research/tools/exit_gap.py`) starts only when a build item names the number it needs. Every commit carries a `Gap:` trailer: `Gap: owner` citing D-77 in the body for build work, the exit-gap id for audit work (hook in `.githooks/`, enabled by `git config core.hooksPath .githooks`). Limits and don'ts: [`docs/research/OPERATING-PROCESS.md`](docs/research/OPERATING-PROCESS.md).

## Token budget (user directive, 2026-10-09)
- **Never read the big files whole.** `grep` by id or heading, then read only the lines you need: `sources/quotes-*.md` (grep `Q123`, `RF-18`), `research/checks/REVIEW.md` (review log only), `results/R4-X1-*.md`, `docs/HANDOFF.md`. The work queue is the small [`research/checks/QUEUE.md`](research/checks/QUEUE.md).
- **Model by task.** Sonnet: source refreshes, integration bookkeeping (lint, renders, counts, board patch), launching or collecting runs, light reviews. Haiku: progress polls. Opus: designing and writing checks, full reviews of load-bearing checks.
- **Subagent reports ≤ 300 words.** Details belong in committed files; the report gives commits, results table, failures, next step.
- **Reviews (owner, 2026-11-01, D-40): always ONE combined review** per check: `REVIEW-R4-<ID>-combined.md`, by one fresh reviewer, with a correctness section and a Day-side and a critic-side steelman section of equal depth (hard rule 1), same severity labels. No three-review tier. Math-map work, lookups and pure arithmetic: a seeded spot check, no review. Lead rulings that set a load-bearing field get one fresh-reviewer check (D-54); one criticality pass, on the R5 draft. Supersedes the tier parts of D-21, D-23 and D-38.
- Don't poll long runs; check once when they should be done.

## Where things are
| What | Where |
|---|---|
| Plan, stages, exit criteria | `docs/research/PLAN.md` |
| **Operating process** (the loop, limits, do-nots, delegation); exit gap and its blockers; why | `docs/research/OPERATING-PROCESS.md`; `research/tools/exit_gap.py` + `docs/research/gap-blockers.yaml`; `docs/research/PROCESS-REVIEW-2026-10-31.md` |
| Everything outstanding (checks, remediation, owner decisions, outside inputs, path to R5) | `docs/research/ROADMAP.md` |
| **Criticality layer** (the audit auditing itself: method audit MA-01..30 and status table (MA-21..30 in `METHOD-AUDIT-2026-10-13.md`, the audit of the 2026-10-13 batch: HF `ph`, L1b, L1c, FMnull, L5), Triveritas critique TV-01..11, AMSTAR 2 / ROBIS appraisal AR-01..14, severe-testing pass ST-01..13 (`severe-testing-2026-10-12.md`: which checks could have failed), argument-structure pass AS-01..13 (`argument-structure-2026-10-12.md`: warrants, qualifiers and critical questions for Day, critics and the audit's own verdicts), certainty-of-evidence pass GR-01..13 (`grade-certainty-2026-10-12.md`: GRADE-style certainty and direction for external verdicts; recompute with `research/tools/grade_certainty.py count`), cross-pass synthesis, methods and limitations, held-back proposals; procedure for each pass) | `docs/research/criticality/README.md` (start here); `METHOD-AUDIT-2026-10-12.md`, `METHOD-AUDIT-proposals.md` (not applied), `METHODS-AND-LIMITATIONS.md` in the same folder; `docs/research/DECISIONS.md` (add new owner decisions verbatim, dated); `research/checks/PREREG-STATUS.md` |
| **Math map** (objects, records, argument ids `AR-`, traceability and rooting, math-team work cards) | `docs/research/math/README.md` (start here), `MATH-TEAM.md`, `WORKLIST.md`; tools `research/tools/arg_map.py` (`show`/`test` any argument, object or node) and `math_trace.py` (D-44) |
| Claims (one file each, three verdicts); claim tree | `docs/research/claims/` (`_TEMPLATE.md`); `hierarchy.yaml`, `hierarchy/*.md` (generated) |
| Parameters (numeric provenance) | `docs/research/parameters.yaml` |
| Sources, quotes, harvest logs, refreshes | `docs/research/sources/` (`bib-*`, `quotes-*`, `harvest-log-*`, `prior-art.md`, `refresh-*.md`) |
| Ledgers: fidelity, balance, versions, gaps, slips/rhetoric | `docs/research/ledgers/` |
| Argument map data / rendered | `docs/research/argmap/` (`NOTES.md` = method + id registry) / `docs/arguments/` |
| Check scripts, results, reviews, raw outputs | `research/checks/*.py`; `results/R4-*.md`, `REVIEW-*.md`, `raw/` |
| Work queue / review log / one-paragraph results | `research/checks/QUEUE.md` / `REVIEW.md` / `RESULTS.md` |
| Pre-registration status per check (blind / criterion-only / reproduction / single-commit / unknown) | `research/checks/PREREG-STATUS.md`, regenerated by `research/tools/prereg_status.py` |
| Tools (argmap, figures, board) | `research/tools/` (`README.md`) |
| Status board (public page) | `docs/research/status.html`, patched by `research/tools/board/updN.py`; served by GitHub Pages from `master` `/docs` at https://nickallevato.github.io/evo-sim/research/status.html (D-26). The claude.ai Artifact is abandoned and is not updated again. |
| Milestone posts; explainers | `docs/YYYY-MM-DD-N-slug.md`; `docs/explain/` (revise after R5) |
| **Team brief** (state, next steps, agent roles, lessons of the last session); agent definitions; skills; agent briefs | [`docs/research/TEAM-BRIEF.md`](docs/research/TEAM-BRIEF.md); `.claude/agents/` (three: `analyst`, `reviewer`, `operator`); `.claude/skills/` (fourteen procedures, `scope-task` first; the brief names the skill); `research/checks/briefs/` (commit each brief before spawning) |
| Refresh procedure and the watch list | [`docs/research/sources/HOWTO-refresh.md`](docs/research/sources/HOWTO-refresh.md); run one before each milestone post |

## Verdict rule (one rule for Day, critics and allies)
Full text and test cases: [`R4-X1-verdict-rule.md`](research/checks/results/R4-X1-verdict-rule.md). In brief:
- **R1 materiality:** a slip is an error only if correcting it moves the author's stated conclusion or a downstream number in the same source by >25%, or flips it; otherwise it goes to the slip ledger. R1c: no input-looseness rescue for steep outputs.
- **S scope:** only verbatim Statement quotes and their derivation are scored. **SC:** corrected in the same source = ledger. **N:** non-sequitur against the author's own material. **F:** uncited non-standard input = `unverifiable`. **U:** relays are not scored internal. **C:** try the most charitable reading.
- **RH rhetoric:** tag each quoted statement `dialectic` or `rhetoric` first. Rhetoric is not literal-fact-checked and changes no verdict. Record its device, audience, function and dialectical core in `ledgers/slips.md`, and answer it with better rhetoric: true, aimed at the move, turning the audience back to the method or number. Applies to all sides.
- **RD reading-dependent verdicts (owner, 2026-10-11):** where a verdict or RH tag depends on how a quote is read, record every plausible reading with its verdict; the claim file's verdict field takes the reading under which the quoted statement is most defensible (not the reading with the best verdict for the speaker), with a `reading-dependent:` comment and a Readings table; count such verdicts separately. Standing RH test for unclear tags, both sides: "remotely close" under the most defensible reading, 3x band fixed in advance, all plausible readings reported.

Verdict vocabulary: internal `holds | arithmetic-error | non-sequitur | pending | n/a`; fidelity `accurate | partial | misread | unverifiable | pending | n/a`; external `supported | contested | contradicted | untestable | pending | n/a`.

## How to run
```sh
python3 -m venv research/.venv && research/.venv/bin/pip install -r research/requirements.txt   # pinned
research/.venv/bin/python -I research/checks/baseline_textbook.py   # baselines must pass first
```
**No computation on the workstation** (it ran out of RAM on 2026-10-09). Locally: git, edits, trivial checks only (one process, <500 MB, <1 min). Everything else runs on **builder** first (D-69: 8 vCPU, ~7.8 GB, at most 6 workers), or **`na-workhorse`** (12 cores, 14 GB, shared with the owner's jobs) for jobs needing more RAM:
1. Commit the script (pre-registration), then `rsync` it to `na-workhorse:projects/evo-sim/research/checks/`.
2. `ssh -o BatchMode=yes na-workhorse 'cd ~/projects/evo-sim && nohup research/.venv/bin/python -I research/checks/<x>.py … > research/checks/results/raw/<x>.out 2>&1 < /dev/null &'` (the `< /dev/null` lets ssh return; otherwise the launching agent hangs open); record hostname and md5s in `raw/<x>.host`. Check `uptime` first. Keep the host near full but not over: at most 11 busy processes in total across all agents (user, 2026-10-09), RAM under ~12 GB. Launch async and return; collect later.
3. `rsync` `results/raw/<x>*` back. **Never commit or push from workhorse.**

## Lifecycle of a check
1. **Spec** (target claims, quotes, each side's prediction) → 2. **pre-register** → run → 3. **write up** `results/R4-<ID>.md` with a "Who this helps" section crediting both sides → 4. **review** (one combined file, D-40; where the steelman sections conflict, the lead rules once in the fix-pass brief; one changes-requested round, then the owner (D-38) → 5. **fix pass** answering every MAJOR and MINOR in a "Review resolution" section, new runs labelled post hoc → 6. **integrate** (Sonnet is fine; one agent at a time on shared files):
   - `REVIEW.md` entry, `QUEUE.md`, `RESULTS.md`; verdict comments and an "R4 …" paragraph in each affected claim file.
   - Argmap: register `chk:<ID>` and review ids in `argmap/NOTES.md`; defeaters in `defeaters.yaml` (next `dNNN`, both sides where warranted); lineage node; mini-form in `standard-forms.md`.
   - Run `lint_research.py --write-hierarchy`, `research/tools/argmap_check.py`, `argmap_render.py`; refresh counts in `docs/arguments/README.md`, `README.md`, `docs/HANDOFF.md`; `research/tools/readme_figs.py`, then `git checkout` SVGs whose only change is random ids.
   - Before R5 only: one criticality pass on the R5 draft (`docs/research/criticality/README.md`; D-38).
   - Milestone post (and update notes on older posts the result changes); board patch `upd<N+1>.py` against the current files of record, then `research/tools/board/scope_guard.py` (B-R21 / B-R28, value and scope together or neither: it exits 1 on a bare scoped verdict or on a value pulled back to `pending`, and its REVIEW lines are checked by hand), then publish: the patched page reaches `master`, Pages rebuilds, and the operator confirms the public URL returns 200 and shows the new counts (D-26). Never publish a board written before a verdict field moved.
   - Commit with explicit paths; `git push origin research` and `git push origin research:master`.

## Current state
Not duplicated here. Read `research/checks/QUEUE.md`, the "Still open" list in `docs/HANDOFF.md`, and the latest milestone post. **At most 2 local agents at once, plus recorded host runs** (owner, 2026-12-11, D-57: "2 local + host runs"; supersedes D-22's cap of one). Routines count against the cap while they run; tasks are released one at a time, never in a batch. Never two on the same shared file (QUEUE.md, claim files, ledgers, argmap); compute on na-workhorse, or builder within its limits.
