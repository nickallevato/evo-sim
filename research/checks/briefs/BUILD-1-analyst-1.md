# BUILD-1-analyst-1: the three-calculation page

**Item:** BUILD-LIST.md #1 (owner, D-77).

**Deliverable:** a static page at `docs/guide/index.html` with its formulas in `docs/guide/math.js` and tests in `docs/guide/math.test.mjs` (`node --test`, no packages).

**The three calculations** (T = years since the split / years per generation)
1. One after another: T / G_f, compared with the changes needed per lineage (`M-001`).
2. Neutral build-up, both lineages: 2·μ·L·T + 4·N_anc·μ·L, compared with observed single-letter differences between the genomes (`M-219`).
3. Selection budget: T / C, compared with (share needing selection) x (changes per lineage) (`M-801`).

**Sliders:** years since the split, years per generation, mutation rate, ancestral population, share needing selection, generations per change (G_f), Haldane's number (C). Genome length and the counting rule may be fixed or a simple choice. Buttons load Day's inputs and the critics' inputs; say whose each value is.

**Must be right**
- Never compare a per-lineage number with a two-lineage number. The existing budget board does this when Day's preset is switched to the neutral model (`docs/explain/eli-series/index.html`); do not copy that code path, and do not fix it here.
- Tests at Day's inputs (6.3e6 y, 25 y, G_f 1,322, 205e6): T = 252,000; 190.6 changes; shortfall about 1,075,000. At C = 300: 840. At μ 1.2e-8, L 3.2e9: 19,353,600 since the split; N_anc 100,000 adds 15,360,000.
- N_anc has no agreed value. Show it as contested; do not present the match with the observed count as proof.
- Take sources from `parameters.yaml`, the quotes files and the math records (grep, don't read whole). Anything without one is labelled an assumption.

**On the page:** a short plain-word question at the top; a picture that moves with the sliders for each calculation; under each, what it assumes, its weak spot, and a link to its object on the math map (`../research/math/tree.html#M-001`). End with what the page cannot show. Follow "Rules for every page" in BUILD-LIST.md. Works on a phone, by keyboard, and in light and dark.

**Allowed paths:** `docs/guide/**` only.
**Skill:** none.
**Budget:** 3 commits, 1 fix pass.
**Stop when:** the three files are committed and the tests pass, OR an input is missing (report it), OR the work would leave the allowed path.
**Not in scope:** other pages, the home page, more sliders, new checks, `master`.
**Commit trailer:** `Gap: owner` (cite D-77 in the body) plus the attribution lines. Push `origin research` only.
**Report:** at most 300 words: commits, test output, values labelled as assumptions, anything you could not view in a browser.
