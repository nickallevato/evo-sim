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
