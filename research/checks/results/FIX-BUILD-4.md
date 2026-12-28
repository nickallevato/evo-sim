# FIX-BUILD-4: fix pass on the guide scene

Analyst, 2026-12-28 (Paperclip EVOA-170). Brief: `research/checks/briefs/BUILD-4-analyst-1.md` (5d7cd5c). Review answered: `research/checks/results/REVIEW-BUILD-4-combined.md` (a9d238b). Build item 3a, step 2 (`docs/research/BUILD-LIST.md`; owner, D-77). No verdict field moves. Scene commit: **62c9a94**. Line numbers below are `docs/guide/scene.html` at 62c9a94.

Lead ruling applied: B4-01 taken as written (one number for the unfinished count, from the same CSAC data as the target), with B4-02, B4-03 (the critics' cross deleted) and B4-04. The ancestors-tab numbers are computed live, which needed only a text change (ARG entries became functions).

## 1. Review resolution

| Id | Sev. | Outcome | Where (62c9a94) | Note |
|---|---|---|---|---|
| B4-01 | MAJOR | fixed | l.51-56, 206, 215 | `POLY = SEEN − SEENFIN` = 4.84M; `LAG() = POLY/(2μL)` = 70,833 generations at 1.2e-8. `doneL`/`pendL` use `LAG()`. In `ways()` the lag uses the default rate. "Faster mutation" is now solved exactly. It is the same in both modes, 103.0 per baby; before, finished-only gave 99, because the old formula was not exact in that mode. The maths row reads "the last 70,833 have not finished: today's variation, CSAC 2005" and links M-201 and M-010. The 1-in-20,000 row is labelled "With 10,000 ancestors" (l.217). |
| B4-02 | MAJOR | fixed | l.251 | Key parts are now shares of `goal`, so they add up to the headline. |
| B4-03 | MAJOR | fixed | l.222 | Wording as proposed. The `else C0.push(...)` branch is deleted. Finished-only now gives the critics ✔. |
| B4-04 | MAJOR | fixed, wording shortened | l.196-199 | Live numbers. Day replies: "Take them out and the jar fills 67% (65,000 ancestors)". This uses his own 4 × 10,000 lag, taken off the prediction only (`DAYLAG`). Critics reply: "the gap stays 8.9 million, the jar fills 70%". The review's 71% is 70.47% before rounding. The page writes "excess" when the jar overfills. The wording is shorter than proposed so that the tab fits its box at 1366x768; at full length it scrolled and hid the critics' reply. The line under the button became a hover title (l.188): a visible line adds a row (owner list). |
| B4-05 | MINOR | fixed | l.228 | The cross fires when the pace is more than 1.04 × μL ≈ 35.5 per generation. Its text names the pace needed: "this needs 813". |
| B4-06 | MINOR | fixed | l.221 | Wording as proposed. Shows in critics' way 3. |
| B4-07 | MINOR | in part | l.206 | Text part taken: way 1 reads "more ancestors (the number that fills the jar, not a measured one)". The grey "–" row is on the owner list. |
| B4-08 | MINOR | fixed | l.219 | Band 909 to 1,600, text as proposed. **Caveat:** the upper end is `ltee.day_2019` 1,600, `verified: false` in `parameters.yaml`. |
| B4-09 | MINOR | text part fixed | l.172, 181, 187, 227 | 206,000 is in the Part 4 note and the knob hint; 206,000 and 137,500 are in the chip hover titles. The 2007 title adds "with its own split time". The published band is now 35,000 to 206,000 "(198,000 as printed)". The chip values and the slider maximum are on the owner list. The stale `math.js` note is for step 3. |
| B4-10 | MINOR | in part | l.169 | The proposed headline "It fits, with the wrong ancestor" wrapped onto two lines on phones. At 1366x768 the longer body pushed the "Now run it yourself / Watch again" buttons under the dial. Taken instead: the headline is **"Wrong ancestor"** at 132,000, and the body starts "It fits, but not as proof: 132,000 is the older ancestor, shared with gorillas. The one with chimps, 198,000, overfills." "Each study also has its own split time" was dropped for room; the 2007 chip title and "What breaks?" carry it. Moving the jar label on phones is on the owner list. |
| B4-11 | MINOR | fixed | l.196 | Wording as proposed. Links M-103, M-713 and M-212. "Contested." became "The audit rates this contested." (A2e external: contested, leaning contradicted). The 94,000 is A2e's 93,659 (derived from Day's stated factors). |
| B4-12 | MINOR | fixed | l.171, 172, 211 | "The 10,000" and `REF.N` now link M-219. M-008 linked as "17.5 million". |
| B4-13 | MINOR | fixed | l.168 | Wording as proposed. |
| B4-14 | MINOR | fixed | l.230 | Wording as proposed. |
| B4-15 | MINOR | in part | l.172 | "Day replies: with 10,000 ancestors, the older differences are “a rounding error”." The review's "today's figure" was dropped: it is not Day's wording. The quote is verbatim from Z22903977 p.3 §3 (claim B6a). "The studies:" now starts the study line. The Mansfield full-pipe line was not added: Part 3 has no room. |
| B4-16 | MINOR | fixed, reworded | l.215 | "(77 per baby ÷ 6.4 billion letters × 2.85 billion compared = 34)", live. The proposed "÷ 2 copies" form gives 38.4 per copy over 3.2 billion letters, not 34 over the 2.85 billion compared. |
| B4-17 | MINOR | fixed by B4-03 | l.222 | The cross now carries the critics' reply. |
| B4-18 | MINOR | owner list | n/a | Layout. |
| B4-19 | MINOR | no scene change | n/a | The scene already uses 65,000 (Hobolth) and calls 132,000 the gorilla one. The `math.js` default (132,000) is step 3. |
| B4-20 | NIT | fixed | l.251 | Whole numbers stay. One decimal is shown only when the rounded parts would not add up to the rounded total, e.g. 29.4 + 20.5 + 20.5 beside 70%. The same rule also applies in story Parts 3 and 4. |
| B4-21 | NIT | owner list | n/a | New control. |
| B4-22 | NIT | in part | l.223 | "use about 75 new changes per baby (within about 10%)". The 4% `same()` tolerance is not labelled, because each cross it fires names the exact figure. |
| B4-23 | NIT | fixed | l.206 | "each number at its published limit: Hobolth's upper 95,000 ancestors and Langergraber's 8 million years". |

**Browser check** (Chrome headless, `--dump-dom` and `--screenshot`, before = 5d7cd5c and after, at 1366x768 and 390x844). `#lab,crit,1,0,1,*` went from 23.4M / "77%" with key 25 + 21 + 21 to 21.3M / "70%" with key 29.4 + 20.5 + 20.5, and from 2.7M to 4.8M unfinished. `#lab,crit,1,1,{0,1}`: way 1 gives 130,000 in both modes. Way 3 gives 103 per baby in both modes. Way 4 gives 99.5% (every difference) and 99.4% (finished only). The Day side's default, way 1 and the tab texts read as listed above. After the trims, the layout matched the old page in: Part 4 at 132,000 (both sizes), the lab critics and Day tabs (desktop), Part 2 and Part 3 (phone). Part 3's text is two lines longer on phones, and its button is still clear of the jar label. The jar-label overlap in Part 4 on phones is unchanged (B4-18). `node docs/guide/math.test.mjs`: 15/15 pass (math.js untouched).

## 2. Finished-only count (BUILD-LIST "Maths the guide needs", row 1)

The derivation is the review's §1.1 (coalescent; M-219, M-201, M-203; CSAC 2005 via M-010, start state M-202). Expected finished differences = 2μL(T − t̄) + 4N_anc·μL, where 2μL·t̄ is the within-species variation still in the one-copy count. The scene now takes that term from the data: P = 0.0123L − 0.0106L = **4.84M**. Only the following was recomputed here (python -I, one line):

- **The identity.** Whenever T > LAG(μ) = P/(2μL), finished fill = (A − P)/(S − P), where A is the every-difference total and S = 35M. So the bead gap S − A is the same in both modes, and every "Make it work" answer is the same in both modes. LAG is 70,833 generations at 1.2e-8, or 1.77 My at 25 years, which is far below the 5.5 My edge of the page's band.
- **Fills** at 10,000 / 65,000 / 132,000 / 198,000 ancestors: 45.5% / 70.5% / 100.8% / 130.7% (the review's column, reproduced). At the converted 206,000 the fill is 134.3%.
- **CSAC's other end.** "1.06% or less" makes 14% the *smallest* unfinished share. At CSAC's upper 22% (fixed 27.3M) the fills are 39.8% / 67.4% / 100.9% / 133.9%. **For Day:** the scene's choice is the critic-favourable end of CSAC's range, by about 3 points at 65,000. **For the critics:** neither end moves the gap (8.91M at 65,000), and the measured human-half share of 15.6% (R4-GAP07c) sits near the 14% end. The scene keeps "at most 1.06%" because it is CSAC's stated figure.
- **10,000 for the chimps' side.** After the fix, no chimp (or human) Ne enters the finished-only count; the review's 2-to-6-fold objection no longer applies to the scene. 10,000 now appears only where it is Day's own number: his comparison in the "Day replies" line (DAYLAG = 40,000 generations, which gives 66.7% at 65,000) and the M-209 row, now labelled "With 10,000 ancestors".
- **Not shown, recorded for balance:** if CSAC's 4.84M is taken off the prediction only, the fill is 60.7% at 65,000. That is even more Day's way, but it is not his comparison and it is not like for like.

## 3. McVicker et al. 2009 (BUILD-LIST row 2; `gaps.md` GAP-06)

The full text is held and open access (CC BY). It was fetched read-only on 2026-12-28 from Europe PMC (`PMC2669884/fullTextXML`) into `sources/raw/build4-mcvicker-2026-12-28/a.xml` (gitignored). Its sha256 is `9bee2be2a1ef463dbfbf26bba15456b8a8e33aac1fd9bfff6fe3bf7073b3fcdf`, identical to the copy in `bib-literature.md`. The copy from 2026-10-12 is no longer on this workstation.

> "N<sub>hc</sub> | 9.9×10<sup>4</sup> (7.4×10<sup>4</sup>, 1.4×10<sup>5</sup>) | 2.4×10<sup>4</sup> (2.0×10<sup>4</sup>, 1.3×10<sup>5</sup>) | Neutral ancestral effective population sizes"

Locator: McVicker G, Gordon D, Davis C, Green P, *PLoS Genet* 5(5):e1000471, May 2009, Table 1 ("Model parameters estimated by maximum likelihood"), row N_hc, columns 5SA (autosomes) and HCX (chromosome X), header "Estimates (90%C.I.)".

> "For both datasets the human/chimpanzee speciation time T<sub>hc</sub> was fixed at 240,000 generations, and the remaining T, N and μ parameters were scaled accordingly."

Locator: ibid., Table 1 legend. Figure 1 legend: "a different calibration would multiply all values by a constant factor."

**Checked:** 99,000 (74,000 to 140,000) is in the paper's own table as written in GAP-06. It is the autosomal estimate, and it is a 90% bootstrap interval.

**Derived (arithmetic only):**
- The paper's 240,000 generations are 6.0 My at 25 years. Rescaled to the page's 252,000 generations (×1.05), the values are 104,000 (77,700 to 147,000).
- Jar fills at the page's 1.2e-8 rate: 99,000 gives 87.8% (finished only 85.8%); 104,000 gives 89.7%; the interval 74,000 to 140,000 gives 78.0% to 103.8%.
- A μ-based conversion is not possible from the text: "The deleterious (u) and neutral mutation rate parameters (μ) are not directly comparable, because the neutral rate estimates reflect site filtering" (Table 1 legend).
- N_hc is the *neutral* size, before background selection's cut. With a genome-mean B of 0.74 to 0.81 (FML-M2), the genome-average equivalent would be about 73,000 to 80,000. Whether that mean applies to the HC ancestor is not stated in the text read, so treat it as a caution, not a number for the page.

**For Day:** a fit that models selection, at a split close to the page's (6.0 My), gives about 88%, not a full jar. **For the critics:** it is about 10 times Day's 10,000, and its interval reaches a full jar.

**Should the scene offer it?** Yes, as a fourth study chip ("2009 study, with selection: 99,000"). Of the page's study values, it is the only one fitted at a split near 6.3 My. A chip is a new control, so it goes on the owner list.

## 4. For the owner (look or controls; not built)

1. **B4-07:** a grey "–" row in "What breaks?" for the critics whenever ancestors ≠ 65,000: "– Critics give no number for ancestors; this one is not theirs."
2. **B4-09:** the ancestor slider maximum goes to 220,000, and the chips read 137,500 and 206,000 (Yoo, converted ×1.042). The story dial clamps at 200,000, so a 206,000 chip needs the new maximum.
3. **B4-10:** on phones, move the jar label ("Line: 35 million we find today") below the jar, or hide it while the story text overlaps it. Also choose whether to keep the headline "Wrong ancestor" or take the review's "It fits, with the wrong ancestor", which needs two lines on phones.
4. **B4-18:** on phones, the jar and its label overlap the Part 4 story text (390x844).
5. **B4-21:** a "Day: 1,322" chip on the pace knob. Steps reach only 1,307 and 1,327.
6. **B4-04 (part):** a visible line under "Finished only": "Takes today's unfinished changes out of both the jar and the line." It is a hover title now; a visible line adds a row.
7. **B4-15 (part):** the critics' full-pipe line in Part 3 ("Mansfield: the pipeline was already full at the split", claim B6) needs room.
8. **McVicker 2009:** a "2009 study, with selection: 99,000" chip (§3).
