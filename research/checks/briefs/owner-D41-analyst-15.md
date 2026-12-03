# owner-D41-analyst-15: review of P.Z. Myers's three Pharyngula posts on MITTENS 3.0 (PM-1, PM-2, PM-3) (item 10 of the D-41 series, first part)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 10. Off-gap, owner-approved. Items 0 to 9 are done and public (last: `docs/reviews/2026-12-03-gutsick-gibbon-gg3-and-matev-mv1.md`). Row 10 is split: this brief covers Myers; Camestros Felapton (CF-1..6) is the next brief.

## Gap item
`owner` (D-41), item 10, part 1. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Sources
- **PM-1:** "Vox Day's amazing ego, and Bill Dembski don't care", 2026-10-02 (`bib-critics.md` row PM-1, sha256 `456fdcd9…`). Quotes on file: PZ-01, PZ-02, PZ-03, TI-02 in `quotes-critics.md` (heading `## PZ1`).
- **PM-2:** "Can we be done with Vox Day now?", 2026-10-03 (row PM-2, `43fd2696…`). Quotes PZ-04, PZ-06 (`## PZ2`).
- **PM-3:** "Vox Day responds to my criticism of his refutation of evolution", 2026-10-04 (row PM-3, `10366af4…`). Quote PZ-05 (`## PZ3`). Mostly block quotes of Day: map Day's quoted maths and score it by the same standard (rule U where it is a relay of a Day post the audit does not hold).
- **Expect little maths.** These are mostly rhetoric and process critique. The page's weight is the rhetoric section (RH: device, audience, function, dialectical core, better answer), applied to Myers and to the Day text he quotes alike. Check PZ-03's citation claim ("7 of those citations are to the LTEE … 2 are to ape genome sequencing papers", 11 total) against MITTENS 3.0's reference list as a lookup; if 3.0 is not held locally, say so and score it `unverifiable`. PZ-01's serial-vs-parallel charge: score against 3.0 with M-706 (G_f aggregate, s8.2 serial) as the earlier pages did; link them, don't redo them.
- **Comments:** not harvested in the bib. Map a comment only if it carries maths bearing on MITTENS; otherwise one summary line per post.
- **Library first:** M-706, M-916, M-929, M-212 and the pages for GG-1, GG-4, RE-1 and GG-3. A new object only for maths no record holds (check `objects.yaml` for the next free id; M-931 at brief time). "None" is an acceptable answer.
- **Fetch:** the raw copies are not on disk. Refetch the three post URLs read-only into a new gitignored directory `sources/raw/pm-2026-12-03/`. Hash each; compare with the bib rows. If the site re-served the page (theme, comments, ads), a body match of the quotes on file is enough; say so. If a quote on file is not in its fetch, report and stop.

## Deliverable
At most 3 commits:
1. **Source map** with skill `deref-source`: `docs/research/math/sources/myers-pm.md` (one file, three sections). New objects with records `records/M-NNN.py` + `.json` only if needed. Bib-critics hash lines for the refetch.
2. **Review page** `docs/reviews/<date>-pz-myers-pharyngula-posts.md` from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown), logic (N/U/F), rhetoric (RH, both sides, same standard), verdict table with readings (RD), informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. If there is no maths, the maths section says so in one line.
3. **One link** in `docs/index.html`: one `<li>` after the GG-3 / MV-1 entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-pz-myers-pharyngula-posts.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/myers-pm.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing), `docs/research/sources/bib-critics.md` (hash lines for the refetch). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the map; records per `docs/research/math/README.md` "Records". No host.

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers or lookups recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41.

## Stop when
All three parts are committed and pushed to `research`; OR a quote on file is not in the fetch (report, don't work around it); OR the fetch fails (report); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
Camestros CF-1..6 (next brief); claim files; `slips.md`; argmap; board; tooling; new rules. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; fetch hashes and whether quotes match; each maths or lookup claim and how it scores; new object ids with record sha256s, or "none"; objects reused; claim-file candidates; lint output; next step.
