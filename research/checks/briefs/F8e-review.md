# Brief: F8e combined review (reviewer, D-40)

Lead, 2026-12-11, D-50 run. One fresh reviewer; one file `research/checks/results/REVIEW-R4-F8e-combined.md` with a correctness section (skill review-correctness) and a Day-side and a critic-side steelman section of equal depth (skill review-steelman, both sides in this one file per D-40), same severity labels (MAJOR / MINOR / NOTE).

Inputs: `research/checks/results/R4-F8e.md` (6a5e5cf), registration `research/checks/f8e_m505_dfe.py` (33f744e), raw `research/checks/results/raw/f8e_*` (md5s in `f8e_chain.host`), F8a registration `f8a_m505_m604.py` s2 arm D for context.

Block R (robustness vs F8a main) is pending: F8a main has not been collected. Review it only as written (the rule-applied statement that R-ROBUST is excluded by F8e's own letters); its numbers are added mechanically by `compare` later and are not part of this review.

Allowed path: the review file only. Local compute: one process <500 MB, <1 min. Report ≤300 words: commit, counts by severity, the MAJORs.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
