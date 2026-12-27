# BUILD-2-reviewer-1: combined review of the three-calculation page

**Gap item:** BUILD-LIST.md #2 (owner, D-77): one combined review of item 1. Moves no verdict field.

**Deliverable:** one file, `research/checks/results/REVIEW-BUILD-1-combined.md`. It reviews `docs/guide/index.html`, `docs/guide/math.js` and `docs/guide/math.test.mjs` (commits ddcb16b and db5d2fa). Its sections:
1. **Maths:** each formula against its math-map object (M-001, M-219, M-801; grep `docs/research/math/objects.yaml` and `records/`). Check that per-lineage and two-lineage numbers are never compared with each other. Re-run `node --test docs/guide/math.test.mjs`. Recompute the numbers at both presets.
2. **Sources:** each default and preset value against its quote id, parameter key or object. Grep `sources/quotes-*.md` and `parameters.yaml`; do not read them whole. Any value with no source must be labelled an assumption on the page.
3. **Day-side steelman** and 4. **critic-side steelman**, of equal depth (hard rule 1). Is each side's position shown at its strongest? Is any preset, label or wording unfair to either side? Is a winner implied anywhere?
5. **Plain wording and page rules:** "Rules for every page" in `docs/research/BUILD-LIST.md`. Also check phone width, keyboard use, and light and dark modes (headless Chrome is fine).

Label every finding BLOCKER, MAJOR, MINOR or NIT, give it an id (B2-01, ...), and say the fix in one line.

**Look at these two in particular:**
- The observed 35M single-letter differences were counted on about 2.4 to 2.85 Gb. The expected count uses L = 3.2 Gb. The page states this but does not adjust for it. Is that fair, and what should the page do?
- N_anc: Yoo 2025's 132,000 has not been rescaled for the mutation rate. Is the "contested" treatment enough?

**Allowed paths:** `research/checks/results/REVIEW-BUILD-1-combined.md` only. Do not edit the page: the fixes are a separate task.
**Skill:** none. Use `review-correctness` and `review-steelman` as guides for depth only.
**Budget:** 2 commits, 0 fix passes (this is the review).
**Stop when:** the review file is committed, OR an input is missing (report it), OR the work would touch a path outside the list.
**Not in scope:** fixing the page; the old budget board in `docs/explain/eli-series/`; new checks; other pages; `master`.
**Commit trailer:** `Gap: owner` (cite D-77 in the body) plus the attribution lines. Push `origin research` only.
**Report:** at most 300 words: the commit, a count of findings by severity, the top three findings, and anything you could not check.
