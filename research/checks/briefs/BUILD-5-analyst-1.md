# BUILD-5: one set of numbers for the guide scene (analyst, 1)

**Gap item:** `owner` (D-77), build item 3a step 3. No verdict field moves.

**Deliverable:** the scene takes its formulas from `docs/guide/math.js`, and `docs/guide/math.test.mjs` covers every result the scene can show. Three parts:
1. **`math.js`:** add what the scene computes that `math.js` lacks, as exported functions with a scope like the others: the finished-only count (FIX-BUILD-4 §2: lag `P/(2μL)` with `P` = CSAC's 1.23% − 1.06% of the compared letters; fill `(A − P)/(S − P)`), Day's comparison with his own 4 × 10,000 lag (`DAYLAG`), and the four "Make it work" solves (more ancestors, more time, faster mutation, published limits). Fix the stale notes found in step 1: `Nanc.note` (Yoo values now converted ×1.042: 137,500 and 206,000; review B4-09, B4-19), and the default ancestors 65,000 (Hobolth), with 132,000 named as the gorilla ancestor. Keep the existing functions' results unchanged unless a test shows they were wrong; say so if one was.
2. **`scene.html`:** load `math.js` (`<script src="math.js">`) and call `GuideMath` in place of its own copies (l.49-57, 183, 199, 206 at 62c9a94). Change no text, no layout, no control. The page must look and move the same at 1366x768 and 390x844; check before (62c9a94) and after in headless Chrome, as in FIX-BUILD-4.
3. **`math.test.mjs`:** one test per number the scene shows by default and per "Make it work" answer, in both modes, with the figures already checked: 70.5% finished-only at 65,000; 130,000 fills the jar in both modes; faster mutation 103 per baby in both modes; LAG 70,833 generations; Day's 67% (66.7%) at 65,000; fills 45.5 / 70.5 / 100.8 / 130.7% at 10,000 / 65,000 / 132,000 / 198,000; Day side 191 changes and 1,322 pace. Plus a test of the identity: the bead gap is the same in both modes.

Write a short `research/checks/results/BUILD-5-numbers.md` (at most 40 lines): what moved into `math.js`, each test and its source (FIX-BUILD-4 section or review id), any number that changed, and what you saw in the browser.

**Allowed paths:** `docs/guide/math.js`, `docs/guide/math.test.mjs`, `docs/guide/scene.html`, `research/checks/results/BUILD-5-numbers.md`. Nothing else: not `index.html` (rejected; if it breaks because `math.js` changed, keep the old exports so it does not, and say so), claim files, `objects.yaml`, records, `parameters.yaml`.

**Skill:** none (code and tests). Tests run with `node --test docs/guide/math.test.mjs` locally (small, allowed).

**Budget:** at most 3 commits. Fix passes left: 2. Report at most 300 words.

**Stop when:** the files are committed and pushed to `research`, OR an input is missing (report it, don't work around it), OR the work would touch a path outside the list, OR keeping the scene the same would need a look or control change (list it for the owner instead).

**Not in scope:** the eight owner items of FIX-BUILD-4 §4 (McVicker chip, slider maximum, jar label, etc.); step 4 (selection-budget fact sheet); new numbers or sources; refactoring the scene's drawing code.

**Commit trailer:** `Gap: owner`, cite D-77 in the body, plus the attribution lines.
