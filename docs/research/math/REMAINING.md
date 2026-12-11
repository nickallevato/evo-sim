# What is left: the map (2026-12-10)

Mapped, not done. Counts are measured from the files of record at `cf9e0b0` by `math_map.py` and `math_trace.py`. Update this file whenever a phase finishes. The 2026-10-31 version is in git (`git log -- docs/research/math/REMAINING.md`).

## Where we are (measured)
| Measure | 10-31 | 11-26 | 12-10 |
|---|---|---|---|
| Hierarchy nodes | 234 | 234 | 234 |
| Nodes mapped to at least one object | partial | 234 | 234 |
| Math objects | 42 (branch A) | 138 | 160 |
| Objects resolved / blocked / open | — | 120 / 18 / 0 | 137 / 18 / **5** |
| Records (`.py` + `.json`, sha256 ok) | — | 104 | 121 |
| Objects with `variables:` filled | — | 0 | **0** |
| Objects with an object-level computed-check link | — | — | **14** (52 computed R4 checks unlinked) |
| Parameters verified / total | — | — | 29 / 66 (11 literature entries unverified) |
| Load-bearing nodes at T3+ (node level) | — | — | 32 of 33 (ROOT at T2, roll-up) |
| Objects citing any published paper (rooting R1+) / one held in full (R2+) / fully rooted (R3) | — | — | **53 / 43 / 0** of 160 |
| Objects meeting the standard (no gaps) | — | — | **2** of 160 (158 work cards) |
| Mapped arguments with an `AR-` id / with a math object | — | — | 1,744 / 1,622 (61 dialectic rows with no object; 94 speakers not in people.yaml) |

Tier counts and the full matrix: `TRACEABILITY.md`. Findings: `REVIEW-2026-12-10-traceability.md`.

## Phases
P1 (map backfill, X-MATHMAP) and P2 (settle derivations and lookups, X-MATHRESOLVE) closed on 2026-11-26. Since then the weekly digests have added 22 objects, 5 of them still open.

| # | Phase | Size | Who | CPU | Blocked by |
|---|---|---|---|---|---|
| P1 | Map backfill | done 2026-11-26 | — | — | — |
| P1b | Deref new sources (weekly digest, D-39); vid02 merge; *PZ* 2nd ed. | ongoing | Sonnet | none | owner (vid02 captions, book text) |
| P2 | Settle derivations and lookups | done 2026-11-26 (0 open then) | — | — | — |
| **P6a** | **Link pass.** Add `evidence:` to every object that an R4 check computes or simulates. Each link needs a located R4 section that tests the object's statement. A claim-file mention is not enough. Start with the 44 objects that have a computed check nearby (TRACEABILITY.md). | 52 checks, about 60 objects | Sonnet; seeded spot check, 8 links | 0 | — |
| **P6b** | **Variables pass.** Fill `variables:` with `parameters.yaml` keys. Add the missing keys named in compute-manifest part 1: U_b, beneficial DFE, 100x mutator multiplier, chromosome count, hard-selection R, panel constants, E2's Ne 500 / T 5,000 / K / mu_b. | 160 objects | Sonnet | 0 | — |
| **P6c** | **Root in published work** (owner's definition, D-44). For each object: the maths paper, the experiment or data paper, and a recorded search for other research with maths. Start from `literature-candidates.md` (Sonnet search, brief owner-D44-lit-search-1), then build a fetch list for the owner. Then extend records to reproduce the paper's equation or table. Within this phase, first **verify the 11 literature parameters** against raw text (verbatim quote and locator): Kong 2012, Keightley 2012, Ne_modern_human, Yoo 2025 ancestral Ne, Takahata 1995, Charlesworth 2009, Frankham 1995, Haldane 1957, LTEE gens/day, old Ne placeholder (retire it), common-citation mutations per genome. Day's 26 unverified figures follow, cross-referenced to the fidelity checks already in claim files. | 11 + 26 entries | Sonnet lookup; Opus spot check | 0 | owner, only for texts not held (Frankham 1995 known not retrievable) |
| **P6d** | **Required-tier pass.** Set `required_tier:` on every object under the README standard. Then `math_trace.py` lists objects short of their tier. That list replaces the hand-picked part 2 queue. | 160 objects | Opus, one pass | 0 | owner approval of the standard (D-44 Q2) |
| **P6e** | **Settle the 5 open objects** (M-921 and M-922: derivation; M-923, M-924, M-933: lookup). Teach `exit_gap.py` to count open objects as gap items so digest-added maths cannot sit invisible again (TR-5). | 5 objects + 1 tool change | Opus design, Sonnet lookup; lead for the tool | trivial local | — |
| P3 / **P6f** | **Simulation campaign (deferred: no CPU now).** Part 1: M-301 (registered 1c6e983, launch only), M-505 + M-604 (shared engine), M-506. Part 2: the cross-check queue (compute-manifest part 2), refreshed by P6d. Each design is pre-registered before any run. | 4 + about 10 objects | Opus designs; operator runs | about 26 + ≤12 + ≤40 CPU-h, unmeasured | CPU availability (owner, 2026-12-10) |
| P4 | Roll-ups: ROOT, ROOT-M, ROOT-FM | 3 nodes | Opus | none | P6f part 1; B5 aggregation rule (owner) |
| P5 | R5: sensitivity table = simulator variable list (X-VARLIST); criticality pass; exit | — | Opus | small | P4, **P6b** (the variable list needs `variables:` filled) |

**Who does it, and how fast:** a separate math agent team works the cards in `WORKLIST.md` one at a time, **slowly, as issues come up** (owner, 2026-12-10). It is not a campaign. Procedure: `MATH-TEAM.md`. The phases below describe the work, and the cards are how it is done. A card closes when `math_trace.py` shows no gaps for it. Progress is the card count in `WORKLIST.md`, not a date.

**Order with no CPU:** P6e, then P6c, P6a, P6b and P6d. P6c comes early for balance: the unverified literature inputs are mostly critics' and consensus numbers (review, "Balance check"). P6a and P6b can run back to back but not in parallel, because both edit `objects.yaml` (one agent per shared file). P6d comes last because it reads P6a's links.

**Proposed gap item** (needs the owner's yes, D-44 Q1), for `gap-blockers.yaml`:
```yaml
- id: X-TRACE
  blocker: none
  next: "P6a-P6e of docs/research/math/REMAINING.md, worked as the cards in WORKLIST.md (MATH-TEAM.md): object-level evidence links, variables, rooting in published maths/experiment papers plus a recorded search, records reproducing the papers, required_tier, the 5 open objects. Done when math_trace.py reports no object short of its required tier except those queued in compute-manifest part 2 or blocked with a reason."
```

## Added at the end of the D-50 run (2026-12-11)
- **AR-id aliases.** `docs/research/math/arg-aliases.yaml` is the alias registry; `arg_map.py index` records new aliases automatically, and old ids resolve to the current ones.
- **R5 sensitivity table (X-VARLIST).** It does not exist yet. When it is built, add the row "beneficial DFE mean": decisive a = 0.966 / 0.868 / 0.719 at 0.003 / 0.01 / 0.03, letters A-C / A-M / A-M (R4-F8e).
- **230 cap, hard selection.** A hard-selection test of the 230 cap would need a load or finite-supply metric, not R_int (R4-F8a).
- **Owner decisions open:** (1) ~~whether to publish the local tags `f8a-prereg-worktree-9c10abb` and `f8a-posthoc-worktree-8d572fa`~~ done 2026-12-11 (owner: "Yes"; pushed to origin); (2) the F8b fix-pass R1 precedent proposal (`research/checks/briefs/F8b-fix-pass.md`); (3) F13 (ROADMAP section F; F13d now also lists John_Harshman, OkHoneydew6808, Square_Ring3208 and Sweary_Biochemist, side unknown).

- **PH-2 (R4-L5-C1a, post hoc): under the bracket, Day's Z50 zero at s = 1e-3 carries about 1.4-25 expected events, against L5's ~0. Bears on L5's low-s band; needs its own pre-registered check (design-check), not a ruling.** Day's stake: if the expected count is above 1, his zero is a rare draw rather than a clean prediction, which can cut either way for his case. Critics' stake: L5's ~0 expectation, which they lean on at low s, may be too low under the bracket. ROADMAP B71: open; L5b stage 1 inconclusive (bound invalid under conditioning); stage 2 design pending with a new validation (R4 L5b, 2026-12-11).

## Known blockers only the owner can clear
- *Probability Zero* 2nd edition text; vid02 captions re-fetch (O-7).
- Owner fetches for 11 blocked objects (M-117, M-118, M-122, M-124, M-206, M-417, M-503, M-504, M-505's data leg, M-710, M-911), carried on the E6 / X-GAPS owner card.
- Paywalled papers (ROADMAP D4); publication holds (B-R20/B-R21).
- FM10 internal waits on Day releasing his method (outside).
- CPU for P6f.
- Fetch list for rooting (P6c): `literature-candidates.md`, section "Summary of what the math team should fetch first". Kimura 1962, Kimura-Ohta 1969 and Barrick 2009 are also unheld in `bib-literature.md`. Every candidate there is tagged S (search result), F (fetched) or M (memory) and must be checked at the source before it enters `literature:`.

## Roadmap
The ordered roadmap for this work, items F1-F13 with status, blocker, next step, who and cost, is section F of [`../ROADMAP.md`](../ROADMAP.md). Records re-run on 2026-12-10: 121 of 121 assert their values (27 s, one local thread, 364 MB peak). 9 report stale only because their raw sources are not on the workstation (F9).
