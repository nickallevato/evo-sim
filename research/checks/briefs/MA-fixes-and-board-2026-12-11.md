# Brief: criticality no-decision fixes + full board refresh (operator)

Lead, 2026-12-11, owner "Do more". Source: `docs/research/criticality/METHOD-AUDIT-2026-12-11.md` (a57766a) section "No-decision fixes listed for others".
**Do items 2, 3, 4, 5, 7, 8** of that list (item 1 already sent to the F8f designer; item 6 belongs to the milestone post):
- 2: rerun `research/tools/prereg_status.py`, add the hand notes MA-34 asks for.
- 3: commit the four missing review briefs if they exist on disk (search worktrees/scratch; if gone, record that in REMAINING).
- 4: the four claim/RESULTS edits in MA-37, exactly as worded there; no verdict value changes.
- 5: re-check `gene-flow@L3` against its held raw copy (grep `sources/raw/`; sha256); record result; if the raw copy is not on this workstation, say so (do not fetch).
- 7: board: write `research/tools/board/upd27.py` updating the stale sections (criticality, roadmap, per-check detail for #99-#104, the reading-dependent count recounted from claim files with the same method the board states). Run `scope_guard.py` (exit 0; REVIEW lines by hand).
- 8: add O-30, O-31, O-32 to `docs/research/DECISIONS.md` as **open questions** (not decisions; clearly labelled, owner's answer pending), and the audit's B-rows to `ROADMAP.md`.
Then lint, `argmap_check.py`; push `origin research` and `origin research:master`; confirm the Pages URL returns 200 with the new content (curl).
**Do not touch:** `research/checks/f8f_m604_scale_load.py` (analyst writing it). No milestone post. RAM: one local process, no browsers. Explicit paths. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one block, no blank line between).
