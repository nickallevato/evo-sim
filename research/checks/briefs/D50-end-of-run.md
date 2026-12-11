# Brief: D-50 end-of-run bookkeeping (operator; parts of close-batch and republish-board)

Lead, 2026-12-11, D-50 run (stop by 20:40 UTC). Checks integrated this run: F8d (#99), F8b (#100), F8c (#101), L5-C1a (#102), F8e (#103), F8a (#104). Map work: D-46..D-49 (tree, notebook, ledger, ELI text, described, F3-F6, F9, F11, F12).

**Do (in this order, one commit each where natural, explicit paths):**
1. `docs/research/ROADMAP.md` section F rows F1-F12: set the status column to what is done, with commit/review refs (F1 = L5-C1a #102, M-301 open; F8 = F8a #104, F8b #100, F8c #101, F8d #99, F8e #103; F2 per its R4/records state, check git log; F3/F4/F5/F6/F9/F11/F12 done per D-49 commits). F7 and F13 stay with the owner. Do not change other sections.
2. `docs/research/math/REMAINING.md`: add (a) AR-id alias registry note (`docs/research/math/arg-aliases.yaml`, `arg_map.py index` auto-records; old ids resolve); (b) R5 sensitivity table does not exist yet: when built (X-VARLIST), add row "beneficial DFE mean" with decisive a = 0.966 / 0.868 / 0.719 at 0.003 / 0.01 / 0.03, letters A-C / A-M / A-M (R4-F8e); (c) a hard-selection test of the 230 cap would need a load or finite-supply metric, not R_int (R4-F8a); (d) owner decisions: whether to publish local tags f8a-prereg-worktree-9c10abb / f8a-posthoc-worktree-8d572fa; the F8b fix-pass R1 precedent proposal (`research/checks/briefs/F8b-fix-pass.md`); F13.
3. Counts: refresh `docs/arguments/README.md`, `README.md`, `docs/HANDOFF.md` counts per integrate-check (reviews to #104; claim/defeater counts from the tools). HANDOFF "Still open": one line each for M-301 (open, row iv pending), M-505 (blocked; A-M conditional on DFE mean), M-604 (open; soft S-C reading-dependent, hard H-U). Grep, read only needed lines.
4. `research/tools/readme_figs.py`; `git checkout` SVGs whose only change is random ids.
5. Board: write `research/tools/board/upd26.py` against the current files of record (pattern of upd25.py), run it, run `research/tools/board/scope_guard.py` (must exit 0; check its REVIEW lines by hand), commit.
6. Push `origin research`, then `git push origin research:master` (pre-approved). Confirm https://nickallevato.github.io/evo-sim/research/status.html returns 200 and shows the new counts (curl + grep; allow a few minutes for Pages; no browser).

**Not:** milestone post, source refresh, criticality pass (owner's call; needs a refresh first). No tag pushes. RAM: one local process at a time (<500 MB), no browsers.
Report ≤300 words: commits, counts before/after, scope_guard result, URL check.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
