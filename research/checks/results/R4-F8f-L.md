# R4 F8f Arm L / M-604: is there a hard-selection cap of ~230 simultaneous sweeps, and does the human map set it?

Status: write-up, 2026-12-11 (brief `research/checks/briefs/F8f-L-write-up.md`, 8138dbe; Gap: owner, D-52). Review pending (one combined review, D-40). This file covers **Arm L only**. Arm S (soft selection at N = 1e4) is still running on na-workhorse (ETA ~07:30 UTC 2026-12-12) and gets its own write-up, `R4-F8f-S.md`; nothing here depends on it, and the lead combines the two arms' moves. No claim file, ledger, argmap or `objects.yaml` is edited here; everything under "Proposed" is a proposal for the lead and the review.

## Files
- Script and registration: `research/checks/f8f_m604_scale_load.py`, commit `c2a8853` (2026-12-11T08:13:28-07:00 = 15:13:28 UTC; the remote-tracking reflog records the push at 15:13:29 UTC). The host record (`raw/f8f_L_chain.host`) starts at 15:14:36 UTC with "commit c2a8853 (F8f registration); arm L". md5 of the script at c2a8853 = `0ce68724…`, equal to the host record. The only later commit to the script, `943e7e8` (16:30 UTC, post hoc), changes Arm S's wall cap only (`WALL_MAX_H_ARM = {"S": 15.5, "L": WALL_MAX_H}`); Arm L's main run had started at 15:24:58 UTC with the c2a8853 file. Imported engines match the host record: `f8a_m505_m604.py` `a772c6d8…`, `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…`, `h2_hard_selection_multilocus.py` `6c9f320f…`.
- Raw (`research/checks/results/raw/`, collected in `2909ac4`): `f8f_L_main.jsonl` (header plus 676 task lines, `6f9bb59f…`), `f8f_L_analysis.json` (`507f943d…`), `f8f_L_chain.out` (`ed95940b…`), `f8f_L_gate.json` (`6fd72696…`), `f8f_L_hostsmoke.jsonl` (`9735ae40…`), `f8f_L_analysis_hostsmoke.json` (`c38d9af4…`). All six match the md5s listed in `f8f_L_chain.host`.
- Target object M-604; quotes as registered in s1 (F2#q1 = Q25, Q26, Z18167588 s6.1 para 60, F2#q2, AR-17b727, H2a#q1). Not re-grepped for this write-up; no number in a score comes from them except Day's s6.1 "100–200 loci" (N_D = 100 / 200), which is taken as registered.

## Run disclosures (resources and stages only)
- Host builder (8 vCPU, 7.8 GB), `uptime` load 0.00 at launch. Validations VS1, VS2 (max diff 2.2e-15) and VL0 all `true` in the hostsmoke and the main header: Arm L's engine is valid, its bands stand.
- Gate (`chain.out` l.66-67): drop level 0 = 718 tasks, 8.43 h projected wall on 6 procs > the 5.0 h cap, `fits False`; drop level 1 (registered order: "(1) the N 1e4 pair") = 676 tasks, 3.00 h, `fits True`, max RSS 240 MB. **The N = 1e4 pair (free and line36.8 at R = e^2, rungs 4-10, 42 tasks) did not run.** Its MAP pair is absent and its capacity rows print `None` (l.753, l.760). Arm L therefore makes **no statement about how the capacity or the count scales with N**; everything below is N = Ncap = 1000.
- Main: 676 tasks, 5802 s wall (1.61 h, about half the gate's projection, which the docstring says over-costs failing rungs), finished 17:01:40 UTC (file mtimes of `f8f_L_main.jsonl`, `f8f_L_analysis.json`, `f8f_L_chain.out`).
- Hostsmoke (`chain.out` l.1-65; 1 rep at rungs 0, 6, 12): its `PREDICTIONS` line at l.65 (PL2-PL5 miss, DAY-61 miss, CRIT-L miss) is the smoke's, at k* = 0 everywhere because one replicate at rung 6 does not make rungs 1-5 persist. **Not scored.** The scored line is l.763.

## Results (main run, REGISTERED analysis, as printed in `f8f_L_chain.out` l.747-763)
Capacity per series (k* = largest rung with every rung up to it persisting, >= 3 of 4 replicates; lam* = 0.04 x 1.25^k*; counts = means over the persisting replicates at k*; `minfrac` = the lowest per-replicate mean N / Ncap among them). Every series has status `in`, `nonmonotone False`.

| series (N 1000) | k* | lam* | n_mid* | n_seg* | n_open* | L at k* | minfrac |
|---|---|---|---|---|---|---|---|
| free R2 inf | 3 | 0.0781 | 32.0 | 79.6 | 79.6 | 0.533 | 0.941 |
| line36.8 R2 inf | 4 | 0.0977 | 39.2 | 94.5 | 94.5 | 0.637 | 0.892 |
| free Re inf | 5 | 0.1221 | 51.9 | 131.7 | 131.7 | 0.893 | 0.935 |
| line36.8 Re inf | 5 | 0.1221 | 51.3 | 129.4 | 129.4 | 0.890 | 0.909 |
| free R3 inf | 6 | 0.1526 | 62.4 | 150.1 | 150.1 | 1.013 | 0.840 |
| line36.8 R3 inf | 6 | 0.1526 | 61.2 | 148.2 | 148.2 | 1.003 | 0.879 |
| free Re2 inf | 8 | 0.2384 | 100.3 | 255.6 | 255.6 | 1.727 | 1.000 |
| line36.8 Re2 inf | 9 | 0.2980 | 121.0 | 283.5 | 283.5 | 1.933 | 0.816 |
| clonal Re2 inf | 5 | 0.1221 | 39.5 | 220.0 | 220.0 | 1.980 | 0.576 |
| free R2 sv0.5 | 2 | 0.0625 | 27.5 | 67.4 | 75.6 | 0.532 | 1.000 |
| line36.8 R2 sv0.5 | 3 | 0.0781 | 34.1 | 80.1 | 89.6 | 0.621 | 0.936 |
| free Re2 sv0.5 | 8 | 0.2384 | 100.3 | 239.9 | 269.2 | 1.889 | 0.949 |
| line36.8 Re2 sv0.5 | 8 | 0.2384 | 98.1 | 234.9 | 264.2 | 1.864 | 0.894 |
| free / line36.8 N10000 Re2 inf | not run (gate drop level 1) | | | | | | |

**Independent recompute.** I recomputed k*, status and every count in this table for all 13 series (not only the Re2 cells the brief requires) from `f8f_L_main.jsonl` with a scratch script implementing the registered `summarize_l` / `capacity` rules (one local process, 14 MB RSS, under 1 s). Every value agrees with the printed analysis to the printed precision.

**Bands as printed.**
- **MAP: L-N.** d = k*(free) - k*(line36.8): N1000|R2|inf -1, Re|inf 0, R3|inf 0, Re2|inf -1, R2|sv0.5 -1, Re2|sv0.5 0; all six testable; the N 1e4 pair absent. No pair has d >= 1; in three pairs the human map's capacity is one rung *higher* than free recombination's.
- **Clonal control:** ctrl d = k*(free, Re2) - k*(clonal, Re2) = 8 - 5 = **3**.
- **LOC** (line36.8, N 1000, supply inf; window [77, 690]):

| R | reading (a) n_mid* | reading (b) n_seg* | (d) as printed (`d_a`, = (a)) |
|---|---|---|---|
| 2 | C-below (39.2) | C-in (94.5) | C-below |
| e | C-below (51.3) | C-in (129.4) | C-below |
| 3 | C-below (61.2) | C-in (148.2) | C-below |
| e^2 | C-in (121.0) | C-in (283.5) | C-in |

- **S61: H6-D**, rho = n_seg* / N_D = [0.945 (R 2, N_D 100), 1.294 (R e, 100), 0.741 (R 3, 200), 1.417 (R e^2, 200)]; all in [1/3, 3].

## The count at the cap against Day's 230, per registered reading
Day's numbers: "approximately 230 simultaneous sweeps" (F2#q1), "approximately 200–300" (Q26), and s6.1's "approximately 100–200 loci" for s = 0.01 at s_max 1-2. The reproductive excess R is unsourced; the registration maps Day's s_max range onto R two ways: (i) multiplicative, s_max = ln R (R = e for s_max 1, e^2 for 2); (ii) additive, s_max = R - 1 (R = 2, 3). Ratios below are count / 230 (REGISTERED counts; the ratios are post hoc arithmetic).

| reading | R = 2 (ii, s_max 1) | R = e (i, s_max 1) | R = 3 (ii, s_max 2) | R = e^2 (i, s_max 2) | Day's 230 reached? |
|---|---|---|---|---|---|
| (a) n_mid* (intermediate-frequency loci, the quote's words) | 39.2 (0.17) | 51.3 (0.22) | 61.2 (0.27) | 121.0 (0.53) | **No**, at no R; within the 3x band only at R = e^2 |
| (b) n_seg* (segregating sweeping loci) | 94.5 (0.41) | 129.4 (0.56) | 148.2 (0.64) | 283.5 (1.23) | **Only at R = e^2** (s_max 2 under reading (i)); inside Q26's 200-300 there; within 3x at every R |
| n_open* (= n_seg* under supply inf) | 94.5 | 129.4 | 148.2 | 283.5 | as (b) |
| (c) throughput collapse | untestable in Arm L (R_int pinned by the Haldane bookkeeping, s0) | | | | not tested |
| (d) count cap | the count at the capacity rung rises with R: n_mid* e^2 / 2 = 3.09, n_seg* e^2 / 2 = 3.00 (ln e^2 / ln 2 = 2.89) | | | | no fixed count; the count tracks ln R |

So Day's 230 is reached in this metric only under reading (b) and only at the top of his own s_max range read multiplicatively (R = e^2); under (a), the quote's own words, the count at the hard-selection cap stays at 17-53% of 230. Under Day's own s6.1 arithmetic (100-200, not 230) the counts agree within 0.74-1.42x at all four R (S61, a low-severity agreement, see below).

## Predictions versus results (every registered prediction; scored by `score()`, l.763)
| id | side, source | registered | result | score |
|---|---|---|---|---|
| DAY-L | Day (**audit's construction**: F2#q1 is about the active zone; it says nothing about hard selection, ceiling regulation or a demand ladder) | MAP L-I and some LOC C-in at Day's R | MAP L-N; the C-in clause alone was met ((b) at all four R, (a) at e^2) | **miss** |
| DAY-61 | Day (s6.1 quote; the map s_max -> R is the **audit's construction**, readings (i)/(ii)) | S61 H6-D | H6-D, rho 0.74-1.42 | **hit** (low severity: H6-C was unreachable on the grid, s5; licenses no move) |
| CRIT-L | critics (**audit's construction** from a relay, AR-17b727, rule U, and H2a#q1; the ratio clause is the audit's) | MAP L-N and n_mid*(e^2) / n_mid*(2) >= 2 on line36.8, inf | L-N; ratio 121.0 / 39.2 = 3.09 | **hit** (low severity on both clauses: PL1 predicted L-N, and the load identity n ~ ln R makes the ratio ~2.9 by construction) |
| CRIT-61 | critics | no sourced critic number | — | **no prediction** (not scored) |
| PL1 | audit | MAP L-N | L-N | **hit** |
| PL2 | audit | clonal control: k*(free) - k*(clonal) >= 2 at R = e^2 | 3 | **hit** |
| PL3 | audit | free, inf: k*(e^2) >= k*(2) + 3 | 8 vs 3 + 3 | **hit** |
| PL4 | audit | line36.8, inf: (a) C-below at R 2 and C-in at R e^2 | C-below (39.2), C-in (121.0) | **hit** |
| PL5 | audit | S61 H6-D | H6-D | **hit** |
| PL6 | audit | k*(sv0.5) <= k*(inf), both maps, R 2 and e^2 | free R2 2 <= 3, free e^2 8 <= 8, line R2 3 <= 4, line e^2 8 <= 9 | **hit** (one equality) |
| PL7 | audit | every persisting replicate at k* has mean N / Ncap >= 0.95 | 2 of 13 series meet it (free Re2 inf 1.000, free R2 sv0.5 1.000); free Re2 sv0.5 0.949; the rest 0.576-0.941 (clonal 0.576, line36.8 Re2 0.816) | **miss** |

Tally: Day 1/2 (the hit low-severity), critics 1/1 (low-severity), audit 6/7. The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32). By that rule DAY-61's hit (H6-C unreachable) is an agreement, not a severe test, and CRIT-L's hit is near-guaranteed by construction on its ratio clause; neither tally should be read as one side "winning" Arm L. My scoring agrees with the script's on every line and with the brief's summary.

## Reachability as observed (MA-32) and the clonal control
- **MAP, Day band (L-I):** reachable *in the metric*: removing recombination (clonal) drops capacity by 3 rungs (lam* 0.238 -> 0.122, a 49% fall in sustainable demand), above L-I's 2-rung bar. At equal demand the clonal population carries ~2.9x the load of free recombination (rung 0: L 0.890 vs 0.309; post hoc, from the jsonl) and from rung 4 its load sits pinned at ~1.97-1.98 = ln R while its N falls (mean N / Ncap 0.75 -> 0.54): it absorbs further demand by shrinking. So the metric can show a map effect of Day's size; the human-length map simply does not produce one. Whether any human-like map *could* reach L-I was not shown (reach `L_map` before the run already gave line36.8 = free).
- **MAP, critic band (L-N):** reached (observed).
- **LOC:** C-below and C-in both observed under (a); under (b) only C-in occurred; C-above and C-cens did not occur.
- **S61:** only H6-D was reachable (s5). Observed rho 0.74-1.42, close to the registration's forecast (1.2-1.3 under (i), 0.7-0.9 under (ii)) but slightly above both ranges at R = e^2 (1.42) and R = 2 (0.95), because the observed load per segregating locus l = L / n_seg* on line36.8 is 0.0067-0.0069, below the 0.0075-0.0086 the registration took from F8a and the reach runs (post hoc). Far from 1/3 and 3 either way.

## Weak-test caveat on L-N (as the registration flagged it)
L-N was the audit's own prediction (PL1) and s6 calls the L-N move "Low severity (PL1 predicts it)". The reasons it is a weak test of the active-zone mechanism, stated so neither side over-reads it:
1. The pre-run reach run `L_map` (s4b) already showed line36.8 matching free at lam 0.20-0.30 (L 1.18 vs 1.19; 1.72 vs 1.80).
2. On a 36.8 M line most pairs of loci are effectively unlinked, so the human map is expected to behave like free recombination for most pairs; the clonal control shows the metric is sensitive, not that a human map could be.
3. The ladder is coarse: one rung is x1.25 in demand. d <= 1 in every pair would have allowed a Day-direction effect of up to one rung; the observed d in {-1, 0} bounds any Day-direction map effect below one rung (< 25% of sustainable demand) at this resolution.
4. Scope: Haldane demand model with infinite re-seeding (supply inf) or sv 0.5, ceiling regulation, s = 0.01, haploid genic, N = 1000 only (the N 1e4 pair was dropped), one line map with 22 junctions.

## Proposed (only what s6 licenses; the lead and the review rule)
Registered mirror moves (MA-31), stated for both sides in the same form: L-I -> toward `supported` for the 230-cap leg's mechanism under hard selection; L-N -> toward `contradicted` for that mechanism; L-X / L-U -> no move. LOC and S61 -> no move for either side, comment only.

1. **MAP L-N -> toward `contradicted` for the 230-cap leg's mechanism under hard selection (linkage on the human map lowering the sustainable sweep load), at scope**: Haldane demand model, hard selection with ceiling regulation, s = 0.01, N = 1000, R in Day's s_max range under readings (i) and (ii). Low severity (PL1 predicted it; see the caveat above). It concerns the mechanism, not the number, and leaves the soft-selection question to Arm S. The claim's current value (`contested`, reading-dependent) and which reading enters the field are the lead's to combine with Arm S; the RD order is the open owner question MA-33.
   - **R1 materiality:** the result moves no Day number by itself. The map effect observed is 0 or -1 rung (the human map is never worse than free), i.e. any Day-direction effect is under the 25% yardstick at this resolution, so the "active zone lowers the hard cap" leg has no material support here. The count Day states (230) is not what this move is about: under (b) the count at the cap is within 25% of 230 only at R = e^2 (283, +23%) and off by 36-59% at the other three R; under (a) it is off by 47-83% at every R. Because R is unsourced, that difference licenses no move (s6: LOC is comment only).
2. **LOC (comment only, symmetric, as s6 registers):** C-in under (b) at all R and under (a) at R = e^2 credits Day's order of magnitude *via the cost of selection* (branch H), not via the active zone; C-below under (a) at R = 2, e, 3 and the count moving with R (ratio ~3) credit the critics' "no fixed 230".
3. **S61 (comment only):** "Day's s6.1 arithmetic (100-200 loci at s_max 1-2, s = 0.01) agrees within 3x with the hard-selection load identity, a low-severity agreement" (rho 0.74-1.42). Branch H; the lead maps it.

## Readings (RD) used
Readings (a)-(d) of F2#q1 and (i)/(ii) of s_max are all reported above; the registration fixes no order (MA-33). Under every reading the MAP band is the same (L-N); the readings differ only in the LOC comment: (a) C-below at three of four R, (b) C-in at all four, (c) untestable, (d) no fixed count. Under the RD rule the field would take the reading under which F2#q1 is most defensible; that choice is not made here.

## What this does and does not settle
- Settles, at scope: under hard selection in the Haldane demand model, a sustainable-demand cap exists and binds (every series fails within the ladder, status `in`); its size is set by ln R (the cost of selection), and the human-length map neither lowers it nor sets its count. The count at the cap is O(10^2), and the segregating count reaches Day's 230 only at R = e^2.
- Does not settle: anything about N-scaling (N 1e4 not run); soft selection (Arm S, pending); diploid, dominance, epistasis, finite supply beyond sv 0.5, DFEs; which reading of F2#q1 is Day's; whether R is in Day's range in humans (R is unsourced).

## Who this helps
**Day side**
- A hard-selection capacity cap is real in this model and is reached at every R tested: the population cannot sustain more than ~0.06-0.30 new sweeps per generation at N 1000 and dies above it. That is the cost-of-selection limit Day's s6.1 invokes.
- The count at the cap is the right order of magnitude for Day's numbers: segregating sweeps 95-283 (within 3x of 230 at every R, and 283 inside Q26's "200–300" at R = e^2), and within 0.74-1.42x of s6.1's "100–200" under both of the audit's s_max readings. This is low-severity (the critic-side band of S61 was unreachable), but it is an agreement and is recorded as one.
- The clonal control shows recombination is what lifts the cap by a factor of ~2 in sustainable demand: a population without it would sit at half the capacity, consistent with Day's general emphasis on linkage as a constraint, if not with the human map.

**Critic side**
- The mechanism F2#q1 names (the active zone, i.e. linkage interference on the human map) adds no cap beyond the cost of selection: the human map's capacity equals or exceeds free recombination's in all six pairs (MAP L-N). This matches AR-17b727's relayed point that recombination matters, and H2a#q1's concession that the cost applies under hard selection only: the cap found here is that cost.
- There is no fixed 230: the count at the cap tracks ln R (ratio ~3 between R = e^2 and R = 2), and under reading (a), the quote's own words, it is 39-121, below 230 at every R and below the 3x window at three of four.
- Day's 230 is reached only under reading (b) at R = e^2, an R the audit chose to represent s_max = 2 under one of two mappings; Day gives no R.

**Both / the audit's own errors**
- **PL7 missed**: the design aimed at a fixed realised N (ceiling regulation), but at the capacity rung most persisting replicates spent time below the ceiling (minfrac below 0.95 in 11 of 13 series, 0.576-0.949). F8a's C-2 problem (N 72-303) is much reduced, not removed: k* measures survival with N >= 20, and counts at k* are averages over populations at 58-100% of Ncap. This affects both sides' numbers equally.
- The **N 1e4 pair was dropped** by the registered gate rule, so Arm L says nothing about scaling with N; Arm S's cap was lifted post hoc for the same kind of overrun (943e7e8) while Arm L's was not (see Looked wrong).
- The registration's forecast of l (0.0075-0.0086) was ~10-20% high (observed 0.0067-0.0069); not a scored prediction.
- DAY-L and CRIT-L are the audit's constructions; neither side stated a hard-selection prediction in these terms. Both hits in Arm L (DAY-61, CRIT-L) are low-severity, symmetrically.
- The capacity statistics condition on persistence (extinct replicates at k* are excluded from the counts, e.g. one of four on line36.8 Re2 k9), a small survivor bias on both sides' numbers.

## Post hoc, descriptive only (from `f8f_L_main.jsonl`; no band or verdict depends on these)
- At matched rungs where both maps persist, line36.8 and free differ in load by at most ~0.1 (e.g. Re2 k8: L 1.830 vs 1.727, n_seg 268 vs 256) and usually by a few percent either way.
- The d = -1 pairs are threshold effects of the 3-of-4 rule at the margin rung: R2 inf k4 free 2/4 vs line 4/4; Re2 inf k9 free 1/4 vs line 3/4; R2 sv0.5 k3 free 2/4 vs line 4/4. Over all six pairs at free's first failing rung, line36.8 had 12/24 persisting replicates and free 7/24. Direction consistent but not shown to be more than replicate noise.
- L at k* / ln R on line36.8: 0.92 (R 2), 0.89 (e), 0.91 (3), 0.97 (e^2): the populations fail close to the load identity's ceiling L = ln R.
- Clonal at k5: n_seg* 220 but n_mid* 40: without recombination most segregating sweeps sit at low frequency.

## Open
1. Which reading of F2#q1 enters the verdict field (MA-33, owner).
2. How Arm L's L-N combines with Arm S's soft-selection bands for the F2 / Gc 230-cap leg (lead, after `R4-F8f-S.md`).
3. Whether PL7's miss should qualify LOC and S61 counts (they were measured at 58-100% of Ncap).
4. Idea only, not proposed work: the dropped N 1e4 pair is the one N-scaling test Arm L had; CPU time is free (the reason given for 943e7e8).

## Looked wrong (for the review to rule on)
1. **Timeline annotation in `raw/f8f_L_chain.host`**: it says "finished: Arm L analyse 2026-12-11T15:01Z (builder, file mtime 10:01 -0500)". Main started at 10:24:58 -0500 and ran 5802 s; the collected files' mtimes are 17:01:40 UTC (12:01 -0500). The annotation should read 17:01Z / 12:01 -0500. The run itself is unaffected (an operator note on the audit's own record).
2. **Uneven gate treatment between arms**: Arm S's wall-cap overrun was resolved post hoc by lifting its cap (943e7e8, "CPU time on na-workhorse is free"), while Arm L's overrun was resolved by the registered drop of the N 1e4 pair. Both are within the registration's rules, but the result is that only Arm S tests N = 1e4.
3. **Docstring wording** (s5 MAP): "One rung = 20% of demand, below R1's 25% materiality yardstick". A rung is x1.25 (+25% going up, -20% going down), so one rung up is at, not below, R1's "> 25%" yardstick. No band changes: observed d <= 0.
4. **MAP L-N admits negative d**: the band treats "human map better than free" (d = -1 in three pairs) the same as "no difference". The registered band is exhaustive and was applied as written; it is noted so the claim comment does not describe L-N as "no difference" without the sign.
5. PL7 is defined over `minfrac` of every series with status != "below", including the clonal control and the sv0.5 series; whether the clonal control (whose N falls by design once load hits ln R) should count toward PL7 was not stated in the registration.
