# Brief owner-D45-team: F1, F2 and F8 in parallel (D-45)

Owner, 2026-12-10: "go ahead with F1 and F2 with a a team of up to 4 subagents [...] look for spare CPU and run some math". Roadmap section F (`docs/research/ROADMAP.md`). Hard rules in `AGENTS.md` apply in full. Pre-registration (rule 5) comes before any main run, and anything changed after the main run is labelled "post hoc".

## Common rules for all four agents
- **Worktree.** You work in your own git worktree; the harness made it. Use the main repo's venv by absolute path: `/home/na/projects/evo-sim/research/.venv/bin/python -I`. Commit on your worktree's branch with explicit paths. End every message with one trailer block: `Gap: owner`, then a Co-Authored-By line. Put "D-45" in the body. Do not push and do not merge; the lead merges.
- **Files.** Touch only your own paths below. Never touch the shared files: `QUEUE.md`, `RESULTS.md`, `REVIEW.md`, `PREREG-STATUS.md`, claim files, ledgers, argmap, and the generated math files (TRACEABILITY.md, ARGUMENTS.md, arguments.yaml, WORKLIST.md, worklist/). The lead integrates those.
- **Hosts.**
  - **builder** (`ssh builder`, repo `~/projects/evo-sim`, 8 vCPU, about 7 GB free): F1 only, at most 6 workers.
  - **na-workhorse** (12 cores; already loaded about 4-5 by a browser session; about 5 GB free): F8a may use at most 4 processes and 3 GB, and F8b at most 2 processes and 1 GB. Check `uptime` and `free -m` before launching. If load plus your processes would go over 11, or free RAM under 1 GB, wait or shrink.
  - **The workstation:** local seconds only (rule: one process, under 500 MB, under 1 min).
- **Launching.** `rsync` your committed script to the host. Launch with `nohup ... > raw/<x>.out 2>&1 < /dev/null &` in its own ssh call. Record hostname and md5s in `raw/<x>.host`. Never commit from a remote host. Collect with rsync. Don't poll: check once when the job should be done.
- **Scope.** Change no verdict field or claim file. A result that would move a verdict is reported, not applied.
- **Report.** At most 300 words: commits, results table, failures, next step.

## F1: M-301, L5-C1a on builder (operator, Sonnet; skill run-on-host)
The script is already pre-registered: `research/checks/l5_c1a_randsnp.py` (1c6e983). Its docstring §7 gives the cost and the commands. Do not edit it.
1. Rsync it and its imports (`l5_adna_power.py`, `c1c_call_depth_replacement.py`, `c1e_holocene_trajectories.py`) to builder. Check md5 against the commit.
2. Run `hostsmoke 4`. Read the children's peak RSS and set workers = min(6, floor(6 GB / peak)).
3. Launch `main <workers>` into `research/checks/results/raw/l5c1a/` on builder. Expect about 2-3 h wall. Check once at the estimated end, and again later if it is not done.
4. Collect, then run `analyse` locally. If the L5 raw directory it needs is absent locally, run it on builder.
5. Commit `raw/l5c1a*` (outputs, `.host`, `.out`, the analysis text).

Do not write up. The write-up is a later `write-up-check` task.

Paths: `research/checks/results/raw/l5c1a*`.

## F2: reproduce pilot (analyst, Opus)
Work three cards in order: `docs/research/math/worklist/M-801.md`, then `M-219.md`, then `M-203.md`. Follow `docs/research/math/MATH-TEAM.md` step 3.5 ("reproduce"):
- Extend the record `docs/research/math/records/M-NNN.py` so it asserts the **paper's own** equation or table values. Use a verbatim quote from the held paper text with its locator, and check the quote with `held()`. The papers are Nunney 2003 / Haldane 1957 (via Nunney), CSAC 2005 and Kimura-Ohta 1969.
- Where the paper is not held in full (check `bib-literature.md` and `sources/raw/`; raw is gitignored, so its presence differs by machine), do not reproduce from memory. Record "not held" and move to the next card.
- Run the record with `--write` so its `.json` is regenerated, and confirm it passes.
- Add `literature.reproduces` (and `math`/`experiment` keys if missing) through `docs/research/math/annotations/reproduce-F2.yaml`. The lead applies it.

For each card, report what the record now asserts, which paper locators back it, and anything in the paper that contradicts the record or either side's position (hard rule 1).

Paths: the three records (`.py` and `.json`), `annotations/reproduce-F2.yaml`.

## F8a: M-505 + M-604 shared engine (analyst, Opus; skill design-check, then run-on-host)
The specs are in `docs/research/math/compute-manifest.md` §1 and §2 (both sides' predictions, decisive outputs and the smoke spec). Engine: `wf_f2.py` / `f2_fwdpy11.py`; see `R4-F2-A.md`.
1. Write a new check script, `research/checks/f8a_m505_m604.py`, that imports the engine and does not edit it. Its docstring registers the predictions, reachable bands for both sides, verdict moves and cost.
2. Do a local tiny smoke, then commit. This is the pre-registration.
3. Run a host smoke on na-workhorse: the largest cell, 2 replicates, measuring CPU-s and peak RSS.
4. If the projected main run fits within 4 processes, 3 GB and about 24 h, launch it and report the expected end time. If not, shrink the grid in a separate commit made **before** the launch, or stop and report the measured cost.

Do not write up.

Paths: `research/checks/f8a_*`, `research/checks/results/raw/f8a_*`.

## F8b: M-506, serial-sweep completion vs s_min (analyst, Opus; skill design-check, then run)
The spec is in `compute-manifest.md` §7. First do the reachability pre-check there: with new mutations only, the critic band may be unreachable inside the paper's ranges. Show both bands reachable (ST-05), for example with a standing-variation arm or the top of the mu_b range, before registering. If they cannot both be reached, stop and report; that is a valid result.
1. Script: `research/checks/f8b_m506.py`. Do a local tiny smoke, then commit (pre-registration).
2. Run it: on na-workhorse with at most 2 processes and 1 GB, or on the workstation only if the whole main run takes under 1 min with one process and under 500 MB. Collect and commit the raw outputs.

Do not write up.

Paths: `research/checks/f8b_*`, `research/checks/results/raw/f8b_*`.
