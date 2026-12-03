# owner-D41-analyst-16: review of Camestros Felapton, "Reading Vox Day So You Don't Have To 2026" [1]-[6] (CF-1..6) (item 10 of the D-41 series, second part)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 10. Off-gap, owner-approved. Items 0 to 10 part 1 are done and public (last: `docs/reviews/2026-12-03-pz-myers-pharyngula-posts.md`). This brief closes row 10 and the backlog table.

## Gap item
`owner` (D-41), item 10, part 2. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Sources
- **CF-1..6:** six posts, 2026-01-23 to 2026-01-30, category page https://camestrosfelapton.wordpress.com/category/rabids/reading-vox/probzero/ (`bib-critics.md` row CF-1..6, sha256 prefix `3817c193…`). Quotes on file: CA-01..CA-12 and CA-14 in `quotes-critics.md` (headings `## CA2` to `## CA5`).
- **What the series reviews:** the *first edition* of *Probability Zero* (January 2026), before MITTENS 2.x and 3.0. The book is not held (bib-day `K-PZ-1e`: blocked; `K-PZ-2e`: paywalled; no paywall bypass). So every Day passage Camestros transcribes is `secondhand` (rule U). Where the audit holds the same passage elsewhere (quotes-day rows from the book, Day's blog of 2026-01-06 and the Q&A of 2026-01-19, the claim files' quotes), compare word for word; otherwise fidelity is `unverifiable`, but the arithmetic is still checked on the stated inputs.
- **Maths named in the bib row:** the F_max equation, G_F = 1,600, the d term, the Darwillion, the chapter 8 examples, IGM. Score Camestros's handling and Day's relayed maths by one standard. Where the same object is in the library, link it; do not redo it. Where the first-edition figure differs from 3.0's, say which version a point is against; a criticism of the first edition that 3.0 later fixed is a point for the critic *on that edition* and a note for Day (version, not error).
- **Expect parts 1 and 6 to be mostly non-maths** (bib note): map a passage only if it bears on MITTENS / *Probability Zero* maths, otherwise one summary line per post. The rhetoric section (RH: device, audience, function, dialectical core, better answer) applies to Camestros and to the Day text he quotes alike.
- **Comments:** not harvested. Map a comment only if it carries maths bearing on the book; otherwise skip.
- **Library first:** M-001, M-006..M-008, M-015, M-212, M-702, M-706, M-709, M-801, M-802, M-914, M-916, M-926, M-927, and the pages for McCarthy MC-1, Bowers JB-1, GG-4. A new object only for maths no record holds (next free id at brief time: M-932). "None" is an acceptable answer.
- **Fetch:** raw copies are not on disk. Refetch the six post URLs (and the category page) read-only into a new gitignored directory `sources/raw/cf-2026-12-03/`. Hash each; compare with the bib row. If the site re-served pages, a body match of the quotes on file is enough; say so. If a quote on file is not in its fetch, report and stop.

## Deliverable
At most 3 commits:
1. **Source map** with skill `deref-source`: `docs/research/math/sources/camestros-cf.md` (one file, one section per part). New objects with records `records/M-NNN.py` + `.json` only if needed. Bib-critics hash lines for the refetch.
2. **Review page** `docs/reviews/<date>-camestros-felapton-reading-vox-day.md` from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown), logic (N/U/F), rhetoric (RH, both sides, same standard), verdict table with readings (RD), informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. Include a short "edition" note: which points still apply to 3.0 and which were overtaken.
3. **One link** in `docs/index.html`: one `<li>` after the P.Z. Myers entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-camestros-felapton-reading-vox-day.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/camestros-cf.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing), `docs/research/sources/bib-critics.md` (hash lines for the refetch). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the map; records per `docs/research/math/README.md` "Records". No host.

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers or lookups recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41.

## Stop when
All three parts are committed and pushed to `research`; OR a quote on file is not in the fetch (report, don't work around it); OR the fetch fails (report); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
Claim files; `slips.md`; argmap; board; tooling; new rules; the stale PM-3 / PZ-03 notes from the Myers page (operator candidates). Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; fetch hashes and whether quotes match; each maths or lookup claim and how it scores; new object ids with record sha256s, or "none"; objects reused; claim-file candidates; lint output; next step.
