# Build list: the interactive guide

Owner decision D-77 (2026-12-27). Goal: a visitor changes the numbers and sees what the maths says. Work top to bottom, one item at a time. The Lead keeps the Status column current.

| # | Item | Done when | Status |
|---|---|---|---|
| 1 | **Three-calculation page** (`docs/guide/`): one after another (Day), neutral build-up (critics), selection budget (Haldane), on shared sliders | the page works, its tests pass | done (EVOA-159, commits ddcb16b, db5d2fa; Lead approved 2026-12-27) |
| 2 | Review of item 1: maths, sources, fairness to both sides, plain wording | one combined review, fixes made | done (review 049b8b2; fixes EVOA-161, commits 8c6b1a8, de645d2; Lead approved 2026-12-27) |
| 3 | Owner tries it | the owner says what to change; public release is the owner's yes | 2026-12-27: the four-screen slider page (BUILD-3) was rejected as "so unreasonably bad". The walk-through scene `docs/guide/scene.html` was approved as the direction: "much better. i love this". **The scene is now the guide's design.** Finish it (3a) before item 4 |
| 3a | **Finish the scene** (`docs/guide/scene.html`). Done 2026-12-27: free play for either side, "Make it work" with whose numbers break, finished-only switch with failures shown (M-201, M-203, M-209, M-010), live sums linked to the maths tree. To do: one combined review (are the two sides' summaries fair, is the finished-only comparison right, does each link fit), selection budget as a scene, keyboard use, numbers taken from `math.js` with tests | review fixes made; owner says yes | in progress; review not started |
| 4 | More sliders: odds of spreading, time to spread, sweeps at once, exact list against any that work | each has a source, a test and a map link | not started |
| 5 | Each person's arguments: pick a person, see their numbers on the sliders and whether the maths supports the claim | Day and at least three critics, same fields for each | not started |
| 6 | Rooms: bring in the drift jar, mutation river and other toys; new home page; audit material in a back room | the home page leads with the guide | not started |

## Rules for every page
- Plain words first, for a curious newcomer. No winner banner.
- The sliders show how many changes fit in the time. They do not show whether humans would evolve; say so.
- Keep two questions apart: can this many changes build up, and can this many be *selected*?
- Every default and preset names its source. A value with no source is labelled an assumption. Contested values say "contested" and show both sides.
- One question per screen: one big picture, one or two sliders, a one-sentence answer. Sources, formulas and other numbers open on a click (owner, 2026-12-27).
- **A scene, not a chart** (owner, 2026-12-27): the visitor does something in a picture (walks, pulls back, fills a jar) and the number is what they see happen. No bar charts or slider panels as the main view. Passing tests and fitting the screen is not enough: look at it and ask whether a museum would show it. Match the look of `docs/guide/scene.html`.
- Plain static HTML, CSS and JavaScript on GitHub Pages: no framework, no build step, no tracking.
- Build work pushes to `research` only. A page goes to `master` (the public site) after the owner's yes.
