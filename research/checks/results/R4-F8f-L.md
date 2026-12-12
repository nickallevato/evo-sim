# R4 F8f Arm L / M-604: is there a hard-selection cap of ~230 simultaneous sweeps, and does the human map set it?

Status: write-up, 2026-12-11 (brief `research/checks/briefs/F8f-L-write-up.md`, 8138dbe; Gap: owner, D-52). Reviewed: `REVIEW-R4-F8f-L-combined.md` (5c8b4df; 0 BLOCKER, MAJOR K1 and D1). Fix pass 2026-12-11 (brief `F8f-L-fix-pass.md`, 4389ffb): see "Review resolution" at the end. No number changed; no verdict value changes in a fix pass. Addendum 2026-12-12: "Extension (N 1e4, post hoc, not blind)" at the end (unscored; no call or move changes). This file covers **Arm L only**. Arm S (soft selection at N = 1e4) is still running on na-workhorse (ETA ~07:30 UTC 2026-12-12) and gets its own write-up, `R4-F8f-S.md`; nothing here depends on it, and the lead combines the two arms' moves. No claim file, ledger, argmap or `objects.yaml` is edited here; everything under "Proposed" is a proposal for the lead and the review.

## Files
- Script and registration: `research/checks/f8f_m604_scale_load.py`, commit `c2a8853` (2026-12-11T08:13:28-07:00 = 15:13:28 UTC; the remote-tracking reflog records the push at 15:13:29 UTC). The host record (`raw/f8f_L_chain.host`) starts at 15:14:36 UTC with "commit c2a8853 (F8f registration); arm L". md5 of the script at c2a8853 = `0ce68724…`, equal to the host record. Two later commits change the script, both post hoc and neither touching an engine, band or prediction: `943e7e8` (16:30:07 UTC) changes Arm S's wall cap only (`WALL_MAX_H_ARM = {"S": 15.5, "L": WALL_MAX_H}`); `3e0079b` (17:16:31 UTC, after this write-up's first commit; not blind) lifts Arm L's gate cap `WALL_MAX_H_ARM["L"]` 5.0 -> 15.5 so that the dropped N 1e4 pair can run as an extension. Arm L's main run had started at 15:24:58 UTC with the c2a8853 file, so the current script's md5 is no longer the run's; the run is blind to both changes. Imported engines match the host record: `f8a_m505_m604.py` `a772c6d8…`, `wf_f2.py` `a5f41748…`, `wf.py` `fd3967f5…`, `h2_hard_selection_multilocus.py` `6c9f320f…`.
- Raw (`research/checks/results/raw/`, collected in `2909ac4`): `f8f_L_main.jsonl` (header plus 676 task lines, `6f9bb59f…`), `f8f_L_analysis.json` (`507f943d…`), `f8f_L_chain.out` (`ed95940b…`), `f8f_L_gate.json` (`6fd72696…`), `f8f_L_hostsmoke.jsonl` (`9735ae40…`), `f8f_L_analysis_hostsmoke.json` (`c38d9af4…`). All six match the md5s listed in `f8f_L_chain.host`. **Files of record: the six raw files as committed in `2909ac4`** (lead, K1 note in `raw/f8f_L_chain.host`); every scored number and locator in this write-up refers to them.
- Post hoc N 1e4 extension (3e0079b; not blind; **not part of any score**): it appends to the builder copy of `f8f_L_main.jsonl` and rewrites the analysis and gate files there, so on collection its outputs are saved as `f8f_L_ext_main.jsonl`, `f8f_L_ext_analysis.json`, `f8f_L_ext_gate.json` (log `f8f_L_ext.out`) and never overwrite the 2909ac4 files. Its MAP pair will be reported beside the drop-1 analysis, never merged into it. Both possible outcomes, stated before it runs (review ruling 2): if the N 1e4 pair gives d >= 2, the claim comment must say that a map effect appeared at N 1e4 (post hoc) and that L-N stands at N 1000 only; if it gives d <= 1, it adds a post hoc, non-scored observation that L-N also held at N 1e4 in one pair.
- Target object M-604; quotes as registered in s1 (F2#q1 = Q25, Q26, Z18167588 s6.1 para 60, F2#q2, AR-17b727, H2a#q1). Not re-grepped for this write-up; no number in a score comes from them except Day's s6.1 "100–200 loci" (N_D = 100 / 200), which is taken as registered.

## Run disclosures (resources and stages only)
- Host builder (8 vCPU, 7.8 GB), `uptime` load 0.00 at launch. Validations VS1, VS2 (max diff 2.2e-15) and VL0 all `true` in the hostsmoke and the main header. VL0 checks only the `regulation="K"`, supply `inf` branch against F8a's engine (both rows k = 0); the ceiling cull and the sv branch used by every scored series have no reference test. The review read both branches (`hard_cap_run` l.438-545) and found they do what s0 describes; that is a code reading, not a validation.
- Gate (`chain.out` l.66-67): drop level 0 = 718 tasks, 8.43 h projected wall on 6 procs > the 5.0 h cap, `fits False`; drop level 1 (registered order: "(1) the N 1e4 pair") = 676 tasks, 3.00 h, `fits True`, max RSS 240 MB. **The N = 1e4 pair (free and line36.8 at R = e^2, rungs 4-10, 42 tasks) did not run.** Its MAP pair is absent and its capacity rows print `None` (l.754, l.761). Arm L therefore makes **no statement about how the capacity or the count scales with N**; everything below is N = Ncap = 1000. The gate over-costed Arm L as its docstring warned (main 1.61 h against 3.00 h projected); at the same ratio drop level 0 would have taken about 4.5 h, under the 5.0 h cap (review K11, post hoc estimate). So the N 1e4 pair, the test closest to Day's human N, was lost to the gate's conservative cost rule, not to anything in either side's case.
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

So, on the registered grid, Day's 230 is reached in this metric only under reading (b) and only at the top of his own s_max range read multiplicatively (R = e^2); under (a), the quote's own words, the count at the hard-selection cap stays at 17-53% of 230. Reading (b) counts every demanded locus not yet fixed, including loci held at one or a few copies by the supply-inf re-seeding rule (a lost copy is re-seeded at once, so a demanded locus is "segregating" from demand to fixation); n_mid* / n_seg* at k* is 0.40-0.43 on line36.8 (clonal 0.18), so part of the 283 at R = e^2 is the Haldane demand queue, not visible sweeps (review C3).
**Post hoc (review D3; arithmetic on the printed table, not a registered quantity):** "R = e^2 only" is a grid statement. On a continuous R, scaling the line36.8 inf counts by ln R (n_seg* / ln R = 129-142 at the four R; equivalently the load identity n_seg = L / l with l = 0.0067-0.0069 and L / ln R = 0.89-0.97) puts n_seg* = 230 at ln R of about 1.6-1.8. Under reading (i) that is s_max ≈ 1.6-1.8, **inside Day's stated 1.0-2.0**; under (ii) it needs R ≈ 5-6 (s_max ≈ 4-5), outside. Under (a), n_mid* / ln R = 51-61, so 230 needs ln R ≈ 3.8-4.5 (the review's ~3.6 is the load L at that count), outside Day's range under either reading.
Under Day's own s6.1 arithmetic (100-200, not 230) the counts agree within 0.74-1.42x at all four R (S61, a low-severity agreement, see below).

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
| PL6 | audit | k*(sv0.5) <= k*(inf), both maps, R 2 and e^2 | free R2 2 <= 3, free e^2 8 <= 8, line R2 3 <= 4, line e^2 8 <= 9 | **hit** (one equality; **low severity: built into the sv bookkeeping**, since waiting loci charge exp(-s) to every individual and lost copies return to waiting, so finite supply can only add load; review K4) |
| PL7 | audit | every persisting replicate at k* has mean N / Ncap >= 0.95 | 2 of 13 series meet it (free Re2 inf 1.000, free R2 sv0.5 1.000); free Re2 sv0.5 0.949; the rest 0.576-0.941 (clonal 0.576, line36.8 Re2 0.816) | **miss** |

Tally, per prediction with its label (review D5): DAY-L miss (audit's construction from a quote that says nothing about hard selection); DAY-61 hit (low severity, H6-C unreachable); CRIT-L hit (low severity; relay plus concession, ratio near-guaranteed); audit PL1-PL6 hit (PL6 built in), PL7 miss. The predictions scored here are the audit's construction from each side's position; a Day prediction not taken from a Day quote is labelled as such, and a tally does not count checks where a side's band was unreachable (MA-32). By that rule DAY-61's hit (H6-C unreachable) is an agreement, not a severe test, and CRIT-L's hit is near-guaranteed by construction on its ratio clause; neither tally should be read as one side "winning" Arm L. My scoring agrees with the script's on every line and with the brief's summary.

## Reachability as observed (MA-32) and the clonal control
- **MAP, Day band (L-I):** reachable *in the metric*: removing recombination (clonal) drops capacity by 3 rungs (lam* 0.238 -> 0.122, a 49% fall in sustainable demand), above L-I's 2-rung bar. At equal demand the clonal population carries ~2.9x the load of free recombination (rung 0: L 0.890 vs 0.309; post hoc, from the jsonl) and from rung 4 its load sits pinned at ~1.97-1.98 = ln R while its N falls (mean N / Ncap 0.75 -> 0.54): it absorbs further demand by shrinking. So the metric can show a map effect of Day's size; the human-length map simply does not produce one. Whether any human-like map *could* reach L-I was not shown (reach `L_map` before the run already gave line36.8 = free).
- **MAP, critic band (L-N):** reached (observed).
- **LOC:** C-below and C-in both observed under (a); under (b) only C-in occurred; C-above and C-cens did not occur.
- **S61:** only H6-D was reachable (s5). Observed rho 0.74-1.42, close to the registration's forecast (1.2-1.3 under (i), 0.7-0.9 under (ii)) but slightly above both ranges at R = e^2 (1.42) and R = 2 (0.95), because the observed load per segregating locus l = L / n_seg* on line36.8 is 0.0067-0.0069, below the 0.0075-0.0086 the registration took from F8a and the reach runs (post hoc). Far from 1/3 and 3 either way.

## Weak-test caveat on L-N (as the registration flagged it)
L-N was the audit's own prediction (PL1) and s6 calls the L-N move "Low severity (PL1 predicts it)". The reasons it is a weak test of the active-zone mechanism, stated so neither side over-reads it:
1. The pre-run reach run `L_map` (s4b) already showed line36.8 matching free at lam 0.20-0.30 (L 1.18 vs 1.19; 1.72 vs 1.80). The outcome was therefore previewed before registration, exactly as S61's H6-D was (reach `L_loc`, rho about 0.8-1.1), and the audit predicted both (PL1, PL5). The practical severity of L-N is about that of H6-D (review D1); the registration's only reason for treating them differently is that L-I was reachable *in the metric* (clonal) while H6-C was unreachable by arithmetic, and L-I was never shown reachable for a human-length map.
2. On a 36.8 M line most pairs of loci are effectively unlinked, so the human map is expected to behave like free recombination for most pairs; the clonal control shows the metric is sensitive, not that a human map could be.
3. The ladder is coarse: one rung is x1.25 in demand (+25% up, -20% down; the registration's "20%" is the downward step, and +25% is not "> 25%" under R1, so one rung is still not material: review ruling 3). d <= 1 in every pair would have allowed a Day-direction effect of up to one rung. No pair shows d >= 1 and the six pairs average d = -0.5; per pair, the resolution is about one rung, since replicate noise at the margin rung is itself one rung (three pairs gave d = -1, a direction neither side predicted; review K3).
4. Scope: Haldane demand model with infinite re-seeding (supply inf) or sv 0.5, ceiling regulation, s = 0.01, haploid genic, N = 1000 only (the N 1e4 pair was dropped), one line map with 22 junctions. Finite supply here means delay plus a Haldane charge on waiting loci (exp(-s) per waiting locus on every individual), not a supply limit in the critics' sense (review K4).

## Proposed (only what s6 licenses; the lead and the review rule)
Registered mirror moves (MA-31), stated for both sides in the same form: L-I -> toward `supported` for the 230-cap leg's mechanism under hard selection; L-N -> toward `contradicted` for that mechanism; L-X / L-U -> no move. LOC and S61 -> no move for either side, comment only.

**Held (lead ruling on D1, applied symmetrically):** neither Arm L outcome moves F2 / Gc on its own. The L-N move below is licensed by s6 at low severity but is **held, not proposed for integration**, until Arm S is written up; the F2 / Gc decision is taken once for F8f as a whole. S61's H6-D likewise gets its comment and no move.

1. **MAP L-N -> toward `contradicted` (licensed by s6, low severity; held) for the 230-cap leg's mechanism under hard selection, read as the audit's hard-selection linkage reading of the active-zone mechanism (linkage on the human map lowering the sustainable sweep load), at scope**: Haldane demand model, hard selection with ceiling regulation, demand imposed and unmet demand kills; s = 0.01, haploid genic; supply inf or sv 0.5; one 36.8 M line with 22 junctions; N = 1000; R in Day's s_max range under readings (i) and (ii); k* = N >= 20 throughout 3000 + 3000 generations in at least 3 of 4 replicates, i.e. finite-horizon survival, not long-run sustainability (review K5). Low severity (PL1 predicted it). **The L-N outcome was previewed by reach `L_map` before registration, so its severity is comparable to S61's; the registration licenses the move only because L-I was reachable in the metric (clonal), not for a human-length map** (review D1). Arm L measures capacity (load at the largest sustainable demand), not throughput interference (see "What this does and does not settle"). It concerns the mechanism, not the number, and leaves the soft-selection question to Arm S. The claim's current value (`contested`, reading-dependent) and which reading enters the field are the lead's to combine with Arm S; the RD order is the open owner question MA-33.
   - **R1 materiality:** the result moves no Day number by itself. The map effect observed is 0 or -1 rung: the human map's capacity equals or exceeds free recombination's (d = 0 or -1), not "no difference" (review ruling 4); no pair shows d >= 1 and the six pairs average d = -0.5, with a per-pair resolution of about one rung (+25%, not "> 25%" under R1), so the "active zone lowers the hard cap" leg has no material support here. The count Day states (230) is not what this move is about: under (b) the count at the cap is within 25% of 230 only at R = e^2 (283, +23%) and off by 36-59% at the other three R; under (a) it is off by 47-83% at every R. Because R is unsourced, that difference licenses no move (s6: LOC is comment only).
2. **LOC (comment only, symmetric, as s6 registers):** C-in under (b) at all R and under (a) at R = e^2 credits Day's order of magnitude *via the cost of selection* (branch H), not via the active zone; (b) counts every demanded locus not yet fixed, including loci held at low copy number by re-seeding (review C3). C-below under (a) at R = 2, e, 3 and the count moving with R (ratio ~3) credit the critics' "no fixed 230".
3. **S61 (comment only, no move):** "Day's s6.1 arithmetic (100-200 loci at s_max 1-2, s = 0.01) agrees within 3x with the hard-selection load identity, a low-severity agreement" (rho 0.74-1.42; previewed by reach `L_loc` before registration, as L-N was). Branch H; the lead maps it.

**Draft claim-comment text (F2 / Gc, for the lead; not applied here):**
> R4 F8f Arm L (hard selection, N 1000, Haldane demand model; files of record 2909ac4): the human 36.8 M map's sustainable-demand capacity equals or exceeds free recombination's in all six pairs (d = 0 or -1; MAP L-N), so under the audit's hard-selection linkage reading of the active-zone mechanism, linkage on the human map adds no cap beyond the cost of selection. s6 licenses a move toward `contradicted` for that mechanism at low severity, but the outcome was previewed by a reach run before registration, comparable to the S61 agreement, which gets no move; this result alone would not move the field, and the move is held until Arm S is written up and the F2 / Gc decision is taken once for F8f. Arm L tests capacity (load), not throughput interference. Day's s6.1 arithmetic (100-200 loci) agrees within 3x with the load identity (H6-D, low severity, comment only). Count at the cap: 39-121 under (a), 95-283 under (b); post hoc, 230 under (b) sits at s_max ≈ 1.6-1.8 under reading (i), inside Day's range.

## Readings (RD) used
Readings (a)-(d) of F2#q1 and (i)/(ii) of s_max are all reported above; the registration fixes no order (MA-33). Under every reading the MAP band is the same (L-N); the readings differ only in the LOC comment: (a) C-below at three of four R, (b) C-in at all four, (c) untestable, (d) no fixed count. Under the RD rule the field would take the reading under which F2#q1 is most defensible; that choice is not made here.

## What this does and does not settle
- Settles, at scope: under hard selection in the Haldane demand model, a sustainable-demand cap exists and binds (every series fails within the ladder, status `in`); its size is set by ln R (the cost of selection), and the human-length map neither lowers it nor sets its count. The count at the cap is O(10^2), and the segregating count reaches Day's 230 only at R = e^2.
- **What Arm L tests: capacity (load), not throughput interference.** In the Haldane demand model a demanded locus closes only by fixing, so throughput equals demand until the population fails: fixations per generation over demand at k* is 0.94-1.02 in all 13 series, both supply modes (review recompute). The MAP band therefore asks whether the human map raises the *load* of a given demand enough to lower the sustainable demand; it cannot see a Hill-Robertson-type fall in per-locus throughput (reading (c), untestable here). The ceiling regulation fixes N only while R x wbar >= 1: realised N at k* is 0.58-1.00 of Ncap. VL0 validates only the K branch.
- Does not settle: throughput interference under hard selection (not measurable in this engine); anything about N-scaling (N 1e4 not run in the scored run; the post hoc extension is not part of any score); soft selection (Arm S, pending); diploid, dominance, epistasis, finite supply beyond sv 0.5, DFEs; which reading of F2#q1 is Day's; whether R is in Day's range in humans (R is unsourced).

## Who this helps
**Day side**
- A hard-selection capacity cap is real in this model and is reached at every R tested: the population cannot sustain more than ~0.06-0.30 new sweeps per generation at N 1000 and dies above it. That is the cost-of-selection limit Day's s6.1 invokes (conceded by the critics under hard selection, H2a#q1; in the Haldane demand model, where demand is imposed and unmet demand kills; review C1).
- The count at the cap is the right order of magnitude for Day's numbers: segregating sweeps 95-283 (within 3x of 230 at every R, and 283 inside Q26's "200–300" at R = e^2; (b) counts every demanded locus not yet fixed, including loci held at low copy number by re-seeding, review C3), and within 0.74-1.42x of s6.1's "100–200" under both of the audit's s_max readings. This is low-severity (the critic-side band of S61 was unreachable), but it is an agreement and is recorded as one.
- Post hoc (review D3): under (b) with reading (i), the load identity puts 230 at s_max ≈ 1.6-1.8, inside Day's stated range of 1.0-2.0; under (ii) and under (a) it lies outside. "Reached only at R = e^2" is a statement about the grid, not about Day's range.

**Critic side**
- Under the audit's hard-selection linkage reading of the active-zone mechanism F2#q1 names (linkage on the human map lowering the sustainable sweep load; the reading is the audit's, review D2), the human map adds no cap beyond the cost of selection: the human map's capacity equals or exceeds free recombination's in all six pairs (MAP L-N). This matches AR-17b727's relayed point that recombination matters, and H2a#q1's concession that the cost applies under hard selection only: the cap found here is that cost.
- There is no fixed 230: the count at the cap tracks ln R (ratio ~3 between R = e^2 and R = 2), and under reading (a), the quote's own words, it is 39-121, below 230 at every R and below the 3x window at three of four. Against the critics at this scope (review Part 3): under (b) the count is 95-283, within 3x of 230 at every R, and the hard cap exists and binds at every R; a critic who denies any cap of order 10^2 concurrent sweeps under hard selection loses here.
- Day's 230 is reached on the grid only under reading (b) at R = e^2, an R the audit chose to represent s_max = 2 under one of two mappings; Day gives no R. (Post hoc, D3: on a continuous R it sits inside his range under (b) with reading (i).)
- Post hoc (review C4, K7): load per unit demand at k*, L / lam*, is 6.5-7.3 on the line36.8 and free series against ln Ncap = ln 1000 = 6.9. The cap measured is Haldane's cost per substitution times demand, to within about 6%: branch H, with nothing left over for an active zone at this scope.

**Both / the audit's own errors**
- Recombination lifts the hard cap about 2x in demand (clonal vs free, ctrl d = 3); the human map gets the full benefit at N 1000. This is the audit's control on a non-human map; it fits Day's emphasis on linkage as a constraint and equally the relayed critic point that "recombination does accelerate the rate of beneficial mutations" (AR-17b727). (Moved here from the Day list, review C2.)
- **Registration overclaim (engine):** s5 heads MAP "the F2#q1 mechanism under hard selection", but the engine measures capacity (load), not throughput interference, since throughput equals demand at k* (0.94-1.02); s0 says this, the MAP heading does not. The first version of this write-up also said "Arm L's engine is valid" on VL0, which validates only the K branch; the ceiling and sv branches have no reference test (review, Part 1). Corrected above.
- **Severity asymmetry (D1):** the registration gives the previewed critic-favourable outcome (L-N) a move and the equally previewed Day-favourable one (H6-D) none. Its stated reason (L-I reachable in the metric, H6-C not) is real but does not make the tests' practical severity differ; resolved by holding the L-N move (Proposed).
- **Comment timestamps (K8):** 943e7e8's comment says 16:35 UTC (commit 16:30:07Z); 3e0079b's says "~18:00 UTC" (commit 17:16:31Z), and leaves the 943e7e8 comment "Arm L is unchanged" above a dict that now lifts L. Errors in the audit's own record only.
- **PL7 missed**: the design aimed at a fixed realised N (ceiling regulation), but at the capacity rung most persisting replicates spent time below the ceiling (minfrac below 0.95 in 11 of 13 series, 0.576-0.949). F8a's C-2 problem (N 72-303) is much reduced, not removed: k* measures survival with N >= 20, and counts at k* are averages over populations at 58-100% of Ncap. This affects both sides' numbers equally.
- The **N 1e4 pair was dropped** by the registered gate rule, so Arm L says nothing about scaling with N; Arm S's cap was lifted post hoc for the same kind of overrun (943e7e8) while Arm L's was not until 3e0079b, which allows a post hoc, non-blind, unscored extension (see Files and Looked wrong).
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
3. ~~Whether PL7's miss should qualify LOC and S61 counts~~ Answered by the review (K7, post hoc): not materially. L / lam* at k* is 6.5-7.3, close to ln Ncap = 6.9; the count at the cap follows n_seg ~ ln R / l and l depends on N only through ln N, so a 20% shortfall in N changes ln N by about 3%.
4. The dropped N 1e4 pair ran as a post hoc, unscored extension (3e0079b; outputs `f8f_L_ext_*`); written up in "Extension (N 1e4, post hoc, not blind)" below.

## Looked wrong (for the review to rule on; rulings in the review's "Rulings on 'Looked wrong' 1-5")
Rulings in brief: 1 confirmed (the lead corrected the host record, 17:16Z); 2 Arm L followed s7 as written, the deviation was Arm S's, acceptable as labelled post hoc; 3 one rung up is +25%, not "> 25%", so not material, wording fixed in the claim comment only; 4 the claim comment says "equals or exceeds"; 5 PL7 covers clonal as registered, and the miss stands either way (10 of the other 12 series miss).
1. **Timeline annotation in `raw/f8f_L_chain.host`**: it says "finished: Arm L analyse 2026-12-11T15:01Z (builder, file mtime 10:01 -0500)". Main started at 10:24:58 -0500 and ran 5802 s; the collected files' mtimes are 17:01:40 UTC (12:01 -0500). The annotation should read 17:01Z / 12:01 -0500. The run itself is unaffected (an operator note on the audit's own record).
2. **Uneven gate treatment between arms**: Arm S's wall-cap overrun was resolved post hoc by lifting its cap (943e7e8, "CPU time on na-workhorse is free"), while Arm L's overrun was resolved by the registered drop of the N 1e4 pair. Both are within the registration's rules, but the result is that only Arm S tests N = 1e4.
3. **Docstring wording** (s5 MAP): "One rung = 20% of demand, below R1's 25% materiality yardstick". A rung is x1.25 (+25% going up, -20% going down), so one rung up is at, not below, R1's "> 25%" yardstick. No band changes: observed d <= 0.
4. **MAP L-N admits negative d**: the band treats "human map better than free" (d = -1 in three pairs) the same as "no difference". The registered band is exhaustive and was applied as written; it is noted so the claim comment does not describe L-N as "no difference" without the sign.
5. PL7 is defined over `minfrac` of every series with status != "below", including the clonal control and the sv0.5 series; whether the clonal control (whose N falls by design once load hits ln R) should count toward PL7 was not stated in the registration.

## Review resolution (fix pass, 2026-12-11)
Review `REVIEW-R4-F8f-L-combined.md` (5c8b4df); brief `F8f-L-fix-pass.md` (4389ffb) with the lead's rulings. No post hoc script was needed: every new figure is arithmetic on the printed table or a number the review recomputed from the 2909ac4 raw files, and each is labelled post hoc where it appears. No registered wording, band, score or verdict value changed.

| id | severity | resolution | what changed |
|---|---|---|---|
| K1 | MAJOR | accepted; handled by the lead (K1 note in `raw/f8f_L_chain.host`) | Files: raw files of record are those committed in 2909ac4; the extension (3e0079b, post hoc, not blind) saves `f8f_L_ext_*`, is reported beside the drop-1 analysis and is part of no score; both possible outcomes stated in advance (ruling 2) |
| D1 | MAJOR | accepted, applied symmetrically (lead ruling) | Caveat 1 and Proposed 1 say L-N was previewed by `L_map`, so its severity is comparable to S61's, and the move is licensed only because L-I was reachable in the metric (clonal), not for a human-length map. The L-N move is **held**, not proposed for integration, until Arm S is written up; F2 / Gc is decided once for F8f. H6-D gets its comment and no move. Draft claim-comment text added. Recorded under the audit's own errors |
| K2 | MINOR | accepted | Files: 3e0079b added (17:16:31Z, gate cap only, no band, prediction or engine change) |
| K3 | MINOR | accepted | Caveat 3 and R1 paragraph: "no pair shows d >= 1 and the six pairs average d = -0.5; per pair, the resolution is about one rung" |
| K4 | MINOR | accepted | PL6 marked low severity (built into the sv bookkeeping); caveat 4 adds "finite supply = delay plus Haldane charge on waiting loci" |
| K5 | MINOR | accepted | Proposed 1 scope adds the persistence definition (finite-horizon survival, N >= 20 over 3000 + 3000 gens, 3 of 4), supply, haploid genic, one 36.8 M line with 22 junctions |
| D2 | MINOR | accepted | Proposed 1 and "Who this helps (critics)" now say "the audit's hard-selection linkage reading of the active-zone mechanism" |
| D3 | MINOR | accepted, with a refinement | Count section and "Who this helps (Day)": post hoc, 230 under (b) sits at s_max ≈ 1.6-1.8 under reading (i), inside Day's 1.0-2.0; outside under (ii) and (a). The review's 1.55-1.58 assumes L = ln R at the cap; with the observed L / ln R = 0.89-0.97 (or scaling n_seg* by ln R directly) it is 1.6-1.8. Under (a) the needed ln R is 3.8-4.5 (the review's ~3.6 is the load L). Neither refinement changes the review's conclusion |
| C1 | MINOR | accepted | First Day credit adds the critics' concession (H2a#q1) and the demand-model qualifier |
| C2 | MINOR | accepted | Clonal credit moved from Day to "Both", reworded as the review gives, with AR-17b727 cited |
| C3 | MINOR | accepted | (b) caveat added in the count section, LOC proposal and "Who this helps (Day)". n_mid* / n_seg* on line36.8 at k* is 0.40-0.43 (the review's 0.41-0.43; R = e gives 51.3 / 129.4 = 0.396) |
| K6 | locator | accepted | `chain.out` l.753 -> l.754, l.760 -> l.761 |
| K7 | NOTE | applied | Open 3 answered (post hoc) |
| K8 | NOTE | applied | Under the audit's own errors |
| K11, D4 | NOTE | applied | Run disclosures: the N 1e4 pair was lost to the gate's conservative cost rule |
| D5 | NOTE | applied | Tally given per prediction with its label |
| C4 | NOTE | applied | "Who this helps (critics)": L / lam* 6.5-7.3 vs ln 1000 = 6.9 (post hoc) |
| K9, K10, C5 | NOTE | no change needed | — |
| Engine finding (Part 1) | — | applied (lead ruling) | "What this does and does not settle": Arm L tests capacity (load), not throughput interference (throughput / demand 0.94-1.02 in all 13 series; realised N 0.58-1.00 of Ncap; VL0 tests only the K branch). The registration's MAP heading and this write-up's first "engine is valid" sentence claimed more: recorded under the audit's own errors |

Credit corrections both ways: toward the critics, C1 (a Day credit is a critic concession), C2 (clonal credit moved to Both) and C3 ((b) includes the re-seeded queue); toward Day, D1 (L-N held, severity comparable to H6-D), D2 (the mechanism is the audit's reading, not Day's words) and D3 (230 inside Day's s_max range under (b)/(i)), plus the review's finding against the critics' "no fixed 230" at this scope.

## Extension (N 1e4, post hoc, not blind)
Addendum 2026-12-12 (brief `research/checks/briefs/F8f-L-ext-write-up.md`, d1c5778; lead ruling D-70). **Post hoc and not blind**: the script change that let it run (3e0079b, gate cap for Arm L 5.0 -> 15.5 h) was committed after Arm L's N 1000 results had been seen. **Nothing in this section is scored, changes a registered call, or licenses a verdict move.** The files of record for Arm L stay the 2909ac4 files; every section above is unchanged.

**Provenance.** Outputs `raw/f8f_L_ext_main.jsonl`, `f8f_L_ext_analysis.json`, `f8f_L_ext_gate.json`, `f8f_L_ext.out`, `f8f_L_ext.host` (collected in d17374e); md5s recomputed here match `f8f_L_ext.host`. Host builder; gate drop level 0, 718 tasks, 8.43 h projected on 6 procs, `fits True` under the lifted cap; main ran the 42 N 1e4 tasks only (676 done tasks skipped), started 2026-12-11T13:37:07-0500, finished in 17930 s (4.98 h), ext-exit 0. Validations VS1, VS2 (max diff 2.2e-15), VL0 `true`. Checks (one local process, 15 MB, < 1 s; scratch, not committed): the first 677 lines of `f8f_L_ext_main.jsonl` are byte-identical to the 2909ac4 `f8f_L_main.jsonl` (`cmp`), followed by a second header (`ntasks 42`, `drop_level 0`) and 42 task lines; a key-by-key comparison of `f8f_L_ext_analysis.json` with `f8f_L_analysis.json` finds exactly three differences: the two N 1e4 capacity entries (`null` -> values) and the added MAP pair `N10000|Re2|inf`. LOC, S61, the clonal control, every N 1000 capacity and the `predictions` block are identical. I recomputed both N 1e4 capacities from the jsonl with the registered rule (>= 2 of 3 replicates at N 1e4; s1 l.102) and they agree with the printout.

**Results (as printed, `f8f_L_ext.out`; N = Ncap = 1e4, R = e^2, supply inf, rungs 4-10, 3 reps, burn 4000 + T 3000):**

| series | k* | lam* | n_mid* | n_seg* | L at k* | minfrac | same series at N 1000 (registered) |
|---|---|---|---|---|---|---|---|
| free N1e4 | 8 | 0.2384 | 100.3 | 302.0 | 1.880 | 0.724 | k* 8, n_mid* 100.3, n_seg* 255.6, L 1.727 |
| line36.8 N1e4 | 7 | 0.1907 | 87.9 | 295.7 | 1.818 | 0.899 | k* 9, n_mid* 121.0, n_seg* 283.5, L 1.933 |

Persisting replicates per rung (recomputed from the jsonl; all three persist at k4-k6 on both maps):

| rung | k7 | k8 | k9 | k10 |
|---|---|---|---|---|
| free | 2/3 | 3/3 | 1/3 | 0/3 |
| line36.8 | 3/3 | **1/3** | 1/3 | 0/3 |

**Bands.** MAP pair `N10000|Re2|inf`: d = 8 - 7 = **+1**, testable. All seven pairs: -1, 0, 0, -1, -1, 0, **+1**; d <= 1 in every pair, so **MAP stays L-N**. L-I needed d >= 2 in two pairs or d >= 3 in one (s5); not met. The seven pairs average d = -0.29 (six N 1000 pairs: -0.5). LOC and S61 are defined on the N 1000 series only and are unchanged; ctrl d stays 3.

**Predictions, registered vs extension** (the script's `PREDICTIONS` line is identical in both):

| id | registered (2909ac4) | with the N 1e4 pair (post hoc) | changed? |
|---|---|---|---|
| PL1 (MAP L-N) | hit | hit (d = +1 <= 1) | no |
| PL2-PL5 | hit | hit (N 1000 only) | no |
| PL6 | hit | hit (N 1e4 has no sv series) | no |
| PL7 | miss (2 of 13 series >= 0.95) | miss (2 of 15; the N 1e4 series add 0.724 and 0.899) | no; two more series below 0.95 |
| DAY-L | miss | miss (still L-N) | no |
| DAY-61 | hit | hit (S61 uses N 1000 counts; N 1e4 does not enter it) | no |
| CRIT-L | hit | hit (L-N; ratio clause on N 1000, 3.09) | no |
| CRIT-61 | no prediction | no prediction | — |

**Does the N 1e4 pair change the L-N band or DAY-61?** No to both. The outcome rule stated before the extension ran (review ruling 2, Files above) applies in its "d <= 1" branch: *a post hoc, non-scored observation that L-N also held at N 1e4 in one pair.* That sentence must carry the sign: the N 1e4 pair is the **only pair in Day's direction** (the human map's capacity one rung below free recombination's), not "no difference".

**How much the +1 weighs (both directions stated).** One rung is x1.25 in demand (+25%, not "> 25%" under R1; ruling 3), so the effect is not material by itself. The +1 is decided by a single rung, k8, where line36.8 kept 1 of 3 replicates and free 3 of 3; free itself passed k7 with 2 of 3 and both maps kept 1 of 3 at k9. Over k7-k9, line36.8 kept 5 of 9 replicates and free 6 of 9. With 3 replicates and a 2-of-3 rule the per-pair resolution is about one rung, as at N 1000 (caveat 3), where three pairs went one rung the other way on the same kind of margin.

**Post hoc, descriptive only (from `f8f_L_ext_main.jsonl`; no band or verdict depends on these):**
- At matched demand the human map carries slightly more load than free at N 1e4: L at k4 0.948 vs 0.933 (+2%), k5 1.259 vs 1.177 (+7%), k6 1.516 vs 1.453 (+4%), k7 1.818 vs 1.814 (0%). At N 1000 the same comparison went either way by a few percent (k8 +6%, k6 0%).
- Capacity in demand does not rise with N; it held (free, k* 8) or fell two rungs (line36.8, lam* 0.298 -> 0.191, -36%). At k*, L / lam* is 7.9 (free) and 9.5 (line36.8) against ln 1e4 = 9.2 (N 1000: 6.5-7.3 against ln 1000 = 6.9). Haldane's cost per substitution grows like ln N, so a fall of about 1.3 rungs is what the cost of selection alone predicts; line36.8 fell 2, free 0. The two maps' movements straddle that figure, so the pair cannot separate a linkage effect from replicate noise.
- Counts at matched demand rise with N: at k7, n_seg 213 -> 296 (line36.8) and 210 -> 293 (free), +39% for 10x N (ln 1e4 / ln 1e3 = 1.33); n_mid 82 -> 88 and 81 -> 81. At k*, n_seg* = 296-302 (1.29-1.31 x 230; line36.8 inside Q26's "200–300", free just above it) and n_mid* = 88-100 (0.38-0.44 x 230).
- At k* the free N 1e4 series survived while shrinking (minfrac 0.724, mean N / Ncap 0.77 at k8); persistence is N >= 20, which is 0.2% of Ncap at N 1e4 against 2% at N 1000.

**Who this helps (extension only)**
*Day side*
- The one pair run at the largest N in the grid, the closest to Day's case, is the only pair that points his way: the human map sustains one rung (20%) less demand than free recombination, and at matched demand it carries 2-7% more load at k4-k6. That is the direction of an active-zone linkage cost, recorded as such.
- Under hard selection the cap does not relax with N: the human map's sustainable demand fell 36% from N 1000 to N 1e4, and the segregating count at matched demand rose 39%. Under reading (b) the count at the cap is 296-302 at R = e^2, at Q26's "200–300", so Day's order of magnitude does not shrink as N grows toward his case.

*Critic side*
- L-N holds across all seven pairs. The +1 is below the registered L-I bar (d >= 2 in two pairs or d >= 3 in one), rests on one rung with 1 of 3 vs 3 of 3 replicates, is no larger than the -1 pairs at N 1000, and is not material under R1. The seven pairs average d = -0.29.
- Under reading (a), the quote's own words, the count at the cap at N 1e4 is 88-100, below 230 (0.38-0.44x), as at N 1000.
- The N-scaling seen (demand capacity flat or falling, counts rising roughly like ln N) is what the cost of selection alone predicts (branch H). Nothing in the pair needs an active zone to explain it.

*Both / the audit's own errors*
- **The K11 / D4 estimate was wrong.** The Run disclosures above say drop level 0 "would have taken about 4.5 h, under the 5.0 h cap" and that the N 1e4 pair "was lost to the gate's conservative cost rule". The extension alone took 4.98 h wall (29.3 CPU-h, against the registration's ~22 CPU-h guess). With the N 1000 tasks' 9.7 CPU-h, the full grid is 38.9 CPU-h, or at least 6.5 h on 6 procs, over the 5.0 h cap. The gate's drop was correct as registered. That sentence above is left as written (files-of-record write-up) and corrected here.
- **Not blind, and one pair.** The run followed a cap lift made after the N 1000 results were seen. Its single pair has 3 replicates and a looser persistence rule than N 1000 (2 of 3 = 67% vs 3 of 4 = 75%). Both outcome branches were stated before it ran, which limits but does not remove the post hoc problem.
- PL7's miss widens (2 of 15 series reach 0.95), which affects both sides' counts equally.
- The brief and `f8f_L_ext.host` give the cap-lift commit as "3e3ab0f". No such commit exists; the script's history shows 3e0079b (Files above). This is a typo in the audit's record only.

**What it cannot do.** The extension cannot license any move on its own. It is post hoc and not blind, it is one pair, and its d sits within one rung of noise. Under the D1 ruling the L-N move stays held. The F2 / Gc decision is taken once for F8f, after Arm S is written up, and this pair enters that decision only as the observation above. No verdict field, claim file or ledger is edited here.

**Draft claim-comment addition (for the lead; not applied):**
> Post hoc, not blind, unscored (F8f Arm L extension, `f8f_L_ext_*`, d17374e): at N 1e4, R = e^2, the pair gave d = +1 (free k* 8, line36.8 k* 7). L-N also held at N 1e4 in this one pair, the only pair of seven in Day's direction: one rung (+25% demand, not material under R1), decided by 1 of 3 vs 3 of 3 replicates at one rung. Count at the cap at N 1e4: n_seg* 296-302, n_mid* 88-100.

**Open (extension)**
1. Whether the Day-direction sign at N 1e4 is a trend with N or noise. One pair with 3 replicates cannot tell. Idea only: more replicates or a third N, which would need its own registration.

**Looked wrong (extension)**
1. The commit hash "3e3ab0f" in the brief and the ext host record; the script commit is 3e0079b.
2. The Run disclosures' K11 / D4 sentence ("about 4.5 h, under the 5.0 h cap"; "conservative cost rule") is contradicted by the extension's own timing (see the audit's own errors above).
3. The persistence rule differs by N (2 of 3 vs 3 of 4; N >= 20 is 0.2% vs 2% of Ncap). This was registered, but it makes N 1e4 rungs easier to pass, which weighs on both maps alike.
