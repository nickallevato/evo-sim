# Brief: F8e fix pass (analyst, skill fix-pass)

Lead, 2026-12-11, D-50 run. Review: `research/checks/results/REVIEW-R4-F8e-combined.md` (a07473c): 0 BLOCKER, 2 MAJOR, 10 MINOR, 8 NOTE.

**Lead rulings (once, no further check):**
- C-1 accepted. The direction result (E-C) stands as scored. Rewrite the mechanism: the effect appears in the clonal controls at ~70% of the main size, so it is not attributed to recombination. Remove or replace "Recombination, not supply, sets the sublinearity". Report the linkage contribution on both pairs (+0.08 decisive, -0.11 other) as the reviewer computed it, after recomputing.
- D-1 accepted. Keep DAY-E1 and DAY-E2 scores; qualify the rows and the tally (DAY-E2 scored under the audit's cross-DFE reading of Q134; the temporal reading is untested and recorded as RD; DAY-E1 scored where the registered reachability was not met). Same qualifier on CRIT-E1's credit. CRIT-E2 credited to the audit's steelman of the critic position, not a quoted critic.
- Fix the two wrong numbers (1.04 combined SE; eleven md5s). The reflog push-time finding goes in as recorded fact.

**Deliverable:** edits to `research/checks/results/R4-F8e.md` with a "Review resolution" section answering every MAJOR and MINOR by id (NOTEs optional). Any new computation is labelled post hoc and kept as a small script `research/checks/f8e_posthoc_fixpass.py` (one local process <500 MB, <1 min) with outputs in `research/checks/results/raw/f8e_posthoc_fixpass.json`. Block R stays pending.
**Allowed paths:** those three files only. Commit with explicit paths, push origin research. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
