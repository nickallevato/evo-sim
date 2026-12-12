# Brief: F8f integration, Arm S plus the F2/Gc ruling (operator, skill integrate-check)

Lead, 2026-12-12 (D-70 run). Inputs:
- `R4-F8f-S.md` (fix pass ff52527); review `REVIEW-R4-F8f-S-combined.md` (e48cb59);
- the ruling check `REVIEW-F8f-F2-Gc-ruling.md` (af0b893);
- the lead ruling `research/checks/briefs/F8f-F2-Gc-lead-ruling.md` (read all of it: the original, the revision, and the D-71 section; the latest section governs);
- owner decision D-71 in `docs/research/DECISIONS.md`.

**No verdict value moves.** F2 and Gc external stay `contested`, reading-dependent. Scope, comment and Readings table change as the ruling's integrator spec says (R3 items i-v, read through D-71).

**Do:**
- **REVIEW.md:** two entries, numbered next after the last (#117 was L5d): the Arm S combined review, then the ruling check.
- **QUEUE.md:** the F8f line becomes DONE (both arms; F2/Gc decided under D-71, no move; open: a registered (b) Day-band control at N 1e4).
- **RESULTS.md:** an Arm S paragraph.
- **ROADMAP.md:** the MA-33/B64 annotation and the open item.
- **Claim files** F2 and Gc: the verdict comment, `verdict_scope`, the Readings table and an "R4 F8f" paragraph.
- **Argmap:**
  - register `chk:F8f-S` and both review ids in `NOTES.md`;
  - add defeaters on both sides where the write-up's "Who this helps" warrants them;
  - add a lineage node and a standard-forms mini-form.
- **Criticality:** mark MA-33 resolved by D-71 wherever its status is tabled (grep `MA-33` in `docs/research/criticality/`; status cells only).
- **Run:** `research/checks/lint_research.py --write-hierarchy`, `research/tools/argmap_check.py`, `argmap_render.py`. Refresh the review count in `docs/arguments/README.md`, `README.md` and `docs/HANDOFF.md` (now 119).
- **Board:** patch `research/tools/board/upd37.py` against the current files, then `scope_guard.py`. It must exit 0, because the scope changes with an unchanged value. Check its REVIEW lines by hand.

**Do not:**
- Do not touch `docs/research/math/`.
- Make no new computation.

**Commit and push:** explicit paths, never `git add -A`. Push origin research, then `git push origin research:master` (pre-approved), then confirm that https://nickallevato.github.io/evo-sim/research/status.html returns 200 and shows the new counts (give Pages a few minutes; check once).

**Limits:** one local process, <500 MB.

**Report:** ≤300 words.

**Trailer:** `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one block, last paragraph).
