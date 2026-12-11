# R4-FMnull-S4: criterion S4 of FMnull (tree-incongruent sharing above the ILS rate), run post hoc

Status: **run, scored, reviewed (correctness `c2ae429`, Day-side steelman `9cf7521`, critic-side steelman `2ff3719`),
fix pass done 2026-12-11** (brief `research/checks/briefs/FMnull-S4-fix-pass.md`, `50895ab`; "Review resolution" at
the end). Not integrated. No verdict field set here; the fix pass changes no verdict value.

**Headline.** The governing aggregate is **`S4-MARGINAL`** on F2 (also on F3 and F0). Under the registration's VERDICT
MOVES this moves **no value**, is reported for **both sides as undecided**, and licenses **no defeater** in either
direction. FM3 and FM10 are untouched: FM10 internal stays `pending` (D-09), FM10 external stays `contested`.
**The aggregate rests on exactly one scored cell:** S4-R (`phi_R`, rate at matched density) at W = 1000 kb, value
15.925 against a FULL-band upper edge of 13.770 (`MARGINAL-OUT`). Stated both ways: it lies **2.55 combined SE above the
corner that sets the edge** (3.93 on F3), and it is **0.39 of the registered DAY threshold** (3 N_hi = 41.31). S4-R is the
reading the registration's reachability and severity text assign to neither side (section 4). Every other scored F2
cell is `CRITIC`, `MARGINAL-IN` or `BELOW-NEAR`; the nearest, phi_R at 300 kb, misses `MARGINAL-OUT` by 1.0% (10.372
against 10.474). **Severity limit (ST-10), qualifying everything below:** S4 has no measured power against Q168's
one-lineage block mechanism (P4's class legs, section 4), and under the registered class rule only the half-genome
planted scenarios (T4, T5) reach `MARGINAL-OUT` or `DAY`. That is a property of the class rule, not a bound on what the
data allow (post hoc readings of both sides: section 6). None of the S4 statistics tests the mechanism Day describes,
and neither Day nor any critic on file has said anything about tree incongruence.

Binding lead ruling: `research/checks/briefs/FMnull-S4-analyst.md`, "Lead ruling before the write-up (Big Sim,
2026-10-18, S4-R1..R8)", `7670832`. This write-up follows it. I think none of S4-R1..R8 is wrong. One factual detail
in S4-R6 (P6) is incomplete and is corrected in section 3 (it changes no call); see section 9, item W1.

## Provenance

- Registration (post hoc relative to FMnull): S4 text in `fm_mesa_null.py` `48241c7` (2026-10-12); operationalised in
  `research/checks/fmnull_s4.py`, `75743af` (2026-10-13); post hoc pre-run amendment `45f814d` (after the local smoke,
  no data and no full-size null seen: 1000 Mb per configuration, scoring guard, per-block yield). Docstring lines
  1-249 are the registration. Script md5 `a8f72e1e…c444fac` (computed now) equals the md5 in `raw/fmnull_s4.host`.
- Run: na-workhorse, 2026-10-18 07:39:32 to 20:43:27 UTC (`fmnull_s4.host`, `fmnull_s4.done`); chain realdata, sim
  `--procs 10 --mb 1000`, post. Full grid at the registered 1000 Mb, no fallback; 48 corners plus `central`, Q1, Q2,
  T1-T6. Peak worker RSS 333.9 MB. No error or traceback in any `fmnull_s4*.out`.
- Raw outputs committed `ef81a45`: `raw/fmnull_s4_{real,post}.{json,out}`, `fmnull_s4_sim.out`, `fmnull_s4_smoke.out`,
  `fmnull_s4.host`, `fmnull_s4.done`. md5s recomputed now on the workstation and equal to the `.host` record for all
  eight files. `fmnull_s4_sim.npz` (179,489,662 bytes, md5 `b126916e…71e9db` in `.host`) is not in git and was **not read**
  for this write-up; every number below is from `fmnull_s4_post.json` / `.out`, `fmnull_s4_sim.out` or
  `fmnull_s4_smoke.out`.
- Labels: **REGISTERED** = scored by `post` exactly as in the docstring. **Post hoc, descriptive** = computed or
  observed here beyond the printed outputs (marked each time). There are no AMENDED results.

## 1. Set-up check first (P6, P7): settled before any S4 number is read

**P6 (simulator set-up), REGISTERED: `hit: false`.** Brackets: span-weighted incongruent-topology fraction (2-Mb
pilot) in [0.20, 0.45]; full-exposure `a` in [0.40, 0.60]; `q-bar` in [0.15, 0.40]; every no-BGS corner and CENTRAL.

| Leg | Failing corners (value; margin) | Registration's own HAND value |
|---|---|---|
| topology floor 0.20 | `c_35k_35k_r1.0e-08_h0_bgs0` 0.1855 (0.0145 under, 7.2%) | 0.213 at N_HC 35k |
| topology ceiling 0.45 | `c_95k_35k_r1.0e-08_h1_bgs0` 0.4611 (0.011 over, 2.5%); `c_95k_55k_r1.0e-08_h1_bgs0` 0.4515 (0.0015 over, 0.3%) | 0.438 at N_HC 95k |
| q-bar ceiling 0.40 | the four `c_95k_55k_*_bgs0` corners, 0.4035-0.4056 (at most 0.0056 over, 1.4%) | ~0.29 at CENTRAL |
| `a` in [0.40, 0.60] | none (0.4986-0.5026 everywhere) | - |

The other seven no-BGS 35k corners read 0.2002-0.2354 (corrected in the fix pass from "five"; correctness MINOR 5);
CENTRAL reads topology 0.3476, `a` 0.5002, q-bar 0.3223. **Reading of the miss:** both topology edges straddle the
registration's own HAND values (0.213, 0.438), so the bracket was cut too narrow around its own prediction; a 2-Mb
pilot carries sampling noise of this size (nominally equivalent corners spread about 0.05, e.g. 0.1855-0.2174 at
35k/35k). The q-bar leg is different: q-bar comes from the full 1000-Mb run, and the four `c_95k_55k` values cluster at
0.4035-0.4056, which is that corner's systematic value, not noise. The q-bar ceiling 0.40 was set without a HAND value
at N_HC 95k / N_HCG 55k and is simply below that corner's expected q-bar (fix pass, correctness MINOR 2). In both legs
the **bracket** is in doubt, not the null. It is still a registered miss and is booked against the audit (section 8).

**P7 (data, F2 at 100 kb, descriptive), REGISTERED: `hit: true`.** mean n = 48.08 in [20, 60]; q-bar 0.3042 in
[0.15, 0.40]; a 0.4586 in [0.40, 0.55]. (HAND predicted n ~ 36, q-bar ~ 0.29.) k_used 9,520 windows.
No cell had rho capped (`rho_capped` empty in every F2, F3 and F0 cell).

## 2. Classes, F2 governing (REGISTERED; FULL band governs, N and U reported beside it)

Values are F2 data; band is FULL [N_lo, N_hi] (counts: [E_lo, E_hi]).

| W (kb) | phi_A | class | phi_R | class | M (HG+CG) | class |
|---|---|---|---|---|---|---|
| 10 | 1.489 [1.524, 3.145] | **BELOW-NEAR** | 3.353 [2.329, 5.681] | CRITIC | - | - |
| 30 | 1.784 [1.646, 4.131] | CRITIC | 5.014 [2.493, 7.743] | MARGINAL-IN | 2 (1+1) [0, 90.74] | CRITIC (NON-DISCR., width inf) |
| 100 | 2.111 [1.739, 5.242] | CRITIC | 7.519 [2.484, 9.184] | MARGINAL-IN | 0 [0, 9.35] | CRITIC (NON-DISCR., width inf) |
| 300 | 2.286 [1.758, 5.875] | CRITIC | 10.372 [2.480, 10.474] | MARGINAL-IN | - | - |
| **1000** | 2.654 [1.737, 6.901] | CRITIC | **15.925 [2.339, 13.770]** | **MARGINAL-OUT** | - | - |
| 3000 (reported only) | 2.646 [1.454, 7.874] | CRITIC (NON-DISCR.) | 27.940 [2.187, 18.456] | MARGINAL-OUT | - | - |

Band variants beside FULL (REGISTERED as reported, never scored):

| W | N (no BGS, 16 corners) phi_A / phi_R / M | U (no BGS, RHET 0, 8 corners) phi_A / phi_R / M |
|---|---|---|
| 10 | BELOW-NEAR / CRITIC | BELOW-NEAR / MARGINAL-IN |
| 30 | CRITIC / MARGINAL-IN / CRITIC | CRITIC / MARGINAL-OUT / CRITIC |
| 100 | CRITIC / MARGINAL-IN / CRITIC | CRITIC / MARGINAL-OUT / CRITIC |
| 300 | CRITIC / MARGINAL-OUT | CRITIC / MARGINAL-OUT |
| 1000 | CRITIC / MARGINAL-OUT (N_hi 9.979) | MARGINAL-IN / **DAY** (N_hi 5.007; 3 N_hi = 15.02 < 15.925) |
| 3000 | CRITIC / MARGINAL-OUT | MARGINAL-IN / DAY |

So on S4-R at 1 Mb the data lie above the upper edge of every corner in every band; the FULL edge is above the N edge
only because of BGS (13.77 against 9.98), and above the U edge because of BGS and recombination heterogeneity
(against 5.01). Both are UNSOURCED settings (sd(B), RHET). The U-band DAY is reported only and changes nothing.

**AGGREGATE (REGISTERED):** F2 `S4-MARGINAL`, F3 `S4-MARGINAL`, F0 `S4-MARGINAL`; governing `S4-MARGINAL`.

**Filters (S4-R7).** The governing outcome survives both the CpG filter and the alignment filter. Per-cell
disagreements, as registered: F3's phi_A at 1000 kb is `MARGINAL-IN` **and `NON-DISCRIMINATING`** (FULL width 10.16;
also at 3000 kb, width 21.16) against F2's `CRITIC` (2.732 against 2.654). The class change is band-driven: the value
difference is +0.078, 0.3 of the data jackknife SE (0.26 F2, 0.24 F3), while F3's upper edge is lower (N_hi 5.567
against 6.901). So it is not the value "moving up" against the registration's "F3 lower = CpG-dependent" gloss (fix
pass, correctness MINOR 3). F3's phi_R is `MARGINAL-OUT` already at 300 kb (9.300 against N_hi 8.447). F0 is more extreme than both (1000 kb: phi_A 13.650
`MARGINAL-OUT`, phi_R 54.847 `MARGINAL-OUT`; mesa count 86 at 30 kb), which is the direction the registration predicted
for an alignment artefact; F0 is never scored.

## 3. Predictions P1-P7, scored as registered (misses with the same prominence as hits)

| P | Side | Registered prediction | Result | Hit? |
|---|---|---|---|---|
| P1 | critic (audit's construction) | S4-A CRITIC or MARGINAL-IN at every scored W | BELOW-NEAR at 10 kb (1.489 < N_lo 1.524); CRITIC at 30-1000 kb | **miss** |
| P1 | Day (audit's construction) | S4-A DAY at some W >= 100 kb | CRITIC at 100, 300, 1000 kb | **miss** |
| P1 | audit | phi_A in [1.5, 8] at every W, and phi_A(1 Mb)/phi_A(10 kb) <= 3 | 1.489 at 10 kb, under 1.5 by 0.011 (0.7%); ratio 1.78 held | **miss** |
| P2 | critic (audit's construction) | S4-M neither DAY nor MARGINAL-OUT at 30 or 100 kb | CRITIC, CRITIC (M = 2, 0) | **hit** |
| P2 | Day (audit's construction) | S4-M DAY at 100 kb | CRITIC (M = 0) | **miss** |
| P3 | critic (audit's construction) | S4-R CRITIC or MARGINAL-IN at every W | MARGINAL-OUT at 1000 kb (15.925 > 13.770) | **miss** |
| P3 | Day (audit's construction) | S4-R DAY at some W | none (max class MARGINAL-OUT) | **miss** |
| P3 | audit | FULL band width > 9 at W >= 300 kb | 6.40 at 300 kb (miss); 9.54 at 1000 kb (holds) | **miss** (partial) |
| P4 | none | Q1, Q2 move phi_A, phi_R < 10% and leave every class unchanged; M moves <= max(20%, 3) | phi legs and class legs held; M at 30 kb failed under both | **miss** |
| P5 | reachability | T5 DAY on S4-A at 1 Mb; T2 DAY on S4-M at 100 kb; T1 never DAY on S4-A; T4 MO or DAY on S4-A at 100 kb | 47.37 DAY; **CRITIC** (scaled 2.85); max 3.82 MI; 7.74 MO | **miss** (one leg) |
| P6 | set-up | brackets (section 1) | 7 corner-legs outside by 0.3-7.2% | **miss** |
| P7 | data | n, q-bar, a in brackets | 48.08, 0.304, 0.459 | **hit** |

The "Day side" predictions are the audit's steelman of S4 as a test of a fourth mechanism; Day has predicted nothing
about incongruence, so those misses are not Day's errors and are not scored against him. The same holds for the
"critic side" legs (fix pass, critic-side MINOR 4): no critic statement on incongruence or ILS is on file, so the
critic legs are the audit's predictions for the critics. Their misses (P1 by 2.3% on the low side; P3 at the governing
cell) are not errors of any critic, and they are still registered misses on the critics' side of the table, booked in
section 8 with the same prominence as the P2 hit.

**P1, one value, two misses (S4-R6).** The critic-side leg and the audit's leg both fail on the same number, F2 phi_A at
10 kb = 1.4894. The critic leg fails because it is BELOW-NEAR (under the lowest corner's lower edge 1.524, by 2.3%);
the audit leg because it is under the floor 1.5, by 0.011 (0.7%). Pre-registration binds, so both are misses; neither
is a substantive failure of either party. The BELOW-NEAR is a calibration flag ("Calibration or data flag; no item"):
the data's short-scale asymmetry clustering is slightly below what every ILS corner produces (section 9, W3).

**P2, the one clean critic-side hit, rests on infinitely wide bands (S4-R2b).** Every scored mesa cell has E_lo = 0, so
by the registration's counts formula the band width is infinite and the `NON-DISCRIMINATING` label attaches: F2 30 kb
(M = 2, band 0 to 90.7) and 100 kb (M = 0, band 0 to 9.3); the same at F3 (3, 0) and F0 (86, 1). No observed count
below the upper edge could have failed P2 (corrected in the fix pass from "this `CRITIC`"; correctness N3), so it is not evidence for the critic side, as the registration
anticipated ("if the CRITIC classes are NON-DISCRIMINATING, the item says so"). Nothing turns on it under S4-R1.

**P4 failed; the contingency fires (S4-R4), post hoc paragraph replacing the "no power against Q168" clause.** The
failure is only on the mesa count M at 30 kb: Q1 4.079 against a central 8.159 (raw 4 mesas on 23,575 eligible
windows), Q2 2.830 against 7.547 (raw 3 on 25,487), each outside max(20%, 3). Every phi leg held (largest move +6.4%,
phi_A at 1000 kb under both Q1 and Q2), and **no planted class differed from its central class anywhere** (all
`CRITIC` -> `CRITIC`). P4 stays scored as registered: `hit: false`.

*Direction claim withdrawn (fix pass, correctness MAJOR 1, lead ruling 4).* The write-up said Q168 blocks move the mesa
count **down** and push S4-M toward the critic-side classes. That rested on the registered pairing ("planted runs also
share CENTRAL's thinning draws", docstring line 99), which the code does not realise: the planted thinning is seeded
with CENTRAL's seed, but `Generator.binomial` uses a variable number of uniforms per draw, so the stream desynchronises
at the first block window and every later draw is effectively independent of CENTRAL's (the correctness reviewer's
local test: 6.4% agreement in the next field, the chance rate). The comparison is paired in the coalescent simulation
and **unpaired in the thinning**, and at 30 kb S4-M is dominated by thinning noise. For Q1 (f 0.02, share unchanged,
about 0.3 of the 8 central mesas could be touched at all) the shift 8 -> 4 is within independent-thinning noise
(P(Poisson(8) <= 4) = 0.10); for Q2, which does lower full-exposure `a` (0.5002 -> 0.4774), it cannot be separated
from that noise. *Replacement text:* the registered M tolerance failed; the shift is within independent-thinning noise
(Q1) or not separable from it (Q2); no class moved. The severity statement "no measured power against Q168" stands on
the class legs, which held in full, and does not need a direction. The unpaired thinning is a code-versus-registration
defect, booked in section 8. (Day-side MINOR 4, adopted: unpaired thinning only adds noise to planted-against-central
differences, so it makes P4's < 10% phi legs harder to hold, not easier.)

**P5: the conjunction missed; the thing it protected against did not happen (S4-R5).** `S4_unreachable_for_Day:
false`. T5 reaches DAY on S4-A at 1 Mb (47.37) and S4-R at 100 kb; T4 is MARGINAL-OUT on S4-A at 100 kb (7.74).
T5's registered S4-M output at 100 kb is also DAY (scaled 52.2, raw 55), but it is **not** reachability evidence (fix
pass, Day-side MINOR 5, correctness N1): all of T4's and T5's mesas are CG, none HG, because the thinned share `a` is
pulled to 0.716-0.721 and the *unswapped* windows read as CG-excess. The genuine HG-direction scenarios stay far from
DAY on S4-M (T2 at 30 kb: 44, HG 37, `MARGINAL-IN`; T6 at 30 kb: 28, `CRITIC`; DAY at 30 kb needs M > 272). With E_lo = 0
in every cell as well, S4-M could inform neither side on this design. The one failed leg: T2 (f 0.02, 300-kb blocks) is **CRITIC** on S4-M at
100 kb (scaled 2.85, raw 3 mesas, yield 0.045 per block); T3 projected from T2's yield: 0.71 mesas. So the conjunction
P5 is a registered miss, and Day's band is demonstrably reachable by a process of the registered kind; the S2-style
"criterion defect, unreachable for Day" clause does not fire.

**Power line, both ways (REGISTERED planted outputs, F2-thinned).** T1, T2, T3 and T6 (2%, 2%, 0.5% and 10% x 0.5 of the
genome in non-tree blocks) never reach `MARGINAL-OUT` on any statistic at any W; their highest classes are
`MARGINAL-IN` (e.g. T2 phi_A 5.57 at 1 Mb, T6 phi_R 12.38 at 1 Mb, T2 M 44 at 30 kb). Only T4 and T5 (half the genome)
reach `MARGINAL-OUT` or `DAY`. So under the registered class rule a `CRITIC` on S4 flags only non-tree sharing on the
scale of half the genome. That is a statement about the class rule, not a bound on what the data allow (fix pass,
critic-side MAJOR 3, lead ruling 2); what the data's own values allow, read post hoc by each side, is in section 6.

## 4. Severity, as registered and as measured

Registered: a DAY on S4-A or S4-M would have been severe; a CRITIC is discriminating only against non-tree processes
at least as large as the planted ones S4 is shown to detect, and never against Q168. Measured: the class rule flags
T4/T5 only (section 3, power line), and no Q1 or Q2 class moved anywhere (P4; the earlier "Q168 moves S4-M toward
CRITIC" is withdrawn, section 3). No S4 outcome observed here tests the mechanism Day describes. The registration's
own scoping (fix pass, critic-side MINOR 7): "Day's band (DAY on S4-A or S4-M)", "Critics' band (CRITIC on S4-A,
S4-M)", "A DAY on S4-A or S4-M is severe", "A CRITIC on S4-R is expected to be non-discriminating (P3)". The governing
cell is on S4-R, which that text assigns to neither side's band. It is placed in neither side's band here, as
registered; the aggregate rule, which does include S4-R, binds.

## 5. The governing cell, stated both ways (S4-R3; width argument removed in the fix pass)

The registration attaches the `NON-DISCRIMINATING` label to `CRITIC` and `MARGINAL-IN` only, and the aggregate rule
discounts no wide cell. S4-R3's refusal to extend the label to `MARGINAL-OUT` stands. **The write-up's width argument is
removed** (fix pass, lead ruling 1; Day-side MAJOR 1, critic-side NOTE 8 agreeing that the critics' side does not need
it). The earlier text cited the band width at the governing cell (9.54, over the threshold 9) as a reason to read the
cell for less, and booked the label's restriction as a "defect" of the criterion. That was backwards: the width
(N_hi - 1) / (N_lo - 1) measures how much room the null leaves for a value *inside* it, which is why the label is
registered on in-band classes only. A value above N_hi has cleared the whole envelope, and a wider envelope makes that
harder, not easier; at 1000 kb the width comes as much from the low edge (N_lo 2.339) as from the high one. A wide band
must not be used to discount the one cell that lies above it. The restriction is correct as written and is not a defect.

The governing cell, plainly, both ways (numbers re-read from `fmnull_s4_post.json` in the fix pass; no new statistic):

- **Above the null:** F2 phi_R at 1000 kb is 15.925 (data jackknife SE 1.290) against the corner that sets the FULL edge,
  `c_35k_55k_r1.0e-08_h1_bgs2000k` (point 11.721, SE 1.024, edge 13.770): **2.55 combined SE** above it. On F3 at 1000 kb the
  same corner gives **3.93 combined SE** (14.858 against 9.741, SE 0.774); on F3 at 300 kb 3.46, where F3 is already
  `MARGINAL-OUT`. Against the data's own SE alone the excess over N_hi is 1.67 SE (correctness N4); the registration
  uses neither margin, and both are stated for readers.
- **Far from DAY:** the registered DAY line is "> 3x the relevant neutral upper bound", 3 N_hi = 41.31. The cell is **0.39
  of the DAY threshold** (0.386); at 300 kb 0.330, on F3 at 1000 kb 0.439. The data would need 2.6 times their value to reach
  DAY on the governing filter (critic-side MINOR 6).

The upper edge's caveat belongs with the edge, not the width: it is set by one corner at the high-variance end of
UNSOURCED settings (BGS sd 0.32 with ell 2 Mb, RHET 1); see section 6 for each side's post hoc reading of that.

## 6. Fidelity of the cited source, then post hoc, descriptive readings of the governing cell (both sides; no class, no verdict)

Everything in 6b-6d is **post hoc and descriptive**. None of it enters the headline or the verdict reasoning (lead
ruling 2), and each side's readings are given here at the same depth, labelled the same way. Numbers marked
"reviewer's computation" are from the named review and were not recomputed in the fix pass.

### 6a. Fidelity: what the criterion's cited source reports (lead ruling 3; critic-side MAJOR 1)

The registered criterion defines S4 as sharing "above the ILS rate (Scally2012 ...)". Scally A, Dutheil JY, Hillier LW
et al., "Insights into hominid evolution from the gorilla genome sequence", *Nature* 483:169-175, epub 2012-03-07
(PMC3303130), section "Incomplete lineage sorting and selection", first paragraph, verbatim from the held local copy
(`sources/raw/sources/txt/Scally2012.txt`, sha256 `3bc497df8eb6149bcbf66d1826ad0a4e448b7eb2ddbc61ab99ab04492092c699`, line 52;
caption line 195; grepped in the fix pass, 2026-12-11). **To be checked against the PMC text at filing** (operator,
later; not fetched here):

*Checked at integration, 2026-12-11:* all three sentences below match the Europe PMC full text of PMC3303130 exactly (sha256 `269037b8...e37b0`; the pmc.ncbi.nlm.nih.gov page itself returned a bot challenge). Filed as `SCAL-1..3` in `quotes-literature.md`.

- "Across the genome we find 30% of bases exhibiting ILS, with no significant difference between the number sorting as
  ((H,G),C) and ((C,G),H)."
- "However, the fraction of ILS varies with respect to genomic position (Fig. 2a) by more than expected under a model of
  genome-wide neutral evolution (Fig. SF5.1)."
- Fig. 2a caption: "Each vertical blue line represents the fraction of ILS between human, chimpanzee and gorilla estimated
  in a 1 Mbp region."

These match the run's two results at the scale the source uses: no significant asymmetry (S4-A `CRITIC` from 30 kb up)
and ILS varying more than a genome-wide neutral model allows at 1 Mbp (S4-R `MARGINAL-OUT` at 1000 kb). Limits: Scally's
statistic is a CoalHMM ILS fraction, not phi_R on site patterns, and Fig. SF5.1 (Scally's neutral comparison model) was
not read, so the match is qualitative, not a number. The same paragraph also says "the suppression of ILS extends out to
several hundred kbp from coding genes"; that is why the no-linked-selection bands N and U carry a caveat in section 8.

### 6b. Post hoc, Day side (Day-side MAJOR 2)

- **One corner sets the edge.** FULL N_hi 13.770 at 1000 kb is set by one corner of 48,
  `c_35k_55k_r1.0e-08_h1_bgs2000k` (point 11.721, SE 1.024; 2 SE adds 2.05). The next corner's edge is 10.169, which the
  data exceed 1.57 times. At 300, 1000 and 3000 kb no corner's point value reaches the data (re-read in the fix pass).
- **That corner fits the data poorly elsewhere.** Its phi_A is 5.617 +/- 0.303 against the data's 2.654 +/- 0.260 (7.4
  combined SE); its q-bar is 0.202 against the data's 0.310 (both re-read in the fix pass); its pilot topology fraction is
  0.232 against the 30% Scally rate (reviewer's computation).
- **Joint check.** Restricting to corners whose phi_A is within 2 combined SE of the data's (17 corners at 1 Mb, 12 at
  300 kb), the highest phi_R edge is 8.609 at 1 Mb and 5.257 at 300 kb, which the data exceed 1.85 and 1.97 times; the same
  at 3 SE (reviewer's computation).
- Day-side reading: the registered null, as specified, does not contain the data jointly. The registered bands are
  marginal per statistic, so the joint check is not registered and changes no class.

### 6c. Post hoc, critic side (critic-side MAJORs 2 and 3; the write-up's original section 6 reading)

- **Rate without asymmetry.** On F2 at 1 Mb the data's phi_R (15.93) exceeds that of every T-scenario except T4/T5
  (T6 12.38, T2 10.38), while its phi_A (2.65) is below every T-scenario at 1 Mb (lowest T3 3.31). These planted runs are
  on **CENTRAL** demography (central phi_A 2.34 at 1 Mb), so the comparison is relative to CENTRAL, not an exclusion under
  the registered classes (correctness MINOR 4). Planted non-tree blocks raise both statistics together; the data raise
  only the symmetric one. The write-up's explanation, regional variation in the ILS rate (ancestral Ne, or linked
  selection beyond the modelled sd(B) 0.32), is an **untested auxiliary**: a setting outside the registration, not run
  (Day-side MAJOR 2's label, adopted). Section 6a shows the cited source reports variation of this kind.
- **Slope check.** Taking each planted scenario's phi_R/phi_A increment ratio on CENTRAL at 1 Mb (T1 1.47, T2 2.18, T3
  1.95, T4 5.45, T6 2.07) and adding to each of the 48 corners just enough to close its phi_R gap to 15.925, the implied
  phi_A is at least 3.99-8.49 against the data's 2.654 (+2 SE = 3.174): 0 of 48 corners fit under any of the five; the
  same at 300 kb and on F3 at 1 Mb. Q1 and Q2 move phi_R at 1 Mb by +3.6% and +0.3%. So no simulated non-tree or Q168
  scenario produces the governing cell without a phi_A the data rule out (reviewer's computation).
- **Room for non-tree sharing in the data's values.** Adding each planted phi_A increment to the lowest FULL edge N_lo and
  comparing with data + 2 SE: T2 (2% in 300-kb blocks) and T6 (10% at half strength) exceed it against every corner at
  every W from 30 kb; T1 (2% in 100-kb blocks) is at the edge (small margins at 30 kb and 1 Mb); T3 (0.5%) is not excluded
  (3-14 of 48 corners compatible). With multiplicative increments at 1 Mb, T1 fits 1 corner and T3 8 (reviewer's
  computation, additive increments assumed).
- Critic-side reading: the exceedance is the audit's null missing a variance the cited source documents, and the data's
  phi_A leaves room for non-tree sharing on the scale of a few per cent, not half the genome.

### 6d. Costs and caveats of these readings, both sides

- **Against the critic reading** (critic-side review's own cost section, reviewer's computation): the exceedance is not
  noise (2.55 / 3.93 combined SE, section 5). Linked selection at a larger sd(B), as modelled, barely fits: closing the
  1-Mb gap needs a B-factor SD of 0.52-1.31 (median 0.90), against a ceiling of about 0.53 for B in [0, 1] with mean 0.78,
  and only the edge corner's own pair fits. So the critic reading is "a documented excess of open composition", not "BGS
  at a larger sd"; residual alignment error is not excluded (F0 phi_R at 1 Mb is 54.8).
- **Against the Day reading** (Day-side review's own cost section): the only exceedance is on the symmetric rate, which
  Q168's mechanism does not produce (Q1, Q2 phi_R at 1 Mb within +3.6% of central), so nothing here supports
  sigillation; at most the null is too narrow in known processes. Against the data SE alone the excess is 1.67 SE.
- **Shared:** additivity and transfer of increments from CENTRAL to every corner are assumed in 6b-6c. The null misfits
  at both ends (phi_A `BELOW-NEAR` at 10 kb, W3; phi_R above every corner's point value from 300 kb; the corners' q-bar
  falls in two clusters, 0.19-0.21 and 0.39-0.41, bracketing the data's 0.30-0.31 with no corner within 0.08). An
  imperfect null weakens the critic bound in 6c as much as the Day reading in 6b. The registration's `S4-NOT-MET` wording,
  "incongruent sharing behaves as coalescent ILS at window scale", would not describe this run even had the aggregate
  come out that way (Day-side NOTE 9).
- `Spearman(q_w, H density)` on F2 rises with W from 0.46 (10 kb) to 0.66 (1000 kb).

## 7. Proposed effect on verdicts (proposals only; the integration, EVO-19, decides)

- **No value moves** (registration, S4-MARGINAL row). FM3: no change. FM10 internal `pending` (D-09), external
  `contested`: no change. **No defeater** in either direction; no argument-map item is licensed.
- Bookkeeping fixed by the registration: R4-FMnull's "S4 not run" becomes "S4 run post hoc (registered `48241c7`,
  operationalised in `research/checks/fmnull_s4.py`, `75743af`)", and `PREREG-STATUS.md` records it (it has no
  FMnull-S4 entry today).
- **Poisson GLM re-estimate: out of scope**, as accepted on 2026-10-13: S1 is a conjunction whose first clause
  ("index far above N_hi at EVERY plausible W") is unmet on raw phi under every parameter set (R4-FMnull section 7), so
  no covariate-adjusted value can make S1 met; and amendment A13 dropped covariate correlations as a critic-side
  criterion. `fm_bins.npz` was not re-read for it.

## 8. Who this helps

Revised in the fix pass (lead rulings 2, 4, 5). Post hoc readings appear here only as one labelled pointer per side.

**Day's side**
- The governing outcome is `S4-MARGINAL`, not `S4-NOT-MET`: on the rate reading at 1 Mb the audit's own ILS null,
  across all 48 registered corners, does not contain the data (15.93 against 13.77; 2.55 combined SE above the edge
  corner, 3.93 on F3), and under the narrowest band (U) the class is DAY (reported only; band U is a null without linked
  selection, which the criterion's cited source rules out, section 6a).
- The governing upper edge at 1 Mb depends on two UNSOURCED settings (BGS sd 0.32 and RHET 1.0): without them the
  edge falls from 13.77 to 5.01. Caveat (lead ruling 5): the settings' magnitudes are unsourced; their absence is
  contrary to Scally2012 ("the suppression of ILS extends out to several hundred kbp from coding genes"), less firmly so
  for RHET.
- The rate excess is not confined to one cell's luck: phi_R at 300 kb misses `MARGINAL-OUT` by 1.0% (10.372 against
  10.474), and under the CpG filter (F3) it is `MARGINAL-OUT` one W step earlier, at 300 and 1000 kb (Day-side MINOR 3).
- S4 is reachable for a process of the registered kind (P5, on S4-A), so the audit's design was not one Day could only
  lose, unlike S2. For Day's own mechanism no Q1 or Q2 class moved anywhere, so no S4 outcome can count against
  sigillation as Q168 states it (Day-side NOTE 7).
- Post hoc, descriptive (section 6b): the FULL edge at 1 Mb is set by one corner of 48, which fits the data's phi_A and
  q-bar poorly; among corners that fit phi_A the highest edge is 8.61, which the data exceed 1.85 times.
- **Lost in the fix pass (the audit's own error, lead ruling 4):** the earlier bullet "Q168-type blocks push S4-M toward
  the critic classes" rested on a thinning pairing the code does not realise (correctness MAJOR 1) and is withdrawn.
  What Day keeps on registered grounds: P4's class legs held in full and every S4-M band is infinitely wide, so a
  critic-side `CRITIC` on S4-M says nothing about Day's mechanism (Day-side MINOR 4).

**Critics' side**
- S4-A, the asymmetry reading ("H and G but not C"), is `CRITIC` at every scored W from 30 kb up on F2 (the class rule
  detects T4/T5-scale blocks only; no power against Q168) (Day-side MINOR 6).
- P2 is a registered hit for the audit's critic-side leg (no HG/CG mesas above the band), with the caveat that its band
  is non-discriminating and could not have failed.
- The one `MARGINAL-OUT` is on S4-R, the reading registered in advance as likely wide (P3) and assigned by the
  registration to neither side's band (section 4); it is 0.39 of the DAY threshold.
- Fidelity (section 6a, to be checked against PMC text at filing): the criterion's cited source reports "no significant
  difference" between ((H,G),C) and ((C,G),H) and ILS varying "by more than expected under a model of genome-wide neutral
  evolution" at 1 Mbp, matching S4-A `CRITIC` and S4-R `MARGINAL-OUT` at 1000 kb.
- Post hoc, descriptive (section 6c): no simulated non-tree or Q168 scenario produces the governing cell without a phi_A
  the data rule out, and the data's phi_A leaves room for non-tree sharing of a few per cent, not half the genome.
- P7 held: the data's incongruent site counts and share sit where a coalescent ILS model puts them.

**Both / the audit's own errors**
- No statement of Day's or of any critic's is tested by S4: neither has said anything about incongruence (moved here
  from the critics' column, Day-side NOTE 8; critic side per critic-side MINOR 4).
- P6 brackets cut too narrow around the registration's own HAND values (seven corner-legs, 0.3-7.2% outside); the q-bar
  ceiling was set without a HAND value for the `c_95k_55k` corner (correctness MINOR 2).
- P1 audit floor missed by 0.011; P3 audit width prediction missed at 300 kb (6.40); P5 predicted T2 would reach DAY on
  S4-M at 100 kb and it did not (CRITIC); P4 predicted M would not move and the registered M tolerance failed.
- Both sides' prediction legs are the audit's construction. The Day legs of P1, P2 and P3 all missed; the critic legs
  of P1 (by 2.3%, on the low side) and P3 (at the governing cell, 1000 kb) missed and the critic leg of P2 hit on a band
  that could not fail (critic-side MINOR 4). No side's misses are any person's errors.
- **Code against registration (correctness MAJOR 1):** the planted runs do not share CENTRAL's thinning draws as
  registered (`binomial` stream desynchronises at the first block window); the write-up's P4 direction claim built on
  it is withdrawn.
- **Write-up error, removed:** the width argument in the original headline, section 5 and critics' bullet used a wide band
  to discount the one cell above it (Day-side MAJOR 1, lead ruling 1); the label's restriction to in-band classes is
  correct and was wrongly booked as a criterion defect.
- HAND slips: the Q168 term has the wrong sign (HAND adds iHG; observed under Q2, full-exposure `a` 0.5002 -> 0.4774,
  q-bar 0.322 -> 0.338; correctness N2); HAND's S4-R channel was named before the run but its size overstated (sd(ln q)
  up to ~0.33, excess up to ~50; the data imply about 0.10-0.15; critic-side NOTE 9, reviewer's computation).
- Criterion design: S4-M's bands are infinitely wide in every cell (E_lo = 0), and its only DAY (T5) is an artefact of
  the shifted share, so S4-M could inform neither side (Day-side MINOR 5).
- The ILS null misfits at both ends (section 6d), which neither side can bank.
- Slip: "the other five 35k corners" should have read seven (correctness MINOR 5).
- **Tooling: the compute-sizing rule was falsified** (section 10).

## 9. Open, and things that looked wrong (for the reviews to rule on; status after the fix pass)

- **W1. S4-R6's description of P6 is incomplete.** It names one topology-ceiling miss (0.461); the raw output has two
  (also `c_95k_55k_r1.0e-08_h1_bgs0` 0.4515). It gives the 35k corners as "0.186-0.235 against a floor of 0.20"; only
  one of them (0.1855) is under the floor. The ruling's substance (registered miss, bracket in doubt, small margins)
  stands, and section 1 reports the raw values. Not a disagreement with the ruling. (Confirmed as S4-R6a by the
  correctness review.)
- **W2. T4 and T5 mesas are all CG, none HG** (T4 30 kb: HG 0, CG 151; T5 100 kb: HG 0, CG 55), although the swapped
  tree ((H, G), C) adds HG-shared sites. *Resolved from the JSON (correctness N1):* the thinned share `a` in T4/T5 is
  0.716-0.721 (full exposure 0.721/0.718) against 0.50 at CENTRAL, so unswapped windows sit at dev about -0.22 and read
  as CG-excess. The statistic works as registered (centred on the measured share), but its "direction" output is not
  interpretable at large f, and T5's S4-M DAY is not reachability evidence (section 3).
- **W3. F2 phi_A at 10 kb is BELOW-NEAR** (1.489 under every corner's lower edge 1.524). Candidate causes the null
  omits: gene conversion (breaks short tracts), the bonobo constraint in iHG (b = c in the null), masking in blocks.
  Open.
- **W4. P4's M shift rests on small counts:** 4 and 3 mesas against about 8. The simulation is paired with CENTRAL; the
  thinning is not (corrected in the fix pass, correctness MAJOR 1), so the shift is within or not separable from
  independent-thinning noise. The registered tolerance is what fails.
- **W5.** F3's phi_A at 1 Mb is a band-driven class change (`MARGINAL-IN`, `NON-DISCRIMINATING`, against F2's `CRITIC`)
  with a value change under one SE (+0.078; SE 0.26), not a value moving against the CpG gloss (correctness MINOR 3).
  Closed as a reading; no open question remains.

## 10. Tooling finding: the compute-sizing rule (post hoc, descriptive; moves no number and no verdict)

The rule in the docstring ("the largest of 1000 / 500 / 200 Mb with a projection <= 8 h") projected from one host
smoke at 2 Mb: summed CPU 181.67 s x (1000 / 2) / 10 processes = **2.52 h** (`fmnull_s4_smoke.out`). The sim arm took
**46,482 s = 12.91 h** wall (`fmnull_s4_sim.out`, `wall_s`), **5.1x** the projection and over the 8-h ceiling the
rule existed to enforce. Summed CPU was 464,004 s (128.9 CPU-h; /10 = 12.89 h), so parallel efficiency was not the
cause: per-configuration CPU grew **2,554x** for a 500x genome.

Cause (post hoc, from the outputs and the code): `sim_chunk` simulates a no-BGS configuration as one msprime segment
per chunk (`seglen = L` when `bgs` is None; chunk = min(10 Mb, L)). The 2-Mb smoke therefore ran 2-Mb segments, the
run 10-Mb segments, and coalescent-with-recombination cost grows faster than linearly in segment length. BGS corners
simulate segments of length ell (0.2 or 2 Mb) in both, and scaled about linearly (267-821x); no-BGS corners scaled
2,193-9,548x and CENTRAL, Q1-Q2, T1-T6 (all no-BGS) 3,467-5,205x. The aggregate 5.1x matches the 5x change in
segment length. Individual ratios are noisy (smoke times of 1-8 CPU-s).

**Does it bear on the result? No.** The extra time is the registered simulation at the registered segment length:
`meta.chunk_bp` = 10,000,000 and `meta.mb` = 1000 in `fmnull_s4_post.json`, the script md5 equals the `.host` record,
P7 held, and P6's misses are at bracket edges (section 1). **Replacement rule:** the lane's two-point rule (two smoke
sizes, measured scaling, hard wall-clock ceiling, sizing basis in `.host`; applied to L3) is right, with one addition
this run shows: at least one smoke point must use the **production segment / chunk length**, because scaling measured
below it does not carry across a change in per-segment cost. Re-cut before `fmnull_s4.py` is launched again.

## Review resolution (fix pass, 2026-12-11)

Brief `research/checks/briefs/FMnull-S4-fix-pass.md` (`50895ab`, lead, D-52). Reviews: correctness `c2ae429` (0/1/4/5),
Day-side steelman `9cf7521` (0/2/4/3), critic-side steelman `2ff3719` (0/3/4/2). No review proposed a verdict move, and
none is made: governing `S4-MARGINAL`, no value moves, no defeater, FM10 internal `pending` (D-09), external `contested`,
FM3 untouched. No new computation was run; the fix pass re-read `fmnull_s4_post.json` (one local process, seconds) to
confirm the review numbers it quotes as "re-read" (edge corner, combined-SE margins, DAY fractions, corner point maxima,
planted mesa counts), and grepped the held Scally2012 text. Numbers marked "reviewer's computation" were not recomputed.

**Lead rulings applied as given.** O-34 (fresh checks of lead rulings on load-bearing fields) is an open owner question,
and ROOT-FM is load-bearing; rulings 1-6 below have had no fresh check. The two steelman reviews conflicted on how to
read the governing cell (Day MAJORs 1-2 against critic MAJORs 2-3); the rulings settle that, and no conflict without a
ruling remains.

### Correctness review (`c2ae429`)

| Id | Disposition | What changed |
|---|---|---|
| MAJOR 1 (pairing not realised; P4 direction unsupported) | **accepted** (ruling 4) | P4 stays `hit: false` as registered; the direction claim is withdrawn and replaced with the reviewer's text (section 3); section 4's "Q168 moves S4-M toward CRITIC" removed; the Day bullet resting on it removed and the loss booked under Day's side as the audit's error (section 8); W4 corrected; unpaired thinning booked as a code-versus-registration defect. Fix step 5 (re-run `post` with per-field RNG streams, needs the npz on a host) **not done**: the claim it would test is withdrawn, and the brief allows new computation only if needed. |
| MINOR 2 (P6 reading explains only topology) | accepted | Section 1: q-bar leg is systematic for `c_95k_55k`, ceiling set without a HAND value; bracket still in doubt. |
| MINOR 3 (F3 phi_A label missing; W5 over-read) | accepted | Section 2 adds `NON-DISCRIMINATING` (widths 10.16, 21.16) and the band-driven reading; W5 restated and closed. |
| MINOR 4 (planted comparison is relative to CENTRAL) | accepted | Comparison moved to section 6c, labelled "relative to CENTRAL, not an exclusion under the registered classes"; dropped from the critics' S4-A bullet; power line restated as a class-rule statement. |
| MINOR 5 ("five" -> "seven") | accepted | Section 1 corrected; slip booked in section 8. |
| N1 (W2 resolvable) | accepted | W2 resolved from the JSON; T5 S4-M DAY taken out of reachability evidence. |
| N2 (HAND Q168 sign) | accepted | Booked among the audit's slips (section 8). |
| N3 (P2 wording) | accepted | "could have failed P2". |
| N4 (data-SE margin 1.67) | accepted | Stated in section 5 beside the combined-SE margin. |
| N5 (scaling inconsistency) | noted | Immaterial: P4's M legs fail on either scale (4.10 and 5.35 > 3); no text change. |

### Day-side steelman (`9cf7521`)

| Id | Disposition | What changed |
|---|---|---|
| MAJOR 1 (width used to discount the cell above it) | **accepted** (ruling 1) | Width sentence removed from the headline and the critics' bullet; section 5 rewritten: the restriction of `NON-DISCRIMINATING` to in-band classes is correct, not a defect; the governing cell is stated both ways (2.55 combined SE above the edge corner, 3.93 on F3; 0.39 of the DAY threshold). The removed argument is booked as a write-up error. |
| MAJOR 2 (post hoc reading for critics only) | **accepted** (ruling 2) | Section 6 restructured: 6b Day-side post hoc readings (one edge corner, its poor fit, joint check) at the same depth as 6c critic-side readings; both out of the headline and the verdict reasoning; section 6's explanation labelled "untested auxiliary"; one labelled pointer per side in section 8. |
| MINOR 3 (near-miss margins) | accepted | Headline: 300-kb cell misses `MARGINAL-OUT` by 1.0%; Day bullet: F3 `MARGINAL-OUT` at 300 and 1000 kb. These are registered classes, not post hoc. |
| MINOR 4 (Day bullet rests on withdrawn direction) | accepted in part (ruling 4) | Bullet removed rather than rewritten; the two registered grounds it proposed (class legs held, infinite S4-M bands) are stated in the "lost" note so Day keeps them. The conservativeness point on P4's phi legs is adopted in section 3. |
| MINOR 5 (S4-M DAY is an artefact) | accepted | Removed from reachability evidence (section 3); "S4-M could inform neither side" added; S4-R5 untouched (rests on S4-A). |
| MINOR 6 ("literal" and missing power line) | accepted | Critics' bullet: "the asymmetry reading", with the power line. |
| NOTE 7 (reachability credits the audit) | accepted | Day bullet now states both: the design is fair (P5), and under Q168 no class moved, so no S4 outcome counts against sigillation. |
| NOTE 8 ("no statement tested" in critics' column) | accepted | Moved to "Both", extended to critics. |
| NOTE 9 (null misfits at both ends) | accepted | Section 6d and section 8 "Both". |

### Critic-side steelman (`2ff3719`)

| Id | Disposition | What changed |
|---|---|---|
| MAJOR 1 (Scally 2012 fidelity) | **accepted** (ruling 3) | Section 6a quotes the two `P17` sentences and the Fig. 2a caption from the held local copy (sha256 `3bc497df…2c699`, lines 52 and 195), marked "to be checked against PMC text at filing"; critics' bullet added. Filing in `quotes-literature.md` is the operator's at integration. Placed in section 6, not the headline (ruling 2). |
| MAJOR 2 (slope check: no simulated scenario produces the cell) | accepted in part (ruling 2) | Reported in section 6c as post hoc, reviewer's computation; the requested headline clause is **not** added, since post hoc readings stay out of the headline. |
| MAJOR 3 (power limit is the class rule, not a data bound) | accepted in part (ruling 2) | Headline drops "detects ... only when they cover about half the genome" as a data limit and calls it the class rule; power line restated likewise; the T1-T6 room analysis goes to section 6c as post hoc, not into the headline. |
| MINOR 4 (critic legs are the audit's too; P3 critic miss unbooked) | accepted (ruling 5) | Both sides' legs labelled "audit's construction" in the P table; matching sentence in section 3; critic P1 and P3 misses booked in section 8 "Both". |
| MINOR 5 (Day bullets lean on no-linked-selection nulls) | accepted (ruling 5) | Scally caveat added to the U-band DAY and the "without them" edge bullets. |
| MINOR 6 (distance from DAY line) | accepted (ruling 1) | Headline and section 5: 0.39 of 3 N_hi = 41.31. |
| MINOR 7 (S4-R in neither side's band) | accepted (ruling 6) | Section 4 quotes the registration's band and severity text; headline notes it; S4-R placed in neither side's band. |
| NOTE 8 (critics do not need the width argument) | noted | Consistent with ruling 1; no critic point lost. |
| NOTE 9 (HAND named S4-R channel, overstated size) | accepted | Booked among the audit's slips (section 8). |

**Ideas, not done (one line each, for the lead):** a post hoc re-run of `post` with per-field thinning streams would
show whether P4's M tolerance fails without the desynchronisation (needs the npz on a host).
