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
| `research/tools/math_trace.py` | Read-only: grade each object and node T0-T4 (record -> study -> computed check -> simulation); `--write` regenerates `TRACEABILITY.md`. |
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

## Traceability standard (proposed, D-44; owner approval pending)
The aim: every verdict the audit sets rests on maths we hold as code, inputs we can trace to a study, and, where the claim is a population-genetic dynamic, a simulation inside the claim's own range. Tiers (computed by `math_trace.py`):

| Tier | An object reaches it when |
|---|---|
| T0 | mapped only: open or blocked |
| T1 | resolved with a record (`.py` with asserts and a `.json` whose sha256 matches) |
| T2 | T1, and an input cites a study, a verified `parameters.yaml` key or an R4 result |
| T3 | `evidence:` (or `resolved_by`) names an R4 check whose write-up names its script |
| T4 | that script, or the record itself, is stochastic (random draws or a forward simulator) |

**Required tier by kind** (`required_tier:`):
- `identity`, and arithmetic of a speaker's stated numbers: **T1**. A simulation cannot test an identity.
- `parameter`, `empirical`: **T2**. The `variables:` keys must be `verified: true` against raw text (hard rule 2).
- `formula`, `model-choice`, `inference` stating a time, rate, probability or capacity under drift or selection that a verdict field leans on: **T4**, a stochastic cross-check inside the claim's own parameter range. If every input of such a simulation is uncited (rule F, ST-05), the result shows only the input. Record it as `required_tier: T2` with a reason.
- `rhetoric`: **none**.

An object short of its required tier is a gap. A verdict field resting only on gap objects is reported as "not yet rooted" in R5. It is not moved to `pending`; the field rules are unchanged. Node-level links inferred from claim-file prose do not count toward an object's tier. Only `evidence:` counts.
