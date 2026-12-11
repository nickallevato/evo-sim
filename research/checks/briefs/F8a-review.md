# Brief: F8a combined review (reviewer, D-40)

Lead, 2026-12-11, D-50 run. One fresh reviewer; one file `research/checks/results/REVIEW-R4-F8a-combined.md` with a correctness section (skill review-correctness) and a Day-side and a critic-side steelman section of equal depth (review-steelman method, both in this one file per D-40); severities BLOCKER/MAJOR/MINOR/NOTE.

Inputs: `research/checks/results/R4-F8a.md` (1064d28); registration `research/checks/f8a_m505_m604.py` (2e902fa; pre-run post hoc 7827def); raw `research/checks/results/raw/f8a_*` (md5s in `f8a_main.host`; task-count correction appended there by the lead); sensitivity arm `R4-F8e.md` (reviewed, #103) for the M-505 qualifier only.

The write-up asks for rulings; give a reviewer view on each (the lead rules once in the fix-pass brief):
1. Hard-arm H-C under the "intermediate-frequency alleles" reading of Day's 230 quote (no hard cell past n_mid 168): critic band, or untested?
2. Whether the hard metric (H2 re-seeding of lost copies) can show interference at all, i.e. whether the hard Day band was reachable (ST-05), and what that means for the H-C credit and the P10 miss.
3. Host-record hash names 9c10abb / 8d572fa vs 2e902fa / 7827def.
Also check: S-C window cells and n_mid* recomputed; P5 miss (0.44 SE short) reported without rescue; A-M with the F8e qualifier; R1 on every proposed move.

Allowed path: the review file only. Local compute: one process <500 MB, <1 min. Report ≤300 words: commit, counts by severity, the MAJORs, views on 1–3.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
