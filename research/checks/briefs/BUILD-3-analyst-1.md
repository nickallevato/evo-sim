# BUILD-3-analyst-1: make the page easy to use, and apply the review

**Item:** BUILD-LIST.md #2 (fixes) and #3 (owner's feedback). The owner tried the page on 2026-12-27 and said: "hard to read/use". They approved the layout below. This is a rework of `docs/guide/`, and it is also the fix pass for `research/checks/results/REVIEW-BUILD-1-combined.md`.

**Why it was hard:** nine controls with small print at once; a sticky panel covering about two thirds of a desktop window; symbols in the running text; long paragraphs around each picture; log-scale bars that make 417x look like 2x. It reads as a worksheet. It should feel like a museum exhibit.

## Layout the owner approved
One question per screen, one big picture, one or two sliders, a one-sentence answer.

```
 Is there enough time?                     1 of 3

 IF CHANGES HAPPEN ONE AFTER ANOTHER

   Fit in the time    | 191
   Needed             ################ 205 million

   Time since the split       ---o-----  6.3 million years
   Generations per change     --o------  1,322

   "At this pace, about 191 changes fit."

   [ Day's numbers ]  [ Critics' numbers ]
   > Why people disagree   > Where this comes from

   <- Back                                  Next ->
```

| Screen | Sliders in view | Under "More numbers" (closed) |
|---|---|---|
| 1 One after another | time since the split; generations per change | years per generation; what counts as a change |
| 2 Built up by chance | time since the split; ancestral population | years per generation; mutation rate |
| 3 Selection budget | time since the split; share of changes that needed selection | years per generation; Haldane's number; what counts as a change |
| Last: all three together | none | none; the three results side by side, what the page cannot show, no winner |

- Values carry over between screens. The heading in the sketch is a layout guide: word screen 1 so it does not give Day a premise he rejects (B2-05).
- **Fits one view** at 1366x768 and at 390x844 with everything closed: heading, picture, sliders, answer, and Back/Next, no scrolling. No sticky panel.
- **Few words:** at most about 60 words of running text per screen with everything closed. No symbols (G_f, mu, N_anc, theta), source ids or formulas there; put them inside the closed parts. A plain name for every slider.
- **Honest pictures:** plain linear bars. If one is too small to see, let it be a sliver with its number beside it. No log scale.
- The line "This counts changes that fit in the time. It does not show whether humans would evolve" stays visible on every screen, in short form. "Can build up" (screens 1, 2) and "can be selected" (screen 3) stay apart.
- "Contested" and "our assumption" tags stay visible beside the slider they belong to; they are not hidden in a closed part.
- Back/Next are real buttons, each screen has its own link (`#1`, `#2`...), focus moves to the new heading, the browser Back button works. Large touch targets. Light and dark. With no JavaScript, a short message.

## Review fixes
Answer every B2 id. All 5 MAJOR and 11 MINOR are fixed, or marked "gone" where the redesign removes the cause; NITs where cheap. For the maths:
- **B2-01:** compare per letter, 2*mu*T + 4*N_anc*mu against 1.23%. Test values: Day's inputs 0.653% (observed is 1.88x expected); N_anc 132,000 gives 1.238%; 198,000 gives 1.555%. For visitors, say it as "differences per 1,000 letters" (12.3 observed) or as a per cent, whichever reads better. Genome length is then no longer a control.
- **B2-02, B2-03:** show both Yoo figures and that they are not converted to this mutation rate; label the audit's own readings as ours, not the critics'. If "Critics' numbers" is not a true name for the button, use a truer one.
- **B2-04:** the share slider reaches low enough to show the budget covering the need (break-even at Day's time and 300 is 0.0048% of 17.5 million).
- Do not copy the worked example in the `yoo_2025_mu_rescaling` note in `parameters.yaml`; it looks inverted. Out of scope here.

**Must stay right:** never compare a per-lineage number with a two-lineage number; keep `compare()` and its test. Update tests for the per-letter comparison and the break-even share. No new source values without a locator.

**Check before reporting:** screenshots in headless Chrome of every screen at 1366x768 and 390x844, light and dark, both presets on screen 2; look at them against the list above and fix what fails. Do not commit screenshots.

**Allowed paths:** `docs/guide/**`; plus one "Review resolution" section appended to `research/checks/results/REVIEW-BUILD-1-combined.md` (one line per B2 id).
**Skill:** none.
**Budget:** 3 commits, 1 fix pass.
**Stop when:** the page, tests and resolution section are committed and the tests pass, OR an input is missing (report it), OR the work would leave the allowed paths.
**Not in scope:** new calculations, other pages, the home page, `parameters.yaml`, `master`.
**Commit trailer:** `Gap: owner` (cite D-77 in the body) plus the attribution lines. Push `origin research` only.
**Report:** at most 300 words: commits, test output, words per screen, whether each screen fits both sizes, any B2 id not fixed and why.
**After this:** Lead checks it in Chrome against the layout list, then the owner tries it again. No second full review.
