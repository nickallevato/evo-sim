# Brief: L5b combined review (reviewer, D-40)

Lead, 2026-12-11. One fresh reviewer; one file `research/checks/results/REVIEW-R4-L5b-combined.md`: correctness section (review-correctness) plus Day-side and critic-side steelman sections of equal depth (review-steelman method, both in this one file); BLOCKER/MAJOR/MINOR/NOTE.
Inputs: `R4-L5b.md` (8363591); registration `research/checks/l5b_ph2_weak_s.py` (7f56d86); raw `research/checks/results/raw/l5b_ph2*` (md5s in `l5b_ph2.host`); context `R4-L5-C1a.md` PH-2 (l.198, 238, 281, 313) and `R4-L5.md` (grep). The old `l5b.host/l5b_chain.sh/l5b_smoke` are an aborted unrelated run.
Check especially: the trajectory bound TB is actually a rigorous upper bound (drift ≤ s/8, sub-Gaussian noise, exact sampling) — if not, say so as BLOCKER; that PH-2's exclusion is not an artefact; the write-up's own "looked wrong" items (A8 scoring scope, "readings agree" vs "not settled", non-blind side predictions, V-neutral unable to fail); whether the k* overlap caveat undercuts the bound for Day; RD readings not ranked (MA-33 open); mirror moves (MA-31).
Allowed path: the review file only. Local compute: one process <500 MB, <1 min. Report ≤300 words. Do not touch f8f files.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one block).
