---
name: republish-board
description: Republish the evo-sim status board on GitHub Pages after a board patch. Use after research/tools/board/updN.py has been run and committed.
---

# Republish the board (Pages, D-26)

The board is `docs/research/status.html`. GitHub Pages serves it from `master` `/docs` at https://nickallevato.github.io/evo-sim/research/status.html. The claude.ai Artifact is abandoned and is not updated again (AGENTS.md).

1. Write `research/tools/board/upd<N+1>.py` against the current files of record: counts from `research/checks/lint_research.py` output (scoped values split), the reading-dependent count from `research/tools/rd_count.py`, REVIEW.md numbers. Never take numbers from memory.
2. Run it, then `research/tools/board/scope_guard.py`. It must exit 0 (B-R21 / B-R28): a scoped verdict must carry its scope, and no value may be pulled back to `pending`. Check the new REVIEW lines it prints by hand.
3. Never publish a board written before a verdict field moved: rerun the patch if any claim file changed after it.
4. Commit explicit paths (message in a file, `git commit -F`; `Gap:`, `Co-Authored-By:` and `Claude-Session:` as ONE final block). Push `origin research` and `origin research:master`.
5. After about 3 minutes, check once that the Pages URL returns 200 and shows the new counts (`curl -s -o /dev/null -w '%{http_code}'`, then grep the page for the new review number). Do not poll.
