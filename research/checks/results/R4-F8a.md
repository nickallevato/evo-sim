# R4 F8a / M-505 and M-604: the mutator exponent a on a human map with a DFE, and R_int at n_mid >= 230 under a realistic map (soft and hard)

Status: write-up, 2026-12-11 (brief `research/checks/briefs/F8a-write-up.md`, 428fe32). Gap: owner (D-45/D-49/D-50). No verdict value changes here (registration s5: moves are "reported to the lead, never applied here"); everything under "Proposed" is a proposal for the lead and the review. No claim file, ledger, argmap or `objects.yaml` is edited. Bands as scored by the script: **M-604 soft S-C** (n_mid* = 4791), **M-604 hard H-C**, **M-505 A-M resolved** (a = 0.875 +- 0.012). Predictions: 9 of 11 audit predictions hit; **P5 and P10 miss**. My independent recompute agrees with the script on every band, exponent and prediction. The M-505 band is conditional on the unsourced DFE mean (R4-F8e Block R, R-SENS-003). The hard H-C depends on reading the 230 as open loci rather than intermediate-frequency loci (see Readings).

## Files
- Registration: `research/checks/f8a_m505_m604.py`, commit `2e902fa` (docstring s1-s6, predictions in s3, bands in s4, verdict moves in s5). **Pre-run post hoc commit `7827def`** (see Run disclosures). The current file's md5 `a772c6d8…` equals the md5 recorded on the host for the main run and equals `git show 7827def:` of the file. The registered file (`2e902fa`) has md5 `147fff37…`, which equals the md5 recorded in `f8a_hostsmoke.host`.
- The host records name commits `9c10abb` (pre-registration) and `8d572fa` (phase split). These are the worktree commits from which `2e902fa` and `7827def` were cherry-picked; `git diff 8d572fa 7827def` on the script is empty, and `9c10abb` vs `2e902fa` is empty too. Same content, different hashes.
- Engine files (md5 in `f8a_main.host`, all match the working tree): `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…`, `h2_hard_selection_multilocus.py` `6c9f320f…`; `f8a_main_queue.sh` `c8e5ffed…`.
- Raw (`research/checks/results/raw/`, collected in `273a1cb`): `f8a_main.jsonl` (md5 `6696ff85…`, matches the host record), `f8a_analysis.json` (`a65effd1…`, matches), `f8a_analyse.txt`, `f8a_main.out` (phase 1), `f8a_main_p2.out` (phase 2), `f8a_main_queue.sh`, `f8a_main.host`. Host smoke: `f8a_hostsmoke.{jsonl,out,host}`, `f8a_hostsmoke_project.txt`, `f8a_analysis_hostsmoke.json` (committed in `7827def`).
- Sensitivity arm already reviewed: `R4-F8e.md` (Block R = R-SENS-003).

## Run disclosures
- **Timing of the registration.** `9c10abb`/`2e902fa` was authored 2026-12-10 17:39:21 -0700; the host smoke started 17:39:34 -0700 (00:39:34Z, `f8a_hostsmoke.host`) with the registered file (md5 `147fff37…`). Predictions and bands therefore predate every F8a output.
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
| DAY-604 | Day | R_int < 0.5 at n_mid >= 230 (n_open >= 230 hard) on the realistic map, soft and hard | soft window 0.943, 0.900; hard window 0.995-1.003; R_int < 0.5 first at n_mid 4791 | **miss** (scored by the bands S-C / H-C; see Readings for the "some n_mid >= 230" reading) |
| DAY-505 | Day | a <= 0.65 in the recombining human-map arm | 0.875 +- 0.012 | **miss** |
| CRIT-604 | critic | R_int >= 0.5 at n_mid >= 230 on the realistic map | soft S-C; hard H-C | **hit** (qualified: the hard part holds under the n_open reading only, and the hard arm had no working positive control, P10) |
| CRIT-505 | critic | a >= 0.90 in the recombining human-map arm | 0.875 +- 0.012 (upper 2 SE 0.898) | **miss** |
| P1 | audit | S1 R_int >= 0.85 at 32 and 64 | 0.943, 0.900 | hit |
| P2 | audit | S1 R_int(1024) in [0.30, 0.85] and < R_int(32) | 0.426 < 0.943 | hit |
| P3 | audit | S2 (line1.5, 64) R_int < 0.60 | 0.443 | hit |
| P4 | audit | S3 R_int >= S1(64) - 0.05 = 0.850 | 0.885 | hit |
| **P5** | audit | D line36.8 a(3.2 -> 320) in [0.88, 1.00] | 0.875 +- 0.012 | **miss** (short by 0.005, 0.44 SE) |
| P6 | audit | D line36.8 a(0.32 -> 32) >= 0.95 | 0.968 | hit |
| P7 | audit | D clonal a(0.32 -> 32) in [0.45, 0.80] | 0.614 | hit |
| P7b | audit | D line1.5 a(3.2 -> 320) <= 0.85 | 0.641 | hit |
| P8 | audit | hard \|R_int(map) - R_int(free)\| <= 0.10 for line36.8 and g23 where free persists | largest gap 0.057 (line36.8, lam 0.2) | hit |
| P9 | audit | hard \|R_int(line36.8) - R_int(g23)\| <= 0.05 | largest gap 0.031 (lam 0.2) | hit |
| **P10** | audit | hard line1.5 at (0.4, 10): R_int < R_int(free) - 0.10, or >= 2 of 4 reps extinct | 0.986 vs 1.001 (gap 0.015); 0 extinct | **miss** |
| VM | validation | mask within 0.01 of Haldane | all five rows within 0.01 | pass |
| VH | validation | \|z\| < 2.5 for k and n_open | max \|z\| 1.84 | pass |

Tally: Day 0/2, critics 1/2 (CRIT-604, qualified), audit 9/11. Both sides' M-505 predictions miss: the decisive exponent falls in the registered middle band.

**Reachability (ST-05), as registered in s4.** Soft Day band: shown reachable in-run (S2, line1.5, R_int + 2 SE = 0.449 < 0.5 at n_mid 338, inside the window), so S-C was a test that could have failed. M-505: both sides' bands were reached by other pairs in the same grid (Day: clonal 0.614 and line1.5 0.641 <= 0.65; critics: line36.8 0.32 -> 32 = 0.968 >= 0.90). **Hard Day band: not shown reachable.** s4 says "P10 shows the mechanism on line1.5"; P10 missed, so no hard cell in this run reached the H-D band or came near it (lowest window R_int - 2 SE 0.966; no extinctions).

### The two misses, without rescue
- **P5 (miss).** The audit predicted that the decisive human-map exponent would be near linear (>= 0.88). It is 0.875. The miss is small (0.005, under half an SE), but the registered interval is what it is, and the prediction is scored as a miss. Descriptive, post hoc: the decisive pair's high-supply cell (D line36.8 320) has n_mid 1282 and R_int 0.561. S1 at single s = 0.01 has R_int 0.821 at n_mid 993 and 0.566 at n_mid 3006. So at similar n_mid the DFE arm loses more throughput to interference than the single-s arm. The registration's P5 interval did not allow for that; the audit's prior from F2 (single s, free recombination a = 1.00) was too optimistic about the DFE arm.
- **P10 (miss).** The audit predicted that the hard arm on a 1.5 M map would show interference (R_int at least 0.10 below free, or extinctions) at (0.4, 10). It shows a gap of 0.015 and no extinctions. Descriptive, post hoc: the hard cells at (0.4, 10) have n_mid about 115-121, against n_mid 338 in the soft S2 cell where the same map gave 0.443, and against 208 in R4-F2-A's soft line1.5 (0.572). The hard arm's intermediate-frequency load is under half the soft arm's. Also, in H2's infinite-supply setting a lost beneficial copy is re-seeded (`h2_hard_selection_multilocus.py` l.25-26), so in steady state every opened locus eventually fixes and k_obs tracks lam unless the population dies or n_open keeps growing. On that construction R_int can fall below 1 mainly through non-stationarity or extinction, not through lost sweeps. This is my reading of the engine, for the review to rule on (Looked wrong, item 1); it would explain P10 and means H-C is a weak test of interference.

## Post hoc, descriptive only (no band or verdict depends on these)
- n_mid* lies between 3006 and 4791 on the 36.8 M line at N = 1000, s = 0.01: 13x to 21x Day's 230.
- R_int on S1 falls monotonically with load: 0.943 (n_mid 267), 0.900 (526), 0.821 (993), 0.566 (3006), 0.426 (4791). Interference on the human map is real and grows with load; it is weak in the 230-690 window.
- Exponent by mode (0.32 -> 32 / 3.2 -> 320): clonal 0.614 / 0.728, line1.5 0.845 / 0.641, line36.8 0.968 / 0.875. The 36.8 M line gives the highest a on both pairs. On the lower pair a rises with map length (clonal < 1.5 M < 36.8 M); on the high-supply pair the clonal mode is less sublinear than line1.5 (0.728 vs 0.641), as F8e also found at mean 0.03, so map length does not order the modes on every pair.
- Clonal a(0.32 -> 32) = 0.614, 16.9x, coincides with Day's metagenomic 17x. The parameters (N = 1000, DFE mean 0.01) were not fitted to the LTEE; this is a coincidence of the grid, not a test of the LTEE numbers.
- Hard arm: n_open is about 2.1x n_mid in every cell (e.g. 258 vs 121 at line36.8 (0.4, 10)). The largest hard n_mid in any cell is 168 (free, (0.8, 100)).

## Readings (RD) of the quotes F8a scores against
| quote | reading | what F8a says under it |
|---|---|---|
| F2#q1 "the "active zone" of intermediate-frequency alleles ... approximately 230 simultaneous sweeps" | **(a) count of intermediate-frequency loci** (n_mid, 0.1 < p < 0.9, as in R4-F2-A and the soft arm). Closest to the words "active zone of intermediate-frequency alleles". | Soft: S-C (as scored). Hard: no hard cell reaches n_mid 230 (max 168), so the hard window would be empty: **H-U, untested**. |
| F2#q1 | **(b) count of open (segregating) sweeping loci** (n_open; the registration's hard metric, s3 DAY-604). Fits "simultaneous sweeps". | Soft: n_open = n_mid by construction in the soft arm (script), S-C. Hard: **H-C** (as scored). |
| F2#q1 "hard limit ... approximately 230" | **(c) a cap on throughput:** per-locus throughput collapses (R_int < 0.5) once the count reaches about 230. The registration's reading. | Not met near 230 on the 36.8 M line (0.943 at 267, 0.900 at 526); met at n_mid 4791. |
| F2#q1 | **(d) a cap on the count itself:** no more than about 230 sweeps can run at once. | The model's soft arm carries up to 4791 intermediate-frequency loci with R_int 0.43, so the count is not capped near 230 at N = 1000 on this map. The hard arm with imposed demand cannot test this reading (n_mid is set by lam). |
| DAY-604 wording "R_int < 0.5 at n_mid >= 230" | **(i) at every n_mid >= 230** (a cap binding from 230 on). | Miss. |
| DAY-604 | **(ii) at some n_mid >= 230.** | Hit at n_mid 4791, but this reading makes any cap number above 230 count for Day and does not test 230. The s4 bands (window 230-690, the 3x band fixed in advance) encode (i); I score by the bands. |
| E7#q3 "elevated mutation rates exacerbate this interference rather than overcoming it" | **General law** (the registration's reading: the claim is made generally, s3). | Qualitatively true in every pair (a < 1 everywhere; R_int falls with supply on every map). Quantitatively, on the 36.8 M map 100x supply gives 56x (86x on the lower pair), so supply is largely, though not wholly, the bottleneck there. |
| E7#q3 | **LTEE / bacteria only.** | Not tested (the LTEE numbers are a data question, E5/E6). The clonal mode gives 16.9x and 28.6x in this grid, consistent with the reading but not evidence for the LTEE numbers. |

Most defensible reading of F2#q1 for the hard arm: (a). Under it the hard part of CRIT-604 and the H-C band would be "untested", not "critic band". I record both and do not choose between them for the verdict field; the lead and the review rule (RD rule). The soft result is S-C under (a), (b) and (c).

## Proposed (only what s5 licenses; the lead and the review rule)
- **S-C and H-C (s5):** F2 and Gc external stay `contested`, with the 230-cap leg narrowed: no cap near 230 at N = 1000 on the human map, soft (n_mid 267 and 526, R_int 0.943 and 0.900) and hard (n_open 256-342, R_int 0.994-1.003). The hard clause carries two qualifiers: it holds under reading (b) only (under (a) the hard arm is untested), and the hard arm's positive control failed (P10). A candidate move of the 230-cap statement toward `contradicted` is the lead's call per s5, because N = 1e4, other DFEs and epistasis remain untested.
- **Gd and H9 (pending):** the hard result is reported as evidence only (s5), with the same two qualifiers.
- **n_mid* > 690 (s5):** credits Day's mechanism (interference binds on the human map, R_int 0.426 at n_mid 4791) and the critics' magnitude (not near 230: n_mid* between 3006 and 4791). Recorded in both "Who this helps" lists below.
- **A-M (s5):** comment only, both sides partly; E6 does not move. Per R4-F8e s5 / Block R (R-SENS-003), the band is reported as conditional on the unsourced DFE mean, with the bracket's letters beside it: **A-C at mean 0.003, A-M at 0.01 (this run) and 0.03**. Any transfer-leg comment for E7/A5b/A5d carries that qualifier. M-505 stays `blocked` (its open field waits on data, not compute).
- **R1 materiality.** No verdict value moves, so R1 is not triggered for any verdict. R1 is defined for an author's slip; for information, by its 25% yardstick: (1) the 230-cap leg: the model's first n_mid with R_int < 0.5 is 13-21x Day's 230, and Gc's 157,000 is 230 x T / t_transit (Gc internal comment), so if the cap were taken from this model the downstream number would move far more than 25%; but the model is at N = 1000, not human scale, so this is an external question, not a slip. (2) The transfer leg of E7: on the 36.8 M map 100x supply gives 56x (27x-85x across F8e's DFE bracket), more than 25% above Day's 17x at every bracket mean; on the 1.5 M map it gives 19.1x, within 25% of 17x. Day's LTEE numbers themselves are untouched.

## What this does and does not settle
It settles, inside the model (N = 1000, s = 0.01 or an exponential DFE with mean 0.01, s_max 0.1, haploid-equivalent genic selection, one 36.8 M line for the soft arm), that per-locus throughput does not collapse near 230 intermediate-frequency loci on a human-length map: it falls slowly with load and crosses 0.5 only between n_mid 3006 and 4791. It settles that the 36.8 M line approximates 23 groups closely in the hard arm (P9, gaps <= 0.031). It places the human-map mutator exponent in the middle band (a = 0.875, 56x per 100x) at this DFE mean.

It does not settle: N = 1e4 or larger (S3 at N = 2500 gave 0.885 vs 0.900, P4, which is a hint only); other DFEs (F8e shows the exponent moves from A-C to A-M across a 3x bracket of the mean); epistasis; diploid dominance; the human (N s, N r, N U) triple; whether the hard arm can show interference at all in its infinite-supply setting (P10); the LTEE numbers (E5/E6).

## Who this helps
**Day side**
- Interference is real on the human map and grows with load (s5 credit for n_mid* > 690): R_int 0.943 -> 0.900 -> 0.821 -> 0.566 -> 0.426 as n_mid goes 267 -> 4791. At high load the human map does bind.
- Day's band is reached on a chromosome-length map: S2 (one 1.5 M group) gives R_int 0.443 at n_mid 338, inside the 230-690 window. A cap-like effect near Day's number exists for tightly linked blocks.
- Sublinearity holds in every pair (a < 1 everywhere), as E7#q3 says qualitatively. On the 1.5 M map the high-supply pair gives a = 0.641 (19.1x), inside Day's A-D band; the clonal low-supply pair gives 16.9x.
- CRIT-505 missed: the critics' predicted near-linearity (a >= 0.90) on the human map was not reached at the DFE mean 0.01; the upper 2 SE bound is 0.898. The critic band appears only at mean 0.003 (F8e).
- The hard H-C rests on reading (b). Under reading (a), the one closest to Day's words "intermediate-frequency alleles", no hard cell reaches 230 (max n_mid 168), so the hard arm does not test Day's number.
- The hard arm had no working positive control (P10 miss), and its infinite-supply construction may keep R_int near 1 regardless of linkage (Looked wrong, 1). H-C is therefore weak evidence against a hard-selection cap.

**Critic side**
- CRIT-604 hit on the soft arm, S-C with margin: R_int 0.943 at n_mid 267 and 0.900 at 526 (R_int - 2 SE 0.916 and 0.879, both far above 0.5). The audit's own falsifier (F2 l.32, "R >= 0.5 at human-like parameters falsifies a binding cap of order 230") is met on the human map length at N = 1000. The test could have failed: the same engine gave the Day band on the 1.5 M control in the same run.
- Magnitude (s5 credit for n_mid* > 690): throughput falls below half only beyond n_mid 3006, 13x Day's 230. "Parallelism with interference, no cap near 230" (F2#q2's picture) is what the soft arm shows.
- Under reading (b), hard selection with a realistic map (line36.8 and 23 groups) keeps R_int at 0.994-1.003 with 256-342 open loci and no extinctions, so the untested "hard selection with linkage" leg of F2/Gc is now tested in that reading.
- DAY-505 missed: the human-map exponent is 0.875 (56x per 100x), outside Day's 8.5-17x band, and on the lower-supply pair 0.968 (86x, P6). The 36.8 M line gives the highest a of the three modes on both pairs, consistent with the critic position that sublinearity depends on linkage (the ordering of clonal and 1.5 M is not monotone on the high-supply pair; see Post hoc).
- Larger N did not worsen interference (S3, N = 2500: 0.885 vs 0.900).
- The 36.8 M single-line approximation (which adds linkage at 22 junctions, the registration's Day-favourable simplification) matches 23 groups in the hard arm (P9), so the soft S-C is not an artefact of the line.

**Both / the audit's own errors**
- **P5 missed.** The audit predicted a >= 0.88 on the decisive pair and got 0.875. Its prior, carried over from single-s free recombination (a = 1.00 in R4-F2-A), underrated how much a DFE with large-effect mutations interferes at n_mid about 1300.
- **P10 missed, and with it the registered reachability of the hard Day band** (s4: "P10 shows the mechanism on line1.5"). The hard arm was scored H-C without an in-run demonstration that H-D was reachable. Its reachability line was not met.
- **The registration did not record reading (a) of F2#q1 for the hard arm** (RD rule). It used n_open for the hard window and n_mid for the soft window without saying the two differ by about 2x in the hard arm. Under the reading closest to the quote, the hard arm never reached 230.
- **The M-505 band depends on an unsourced input** (DFE mean 0.01, `variables_missing`); F8e's bracket gives A-C to A-M. Any audit statement of "a on a human map" carries that qualifier.
- **Bookkeeping slips:** "149 tasks" in `f8a_main.host` and `273a1cb` (right: 148); host records name worktree commit hashes (`9c10abb`, `8d572fa`) rather than the branch commits (`2e902fa`, `7827def`); same file content, md5s match.
- **Resource guesses:** peak RSS 1,121 MB against a guess of < 700 MB (caught by the host smoke, which forced the pre-run phase split); CPU 29.4 h, inside the 10-40 h guess.
- The smoke's short runs, including values for registered cells, were seen before the pre-run post hoc change `7827def`; the change touched only task selection.

## Open
1. RD ruling on F2#q1 for the hard arm: reading (a) (n_mid; hard H-U) vs (b) (n_open; hard H-C). The verdict-field proposal depends on it.
2. Whether the hard arm's R_int can register interference at all under infinite supply with re-seeding (Looked wrong, 1). If not, a hard test of the cap needs n_open growth, the dead fraction or finite supply as its metric (an idea only; no follow-up here).
3. N = 1e4, other DFEs, epistasis: untested (s5).
4. The 3006-4791 gap: the grid has no S1 cell between them, so n_mid* is bracketed, not located.

## Looked wrong (for the review to rule on)
1. **The hard R_int metric may be structurally insensitive to interference.** In H2's infinite-supply branch a lost copy is re-seeded (l.25-26), so in steady state fixations equal openings and R_int is about 1 unless the population dies or n_open does not reach a steady state. The data fit this: no hard cell, not even line1.5, differs from free by more than 0.06, and n_open on line1.5 at (0.4, 10) is 262 vs 258 on free. If this is right, H-C was near-certain from the design and should carry less weight than S-C; P10's miss is the symptom.
2. **Hard window metric (n_open) vs the quote's "intermediate-frequency alleles" (n_mid).** See Readings; the registration's s3 states n_open for hard without recording the alternative.
3. **The DFE arm interferes more than the single-s arm at similar n_mid** (D line36.8 320: 0.561 at n_mid 1282; S1 128: 0.821 at 993). k0 for the DFE uses E[u(s)] up to s_max 0.1, so large-effect mutations dominate k0. Whether n_mid means the same thing in the two arms (it counts all loci in 0.1-0.9 regardless of s) affects how the soft S-C (single s) and the M-505 middle band (DFE) relate.
4. The host smoke's VH failed (z = -3.9 on k from 2 short reps) and the main VH passed (max |z| 1.84). Nothing was changed between them except run length; noted so the review can confirm the smoke failure was a short-run effect.
5. "149 tasks" and the worktree hashes (bookkeeping; above).
