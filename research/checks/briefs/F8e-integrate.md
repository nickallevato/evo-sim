# Brief: F8e integrate (operator, skill integrate-check)

Lead, 2026-12-11, D-50 run. Check F8e (post hoc DFE-mean sensitivity arm of F8a's M-505 cells), fix-passed and with Block R filled: `research/checks/results/R4-F8e.md` (5c7d829), review `REVIEW-R4-F8e-combined.md` (a07473c), registration `f8e_m505_dfe.py` (33f744e), compare `raw/f8e_compare.json` (ace3d5c).

**What moves:** no claim-file verdict field (registration s5 "VERDICT MOVES: none"; R4-F8e "Proposed"). Record, do not move:
- REVIEW.md: Review #103 (combined, D-40): F8e (M-505 sensitivity), counts 0/2/10/8, fix pass 2b86193, Block R R-SENS-003.
- QUEUE.md / RESULTS.md: one F8e line/paragraph (bands A-C at 0.003, A-M at 0.01/0.03; direction E-C, not attributed to recombination; R-SENS-003).
- Claim files: only those that already cite F8a or M-505 transfer legs (E6, E7, A5b, A5d; grep first). Add an "R4 F8e" paragraph, no field changes. If F8a has no paragraph there yet, still add F8e's, noting F8a's write-up is in progress.
- `docs/research/math/objects.yaml` M-505: add R4-F8e to evidence and the DFE-mean qualifier; status unchanged (open/blocked as now). Regenerate math views as previous integrations did (`math_trace.py`, map/notebook builds with `--check`) only if objects.yaml changed.
- `docs/research/math/compute-manifest.md`: F8e done line.
- Argmap: register `chk:F8e` and review id in `argmap/NOTES.md`; defeaters only if R4-F8e "Proposed" names one (both sides where warranted); mini-form in `standard-forms.md`.
- R5 sensitivity table row "beneficial DFE mean" (X-VARLIST) if the file exists; else note in REMAINING.
- Run `research/checks/lint_research.py --write-hierarchy`, `research/tools/argmap_check.py`, `argmap_render.py`; `git checkout` SVGs whose only change is random ids.

**Do not touch:** `R4-F8a.md` (being written now by another agent), F8a rows. No board patch, no milestone post, no master push (lead does those at end of run).
**RAM:** one local process at a time, <500 MB; no browsers. Commit with explicit paths; push origin research. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
