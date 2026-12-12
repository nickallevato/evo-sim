# R4 L5-C1a / M-301: does the ascertained 1240k panel raise (Day, C1a) or lower (critics, C1) the expected count of detectable recent fixations against a matched random-SNP panel?

Reading (iv) of the lead's ruling L-R8. Object M-301; claims C1a (Day) and C1 (audit-raised, side `literature`). Statement under test, tagged **dialectic** (as in R4-L5's C1a Readings table): "The 1240k panel was designed to capture polymorphisms informative for ancient DNA studies. This could bias toward alleles that are polymorphic in modern Europeans--but such bias would favor detecting recent fixations, not obscure them. The absence of recent fixations despite this bias strengthens our conclusion." (Z18525185, 2026-02-08, s9.4 "Ascertainment bias in the SNP panel", para 261 of the odt text extraction; quoted from the registration docstring.)

## Result in brief

1. **Registered band: CRITIC, reported SENSITIVE; it moves no verdict.** On the governing comparison (D2, the panel's actual design, against R, a random SNP panel of the same size; statistic S\* = B10 blog in every informative cell; 25-y cells), all six informative (s, mode) points are DOWN. The ratio rho = E(panel) / E(random SNP panel) is 0.21 to 0.72 at s >= 0.03, with every 95% upper limit below 1. Hard s = 0.03 is near 0. Three of the five registered sensitivities give MIXED: (a) D3, (d) the SFS-tail bracket and (e) the two-point bracket. Under the registered rule the band is SENSITIVE.
2. **Validation V-iw FAILED.** The comparator's importance-weighted D2 missed L5's own D2 outside [0.8, 1.25] in all four standing s = 0.05 cells (1.379, 0.787, 0.504, 1.462). Registered consequence: "comparator not validated: band reported, moves nothing". So two registered reasons stop any move. V-rep passed: 8,748 L5 numbers were reproduced with 0 mismatches.
3. **Escalation clause: does not fire** (printed: "escalation clause: does not fire") because the band is SENSITIVE (s5, LC-R4). V-iw blocks verdict moves, not escalation. The code's escalation test carries an extra `and viw` term that the registration does not have; it is an unregistered deviation with no effect on this run (fix pass, C2). The review tier stays at one combined review.
4. **Day's registered prediction missed and the critics' hit, on the primary comparison.** Neither result is licensed to move a field.
5. **The sign depends on the statistic and on the hitchhiking model (post hoc, descriptive, Day-side).**
   - On Z50, the statistic of Day's paper (Q53), the panel gives *more* events than R in hard mode at s = 0.1 under L5's formula: 1.6 to 2.1 times.
   - Under the registered two-point bracket the panel gives more on Z50 at every s >= 0.05 in both modes (1.64 to 2.60) and at hard s <= 0.003 (2.2 to 2.6).
   - Under the bracket Z50, not B10, is the largest expected count at s >= 0.05: rule C on the bracket's numbers picks v66/Z50 in all 16 cells, with rho 1.84 to 2.60 (post hoc, `raw/l5c1a_posthoc_fixpass.out`). No CI was computed on that statistic, so the cell labels are not computed (fix pass, C4).
   - Under Rd-2, the bias exactly as Day describes it ("polymorphic in modern Europeans"), the band is MIXED with **UP at s = 0.03 in both modes** (rho 1.35 to 1.54).
6. **Mechanism (decomposition, printed).** At s >= 0.05, the ascertainment at a matched start-frequency spectrum (D2 / R_sfs) is about 1 (0.65 to 1.38). The whole drop comes from the spectrum shift (R_sfs / R 0.34 to 0.72). The panel under-weights the low-frequency European sites that carry most B10 events. C1's "post-split sites dropped" mechanism (point 1) does almost nothing at s >= 0.05. It is the main factor only at hard s = 0.03.

## Files

| What | Where | Commit |
|---|---|---|
| Registration (docstring: construction, readings, predictions V-rep, V-iw, V-id, V-bnd, A1-A10, Day and critics, bands, moves, sensitivity rule, escalation) | `research/checks/l5_c1a_randsnp.py` (md5 592baec7...) | **1c6e983** (2026-10-13 23:10 UTC) |
| Lead ruling LC-R1..LC-R5 (governing comparator), committed before the run | `research/checks/briefs/L5-C1a-analyst.md` | **24b4e18** (2026-10-14 00:19 UTC) |
| Local smoke on the registered file | `raw/l5c1a_smoke_local.out` | c152ab3 |
| Builder launch record, host smoke | `raw/l5c1a_hostsmoke.out`, `raw/l5c1a.host` | a375798, 50344a4 |
| Main run outputs: 90 task JSONs, log, analysis | `raw/l5c1a/*.json`, `raw/l5c1a.out`, `raw/l5c1a_analysis.txt` (md5 40f12207...) | **db0a81a** |
| Per-sweep arrays (84 npz, 30 MB; not committed; combined md5 in `l5c1a.host`) | `raw/l5c1a/*.npz` on the workstation and builder | none |
| Fix-pass post hoc arithmetic (review K3, D2, C4, C3) | `research/checks/l5_c1a_posthoc_fixpass.py`, `raw/l5c1a_posthoc_fixpass.out` | a876c7c (script, before its run); output in the fix-pass commit |
| Aborted wrong-script run (not a result of record) | `raw/l5b.host` | 50344a4 |
| Parent check | `research/checks/results/R4-L5.md` | integrated 2026-10-13 |

**Run.** The run was on builder.allevato.io (8 vCPU, 7 GB), not na-workhorse, with 4 workers instead of 7. It started 2026-12-11 05:04:54 UTC and finished 06:14:46 UTC (wall 4,133 s). Task time was 4.57 h (L5 part 2.72 h, comparator 1.60 h), against the registered estimate of at most 12 CPU-h.

The md5s of the script, the three imported modules and the depth table in `l5c1a.host` equal the committed files (checked for this write-up). The host change is recorded in `l5c1a.host` with the start time; owner approval D-49.

**Disclosures.**
- **The l5b run.** An L5 re-run with the wrong script (`l5b`, 5 workers, started 04:54 UTC) was killed by the lead before any task result was read (`l5b.host`). Its outputs are not used here.
- **Host-smoke memory reading.** The host smoke printed "hostsmoke children peak RSS 0 MB". That is a measurement failure, not a reading (see Looked wrong). Workers were therefore sized from L5's ~1 GB per worker.

## What was registered (summary; the docstring governs)

**Panels.** Every panel has 1,143,671 sites, the same map density, coverage model, samples, demographies and sweeps. The panels differ only in which sites they include:
- **D2**, the panel's actual design (Haak 2015: a site heterozygous in one African individual); this is reading Rd-1, governing.
- **D3**, a sensitivity design.
- **R**, a random SNP panel: uniform over sites segregating in Europe at 10,500 BP, with inclusion cR. This is reading (iv) itself, and the governing comparator under LC-R1.
- **R+**, R plus post-start new-mutation focal sites (a bracket).
- **D_EU**, reading Rd-2: the bias exactly as Day words it.
- **R_sfs**, a decomposition variant.

**Statistic and ratio.**
- **Statistic.** S\* is fixed by rule C: the largest of {Z50 v62, Z50 v66, B10 blog} on D2, chosen per cell from the reproduced L5 numbers. Rows for the other statistics are reported and move nothing.
- **Ratio.** rho = E_D2_iw(S\*) / E_R(S\*), with a paired percentile bootstrap over sweeps.
- **Informative cell:** at least one expected event on either panel at Day's rate.
- **Cell labels:** UP rho >= 1.25 and CI_lo > 1; DOWN rho <= 0.8 and CI_hi < 1; FLAT when the CI lies inside [0.8, 1.25]; UNRESOLVED otherwise.
- **Bands:** DAY, CRITIC, NULL, MIXED or NO-INFO.
- **Sensitivity rule.** If the band is DAY or CRITIC and any of (a) D3, (b) the 20-y cells, (c) R+, (d) the SFS-tail bracket or (e) the two-point bracket gives a different band, the band is SENSITIVE and moves no verdict.
- **Escalation.** It fires on a DAY or CRITIC band that is not SENSITIVE (docstring s5; LC-R4).

## Validations

| Id | Registered | Printed | Call |
|---|---|---|---|
| V-rep | every recomputed L5 number equals L5's json to 1e-9 | `V-rep: PASS (8748 numbers compared, 0 mismatches; tasks 90 of 90)` | **pass** |
| V-iw | D2_iw vs L5's D2, S\* sums, s >= 0.05, 25-y: ratio in [0.8, 1.25] in each; neutral N100 v62 in [0.95, 1.05] | neutral 0.976 to 1.028 ok (6 of 6); sweep cells: 12 of 16 ok; **standing s = 0.05: const1e4 1.379, Gravel 0.787, Gazave 0.504, Nelson 1.462 FAIL**. `V-iw: FAIL (comparator not validated: band moves nothing)` | **fail** |
| V-id | the copied run_pass is identical to L5's | hostsmoke: `V-id hard s=0.05: ok`, `standing s=0.05: ok`, `hard s=0.003: ok`; `SELFCHECK OK` | **pass** |
| V-bnd | the pruning bound holds | `V-bnd violations where bound < 1e-6: 0 (20000 SNP x 9 stat-designs tested, 11985 SNPs with bound < 1e-6)` | **pass** |

**Where V-iw fails (post hoc, descriptive).** Source: the JSON keys `sums.blog.D2.B10` (L5) and `comp.D2.blog.B10` (comparator), split into hitchhiker (E_hh) and focal (E_f) parts.
- **Focal parts agree** to within 1% in all 16 cells: standing s = 0.05 gives 10.05/9.99, 11.48/11.51, 9.11/9.12 and 10.11/10.13.
- **The failure is entirely in the hitchhiker part.** Comparator / L5 E_hh at standing s = 0.05 is 1.73, 0.63, 0.24 and 1.81, scattered on both sides of 1. Elsewhere it is 0.82 to 1.20.
- **The D2_iw B10 sum at standing s = 0.05 is concentrated.** The top 5 sweeps carry 27% to 45% of it, and the over-sweeps bootstrap CV is 0.16 to 0.26. R's figures are 10% and CV 0.08.
- **Reading (corrected in the fix pass, C3).** Each npz entry is one kept sweep's sum over its own hitchhiker draws, and those draws are independent across sweeps, so resampling sweeps does resample that noise. What the data show is concentration: per-sweep contributions are heavy-tailed. The same concentration is present at hard s = 0.05, where V-iw passes (top-5 share 31% to 42%, CV 0.20 to 0.22; post hoc, `raw/l5c1a_posthoc_fixpass.out`). With a heavy tail, a percentile bootstrap under-covers when the sample happens to lack, or to hold, a rare very large sweep. That is why the intervals may be too narrow in hitchhiker-heavy cells. This is a reading, not a test.
- **The sign survives the swap.** With L5's own independently drawn D2 as the numerator against the same R, rho at standing s = 0.05 is 0.29, 0.46, 0.43 and 0.38. Across every s >= 0.05 cell it is 0.29 to 0.72. Both numerators give DOWN in every s >= 0.05 cell.
- The registered consequence stands: the band moves nothing.

## Results (REGISTERED, lines as printed; `raw/l5c1a_analysis.txt`)

Constants: `cR=0.09311 phi=0.923 c2=0.8464 sum_seg_w=0.003962 per bp; b_tail=0.7803; uniform share=0.000369`.

**The band: reading (iv), Rd-1, D2_iw vs R, S\*, 25-y.** The lines below are the informative cells. At s <= 0.02 every cell is non-informative: E_num and E_den are 0 or below 1.1e-6, and no cell is labelled. hard s = 0.03 Gravel is non-informative (v66/Z50, E_den = 0.0188).

```
  hard     s=0.03   const1e4       blog/B10  E_num=3.473e-06  E_den=9.597      rho=3.619e-07 [0, 1.222e-06] DOWN
  hard     s=0.03   Gazave         blog/B10  E_num=0          E_den=21.45      rho=0        [0, 0] DOWN
  hard     s=0.03   Nelson         blog/B10  E_num=0.4222     E_den=12.88      rho=0.03278  [0, 0.1076] DOWN
  hard     s=0.05   const1e4       blog/B10  E_num=270.7      E_den=999.5      rho=0.2708   [0.1762, 0.3808] DOWN
  hard     s=0.05   Gravel         blog/B10  E_num=412.6      E_den=995.1      rho=0.4146   [0.2622, 0.5706] DOWN
  hard     s=0.05   Gazave         blog/B10  E_num=655.9      E_den=1385       rho=0.4736   [0.3024, 0.6608] DOWN
  hard     s=0.05   Nelson         blog/B10  E_num=848.2      E_den=2095       rho=0.4048   [0.2669, 0.5498] DOWN
  hard     s=0.1    const1e4       blog/B10  E_num=3285       E_den=4566       rho=0.7195   [0.6305, 0.8201] DOWN
  hard     s=0.1    Gravel         blog/B10  E_num=3408       E_den=5263       rho=0.6476   [0.5616, 0.7361] DOWN
  hard     s=0.1    Gazave         blog/B10  E_num=4577       E_den=6503       rho=0.7038   [0.6239, 0.7936] DOWN
  hard     s=0.1    Nelson         blog/B10  E_num=4888       E_den=6762       rho=0.7229   [0.631, 0.818] DOWN
  standing s=0.03   const1e4       blog/B10  E_num=3.366      E_den=10.55      rho=0.3191   [0.131, 0.5852] DOWN
  standing s=0.03   Gravel         blog/B10  E_num=1.68       E_den=7.986      rho=0.2103   [0.08989, 0.3865] DOWN
  standing s=0.03   Gazave         blog/B10  E_num=4.407      E_den=11.49      rho=0.3837   [0.1455, 0.6515] DOWN
  standing s=0.03   Nelson         blog/B10  E_num=2.27       E_den=7.5        rho=0.3027   [0.1168, 0.5424] DOWN
  standing s=0.05   const1e4       blog/B10  E_num=230.8      E_den=579.1      rho=0.3985   [0.2707, 0.5371] DOWN
  standing s=0.05   Gravel         blog/B10  E_num=200.1      E_den=557.3      rho=0.3591   [0.2339, 0.5438] DOWN
  standing s=0.05   Gazave         blog/B10  E_num=159.8      E_den=734.8      rho=0.2175   [0.1552, 0.2935] DOWN
  standing s=0.05   Nelson         blog/B10  E_num=749.5      E_den=1360       rho=0.5511   [0.3511, 0.7847] DOWN
  standing s=0.1    const1e4       blog/B10  E_num=999.8      E_den=1887       rho=0.5297   [0.435, 0.6244] DOWN
  standing s=0.1    Gravel         blog/B10  E_num=1060       E_den=2000       rho=0.53     [0.4387, 0.6208] DOWN
  standing s=0.1    Gazave         blog/B10  E_num=1331       E_den=2345       rho=0.5676   [0.4658, 0.6847] DOWN
  standing s=0.1    Nelson         blog/B10  E_num=1809       E_den=3467       rho=0.5218   [0.4278, 0.6178] DOWN
  point hard     s=0.03   DOWN       median rho 3.619e-07 (range 0-0.03278)
  point hard     s=0.05   DOWN       median rho 0.4097 (range 0.2708-0.4736)
  point hard     s=0.1    DOWN       median rho 0.7117 (range 0.6476-0.7229)
  point standing s=0.03   DOWN       median rho 0.3109 (range 0.2103-0.3837)
  point standing s=0.05   DOWN       median rho 0.3788 (range 0.2175-0.5511)
  point standing s=0.1    DOWN       median rho 0.5299 (range 0.5218-0.5676)
  BAND: CRITIC
```
The other eight points (s = 0.001 to 0.02, both modes) are `non-informative`.

**Sensitivities (point lines and band as printed).**

| Sensitivity | Points that are not DOWN (all other informative points DOWN) | Band |
|---|---|---|
| (a) D3_iw vs R | `point hard s=0.1 MIXED median rho 0.8316 (range 0.7964-0.8451)`: three cells UNRESOLVED (rho 0.8451, 0.8389, 0.8243; CI_hi 0.9462, 0.9415, 0.9266, all below 1) | **MIXED** |
| (b) 20-y cells (const1e4, Gravel) | none; medians 0.094 (hard 0.03) to 0.743 | **CRITIC** |
| (c) D2_iw vs R+ | none; hard medians fall to 0.3242 (s = 0.05) and 0.5925 (s = 0.1); standing unchanged | **CRITIC** |
| (d) SFS-tail rho / b, b = 0.7803 | `point hard s=0.1 MIXED median rho 0.9121` (const1e4 0.9221 [0.8081, 1.051] FLAT; Gravel 0.83 UNRESOLVED; Gazave 0.902 [0.7995, 1.017] UNRESOLVED; Nelson 0.9264 [0.8086, 1.048] FLAT); `point standing s=0.05 MIXED median rho 0.4854` (Nelson 0.7063 [0.45, 1.006] UNRESOLVED; seed-edge: under the docstring's literal seed key this cell is DOWN, review C5) | **MIXED** |
| (e) two-point bracket D2_tp vs R_tp | `point hard s=0.001 UP median rho 2.359 (range 2.293-2.393)`, `point hard s=0.003 UP median rho 2.328 (range 2.241-2.562)` (statistic v62/v66 Z50; E_num 1.428 to 55.97); every other point DOWN, including hard and standing s = 0.01 to 0.02, which become informative under the bracket | **MIXED** |
| Rd-2 D_EU vs R (reading, not a sensitivity) | `point hard s=0.03 UP median rho 1.491`; `point standing s=0.03 UP median rho 1.418`; `point hard s=0.05 FLAT median rho 1.053`; `point hard s=0.1 FLAT median rho 0.8963`; `point standing s=0.05 MIXED median rho 0.7818`; `point standing s=0.1 DOWN median rho 0.6401` | **MIXED** |

Final line as printed: `== BAND (reading iv): CRITIC -> SENSITIVE (no verdict move);  sensitivities: {'D3': 'MIXED', 'gy20': 'CRITIC', 'R+': 'CRITIC', 'SFS-tail': 'MIXED', 'two-point': 'MIXED'};  Rd-2 band: MIXED;  V-iw FAIL` then `== escalation clause: does not fire`.

**In no Rd-1 comparison (main or (a) to (d)) is any cell UP.** Under (e), the only UP cells are at hard s <= 0.003. Every cell the sensitivities move away from DOWN moves to UNRESOLVED or FLAT, not UP, and does so at hard s = 0.1 or standing s = 0.05.

**Reading (ii) cross-check (random base pairs; moves nothing).** Printed: `rho_R0 = rho x 252.4`.
- **Day's sign almost everywhere.** rho_R0 is 54.9 to 182.5 at every informative cell with s >= 0.05 (from rho 0.2175 to 0.7229), and 53.1 to 96.8 at standing s = 0.03.
- **Exception, hard s = 0.03.** rho_R0 is 9.1e-5 (const1e4), 0 (Gazave) and 8.3 (Nelson).
- These figures are post hoc arithmetic on printed numbers.

**T1, swept site on the panel per window completion (printed at every s, all 84 sweep cells; corrected in the fix pass, C1).**
- **Hard mode:** D2 0 in every cell at s >= 0.02 (24 cells, gy20 included); D2 / R 0.053 to 0.70 at s <= 0.01. R carries 0.093 at s <= 0.05 (0.0923 to 0.0926 in the two gy20 cells at s = 0.05). At s = 0.1, R falls to 0.045 to 0.092 because 17 to 922 completions start after 10,500 BP.
- **Standing:** D2 / R is 0.95 to 1.15 at s >= 0.03 and 1.12 to 2.65 at s <= 0.02.

**Neutral arm, N100 v62, D2_iw / R (printed).** 0.118 (const1e4), 0.0988 (Gravel), 0.155 (Gazave), 0.0636 (Nelson), 0.135 (const1e4_gy20) and 0.109 (Gravel_gy20).

**Decomposition, S\*, 25-y (printed), D2/R = (D2/R_sfs) x (R_sfs/R).**
- **s >= 0.05:** the first factor is 0.646 to 1.38 (median about 1.0), the second 0.337 to 0.718.
- **Hard s = 0.03:** the first factor is 1.6e-6 (const1e4), 0 (Gazave) and 0.124 (Nelson).
- **Standing s = 0.03:** the first factor is 0.60 to 1.12.

## Predictions versus results (every registered prediction)

| Id | Registered prediction | Result | Call |
|---|---|---|---|
| A1 | cR in [0.08, 0.11]; phi in [0.75, 0.95] | cR 0.09311; phi 0.923 | **hit** (not blind: selfcheck printed 0.0936 and 0.924 before registration, disclosed) |
| A2 | hard s = 0.05 and 0.1 point DOWN, every informative 25-y cell DOWN, median rho <= 0.8 | DOWN, median 0.4097; DOWN, median 0.7117; 8 of 8 cells DOWN | **hit**. The stated basis was half right: the 1/p spectrum is confirmed (R_sfs / R 0.35 to 0.72), but "post-split swept sites that D2 drops" contributes about nothing at these s (D2 / R_sfs 0.77 to 1.13) |
| A3 | standing s = 0.05 and 0.1 point DOWN | DOWN, median 0.3788; DOWN, median 0.5299 | **hit** (standing s = 0.05 is the V-iw-failed cell) |
| A4 | standing s = 0.03 point NOT DOWN; median rho in [0.6, 1.6] | DOWN, median 0.3109 (range 0.2103 to 0.3837) | **miss** (in the critics' direction) |
| A5 | band MIXED; no escalation | band CRITIC (SENSITIVE); escalation does not fire | **miss** on the band (critics' direction); the "no escalation" half holds, but through SENSITIVE (s5, LC-R4), not through MIXED |
| A6 | two-point raises rho\* at hard s = 0.1 (median rho_tp / rho >= 1.2); and raises D2's Z50 v62 sum at s >= 0.05 by >= 2x in every 25-y cell | point medians 0.7083 / 0.7117 = 0.995 (per cell 0.994, 1.036, 1.014, 0.972); Z50 v62 factors x43.1 to x6150 (every cell >= 2x) | **miss** (first half miss, second half hit; the prediction is a conjunction) |
| A7 | R+: hard s = 0.1 median rho_R+ / rho <= 0.9; standing identical (ratio exactly 1) | per cell 0.823, 0.836, 0.842, 0.826 (point medians 0.5925 / 0.7117 = 0.83); standing point estimates identical | **hit** |
| A8 | Rd-2: every informative point DOWN, median rho_EU <= 0.5 | band MIXED: UP at s = 0.03 both modes (1.491, 1.418), FLAT hard 0.05 and 0.1, MIXED standing 0.05, DOWN standing 0.1 (0.6401); no median <= 0.5 | **miss** (in Day's direction) |
| A9 | T1 hard D2 / R <= 0.8 at every s (0 at s >= 0.02); standing D2 / R in [0.8, 3.0] at every s | hard: 0 at s >= 0.02 in all 24 cells (gy20 included), 0.053 to 0.70 at s <= 0.01; standing 0.95 to 2.65 (1.12 to 2.65 at s <= 0.02) | **hit** at every s (all 84 cells; corrected in the fix pass, C1: T1 is printed at every s) |
| A10 | neutral N100 v62 D2_iw / R <= 0.5 in every demography | 0.0636 to 0.155 | **hit** |
| **Day** (from Day's C1a statement) | every informative point UP on S\* (band DAY); partial: no point DOWN; miss: any point DOWN | 6 of 6 informative points DOWN | **miss** (neither full nor partial) |
| **Critics** (audit's construction from the claim file's "opposing" line) | no informative point UP; every one DOWN or FLAT (CRITIC, NULL, or MIXED of DOWN and FLAT); partial: no UP but some mixed or unresolved; miss: any UP | 6 of 6 DOWN, none UP; band CRITIC | **hit** (on the primary comparison; band SENSITIVE and not validated, so the hit moves nothing) |

The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32).

Audit's own numeric predictions: 6 hits (A1, A2, A3, A7, A9, A10) and 4 misses (A4, A5, A6, A8). Two misses fell in the critics' direction (A4, A5). One fell in Day's direction (A8). A6 was a bracket that changed rho by less than 4%.

## The stop: what the registration licenses

- **Not validated.** V-iw FAIL, so the band is reported and moves nothing (docstring s4).
- **SENSITIVE.** Three of five sensitivities give MIXED, so the band moves no verdict (s5).
- **Escalation.** It applies only to a DAY or CRITIC band that is not SENSITIVE (s5; LC-R4, "whether or not the field value moves"). It **does not fire** because the band is SENSITIVE, and the review tier is one combined review (brief). Disclosure (fix pass, C2): the code's escalation test (`l5_c1a_randsnp.py` line 948) adds `and viw`, which the registration does not contain. That is an unregistered deviation; it changes nothing here, because SENSITIVE alone stops escalation.
- **The sensitivity set is tilted against a CRITIC band (the audit's own design issue; fix pass, K2).** A CRITIC band had to survive two brackets the registration itself calls Day-favourable, (d) and (e). A DAY band would have faced one critic-favourable bracket, (c) R+, which changes only hard mode by construction. (a) and (b) are neutral. The rule is registered and binds this check; the asymmetry belongs on record wherever SENSITIVE is cited as a ground (methods ledger at integration).
- Either stop alone would block a move. They are independent: the sensitivities that change the band are D3, the SFS tail and the bracket, while the V-iw failure is at standing s = 0.05, which no sensitivity flips to UP.

## Post hoc, descriptive only (no band or verdict depends on these)

All post hoc figures come from the committed JSONs or the local npz arrays, computed for this write-up. Each figure below is labelled with its source.

**PH-1. Z50, the paper's statistic, by panel and hitchhiking model.** Source: sums of the npz arrays `D2|v62|Z50`, `R|v62|Z50`, `D2_tp|...` and `R_tp|...`. The ratio does not depend on F.

| s, mode | v62/Z50 D2 / R (formula) | v62/Z50 D2_tp / R_tp | v66/Z50 D2_tp / R_tp |
|---|---|---|---|
| hard 0.001 / 0.003 | no events | 2.24 to 2.62 | 2.25 to 2.56 |
| hard 0.03 | 6e-8 to 0.009 | 0.0027 to 0.28 | 0.017 to 0.61 |
| hard 0.05 | 0.021 to 0.133 | **1.64 to 1.82** | **1.84 to 1.95** |
| hard 0.1 | **1.60 to 1.81** | **2.56 to 2.57** | **2.58 to 2.59** |
| standing 0.001 / 0.003 | no events | 0.0024 to 0.143 | 0.004 to 0.141 |
| standing 0.03 | 0.017 to 1.02 | 0.0019 to 0.20 | 0.071 to 0.50 |
| standing 0.05 | 0.60 to 0.89 | **1.65 to 1.86** | **1.86 to 1.96** |
| standing 0.1 | 0.86 to 0.98 | **2.55 to 2.58** | **2.57 to 2.60** |

**Rule C under the bracket (post hoc, arithmetic on printed numbers).** The registered rule fixes S\* from L5's formula numbers, which is how (e) ran. If S\* were instead chosen from the bracket's numbers, it would switch from B10 to Z50 in all 16 of the s >= 0.05 25-y cells (each checked against the printed per-statistic lines and the (e) E_num).
- Example, hard s = 0.05 const1e4: D2 Z50 v62 is 2.27 x 6150 = about 1.4e4, and v66 is 14.3 x 1480 = about 2.1e4. B10_tp is 5,638.
- The switch would give rho 1.84 to 2.60 on v66/Z50, which rule C picks in all 16 cells (fix pass, C4: the earlier "UP (1.64 to 2.60)" quoted the v62 minimum, which rule C would not pick; post hoc, `raw/l5c1a_posthoc_fixpass.out`). No CI was computed on the switched statistic, so the labels are not computed.
- The band would still be MIXED (DOWN at s = 0.01 to 0.03), but with UP at strong s.

The bracket is Day-favourable for monomorphy statistics and is not a proven bound (s6). The truth lies between the formula and the bracket, so this shows that the sign of Z50 at s >= 0.05 is not determined by this design.

**PH-2. Two-point Z50 at weak s, on the panel itself (printed E_num, (e)).** At hard s = 0.001 the bracket gives D2 Z50 v62 expected counts of 1.428 (const1e4), 3.148 (Gravel), 1.663 (Gazave) and 24.71 (Nelson) at F_DAY. At s = 0.003 they are 3.5 to 55.97. Under L5's formula they are 0.
- **Note (R4 L5b, 2026-12-11):** stage 1 is inconclusive on PH-2. The four s = 1e-3 Z50 v62 bracket counts (1.428, 3.148, 1.663, 24.71) lie above the single-link trajectory bound by 68x to 5e45x, but that bound is not valid for counts summed over kept sweeps (conditioning on the kept focal path), so they are not excluded. PH-2 remains an open post hoc figure for independent sweeps. Post hoc mechanism evidence against the bracket: its events need population jumps of 0.85 to 0.95 between dates, against kept focal net changes of at most 0.26 (R4 L5b, stage D). Stage 2 decides.
- **Note (R4 L5c, post hoc two-date rerun, 2026-12-12):** the four s_L5 = 1e-3 (s_Day 5e-4) Z50 v62 bracket counts lie above the conditioned bound U_B by 1,865x to 5.9e47x under the model's LD law (independent sweeps); a law-free bound excludes the Gravel and Nelson figures only; the explicit count is 0 in all four cells. PH-2 read a bracket as a count (audit's own error). (Its "s = 1e-3" is s_L5; Q44's s_Day 0.001 is s_L5 2e-3.) Supersedes the L5b note above.
- **Bearing on L5.** L5's band finding was "the zero carries no information at s <= 1e-2". Under the Day-favourable bracket, at Day's own Q44 value s = 1e-3, Day's zero-reported Z50 would carry about 1.4 to 25 expected events.
- **The weak-s reversal does not depend on the statistic (fix pass, D2; post hoc, `raw/l5c1a_posthoc_fixpass.out`).** At hard s <= 0.003 under the bracket, D2_tp / R_tp is 2.24 to 2.62 on v62/Z50, 2.25 to 2.56 on v66/Z50 and 2.76 to 2.83 on B10, so the (e) UP points do not hang on Z50 or on the S\* tie rule (C6). Standing s <= 0.003 does not reverse: B10 0.73 to 0.80, Z50 0.002 to 0.14. This is a bracket, not a bound.
- **Scope.** L5's own V3 post hoc found the formula understates Z50 and Z10. This check licenses no move on C (s5), and the figure is a bracket. It is recorded for the lead and does not touch L5's verdict here.

**PH-3. V-iw split and the L5-numerator rho.** Given in the Validations section above. Source: JSON keys `sums.blog.D2.B10` and `comp.{D2,R}.blog.B10`.

## Proposed verdict moves (only what the docstring licenses; the lead and the review rule)

- **C1a external: no move proposed.** It stays `contested`. The band is SENSITIVE and not validated. Under LC-R3 even a clean CRITIC band would not have moved it.
- **C1 external: no move proposed.** It stays `supported`.
- **C and C6: no move** (s5).
- **C1a Readings table, row (iv)** (for the operator). Per the lead's ruling L1 in the fix-pass brief (which supersedes the wording of `L5-C1a-lead-ruling-iv.md`; its grounds 1 and 2 stand, ground 3 is dropped because it concerns the review tier only), row (iv) takes the value **`pending`**. The earlier proposal "not settled" is withdrawn: it is not in the verdict vocabulary (review L1). Proposed note text:
  - "Registered band CRITIC, SENSITIVE; V-iw failed; the registration licenses no move."
  - "Two readings of 'such bias' (rule RD; lead ruling D1): (a) generic ascertainment bias, Rd-1: band CRITIC, SENSITIVE, as registered; (b) Day's own wording, Rd-2, the grammatical referent ('alleles that are polymorphic in modern Europeans'): band MIXED, UP at s = 0.03 in both modes (rho 1.35 to 1.54). The value stays `pending` under either reading, because V-iw blocks any move."
  - "Registered output: rho < 1 in every formula-based Rd-1 variant at s >= 0.03 (main, (a) to (d); maximum 0.926). SENSITIVE comes through magnitude thresholds ((a), (d)) and the Day-favourable two-point bracket ((e)); comparator not validated." (K1)
  - "Post hoc: on Z50 under the two-point bracket the sign is Day's at s >= 0.05 (rho 1.84 to 2.60 on v66/Z50, labels not computed)."
  - The registered mapping would have been CRITIC -> "(iv) contradicted" and MIXED -> "(iv) contested"; neither applies, because both stops (SENSITIVE, V-iw FAIL) block any move.
- **LC-R3's second sentence** ("the 'strengthens' inference is separately recorded as unsupported under LC-R2") is written for a CRITIC band. This write-up reads it as not triggered by a SENSITIVE, unvalidated band; the lead rules.
- **Rd-2 (D_EU)** is recorded under rule RD with band MIXED (UP at s = 0.03, FLAT or DOWN above). It moves no field.
- **Reading (ii) cross-check:** Day's sign at s >= 0.05 (55 to 182 times). It moves nothing and agrees with L5's (ii) "supported".

## Readings (rule RD)

| Reading | Comparator, statistic | Result here | Status |
|---|---|---|---|
| (i) "not obscure", absolute (governing for that clause, L-R8) | not computed here (L5) | | L5: supported |
| (ii) random base pairs | rho x 252.4 | 54.9 to 182.5 at s >= 0.05 | cross-check, moves nothing |
| (iii) whole-genome data | not computed here (L5) | | L5: wrong sign |
| **(iv), Rd-1, R, S\* = B10 (governing for "favor" and "strengthens", LC-R1, LC-R2); reading (a) of "such bias", generic ascertainment bias** | D2 vs R | CRITIC, SENSITIVE, V-iw FAIL | `pending` (lead ruling L1; the registration licenses no move) |
| (iv), Rd-1, R, Z50 (post hoc PH-1) | D2 vs R, Z50 | formula: DOWN at s <= 0.05, UP hard 0.1; bracket: UP at s >= 0.05 | descriptive |
| (iv), Rd-2, D_EU; reading (b) of "such bias", Day's own wording and its grammatical referent (lead ruling D1) | D_EU vs R | MIXED: UP s = 0.03 (both modes), FLAT hard 0.05 and 0.1 (point estimates below 1 at s = 0.1, every CI_hi below 1), MIXED standing 0.05, DOWN standing 0.1 | `pending` under this reading too (registered MIXED mapping would be "contested"; V-iw blocks any move) |

## Who this helps

**Day side**
- **His sign appears on his paper's statistic.** On Z50 (Z23046531, Q53), the ascertained panel yields more events than a random SNP panel in hard mode at s = 0.1 under the formula (1.60 to 1.81). Under the registered Day-favourable bracket it yields more at every s >= 0.05 in both modes (1.64 to 2.60) (PH-1). The "favor detecting" mechanism he names, enrichment at intermediate frequency, appears on Z50 at hard s = 0.1 under the formula, and at every s >= 0.05 under the Day-favourable bracket; the sign of Z50 is not determined by this design (fix pass, K4: under the formula Z50 D2 / R is below 1 in 12 of 16 s >= 0.05 cells).
- **His own wording gives his sign at the edge.** Taken exactly as written ("polymorphic in modern Europeans", Rd-2), the bias gives Day's sign at s = 0.03 in both modes (rho 1.35 to 1.54, CIs above 1). That s is the edge where L5 found the zero starts to bite. Above it, the result is FLAT in hard mode, with point estimates below 1 at s = 0.1 (0.889 to 0.916, every CI_hi below 1; fix pass, K5). The audit predicted DOWN with median <= 0.5 (A8) and was wrong in his direction. Rd-2 is the grammatical referent of "such bias", and under rule RD it is recorded beside Rd-1 (lead ruling D1); it moves no field.
- **Reading (ii)** (random base pairs, the claim file's own wording "random site sample") gives his sign by 55 to 182 times at s >= 0.05, as in L5.
- **The critics' primary result is not established here.** The CRITIC band is SENSITIVE to three registered brackets and the comparator failed its validation. Nothing in this check licenses `contradicted` for C1a.
- **PH-2 bears on L5:** under the bracket, Day's Z50 zero carries about 1.4 to 25 expected events at his own s = 1e-3. This is outside this check's licence.
- **Note (R4 L5b, 2026-12-11):** stage 1 is inconclusive on PH-2. The four s = 1e-3 Z50 v62 bracket counts (1.428, 3.148, 1.663, 24.71) lie above the single-link trajectory bound by 68x to 5e45x, but that bound is not valid for counts summed over kept sweeps (conditioning on the kept focal path), so they are not excluded. PH-2 remains an open post hoc figure for independent sweeps. Post hoc mechanism evidence against the bracket: its events need population jumps of 0.85 to 0.95 between dates, against kept focal net changes of at most 0.26 (R4 L5b, stage D). Stage 2 decides.
- **Note (R4 L5c, post hoc two-date rerun, 2026-12-12):** the four s_L5 = 1e-3 (s_Day 5e-4) Z50 v62 bracket counts lie above the conditioned bound U_B by 1,865x to 5.9e47x under the model's LD law (independent sweeps); a law-free bound excludes the Gravel and Nelson figures only; the explicit count is 0 in all four cells. PH-2 read a bracket as a count (audit's own error). (Its "s = 1e-3" is s_L5; Q44's s_Day 0.001 is s_L5 2e-3.) Supersedes the L5b note above.
- **The weak-s reversal under the bracket is not a Z50 artefact (post hoc, fix pass, D2).** At hard s <= 0.003, including his Q44 value s = 1e-3, the panel gives 2.2 to 2.8 times R's count on all three candidate statistics, B10 included (2.76 to 2.83). This is the regime where L5's band says the zero carries no information, and it is a bracket, not a bound. Standing s <= 0.003 does not reverse (B10 0.73 to 0.80).
- **The swept site itself, standing mode (registered A9 rows, printed; fix pass, D4).** For standing-variant sweeps the swept site is on the panel 1.12 to 2.65 times as often as on R at s <= 0.02, and 0.95 to 1.15 times above that. On a reading where "favor detecting recent fixations" means the fixing site is on the panel, standing sweeps take Day's sign at weak s. The cost is stated in the critic list: for new-mutation sweeps the swept site is never on the panel at s >= 0.02.
- **LC-R2 survived its attack (review D5).** The reviewer attacked LC-R2 as LC-R5 asks and found it stands: s9.5 ("The clock predicts ~630 fixations per 350 generations. We observe 21.") shows the "absence" is an observed shortfall, and "despite this bias strengthens our conclusion" is an a fortiori inference that needs the comparative reading. This confirms that (iv) tests the inference Day actually draws.
- **C1 point 1 contributes little.** The critics' "post-split sites dropped" mechanism contributes almost nothing at s >= 0.05 (D2 / R_sfs about 1).

**Critic side**
- **The primary result goes their way.** On the governing comparison (LC-R1: random SNP panel; rule C statistic B10, the blog statistic beside Day's inference from zero, Q55), the ascertained panel gives *fewer* events in every one of 23 informative 25-y cells. rho is 0.21 to 0.72 at s >= 0.03, with all upper limits below 1 (comparator not validated; V-iw FAIL, and the intervals may be too narrow, C3; fix pass, D3).
- **The direction holds widely.** It holds across all four demographies, both sweep modes, the 20-y cells, R+ (stronger in hard mode: 0.23 to 0.60), and L5's own independently drawn D2 numerator (0.29 to 0.72 at s >= 0.05; magnitudes differ from the unvalidated D2_iw numerator's 0.22 to 0.72, D3). The registered critic prediction hit, and Day's missed both its full and partial forms.
- **No cell crosses 1 in (a) to (d) (registered output; fix pass, K1).** Every informative cell in the main band and in (a) to (d) has rho < 1 (maximum 0.926, SFS-tail hard 0.1 Nelson). The D3 cells that leave DOWN keep CI_hi < 1 (0.927 to 0.946); the SFS-tail cells reach CI_hi above 1 (1.006 to 1.051, three cells) only after dividing by b = 0.78. The band is SENSITIVE through magnitude thresholds ((a), (d)) and the Day-favourable two-point bracket ((e)), not through a reversal on L5's formula.
- **No Rd-1 cell is UP at s >= 0.01** under any sensitivity, including the D3 design and the SFS-tail bracket that were built to favour Day. Those sensitivities move cells to UNRESOLVED or FLAT, never UP.
- **Day's own mechanism lowers the count on B10.** The spectrum shift toward intermediate frequencies is what lowers the expected B10 count (R_sfs / R 0.34 to 0.72). It drops the low-frequency European sites whose sweeps reach above 90%.
- **The swept site is never on the panel for new-mutation sweeps** (T1: D2 0 against R 0.045 to 0.093 per completion).
- **Neutral arm.** Day's paper-type "fixation events" (N100, Q107) are 6 to 16 times rarer on the ascertained panel than on a random SNP panel.
- **On the paper's own "fixation event" statistic the panel registers about 33 to 42 times fewer events in sweep cells (registered descriptive row, moves nothing; fix pass, K3).** The per-statistic table (`l5c1a_analysis.txt` lines 519-551) gives v62/N100 D2_iw / R = 0.0239 to 0.0305 in every 25-y cell at s >= 0.03, both modes (24 cells; exact range from the JSONs, `raw/l5c1a_posthoc_fixpass.out`). The registration set N100 aside because the paper's 22,428 N100-type events are not absent, but s9.5 argues from "We observe 21", its own count of Q107-type fixations. Day-side counter, recorded: the N100 sweep part includes sampling-only events of far hitchhikers (registration s2), so it is not a clean measure of recent fixations.

**Both / the audit's own errors**
- **V-iw failed** at standing s = 0.05 (1.379, 0.787, 0.504, 1.462). The comparator is not validated there. The cause appears to be heavy-tailed per-sweep hitchhiker contributions (top-5 sweeps 27% to 45% of the D2_iw B10 sum, against about 10% for R), under which a percentile bootstrap over sweeps under-covers. So the printed intervals may understate uncertainty in hitchhiker-heavy cells. (Corrected in the fix pass, C3: the write-up first said the bootstrap omits within-sweep draw noise; it does not, because each sweep's entry already carries its own draws.)
- **Four of ten audit predictions missed.**
  - A4: standing s = 0.03 was predicted not DOWN and came out DOWN.
  - A5: band MIXED was predicted; the band was CRITIC.
  - A6: the bracket was predicted to raise rho at hard s = 0.1; the ratio was 0.995.
  - A8: Rd-2 was predicted DOWN at or below 0.5; it came out MIXED with UP points.
  - A2 hit, but half of its stated basis (post-split sites) was wrong.
- **The design's sign depends on the statistic and the hitchhiking model (PH-1).** S\* was fixed from the formula numbers. If chosen from the bracket's numbers, it would be Z50 and UP at strong s. The registration did not anticipate this, and statistic primacy is out of scope (brief).
- **A1 was not blind** (disclosed before the run).
- **Three code deviations from the docstring, none affecting a band (fix pass).**
  - Escalation test (line 948) adds `and viw`, unregistered (C2).
  - Bootstrap seed: the docstring gives `[.., 5, 29, cell index]`; the code uses `k*100 + cmp_id` (cmp_id 1 main, gy20 and SFS-tail; 2 D3; 3 R+; 4 two-point; 5 Rd-2). The reviewer reran with the literal key: all seven bands unchanged; two edge cells flip (D3 standing 0.03 Gazave to UNRESOLVED, making that D3 point MIXED; SFS-tail standing 0.05 Nelson to DOWN), so (d)'s standing-0.05 MIXED is seed-edge (C5).
  - S\* tie rule: in 17 tasks all three S\* candidates are exactly 0 on L5's D2, and `sstar` returns v62/Z50 by list order, an unregistered tie rule (Gazave hard 0.003 picks v66/Z50 on 5.67e-63). 7 of the 8 UP cells in (e) are tie cells, but the UP does not depend on the rule (D2 above) (C6).
- **The registered sensitivity set is tilted against a CRITIC band** (K2; see "The stop").
- **Execution slips.**
  - Host change to builder with 4 workers (disclosed, D-49).
  - Hostsmoke peak-RSS reading of 0 MB.
  - A wrong-script L5 re-run (l5b) was started and killed before any result.
  - The launch record was committed about 2 minutes after the start (the host file itself was written before launch).

## Open

- **Whether Z50 or B10 governs the sign.** Under the bracket the two statistics disagree at s >= 0.05. Which is Day's primary statistic is an outside-input question, and the brief excludes it. A design that resolves the hitchhiking distribution (explicit two-locus or forward simulation of linked sites), instead of bracketing it, would size Z50 on both panels.
- **V-iw.** Whether more hitchhiker draws per sweep (or repeated draws) would bring the standing s = 0.05 cells inside [0.8, 1.25], and whether a bootstrap that handles heavy-tailed per-sweep contributions (C3) would widen the rho intervals.
- **Why the bracket gives UP at hard s <= 0.003 but DOWN at s = 0.01 to 0.02.** Not analysed. The fix pass shows the hard s <= 0.003 UP holds on all three statistics (D2), so it is not a statistic or tie-rule artefact; its mechanism is still open.
- **Row (iv) of the C1a Readings table:** ruled by the lead (L1, D1): `pending`, with both readings of "such bias" in the note. Closed here.
- **PH-2 against L5's low-s band** (the Z50 bracket at s = 1e-3). This is for the lead; it is outside this check.
- **Untouched by this check:** sweep independence at F = 15,556 (s6), and the mainstream s mapping.

## Looked wrong (for the review to rule on)

Review rulings (fix pass): item 1, seed deviation confirmed and disclosed (C5); item 2, factor right, immaterial (C7); item 3, stands as disclosed; item 4, tolerance registered and binding, FAIL stands (C8); item 5, (e) as run is the registered bracket, tie rule disclosed, UP robust (C6, D2); item 6, resolved, T1 printed at every s and A9 a full hit (C1).

1. **Bootstrap intervals in (c) differ from the main band where R+ equals R.**
   - In standing mode R+ is identical to R and the point estimates match exactly. The intervals still differ, for example standing s = 0.03 const1e4: [0.131, 0.5852] in the main band against [0.1282, 0.5777] in (c).
   - The registered seed is per cell index, so the cell index (or the seed) apparently differs between comparison passes.
   - This is harmless to any label here, but the seed rule as implemented does not match the docstring's apparent intent.
2. **The (ii) cross-check scales R's expectation by uniform / cR.** It omits a random-base-pair panel's inclusion of post-start new-mutation focal sites, which matter in hard mode at s = 0.1 (17 to 922 completions). That makes E_R0 slightly too small and rho_R0 slightly too large. This is minor, and (ii) moves nothing.
3. **Hostsmoke "children peak RSS 0 MB".** The RSS measure did not capture the pool's children. Worker sizing fell back to L5's figure (recorded in `l5c1a.host`).
4. **V-iw tolerance against the registered CIs.** The registered V-iw band [0.8, 1.25] is narrower than the noise the design itself produces in hitchhiker-heavy standing cells (hitchhiker part 0.24 to 1.81 between two independent draws). The tolerance may have been set without a noise estimate.
5. **Informativity and fixed S\* under (e).** Under (e), cells that are non-informative under the formula become informative (hard s <= 0.003), and those are the only UP cells, while S\* stays at the formula's choice. The review should rule whether (e) as run is the bracket the registration meant.
6. **A9 scope.** A9 says "at every s", but T1 is printed only at s >= 0.03, so the s <= 0.02 part of A9 is unscored.

## Review resolution (fix pass, 2026-12-11)

Review: `REVIEW-R4-L5-C1a-combined.md` (0 BLOCKER, 0 MAJOR, 12 MINOR, 7 NOTE; accept after fix pass). Lead rulings from `briefs/L5-C1a-fix-pass.md` applied (L1, D1, C2, K1-K3, D2). Post hoc arithmetic: `research/checks/l5_c1a_posthoc_fixpass.py` (committed a876c7c before its run; workstation, one process, 0.2 s, 31 MB), output `raw/l5c1a_posthoc_fixpass.out`. It reproduces every reviewer figure used below. No registered wording, band, label or verdict value was changed; everything below is a proposal for integration.

| Id | Sev | Answer | What changed |
|---|---|---|---|
| C1 | MINOR | accepted | T1 is printed at every s (84 cells). A9 row now "hit at every s (all 84 cells)"; T1 paragraph corrected (hard: 0 at s >= 0.02, 0.053 to 0.70 below; standing 0.95 to 1.15 at s >= 0.03, 1.12 to 2.65 at s <= 0.02); Looked-wrong 6 resolved. Audit tally unchanged (A9 was already a hit). |
| C2 | MINOR | accepted (lead ruling C2) | Escalation reason is SENSITIVE alone (s5, LC-R4) in Result item 3, the A5 call and "The stop". The code's `and viw` (line 948) disclosed as an unregistered deviation with no effect, in "The stop" and in "Both / the audit's own errors". |
| C3 | MINOR | accepted | Mechanism sentence replaced in the V-iw split, "Both" and Open: the bootstrap does resample within-sweep draw noise; the defensible reason is heavy-tailed per-sweep contributions (top-5 share 27% to 45% at standing 0.05, 31% to 42% at hard 0.05 where V-iw passes; CV 0.17 to 0.25 and 0.20 to 0.22; R about 8% to 10%, CV 0.08). Conclusion kept as "may understate". |
| C4 | MINOR | accepted | PH-1 "rule C on the bracket" and Result item 5: "UP (1.64 to 2.60)" -> "rho 1.84 to 2.60 on v66/Z50, picked in all 16 cells; labels not computed". The same wording is used in the row (iv) note. |
| C5 | NOTE | accepted | Seed deviation disclosed in "Both" with the reviewer's literal-key rerun (bands unchanged; two edge cells flip); (d)'s standing-0.05 MIXED marked seed-edge in the sensitivity table. |
| C6 | NOTE | accepted | Tie rule disclosed in "Both"; the robustness (D2) recorded in PH-2 and Looked-wrong rulings. |
| C7 | NOTE | noted | Immaterial; (ii) moves nothing. Looked-wrong 2 ruled. |
| C8 | NOTE | noted | V-iw tolerance registered and binding; the FAIL stands. |
| D1 | MINOR | accepted as ruled (lead ruling D1, rule RD) | Both referents of "such bias" recorded in the Readings table and the row (iv) note: (a) generic ascertainment bias, Rd-1, CRITIC/SENSITIVE as registered; (b) Day's own wording, Rd-2, the grammatical referent, MIXED with UP at s = 0.03. The value is `pending` under either reading, because V-iw blocks any move; the reviewer's alternative (`contested` under Rd-2) is therefore not proposed. |
| D2 | MINOR | accepted (lead ruling: registered-output note; the figures are post hoc arithmetic) | Sentence added to PH-2 and to "Who this helps / Day": at hard s <= 0.003 under the bracket the panel gives 2.24 to 2.83 times R on all three statistics (B10 2.76 to 2.83); standing s <= 0.003 does not reverse (B10 0.73 to 0.80, Z50 0.002 to 0.14). Open item 3 updated. |
| D3 | MINOR | accepted | "(comparator not validated; V-iw FAIL)" added where the band's rho range is quoted as a critic result; the L5-numerator magnitudes (0.29 to 0.72) set beside the D2_iw ones (0.22 to 0.72). |
| D4 | NOTE | accepted | Day bullet added on T1 standing-mode A9 rows (1.12 to 2.65 at s <= 0.02), with the hard-mode cost stated. |
| D5 | NOTE | accepted | Day bullet added: LC-R2 survived the LC-R5 attack; LC-R1 unaffected. |
| K1 | MINOR | accepted (lead ruling: registered-output note) | Critic bullet added and the row (iv) note carries K1's wording: rho < 1 in every formula-based Rd-1 variant at s >= 0.03; SENSITIVE through magnitude thresholds and the Day-favourable bracket; comparator not validated. Placed above the post hoc Z50 note. |
| K2 | MINOR | accepted (lead ruling: limitations, the audit's own design issue) | Recorded in "The stop" and in "Both / the audit's own errors"; flagged for the methods ledger at integration. |
| K3 | MINOR | accepted (lead ruling: post hoc note) | Critic bullet added: v62/N100 D2_iw / R 0.0239 to 0.0305 in all 24 25-y cells at s >= 0.03 (33 to 42 times fewer), labelled descriptive, moves nothing, with the Day-side counter (N100 includes sampling-only far-hitchhiker events). |
| K4 | MINOR | accepted | Day bullet 1 reworded: the mechanism "appears on Z50 at hard s = 0.1 under the formula, and at every s >= 0.05 under the Day-favourable bracket; the sign of Z50 is not determined by this design". |
| K5 | NOTE | accepted | Day bullet 2 and the Rd-2 Readings row add "point estimates below 1 at s = 0.1 (0.889 to 0.916), every CI_hi below 1". |
| L1 | MINOR | accepted (lead ruling L1) | Row (iv) proposed as `pending`; "not settled" withdrawn; note "registered band CRITIC, SENSITIVE; V-iw failed; the registration licenses no move"; ground 3 of the earlier ruling dropped. LC-R3's "unsupported" sentence stays not triggered (the reviewer agrees). C1a's field stays `contested`; C1 stays `supported`. |

Unresolved conflicts between the steelman sections: none left without a ruling (D1 vs the registered Rd-1 primacy was ruled by the lead).
