# owner-D41-analyst-9: review of Gutsick Gibbon with Zach Hancock (GG-1), window 3: t=02:05 to end (item 7 of the D-41 series, third and last window)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 7 ("split into time windows, one review per window"). Off-gap, owner-approved.

## Gap item
`owner` (D-41), item 7, window 3. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Source
- **GG-1:** Gutsick Gibbon (Erika) with Zach Hancock, "No, Vox Day's AI-Generated Books Did Not Debunk Evolution", YouTube, 2026-10-03, 3:30:28, https://www.youtube.com/watch?v=_Vu0ZVVjwHc, `bib-critics.md` row GG-1.
- **This window: t=02:05:00 to the end (03:30:28).** Quotes on file in it: GG-26 to GG-31, GG-37, GG-38 (`quotes-critics.md`, grep the ids). Windows 1 (01:28-02:05) and 2 (00:00-01:28) are done: maps `docs/research/math/sources/gutsick-gibbon-gg1-w{1,2}.md`, reviews `docs/reviews/2026-11-26-gutsick-gibbon-hancock-w1-maths.md` and `docs/reviews/2026-12-03-gutsick-gibbon-hancock-w2-opening.md`, records M-919, M-920. Link them; don't redo them.
- **Map only maths:** statements with a number, a formula, or a quantitative claim about MITTENS, *Probability Zero* or Day's sources. If the window holds no maths beyond the library, say so: no new object is the right result. Non-numeric material (closing remarks, Q&A, credentials, AI authorship) goes in the logic and rhetoric sections only where it bears on the MITTENS case; otherwise one line each. Skip music, sponsor reads and outro.
- **Relay (rule U):** where the speakers attack Day through Duffy's slides or anyone else's relay, check the line against Day's own text (`quotes-day.md`, the library's MITTENS sources) and say on which text the critique lands. Where they quote Day directly, check the quote.
- **Whiteboard / screen:** score only what is spoken. Where a number is shown but not said, say so; don't reconstruct it.
- **Held copy:** reuse `sources/raw/gg-1-2026-11-26/` (sha256s in the window-1 map, line 3). Re-hash before use; if a hash differs, report and stop. No new fetch. Each window quote on file must be present in the captions (allowing chunk boundaries and `[hh:mm:ss]` markers); quote the fetched wording and note differences. If a quote on file is missing, report and stop.

## Deliverable
At most 3 commits:
1. **Source map** `docs/research/math/sources/gutsick-gibbon-gg1-w3.md` with skill `deref-source`: each maths statement verbatim with `gg1@` locator → argument steps → `M-` objects. **Reuse first** (M-919, M-920 and the objects windows 1-2 reuse). Only maths not in the library becomes a new object (next free id, M-925 at brief time; check `objects.yaml`) with a record `records/M-NNN.py` + `.json` asserting every number the page states.
2. **Review page** `docs/reviews/<date>-gutsick-gibbon-hancock-w3-<slug>.md` (actual date) from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown; caption garbles are transcription), logic (N/U), rhetoric (RH: device, audience, function, dialectical core, better answer at the move), verdict table with readings (RD), labelled informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. Say it covers one window of a 3.5 h video and link the window 1 and 2 pages.
3. **One link** in `docs/index.html`: one `<li>` after the GG-1 window 2 entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-gutsick-gibbon-hancock-w3-<slug>.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/gutsick-gibbon-gg1-w3.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the map; records per `docs/research/math/README.md` "Records". No host (records run locally in seconds; if one doesn't, stop and report).

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41 (`git push origin research:master`).

## Stop when
All three parts are committed and pushed to `research`; OR a held-copy hash differs or a quote on file is not in the captions (report, don't work around it); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
Windows 1 and 2 of GG-1; GG-4 and other videos; claim files; `slips.md`; argmap; board; tooling; new rules. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; held-copy hashes and whether quotes match; relay calls (rule U); new object ids with record sha256s, or "none"; objects reused; R1 results for any slips; claim-file candidates; lint and record-run output; next step.
