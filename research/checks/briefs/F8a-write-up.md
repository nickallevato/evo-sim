# Brief: F8a write-up (analyst, skill write-up-check)

Lead, 2026-12-11, D-50 run (stop by 20:40 UTC). Owner directives D-45/D-49/D-50.

**Deliverable:** `research/checks/results/R4-F8a.md`, one commit (explicit paths), pushed to `origin research`.

**Inputs (read; do not rerun main):**
- Registration `research/checks/f8a_m505_m604.py` (2e902fa) docstring s1-s5: P1-P10 (and P7b), bands S-*/H-*/A-*, validations VM/VH, verdict moves s5.
- Raw: `research/checks/results/raw/f8a_analysis.json`, `f8a_analyse.txt`, `f8a_main.jsonl`, `f8a_main.out`, `f8a_main_p2.out`, `f8a_main_queue.sh`, `f8a_main.host` (md5s, finish 11:49:56Z), host smoke `f8a_hostsmoke*`, `f8a_analysis_hostsmoke.json`.
- Script's own scoring: bands M-604 soft S-C (n_mid* 4791), hard H-C, M-505 A-M resolved (a = 0.875 +- 0.012); P5 and P10 miss, the rest hit. Recompute at least the decisive exponents, P5, P10 and the S-C/H-C window cells from `f8a_main.jsonl` (one local process <500 MB, <1 min; `research/.venv/bin/python -I`).
- Sensitivity arm already reviewed: `R4-F8e.md` (Block R = R-SENS-003: F8a's M-505 band is conditional on the unsourced DFE mean 0.01; A-C at 0.003, A-M at 0.01/0.03). Cite it; the M-505 band must carry that qualifier per F8e s5.
- Context: M-505 and M-604 in `docs/research/math/objects.yaml` (grep), `compute-manifest.md` s1-2, the 230-cap claim and the E7/A5b/A5d legs named in s5.

**Scope:** score every registered prediction for both sides; report VM/VH validations; explain each miss (P5, P10) without rescue; RD readings where a quote reads more than one way; R1 materiality for each proposed move; "Who this helps" crediting both sides; "Proposed" lists only what s5 licenses (no field edits).
**Allowed paths:** `research/checks/results/R4-F8a.md` only. Report ≤300 words: commit, prediction table, any disagreement with the script.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
