# BUILD-7: build the eight approved scene items (analyst, 1)

**Gap item:** `owner` (D-77, D-78), build item 3a step 4b. No verdict field moves.

**Deliverable:** `docs/guide/scene.html` with all eight items of `research/checks/results/FIX-BUILD-4.md` §4 built, as the owner approved them (D-78, 2026-12-28: "all changes approved"):
1. **B4-07:** a grey "–" row in "What breaks?" for the critics whenever ancestors ≠ 65,000: "– Critics give no number for ancestors; this one is not theirs."
2. **B4-09:** ancestor slider maximum 220,000; chips at 137,500 and 206,000 (Yoo, converted ×1.042). The story dial must no longer clamp at 200,000.
3. **B4-10:** on phones, the jar label goes below the jar. The headline becomes "It fits, with the wrong ancestor" (two lines on phones is fine).
4. **B4-18:** on phones (check 390x844 at least), the jar and its label no longer overlap the Part 4 story text.
5. **B4-21:** a "Day: 1,322" chip on the pace knob that sets the pace to exactly 1,322.
6. **B4-04 (part):** a visible line under "Finished only": "Takes today's unfinished changes out of both the jar and the line." (replaces the hover title).
7. **B4-15 (part):** the critics' line in Part 3: "Mansfield: the pipeline was already full at the split" (claim B6), with room for it on desktop and phone.
8. **McVicker 2009:** a "2009 study, with selection: 99,000" ancestor chip (source and range as in FIX-BUILD-4 §3).

Every new number takes its value from `docs/guide/math.js` (one set of numbers, step 3); every chip names its source on click, like the existing chips. Add a test in `docs/guide/math.test.mjs` for any number the scene now shows that no test covers (the fill at 99,000, 137,500, 206,000 and 220,000 in both modes; the 1,322 pace). Keep everything else the same: look, wording, behaviour.

Also write `research/checks/results/BUILD-7-items.md` (at most 30 lines): each item, what was built, its test (if any), and what you saw in the browser at desktop and 390x844, including each state you looked at in motion.

**Allowed paths:** `docs/guide/scene.html`, `docs/guide/math.js`, `docs/guide/math.test.mjs`, `research/checks/results/BUILD-7-items.md`. Nothing else: not `index.html` (rejected; keep the old exports so it does not break), `BUILD-LIST.md`, `FIX-BUILD-4.md`, claim files, `objects.yaml`, records, `parameters.yaml`, README.

**Skill:** none (code and tests). Tests: `node --test docs/guide/math.test.mjs` locally (small, allowed). Look at the page in a headless browser if one is available; if not, say so.

**Budget:** at most 3 commits. Fix passes left: 2. Report at most 300 words.

**Stop when:** all eight items are built, tests pass, and the commits are pushed to `research` (not `master`: the Lead merges after review, D-78), OR an item can't be built as written without changing something else a visitor sees (stop on that item, list it, build the rest), OR the work would touch a path outside the list.

**Not in scope:** the selection-budget scene (step 5, owner with Claude); other wording or look changes; new sources or fetches; M-604; anything in `docs/guide/facts/`.

**Commit trailer:** `Gap: owner`, cite D-77 and D-78 in the body, plus the attribution lines.
