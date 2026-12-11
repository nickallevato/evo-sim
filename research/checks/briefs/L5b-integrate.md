# Brief: L5b integrate (operator, skill integrate-check)

Lead, 2026-12-11. Check L5b (PH-2 stage 1), fix-passed: `research/checks/results/R4-L5b.md` (2e92382), review `REVIEW-R4-L5b-combined.md` (c83044d; 1 BLOCKER accepted), registration `l5b_ph2_weak_s.py` (7f56d86), outputs ef316ef, post hoc 6f35926.
**No verdict value moves.** Record:
- REVIEW.md: next review number (after #104; check), combined, L5b; counts; BLOCKER C-1 accepted (TB invalid for kept-sweep counts); stage 1 inconclusive.
- QUEUE.md / RESULTS.md: one line / one paragraph.
- Claim files R-a, R-b (and C, C1, C1a only if they cite L5's low-s band): an "R4 L5b" paragraph and the comment "not settled by stage 1; stage 2 needed (validation must change)"; fields unchanged.
- `R4-L5-C1a.md` PH-2 paragraph: the dated note R4-L5b proposes (PH-2 remains an open post hoc figure; L5b stage 1 could not bound it).
- ROADMAP B71 status: "open; L5b stage 1 inconclusive (bound invalid under conditioning); stage 2 design pending with a new validation". REMAINING.md line likewise.
- PREREG-STATUS (rerun `prereg_status.py`; add L5b row/hand note if the tool needs it).
- Argmap: `chk:L5b`, review id, NOTES section; lineage node only if the tooling expects one per check; no defeater (nothing licensed).
- objects.yaml: add R4-L5b to the evidence of the object L5 maps to (grep `R4-L5`), status unchanged; regenerate math views + `math_map_v2.py --check` only if changed.
- Lint `--write-hierarchy`, `argmap_check.py`, `argmap_render.py`; checkout random-id SVGs.
**Do not touch** f8f files. No board, no post. Explicit paths; push origin research and origin research:master. RAM: one process, no browsers. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one block).
