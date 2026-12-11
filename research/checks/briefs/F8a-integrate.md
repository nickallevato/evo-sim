# Brief: F8a integrate (operator, skill integrate-check)

Lead, 2026-12-11, D-50 run. Check F8a (M-505, M-604), fix-passed: `research/checks/results/R4-F8a.md` (c76ee7f), review `REVIEW-R4-F8a-combined.md` (1636dc3), registration `f8a_m505_m604.py` (2e902fa; pre-run post hoc 7827def; local worktree tags f8a-prereg-worktree-9c10abb / f8a-posthoc-worktree-8d572fa, not pushed).

**Lead call on the s5 option:** the 230-cap statement does NOT move toward `contradicted` (N = 1e4, other DFEs and epistasis untested). No verdict value moves anywhere.

**Record (per R4-F8a "Proposed", wording as written there):**
- REVIEW.md: Review #104 (combined, D-40): F8a (M-505, M-604), counts 0/3/10/8, fix pass c76ee7f; note pre-registration rests on local-only worktree commits (R4-F8a ruling 3).
- QUEUE.md / RESULTS.md: one F8a line/paragraph: soft S-C reading-dependent (S-U under n_seg); hard H-U (not a test of the cap); M-505 A-M conditional on DFE mean (R-SENS-003); n_mid* between 3006 and 4791; P5/P10 misses.
- Claim files F2, Gc (230-cap leg), Gd, H9 (hard result as evidence only), E6/E7/A5b/A5d (M-505 transfer leg with the DFE qualifier; these already have an R4 F8e paragraph). Add "R4 F8a" paragraphs and a `reading-dependent:` comment where the soft arm is cited; fields unchanged. The hard arm may appear only in the narrow wording of Proposed; never "no cap near 230 ... hard".
- `docs/research/math/objects.yaml`: M-604 evidence R4-F8a (status per what the evidence licenses: resolved-by-simulation for N = 1000 soft only, or keep open; say which and why in the commit); M-505 evidence R4-F8a (stays blocked). Regenerate math views and run `math_map_v2.py --check`.
- `compute-manifest.md`: M-505 + M-604 done line (line ~136 "design and run in progress (F8a)").
- Argmap: `chk:F8a`, `rev:R4-F8a-combined`, NOTES section, lineage node; defeaters for both sides if Proposed's "Who this helps" pair warrants (n_mid* credits Day's mechanism and the critics' magnitude); mini-form only for a new claim.
- PREREG-STATUS: rerun `research/tools/prereg_status.py` if it exists and commit its output.
- Lint `--write-hierarchy`, `argmap_check.py`, `argmap_render.py`; `git checkout` SVGs whose only change is random ids.

**Not:** board, milestone post, master push, ROADMAP/README counts (lead batches them). RAM: one local process at a time (<500 MB), no browsers. Commit explicit paths, push origin research. Report ≤300 words.
Trailer: `Gap: owner`, `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, `Claude-Session: https://claude.ai/code/session_01GFAG8XVLTshHraLZbw8ZUn`.
