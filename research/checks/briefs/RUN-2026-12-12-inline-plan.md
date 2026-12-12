# Inline autonomous run, 2026-12-12 (D-72): plan

Lead only, no subagents, about 8 hours. Started around 22:30 UTC. Exit-gap rows: X-SEVERE and X-TRACE.

## Rules this run keeps
- **Pre-register before running.** Each check script, with its predictions in the docstring, is committed and pushed before its main run (hard rule 5). Any change after that is a separate commit labelled post hoc.
- **Compute on builder** (D-69: at most 6 workers, about 7.8 GB). na-workhorse only if a job needs more RAM. The workstation does trivial work only: one process, under 500 MB, under a minute.
- **Reviews pending.** D-40 needs a fresh reviewer, which this run cannot provide. Every write-up carries "Review: pending (D-72)". Proposed moves are not ruled, and no claim-file value moves. Integration is record-only: a QUEUE line, a RESULTS paragraph, and a claim-file pointer reading "R4 X: see R4-X.md; review pending".
- **Both sides.** Each check names Day's and the critics' predictions and the bands each side could reach. Each write-up has a "Who this helps" section. Where a side cannot reach its band, the check says so (MA-32).
- **Commits:** explicit paths only, trailer `Gap: X-SEVERE` or `Gap: X-TRACE`. Push to origin research as work goes. Merge to master at the end, after the board.

## Order (cheap and certain first; runs fill the CPU while bookkeeping fills the wait)
| # | Item | Target claims | Host | Size |
|---|---|---|---|---|
| 1 | **A22**: B3 family base-rate control (L7's random-target method on the B3 grid) | B3 family reconstruction (ST-11) | builder (trivial) | S |
| 2 | **A19**: XT U-scaling rerun (fwdpy11 against numpy at four U values, same seeds) | XT harness discordance (ST-06); B1 rows | builder | S-M |
| 3 | **F8f-b**: reading-(b) Day-band control at N 1e4 (n_seg in [230, 690]) | F2, Gc (D-71 open item) | builder | M |
| 4 | **A21**: linked-site probe: neutral sites on the sweep map, plus a short-map positive control | G2c, B6c, F1b (ST-02, ST-05) | builder | M-L |
| 5 | **X-TRACE**: P6a link pass, then P6b variables pass. Inline, while 2-4 run | math map | local (edits) | M |
| 6 | **A20**: ancestral-pipeline probe (msprime controls; data part only if an open outgroup alignment is already held) | B6 (ST-03, ST-04) | builder | M |
| 7 | Close: the board patch (record-only), the run summary post, `REMAINING.md` counts, merge to master | — | local | S |

## Stop rules
- **A failed launch:** stop that item and record the traceback in its write-up. Move to the next item.
- **A design that cannot give each side a reachable band:** record why, do not run it, and move on.
- **8 hours elapsed:** finish the current commit, write the run summary and stop.

## Run summary (stopped by the owner, 2026-12-12 ~23:10 UTC: "Actually lets stop for the day. We are good. Wrap up")
All reviews are pending (D-72). No verdict value moved. Nothing has been integrated into the shared files yet (QUEUE, claims, argmap, board).

| Item | Commits | Result |
|---|---|---|
| A22 B3 base-rate control | 669e4ee, b836779 | P1-P5 hit; band DAY: the 32.3 match is not specific (at the 95th-percentile edge); the magnitude point survives (event counts are 9x short) |
| A19 XT U-scaling | dcbad38, 10c9008, e8b4f62 | the deficit is downstream of arrival; k/U = (1-e^-U)/U exactly (P2 hit; P1 and P3 miss, H-NULL) |
| A19b low-U | 1441e08, 172356a | k/U 0.994, 1.002 at U 0.01, 0.005: the equilibrium k = U replicates across tools |
| F8f-b reading-(b) control | 2552b50, f79e9ef | RC-D, P1-P4 hit: the (b) Day band is reachable at N 1e4 on maps <= 0.5 M. Move 2 is licensed, so (a) and (b) would agree on F2/Gc toward `contradicted` (scoped). **Not made; this is the top item for review.** |
| A20 ancestral pipe (B6) | 50338d7, 704a69f | registered band OTHER (my haploid/diploid convention error); EMPTY pipe gives 0.00% ILS against Scally's published 30%. The post hoc `--diploid` rerun was **killed by the lead's own `timeout 1500` (25 min) with no output** (empty `a20_ancestral_pipe_diploid.out` on na-workhorse): rerun it next session detached and without that limit |
| A21 linked sites (G2c/B6c) | c79cc0d | main **running on na-workhorse at stop** (15 tasks, 5 workers, ~3-4 h): collect `raw/a21_linked_sites.*`, then write `R4-A21.md` |
| F8g human-like map | a765119 | registered; smoke run on builder (G2 hit, G3/G4 miss at 1/10 scale, not scored); **main not launched** |
| X-TRACE P6a | 02f77a3 | 11 checks linked; unlinked computed checks 26 -> 15 |
| X-TRACE P6b | a9f5d37 | variables filled on 29 objects (gap 56 -> 27; 110 of 164 filled) |

**Next session:**
1. Collect A21; rerun A20 `--diploid` detached (no timeout); write both up.
2. Launch the F8g main on builder.
3. Run fresh combined reviews (D-40) of A22, A19/A19b, F8f-b, A20, A21 and F8g. F8f-b goes first, since it reopens F2/Gc.
4. Do a record-only integration, then the board.
