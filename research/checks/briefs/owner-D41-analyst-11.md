# owner-D41-analyst-11: review of "Six Scientists Roast…" (GG-4), window 2: t=01:45 to 02:20 (item 8 of the D-41 series, second window)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 8. Off-gap, owner-approved. Item 7 (GG-1, three windows) is done. GG-4 window 1 (EVOA-124) is done and public: `docs/reviews/2026-12-03-gutsick-gibbon-roast-w1-average-rate-llm-review.md`, map `gutsick-gibbon-gg4-w2.md`, record M-926.

## Gap item
`owner` (D-41), item 8, window 2. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Source
- **GG-4:** Gutsick Gibbon (Erika) with Zach Hancock, Grayson, Jon, Dan, Maddie, "Six Scientists Roast One Racist Loser (Heartwarming) (Four Hours) (Hopecore)", YouTube, 2026-10-13, 4:14:02, https://www.youtube.com/watch?v=AqC1ZM4icms, `bib-critics.md` row GG-4. Auto-captions (ASR); recognition errors are transcription, not slips (see the note above GGR-01 in `quotes-critics.md`).
- **The video is split into three windows.** This one: **t=01:45:00 to 02:20:00** (*Probability Zero* vs MITTENS 3.0, the d term, the Bernoulli barrier and recombination, the LTEE transfer, Day's book read aloud on branch B). Quotes on file in it: GGR-11 to GGR-30, GGR-41 to GGR-44, GGR-46 (`quotes-critics.md`, grep the ids; note the 2026-10-13 correction under GGR-13 and the ASR note under GGR-44). Window 1 (00:45-01:45) is done; window 3 is the rest (00:00-00:45, 02:20-end, incl. the 38,400 slip). Don't do window 3.
- **Already in the library:** check VID-01 (`research/checks/results/R4-VID-01*.md` if present, grep `VID-01` in `REVIEW.md`) and records M-702, M-709 and M-926 (window 1), which cite this video. Reuse them; link, don't redo.
- **Map only maths:** statements with a number, a formula, or a quantitative claim about MITTENS, *Probability Zero* or Day's sources. If the window holds no maths beyond the library, say so: no new object is the right result. Non-numeric material (banter, credentials, AI authorship, insults) goes in the logic and rhetoric sections only where it bears on the MITTENS case; otherwise one line each.
- **Relay (rule U):** where the speakers attack Day through anyone's relay, check the line against Day's own text (`quotes-day.md`, the library's MITTENS sources) and say on which text the critique lands. Where they quote Day or show his text, check the quote against his text. Where they assert a count of errors (the "40 errors"), list only those spoken in the window and score each; don't count unspoken ones.
- **Whiteboard / screen:** score only what is spoken. Where a number is shown but not said, say so; don't reconstruct it.
- **Held copy:** reuse `sources/raw/vid01-2026-10-13/`. Re-hash before use: `AqC1ZM4icms.en.vtt` must be `aacdd0d9a93fa9dc368de9808df5536e7daee45bfc69c975fd44ff2bc72d4c14` (bib row), `.info.json` `cce93066…`, `.transcript.txt` `50c28ed9…`. If a hash differs, report and stop. No new fetch. Each window quote on file must be present in the captions (allowing chunk boundaries and `[hh:mm:ss]` markers); quote the fetched wording and note differences. If a quote on file is missing, report and stop.

## Deliverable
At most 3 commits:
1. **Source map** `docs/research/math/sources/gutsick-gibbon-gg4-w2.md` with skill `deref-source`: each maths statement verbatim with `gg4@` locator → argument steps → `M-` objects. **Reuse first** (M-702, M-709, M-926, and M-919/M-920/M-925 from GG-1 where the same point recurs). Only maths not in the library becomes a new object (next free id, M-927 at brief time; check `objects.yaml`) with a record `records/M-NNN.py` + `.json` asserting every number the page states.
2. **Review page** `docs/reviews/<date>-gutsick-gibbon-roast-w2-<slug>.md` (actual date) from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown), logic (N/U), rhetoric (RH: device, audience, function, dialectical core, better answer at the move; the title and the insults are rhetoric under the same standard as Day's), verdict table with readings (RD), labelled informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. Say it covers one window of a 4 h video and link the GG-4 window 1 page and the three GG-1 pages where they cover the same point.
3. **One link** in `docs/index.html`: one `<li>` after the GG-4 window 1 entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-gutsick-gibbon-roast-w2-<slug>.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/gutsick-gibbon-gg4-w2.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the map; records per `docs/research/math/README.md` "Records". No host (records run locally in seconds; if one doesn't, stop and report).

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41 (`git push origin research:master`).

## Stop when
All three parts are committed and pushed to `research`; OR a held-copy hash differs or a quote on file is not in the captions (report, don't work around it); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
GG-4 windows 1 and 3; GG-1; claim files; `slips.md`; argmap; board; tooling; new rules. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; held-copy hashes and whether quotes match; relay calls (rule U); the spoken "errors" and how each scores; new object ids with record sha256s, or "none"; objects reused; R1 results for any slips; claim-file candidates; lint and record-run output; next step.
