# Build list: the interactive guide

Owner decision D-77 (2026-12-27). Goal: a visitor changes the numbers and sees what the maths says. Work top to bottom, one item at a time. The Lead keeps the Status column current.

| # | Item | Done when | Status |
|---|---|---|---|
| 1 | **Three-calculation page** (`docs/guide/`): one after another (Day), neutral build-up (critics), selection budget (Haldane), on shared sliders | the page works, its tests pass | done (EVOA-159, commits ddcb16b, db5d2fa; Lead approved 2026-12-27) |
| 2 | Review of item 1: maths, sources, fairness to both sides, plain wording | one combined review, fixes made | done (review 049b8b2; fixes EVOA-161, commits 8c6b1a8, de645d2; Lead approved 2026-12-27) |
| 3 | Owner tries it | the owner says what to change; public release is the owner's yes | 2026-12-27: the four-screen slider page (BUILD-3) was rejected as "so unreasonably bad". The walk-through scene `docs/guide/scene.html` was approved as the direction: "much better. i love this". **The scene is now the guide's design.** Finish it (3a) before item 4 |
| 3a | **Finish the scene** (`docs/guide/scene.html`), one step at a time in the order under "Item 3a, step by step" | every step done; owner says yes | in progress; steps 1-2 done (EVOA-165 review a9d238b; EVOA-170 fix pass 62c9a94, 9d0d855; Lead approved 2026-12-28); step 3 done (EVOA-172, d0a3674; Lead approved 2026-12-28); step 4 done (EVOA-173, 9a29dae); 2026-12-28 owner (D-78): scene stays public, all eight FIX-BUILD-4 §4 items approved; step 4b in progress |
| 4 | More sliders: odds of spreading, time to spread, sweeps at once, exact list against any that work | each has a source, a test and a map link | not started |
| 5 | Each person's arguments: pick a person, see their numbers on the sliders and whether the maths supports the claim | Day and at least three critics, same fields for each | not started |
| 6 | Rooms: bring in the drift jar, mutation river and other toys; new home page; audit material in a back room | the home page leads with the guide | not started |

## Item 3a, step by step (owner, 2026-12-27)
The owner and Claude build the scene's look directly. The team supports it: reviews, checked numbers, tests, sources. One step is one issue.

| Step | Work | Who | Status |
|---|---|---|---|
| 1 | Review of the scene: are both sides' cases fair, is the finished-only comparison right, does each maths link fit. Brief: [`BUILD-4-reviewer-1.md`](../../research/checks/briefs/BUILD-4-reviewer-1.md) | Reviewer | done (EVOA-165, a9d238b: 0 BLOCKER, 4 MAJOR, 15 MINOR, 4 NIT) |
| 2 | Fix what step 1 finds. Wording and maths: Analyst. Anything that changes the look or adds a control: list it for the owner instead | Analyst | done (EVOA-170, 62c9a94, 9d0d855; Lead approved 2026-12-28). Eight look/control items for the owner: [`FIX-BUILD-4.md`](../../research/checks/results/FIX-BUILD-4.md) §4 |
| 3 | One set of numbers: `scene.html` takes its formulas from `math.js`, and `math.test.mjs` covers every result the scene can show, finished-only included. The page looks and behaves the same | Analyst | done (EVOA-172, d0a3674: tests 33/33, DOM identical in 68 states; Lead approved 2026-12-28). Side effect: `index.html` critics' preset now 65,000 (rejected page, not maintained) |
| 4 | Fact sheet for the selection-budget scene (M-801, M-802, M-803): each number, its source, each side's case in two sentences, what a visitor could change. One page, no design | Analyst | done (EVOA-173, 9a29dae: [`facts/selection-budget.md`](../guide/facts/selection-budget.md); Lead approved 2026-12-28) |
| 4b | Build the eight look/control items of [`FIX-BUILD-4.md`](../../research/checks/results/FIX-BUILD-4.md) §4, all approved by the owner (D-78); headline "It fits, with the wrong ancestor". After the Lead's review it goes to `master` (the scene stays public) | Analyst | in progress (2026-12-28). Brief: [`BUILD-7-analyst-1.md`](../../research/checks/briefs/BUILD-7-analyst-1.md) |
| 5 | The selection-budget scene itself; keyboard use | owner with Claude | after 4b |

## Maths the guide needs (curated 2026-12-27)
Only these. The other cards in `math/WORKLIST.md` are parked: nearly all ask only for a stronger re-check of maths already settled.

| Maths | What is missing | For | Status |
|---|---|---|---|
| Finished-only count (M-201, M-202, M-203, M-010) | A short record deriving how many *finished* differences to expect, compared with "at most 1.06%" (CSAC 2005). It must say what using 10,000 for the chimps' side does | step 1 checks it, step 2 records it | done (FIX-BUILD-4 §2) |
| Size of the ancestor population (M-219, M-211) | Yoo 2025 conversion: done, x1.042. Still to do: check McVicker 2009's 99,000 (74,000 to 140,000; `gaps.md` GAP-06) in the paper's text, and say whether the scene should offer it | step 2 | done (FIX-BUILD-4 §3: checked; a chip is on the owner list) |
| Selection budget (M-801, M-802, M-803) | Nothing to compute. Haldane 1957 itself is not held; say "300, as reported by Nunney 2003" | step 4 | done (BUILD-6, 9a29dae) |
| Odds of spreading, time to spread (M-113, M-203) | Nothing: settled | item 4 | ready |
| Sweeps at once (M-604) | Open. The runs so far use small populations. Show it as "contested"; a new simulation needs its own registered check, and only once item 4 starts | item 4 | open |
| People's arguments on the maths above | Judge these first in the weekly run | item 5 | weekly |

**Parked, do not start:** the 21 blocked objects (each waits on a paper, data or text we don't hold; no current page needs one) and M-301 (ancient DNA; no page uses it). An object leaves this list only when a build item names it.

## Rules for every page
- Plain words first, for a curious newcomer. No winner banner.
- The sliders show how many changes fit in the time. They do not show whether humans would evolve; say so.
- Keep two questions apart: can this many changes build up, and can this many be *selected*?
- Every default and preset names its source. A value with no source is labelled an assumption. Contested values say "contested" and show both sides.
- One question per screen: one big picture, one or two sliders, a one-sentence answer. Sources, formulas and other numbers open on a click (owner, 2026-12-27).
- **A scene, not a chart** (owner, 2026-12-27): the visitor does something in a picture (walks, pulls back, fills a jar) and the number is what they see happen. No bar charts or slider panels as the main view. Passing tests and fitting the screen is not enough: look at it and ask whether a museum would show it. Match the look of `docs/guide/scene.html`.
- Plain static HTML, CSS and JavaScript on GitHub Pages: no framework, no build step, no tracking.
- Build work pushes to `research` only. A page goes to `master` (the public site) after the owner's yes.
