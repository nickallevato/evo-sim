# Plan: 15-hour unattended run (owner D-50), 2026-12-11 05:41 -> stop by 20:40 UTC

Rules: AGENTS.md; at most ~3 subagents at once; one agent at a time on shared files (claim files, ledgers,
QUEUE/RESULTS/REVIEW, argmap, parameters.yaml); every check: write-up -> one combined review (D-40) -> fix pass
-> integrate. Compute on builder / na-workhorse within limits. Push after each merge. At stop: nothing running
that the lead started except host runs with recorded collect commands; status summary + ROADMAP F update.

## Compute (collect when done; background watchers)
| Run | Host | Expected | Next |
|---|---|---|---|
| F8d M-126 | builder | done 05:30 | write-up |
| F8c M-105 | builder | ~06:45 | collect, write-up |
| L5-C1a M-301 (F1) | builder | ~08:00 | collect, write-up (lead ruling LC-R1..R5, 24b4e18) |
| F8a M-505/M-604 | na-workhorse | 11:30-15:00 | collect, write-up |
| spare slots | builder after 08:00 | - | F8a DFE-mean 0.003 sensitivity (pre-register first, as a separate post hoc-labelled script) if F8a's design allows; otherwise none |

## Agent work, in order
1. Write-ups (analyst, write-up-check): F8d, F8b (M-506, reachability stop), then F8c, L5-C1a, F8a as they land.
2. Combined review each (reviewer, review-correctness + both steelmen in one file), then fix pass (analyst).
3. Integration (operator, integrate-check), one check at a time; then regenerate math map views
   (math_trace --write, arg_map index/cards, math_tree_html, math_map_v2, people_pages, board panel).
4. Side tasks (Sonnet, disjoint files), between the above:
   a. Merge params-F5 into parameters.yaml (`verified: false`), and fidelity/slip ledger entries for the 4
      failed literature checks (pedigree 1.5e-8 bound, 60-100 per genome, Rimmer 2e-8, Day's Ara+1 "5x").
   b. Labels harvest for described.yaml: both sides, same effort, from held raw pages and quote files
      (e.g. Hilbert repost words on Day; Day's words on critics), verbatim with locators.
5. Last hour: ROADMAP F / REMAINING / compute-manifest update; one status note for the owner. No milestone
   post (close-batch needs a source refresh and criticality pass; owner call).
