# BUILD-4: review of the guide scene (reviewer, 1)

**Gap item:** `owner` (D-77), build item 3a step 1. No verdict field moves.

**Deliverable:** `research/checks/results/REVIEW-BUILD-4-combined.md`, one combined review (D-40) of `docs/guide/scene.html`: correctness, Day-side and critic-side sections of equal depth, findings as BLOCKER / MAJOR / MINOR / NIT, each with the exact wording or formula you would put in its place.

**Allowed paths:** that file only. Do not edit the scene.

**Skill:** none.

**How to look:** open the page in a browser; go through the four story parts, then "free play" on both sides, "Make it work", "Finished only" and the three tabs. Shortcuts: `#lab,<day|crit>,<time 0-1>,<presses of Make it work>,<finished only 0/1>,<break|args|math>`, and `#day,0.5`, `#pull,1`, `#chance,0.6`, `#crowd,198000`. Sizes 1366x768 and 390x844.

**Questions to answer:**
1. **Finished only.** The scene drops the last 40,000 generations of new changes on each side, keeps all the older variation, and lowers the target from 35 million to 30.2 million (CSAC 2005, at most 1.06% fixed; M-010). Derive the expected number of finished differences yourself. Is lowering the target right? Is keeping all the older variation right? What does using 10,000 for the chimps' side do? What would Day object to? With the target left at 35 million, 65,000 ancestors gives 67% rather than 77%, and 10,000 gives 45% rather than 53%.
2. **Both cases** (the "Both arguments" tab and the story notes). Would Day accept the summary of Day's case, and the critics theirs? Check against the claim files B6a, B6 and A2e and quotes by id. Is any strong reply missing?
3. **"What breaks?"** Is each tick and cross right, at the default and for every "Make it work" way? Are the bands (35,000 to 198,000 ancestors, 64 to 90 changes per baby, 5.5 to 8 million years) sourced?
4. **Ancestors.** 198,000 is Yoo 2025's human-chimp-bonobo ancestor and overfills the jar (about 126%); 132,000 is the older one shared with gorillas and lands near 100%. Is that said clearly enough that nobody takes the near-match for proof?
5. **Links.** Does each maths link open the entry that supports the number beside it?
6. **Numbers.** Recompute every number shown, and compare with `docs/guide/math.js`.
7. **As a visitor:** what is confusing, dull or slanted?

**Budget:** 1 commit. Report at most 300 words.

**Stop when:** the file is committed and pushed to `research`, or an input is missing.

**Not in scope:** new simulations, new sources, `docs/guide/index.html`, other nodes.

**Commit trailer:** `Gap: owner` (cite D-77 in the body) plus the attribution lines your issue gives you.
