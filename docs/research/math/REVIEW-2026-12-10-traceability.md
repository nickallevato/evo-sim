# Math traceability review (2026-12-10)

Owner request (D-44): review the maths and check that every claim's maths rests on studies we hold maths files for and have simulated. The deliverable is this report and an updated framework: planning and mapping only, **no new maths and no CPU**. Everything below was counted read-only from the files of record at `cf9e0b0` using the new tool `research/tools/math_trace.py` (0.7 s, 26 MB, local). The per-object and per-node matrix is in [`TRACEABILITY.md`](TRACEABILITY.md), which is generated. The standard and the new schema fields are in [`README.md`](README.md) under "Traceability standard". The plan is in [`REMAINING.md`](REMAINING.md), and the deferred simulation queue is in [`compute-manifest.md`](compute-manifest.md) part 2.

## Short answer
**No: not all the maths is rooted in studies and simulated. It should not all be simulated, but much more of it should be linked than is now.**
- **Coverage is complete.** All 234 claim nodes map to at least one of 160 math objects, and every resolved object has a record (`.py` + `.json`). All 121 records exist, their sha256 matches, and every one has asserts.
- **The thread from records to studies is thin.**
  - 0 of 160 objects fill `variables:`, so no object is machine-linked to `parameters.yaml`.
  - 37 of 66 parameter entries are `verified: false`. That includes 11 literature inputs the critics' side and the audit lean on: pedigree μ (Kong 2012), Keightley 2012, modern human Ne, Takahata 1995, Charlesworth 2009, Frankham Ne/N, Haldane 1957, ancestral Ne (Yoo 2025), and others.
- **The thread from records to simulations is mostly not recorded at object level.**
  - Only 14 objects point at an R4 check. 52 computed R4 checks (scripts plus outputs) are linked to no object. The link exists only through claim-file prose, which is node level and imprecise.
  - 9 R4 files are linked nowhere. All of them are rule, criterion or scoring notes, not orphaned simulations.
- **Load-bearing nodes are in good shape at node level.** 32 of 33 load-bearing nodes have a computed check named in their claim file (26 stochastic). ROOT is the exception, at T2: it is a roll-up and waits for P4.
- **43 settled external verdicts sit below T3**, with no computed check either at object level or in the claim file. By side: Day 20, literature 8, critic 8, ally 7. Most are correctly terminal; see "Which ones actually need a simulation".

## Tiers (defined in README)
| Tier | Meaning | Objects | Nodes |
|---|---|---|---|
| T0 | mapped only (open or blocked) | 23 | 6 |
| T1 | record; inputs cite only the speakers' text | 46 | 31 |
| T2 | record with at least one study or parameter input | 74 | 46 |
| T3 | linked computed R4 check | 4 | 32 |
| T4 | linked stochastic simulation (or the record simulates) | 13 | 119 |

A node takes the best tier of its objects and of the checks named in its claim file. **Node-level T3/T4 overstates.** A claim file can name a check that covers a sibling's maths, or a scoring note (the X1 files name scripts). The object-level column is the honest one: only 17 of 160 objects are T3+.

## Findings
| # | Finding | Severity | Affects |
|---|---|---|---|
| TR-1 | `variables:` is empty on all 160 objects. The README schema has it, but no pass ever filled it. The study → parameter → object chain cannot be checked by tool. | major (framework) | all |
| TR-2 | 37/66 parameters are unverified. 26 are speaker figures (fidelity work, partly done in claim files). **11 are literature inputs** (list in TRACEABILITY.md). Checks have run on them for two months. | major | both sides; most B, C, H checks |
| TR-3 | 52 computed R4 checks have no object-level link. Objects say `resolution: derivation` while the simulation that bears on them sits in a claim file. Examples: M-601/M-602 (sweep latency) vs R4-F1a/F1b; M-801/M-808 (Haldane budget, term 3) vs R4-H-C2, H2-hard, H8, HF; M-209/M-210 vs R4-B3b-C1. | major (framework) | 44 objects with a computed check near them |
| TR-4 | 79 of 121 records have no input citing a study, a parameter key or an R4 result. For identities and arithmetic of stated numbers that is correct. For 10 formula, 4 model-choice and 9 inference records at T1, it means the record reproduces the speaker's arithmetic but not the model's validity. | moderate | M-212, M-216, M-120, M-205, M-221, M-913 and others (TRACEABILITY.md) |
| TR-5 | Five objects are open (M-921, M-922, M-923, M-924, M-933), four on load-bearing B4a/B5. They arrived through the weekly digests after X-MATHRESOLVE closed at 0 open. `exit_gap.py` does not count objects (REMAINING.md said it would once P1 merged), so it reports "0 workable" while derivation and lookup work exists. | major (process) | B4a, B5 |
| TR-6 | 18 objects are blocked (owner fetches 11, outside 4, X-VARLIST 3). Unchanged since 2026-11-26. | known | E6, B3, A2e |
| TR-7 | REMAINING.md was dated 2026-10-31 (stale counts, P1 shown as not started though it closed 2026-11-26). Updated here. | minor | — |
| TR-8 | The compute-manifest cost of M-301 is still 0 in `objects.yaml`, against the script's own ≤12 CPU-h (manifest §3 flagged it). | minor | M-301 |
| TR-9 | Some objects carry simulated numbers in their statement without a check link: M-606 ("simulated SD 2.105"), M-507 (exact chain). The tier tool cannot see them, so the provenance is unclear. | minor | M-606, M-507 |

## Which ones actually need a simulation
The owner's goal ("rooted in studies ... and simulated") is applied per kind, not blanket. A simulation cannot test an identity, and a simulation of an uncited input proves only the input (rule F, ST-05). The standard (README) sets a **required tier** per object:
- **identity**, and arithmetic of a speaker's stated numbers → **T1** is terminal (record).
- **parameter**, **empirical** → **T2** is terminal: a verified `parameters.yaml` key, or a data-check record citing the study.
- **formula**, **model-choice**, **inference** that make a population-genetic dynamic claim (a time, rate, probability or capacity under drift and selection), and that a verdict leans on → **T4**: a stochastic simulation cross-checks the analytic result inside the range of the claim.
- **rhetoric** → none.

On that standard, the 43 below-T3 settled verdicts sort into three groups:
1. **Correctly terminal (no sim): about 25.**
   - The D branch: Eden, Ulam, Spetner, Wistar arithmetic (M-406, M-409, M-410, M-412) and landscape facts (M-415, M-416). The simulation would be fixed by the audit's choice of landscape (manifest §4). These need literature lookups.
   - Dating, A1a/A1b (M-002): a literature lookup.
   - The FM, ROOT-H and ROOT-K endorsement and inference items (M-909, M-910, M-904).
   - What they lack is T2: verified literature inputs, not simulation.
2. **Link only: about 12.** A computed check probably covers the object, but the link is not recorded. Example: B3e/B3f/B3i via M-209, which `R4-B3b-C1` likely tests. The P6a link pass confirms or rejects each one.
3. **New simulation needed when CPU frees up: 10 objects** (compute-manifest part 2). These are dynamic claims with no computed check anywhere near:
   - M-105: fixation time with overlapping generations and d;
   - M-208: k = μ transient after a size change;
   - M-126: gene flow against the pace of fixation;
   - M-507: Cannings jackpot (exact chain, no sim);
   - M-216: sweepstakes P(fix);
   - M-120: selection visibility vs N;
   - M-205: census ceiling via Vk;
   - M-212: per-lineage neutral count;
   - M-217: N/Ne clock recalibration;
   - M-606: the simulated SD has no check link. Re-anchor or link it.
   They group onto three engines that already exist in `research/checks/`, so the CPU cost is runs, not new code.
   - The open X-VARLIST residuals M-505, M-604, M-506 and M-301 are already in manifest part 1 (about 26 CPU-h, plus M-301's ≤12).

## Balance check (hard rule 1)
Node tiers by side, T3+ / below:
- Day 92/38
- critic 39/23
- literature 16/11
- ally 4/11

Allies are least grounded: their claims rest on endorsements and roll-ups. Critics are proportionally less simulated than Day (63% vs 71% T3+). The **11 unverified literature parameters are mostly critics'-side and consensus inputs** (pedigree μ, Ne, Ne/N, Haldane 1957). The audit has not checked the critics' numbers as hard as Day's: Day's figures go through fidelity checks in claim files. The plan puts the literature-parameter verification first for that reason.

## Plan (summary; full table in REMAINING.md)
Phases P6a–P6e are token work with zero CPU. P6f is deferred CPU.
| Phase | What | Who | CPU |
|---|---|---|---|
| P6a | **Link pass:** add `evidence: [R4-…]` to objects. Each link is confirmed by reading the R4 section that tests the object's statement, not inferred from a claim file. 52 checks → about 60 objects. | Sonnet, seeded spot check (D-38) | 0 |
| P6b | **Variables pass:** fill `variables:` with `parameters.yaml` keys. Add keys for the inputs the manifest lists as missing (U_b, beneficial DFE, chromosome count, panel constants, E2's Ne 500 / T 5,000). | Sonnet | 0 |
| P6c | **Verify the 11 literature parameters** against raw text (verbatim quote and locator, rule 2). Owner fetch only where not held. | Sonnet lookup, Opus spot check | 0 |
| P6d | **Set `required_tier`** on every object under the standard. The tool then reports the gap object by object. | Opus, one pass | 0 |
| P6e | **Settle the 5 open objects** (M-921..924, M-933): derivations and lookups, local seconds. Make `exit_gap.py` count open objects (ROADMAP tie-in, REMAINING "process"). | Opus design, Sonnet lookup; lead | trivial local |
| P6f | **Simulation campaign (deferred):** manifest part 1 (4 objects), then part 2 (10 objects, 3 engines). Each design is pre-registered before any run. Nothing is registered by this review. | Opus design; operator runs | ~26 + ≤12 + part 2 est. ≤40 CPU-h, all unmeasured |

**What this changes for exit:** `X-VARLIST` (the R5 sensitivity table, which becomes the simulator's variable list) needs P6b. Without `variables:` filled, the variable list has no machine-checked source. So P6a–P6d are on the path to R5, not housekeeping.

## Owner decisions this review needs
1. Approve P6a–P6e as on-gap work under a new item `X-TRACE` (proposed text in REMAINING.md), or keep them under `owner`/D-44.
2. Approve the required-tier standard (README). It is a rule change: it defines when a verdict counts as "rooted".
3. When CPU frees up: run order for P6f (recommended: M-301 first, already registered; then the shared M-505/M-604 engine; then part 2).

## Limits of this review
- Tiering is heuristic: regexes on input cites and on scripts (rules at the top of TRACEABILITY.md). Some T1/T2 calls will move in P6a and P6d.
- Node-level links overstate (see "Tiers").
- No record was re-run (no CPU). Integrity was checked by sha256 and assert presence only. "Settled" means the record exists, not that it was re-executed today.
- No source was fetched.

## Addendum (same day): the owner's definition of "rooted", argument ids, and the math team
The owner then defined the target, verbatim: "to me rooted is: a paper with experiements, and math, and whatever other research is our there that has math related to this argumen"; "i want the math objects and the arguments mapped. i want each argument made to be referencable to math and more quicily tested"; and "another agent team will run the math if you set up the project well enough, but they will do it slowly as issues come up".

**Measured against that definition**, the audit is further from "rooted" than the tiers above suggest:
- **107 of 160 objects (67%) cite no published paper at all.** 10 cite papers we don't hold in full. 43 cite one we hold. None has a complete `literature:` set (maths paper, experiment paper, search, and a record reproducing the paper).
- **Several founding theory papers are not held in full text** (`bib-literature.md`):
  - Kimura 1962, fixation probability: used by 8+ objects; OA but bot-blocked;
  - Kimura and Ohta 1969, fixation time;
  - Haldane 1957, cost of selection: quoted only through Nunney 2003;
  - Crow and Kimura 1970;
  - Barrick 2009, LTEE: used by 6 objects; paywalled;
  - Desai and Fisher 2007, Hermisson and Pennings 2005, and Lynch 2010: abstracts only;
  - Cannings 1974, Wright 1938, Charlesworth 2009, Frankham 1995.

  A record such as M-205 (census ceiling) reproduces Day's arithmetic exactly, but no object cites the published Ne/Vk derivation it rests on (Wright 1938, Crow and Kimura 1970). Under the owner's definition that is a gap on both sides: the critics' replies cite the same unheld classics.
- **Gaps against the standard:** search 158, reproduce 134, variables 134, link 110, papers 97, sim 44, settle 23. 2 of 160 objects meet it.

**Built (mapping only):**
- `arg_map.py`: 1,744 arguments with stable `AR-` ids. `show` traces an argument to its maths, papers, checks, verdicts and defeaters; `test --run` re-runs the records in about 10-30 s each, locally.
- Generated files: `ARGUMENTS.md` (object ↔ argument index, by person), `WORKLIST.md` plus 158 cards, and `MATH-TEAM.md` (the slow, card-by-card procedure).
- A Sonnet literature search (brief `owner-D44-lit-search-1`) fills `literature-candidates.md` for 16 math families.

**Map gaps found on the way:**
- 61 dialectic argument rows have no math object;
- 94 speaker names are not in `people.yaml`;
- 9 source-map rows are malformed (7 in `camestros-cf.md`, 2 in `branch-E.md`).

They are listed in `ARGUMENTS.md` and are mapping fixes for the math team's first cards.

## Addendum 2: map-only passes done (owner: "can you map it but not calc it?")
Four Sonnet passes ran one at a time under brief `owner-D44-map-passes`. Each wrote only an annotation file, merged by `apply_annotations.py` (validated, lint-gated) and checked with a seeded spot check of 8 entries or links. Nothing was computed.

| Measure | Start of D-44 | After the map passes |
|---|---|---|
| Objects citing no published paper (R0) | 107 | 45 (mostly identities and arithmetic of Day's figures, family "none") |
| Objects citing a paper held in full (R2) | 43 | 94 |
| Objects with a script-backed check at object level (T3+) | 17 | 73 (58 stochastic) |
| Link gaps (a check nearby, not yet read) | 110 | 2; 214 nearby checks read and rejected with a reason (`evidence_rejected`) |
| Objects with no recorded search | 158 | 73 |
| Objects with no parameter links (where required) | 134 | 55 |
| Arguments with a math object | 1,622 of 1,744 | 1,645 of 1,737 (7 provenance-table rows were never arguments) |
| Speakers not in people.yaml / malformed rows | 94 / 9 | 0 / 0 (9 ids changed with the fixed rows) |
| Objects meeting the standard | 2 | 3 of 162 (M-934, M-935 added from pass 3) |

**What is left is calculation, for the math team:**
- reproduce 132 (records asserting the papers' equations);
- sim 14;
- settle 25 (open or blocked objects).

**Mapping work still open:**
- search 73 (objects in no family);
- variables 55, of which most need new `parameters.yaml` keys (listed in `variables_missing`);
- papers 46;
- 31 dialectic arguments with no object. Seven of the pass 3 proposals (NEW-3-01..03, 05..07, 09: document form, AI authorship, attribution fidelity, declared competence, demarcation, whether a critique engages the maths, slips) are not mathematical, so they were not added as math objects. Owner question: map them as non-math (fidelity or rhetoric) categories, or leave them unmapped?

**Side calls recorded by pass 3 for the owner's eye:**
- keruru is marked `critic`; bib-critics says "adjacent (ally who retracted)".
- twizzjewink, Fearless_Oil5750, Hunchback and RobertByers1 are marked `ally` from row content.
- jnpha is marked `unknown`.

## Addendum 3: errors found in the audit's own files by the reproduce pilot (F2, D-45)
1. **Kimura 1962, Kimura and Ohta 1969, Keightley 2012, Haak 2015, Prado-Martinez 2013 and Taylor 2001** are held in full (owner-supplied PDFs in `sources/raw/sources/manual/`), but `bib-literature.md` listed them as not retrieved or abstract only. Corrected 2026-12-10 with path and sha256. This moved 9 objects from R1 to R2.
2. `quotes-literature.md` normalises characters the held texts print differently: "6-7" and "1-2" are en dashes in CSAC 2005, and "4Ne" is printed "4N," in Kimura and Ohta 1969. This is open, for the source-refresh operator.
3. B7b q2/q3 cite Kimura and Ohta 1969 p.769; in the held text the passage is on p.770. Open.
4. M-801's statement says "single new copy", but Nunney's Eq. 1 gives C ≈ 30 only at p0 = 3e-7, which Nunney ties to mutation-selection balance. The object statement needs a wording fix (math team). Open.
5. M-219: CSAC 2005's 14-22% correction is for present-day polymorphism, not θ_anc. The existing check of D against the 1.06% fixed figure therefore does not test θ_anc; the reproduced Hobolth 2007 θ (pairwise 4Nμ, N_HC 65,000) does. Open.

**Results of the three reproduced records, both sides (hard rule 1):**
- M-801 (Nunney 2003): at M = 0.05 the cost is 474-498 generations per substitution, above Haldane's 300 (Day). At M ≥ 0.1 it is 6-209, below 300 (critics).
- M-219 (Hobolth 2007, CSAC 2005): against Day's 410 M the ancestral-polymorphism term is only 1.1-2.1% (Day). The ancestral share of pairwise divergence is 12.5-25%, 3-6x Day's 1.44 M, and N_HC is 6.5x his 1e4 (critics).
- M-203 (Kimura and Ohta 1969): Day's pipe lengths are 0.71-1.13x of K&O's at Ne/N 0.8 (Day). His two pipes use different Ne/N, 0.571 and 0.906 (critics).
