# Brief: F8e write-up (analyst, skill write-up-check)

Lead, 2026-12-11, D-50 run (stop by 20:40 UTC). Owner directives D-45/D-49/D-50.

**Deliverable:** `research/checks/results/R4-F8e.md`, one commit (explicit paths), pushed to `origin research`.

**Inputs (read, do not rerun main):**
- Registration `research/checks/f8e_m505_dfe.py` (33f744e), docstring s1–s6: predictions DAY-E1/E2, CRIT-E1/E2, PE1–PE7, bands A, direction, Day-band reachability, robustness block R.
- Raw: `research/checks/results/raw/f8e_analysis.json`, `f8e_main.jsonl`, `f8e_chain.out` (analysis printout from line ~78), `f8e_gate.json`, `f8e_chain.host` (host, md5s, disclosed timings).
- Context: F8a registration `f8a_m505_m604.py` s2 arm D (DFE_MEAN 0.01 audit assumption); M-505 in `docs/research/math/objects.yaml` (grep `M-505`); quotes E7#q1, E7#q3, Q134, Q44, GGR-37 as in the docstring.

**Scope:**
- Score every registered prediction for both sides from the raw outputs; recompute at least the decisive-pair exponents and the direction d from `f8e_main.jsonl` (one local process, <500 MB, <1 min; `research/.venv/bin/python -I`).
- Block R (robustness vs F8a main) and the anchor-vs-F8a z: F8a main is NOT collected yet. Write the section with status `pending (F8a main running on na-workhorse)`; do not guess. PE5 is scored on the in-run anchor as the script does; say it may be re-scored by `compare`.
- "Who this helps" section crediting both sides; RD readings where a quote has more than one plausible reading; R1 materiality for any verdict move.
- Note the post hoc status of F8e relative to F8a (its own pre-registration is prior to its run).

**Allowed paths:** `research/checks/results/R4-F8e.md` only. **Not:** claim files, QUEUE, REVIEW, ledgers, argmap, objects.yaml.
**Compute:** local trivial only. RAM-aware: one process.
**Stop:** file committed and pushed. Report ≤300 words: commit, prediction table, anything that disagrees with the script's own scoring.

Commit trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (no blank line between).
