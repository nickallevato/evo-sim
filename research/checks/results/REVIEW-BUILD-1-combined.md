# REVIEW-BUILD-1-combined: the three-calculation page

Reviewer: fresh reviewer instance (Paperclip EVOA-160), 2026-12-27. Brief: `research/checks/briefs/BUILD-2-reviewer-1.md` (b964b3d). Build item 2 of `docs/research/BUILD-LIST.md` (owner, D-77). Moves no verdict field.

Reviewed: `docs/guide/index.html`, `docs/guide/math.js`, `docs/guide/math.test.mjs` at db5d2fa (formulas ddcb16b). Tools: Node v24.20.0, Google Chrome 148 headless (Playwright), on the workstation (one process, under a minute).

**Overall:** the maths is right as written. No per-lineage number is ever set against a two-lineage one, and the tests pass. But calculation 2 compares numbers counted over different genome lengths. Its critics' value for N_anc picks one of two Yoo figures, is not rescaled, and is not a critic's figure. The selection-budget slider cannot reach the critics' position. Calculation 1 opens with a premise Day rejects. Nothing is a BLOCKER: each fix is one edit to the page or to `math.js`.

| Severity | Count | Ids |
|---|---|---|
| BLOCKER | 0 | |
| MAJOR | 5 | B2-01 to B2-05 |
| MINOR | 11 | B2-06 to B2-16 |
| NIT | 8 | B2-17 to B2-24 |

## 1. Maths

**Tests.** `node --test docs/guide/math.test.mjs`: 12 tests, 12 pass, 0 fail.

**Formulas against the map.**
- Calculation 1, `sequential()`: T / G_f, then needed ÷ fits. This is M-001 (`F_max = t_div·d / (g_len·G_f)`) in its 3.0 form, which has no d term (M-001 statement: "3.0 252,000/1,322 = 190.6 with no d term"). Matches.
- Calculation 2, `neutral()`: 2μLT + 4N_anc·μL. This is M-219 (`D = 2μT + θ_anc`, θ = 4N_e·μ per site) multiplied by L. Both terms are pairwise, and so is the observed count. Matches the object, but see B2-01 for the L that multiplies it.
- Calculation 3, `haldane()`: T / C against share × required. This is M-801 (30 / 0.10 = 300 generations per selected substitution; the bound applies to selected substitutions only). Matches.
- **Scope.** `compare()` throws on mixed scope (tested). `render()` only compares like with like: calculations 1 and 3 are per lineage (required = 410M / 2 or 35M / 2), calculation 2 is two-lineage throughout. No mixed comparison anywhere on the page.

**Recomputed at both presets** (node, from `math.js`; the page text was read back from headless Chrome and agrees):

| Quantity | Day's inputs | Critics' inputs |
|---|---|---|
| T (generations) | 252,000 | 252,000 |
| Calc 1: fits / needed / needed ÷ fits | 190.62 / 205M / 1,075,437 | 190.62 / 17.5M / 91,806 |
| Calc 2: since split / ancestral / total | 19,353,600 / 1,536,000 / 20,889,600 | 19,353,600 / 20,275,200 / 39,628,800 |
| Calc 2 as shown (L = 3.2 Gb) | observed is 1.68× expected | expected is 1.13× observed |
| Calc 2 per letter (2μT + 4Nμ against 1.23%) | 0.653% → observed is **1.88×** expected | 1.238% → observed is **0.99×** expected |
| Calc 3: budget / need selection / ratio | 840 / 205M / 244,048 | 840 / 350,000 / 417 |

Day's printed figures reproduce: 252,000 (Q18), 190.6 and 1,075,000 (Q14), 191 and 91,600 (Q17; the page prints 91,806 because Day rounds 190.6 to 191, see B2-17), and 1.44M at N 10,000 and L 3.0e9 (B6a).

**Question 1 from the brief: L = 3.2 Gb against a count made on the aligned part.** CSAC 2005's 35M and its 1.23% (`parameters.yaml` `divergence.snv_divergence_fraction.csac_2005_total`, verified) imply 35e6 / 0.0123 = 2.85 Gb compared. The page multiplies a per-letter rate by 3.2 Gb, so the expected count is about 12% too high (33% if the base is 2.4 Gb). Stating this in a note is not enough, because the error changes the result the visitor reads. At Day's inputs the page shows a 1.68× gap where the like-for-like gap is 1.88×. At the critics' inputs it shows a 13% overshoot where the like-for-like figure is a 1% match. So the error understates Day's gap and overstates the critics' miss. **What the page should do:** compare per letter, observed 1.23% against 2μT + 4N_anc·μ, so L drops out. That is how M-219's evidence (R4-B1c-B4a) and claim B4a already do it. Counts can stay as a second line ("on the 2.85 billion letters compared"). See B2-01.

**Question 2 from the brief: Yoo's 132,000, not rescaled.** "Contested" is necessary but not enough. Four things are wrong or hidden:
- (a) The data fix θ = 4N·μ, not N. Yoo's N was derived with Yoo's own μ. Multiplying it by the page's μ = 1.2e-8 gives θ × (1.2e-8 / μ_Yoo), and the direction of that error is unknown until μ_Yoo is recorded. The page says this only inside the closed "sources" box.
- (b) Yoo gives two figures (quotes-literature `## Yoo2025`): "human-chimpanzee-bonobo ancestral population size (average Ne = 198,000) is larger than that of the human-chimpanzee-gorilla ancestor (Ne = 132,000)". The page takes 132,000, the figure that lands nearest the observed value (1.24% against 1.23%), and does not say why. At 198,000 the per-letter result is 1.56%, 27% over. Which of the two belongs in a human-chimp pairwise formula depends on how Yoo's triplet analyses label the ancestor. The quoted sentence does not settle that, so the page should show both.
- (c) No critic has published this number. Claim B6a (line 39): "The critics' side has not computed the θ term from Yoo's Nₑ in print; this file's derivation is the first in the corpus."
- (d) Day's 6.3 My is Yoo's own maximum (`parameters.yaml` `t_div_years.yoo_2025`), so the page mixes Yoo's split time, Yoo's N and Kong's μ, which were calibrated separately.

**What the page should do:** label the value as the audit's reading of Yoo 2025, not rescaled; show 132,000 to 198,000 (and Hobolth's 65,000, which M-219's record reproduces); and put the "not rescaled" sentence next to the contested tag. See B2-02 and B2-03.

Out of scope, recorded for the Lead: in `parameters.yaml`, the `yoo_2025_mu_rescaling` note gives the formula N' = N_Yoo · μ_Yoo / 1.2e-8. At μ_Yoo = 2.5e-8 that gives 198,000 × 2.5 / 1.2 ≈ 412,500, but the note's worked example says "~9.5e4", which inverts the ratio. Do not copy that example onto the page.

## 2. Sources

Each default and preset was checked against its quote, parameter key or object (grep only).

| Input | Day value and source | Critics' value and source | Result |
|---|---|---|---|
| years 6.3e6 | Q18 p.11 verbatim | "same", PS-02 (derivation note 2 × 75 × 6.3e6 / 25) | ok |
| genYears 25 | Q18 | same, PS-02 | ok; note omits Day's 32.5 and 9 My (B2-18) |
| μ 1.2e-8 | B6a quote (Z22903977 p.3) | Kong 2012 (verified), "**both sides use it**" | **wrong for the critic cited:** Nesslig20 uses 75 per generation, which is 2.34e-8 per letter (PS-01; M-917). B2-03 |
| N_anc | 1e4, B6a quote | 1.32e5, Yoo (verified), "cited against Day at B6a" | **not a critic value** (B6a l.39); one of two Yoo values; not rescaled. B2-02, B2-03 |
| share | 1, Q48 / M-802 | 0.02 labelled assumption, Q122 | label ok; Q122 is a share of the *genome*, not of the differences (B2-11) |
| G_f 1,322 | Q58 p.6 verbatim | same, with a reason (M-103, M-713) | ok; should be tagged contested (B2-12) |
| C 300 | Q47 | same, M-801 positions, Nunney p.186 | ok |
| L 3.2e9 / 3.0e9 | Q135 / Z22903977 p.3 | same | ok as Day's value; wrong base for calculation 2 (B2-01) |
| required 205M / 17.5M | Q14, Q15 / Q16 | 17.5M, Q16 + PS-05 | ok |
| observed 35M | CSAC 2005 (verified), Day Q15 | | ok; aligned-base mismatch (B2-01) |

Notes checked: the 5.5 to 8 My range (Yoo, Langergraber: ok); 1.0 to 1.4e-8 (Keightley: ok, as the L1/L2 fidelity note says); Hobolth 65,000 (35,000 to 95,000) (M-219 record: ok); G_f 909 to 1,587 (ok, but Day's 1,600 from 2019 and 4,615 from the blog lie outside it, B2-18); Nunney "about 6 to 500" (M-801 record: 5.8 to 208.5 at M ≥ 0.1 and 474 to 498 at M = 0.05: ok, but split by side, B2-07). The page's ten-per-cent "close" threshold and its slider ranges are interface choices, not values, and need no source. The 840 at Day's inputs is not a Day number: grep finds no 840 in `quotes-day.md` (B2-06). Math-map links: `tree.html` reads `location.hash`, and the M-219 link opened on that object in headless Chrome.

## 3. Day-side steelman

The strongest honest case that the page under-serves Day:
- **B2-05 (MAJOR).** Calculation 1 opens: "If each change on the human line has to finish before the next one starts … This is Vox Day's MITTENS calculation." Day rejects that premise. In M-713, Day reads G_f as "a measured total throughput that already includes supply, selection and parallelism, so the transfer to humans (not the formula) is the question". The page gives this reply only under "Its weak spot", after framing the calculation in the critics' terms. The title is the owner's (BUILD-LIST item 1), so keep it, but the first sentence should state Day's reading.
- **B2-01 (MAJOR), Day's side of it.** At Day's inputs the 3.2 Gb base hides about a tenth of Day's gap (1.68× shown, 1.88× like for like). The audit's own B4a finding is a Day-side point: at N 10,000 the model gives 0.65%, half the observed 1.23%, so the match needs a large N_anc, a longer T or a higher μ. The page shows less of that point than the audit records.
- **B2-02 (MAJOR), Day's side of it.** The critics' preset uses the Yoo figure that fits best and does not show the one that overshoots (198,000 gives 1.56%). It also mixes Yoo's N with Kong's μ, so a visitor sees a near-perfect match that the sources do not yet support.
- **B2-06 (MINOR).** The calculation 3 result at Day's inputs (205M against 840, 244,048×) is the page's own construction. Day's published Haldane result is 487 against 20 million, 41,068× (Q48, M-802, with d = 0.45). The test "Day's preset reproduces his three headline numbers" counts 840 as Day's, which no quote supports.
- **B2-07 (MINOR).** Nunney's 474 to 498 generations (low mutation supply, M = 0.05) is above Haldane's 300 and is a Day-side result (M-801 record). The page files the whole "6 to 500" range under "Critics say".
- **B2-17, B2-18 (NIT).** Day's own printed 91,600 and his other values (9 My, 250 kya to 1.3 My, 32.5 years, 1,600, 4,615) do not appear.
- **What already works for Day:** Day's reply on G_f is given fairly. The empty-pipe argument (B6a) is stated in his terms. Haldane's budget "as a total for the population" is Day's reading, stated plainly. The page opens on Day's inputs.

## 4. Critic-side steelman

The strongest honest case that the page under-serves the critics:
- **B2-04 (MAJOR).** The share slider stops at 0.1%, so the selection budget can never cover the need at any setting. With 17.5M, 0.1%, 12 My, 15 years and C = 50, the page still says "1.09 times the budget". At Day's T and C = 300 the break-even share is 840 / 17.5M = 0.0048%. The critics' claim that Haldane bounds only the few selected changes (PS-04, M-801 critic position) cannot be shown at all, so the picture implies an answer the page says it does not give.
- **B2-03 (MAJOR).** "Load the critics' inputs" is mostly the audit's construction, but the labels say critics chose it. The μ line claims "both sides use it", whereas the critic quoted throughout, Nesslig20, used 75 per generation (about 2.34e-8 per letter, PS-01). The audit flags that as a diploid count, so 1.2e-8 is defensible, but as the audit's correction, not the critic's value. N_anc is the audit's (B6a l.39). Nesslig20's own published sum, 2 × 75 × 252,000 = 37.8M (PS-02), is not shown anywhere.
- **B2-01 (MAJOR), the critics' side of it.** On a like-for-like per-letter base the critics' preset matches within 1%. The page shows a 13% overshoot.
- **B2-09 (MINOR).** The inline warning "close, but that is not proof" appears only when the critics' model matches. A large gap at Day's N_anc depends on N_anc just as much and gets no warning. The caveat runs one way only.
- **B2-10 (MINOR).** Calculation 2's weak spot lists "includes differences still varying within each species". That is not a weakness of M-219 for one genome against one genome: the formula counts those differences (M-219: "differences include post-split fixations and polymorphism"). The point does bite calculations 1 and 3, where Day counts all 35M as "required fixations" but CSAC puts fixed differences at "1.06% or less" (PS-03).
- **B2-08 (MINOR).** The C slider starts at 50, so Nunney's low end (5.8) is out of reach.
- **B2-12, B2-13 (MINOR).** G_f carries no "contested" tag, although the page calls its transfer "the dispute". At the critics' inputs, calculation 1 shows 91,806× with no inline note that critics reject this G_f, so it can read as a concession.
- **What already works for the critics:** the 410M mixing of letters and stretches is offered as a choice with PS-05. The selected-only reading of Haldane, the hard-selection condition and Nunney are stated. The critics' value for share is honestly marked as an assumption. The page states plainly that the sliders do not show whether humans would evolve.

**Winner implied?** No banner, and the ratio sentences are symmetric ("X is N times Y"). Two places lean, in opposite directions: B2-04 leans against the critics (the budget can never suffice), and B2-02 leans toward them (a picked best-fit N_anc). Fixing both removes the lean.

## 5. Plain wording and page rules

Checked against "Rules for every page":
- **Plain words first:** mostly met. "aligned part", "recombine", "pedigree rate" and "θ" are unexplained (B2-22).
- **No winner banner:** met (see above).
- **Sliders count changes, not whether humans evolve; say so:** met (top note and "What this page cannot show").
- **Two questions apart:** met (Question A / Question B headings).
- **Every default names its source, assumptions labelled, contested shown with both sides:** partly met. B2-02, B2-03, B2-11 and B2-12.
- **Static HTML, CSS and JS, no build step, no tracking:** met. One `math.js` script; the page makes no network requests and states this.

Rendering (headless Chrome 148, file URL):
- No console errors.
- At 375 px, no horizontal scroll in light or dark, and the text is readable.
- Keyboard: the skip link comes first, then the theme toggle, the two preset buttons, then each slider and its "sources" summary in order. Arrow keys move the sliders, and doing so sets "Showing your own values". `:focus-visible` has an outline.
- Contrast: --ink2 on the panel is about 7:1 (light) and 8.5:1 (dark), and the bars are at least 3:1.
- Problems found: the sticky panel on desktop takes about 580 of 900 px (B2-15); four live regions announce on every slider step (B2-16); the log scale is not explained in visible text (B2-14); and the B2-19 to B2-24 nits.

## Findings

| Id | Sev | Area | Finding | Fix (one line) |
|---|---|---|---|---|
| B2-01 | MAJOR | maths | Calc 2 multiplies by L = 3.2 Gb but the 35M was counted on about 2.85 Gb (35M / 1.23%); expected is about 12% high, so the gap shows as 1.68× not 1.88× (Day) and a 1.13× overshoot not 0.99× (critics) | Compare per letter: 2μT + 4N_anc·μ against 1.23% (`snv_divergence_fraction.csac_2005_total`), as B4a does; give counts on the 2.85 Gb compared |
| B2-02 | MAJOR | sources | N_anc critics' value 132,000: one of two Yoo values (198,000 gives 1.56% against 1.23%), chosen without a reason; not rescaled to μ = 1.2e-8, caveat hidden in "sources"; mixes Yoo's T and N with Kong's μ | Show 132,000 to 198,000 (and Hobolth 65,000) as a range; put "Yoo's figure uses Yoo's own mutation rate and has not been converted" next to the contested tag |
| B2-03 | MAJOR | fairness | "Critics' inputs" attributes audit constructions to critics: μ "both sides use it" (Nesslig20 used 75 per generation, PS-01), N_anc (B6a l.39: no critic in print); Nesslig20's own 37.8M (PS-02) not shown | Label each such value "audit's reading" with its basis, fix the μ source line, and note Nesslig20's published sum |
| B2-04 | MAJOR | fairness | Share slider floor 0.1%: the budget can never cover the need at any setting (best 1.09× short); break-even at Day's inputs is 0.0048% of 17.5M | Log-scale share slider down to 0.0001% (or a "selected changes needed" count) and print the break-even share |
| B2-05 | MAJOR | fairness | Calc 1 opens by attributing "each change has to finish before the next starts" to Day; Day reads G_f as measured total throughput including overlap (M-713) | Keep the owner's title; first sentence gives Day's reading, then "critics read this as one change after another" |
| B2-06 | MINOR | sources | Calc 3 at Day's inputs (840, 244,048×) is a page construction; Day's published result is 487 against 20M, 41,068× (Q48, M-802); test name calls 840 Day's | Add one line giving Day's published figure; rename the test |
| B2-07 | MINOR | fairness | Nunney 474 to 498 (M = 0.05) is a Day-side result but filed under "Critics say" | Split: "about 6 to 210 with high mutation supply; about 470 to 500 with low supply (M-801 record)" |
| B2-08 | MINOR | fairness | C slider starts at 50, so Nunney's low end (5.8) is out of reach | Set min to 5 |
| B2-09 | MINOR | fairness | "Not proof" warning shows only when the critics' model matches; a large gap at Day's N_anc gets none | Always show one sentence: "this result moves with N_anc, which is not agreed" |
| B2-10 | MINOR | maths | Calc 2 lists within-species variation as a weak spot, but M-219 counts it; it matters for calcs 1 and 3 (fixed ≤ 1.06%, PS-03) | Move the sentence to the "What counts as a change" note |
| B2-11 | MINOR | sources | Q122's 2% is a share of the genome ("adaptive space"), not of the differences needing selection | Say so in the critics' source line for share |
| B2-12 | MINOR | page rule | G_f transfer is "the dispute" but G_f has no contested tag | Tag G_f contested; critics: no value, reject the transfer |
| B2-13 | MINOR | fairness | At the critics' inputs, calc 1 shows 91,806× with no note that critics reject G_f | Add one muted line in calc 1's result when the critics' inputs are loaded |
| B2-14 | MINOR | wording | Log-scale bars in calcs 1 and 3: 417× looks like 2×; the scale is explained only in the aria-label | Add a visible caption: "each step is 1,000 times the last" |
| B2-15 | MINOR | layout | Sticky panel at ≥ 62rem covers about 580 of 900 px, leaving little room for the pictures (worse on 768 px screens) | Make it sticky only when the viewport is at least about 1,000 px tall, or drop sticky |
| B2-16 | MINOR | a11y | Four aria-live regions announce on every slider step | Keep one debounced live summary; remove aria-live from res1 to res3 |
| B2-17 | NIT | sources | Page shows 91,806× where Day printed 91,600× (he rounds fits to 191) | Add "Day rounds to 191 and prints 91,600" |
| B2-18 | NIT | sources | Notes omit Day's 9 My (2019), 250 kya to 1.3 My (2026-05-07), 32.5 years, G_f 1,600 and 4,615 | Add them to the notes |
| B2-19 | NIT | a11y | Theme button does not expose its state | Add aria-pressed or show the current theme in the label |
| B2-20 | NIT | page | Without JavaScript the controls are empty | Add a `<noscript>` line |
| B2-21 | NIT | wording | Header says "draft, not yet reviewed" | Update after the fix pass |
| B2-22 | NIT | wording | "aligned part", "recombine", "pedigree rate" and θ unexplained | Add a few plain words or a hover gloss |
| B2-23 | NIT | layout | "17.5 million: single letters only" is cut off at the three-column desktop width | Shorten the option text or widen the column |
| B2-24 | NIT | a11y | Slider touch height 28 px | Use min-height 44 px on touch screens |

## Not checked

- How Yoo 2025 labels its ancestral populations per triplet analysis (the full text is not consulted here). That is why B2-02 asks for both values, not one.
- μ_Yoo, which is still the open item in `parameters.yaml`.
- Screen-reader output itself; only the ARIA structure was inspected.
- Real phones; only a 375 px emulated viewport was tested.

## Review resolution

Fix pass and redesign: Paperclip EVOA-161, brief `research/checks/briefs/BUILD-3-analyst-1.md` (1897e7f), 2026-12-27. The page is now one question per screen (owner-approved layout); files `docs/guide/index.html`, `math.js`, `math.test.mjs`. `node --test docs/guide/math.test.mjs`: 15 tests, 15 pass. "Gone" means the redesign removed the cause.

| Id | Sev | Resolution |
|---|---|---|
| B2-01 | MAJOR | Fixed. `neutral()` now compares per letter, 2μT + 4N_anc·μ against 1.23% (`snv_divergence_fraction.csac_2005_total`), shown as differences per 1,000 letters (12.3 seen). Genome length is no longer an input. Tests: Day's inputs 0.653%, seen is 1.88× expected; N_anc 132,000 gives 1.238%, 198,000 gives 1.555%. Counts appear in "Where this comes from" on the 2.85 billion letters compared. |
| B2-02 | MAJOR | Fixed. Both Yoo figures are one-tap chips beside the slider ("Yoo 132,000", "Yoo 198,000"), with the visible note "Yoo's: our reading, not converted to this mutation rate" under the "contested" tag; the sources give Hobolth's 65,000 and say the conversion's direction is unknown and that Yoo's N, Kong's μ and 6.3 My are mixed. The preset keeps the lower figure and says so. |
| B2-03 | MAJOR | Fixed. Button renamed "Critics' objections" (each changed value applies a critics' objection; values that are ours say so). μ and N_anc carry kind `ours` with their basis; the μ source now cites Nesslig20's 75 per generation (PS-01) and his 37.8 million (PS-02). |
| B2-04 | MAJOR | Fixed. The share slider is log-scaled from 0.0001% to 100%; a "Break-even" chip sets the share at which the budget just covers the need, and the answer prints it ("covers them while at most 0.0048% need selection" at Day's time, C 300, 17.5 million). Test added. |
| B2-05 | MAJOR | Fixed. Screen 1 is titled "At the pace measured in bacteria"; its first sentence gives Day's reading (a measured pace that includes all effects), then "Critics read it as one change at a time". |
| B2-06 | MINOR | Fixed. Screen 3 sources give Day's published 487 against 20 million (Q48, M-802) and say the 840 is this page's 252,000 ÷ 300; the test is renamed. |
| B2-07 | MINOR | Fixed. Nunney split by side in "Why people disagree" and the C note: about 6 to 210 with plentiful mutations (critics' side), about 470 to 500 when scarce (Day's side). |
| B2-08 | MINOR | Fixed. C slider minimum is 5. |
| B2-09 | MINOR | Fixed. Screen 2's answer always ends "This moves with the ancestral population, which is not agreed", at any value. |
| B2-10 | MINOR | Fixed. The within-species point is gone from calculation 2; it now sits in "What counts as a change" (screens 1 and 3), with the 1.06% fixed figure (PS-03). |
| B2-11 | MINOR | Fixed. The 2% source says it is a share of the genome, not of the differences, so only a stand-in (Q122). |
| B2-12 | MINOR | Fixed. G_f ("Generations per change") carries a visible "contested" tag. |
| B2-13 | MINOR | Fixed. The always-visible note under the G_f slider reads "critics give no number: they reject this pace for humans", so it shows whichever numbers are loaded. |
| B2-14 | MINOR | Gone. All bars are linear; a bar too small to see is a sliver with its number beside it. |
| B2-15 | MINOR | Gone. No sticky panel; each screen fits one view at 1366×768 and 390×844 with everything closed (checked in headless Chrome, light and dark). |
| B2-16 | MINOR | Fixed. One polite live region, updated 0.7 s after the last change; answers are not live. |
| B2-17 | NIT | Fixed. Screen 1 sources: Day rounds 190.6 to 191 and prints 91,600; the page shows about 91,800. |
| B2-18 | NIT | Fixed. Notes add 9 My (2019), 250,000 to 1.3 million (2026-05-07), 32.5 years, G_f 1,600 and 4,615, with their parameter keys and "unverified" where the key says so. |
| B2-19 | NIT | Fixed. Theme button "Dark" carries aria-pressed. |
| B2-20 | NIT | Fixed. `<noscript>` message. |
| B2-21 | NIT | Fixed. Footer: "Draft for the owner, revised after review (2026-12-27)". |
| B2-22 | NIT | Fixed. "Aligned part", "recombine", "pedigree rate" and θ are explained in plain words where they appear, all inside the closed parts. |
| B2-23 | NIT | Gone. The select options are short ("Single letters only: 17.5 million") and sit in "More numbers". |
| B2-24 | NIT | Partly fixed. Presets, Back/Next and theme buttons are 44 px high; chips and disclosure links are 34 to 36 px and sliders 32 to 36 px, a trade-off to keep each screen in one view at 390×844. |

Not changed: the `yoo_2025_mu_rescaling` worked example in `parameters.yaml` (out of scope; not copied to the page).
