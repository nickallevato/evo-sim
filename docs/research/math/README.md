# Math map: from words to the maths underneath

The audit's work is finite: every argument, from Day, the critics or allies, written or spoken, reduces to a small set of **math objects**. Many claims point at the same object. Settle the objects and the claims inherit the result. This folder holds that map. It **maps** the work; it does not do it.

```
source (post, paper, video, book)  ->  statements (verbatim, located)
  -> argument steps (premise / inference / conclusion)   [logical regression]
  -> math objects M-NNN                                   [objects.yaml]
  -> resolution: derivation | lookup | simulation | regression | data-check | rhetoric
  -> compute manifest (simulation / regression objects only, with CPU estimates)
```

## Files
| File | What |
|---|---|
| `objects.yaml` | One entry per distinct math object (schema below). The single list of what must be settled. |
| `sources/<source-id>.md` | The **source map** for one source: a table of each statement, its steps, and the object ids it lands on. |
| `people.yaml` | Speaker registry (alias -> person, side). `research/tools/people_pages.py` writes `docs/people/` from the source maps. |
| `pilot/` | Test runs of the `deref-source` skill and their scoring. |
| `research/tools/math_map.py` | Read-only: lint the map, and print what is left (open objects by resolution, CPU-hours by host). |
| `research/tools/math_trace.py` | Read-only: grade each object on two axes, computation T0-T4 and rooting R0-R3, against its required level; `--write` regenerates `TRACEABILITY.md`. |
| `research/tools/arg_map.py` | Argument ids (`AR-xxxxxx`), `show` (trace), `test` (re-run records), `index` (`arguments.yaml`, `ARGUMENTS.md`), `cards` (`WORKLIST.md`, `worklist/`). |
| `tree.html`, `research/tools/math_tree_html.py` | Generated (D-46): interactive map of the math tree, open in a browser. Hierarchy nodes with math objects under them; pan, zoom, collapse, search, filters (tier, rooting, gap, branch, load-bearing), click panels with arguments; deep links `#M-203`, `#A4`. |
| `notebook.html`, `ledger.html`, `research/tools/math_map_v2.py` | Generated (D-48): map v2 in two styles over the full tree. Field notebook: one branch at a time in columns, collapsed by default, outline layout on phones, "Follow an argument" for any of the arguments. Debate ledger: Day and allies left, critics right, claims with verdicts in the centre, math objects as tiles per branch, generated guided tour. Both: ELI5/12/15/21 switch (text from `eli-objects.yaml`, `eli-nodes.yaml`, else the record marked pending), People view with neutral generated badges, deep links `#M-203`, `#A4`, `#AR-...`, `#P-<key>`, cross-links to each other and `tree.html`; `--check` verifies counts and ids. |
| `arguments.yaml`, `ARGUMENTS.md` | Generated: every mapped argument with its id, speaker, side, objects and node (and `judgement:` from the hand-kept sidecar `judgements.yaml`, D-75); the reverse index object -> arguments. |
| `WORKLIST.md`, `worklist/M-NNN.md` | Generated: one work card per object short of the standard. The math team's queue. |
| `MATH-TEAM.md` | How the math team takes and closes a card. |
| `literature-candidates.md` | Search results per math family (D-44 brief), to be turned into `literature:` fields card by card. |
| `TRACEABILITY.md` | Generated matrix: tiers per object and node, unlinked checks, unverified parameters. |
| `REVIEW-2026-12-10-traceability.md` | The traceability review (D-44) and its findings TR-1..TR-9. |
| `REMAINING.md`, `compute-manifest.md` | The plan; the simulation queue (part 1 open sims, part 2 cross-checks; nothing registered). |

## Object schema (`objects.yaml`)
```yaml
- id: M-001
  kind: identity | formula | parameter | model-choice | inference | empirical
  statement: "F_max = t_div * d / (g_len * G_f)"       # the maths, one line
  variables: [divergence.t_div_years, ...]              # parameters.yaml keys where they exist
  used_by: [A, A4, F1a]                                 # hierarchy node ids that rest on it
  sources: ["Q123", "vid02@00:38:18"]                   # quote ids or source-map locators
  positions:                                            # one line per side, both always filled
    day: "..."
    critic: "..."
  resolution: derivation | lookup | simulation | regression | data-check | rhetoric
  status: open | resolved | blocked
  resolved_by: "results/R4-A4.md"                       # when resolved
  blocked_on: ""                                        # owner | outside: what exactly
  compute: {host: na-workhorse, est_cpu_h: 0, est_ram_gb: 0, measured: false}   # simulation/regression only
  variant_of: M-025                                     # optional: same maths as M-025, a different input (e.g. d = 0.8 vs 0.45)
  evidence: [R4-F2-A, R4-H2-hard]                       # proposed (D-44, P6a): R4 checks that compute or simulate THIS object, confirmed against the R4 section
  required_tier: T4                                      # proposed (D-44, P6d): T1 | T2 | T4 | none, by the traceability standard below
```
Kinds: **identity** (arithmetic that is true or not), **formula** (a model equation with parameters), **parameter** (a sourced number), **model-choice** (which model applies, e.g. d vs N_e), **inference** (a reasoning step, e.g. rate vs latency), **empirical** (a claim about data).

Rules: two claims that need the same maths share one object (dedup is the point). A new source adds an object only if no existing object fits. Rhetoric (rule RH) is mapped with `resolution: rhetoric` and never enters the manifest.

## Records: the maths as reusable code (owner, D-38)
Every object that is settled by computation gets a **record** that later work cites instead of recomputing:
- `docs/research/math/records/M-NNN.py`: self-contained (stdlib or the pinned venv), its inputs stated with their `parameters.yaml` keys or quote ids, and `assert`s for every number it claims. It runs in seconds locally or prints the command for the host.
- `docs/research/math/records/M-NNN.json`: its saved output (values, inputs, script sha256, date).
- In `objects.yaml`: `status: resolved`, `resolved_by: docs/research/math/records/M-NNN.json`. A full R4 check stays the record for simulations; its object points at the R4 file.

`research/tools/math_map.py --lint` checks that every `resolved_by` file exists.

## Traceability standard (D-44; the definition of "rooted" is the owner's, the tiers and required levels are proposed)
**Rooted** (owner, 2026-12-10, verbatim): "a paper with experiements, and math, and whatever other research is our there that has math related to this argumen". So an object is rooted when it has published maths behind it, published experiments or data where it is a quantity, and a recorded search for other research with maths on the same argument. Our own record then reproduces the paper's maths. Where the claim is a population-genetic dynamic, our simulation reproduces it inside the claim's range.

Two axes, both computed by `research/tools/math_trace.py`:

| Computation tier | An object reaches it when |
|---|---|
| T0 | mapped only: open or blocked |
| T1 | resolved with a record (`.py` with asserts and a `.json` whose sha256 matches) |
| T2 | T1, and an input cites a study, a verified `parameters.yaml` key or an R4 result |
| T3 | `evidence:` (or `resolved_by`) names an R4 check whose write-up names its script |
| T4 | that script, or the record itself, is stochastic (random draws or a forward simulator) |

| Rooting | An object reaches it when |
|---|---|
| R0 | it cites no published paper (in `bib-literature.md`) |
| R1 | it cites papers, none held in full text |
| R2 | it cites at least one paper held in full text |
| R3 | `literature:` is complete: the maths paper(s) are held, an experiment/data paper is held for parameters and empirical objects, `reproduces` names the paper equation or table the record asserts against, and `search` is recorded |

**Required level by kind.** The default is computed by `required_for()` in `math_trace.py`; `required_tier:` on an object overrides it, with a reason.
- `identity` → **T1** plus a recorded search (a simulation cannot test an identity).
- `parameter`, `empirical` → **T2+R3**.
- `formula`, `model-choice` that state a time, rate, probability or capacity under drift or selection → **T4+R3**. If every input of the simulation would be uncited (rule F, ST-05), set `required_tier: T2+R3` with a reason.
- other `formula`, `model-choice` and `inference` → **T2+R3**.
- `rhetoric` → **none**.

Gaps named per object: `settle`, `papers`, `search`, `reproduce`, `link`, `variables`, `sim`. Each gap becomes a work card (`WORKLIST.md`, `worklist/M-NNN.md`, written by `arg_map.py cards`). A verdict resting only on objects with gaps is reported as "not yet rooted" in R5. It is not moved to `pending`; the field rules are unchanged.

New object fields (all optional until the card is worked):
```yaml
  evidence: [R4-F2-A]               # R4 checks that compute THIS object (confirmed against the R4 section, not a claim-file mention)
  required_tier: T4+R3              # override of the default, with a comment giving the reason
  literature:
    math: [Kimura1962]              # bib-literature keys: where the formula or model comes from
    experiment: [Kong2012]          # experiments or data for the quantity
    related: [Hossjer2021, DesaiFisher2007]   # other research with maths on the argument, both sides
    reproduces: "Kimura1962 eq. 10 -> records/M-203.py assert l.40"
    search: "2026-12-10; Google Scholar, PubMed; 'fixation probability beneficial'; see literature-candidates.md §2"
```

## Arguments, ids and quick tests
Every mapped argument (one row of a source map: a located verbatim statement, its steps and its objects) has a stable id `AR-xxxxxx`. The id is a hash of the source map, locator and quote. `research/tools/arg_map.py`:
- `index` writes `arguments.yaml` and `ARGUMENTS.md`: arguments by object, by person, and dialectic arguments with no object.
- `show <AR-id | M-id | node | person>` traces an argument through its steps and objects to records, checks, papers, node verdicts and argmap defeaters.
- `test <ref> [--run]` re-runs the records behind a reference in check mode (asserts plus a staleness check of the `.json`). It takes about 10-30 s per object locally. R4 simulations are listed, not run.
- `cards` writes one work card per object short of the standard.

**Argument-level judgements (D-75).** Skill `judge-arguments`, weekly after the digest. Kept in the sidecar `judgements.yaml`, keyed by AR id (old ids follow the aliases), so source-map rows keep their eight columns and their ids. Fields:
```yaml
  AR-xxxxxx: {implied: "<quantity or inequality the conclusion needs>" | "none: <reason>", arithmetic: holds | error | n/a,
              math_support: supports | does-not-support | depends-on-reading | not-yet-computed | no-maths,
              record: M-NNN, date: 'YYYY-MM-DD', digest: docs/digest/....md, note: "<readings>"}   # record omitted only for no-maths
```
`index` validates each entry (rhetoric rows are not judged), copies it into its row of `arguments.yaml` as `judgement:` (the row's own `arithmetic:` stays the source map's cell), and prints "judged: N of M" in `ARGUMENTS.md`; a bad entry makes `index` exit 1. No claim verdict field moves from a judgement.

Cite an argument as `AR-xxxxxx` in claim files, reviews and posts. A row edit changes its id, and `index` reports ids that disappeared.

Ids are never renumbered. A row edit (a corrected locator or quote) changes the hash, so `index` also keeps `arg-aliases.yaml` (committed, append-only: old id, new id, date, source, reason). When an id disappears and exactly one new row has the same source map and quote (or the same source map and locator), `index` appends the mapping itself and prints it; an id with no unique match is only reported. `show <old id>` follows the aliases and says so, and an old `#AR-xxxxxx` deep link in `tree.html`, `notebook.html` and `ledger.html` redirects to the current id. Example: `AR-d8da96` (evo005@LNone) is now `AR-0e4fdd`. Never edit or delete an alias entry; cite the current id in new text.
