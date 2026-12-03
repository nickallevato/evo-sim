# owner-D41-analyst-14: review of GG-3 (Gutsick Gibbon's r/DebateEvolution thread, 1wv4zeg) and MV-1 (Matev's comments under McCarthy) (item 9 of the D-41 series, second part)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 9. Off-gap, owner-approved. Items 0 to 8 and item 9 part 1 (RE-1, `docs/reviews/2026-12-03-reddit-dumb-and-dumber-mittens-3.md`) are done and public. This brief closes row 9: two thin sources on one page.

## Gap item
`owner` (D-41), item 9, part 2. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Sources
- **GG-3:** Gutsick_Gibbon, "Vox Day is Wrong on Evolution According to Every Scientist But Ten*", r/DebateEvolution post 1wv4zeg, 2026-10-01, `bib-critics.md` row GG-3 (tree sha256 `ed4b783e…`, 137 comments via Arctic Shift). The post itself has no maths (it is about Day's "10 math PhDs"); score it under RH and the epistemic branch only. The maths is in the comments: RE-14 and RE-15 (Fun-Friendship4898, on how the 205M is built from 187 Mb × 2 + 35M SNVs, and the SDR/centromere share), already used by R4 GAP-07b (claims A3a, A3x). Quotes on file: RE-12, RE-14, RE-15 in `quotes-critics.md` (grep `RE-1wv4zeg`). Map other comments only where they add maths bearing on MITTENS (score, author, comment id); everything else gets one summary line.
- **MV-1:** Matev's Substack comments under McCarthy's two posts (`bib-critics.md` row MV-1: mc1c#338963242; mc2c#345248135, mc2c#340270022, and mc2c#375583044). The mc2 ones are already in `docs/research/math/sources/mccarthy-mc2.md` (rows 57-59) and the McCarthy "Vox Day Responds" page: link them, don't redo them. New work is mc1c#338963242 (not in the mc1 map) and any other Matev maths in the two comment trees. Check his Bernoulli-barrier point (Fisher / coefficient of variation) and the "8.25 fixations" relay of Day (RF-3, M-915) against what's already in the library.
- **Day's replies:** if Day or a Day-side commenter answers in either thread, map and score their maths by the same standard.
- **Library first:** M-209, M-212, M-704, M-706, M-915, M-016 and the A3a/A3x records from GAP-07b. A new object only for maths no record holds (next free id M-930 at brief time; check `objects.yaml`).
- **Fetch:** GG-3's raw copy is not on disk. Refetch read-only from Arctic Shift into a new gitignored directory `sources/raw/gg3-2026-12-03/` (same route as RE-1 and KITTENS). Hash it; compare with the bib row; if the archive re-serialised, a body match of RE-12/14/15 is enough. MV-1: reuse `sources/raw/mccarthy-mc1-2026-11-26/comments*.json` (fetched for item 1); their hashes differ from the MV-1 bib row (`cba6b15b…`, `b35ba106…`), so confirm the quoted comments match by text and say so. If a quote on file is not in a fetch, report and stop.

## Deliverable
At most 3 commits:
1. **Source maps** with skill `deref-source`: `docs/research/math/sources/reddit-gg3.md` and `docs/research/math/sources/matev-mv1.md` (the second may point to the mc2 map rows instead of repeating them). New objects with records `records/M-NNN.py` + `.json` asserting every number the page states. Bib-critics hash lines for the refetch.
2. **Review page** `docs/reviews/<date>-gutsick-gibbon-gg3-and-matev-mv1.md` from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown), logic (N/U), rhetoric (RH; the GG-3 title's "Every Scientist But Ten*" and the credential argument are rhetoric or epistemic, scored under the same standard as Day's "10 math PhDs"), verdict table with readings (RD), informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. Link earlier pages where they cover the same point.
3. **One link** in `docs/index.html`: one `<li>` after the RE-1 entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-gutsick-gibbon-gg3-and-matev-mv1.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/reddit-gg3.md` and `matev-mv1.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing), `docs/research/sources/bib-critics.md` (hash lines for the refetch). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the maps; records per `docs/research/math/README.md` "Records". No host (records run locally in seconds; if one doesn't, stop and report).

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41.

## Stop when
All three parts are committed and pushed to `research`; OR a quote on file is not in the fetch (report, don't work around it); OR the fetch fails (report); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
RE-1 (done); row 10 (Myers, Camestros: next brief); claim files; `slips.md`; argmap; board; tooling; new rules. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; fetch hashes and whether quotes match; each maths claim and how it scores; new object ids with record sha256s, or "none"; objects reused; claim-file candidates; lint and record-run output; next step.
