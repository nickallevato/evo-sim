# Brief: L5c combined review (reviewer, D-40)

Lead, 2026-12-11, D-52. One fresh reviewer; one file `research/checks/results/REVIEW-R4-L5c-combined.md`: correctness (review-correctness) + Day-side and critic-side steelman sections of equal depth (review-steelman method, both in this file); BLOCKER/MAJOR/MINOR/NOTE.
Inputs: `R4-L5c.md` (bf039d5); registration `research/checks/l5c_ph2_stage2.py` (a8ce294; post hoc e6d3b6f JSON fix); raw `research/checks/results/raw/l5c/*.json`, `l5c_*.out`, `l5c_analysis.txt`, `l5c.host`; context `R4-L5b.md` + `REVIEW-R4-L5b-combined.md` (C-1: TB invalid under conditioning).
A post hoc, NOT blind extension (plan 5650e2c: the 13 gate-dropped cells on na-workhorse) is running; it is not part of this review — review the registered run as written.
Check especially: is U_B (E_B) really a valid upper bound for kept-sweep-conditioned counts (the defect that sank L5b's TB)? Does V-cond have teeth? Is E_X's lower limit a valid basis for the DAY band? The PH-2 "EXCLUDED" claim and its post hoc caveats (k = 3 pushes; PCB vs const1e4 0.90); V-pos failure caused by the registered drop order (audit design error); the gate's 3.3x time overestimate and 4x memory underestimate; RD readings unranked (MA-33); mirror moves (MA-31); reachability both ways (MA-32).
Allowed path: the review file only. Local compute: one process <500 MB, <1 min. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn` (one final block, no blank lines between).
