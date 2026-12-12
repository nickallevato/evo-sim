# R4 F8f-b: reading-(b) Day-band control at N = 1e4 (the D-71 open item)

**Status:** run 2026-12-12 (D-72 inline run). **Review: pending (D-72).** No verdict value moves in this run.
**Registration:** `research/checks/f8fb_day_band_control.py`, 2552b50, committed and pushed before any run. The smoke (M 2000) was seen before the main run; it showed RC-D at small scale.
**Run:** builder, 6 workers, 36 tasks.
**Raw:** `raw/f8fb_day_band_control.{out,jsonl,json,host}` (md5s in `.host`). Engine: `f8f_m604_scale_load.py`, unchanged.

## Question
D-71 left F2 and Gc external at `contested` because readings (a) and (b) of "approximately 230 simultaneous sweeps" disagreed on whether a move was licensed:
- Under (a), n_mid, both bands were reached in-run.
- Under (b), n_seg (segregating sweeping loci), the critic band was observed on the 36.8 M line, but no cell had shown the Day band (R_int + 2 SE < 0.5 with n_seg in [230, 690]) at N = 1e4 (R4-F8f-S review K1; lead ruling D1).

This control asks whether that band is reachable at N = 1e4 on this engine.

## Results (registered analysis, as printed)
| Map | MU 8 | MU 12 | MU 16 | MU 24 |
|---|---|---|---|---|
| line0.5 | 0.629 (n_seg 226, out) | 0.550 (323) | **0.479** (395; R+2SE 0.488) | **0.372** (535; 0.396) |
| line0.25 | 0.517 (202, out) | **0.418** (274; 0.428) | **0.361** (361) | **0.295** (488) |
| line0.1 | 0.323 (179, out) | **0.283** (243; 0.318) | **0.218** (307) | **0.177** (405) |

Cells show R_int, with n_seg in brackets. **Bold** means the cell is inside the (b) window and R_int + 2 SE < 0.5 (the Day band).

| Prediction | Result | Score |
|---|---|---|
| P1 (RC-D): some window cell is in the (b) Day band | 9 cells | hit |
| P2: line0.5 reaches it | MU 16 (0.488) and MU 24 | hit (MU 16 is near the edge) |
| P3: R_int falls as the map shortens, at every MU | yes | hit |
| P4: every map has a cell in the window | yes | hit |

**Outcome: RC-D.** The reading-(b) Day band is reachable in-run at N = 1e4 on this engine, on maps of 0.5 M or less, as the reviewer's M 1000 reach suggested. MA-32 is now met for (b) at N = 1e4, by a registered control.

## What this means (as registered; not ruled)
- The Arm S reading-(b) result (S-C in all four families on the 36.8 M line, every window cell R_int − 2 SE ≥ 0.5) is now a test that **could have failed** under (b): the same engine, N and metric give the Day band on a short map.
- Move 2 (SUM-C under (b) → toward `contradicted` at scope), held comment-only by lead ruling D1 because MA-32 was not met in-run, now has the control D1 asked for: "A registered (b) control at N = 1e4 would reopen it."
- **Readings (a) and (b) then agree:** both license a move toward `contradicted` at the stated scope. D-71's "neither sets the field" only applies when the criteria disagree, so it no longer blocks a move on F2 and Gc.
- **The move is not made here.** It goes to a fresh combined review (D-40), then a lead ruling with its D-54 check. That is the most consequential item this run leaves for review.
- **Scope of any such move:**
  - soft selection, haploid genic;
  - N = 1e4 (M = 20000), s 0.003-0.03 and the exponential DFE, on one 36.8 M line;
  - reading (b)'s control is on 0.1-0.5 M maps;
  - nothing here is about human populations directly.

## Who this helps
- **Critics:** the reading-(b) result is no longer shielded by a missing control. Their result that per-locus throughput does not collapse near 230 segregating sweeps on a human-length map is now severe under both count readings at N = 1e4.
- **Day:**
  - Collapse below half the independent-sites throughput does happen at this load. It needs a map of 0.5 M or shorter, about 1/70 of the human map, so the mechanism he names is real and map-dependent.
  - The move would be "at scope", on one long line, not on 23 chromosomes with hotspots (untested; hotspots concentrate crossovers and leave long cold stretches, which cuts toward Day).
  - Reading (d) (count cap, CC-C) and Arm L's count support under (b) (via the cost of selection) are untouched.
- **Both / the audit's own errors:**
  - D1's hold lasted one day and was right to wait for the control, because the band could have proved unreachable.
  - P2's line0.5 MU16 cell sits 0.012 under the band edge.
  - The smoke was seen before the main run (disclosed above).

## Verdict moves
None in this run (review pending, D-72). For the reviewer: move 2 → proposed. With move 1, F2 and Gc external → toward `contradicted` (scoped as above), reading-dependent rows (a) and (b) both licensing; (d) low severity; Arm L's (b) count support recorded beside it.
