# Brief: math-tree map v2 mock-ups with reading-level switches (owner, 2026-12-10, D-47)

Owner, verbatim: "more, and build some ELI5 and ELI12 ELI15 and ELI21 'level switches' and make it more 'aehstic' and visually easting to understand (mock a couple)"

## Deliverable: mock-ups only (the owner picks one; then the real generator is updated)
Three self-contained HTML mock-ups, each a different visual direction, written to the scratchpad dir named in the
task prompt (not the repo): `mock-a.html`, `mock-b.html`, `mock-c.html`, plus `NOTES.md` (one paragraph per mock:
idea, strengths, costs to build for all 162 objects).
- Each mock uses REAL data for one slice of the tree: one load-bearing branch with its sub-claims and roughly
  8-12 math objects (pick the slice that best shows tiers, rooting, gaps and both sides' arguments), pulled from
  the files of record with `research/tools/math_trace.py` / `arg_map.py` / `math_tree_html.py` helpers.
- Each mock has a 4-way level switch **ELI5 / ELI12 / ELI15 / ELI21** that changes the whole page, not just
  the panel text: labels, legend, what is shown (ELI5: plain icons and "how sure are we" without tier codes;
  ELI21: full ids, tiers T0-T4, rooting R0-R3, gaps, formulas, R4 check ids, paper keys), and the explanation
  of each node/object. Write the explanations for the slice at all four levels.
- "More": each mock adds at least one new way in beyond the tree, e.g. follow one argument from a speaker's quote
  -> the math object -> the paper -> the simulation/record -> the verdict; a progress view (how much of the math is
  rooted and simulated, per branch); a guided tour. Say which in NOTES.md.
- Aesthetic: deliberate typography, colour and spacing; calm, legible, beautiful; light and dark; phone-friendly;
  pan/zoom/click still work. No CDN or external resources (inline everything). Colours for tiers/rooting must be
  colour-blind safe and never encode a side (no red-for-Day / green-for-critics).

## Content rules (hard rules apply)
- Neutral (hard rule 1): explanations describe what the math says and what each side claims, with equal care;
  verdicts only as recorded in the claim files / objects.yaml. Quotes verbatim (truncate with an ellipsis only).
- ELI5/12 simplifications must stay true; never state a number or a verdict the files of record do not give.
  Reuse wording from `docs/explain/` where it fits.
- Workstation: one process, <500 MB, <1 min per command. No compute hosts.
- Do not edit or commit any repo file. Report <= 300 words: the three directions in one line each, the slice
  chosen, what was verified (e.g. headless screenshot), limitations.
