# BUILD-4: fix pass on the guide scene (analyst, 1)

**Gap item:** `owner` (D-77), build item 3a step 2. No verdict field moves.

**Deliverable:** `docs/guide/scene.html` with the wording and maths fixes of `research/checks/results/REVIEW-BUILD-4-combined.md` (a9d238b), plus `research/checks/results/FIX-BUILD-4.md`, which has:
1. **Review resolution:** every MAJOR and MINOR (B4-01 to B4-19) and each NIT by id: fixed (commit, line), listed for the owner, or not taken (one line of reason).
2. **Finished-only count** (BUILD-LIST "Maths the guide needs", row 1): a short derivation of the expected number of *finished* differences against "at most 1.06%" (CSAC 2005; M-010, M-201, M-202, M-203), and what using 10,000 for the chimps' side does. Cite the review's §1.1; recompute only what the review did not.
3. **McVicker 2009** (BUILD-LIST row 2, `gaps.md` GAP-06): check the 99,000 (74,000 to 140,000) in the paper's own text, with a verbatim quote and locator, and say in one line whether the scene should offer it. If the paper is not held and is not open access, write "not held" and stop on this part (no paywall bypass; any fetch goes in its own new directory under `sources/raw/`, read, never run).
4. **For the owner:** a list of the findings that change the look or add a control (below), each with the review's proposed fix in one line.

**Ruling (lead, the one ruling for the finished-only conflict, §3 end of the review):** take B4-01 as written. The unfinished count comes from the same data as the target (CSAC's measured share), so both sides of the comparison use one number; this gives Day's point its fair size (a few points his way), not a reversal. Take B4-02, B4-03 (delete the critics' cross) and B4-04 with it. Show the live numbers if that is a text change only.

**What is yours (wording and maths, no change to the look):** B4-01 to B4-06, B4-08, B4-11 to B4-17, B4-19 (only the scene's own text; `math.js` is step 3), B4-20, B4-22, B4-23, and the text parts of B4-09 (the converted values 137,500 and 206,000 in labels and notes, "(with its own split time)") and B4-10 (headline and body text).

**List for the owner, do not build:** B4-07 (a new grey "–" row state), B4-09's slider maximum and chip changes, B4-10's moving of the jar label on phones, B4-18 (phone overlap), B4-21 (new "Day: 1,322" chip). If a wording fix turns out to need a layout change, list it here instead.

**Allowed paths:** `docs/guide/scene.html`, `research/checks/results/FIX-BUILD-4.md`, and one new fetch directory under `sources/raw/` (gitignored, never committed). Nothing else: not `math.js`, `math.test.mjs`, `index.html`, claim files, `objects.yaml`, records.

**Skill:** `fix-pass` (the scene, not an R4 check; no post hoc runs needed).

**How to check:** open the page in a browser before and after. Use the shortcuts in `BUILD-4-reviewer-1.md` ("How to look"), at 1366x768 and 390x844. The page must look and move the same, apart from the changed text and numbers. Expected after B4-01: 70.5% at 65,000 in finished-only; "more ancestors" gives 130,000 in both modes. Say in the report what you saw.

**Budget:** at most 3 commits. Fix passes left: 2. Report at most 300 words.

**Stop when:** both files are committed and pushed to `research`, OR an input is missing (report it, don't work around it), OR a fix would touch a path outside the list.

**Not in scope:** new controls, layout or style changes, `math.js` and its tests (step 3), the selection-budget fact sheet (step 4), new simulations, pushes to `master`.

**Commit trailer:** `Gap: owner` (cite D-77 in the body) plus the attribution lines your issue gives you.
