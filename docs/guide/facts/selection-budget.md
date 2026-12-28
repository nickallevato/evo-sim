# Fact sheet: the selection-budget scene (build item 3a, step 4)

What the scene asks: **can this many changes be *selected*?** It is not the jar scene's question (can this many changes *build up* in the time?). Every number below comes from a committed file; nothing here is new maths. Objects: M-801 (Haldane's budget), M-802 (Day's extension with d), M-803 (does the budget bind). Written 2026-12-28 (BUILD-6, D-77).

## 1. The numbers

All counts are for the human lineage only (one side), never both lineages added.

| Number | In plain words | Source | Whose |
|---|---|---|---|
| 30 N | Deaths a population "pays" to swap in one useful change: 30 times its size, spread over the generations it takes | M-801 record; Nunney 2003 p.186 relaying Haldane 1957 (Haldane not held) | Haldane, via Nunney; both sides accept it |
| 10% | Share of each generation that can die for selection without the population shrinking | M-801; Nunney 2003 Abstract (claim H2) | Haldane, via Nunney; both |
| 300 | Generations per selected change: 30 / 0.10. Say "300, as reported by Nunney 2003" | M-801 (exact; population size cancels); Q47; `math.js` `INPUTS.C` | Day (Q47) and critics (Nesslig20, Nunney) |
| 325,000 | Generations Day allows since the split (his 2025 papers) | Q09 "325,000 × 0.45 = 146,250" (Z18165980); middle of Q12's "300,000–350,000" | Day |
| 0.45 (d) | Day's "selective turnover" factor: the share of each generation he says selection acts on | Q08, Q09; parameters `selection.turnover_d` (Z18166234, unverified); M-802; meaning M-107, provenance M-114 | Day |
| 146,250 | 325,000 × 0.45, Day's "effective generations" | Q09, Q48; M-802 (holds) | Day |
| 1,083 | Selected changes that fit without d: 325,000 / 300 (1,083.3) | M-802 record | Day's inputs; derived by the audit |
| 487 | Selected changes that fit with d: 146,250 / 300 = 487.5, printed as 487 (rounding down) | Q48; M-802 (holds) | Day |
| 20 million | Changes Day said the human lineage needed (2025 papers: about 40 million single letters, halved) | Q08, Q12 (Z18165980); parameters `divergence.required_fixations.day_2025` | Day |
| 41,068 | Shortfall: 20 million / 487 (41,067.8) | claim H "derived" (the paper's 41,068x); M-802 (holds) | Day |
| 205 million | Changes Day now says the human lineage needed (MITTENS 3.0: about 410 million differences, letters and whole stretches, halved) | Q14, Q15; `math.js` `INPUTS.required` | Day |
| 17.5 million | The same, single letters only | Q16; `math.js` `INPUTS.required` | Day's figure; the critics' preset uses it |
| share = 1 | Share of the needed changes that needed selection: Day divides all of them by 300 | Q48; M-802; `math.js` `INPUTS.share.day` | Day |
| share = 2% | Critics' preset: an **assumption** of the page, Day's own ceiling on the adaptive part of the *genome* (Q122), not a share of the differences | `math.js` `INPUTS.share.critics` (kind `assumption`) | Nobody's measured value |
| 5.7 to 20 | Nunney's generations per change when new useful mutations are plentiful (M = 10 and M = 1) | M-803 record (`nunney_generations_per_substitution`) | Nunney 2003; the critics' side |
| 300 to 700 | Nunney's generations per change when they are scarce (M = 0.1 and M = 0.05) | M-803 record | Nunney 2003; Day's side |

**Where the files disagree (listed, not settled):**
- **Time.** M-802 uses 325,000 generations (Day 2025, 20 years each); `math.js` `haldane()` uses 6.3 million / 25 = 252,000 (MITTENS 3.0, Q18). With 300 per change that is 1,083 against 840. Both presets in `math.js` give 840.
- **d.** M-802 applies d = 0.45; `haldane()` has no d, and MITTENS 3.0 has none either (Q14 note). Day has also used d = 0.80 (parameters `turnover_d_day_2025_10`).
- **Count needed.** M-802's shortfall uses 20 million (2025); `math.js` offers 205 million and 17.5 million (2026). With Day's preset `haldane()` gives 205 million / 840 = 244,048-fold, a figure Day never printed; do not show it beside his 41,068 as if one followed from the other.
- **Where 325,000 is quoted.** The 487 is from Z18168236 (Q48), but 325,000 is quoted only from the earlier Z18165980 (Q09); objects.yaml lists it as `variables_missing` for M-802. 41,068 has no Q-id quote, only claim H's "derived" line.
- **"30 N for a single new copy."** The M-801 record says that wording is the map's, not Nunney's: Nunney ties 30 to mutation-selection balance (p0 about 3e-7). One brand-new copy costs about 19.8 N at N = 10,000, which would give about 198 generations, not 300.
- **Nunney's low-M numbers.** M-803 records 300 (M = 0.1) and 700 (M = 0.05) as Nunney reports them in the text; his Table 1 single-locus runs give 195-209 at M = 0.1 and 474-498 at M = 0.05 (M-801 record). `math.js`'s note ("about 6 to 210 ... 470 to 500") follows Table 1.

## 2. Each side's case

**Day.** Haldane showed that a mammal population can pay for only about one selected change every 300 generations, a figure Nunney 2003 reports the same way, and the 10% is one budget shared by all genes at once, so changes running in parallel do not multiply it (Q47; Z18168236 §2.3). Over Day's 325,000 generations that is about 1,083 selected changes, or 487 once d = 0.45 is applied, against the 20 million his 2025 papers say were needed: a 41,068-fold shortfall (Q48, M-802).

**Critics.** The budget pays only for changes selection had to push; a change that spread by chance (drift) costs no deaths, so it says nothing about the neutral part of the 20 or 205 million (Nesslig20, PS-04; M-801). Nor is the cost a fixed 10%: Nunney 2003 finds it "substantially less than Haldane's" when new useful mutations are plentiful (M > 1/2) and reduced or removed by soft selection, Hancock says it applies only to hard selection, and Keightley 2012 says relative-fitness selection can bear a load hard selection could not (H2, H2a, H7; M-803).

**Where the audit stands.** The arithmetic holds on both sides: 300, 146,250, 487, 41,068 (claim H internal `holds`; M-801, M-802). Contested: whether 300 is the right pace for human ancestors (claim H external `contested`) and Nunney's and Hancock's points (H2, H2a `contested`), because no committed source gives the human value of M or how much human selection was hard. Points for Day: below M = 1/2 Nunney's cost is *above* Haldane's (300-700 generations); Nunney says hard selection likely dominates under directional change and limits soft-selection relief to competition within a species; in the audit's reconstruction soft selection did not remove the cost (R4-H-C2). Points for the critics: the budget counts selected changes only (claim H6 `supported`), and at M > 1/2 Nunney's pace is 15 to 52 times faster than 300 (M-803). The audit's own runs found 17.5 or 205 million *selected* changes unpayable under every cost model tried (R4 H3, in claim H), so the real dispute is what share needed selection. **What d does (M-802):** d = 0.45 only divides the count by 2.22 (1,083 to 487). It was built to rescale time for overlapping generations; using it to shrink a death budget is an extra step Day adds, and its value has its own open questions (M-107, M-114).

## 3. What a visitor could change

The picture: a budget of selected changes that fit (time / generations per change) set against the changes that needed selection (share × count). `math.js` `haldane()` already returns both and the break-even share.

| Input | Range | Source for each end | What the picture shows when it moves |
|---|---|---|---|
| Share that needed selection | 0 to 100% | 100%: Day (Q48, M-802). Low end: no sourced value; 2% is the page's assumption (Q122 is a genome share). Break-even: 840 / 205 million = 0.00041%, 840 / 17.5 million = 0.0048% (`haldane().breakEven`) | The pile of needed changes shrinks; it meets the budget only at a tiny share |
| Generations per selected change | 5.7 to 700 (300 marked "Haldane, as reported by Nunney 2003") | 5.7: Nunney, M = 10; 700: Nunney, M = 0.05 (M-803). Contested: depends on M, not known for humans | The budget grows or shrinks; even at 5.7 it is about 44,000 changes over 252,000 generations |
| Count needed | 17.5 million or 205 million (20 million in Day's 2025 version) | Q16, Q14/Q15, Q08 | The pile of needed changes |
| Time | shared with the jar scene: 6.3 million years, 25 years each | Q18; `math.js` `INPUTS.years`, `genYears` | The budget scales with it |
| d (on/off) | 1 or 0.45 | Day 2025 (Q08, Q48); off in MITTENS 3.0 | Budget divided by 2.22; marked "Day's extra step" |

Keep the two questions apart: this scene never shows the build-up count (the jar), and the jar never shows the budget.

## 4. Open points (no committed source; not fetched or computed here)

1. **The share of human-chimp differences that needed selection.** Neither side gives a measured whole-genome share (`math.js` note). parameters.yaml holds a hominid McDonald-Kreitman alpha of 0.125 (`alpha_adaptive_fraction_hominid`, M-104), but its paper is not held, it is `verified: false`, and what it is a share of is not recorded.
2. **Human M** (new useful mutations per generation) and **the hard/soft split** for human selection: M-803 `variables_missing`. Without them the 5.7-700 range cannot be narrowed.
3. **Haldane 1957 itself**: not held; 30 N, 10% and 300 are Haldane as Nunney relays him.
4. **A verbatim quote for 41,068 and for 325,000 in Z18168236** (the paper that prints 487).
5. **Owner choices for step 5:** whether the scene uses 252,000 or 325,000 generations, offers d at all, and shows 20 million beside 205 million; and what picture a low share draws when the critics' 2% is only an assumption.
