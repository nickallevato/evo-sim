# owner-D41-analyst-13: review of RE-1, Dumb-and-Dumber, "New anti-evolution "paper" today from Vox Day (MITTENS 3.0)" (r/DebateEvolution) and its maths comments (item 9 of the D-41 series, first part)

**Role:** analyst. **Written by:** lead, 2026-12-03. **Authority:** owner decision D-41 (`docs/research/DECISIONS.md`); plan in EVOA-104's `plan` document, §3 row 9. Off-gap, owner-approved. Items 0 to 8 are done and public (GG-4 closed by EVOA-126, `docs/reviews/2026-12-03-gutsick-gibbon-roast-w3-38400-slip-neutral-count.md`). Row 9 is split: this brief is RE-1 alone (the densest of the three, and the first published critique of 3.0); GG-3 and MV-1 follow in a later brief.

## Gap item
`owner` (D-41), item 9, part 1. No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Source
- **RE-1:** Dumb-and-Dumber, r/DebateEvolution post 1wss2wj, 2026-09-28, https://www.reddit.com/r/DebateEvolution/comments/1wss2wj/, `bib-critics.md` row RE-1 (sha256 of the tree `fc57f7617202c57df836576cb2d6e7b5da00dc63afb5f966931b9d01eab3f4e8`, 93-comment tree via Arctic Shift). It answers MITTENS 3.0 (Zenodo 23003785) directly, so it is scored against 3.0, not a relay.
- **Quotes on file:** RE-01 to RE-07 (post), RE-13 (DarwinZDF42), RE-16 to RE-18 (justatest90) in `quotes-critics.md` (grep the ids; read their notes, especially RE-16's re-attribution note). Map the post in full where it has maths, and comments only where they add maths bearing on MITTENS (score, author, comment id). Banter and non-maths comments: one summary line.
- **Already in the library:** maps `branch-A.md` (A2c, A2h), `branch-E.md` (E5), and the RE-ids used in `branch-B.md`/B5f; records M-006, M-011, M-015, M-212, M-503, M-706, M-919, M-926, M-927, M-928. The 38,400 (RE-02) is settled in the GG-4 window 3 review and A5h: link it, don't redo it. Reuse first; a new object only for maths no record holds.
- **The thread's own claims to test against 3.0's text:** RE-01 (serial waiting, vs 3.0 s8.2), RE-03/RE-04 (negative fixations, Ara+5 38 → 0), RE-05 (rearrangement bases vs events), RE-06 (9.7M, the author's "illustration"), RE-07 (LTEE transfer), RE-16/RE-17 (elapsed time vs fixation time; "under a factor of two, not 91,600") with RE-18's full-pipe premise. Score each under R1/N/RD; say where a comment's premise is its own (rule N1, as the RE-17 note records).
- **Day's replies:** if Day or a Day-side commenter answers in the thread, map and score their maths by the same standard. The comment reporting the paper "now gone" is unverified: report what the thread says, nothing more.
- **Fetch:** the raw copy is not on disk. Refetch read-only from Arctic Shift into a new gitignored directory `sources/raw/re1-2026-12-03/` (the same API route as item 3, KITTENS; see `bib-critics.md` and the KITTENS map for the URL pattern). Hash it. If the tree's sha256 matches the bib row, say so; if not, compare the post body and the quoted comments with the quotes on file and note the difference (archives re-serialise; a body match is enough). If a quote on file is not in the fetch, report and stop. MITTENS 3.0: VID-01's sha256-matched copy in `sources/raw/vid01-score-2026-10-13/` (`main.pdf` `22bb4ef8…`, bib row Z23003785).

## Deliverable
At most 3 commits:
1. **Source map** `docs/research/math/sources/reddit-re1.md` with skill `deref-source`: each maths statement verbatim with `re1@<post|comment-id>` locator → argument steps → `M-` objects, reuse first. New objects (next free id; M-929 at brief time, check `objects.yaml`) with a record `records/M-NNN.py` + `.json` asserting every number the page states. A bib-critics hash line for the refetch.
2. **Review page** `docs/reviews/<date>-reddit-dumb-and-dumber-mittens-3.md` (actual date) from `docs/reviews/_TEMPLATE.md`, **neutral** (D-41): what holds (both sides), what fails, slips (R1 with the check shown), logic (N/U), rhetoric (RH; the post title's scare quotes and any insults in the thread under the same standard as Day's), verdict table with readings (RD), labelled informal and not entered in any claim file, Day-side and critic-side steelman of equal depth, bottom line. Link the KITTENS, GG-1 and GG-4 pages where they cover the same point.
3. **One link** in `docs/index.html`: one `<li>` after the GG-4 window 3 entry, same pattern.

Before committing, run every new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/reviews/<date>-reddit-dumb-and-dumber-mittens-3.md` (new), `docs/index.html` (one `<li>`), `docs/research/math/sources/reddit-re1.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references on reused objects only), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (entries if missing), `docs/research/sources/bib-critics.md` (one hash line for the refetch). Raw fetches stay in gitignored `sources/raw/`.

## Skill
`deref-source` for the map; records per `docs/research/math/README.md` "Records". No host (records run locally in seconds; if one doesn't, stop and report).

## Budget
At most 3 commits. Lead review = the seeded spot check (D-40): three numbers recomputed independently, three quotes re-read against the fetch, `git show --stat` inside the list. Then the lead publishes under D-41 (`git push origin research:master`).

## Stop when
All three parts are committed and pushed to `research`; OR a quote on file is not in the fetch (report, don't work around it); OR the fetch fails (report); OR the work would touch a path outside the list, a claim file, a ledger or a verdict.

## Not in scope
GG-3, MV-1 (next brief); KITTENS (RE-2, done); claim files; `slips.md`; argmap; board; tooling; new rules. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-41" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; fetch hashes and whether quotes match; each thread claim and how it scores against 3.0; new object ids with record sha256s, or "none"; objects reused; claim-file candidates; lint and record-run output; next step.
