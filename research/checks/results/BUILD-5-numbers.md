# BUILD-5: one set of numbers for the guide scene

Analyst, 2026-12-28 (Paperclip EVOA-172). Brief: `research/checks/briefs/BUILD-5-analyst-1.md` (f8ce703). Build item 3a step 3 (owner, D-77). No verdict field moves. Before = `docs/guide/scene.html` and `math.js` at 62c9a94.

## What moved into `math.js`
- **Scene constants:** `LETTERS_PER_BABY` 6.4e9 with `muFromBaby`/`babyFromMu`; `FIXED_MAX` 1.06%, `finishedCount()` (30.2M), `unfinishedCount()` (P = 4.84M), `lag(mu)` = P/(2μL), `DAY_LAG` = 4 × 10,000.
- **`jar(p)`:** the scene's jar in both modes (`finished`), at any point of the walk (`at`). Per-lineage `newEach`, `pending`; two-lineage `ancestral`, `total`, `line`; `fill` via `compare()`; `gap`.
- **`dayComparison(p)`:** Day's own lag taken off the prediction only (B4-04).
- **`solveJar(p, 'Nanc'|'years'|'mu')`** and **`solveSequential(p, 'Gf'|'years')`:** the "Make it work" solves for both sides. Way 4 (published limits) only sets inputs, so it goes through `jar()`.
- **Notes (B4-09, B4-19):** the critics' default ancestors are now 65,000 (Hobolth). 132,000 is named as the gorilla ancestor. `Nanc.note` gives Yoo's rate (1.25e-8) and the ×1.042 values 137,500 / 206,000, and no longer says the rate "has not been recorded".
- The existing functions are unchanged and all 15 old tests pass. No old result was wrong.

## Scene
`<script src="math.js">` is loaded. The formula copies at l.49-57, 183, 199 and 204-206 now call `GuideMath`. So does story Part 1's hard-coded `190.62` (now `T/pace`). The `1.2e-8` literals became `MU0` = `INPUTS.mu.day.value`. Drawing code, text, layout and controls are untouched. Text literals that state a number ("191 changes", "205 million", "17.2 million", "94,000") stay as text; the tests check each one against the formulas.

## Tests (`node --test docs/guide/math.test.mjs`: 33/33 pass)
| Test | Figure | Source |
|---|---|---|
| rate | 76.8/baby = 1.2e-8; 34 per generation | B4-16 |
| line | 35M; at most 30.2M finished; 4.8M unfinished | FIX-BUILD-4 §2; CSAC 2005 |
| LAG | 70,833 generations | B4-01 |
| default, every difference | 26.1M, 75%; Part 3 17.2M; ancestral 8.9M | scene at 62c9a94 (arithmetic) |
| finished only, 65,000 | 21.3M, 70.5% (70%), 4.8M unfinished | B4-01; FIX-BUILD-4 §1 |
| fills by ancestors | 45.5 / 70.5 / 100.8 / 130.7% (134.3% at 206,000) | FIX-BUILD-4 §2 |
| identity | gap equal in both modes; fill_fin = (A−P)/(S−P); gap 8.9M | FIX-BUILD-4 §2; B4-04 |
| Day's comparison | 66.7% (67%) at 65,000 | B4-04; FIX-BUILD-4 §2 |
| walk | new + unfinished = μLT·at at each point | internal consistency |
| ways 1-4, critics | 130,000; 9.6 My; 103 per baby; 99.5 / 99.4%, all the same in both modes | B4-01, B4-23; FIX-BUILD-4 §1 |
| Day default | 191 changes at 1,322 against 205M | Q14, Q18 |
| ways, Day | 813 per generation (B4-05); 69; 6.8 trillion years | arithmetic |
| key | 29.4 + 20.5 + 20.5 (finished only); 25 + 25 + 25 | B4-02, B4-20 |
| ancestors default and notes | 65,000; 137,500; 206,000 | B4-09, B4-19 |
| scope | per-lineage vs two-lineage refused | B2 rule |

**New figures** (arithmetic, not checked before): way 2 at 9.6 My; the Day-side ways at 69 per generation and 6.8 trillion years. **Changed numbers:** none on the scene. In `index.html` (rejected, not edited), the critics' preset now gives 65,000 in place of 132,000, and its source lines show the new notes. The page still runs.

## Browser (Chrome headless, 1366x768 and 390x844, before = 62c9a94)
I loaded 30 states per size by hash: story Parts 1-4 (four ancestor counts) and pull-back; lab Day (default, ways 1-3, three tabs); lab critics (both modes, ways 1-4, tabs). I added 8 mid-walk states, including partial unfinished counts (3.4M). **The rendered DOM text is identical in all 68.** Screenshots: 18 of 60 match pixel for pixel. The rest differ only in where the beads, particles and strand are in their animation at capture time (at most 3.7% of pixels, worst on phones). I viewed the three worst pairs side by side, and layout, text and controls are the same.
