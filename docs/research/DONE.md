# When is the research phase done?

**Status: approved, 2026-12-15 (D-74).** The owner chose LOW as the exit gate and approved these tests as the exit tests in `PLAN.md` (stage R5). R5 reports, for each verdict, whether its objects reach HIGH; HIGH does not gate exit. History: page written as a proposal on 2026-12-14 (D-73).

Run it (local, seconds, read-only):
```sh
research/.venv/bin/python -I research/tools/done_tests.py
```
It prints one row per criterion with a pass/FAIL at each standard and the count behind it. It exits 0 only when every criterion passes at LOW.

## The two standards
- **LOW: "checked".** Every claim that carries the argument has been computed and reviewed, and every input it uses is named. It does not require that we hold and reproduce the published papers behind each piece of maths.
- **HIGH: "rooted".** LOW, plus the D-44 traceability standard on every object: the maths paper held and reproduced, data papers for quantities, a recorded search for related work, and a simulation for every rate or probability claim. It also requires every input verified against raw text, the outside review (D-67), and every flagged weak probe re-run.

LOW gates exit (D-74). R5 reports, for each verdict, which standard its objects reach. LOW is the smallest result that can be defended. HIGH is the one that would survive a hostile expert on either side.

## Tests
"LB" means a load-bearing node in `hierarchy.yaml`; an LB object is a math object `used_by` an LB node.

| Id | PLAN.md criterion | LOW passes when | HIGH also needs |
|---|---|---|---|
| C1 | every load-bearing claim has a reviewed check and three verdicts | no LB node has a `pending` field, except those exempt by record in `gap-blockers.yaml` (blocker `outside`, or a "Decided" row: FM10, B3) | no LB claim file carries a "weak probe" (D-55) or "review pending (D-72)" note; every LB node at tier T4 |
| C2 | every critic and ally argument is mapped | every dialectic argument in `arguments.yaml` has at least one math object (rhetoric is recorded in `slips.md`, rule RH) | every argument, rhetoric included, has an object; every speaker is in `people.yaml` |
| C3 | gap list closed or recorded inaccessible | `X-GAPS` row `done: true`: each gap is held (sha256 recorded) or recorded inaccessible in `DECISIONS.md` | every ROADMAP D4 paper and *Probability Zero* held, none left as "inaccessible" |
| C4 | variable list is final | `docs/research/R5-sensitivity.md` exists, and no LB object has an unkeyed input (`variables_missing` empty) | every object keyed; every `parameters.yaml` key used by an LB object `verified: true` |
| C5 | criticality pass on the R5 draft | the pass exists; no CRITICAL open; every MAJOR closed or owner-accepted in `DECISIONS.md` (as `PLAN.md` says now) | the outside review (D-67) has come back and every finding is answered |
| M | math objects at their required tier (feeds C1, C4; X-TRACE's done line) | every non-rhetoric object is resolved with a record (T1); LB parameters and empirical objects cite a study (T2); LB rate/probability formulas and model choices have a computed check (T3). No rooting or search needed | every object meets the D-44 default (`required_for()` in `math_trace.py`: identity T1 plus search; quantities T2+R3; dynamic formulas T4+R3; others T2+R3) |

## Where we stand (run at `3fe5e25`, 2026-12-14)

| Id | LOW | HIGH |
|---|---|---|
| C1 | FAIL: 30/33 LB nodes settled; the 3 open are the roll-ups ROOT, ROOT-M, ROOT-FM, which come last | FAIL: also weak-probe/review-pending notes on A2e, B, B6, F1a; 2 LB nodes below T4 |
| C2 | FAIL: 1,750/1,782 arguments mapped; 32 dialectic arguments have no object | FAIL: 93 arguments with no object in all; speakers not in `people.yaml`: 0 |
| C3 | FAIL: X-GAPS waits on the owner's *Probability Zero* copy (D-68) | FAIL |
| C4 | FAIL: sensitivity table not started; 33 of 65 LB objects have unkeyed inputs | FAIL: 67/164 objects fully keyed; 29 of 50 keys on LB objects unverified |
| C5 | FAIL: not run (it runs on the R5 draft, D-65) | FAIL |
| M | FAIL: 136/164 objects meet LOW | FAIL: 6/164 meet HIGH (gaps: reproduce 130, search 75, papers 38, variables 27, settle 26, sim 12, link 4) |

**Reading it.** At LOW the work left is bounded: 28 math objects, 32 arguments, 33 objects' inputs, the sensitivity table, the book, and the roll-ups and pass that come last. At HIGH the dominant cost is reproducing published maths for about 130 objects. Most of that needs papers we don't hold, so HIGH is weeks of work and partly depends on the owner fetching texts.

## Known limits of the tests
- The tier and rooting grades are heuristics (`math_trace.py` docstring). A pass is a count, not a review.
- C3 and C5 can't be fully automated: the script reads the `X-GAPS` row and looks for an R5 pass file, and a person checks the rest.
- "Mapped" means an object is attached, not that the attachment is right. The R5 criticality pass is where that gets checked.
