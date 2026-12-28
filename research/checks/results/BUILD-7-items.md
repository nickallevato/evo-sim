# BUILD-7: the eight approved scene items (build item 3a step 4b)

Analyst, 2026-12-28 (Paperclip EVOA-174). Brief: `research/checks/briefs/BUILD-7-analyst-1.md` (7bc867a). Owner: D-77, D-78. Items: `FIX-BUILD-4.md` §4. No verdict field moves. New numbers live in `docs/guide/math.js` (`ANCESTOR_CHIPS`, `YOO_RESCALE`, `ANCESTOR_MAX`); `INPUTS.Nanc.alternatives` is unchanged, so `index.html` is unchanged and loads with no errors. Tests: `node --test docs/guide/math.test.mjs`, 36 of 36 pass (3 new). Browser: headless Chrome 1440x900 and 390x844 (also 1280x720, 375x667), static captures plus a captured Part 3 walk on the phone.

| Item | Built | Test | Seen in the browser |
|---|---|---|---|
| 1 B4-07 | Grey "– Critics give no number for ancestors; this one is not theirs." row under the critics' row whenever ancestors ≠ 65,000 (exact). | none (display only) | Absent at 65,000 and on Day's side; shown for Make it work ways 1 (130,000) and 4 (95,000) and at 206,000. Both sizes. |
| 2 B4-09 | Lab slider and story dial top 220,000 (`ANCESTOR_MAX`); chips 137,500 and 206,000 in both. Story chips pass their exact value, so 137,500 is not snapped to the 1,000 step. | chip values = printed × 1.042; fills | Dial at 220,000: "Too many". Clicking a chip gives exactly 137,500, 206,000 and 99,000. |
| 3 B4-10 | Phone jar label drawn below the jar. Headline "It fits, with the wrong ancestor" at 137,500 and 132,000 (else "It fits"). | Part 4 bands | One line on desktop (1440, 1280), clear of the jar; two lines at 390 and 375. |
| 4 B4-18 | Phone, Part 4: the jar is placed below the story text and to the right of the buttons, label under it, above the dial. | none | 390x844 at 10,000, 137,500 and 220,000: no overlap with text or buttons. The jar is small (about 90 px wide at 137,500). |
| 5 B4-21 | "Day: 1,322" chip under the lab pace slider; sets `INPUTS.Gf.day.value`; title = its source. | 1,322 → 191; slider neighbours 1,307 / 1,327 | Slider moved, chip clicked: "1 per 1,322 generations", 191 changes. |
| 6 B4-04 | Visible line under Every difference / Finished only (replaces the hover title); also shown on phones. | none | Desktop: two short lines. Phone: three lines in the right-hand column, no overlap. |
| 7 B4-15 | Part 3 last screen: "Mansfield: the pipeline was already full at the split" (claim B6; a paraphrase, not in quote marks) on its own line. Phone: the jar starts below the story block so the button clears it. | none | Desktop: fits beside the jar. 390x844: the button no longer touches the jar. During the walk the jar stays where it was; at the end it moves down about 10 px. |
| 8 McVicker | "2009 study, with selection: 99,000" chip on the story dial and "99,000" in the lab (title: 74,000 to 140,000, its own split). Source and range as in FIX-BUILD-4 §3. | 87.8% / 85.8% | Story dial and lab chips work. Fill 88% (86% finished only). |

"Names its source on click": taken as the existing chips' behaviour (study and figure in the label, source in the `title`). No new click behaviour.

## For the Lead (not changed: outside the eight items)
- **The dial covers the Part 4 buttons on laptop screens.** This was already true before this work (gap between buttons and dial at 1280x650: −69 px, 1366x650: −81, 1440x780: −4, 1536x730: −49). Item 8 adds a chip row, which makes it 44 px worse; 1024x700 goes from +29 to −15. 1440x900 and 1920x950 are clear. A fix is a layout change.
- 375x667 was already broken (the dial covers the buttons and the text). Now the Part 4 jar also hides behind the dial there.
- Part 4's body text still says "132,000 is the older ancestor … 198,000, overfills" (printed values, still true) beside the converted chips 137,500 and 206,000. Wording was left as it is.
