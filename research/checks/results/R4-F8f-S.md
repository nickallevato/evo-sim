# R4 F8f Arm S / M-604: F8a's soft window test at N = 1e4, three s values and the DFE

Status: write-up, 2026-12-12 (brief `research/checks/briefs/F8f-S-write-up.md`, 15304be; Gap: owner). This file covers **Arm S only**. Arm L is written up in `R4-F8f-L.md` (reviewed, fix-passed, with its post hoc N 1e4 addendum); nothing in Arm L is re-scored here. No verdict value changes here (registration s6: moves are "reported to the lead, never applied here"). Everything under "Proposed" is a proposal: the lead makes the one-time F2 / Gc decision for F8f from both arms after review. No claim file, ledger, argmap or `objects.yaml` is edited.

**Headline (registered, as printed, `f8f_S_chain.out` l.117 and l.137):** valid True; every family `S-C` under both count readings; **SUM-C under (a) n_mid and (b) n_seg; CC-C; crossing X-same**; SP reached the Day band and SN the critic band. Predictions: **PS1-PS8 all hit; DAY-S(a) miss, CRIT-S(a) hit, DAY-S(b) miss, CRIT-S(b) hit.** My independent recompute from `f8f_S_main.jsonl` agrees with every band, every cell's R_int and SE, the crossing and every prediction.

## Files
- Script and registration: `research/checks/f8f_m604_scale_load.py`, commit `c2a8853` (md5 `0ce68724…`, equal to the host record's first block). One post hoc change before the main run: `943e7e8` (commit 16:30:07 UTC 2026-12-11), Arm S wall cap 5.0 -> 15.5 h, nothing else (checked with `git diff c2a8853 943e7e8`: one constant dict and one comparison in `gate()`). The relaunch block of `raw/f8f_S_chain.host` (16:30:17 UTC) records the script md5 `b6b6c8fb…`, which equals `git show 943e7e8:…` exactly. The main run therefore ran the 943e7e8 file; its engines, bands, predictions and `score()` are byte-identical to c2a8853's. (`3e0079b`, the later Arm L cap lift, does not touch Arm S.)
- Raw (`research/checks/results/raw/`, collected in `091cfb2`): `f8f_S_main.jsonl` (header + 65 task lines, `aa266327…`), `f8f_S_analysis.json` (`f0a6f976…`), `f8f_S_chain.out` (`b9bae8b6…`), `f8f_S_gate.json` (`2750f272…`), `f8f_S_hostsmoke.jsonl` (`dda7136e…`), `f8f_S_analysis_hostsmoke.json` (`1e18d0f0…`). All six md5s recomputed here equal the collection block of `f8f_S_chain.host`. **Files of record: these six as committed in 091cfb2.**
- Quotes: as registered in s1 (F2#q1 = Q25, Q26, F2#q2, AR-17b727, F2 claim l.32). Not re-grepped here; no number in a score comes from them except the 230 and its fixed 3x window [230, 690].

## Run disclosures
- Host na-workhorse; load 0.24 at the smoke launch, 0.36 at the relaunch (host record). Validations VS1 (bit-identical to `wf_f2.sim` on line36.8 and the DFE), VS2 (max diff 2.2e-15) and VL0 all `true` in the hostsmoke and the main header.
- Hostsmoke (l.1-43): 19 tasks, 4347 s; burn 1200 + T 200 per cell, for cost only. **Its band line (l.23) and `PREDICTIONS` line (l.43) are the smoke's and are not scored** (see "Both / the audit's own errors" for the flip).
- Gate, first pass (l.44-47, 5.0 h cap): drop levels 0-3 project 14.85 / 11.60 / 11.11 / 10.89 h wall, `fits False` at all four; exit 3; chain stopped as registered. Post hoc 943e7e8 lifted the cap to 15.5 h; gate re-run (l.48): drop level 0, 65 tasks, 88.2 CPU-h, 14.85 h on 6 procs, max RSS 658 MB, `fits True`. **No registered cell was dropped.**
- Main (l.50-116): 65/65 tasks, one host, stage `main`, each (label, rep) once; 55730 s wall (15.48 h, +4% on the projection), finished 2026-12-12 00:59 UTC; 89.9 CPU-h (gate projection 88.2; the docstring s7 guess was ~38 CPU-h, 2.4x low); peak RSS 679 MB (SN).

## Results (REGISTERED analysis, as printed, l.117-136)
R_int = observed fixation rate / k0, k0 = independent-sites rate MU x E[u(s)] (Kimura u at N = M/2 = 1e4). Values above 1 are replicate noise.

| family, MU | reps | R_int +- SE | R - 2 SE | R + 2 SE | n_mid | n_seg | (a) window | (b) window |
|---|---|---|---|---|---|---|---|---|
| S10 8 | 4 | 0.983 +- 0.006 | 0.972 | 0.994 | 69 | 270 | | yes |
| S10 16 | 4 | 0.926 +- 0.010 | 0.907 | 0.946 | 129 | 518 | | yes |
| S10 32 | 4 | 0.937 +- 0.010 | 0.917 | 0.957 | 267 | 1043 | yes | |
| S10 64 | 4 | 0.892 +- 0.007 | 0.878 | 0.906 | 508 | 2005 | yes | |
| S10 128 | 4 | 0.812 +- 0.003 | 0.806 | 0.817 | 961 | 3808 | | |
| S10 256 | 4 | 0.695 +- 0.002 | 0.691 | 0.700 | 1727 | 6947 | | |
| S10 512 | 4 | 0.556 +- 0.002 | 0.553 | 0.559 | 2939 | 12128 | | |
| S10 1024 | 4 | 0.412 +- 0.002 | 0.409 | 0.416 | 4692 | 20297 | | |
| S03 16 | 3 | 0.973 +- 0.017 | 0.939 | 1.008 | 141 | 509 | | yes |
| S03 32 | 3 | 0.986 +- 0.035 | 0.917 | 1.055 | 282 | 1015 | yes | |
| S03 64 | 3 | 0.966 +- 0.005 | 0.957 | 0.975 | 571 | 2042 | yes | |
| S30 16 | 3 | 0.876 +- 0.008 | 0.860 | 0.892 | 122 | 508 | | yes |
| S30 32 | 3 | 0.780 +- 0.007 | 0.767 | 0.794 | 221 | 930 | | |
| S30 64 | 3 | 0.653 +- 0.004 | 0.645 | 0.661 | 383 | 1634 | yes | |
| SD 16 | 3 | 0.958 +- 0.022 | 0.914 | 1.001 | 120 | 485 | | yes |
| SD 32 | 3 | 0.871 +- 0.017 | 0.838 | 0.905 | 221 | 909 | | |
| SD 64 | 3 | 0.823 +- 0.003 | 0.817 | 0.829 | 399 | 1685 | yes | |
| SP (line1.5) 64 | 3 | 0.419 +- 0.002 | 0.415 | **0.423** | 323 | 1472 | (control) | |
| SN (free) 64 | 3 | 0.948 +- 0.023 | **0.902** | 0.994 | 534 | 2075 | (control) | |

**Bands (s5), as printed:**
- Families, (a) / (b): S10 S-C / S-C; S03 S-C / S-C; S30 S-C / S-C; SD S-C / S-C. Lowest R - 2 SE in any window: (a) 0.645 (S30 MU64); (b) 0.860 (S30 MU16). No window cell is near 0.5.
- **SUM (a) SUM-C; SUM (b) SUM-C** (S10 resolved, every resolved family S-C).
- **CC-C** (reading d): the largest S10 n_mid is 4692 > 690; n_mid rises with supply without saturating (69 -> 4692; n_seg 270 -> 20297).
- **Crossing X-same:** first S10 cell with R_int < 0.5 is MU1024 (hi n_mid 4692); the cell before it MU512 (lo 2939). hi < 3006 is false and lo > 4791 is false, so X-same. Interpolated n_mid* = 3526.
- **SP day-band True** (0.419 + 2 x 0.002 = 0.423 < 0.5, n_mid 323 in [230, 690]); **SN crit-band True** (0.948 - 2 x 0.023 = 0.902 >= 0.5).

**Independent recompute (post hoc, descriptive).** A stdlib-only script outside the repo (scratchpad, one process, 14 MB, 0.2 s) read `f8f_S_main.jsonl`, recomputed each replicate's rate as n_fix / T_obs (equal to the stored `rate` in all 65 lines), k0 from its own Kimura u (and its own trapezoid E[u] for the DFE, same grid as `f8a.mean_u_dfe`), mean, SE (ddof 1), both windows, every family band, SUM, CC and the crossing. Every number in the table above matches the printed line to the printed precision (e.g. S10 MU64: rates/k0 per rep 0.910, 0.887, 0.896, 0.876, mean 0.8923, SE 0.0070, k0 1.2673). Window membership: (a) S10 {32, 64}, S03 {32, 64}, S30 {64}, SD {64}; (b) S10 {8, 16}, S03 {16}, S30 {16}, SD {16}. My scoring agrees with `score()` on all twelve predictions.

## What N = 1e4 does to M-604 against the N = 1000 results it scales (R4-F8a S1)
Same map (one 36.8 M line), same s = 0.01, same supply axis MU = 2N U_b; N 10x larger, so U_b per copy is 10x smaller and Ms 10x larger (200 vs 20). Scale it compares: S10 here against F8a's S1 (reading (a) and the crossing); SP against F8a's S2.

| MU | F8a N 1000: R_int (n_mid) | F8f N 1e4: R_int (n_mid) | change in R_int (combined SE units) |
|---|---|---|---|
| 32 | 0.943 (267) | 0.937 (267) | -0.006 (-0.4) |
| 64 | 0.900 (526) | 0.892 (508) | -0.008 (-0.6) |
| 128 | 0.821 (993) | 0.812 (961) | -0.010 (-1.1) |
| 512 | 0.566 (3006) | 0.556 (2939) | -0.010 (-5.7) |
| 1024 | 0.426 (4791) | 0.412 (4692) | -0.014 (-5.4) |
| SP / S2 line1.5, 64 | 0.443 (338) | 0.419 (323) | -0.024 |

(Post hoc, descriptive; F8a values as printed in R4-F8a, rounded.)
- **Reading (a), n_mid (and (c) with (a) as the count axis):** unchanged in band: S-C at both N, the same two window cells (MU 32 and 64, n_mid 267 and 508), R_int within 0.01 of N 1000. The 10x step in N lowers R_int in all five S10 cells, by 0.6-3.2%; the drop is inside noise at MU 32-128 and about 5.5 combined SE at MU 512-1024. Direction: slightly more interference at larger N at fixed MU. Size: not material under R1 (< 4%).
- **Reading (b), n_seg (and (c) with (b) as the axis):** **newly resolved.** F8a at N 1000 had no S1 cell in [230, 690] (n_seg 761 at MU 32; S-U, leaning critic). At N 1e4 the grid reaches down to MU 8 and 16 (n_seg 270, 518), and every family's (b) window gives S-C. The n_seg / n_mid ratio is higher at N 1e4 (3.9-4.3 against 2.85-3.26 at N 1000), as expected from longer sojourns at larger Ms.
- **Crossing:** the bracket moves from [3006, 4791] to [2939, 4692]; interpolated n_mid* 3526 against about 3745 for F8a (post hoc, from F8a's rounded values): about 6% lower, still 15x Day's 230 (bracket 12.8-20.4x). X-same, as PS3 predicted.
- **Reading (d), count cap:** no saturation at either N (n_mid 4791 at N 1000, 4692 at N 1e4).
- **New at N 1e4 (no N 1000 counterpart in F8a's soft arm):** s brackets S03 and S30 and the DFE on the same N, all S-C under both readings.

## Predictions versus results (every registered prediction; scored by `score()`, l.137)
B66 gloss: the side predictions are the audit's construction from each side's position. DAY-S reads F2#q1 / Q26 "generally" as a throughput collapse (R_int < 0.5) inside the audit's [230, 690] window; neither the R_int metric nor the window is Day's. CRIT-S is built from a primary source's general statement (F2#q2, Good et al. 2017), a relay (AR-17b727, rule U) and the audit's own falsifier (F2 l.32); no critic stated R_int >= 0.5 at N = 1e4. A tally does not count checks where a side made no such prediction.

| id | side, source | registered | result | score |
|---|---|---|---|---|
| DAY-S(a) | Day (audit's construction from F2#q1, Q26) | SUM-D under (a) | SUM-C | **miss** |
| DAY-S(b) | Day (same) | SUM-D under (b) | SUM-C | **miss** (reachability caveat under (b), see MA-32 below) |
| CRIT-S(a) | critics (audit's construction from F2#q2, AR-17b727, F2 l.32) | SUM-C under (a) | SUM-C | **hit** |
| CRIT-S(b) | critics (same) | SUM-C under (b) | SUM-C | **hit** (same caveat, symmetrically) |
| PS1 | audit | S10 R_int >= 0.80 at MU 32 and 64 | 0.937, 0.892 | **hit** |
| PS2 | audit | S10 n_mid / MU in [4, 10] at MU 16, 32, 64 | 8.09, 8.35, 7.93 | **hit** |
| PS3 | audit | S10 R_int(512) in [0.35, 0.62]; crossing X-same or X-down | 0.556; X-same | **hit** |
| PS4 | audit | R_int(S30, 64) < R_int(S10, 64) < R_int(S03, 64) | 0.653 < 0.892 < 0.966 | **hit** |
| PS5 | audit | SD band S-C under (a) and R_int(SD, 64) in [0.55, 0.95] | S-C; 0.823 | **hit** |
| PS6 | audit | SP: R_int + 2 SE < 0.5 with n_mid in [230, 690] | 0.423; n_mid 323 | **hit** |
| PS7 | audit | SN: R_int - 2 SE >= 0.9 | 0.9018 | **hit** (margin 0.002; three replicates 0.925, 0.994, 0.925) |
| PS8 | audit | n_seg / n_mid in [2.5, 6] at S10 MU 32 | 3.90 | **hit** |

Tally, each with its label: Day 0 of 2 (both the audit's construction; (b) with the reachability caveat); critics 2 of 2 (both the audit's construction; (b) with the same caveat); audit 8 of 8 (PS7 narrowly). No miss to explain away; the audit's own registered forecasts all held, which means the soft-arm outcome was well anticipated from F8a (see severity under "Both").

## Reachability as observed (MA-32) and mirror moves (MA-31)
- **Reading (a): both bands reachable, observed in-run.** SP (line1.5, MU 64) lands in the Day band inside the (a) window (R + 2 SE 0.423, n_mid 323); SN (free) lands in the critic band (R - 2 SE 0.902). The same engine, the same N and the same supply can give either band; the map decides. DAY-S(a)'s miss is tallied.
- **Reading (b): reachability not demonstrated in the (b) window, for either side.** Both controls sit outside [230, 690] in n_seg (SP 1472, SN 2075); the registration's controls and its SUM provisos (PS6, SN crit-band) are defined on n_mid only. So the run shows the Day band is reachable in the R_int metric on this engine, but not in a cell whose n_seg is in the (b) window. I score DAY-S(b) and CRIT-S(b) as registered and do not call the Day band unreachable (nothing shows that); I flag it for the review (Looked wrong 2). The smoke's S-D under (b) is not evidence of reachability: it is the short-run artefact described below.
- **Mirror moves (MA-31, s6):** SUM-D -> toward `supported` (proviso SN critic band); SUM-C -> toward `contradicted` (proviso SP Day band); CC-D / CC-C mirror; X-* no move. Outcome: SUM-C (a) and (b), proviso met as worded; CC-C; X-same, credited to neither side.

## Proposed (only what s6 licenses; not ruled; the lead and the review rule)
Current field (F2 and Gc external): `contested`, reading-dependent, scope "R4 F8a soft arm only, N = 1000 … N = 1e4, other DFEs and epistasis untested".
1. **SUM-C under (a) -> toward `contradicted` for the 230-cap leg, at scope**: soft selection, haploid genic, N = 1e4 (M = 20000), s in {0.003, 0.01, 0.03} and the exponential DFE (mean 0.01, truncated at 0.1; an unsourced audit assumption), one 36.8 M line (22 junctions of added linkage, Day-favourable), burn 2000-6000 + T 1500-4179 generations, 3-4 reps. Proviso (SP in the Day band) met.
   - **R1:** the model's throughput crossing sits at n_mid 2939-4692 (interpolated 3526), 12.8-20.4x Day's 230; in the window R_int is 0.65-0.99, nowhere near 0.5. Correcting 230 to the model's value changes it by >1000%, far above 25%. At scope only: this is a statement about this model, not about human populations.
2. **SUM-C under (b) -> toward `contradicted` for the same leg under reading (b), same scope.** Proviso met as worded; the (b) reachability caveat (above) is recorded beside it. R1 as in 1: the crossing on the n_seg axis lies between 12128 and 20297.
3. **CC-C (reading d) -> toward `contradicted` for the count-cap reading, same scope, low severity** (predicted in s5; n_mid ~ linear in MU by construction of the supply axis). R1: no saturation up to n_mid 4692 (20x 230).
4. **X-same:** no move; credited to neither side.
5. **Which reading enters the field** stays the open owner question (MA-33); F8a's lead ruling put (a) in the field for F8a only. Both (a) and (b) give the same band here, so for Arm S the RD readings table would carry identical rows under (a) and (b) (and (c) on either axis); only (d) differs in kind (CC-C, low severity).
6. **Combination with Arm L (cross-reference only, not re-scored):** R4-F8f-L proposes MAP L-N -> toward `contradicted` for the hard-selection linkage reading of the mechanism, low severity, **held** until this write-up, with LOC and S61 comment-only. Its post hoc, unscored N 1e4 addendum found d = +1 in the one N 1e4 pair (the only pair of seven in Day's direction, below the L-I bar), the human map's demand capacity falling 36% from N 1000 to N 1e4, and n_seg* 296-302 at R = e^2 under (b). The lead decides F2 / Gc once from both arms. For that decision, note: Arm S tests the active-zone throughput mechanism itself (soft selection, the F2 l.32 falsifier); Arm L tests linkage under hard selection, where the count is set by the cost of selection (branch H).

**Draft comment text (for the lead; not applied):**
> R4 F8f Arm S (soft selection, N = 1e4; files of record 091cfb2; registered c2a8853, post hoc wall cap 943e7e8, no cell dropped): on one 36.8 M line, every family (s = 0.003, 0.01, 0.03 and the exponential DFE) gives S-C under reading (a) n_mid and under (b) n_seg; lowest R_int - 2 SE in any window 0.645. The Day band was reached in-run on the 1.5 M control (R_int 0.419 at n_mid 323), so the test could fail under (a); under (b) neither control lies in the n_seg window. Interference is real and grows with load and s; R_int falls below 0.5 only between n_mid 2939 and 4692 (12.8-20.4x 230). Going from N 1000 to N 1e4 lowers R_int by 0.6-3.2% at fixed 2N U_b.

## What this does and does not settle
- Settles, inside the model: at N = 1e4 per-locus throughput on a human-length map does not collapse near 230 intermediate-frequency loci, or near 230 segregating sweeping loci, at s from 0.003 to 0.03 or under the exponential DFE. The N 1000 result of F8a carries over to N 1e4 with R_int lower by at most 3%.
- Does not settle: N beyond 1e4 (the trend with N is small and Day-ward, see below); s > 0.03 or other DFEs; diploidy and dominance; epistasis; background selection or linked deleterious load (which lower local N_e and would raise interference, toward Day); hard selection (Arm L); a real genome with 23 chromosomes and recombination hotspots; the human (N s, N r, N U) triple in full.

## Who this helps
**Day side**
- Interference is real on the human-length map and grows with load: R_int 0.983 -> 0.412 as n_mid goes 69 -> 4692 (S10). A throughput cap of Day's kind exists in this model; it binds at about 15x his number.
- It grows with s (PS4: 0.966 at s 0.003, 0.892 at 0.01, 0.653 at 0.03, all at MU 64): the s = 0.03 cell in the (a) window is the lowest R_int in any window. A larger s per sweep would bring the crossing down; the grid stops at 0.03.
- It grows, slightly, with N at fixed 2N U_b: all five S10 cells are lower at N 1e4 than at N 1000, about 5.5 combined SE at MU 512-1024 (post hoc). The crossing moved about 6% toward 230 (interpolated, post hoc). Small, not material under R1, but the sign is Day's, and it agrees in sign with Arm L's N 1e4 addendum (capacity on the human map fell with N).
- The Day band is real on a short map: line1.5 gives R_int 0.419 at n_mid 323, inside the window, lower than at N 1000 (0.443). If sweeps are confined to short effective maps (regions of low recombination), the mechanism Day names operates.

**Critic side**
- SUM-C under both count readings, in all four families, with margin: lowest R_int - 2 SE in any window 0.645 (a), 0.860 (b). The audit's own falsifier (F2 l.32: "R >= 0.5 at human-like parameters falsifies a binding cap of order 230") is met at N = 1e4, the N closest to human N_e on this grid, on a map that adds linkage (Day-favourable).
- Reading (b), "simultaneous sweeps" as segregating sweeping loci, is now tested and S-C; at N 1000 it was S-U.
- N 10x changes R_int by at most 3%: the N 1000 result was not an artefact of small N.
- No count cap (CC-C): the model carries 4692 intermediate-frequency loci and 20297 segregating sweeping loci at once, still fixing at 41% of the independent-sites rate.
- The test could have failed under (a): the Day band was reached in-run on the 1.5 M control; free recombination gave 0.948, near independence.

**Both / the audit's own errors**
- **Hostsmoke-vs-main flip.** The smoke (burn 1200 + T 200, one rep) printed SUM-0 (a), **SUM-D (b)**, crossing X-down, SP and SN not in band (one rep each, so SE undefined; SN 0.462 would fail anyway), and `DAY-S(b)=hit`, PS1/4/5/6/7 miss (l.23, l.43). The main run reversed all of these. Cause: the smoke is not at steady state and its T is too short. At s = 0.003 the sojourn is ~2.7e3 generations, longer than the whole smoke run, so S03 shows zero fixations (R 0.000 at all three MU); at s = 0.01 the fixation time (~2 ln(Ms)/s ~ 1060 generations) is close to the 1200 burn, so the rate over 200 generations is low and noisy (SN free 0.462 in the smoke, 0.948 in main). The registration uses the smoke for cost only and does not score it, but the script prints bands and a `PREDICTIONS` line for it with no "not scored" label (as in Arm L l.65 and F8a). A reader of l.43 would see a Day hit that does not exist. Audit's own presentation error; it moves nothing.
- **Post hoc wall cap (943e7e8).** The registered rule after exit 3 was "the lead shrinks the grid in a separate post hoc commit"; the lead lifted the cap instead, so every registered cell ran. The commit says "no result value seen, only the gate's cost projection", but the smoke's band and prediction lines (l.23, l.43) were printed in the same log above the gate lines; I cannot verify what was read. Counterfactual (post hoc, from the main data): had the registered drop order been applied in full (drop S10 MU1024, S03 MU16, S10 MU8), every family band and both SUMs would be unchanged (S03 (b) would become S-U, S10 (b) would rest on MU16 alone); CC stays CC-C (MU512 n_mid 2939 > 690); only the crossing would become X-U (no S10 cell < 0.5), and PS3 would then miss. The lift therefore favoured neither side's band; it kept the audit's own PS3 and the crossing measurement. The comment's time (16:35 UTC) is later than the commit (16:30:07) and the main start (16:30:44 UTC); already noted for Arm L (review K8).
- **Uneven gate treatment between arms** (raised in R4-F8f-L, Looked wrong 2): Arm S's cap was lifted before its main ran (blind to main results); Arm L's only after its N 1000 results were seen, so its N 1e4 pair is unscored. Arm S's N 1e4 results are scored; Arm L's are not.
- **Low severity of the soft outcome.** All eight audit predictions hit, and the local reach run S_crit (M 1000, N 500; s4b) previewed the critic band on line36.8 before registration. The S-C bands were expected from F8a; the run's new information is N 1e4, the s brackets and reading (b). The Day band remained reachable under (a), so severity is low, not nil.
- **(b) reachability gap** (above): both controls were placed on the (a) window only.
- **Thin (a) windows for S30 and SD:** one window cell each (MU 64); MU 32 sits at n_mid 220.8 in both, just below 230. Both S-C with margin, but resting on a single cell of 3 reps.
- **PS7 hit by 0.002** (R - 2 SE 0.9018 vs 0.9), on three replicates (0.925, 0.994, 0.925). PS7's threshold is the audit's; the move proviso uses only the >= 0.5 part, met by far.
- **Cost estimate:** the docstring's ~38 CPU-h guess was 2.4x low (89.9 CPU-h); the gate's measured projection (88.2) was within 2%.

## Post hoc, descriptive only (no band or verdict depends on these)
- n_mid / MU falls with load and with s: S10 8.7 (MU 8) -> 4.6 (MU 1024); S30 7.6 -> 6.0; SD 7.5 -> 6.2; the s3 expectation 8.8 holds only at low load.
- R_int on the n_seg axis crosses 0.5 between n_seg 12128 and 20297 (S10).
- Per-replicate spread is small at high MU (S10 MU1024: 0.408-0.415), larger at low MU and in 3-rep families (S03 MU32: 0.951-1.055).

## Open
1. Which reading of F2#q1 enters the verdict field (MA-33, owner). For Arm S, (a) and (b) agree.
2. The one-time F2 / Gc decision from both arms (lead, after review of this file).
3. Whether the small Day-ward N trend (R_int -0.6% to -3.2% for 10x N; Arm L capacity falling with N) continues at larger N. Idea only: a third N would need its own registration.

## Looked wrong (for the review to rule on)
1. **Smoke prediction line unlabelled** (l.43): `DAY-S(b)=hit` and SUM-D (b) are printed for a cost-only smoke with no "not scored" marker. Same pattern as Arm L l.65. Presentation only.
2. **(b) reachability:** the registration's Day-band control (SP) and its proviso for SUM-C are on n_mid only; SP's n_seg is 1472, outside the (b) window. Should DAY-S(b)'s miss be tallied at full weight, or listed with CRIT-S(b)'s hit as "reachability not shown in the (b) metric" for both? I scored both as registered and flagged both.
3. **943e7e8 "no result value seen"** is not verifiable from the record, since the smoke's band line precedes the gate lines in the same log. The counterfactual above shows the lift could not have changed a family band or SUM; it did preserve PS3's hit.
4. **The F8a comparison is not a clean N-scaling at fixed U_b**: it holds MU = 2N U_b fixed, so U_b per copy and Ms change together with N (as R4-F8a noted for its S3 cell). The table above compares at matched population-scaled supply, which is the axis the window is defined on.
5. **Comment timestamp** in 943e7e8 (16:35 UTC) post-dates the commit (16:30:07) and the main start (16:30:44); the host record shows the relaunch at 16:30:17. Order is still correct (commit before relaunch). Already in Arm L's review (K8).
