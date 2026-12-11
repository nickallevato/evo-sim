# R4 F8a / M-505 and M-604: the mutator exponent a on a human map with a DFE, and R_int at n_mid >= 230 under a realistic map (soft and hard)

Status: write-up, 2026-12-11 (brief `research/checks/briefs/F8a-write-up.md`, 428fe32). Gap: owner (D-45/D-49/D-50). No verdict value changes here (registration s5: moves are "reported to the lead, never applied here"); everything under "Proposed" is a proposal for the lead and the review. No claim file, ledger, argmap or `objects.yaml` is edited. Bands as scored by the script: **M-604 soft S-C** (n_mid* = 4791), **M-604 hard H-C**, **M-505 A-M resolved** (a = 0.875 +- 0.012). Predictions: 9 of 11 audit predictions hit; **P5 and P10 miss**. My independent recompute agrees with the script on every band, exponent and prediction. The M-505 band is conditional on the unsourced DFE mean (R4-F8e Block R, R-SENS-003). The hard H-C depends on reading the 230 as open loci rather than intermediate-frequency loci (see Readings).

**Fix pass, 2026-12-11** (brief `research/checks/briefs/F8a-fix-pass.md`, ffde1ad; review `REVIEW-R4-F8a-combined.md`, 1636dc3; see "Review resolution" at the end). Lead rulings applied. Proposed for the field: **soft S-C, reading-dependent** (reading (a), n_mid, the quote's own words; under reading (b), n_seg, soft is S-U, leaning critic). **Hard H-U (not a test of the 230 cap)** under both readings: the hard R_int is pinned to 1 by its bookkeeping, so the hard Day band was reachable only through extinction (a load test). H-C stays in the Readings table as the mechanical n_open result. The hard arm gives no credit to either side. The script's printed bands above are unchanged as registered; this is a proposal for integration.

## Files
- Registration: `research/checks/f8a_m505_m604.py`, commit `2e902fa` (docstring s1-s6, predictions in s3, bands in s4, verdict moves in s5). **Pre-run post hoc commit `7827def`** (see Run disclosures). The current file's md5 `a772c6d8…` equals the md5 recorded on the host for the main run and equals `git show 7827def:` of the file. The registered file (`2e902fa`) has md5 `147fff37…`, which equals the md5 recorded in `f8a_hostsmoke.host`.
- The host records name commits `9c10abb` (pre-registration) and `8d572fa` (phase split). These are the worktree commits from which `2e902fa` and `7827def` were cherry-picked; `git diff 8d572fa 7827def` on the script is empty, and `9c10abb` vs `2e902fa` is empty too. Same content, different hashes. *(Fix pass, ruling 3.)* The worktree commits are kept as local tags `f8a-prereg-worktree-9c10abb` and `f8a-posthoc-worktree-8d572fa`. They are **not pushed** to any remote; whether to publish them is the owner's call.
- Engine files (md5 in `f8a_main.host`, all match the working tree): `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…`, `h2_hard_selection_multilocus.py` `6c9f320f…`; `f8a_main_queue.sh` `c8e5ffed…`.
- Raw (`research/checks/results/raw/`, collected in `273a1cb`): `f8a_main.jsonl` (md5 `6696ff85…`, matches the host record), `f8a_analysis.json` (`a65effd1…`, matches), `f8a_analyse.txt`, `f8a_main.out` (phase 1), `f8a_main_p2.out` (phase 2), `f8a_main_queue.sh`, `f8a_main.host`. Host smoke: `f8a_hostsmoke.{jsonl,out,host}`, `f8a_hostsmoke_project.txt`, `f8a_analysis_hostsmoke.json` (committed in `7827def`).
- Sensitivity arm already reviewed: `R4-F8e.md` (Block R = R-SENS-003).

## Run disclosures
- **Timing of the registration.** `9c10abb`/`2e902fa` was authored 2026-12-10 17:39:21 -0700; the host smoke started 17:39:34 -0700 (00:39:34Z, `f8a_hostsmoke.host`) with the registered file (md5 `147fff37…`). Predictions and bands therefore predate every F8a output.
- **Where the registration commits were made (fix pass, ruling 3; review C-4).** The registration and the pre-run post hoc change were first committed in a subagent worktree as `9c10abb` (2026-12-11 00:39:21 UTC) and `8d572fa` (02:06:11 UTC). They were cherry-picked to `research` as `2e902fa` / `7827def`, both with committer time 02:08:41 UTC. That is after the host smoke started (00:39:34 UTC) and after the main run started (02:06:31 UTC, `f8a_main.out`). The file content is identical: `git show 2e902fa:` md5 `147fff37f38d8eba729571270f64b35d` (= `f8a_hostsmoke.host`), `git show 7827def:` md5 `a772c6d81c40a240972cc49ef91f9f6c` (= `f8a_main.host`). So no pre-registration content was changed after outputs were seen. But the order "registered, then run" rests on the worktree commits, on their author dates, which can be set by hand, and on the md5s in the host records. The public `research` branch alone shows the registration commits arriving after the run started. Update 2026-12-11 (owner approved): the worktree commits are now public as tags `f8a-prereg-worktree-9c10abb` and `f8a-posthoc-worktree-8d572fa` on origin (gitea and GitHub). Their dates are still author-set and push time was later, so they document content and lineage, not an independent timestamp.
- **Pre-run post hoc change, `7827def` (disclosed as the registration requires).** The host smoke measured a peak RSS of 1,104 MB in cell `S1|line36.8|M2000|MU1024`, so 4 workers x peak exceeded the 3 GB cap. The change adds an optional third argument `only:<label>` / `skip:<label>`. Phase 1 ran every task except that cell on 4 workers; phase 2 ran its 4 replicates on 2 workers (`f8a_main_queue.sh`). The diff touches only the docstring s6 note, `run_stage()` task selection and the `__main__` argument; grid, seeds, predictions, bands and scoring code are unchanged (checked with `git diff 2e902fa 7827def`). **Disclosure from the commit message:** the smoke's short runs (1-2 reps, burn 2000 + T 500) were seen before this change, including smoke values for registered cells (S1 R_int 0.93/0.91 at 2N*U_b 32/64, 0.43 at 1024; line36.8 smoke a = 0.87; hard VH z = -3.9 on k). Nothing in the registration was changed in response. The smoke's own analysis printed soft S-X, hard "engine invalid (VH failed)", M-505 "A-M unresolved".
- Phase 1: 144 tasks, 19,317 s wall. Phase 2: 4 tasks, 15,681 s wall. Finished 2026-12-11T11:49:56Z on na-workhorse. Total task CPU 29.4 h (registration guess 10-40 CPU-h). Peak RSS 1,121 MB in the phase-2 cell (registration guess "< 700 MB per process"; the split kept 2 x 1.1 GB within the cap).
- **Task count: 148, not 149.** `f8a_main.jsonl` has 150 lines: two headers (`ntasks` 144 and 4) and 148 task lines, 37 cells x 4 replicates, no duplicate replicate ids. The "149 tasks" in `f8a_main.host` and in commit `273a1cb` is a miscount.

## Quotes (re-checked against held text, whitespace-normalised grep)
- F2#q1 (`sources/raw/day/zenodo-18167588.txt`): exact. "the "active zone" of intermediate-frequency alleles imposes a hard limit on pipeline capacity of approximately 230 simultaneous sweeps."
- E7#q2 (`sources/raw/day/zenodo-23003785.txt`): exact for the part checked ("The headline result: a 100-fold increase in mutation rate produces only an approximately 8.5-fold increase in fixation throughput by clone-pair analysis at 50K (from 893 gen/fix to 104.7 gen/fix), or a 17-fold increase by metagenomics at 60K (from 1…").
- E7#q1 and E7#q3: as re-checked in R4-F8e (E7#q3 exact; E7#q1 reads "8–17×" in the held text, transliterated "8-17x").
- F2 claim file l.32 (the audit's falsifier): exact against `docs/research/claims/F2-multi-locus-interference-feasibility.md` l.32.
- F2#q2 (Good et al. 2017): taken as registered, not re-grepped (no number from it enters a score).

## Results (REGISTERED analysis, as printed in `f8a_analyse.txt`)
R_int = observed rate / k0, where k0 is the independent-sites rate (soft: M x U x u(s), with E[u] over the DFE in arm D; hard: the imposed demand lam). Values slightly above 1 are replicate noise around the independent-sites expectation.

**Validations.** Both passed, so no arm is "engine invalid".
- VM (map_mask vs Haldane, 200,000 meioses): line36.8 d = 0.01: 0.00978 vs 0.00990; d = 0.1: 0.0916 vs 0.0906; d = 0.5: 0.3160 vs 0.3161; g23 between groups 0.4996 vs 0.5; g23 within, d = 0.1: 0.0908 vs 0.0906. All within 0.01. **VM = True.**
- VH (hard_map_run(free) vs H2.run): k z = -0.20 (lam 0.2) and +0.25 (lam 0.4); n_open z = -1.84 (lam 0.2) and +0.49 (lam 0.4). All |z| < 2.5. **VH = True.**

**M-604 soft (S1 on the 36.8 M line, N = 1000, s = 0.01, 4 reps; window = n_mid in [230, 690]).**

| cell (2N*U_b) | R_int +- SE | R_int - 2 SE | n_mid | in window |
|---|---|---|---|---|
| 32 | 0.943 +- 0.014 | 0.916 | 267 | yes |
| 64 | 0.900 +- 0.011 | 0.879 | 526 | yes |
| 128 | 0.821 +- 0.008 | 0.806 | 993 | no |
| 512 | 0.566 +- 0.001 | 0.563 | 3006 | no |
| 1024 | 0.426 +- 0.002 | 0.423 | 4791 | no |
| S2 control, line1.5, 64 | 0.443 +- 0.003 | (R + 2 SE = 0.449) | 338 | (control) |
| S3, M = 5000, 64 | 0.885 +- 0.004 | 0.878 | 510 | (N check) |

Both window cells have R_int - 2 SE >= 0.5: **S-C**. n_mid* (smallest S1 n_mid with R_int < 0.5) = **4791** (> 690, so the s5 "n_mid* > 690" clause applies). Between n_mid 3006 (R_int 0.566) and 4791 (0.426) R_int crosses 0.5; the grid has no cell in between.

**M-604 hard (hard_map_run, M = 1000, s = 0.01, infinite supply, burn 2000 + 3000 generations, 4 reps; window = line36.8 and g23 cells with mean n_open >= 230 where free persists).** No replicate went extinct in any hard cell.

| map, (lam, R) | R_int +- SE | R_int - 2 SE | n_open | n_mid | window |
|---|---|---|---|---|---|
| free (0.2, 10) | 1.010 +- 0.008 | 0.994 | 172 | 77 | ref |
| free (0.4, 10) | 1.001 +- 0.013 | 0.976 | 258 | 119 | ref |
| free (0.4, 20) | 0.999 +- 0.013 | 0.973 | 258 | 120 | ref |
| free (0.8, 100) | 1.004 +- 0.004 | 0.996 | 342 | 168 | ref |
| line36.8 (0.2, 10) | 0.953 +- 0.026 | 0.901 | 165 | 73 | no (n_open < 230) |
| line36.8 (0.4, 10) | 0.996 +- 0.006 | 0.985 | 258 | 121 | yes |
| line36.8 (0.4, 20) | 0.995 +- 0.014 | 0.966 | 258 | 119 | yes |
| line36.8 (0.8, 100) | 1.003 +- 0.004 | 0.996 | 342 | 166 | yes |
| g23 (0.2, 10) | 0.984 +- 0.039 | 0.907 | 168 | 75 | no (n_open < 230) |
| g23 (0.4, 10) | 0.994 +- 0.010 | 0.974 | 257 | 120 | yes |
| g23 (0.4, 20) | 0.999 +- 0.010 | 0.978 | 256 | 119 | yes |
| g23 (0.8, 100) | 0.995 +- 0.012 | 0.972 | 342 | 166 | yes |
| line1.5 (0.2, 10) | 1.000 +- 0.012 | 0.976 | 181 | 77 | (control) |
| line1.5 (0.4, 10) | 0.986 +- 0.008 | 0.971 | 262 | 114 | (control, P10) |
| line1.5 (0.4, 20) | 1.006 +- 0.019 | 0.968 | 265 | 117 | (control) |
| line1.5 (0.8, 100) | 1.001 +- 0.009 | 0.983 | 338 | 156 | (control) |

All six window cells have R_int - 2 SE >= 0.5 (lowest 0.966): **H-C**. (The n_mid column is printed by the script but is not the registered hard metric; see Readings.)

**Hard arm: realised population, selective death and load (fix pass, POST HOC, descriptive; `research/checks/f8a_posthoc_fixpass.py`, fb07eb2, output `raw/f8a_posthoc_fixpass.json`; reproduces the reviewer's C-2, C-5 and K-2 numbers).** `hard_map_run` has K = M = 1000. N is the post-selection count, so the realised N is K x nfrac. "dead" is the mean selective juvenile death, 1 - wbar. L = -ln(nfrac) is the log-load. ΔL is L minus L(free) at the same (lam, R), with combined SE.

| map, (lam, R) | realised N (rep range) | dead | L +- SE | L per open locus | ΔL vs free +- SE (z) | ln R - L |
|---|---|---|---|---|---|---|
| free (0.2, 10) | 286 (276-303) | 0.714 | 1.254 +- 0.021 | 0.00727 | ref | 1.05 |
| free (0.4, 10) | 144 (139-154) | 0.856 | 1.937 +- 0.023 | 0.00751 | ref | 0.37 |
| free (0.4, 20) | 145 (133-153) | 0.856 | 1.935 +- 0.029 | 0.00750 | ref | 1.06 |
| free (0.8, 100) | 75 (73-76) | 0.925 | 2.595 +- 0.009 | 0.00760 | ref | 2.01 |
| line36.8 (0.2, 10) | 303 (286-320) | 0.697 | 1.195 +- 0.028 | 0.00725 | -0.059 +- 0.035 (-1.66) | 1.11 |
| line36.8 (0.4, 10) | 145 (144-147) | 0.855 | 1.930 +- 0.006 | 0.00747 | -0.007 +- 0.023 (-0.30) | 0.37 |
| line36.8 (0.4, 20) | 145 (134-159) | 0.855 | 1.936 +- 0.036 | 0.00751 | +0.001 +- 0.047 (0.02) | 1.06 |
| line36.8 (0.8, 100) | 73 (72-74) | 0.927 | 2.612 +- 0.006 | 0.00763 | +0.017 +- 0.011 (1.53) | 1.99 |
| g23 (0.2, 10) | 297 (268-323) | 0.703 | 1.216 +- 0.048 | 0.00723 | -0.037 +- 0.052 (-0.71) | 1.09 |
| g23 (0.4, 10) | 146 (143-151) | 0.854 | 1.923 +- 0.013 | 0.00749 | -0.015 +- 0.026 (-0.56) | 0.38 |
| g23 (0.4, 20) | 146 (142-151) | 0.853 | 1.922 +- 0.015 | 0.00750 | -0.013 +- 0.033 (-0.40) | 1.07 |
| g23 (0.8, 100) | 73 (72-75) | 0.926 | 2.611 +- 0.013 | 0.00764 | +0.016 +- 0.016 (1.00) | 1.99 |
| line1.5 (0.2, 10) | 252 (238-268) | 0.748 | 1.378 +- 0.025 | 0.00760 | +0.124 +- 0.032 (3.84) | 0.92 |
| line1.5 (0.4, 10) | 131 (125-137) | 0.869 | 2.035 +- 0.022 | 0.00777 | +0.098 +- 0.031 (3.13) | 0.27 |
| line1.5 (0.4, 20) | 130 (124-136) | 0.870 | 2.044 +- 0.020 | 0.00773 | +0.109 +- 0.036 (3.05) | 0.95 |
| line1.5 (0.8, 100) | 72 (70-74) | 0.928 | 2.627 +- 0.013 | 0.00778 | +0.032 +- 0.016 (1.97) | 1.98 |

Post hoc reading of this table:
- **The hard arm does not run at N = 1000.** Realised N is about 72-303 across all hard cells and **73-146 in the six window cells**. Selective juvenile death is 70-93% (85-93% in the window cells). One window cell per map is R = 100, which s2 itself calls "above any human reproductive excess".
- **The hard R_int is pinned to 1 by the engine's bookkeeping (review C-3; I checked it against `hard_map_run`, `f8a_m505_m604.py` l.249-258).** A locus leaves the open set only by fixing; a lost copy is re-seeded. So, exactly, fixations in the recorded window = openings + n_open(start) - n_open(end). That gives R_int = Poisson(lam T)/(lam T) - Δn_open/(lam T), with expectation 1 unless the population dies or overflows. The Poisson-only 4-rep SE is 0.020 / 0.014 / 0.010 at lam 0.2 / 0.4 / 0.8, the same size as the observed SEs. For R_int < 0.5, n_open would have to grow by more than 0.5 lam T (300 loci at lam 0.2, 600 at lam 0.4) inside the window. At about 0.0075 log-fitness per open locus that adds 2.2-4.5 log units of load, more than the margins ln R - L (0.27-2.01), so the population would die first. **The hard Day band was reachable only through the extinction clause: a load and persistence test, not a test of throughput interference.**
- **Hard selection does cap the count, through load (review C-5, D-5).** The load per open locus is 0.0072-0.0078 in every cell (mean 0.00753). The sustainable open count is then about ln R / 0.00753: about 92 at R = 2 (matching H2's "at R = 2, 90 persisted and 167 did not", Gc l.54), 230 at R ≈ 5.65, 306 at R = 10, 398 at R = 20 and 612 at R = 100. That cap is the cost of selection (branch H). It rises with R, and linkage on the human-length maps does not change it.
- **On load, the hard arm has power, and the human-length maps show a null (review K-2).** The 1.5 M map carries detectably more load than free (ΔL +0.098 to +0.124, z 3.1-3.8, at lam 0.2 and 0.4). line36.8 and g23 differ from free by -0.059 to +0.017 (|z| <= 1.66). This metric was not registered. It does not rescue P10 or move any band.

**M-505 (arm D: exponential DFE, mean 0.01, s_max 0.1; exponent a = ln(rate ratio) / ln 100).**

| mode | pair | a +- SE | fold per 100x | band |
|---|---|---|---|---|
| line36.8 | 0.32 -> 32 | 0.968 +- 0.008 | 86.2x | (secondary) |
| **line36.8** | **3.2 -> 320 (decisive)** | **0.875 +- 0.012** | **56.2x** | **A-M resolved** (a +- 2 SE = 0.851-0.898) |
| line1.5 | 0.32 -> 32 | 0.845 +- 0.005 | 48.9x | |
| line1.5 | 3.2 -> 320 | 0.641 +- 0.007 | 19.1x | |
| clonal | 0.32 -> 32 | 0.614 +- 0.007 | 16.9x | |
| clonal | 3.2 -> 320 | 0.728 +- 0.010 | 28.6x | |

Printed lines: `BANDS: M-604 soft S-C (n_mid* = 4791.2875); M-604 hard H-C; M-505 A-M resolved`; `PREDICTIONS: P1=hit P2=hit P3=hit P4=hit P5=miss P6=hit P7=hit P7b=hit P8=hit P9=hit P10=miss`.

**Independent recompute (post hoc, descriptive; stdlib-only script outside the repo, one process, 14 MB, < 1 s, reading `f8a_main.jsonl` without importing project code).** Reproduces every number above to the printed precision: S1 window cells 0.9432 +- 0.0137 (n_mid 267.1) and 0.9001 +- 0.0108 (525.7); n_mid* 4791.3; the six hard window cells and their n_open; all six exponents (decisive 0.8749 +- 0.0118); P5 a = 0.8749 < 0.88; P10 diff 0.0148. My scoring agrees with the script's on every band and every prediction.

## Predictions versus results (every registered prediction)
| id | side | registered prediction | result | score |
|---|---|---|---|---|
| DAY-604 | Day | R_int < 0.5 at n_mid >= 230 (n_open >= 230 hard) on the realistic map, soft and hard | soft window 0.943, 0.900; hard window 0.995-1.003; R_int < 0.5 first at n_mid 4791 | **miss** (scored by the bands S-C / H-C; see Readings for the "some n_mid >= 230" reading). *Fix pass:* soft part miss; hard part scored mechanically, but per C-3 it is not a test of the 230 cap (H-U in the proposed field) |
| DAY-505 | Day | a <= 0.65 in the recombining human-map arm | 0.875 +- 0.012 | **miss** |
| CRIT-604 | critic (audit's construction) | R_int >= 0.5 at n_mid >= 230 on the realistic map | soft S-C; hard H-C | **hit** (rests on the soft arm alone: CRIT-604 as registered has no hard clause; review K-1) |
| CRIT-505 | critic (audit's construction) | a >= 0.90 in the recombining human-map arm | 0.875 +- 0.012 (upper 2 SE 0.898) | **miss** |
| P1 | audit | S1 R_int >= 0.85 at 32 and 64 | 0.943, 0.900 | hit |
| P2 | audit | S1 R_int(1024) in [0.30, 0.85] and < R_int(32) | 0.426 < 0.943 | hit |
| P3 | audit | S2 (line1.5, 64) R_int < 0.60 | 0.443 | hit |
| P4 | audit | S3 R_int >= S1(64) - 0.05 = 0.850 | 0.885 | hit |
| **P5** | audit | D line36.8 a(3.2 -> 320) in [0.88, 1.00] | 0.875 +- 0.012 | **miss** (short by 0.005, 0.44 SE) |
| P6 | audit | D line36.8 a(0.32 -> 32) >= 0.95 | 0.968 | hit |
| P7 | audit | D clonal a(0.32 -> 32) in [0.45, 0.80] | 0.614 | hit |
| P7b | audit | D line1.5 a(3.2 -> 320) <= 0.85 | 0.641 | hit |
| P8 | audit | hard \|R_int(map) - R_int(free)\| <= 0.10 for line36.8 and g23 where free persists | largest gap 0.057 (line36.8, lam 0.2) | hit (near-certain, not severe: every term has expectation 1, C-3) |
| P9 | audit | hard \|R_int(line36.8) - R_int(g23)\| <= 0.05 | largest gap 0.031 (lam 0.2) | hit (near-certain, not severe: C-3) |
| **P10** | audit | hard line1.5 at (0.4, 10): R_int < R_int(free) - 0.10, or >= 2 of 4 reps extinct | 0.986 vs 1.001 (gap 0.015); 0 extinct | **miss** |
| VM | validation | mask within 0.01 of Haldane | all five rows within 0.01 | pass |
| VH | validation | \|z\| < 2.5 for k and n_open | max \|z\| 1.84 | pass |

Tally: Day 0/2, critics 1/2 (CRIT-604, qualified), audit 9/11. The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32). Both sides' M-505 predictions miss: the decisive exponent falls in the registered middle band.

*Tally split by arm (fix pass, C-1 / C-3; registered scores above unchanged):*

| part | Day | critics | note |
|---|---|---|---|
| M-604 soft | DAY-604 soft: miss | CRIT-604: hit (S-C, reading (a); S-U, leaning critic, under reading (b)) | Day band shown reachable in-run (S2) |
| M-604 hard | DAY-604 hard: no test of the 230 cap (H-U) | no hard clause in CRIT-604; no credit | mechanically H-C under reading (b); R_int pinned to 1 (C-3) |
| M-505 | DAY-505: miss | CRIT-505: miss | A-M, conditional on the DFE mean |
| audit | 9/11, of which P8 and P9 are near-certain hits (not severe) | | P5 and P10 miss |

**Reachability (ST-05), as registered in s4.** Soft Day band: shown reachable in-run (S2, line1.5, R_int + 2 SE = 0.449 < 0.5 at n_mid 338, inside the window), so S-C was a test that could have failed. M-505: both sides' bands were reached by other pairs in the same grid (Day: clonal 0.614 and line1.5 0.641 <= 0.65; critics: line36.8 0.32 -> 32 = 0.968 >= 0.90). **Hard Day band: not shown reachable.** s4 says "P10 shows the mechanism on line1.5"; P10 missed, so no hard cell in this run reached the H-D band or came near it (lowest window R_int - 2 SE 0.966; no extinctions). *Fix pass (C-3):* the R_int < 0.5 clause of H-D could not be reached without extinction (see the post hoc hard table). The only route to H-D was the extinction clause, which tests load and persistence, not throughput interference. So H-C does not meet ST-05 as a test of interference.

### The two misses, without rescue
- **P5 (miss).** The audit predicted that the decisive human-map exponent would be near linear (>= 0.88). It is 0.875. The miss is small (0.005, under half an SE), but the registered interval is what it is, and the prediction is scored as a miss. Descriptive, post hoc: the decisive pair's high-supply cell (D line36.8 320) has n_mid 1282 and R_int 0.561. S1 at single s = 0.01 has R_int 0.821 at n_mid 993 and 0.566 at n_mid 3006. So at similar n_mid the DFE arm loses more throughput to interference than the single-s arm. The registration's P5 interval did not allow for that; the audit's prior from F2 (single s, free recombination a = 1.00) was too optimistic about the DFE arm.
- **P10 (miss).** The audit predicted that the hard arm on a 1.5 M map would show interference (R_int at least 0.10 below free, or extinctions) at (0.4, 10). It shows a gap of 0.015 and no extinctions. Descriptive, post hoc: the hard cells at (0.4, 10) have n_mid about 115-121, against n_mid 338 in the soft S2 cell where the same map gave 0.443, and against 208 in R4-F2-A's soft line1.5 (0.572). The hard arm's intermediate-frequency load is under half the soft arm's. Also, in H2's infinite-supply setting a lost beneficial copy is re-seeded (`h2_hard_selection_multilocus.py` l.25-26), so in steady state every opened locus eventually fixes and k_obs tracks lam unless the population dies or n_open keeps growing. On that construction R_int can fall below 1 mainly through non-stationarity or extinction, not through lost sweeps. This is my reading of the engine, for the review to rule on (Looked wrong, item 1); it would explain P10 and means H-C is a weak test of interference. *Fix pass (C-3, lead ruling):* confirmed, and stronger. The identity pins the hard R_int's expectation to 1, so P10 could hit only through extinctions. P10 stays a miss with no rescue. Its cause is the audit's own design error: the registration did not see the identity (listed under "the audit's own errors").

## Post hoc, descriptive only (no band or verdict depends on these)
- n_mid* lies between 3006 and 4791 on the 36.8 M line at N = 1000, s = 0.01: 13x to 21x Day's 230. *Fix pass (D-2):* under arm D's DFE the crossing is lower. D line36.8 gives R_int 0.897 +- 0.020 at n_mid 227 and 0.561 +- 0.003 at n_mid 1282, and no D cell falls below 0.5. So under the DFE, n_mid* is only bounded below, by 1282 (more than 5.5x Day's 230). A log-linear extrapolation through those two cells puts it near 1756 (about 7.6x), but that is an extrapolation. Summary: **13-21x at single s = 0.01; above 1282 (more than 5.5x) under arm D's DFE.**
- R_int on S1 falls monotonically with load: 0.943 (n_mid 267), 0.900 (526), 0.821 (993), 0.566 (3006), 0.426 (4791). Interference on the human map is real and grows with load; it is weak in the 230-690 window.
- Exponent by mode (0.32 -> 32 / 3.2 -> 320): clonal 0.614 / 0.728, line1.5 0.845 / 0.641, line36.8 0.968 / 0.875. The 36.8 M line gives the highest a on both pairs. On the lower pair a rises with map length (clonal < 1.5 M < 36.8 M); on the high-supply pair the clonal mode is less sublinear than line1.5 (0.728 vs 0.641), as F8e also found at mean 0.03, so map length does not order the modes on every pair.
- Clonal a(0.32 -> 32) = 0.614, 16.9x, coincides with Day's metagenomic 17x. The parameters (N = 1000, DFE mean 0.01) were not fitted to the LTEE; this is a coincidence of the grid, not a test of the LTEE numbers.
- Hard arm: n_open is 2.0-2.4x n_mid across the cells (free (0.8, 100) 2.04; line1.5 (0.2, 10) 2.36; e.g. 258 vs 121 at line36.8 (0.4, 10); corrected in the fix pass from "about 2.1x in every cell", C-6). The largest hard n_mid in any cell is 168 (free, (0.8, 100)).

## Readings (RD) of the quotes F8a scores against
| quote | reading | what F8a says under it |
|---|---|---|
| F2#q1 "the "active zone" of intermediate-frequency alleles ... approximately 230 simultaneous sweeps" | **(a) count of intermediate-frequency loci** (n_mid, 0.1 < p < 0.9, as in R4-F2-A and the soft arm). Closest to the words "active zone of intermediate-frequency alleles". | Soft: S-C (as scored). Hard: no hard cell reaches n_mid 230 (max 168), so the hard window would be empty: **H-U, untested**. *Fix pass: this reading goes in the field (lead ruling C-1).* |
| F2#q1 | **(b) count of open (segregating) sweeping loci** (n_open; the registration's hard metric, s3 DAY-604). Fits "simultaneous sweeps". | Soft (corrected in the fix pass, C-1): the soft engine records the count that matches the hard arm's n_open, the segregating beneficial loci n_seg. In S1 n_seg is 761 / 1500 / 2829 / 9138 / 15623 at 2N*U_b 32 / 64 / 128 / 512 / 1024, about 2.85-3.26x n_mid. No S1 cell falls in [230, 690], so the soft arm is formally **S-U**, leaning critic: R_int is 0.943 at n_seg 761 and falls with load, so any cell inside the window would be at least as high. That is an extrapolation, not a band. (The write-up's "n_open = n_mid by construction" was the script's coding convention, `nact = nmid` in `summarize()`, not a fact about the model.) Hard: **H-C** (as scored), but the hard R_int is pinned to 1 (C-3), so it is not a test of the 230 cap. |
| F2#q1 "hard limit ... approximately 230" | **(c) a cap on throughput:** per-locus throughput collapses (R_int < 0.5) once the count reaches about 230. The registration's reading. | Not met near 230 on the 36.8 M line (0.943 at 267, 0.900 at 526); met at n_mid 4791. |
| F2#q1 | **(d) a cap on the count itself:** no more than about 230 sweeps can run at once. | The model's soft arm carries up to 4791 intermediate-frequency loci with R_int 0.43, so the count is not capped near 230 at N = 1000 on this map. Hard (corrected in the fix pass, C-5): the hard arm tests (d) only through the extinction clause. Load caps the open count at about ln R / 0.0075: about 92 at R = 2, 230 at R ≈ 5.65, 306 at R = 10, 612 at R = 100. Linkage on 36.8 M or 23 groups does not change the load (post hoc hard table). That R-dependence is H2's, not new here. |
| DAY-604 wording "R_int < 0.5 at n_mid >= 230" | **(i) at every n_mid >= 230** (a cap binding from 230 on). | Miss. |
| DAY-604 | **(ii) at some n_mid >= 230.** | Hit at n_mid 4791, but this reading makes any cap number above 230 count for Day and does not test 230. The s4 bands (window 230-690, the 3x band fixed in advance) encode (i); I score by the bands. |
| CRIT-604 wording "R_int >= 0.5 at n_mid >= 230" (added in the fix pass, D-4, for symmetry) | **(i) at every n_mid >= 230** | Miss: R_int 0.426 at n_mid 4791. |
| CRIT-604 | **(ii) in the registered window** (the s4 bands, n_mid 230-690) | Hit (S-C). Scored by the bands, as DAY-604 is. |
| E7#q3 "elevated mutation rates exacerbate this interference rather than overcoming it" | **General law** (the registration's reading: the claim is made generally, s3). | Qualitatively true in every pair (a < 1 everywhere; R_int falls with supply on every map). Quantitatively, on the 36.8 M map 100x supply gives 56x (86x on the lower pair), so supply is largely, though not wholly, the bottleneck there. |
| E7#q3 | **LTEE / bacteria only.** | Not tested (the LTEE numbers are a data question, E5/E6). The clonal mode gives 16.9x and 28.6x in this grid, consistent with the reading but not evidence for the LTEE numbers. |

Most defensible reading of F2#q1 for the hard arm: (a). Under it the hard part of CRIT-604 and the H-C band would be "untested", not "critic band". I record both and do not choose between them for the verdict field; the lead and the review rule (RD rule). The soft result is S-C under (a), (b) and (c).

*Fix pass (lead ruling C-1 / C-3).* Summary by reading: (a) n_mid gives soft S-C and hard H-U; (b) n_open / n_seg gives soft S-U (leaning critic) and hard H-C mechanically. The field takes reading (a), whose words ("intermediate-frequency alleles") are the quote's own: **soft S-C, with a `reading-dependent:` note** and both rows in the Readings table. The hard arm goes in the field as **H-U (not a test of the 230 cap) under both readings**, because its R_int is pinned to 1 (C-3). H-C under (b) is kept here as the mechanical n_open result. The earlier sentence "The soft result is S-C under (a), (b) and (c)" is wrong for (b), which is S-U.

## Proposed (only what s5 licenses; the lead and the review rule)
- **Soft S-C (s5), reading-dependent (fix pass, C-1):** F2 and Gc external stay `contested`, with the 230-cap leg narrowed by the soft arm alone: no throughput cap near 230 intermediate-frequency loci at N = 1000, s = 0.01 on the human-length map (n_mid 267 and 526, R_int 0.943 and 0.900). Comment: `reading-dependent:` S-C under reading (a), n_mid, the quote's own words; S-U, leaning critic, under reading (b), n_seg 761-15 623 with no S1 cell in [230, 690]. A candidate move of the 230-cap statement toward `contradicted` is the lead's call per s5, because N = 1e4, other DFEs and epistasis remain untested.
- **Hard H-U, not a test of the 230 cap (fix pass, C-2 / C-3):** the hard arm gives no credit to either side. Mechanically H-C under reading (b): at K = 1000 (realised N about 73-146 in the window cells), R 10-100, 85-93% selective death, 256-342 open loci, R_int 0.995-1.003. But R_int is pinned to 1 by the engine's bookkeeping, so the Day band was reachable only through extinction. If it enters a claim comment, use only: "under reading (b), at R >= 10, linkage on a human-length map did not change persistence or load (post hoc load null)". Never "no cap near 230 ... hard".
- **Gd and H9 (pending):** the hard result is reported as evidence only (s5), with the qualifiers above. It concerns load and persistence, not interference.
- **n_mid* > 690 (s5):** credits Day's mechanism (interference binds on the human map, R_int 0.426 at n_mid 4791) and the critics' magnitude (not near 230: n_mid* between 3006 and 4791). Recorded in both "Who this helps" lists below.
- **A-M (s5):** comment only, both sides partly; E6 does not move. Per R4-F8e s5 / Block R (R-SENS-003), the band is reported as conditional on the unsourced DFE mean, with the bracket's letters beside it: **A-C at mean 0.003, A-M at 0.01 (this run) and 0.03**. Any transfer-leg comment for E7/A5b/A5d carries that qualifier. M-505 stays `blocked` (its open field waits on data, not compute).
- **R1 materiality.** No verdict value moves, so R1 is not triggered for any verdict. R1 is defined for an author's slip; for information, by its 25% yardstick: (1) the 230-cap leg: the model's first n_mid with R_int < 0.5 is 13-21x Day's 230, and Gc's 157,000 is 230 x T / t_transit (Gc internal comment), so if the cap were taken from this model the downstream number would move far more than 25%; but the model is at N = 1000, not human scale, so this is an external question, not a slip. (2) The transfer leg of E7: on the 36.8 M map 100x supply gives 56x (27x-85x across F8e's DFE bracket), more than 25% above Day's 17x at every bracket mean; on the 1.5 M map it gives 19.1x, within 25% of 17x (Day's metagenomic figure, the one nearest to it; against E7#q1's stated average 12.75x it is +50%, against 8.5x +125%; K-4). Day's LTEE numbers themselves are untouched.

## What this does and does not settle
It settles, inside the model (N = 1000, s = 0.01 or an exponential DFE with mean 0.01, s_max 0.1, haploid-equivalent genic selection, one 36.8 M line for the soft arm), that per-locus throughput does not collapse near 230 intermediate-frequency loci on a human-length map: it falls slowly with load and crosses 0.5 only between n_mid 3006 and 4791 (single s; above 1282 under arm D's DFE). It places the human-map mutator exponent in the middle band (a = 0.875, 56x per 100x) at this DFE mean.

It does not settle: N = 1e4 or larger (S3 at N = 2500 gave 0.885 vs 0.900, P4, which is a hint only); other DFEs (F8e shows the exponent moves from A-C to A-M across a 3x bracket of the mean); epistasis; diploid dominance; the human (N s, N r, N U) triple; the hard arm's question at all: its R_int is pinned to 1 (C-3), so it tests load and persistence, not throughput interference; the hard arm runs at realised N about 72-303, not 1000 (C-2); the LTEE numbers (E5/E6). *Fix pass:* the line approximation does not rest on P9, whose terms all have expectation 1. It rests on the s2 argument: a single line only adds linkage, which favours Day.

## Who this helps
**Day side**
- Interference is real on the human map and grows with load (s5 credit for n_mid* > 690): R_int 0.943 -> 0.900 -> 0.821 -> 0.566 -> 0.426 as n_mid goes 267 -> 4791. At high load the human map does bind. Under arm D's DFE the binding comes sooner: R_int 0.561 at n_mid 1282, so a model crossing sits above 1282 (more than 5.5x the 230), not 13-21x as at single s (D-2).
- Day's band is reached on a chromosome-length map: S2 (one 1.5 M group) gives R_int 0.443 at n_mid 338, inside the 230-690 window. A cap-like effect near Day's number exists if the entire beneficial supply sat on a single 1.5 M linkage group (K-3: S2 puts the whole genome's supply, 2N*U_b = 64, on one group with no other chromosome; it is not a tightly linked block inside a human genome).
- Sublinearity holds in every pair (a < 1 everywhere), as E7#q3 says qualitatively. If the entire beneficial supply sat on a single 1.5 M linkage group, the high-supply pair gives a = 0.641 (19.1x), inside Day's A-D band (K-3); the clonal low-supply pair gives 16.9x.
- CRIT-505 missed: the critics' predicted near-linearity (a >= 0.90) on the human map was not reached at the DFE mean 0.01; the upper 2 SE bound is 0.898. The critic band appears only at mean 0.003 (F8e).
- The hard H-C rests on reading (b). Under reading (a), the one closest to Day's words "intermediate-frequency alleles", no hard cell reaches 230 (max n_mid 168), so the hard arm does not test Day's number.
- The hard arm had no working positive control (P10 miss), and its infinite-supply construction may keep R_int near 1 regardless of linkage (Looked wrong, 1). H-C is therefore weak evidence against a hard-selection cap. *Fix pass (C-3, ruling):* confirmed. The hard R_int is pinned to 1, so the hard arm is H-U, not a test of the 230 cap, and gives the critics no credit. It also ran at realised N about 73-146 in the window cells with 85-93% selective death (C-2), not at N = 1000.
- *Fix pass (D-5, post hoc):* hard selection does cap the count near Day's order of magnitude at modest R, through load. The sustainable open count is about ln R / 0.0075: 230 at R ≈ 5.65, about 306 at R = 10, about 92 at R = 2 (as H2). The cost is stated: this is the cost of selection (branch H), not interference. It rises with R, so it supports a different mechanism from the one F2#q1 names.

**Critic side**
- CRIT-604 hit on the soft arm, S-C with margin: R_int 0.943 at n_mid 267 and 0.900 at 526 (R_int - 2 SE 0.916 and 0.879, both far above 0.5). The audit's own falsifier (F2 l.32, "R >= 0.5 at human-like parameters falsifies a binding cap of order 230") is met on the human map length at N = 1000. The test could have failed: the same engine gave the Day band on the 1.5 M control in the same run.
- Magnitude (s5 credit for n_mid* > 690): throughput falls below half only beyond n_mid 3006, 13x Day's 230 (13-21x at single s = 0.01; above 1282, more than 5.5x, under arm D's DFE; D-2). "Parallelism with interference, no cap near 230" (F2#q2's picture) is what the soft arm shows.
- ~~Under reading (b), hard selection with a realistic map (line36.8 and 23 groups) keeps R_int at 0.994-1.003 with 256-342 open loci and no extinctions, so the untested "hard selection with linkage" leg of F2/Gc is now tested in that reading.~~ *Withdrawn in the fix pass (C-2, C-3):* R_int is pinned to 1, so this is not a test of interference, and the hard arm gets no credit. What survives, post hoc and descriptive (K-2): on log-load, which does detect the 1.5 M map (ΔL +0.10 to +0.12, z 3.1-3.8), line36.8 and g23 do not differ from free recombination (|z| <= 1.66) at 256-342 open loci. At R >= 10 and realised N about 72-303, linkage on a human-length map did not change persistence or load.
- DAY-505 missed: the human-map exponent is 0.875 (56x per 100x), outside Day's 8.5-17x band, and on the lower-supply pair 0.968 (86x, P6). The 36.8 M line gives the highest a of the three modes on both pairs, consistent with the critic position that sublinearity depends on linkage (the ordering of clonal and 1.5 M is not monotone on the high-supply pair; see Post hoc).
- S3 (N = 2500) was within P4's 0.05 tolerance: 0.885 vs 0.900, slightly lower, within noise (1.3 combined SE). S3 also changes U_b per copy at fixed 2N*U_b, so it is not a clean N-scaling test (corrected in the fix pass, D-3).
- The 36.8 M single-line approximation adds linkage at 22 junctions, the registration's Day-favourable simplification (s2), so the soft S-C cannot come from extra recombination. (Fix pass, C-3: the earlier claim that P9 shows this is deleted; P9 compares two quantities that both have expectation 1.)
- Magnitude under the DFE (D-2): even in the most Day-favourable result of this run, arm D, a model cap sits above n_mid 1282, more than 5.5x the 230 (K-5).
**Both / the audit's own errors**
- **P5 missed.** The audit predicted a >= 0.88 on the decisive pair and got 0.875. Its prior, carried over from single-s free recombination (a = 1.00 in R4-F2-A), underrated how much a DFE with large-effect mutations interferes at n_mid about 1300.
- **P10 missed, and with it the registered reachability of the hard Day band** (s4: "P10 shows the mechanism on line1.5"). The hard arm was scored H-C without an in-run demonstration that H-D was reachable. Its reachability line was not met.
- **The registration did not record reading (a) of F2#q1 for the hard arm** (RD rule). It used n_open for the hard window and n_mid for the soft window without saying the two differ by about 2x in the hard arm. Under the reading closest to the quote, the hard arm never reached 230.
- **The M-505 band depends on an unsourced input** (DFE mean 0.01, `variables_missing`); F8e's bracket gives A-C to A-M. Any audit statement of "a on a human map" carries that qualifier.
- **The registration did not see that the hard R_int is pinned to 1** (fix pass, C-3, lead ruling). Its bookkeeping (a locus leaves the open set only by fixing; lost copies are re-seeded) makes fixations = openings - Δn_open. So H-D was reachable only through extinction, P8 and P9 were near-certain hits (not severe), and P10 could not hit by interference. That is the audit's design error, not a property of either side's claim. The write-up's sentence "It settles that the 36.8 M line approximates 23 groups closely in the hard arm (P9)" and the critic-list claim drawn from P9 were wrong and are deleted.
- **"No cap near 230 at N = 1000 ... hard" was wrong for the hard arm** (C-2). K = 1000, but the realised N was about 72-303 (73-146 in the window cells), with 70-93% selective juvenile death.
- **"Soft: n_open = n_mid by construction" was a coding convention, not a model fact** (C-1). Under reading (b) the soft arm is S-U, not S-C, and no single reading gives S-C and H-C together.
- **Wording that leaned one way:** "Larger N did not worsen interference" leaned toward the critics (D-3). The two 1.5 M Day credits were worded more broadly than what was tested (K-3). The hard-arm qualifiers were attached to CRIT-604, which has no hard clause (K-1). All corrected in the fix pass.
- **Bookkeeping slips:** "149 tasks" in `f8a_main.host` and `273a1cb` (right: 148); host records name worktree commit hashes (`9c10abb`, `8d572fa`) rather than the branch commits (`2e902fa`, `7827def`); same file content, md5s match. Fix pass (C-4, ruling 3): the worktree commits are local-only (tags, not pushed), and the `research` copies were cherry-picked after the main run started. The order "registered, then run" is therefore not visible in the public history alone.
- **Resource guesses:** peak RSS 1,121 MB against a guess of < 700 MB (caught by the host smoke, which forced the pre-run phase split); CPU 29.4 h, inside the 10-40 h guess.
- The smoke's short runs, including values for registered cells, were seen before the pre-run post hoc change `7827def`; the change touched only task selection.

## Open
1. ~~RD ruling on F2#q1 for the hard arm.~~ Resolved by lead ruling (fix pass): the field takes reading (a); soft S-C (reading-dependent), hard H-U under both readings.
2. ~~Whether the hard arm's R_int can register interference.~~ Resolved (C-3): it cannot; it is pinned to 1. A hard test of the cap would need a different metric, for example load, n_open growth or finite supply (an idea only; no follow-up here).
2b. Whether to publish the local worktree tags `f8a-prereg-worktree-9c10abb` and `f8a-posthoc-worktree-8d572fa`: the owner's call (ruling 3).
3. N = 1e4, other DFEs, epistasis: untested (s5).
4. The 3006-4791 gap: the grid has no S1 cell between them, so n_mid* is bracketed, not located.

## Looked wrong (for the review to rule on)
1. **The hard R_int metric may be structurally insensitive to interference.** In H2's infinite-supply branch a lost copy is re-seeded (l.25-26), so in steady state fixations equal openings and R_int is about 1 unless the population dies or n_open does not reach a steady state. The data fit this: no hard cell, not even line1.5, differs from free by more than 0.06, and n_open on line1.5 at (0.4, 10) is 262 vs 258 on free. If this is right, H-C was near-certain from the design and should carry less weight than S-C; P10's miss is the symptom. **Resolved (C-3):** right, and stronger: the hard R_int is pinned to 1 by an exact identity. Hard is H-U in the proposed field. The post hoc load comparison is descriptive only (K-2).
2. **Hard window metric (n_open) vs the quote's "intermediate-frequency alleles" (n_mid).** See Readings; the registration's s3 states n_open for hard without recording the alternative. **Resolved (C-1, D-1, lead ruling):** reading (a) goes in the field.
3. **The DFE arm interferes more than the single-s arm at similar n_mid** (D line36.8 320: 0.561 at n_mid 1282; S1 128: 0.821 at 993). k0 for the DFE uses E[u(s)] up to s_max 0.1, so large-effect mutations dominate k0. Whether n_mid means the same thing in the two arms (it counts all loci in 0.1-0.9 regardless of s) affects how the soft S-C (single s) and the M-505 middle band (DFE) relate.
4. The host smoke's VH failed (z = -3.9 on k from 2 short reps) and the main VH passed (max |z| 1.84). Nothing was changed between them except run length; noted so the review can confirm the smoke failure was a short-run effect. **Resolved (C-7):** a short-run artefact. Rising n_open in a run shorter than two sojourn times pushes R_int below 1 by the C-3 identity, and the 2-rep SEs make z unstable.
5. "149 tasks" and the worktree hashes (bookkeeping; above). **Resolved (C-8, C-4, ruling 3):** see Run disclosures.

## Review resolution (fix pass, 2026-12-11)
Review `REVIEW-R4-F8a-combined.md` (1636dc3): 0 BLOCKER, 3 MAJOR, 10 MINOR, 8 NOTE. Brief `research/checks/briefs/F8a-fix-pass.md` (ffde1ad), lead rulings applied as given. No verdict value changes here; registered scores and printed bands are unchanged; everything is a proposal for integration. New numbers come from the post hoc script `research/checks/f8a_posthoc_fixpass.py`. It was committed and pushed before it ran (fb07eb2) and writes `raw/f8a_posthoc_fixpass.json`; stdlib only, 13 MB, 0.02 s. It reproduces every post hoc number the reviewer gave for C-1, C-2, C-3, C-5, D-2 and K-2 to the printed precision. The one difference: the hard n_open/n_mid ratio maximum is 2.36 (line1.5 (0.2, 10)), against the reviewer's 2.29 (line1.5 (0.4, 10)).

**MAJOR**
- **C-1, accepted (lead ruling).** "By construction" removed: it was `nact = nmid` in `summarize()`, not a model fact. Readings row (b), soft, now gives n_seg 761-15 623, no S1 cell in [230, 690]: S-U, leaning critic. The field takes reading (a), the quote's own words: soft S-C with a `reading-dependent:` note, both rows in the table. Proposed and the tally are split by arm. Changed: status, Readings (a), (b) and the closing paragraph, Proposed, tally table, audit's own errors.
- **C-2, accepted (lead ruling).** New post hoc hard table: realised N (72-303 overall; 73-146 in the window cells), selective death (70-93%; 85-93% in the window cells), log-load, load per open locus, and ln R - L. The R = 100 cell is noted. The hard clause in Proposed is reworded ("at K = 1000 (realised N about 73-146 in the window cells), R 10-100, 85-93% selective death"), and "no cap near 230 at N = 1000 ... hard" is withdrawn. Changed: Results (post hoc table), Proposed, "does not settle", Who this helps, audit's own errors.
- **C-3, accepted (lead ruling on review items 1 and 2).** Checked the identity against `hard_map_run` (l.249-258): fixations = openings - Δn_open, so R_int has expectation 1 short of extinction or overflow; the Poisson SEs match the observed SEs. Hard is **H-U (not a test of the 230 cap)** in the field under both readings, with H-C kept in Readings as the mechanical n_open result; no credit to either side. P8 and P9 are labelled near-certain hits, not severe. "P9 settles the line approximation" and the critic-list claim drawn from it are deleted; the line approximation rests on s2 (it only adds linkage, which favours Day). P10 stays a miss and is logged as the audit's design error. Reachability now says H-D was reachable only through extinction. The load comparison is reported as descriptive only (K-2).

**MINOR**
- **C-4, accepted (ruling 3).** Run disclosures now record the UTC commit times (worktree 00:39:21 and 02:06:11; cherry-picks 02:08:41, after the smoke and the main-run start at 02:06:31). They also record the identical md5s (`147fff37…`, `a772c6d8…`), the local-only tags `f8a-prereg-worktree-9c10abb` and `f8a-posthoc-worktree-8d572fa` (not pushed; publishing them is the owner's call), and a plain statement that the pre-registration claim rests on local-only commits.
- **C-5, accepted.** Readings row (d), hard, is reworded: the hard arm tests (d) only through extinction. Load cap is about ln R / 0.0075 (92 / 230 / 306 / 612 at R = 2 / 5.65 / 10 / 100), linkage on the human-length maps does not change the load, and the R-dependence is H2's.
- **D-1, accepted.** Hard H-U in the field (lead ruling), with C-2 and C-3 added. The only permitted claim-comment wording for the hard arm is "under reading (b), at R >= 10, linkage on a human-length map did not change persistence or load". That wording is in Proposed.
- **D-2, accepted.** "13-21x at single s = 0.01; above 1282 (more than 5.5x) under arm D's DFE" is now in Post hoc and in both Who-this-helps lists. The log-linear extrapolation (about 1756, 7.6x) is labelled an extrapolation.
- **D-3, accepted.** Critic bullet reworded: "within P4's 0.05 tolerance (0.885 vs 0.900; slightly lower, within noise, 1.3 SE)", with the U_b-per-copy caveat.
- **D-4, accepted.** CRIT-604 readings (i) every n_mid >= 230: miss (0.426 at 4791); (ii) the registered window: hit (S-C). Both added to the Readings table and scored by the bands, as DAY-604 is.
- **D-5, accepted.** The Day list now gives the load cap (230 at R ≈ 5.65), with its cost stated: it comes from the cost of selection, not interference, it rises with R, and it is a different mechanism from F2#q1's.
- **K-1, accepted.** The hard qualifiers are removed from the CRIT-604 row; the hit rests on the soft arm alone. Hard qualifiers stay on the hard band and on DAY-604's hard part.
- **K-2, accepted (as descriptive only, per ruling).** Log-load is in the post hoc hard table. 1.5 M is 3.1-3.8 SE worse than free at lam 0.2 and 0.4; line36.8 and g23 are within |z| <= 1.66. It is reported in the critic list and in the Looked-wrong 1 resolution. It does not rescue P10 or move a band.
- **K-3, accepted.** Both 1.5 M Day credits now read "if the entire beneficial supply sat on a single 1.5 M linkage group".

**NOTE** (optional; all taken)
- **C-6:** "about 2.1x in every cell" corrected to 2.0-2.4x (post hoc recompute: maximum 2.36 at line1.5 (0.2, 10), per-cell ratio of replicate means).
- **C-7:** Looked wrong 4 marked resolved as a short-run artefact.
- **C-8:** no change (task count already corrected).
- **D-6:** no change needed.
- **K-4:** R1 bullet (2) names the Day figure (17x) and the +50% / +125% gaps against 12.75x / 8.5x.
- **K-5:** added to the critic list (cap above 1282 even under the DFE).
- **K-6:** no change: CRIT-505 is already scored a miss without rescue.

**Conflicts between the steelman sections:** none left without a ruling. D-1 (H-U) and K-1/K-2 (no hard clause in CRIT-604; load null) are consistent under the lead's C-3 ruling.
