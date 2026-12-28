# BUILD-6: fact sheet for the selection-budget scene (analyst, 1)

**Gap item:** `owner` (D-77), build item 3a step 4. No verdict field moves.

**Deliverable:** one page, `docs/guide/facts/selection-budget.md` (at most 80 lines, plain words, no design), that the owner and Claude can build the selection-budget scene (step 5) from. It has four parts:
1. **Each number** the scene would use, one row each: value, what it means in plain words, source with locator (quote id `Q..`, object id `M-..`), and whose number it is (Day, critics, both, published study). At least: Haldane's 300 generations per selected change (say "300, as reported by Nunney 2003"; Haldane 1957 itself is not held), the 30 N cost and 10% budget behind it (M-801), Day's 325,000 generations, his d = 0.45 and the 146,250 / 487 / 1,083 that follow, his 20 million and 205 million counts and the 41,068-fold shortfall (M-802), and the share of changes that needed selection (`math.js` `INPUTS.share`). Check each number against `docs/guide/math.js` (`haldane()`), `objects.yaml`, `records/M-801.json`, `M-802`, `M-803` and the quotes files; where they disagree, list it, don't pick.
2. **Each side's case in two sentences:** Day (the budget limits *selected* changes; humans could fix only about 1,083, or 487 with d) and the critics (most differences are neutral and need no selection budget; Nunney 2003 finds the cost lower for M > 1/2 and absent under soft selection; Hancock; Keightley 2012; M-803). Equal length and care for both (hard rule 1). Say where the audit rates a point contested and what d does (M-802: applying d to a death budget is an extra step).
3. **What a visitor could change** in the scene: the input, its range with a source for each end, and what the picture would show change. Keep the two questions apart (build list rule): "can this many changes build up" is the jar scene; this scene asks "can this many be *selected*".
4. **Open points:** anything the scene would need that no committed source gives (name it; do not fetch or compute it).

**Allowed paths:** `docs/guide/facts/selection-budget.md`. Nothing else: not `scene.html`, `math.js`, `index.html`, claim files, `objects.yaml`, records, `parameters.yaml`, quotes files.

**Skill:** none (a fact sheet from committed sources). No computation beyond checking quoted arithmetic by hand or with one `node -e` line.

**Budget:** at most 2 commits. Fix passes left: 2. Report at most 300 words.

**Stop when:** the file is committed and pushed to `research`, OR a number has no committed source (list it under Open points and stop there for that number), OR the work would touch a path outside the list.

**Not in scope:** the scene itself (step 5, owner with Claude); new sources, fetches or Haldane 1957; M-604 (sweeps at once, item 4); any change to `math.js`; the eight owner items of FIX-BUILD-4 §4.

**Commit trailer:** `Gap: owner`, cite D-77 in the body, plus the attribution lines.
