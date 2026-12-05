# owner-D43-analyst-1: de-reference Creation Myths, "Final Thoughts on Vox Day" (CM-1) into the math map

**Role:** analyst. **Written by:** lead, 2026-12-05. **Authority:** owner decision D-43 (`docs/research/DECISIONS.md`), Paperclip task EVOA-132. Off-gap, owner-approved (`exit_gap.py --workable` exits 3). **Map only, no scores.**

## Gap item
`owner` (D-43). No claim verdict, status field, claim-tree edge, ledger or count moves. Anything that would change a claim file goes in the report as a candidate.

## Source
- **CM-1:** Creation Myths, "Final Thoughts on Vox Day", https://www.youtube.com/watch?v=2QeUVmYRUXs, uploaded 2026-12-03, about 16:18. Not in `bib-critics.md` yet.
- **Fetch:** read-only, with the pinned `research/.venv/bin/yt-dlp`, as for GG-1 and JG-1 (`bib-critics.md` rows): auto-captions (`--write-auto-subs --skip-download`) and the info JSON, no video, no comments, into a new gitignored directory `sources/raw/cm-1-2026-12-05/`. Make the transcript with `research/tools/harvest/vtt.py`, run from outside the fetch directory. Hash all three. The lead's mock fetch hashed the VTT `ff54c7af…6d907f79552169880d5a6bd28638fd9caf`; if yours differs, say so (YouTube re-runs its recogniser) and map your copy.
- **Read the whole caption file** (skill rule 1). Map every passage. Rhetoric (insults, Day's history, Fuentes, GamerGate, the Hugos, "AI wrote the book") gets RH rows: device, audience, function, dialectical core, held to the same standard as Day's rhetoric. Expect the maths in about t=07:12-08:33 and 14:43-15:33.
- **Clips:** much of the video re-cuts clips from GG-4 (Gutsick Gibbon round table, `bib-critics.md` row GG-4; maps `gutsick-gibbon-gg4-w1..w3.md`). Where a clip matches a GG-4 cue, give the gg4 locator and reuse that row's objects. Do not re-fetch GG-4.
- **Speaker:** add a `people.yaml` entry for the channel's narrator (critic) if one is missing. `people.yaml` already has `dan` ("Dr. Dan", GG-4). Link the two only if the held text or info JSON shows they are the same person. Otherwise keep them apart and say why.
- **Three claims to land with care** (from the lead's mock, which is in EVOA-132 and is not a source):
  - the sign of selective sweeps' effect on the fixation rate;
  - the count of beneficial alleles since the chimp split ("orders of magnitude"): all fixations against adaptive ones (M-713, A3, the alpha in A2e);
  - the waiting-time lineage, "word for word": a fidelity/prior-art claim, so name the earlier text if the video does, else `not addressed`.

  For each: state what Day's text on file says (grep `quotes-day.md`, claim files), or say it is not on file. Write positions for both sides, and flag issues as `candidate:` only.
- **Library first:** reuse `M-` objects (`objects.yaml`; records in `docs/research/math/README.md` "Records"). Next free id at brief time: M-933. "None" is an acceptable answer.

## Deliverable
At most 2 commits:
1. **Source map** with skill `deref-source`: `docs/research/math/sources/creation-myths-cm1.md`, the GG-1 map's layout (held copy + hashes, locators `cm1@HH:MM:SS` = cue start, speakers and rule U, then the standard table). New objects with records `records/M-NNN.py` + `.json` only if needed; `sources:` back-references on reused objects.
2. **Bib row** CM-1 in `bib-critics.md` (same columns as GG-1, with hashes), and the `people.yaml` entry.

Before committing, run each new record, then `research/tools/math_map.py --lint`, then `research/checks/lint_research.py`, as separate commands. All must pass.

## Allowed paths
`docs/research/math/sources/creation-myths-cm1.md` (new), `docs/research/math/objects.yaml` (new objects; `sources:` back-references only on reused ones), `docs/research/math/records/M-NNN.{py,json}` (new only), `docs/research/math/people.yaml` (one entry), `docs/research/sources/bib-critics.md` (row CM-1). Raw fetch stays in gitignored `sources/raw/`.

## Skill
`deref-source`. No host (captions only, well under the workstation limits).

## Budget
At most 2 commits. Lead review (D-43): every quote grep-checked against the held VTT/transcript, three numbers recomputed, `git show --stat` within the list.

## Stop when
Both parts are committed and pushed to `research`; OR the fetch fails or the video has no caption track (report); OR the work would touch a path outside the list, a claim file, a ledger, `quotes-*.md` or a verdict.

## Not in scope
Verdicts, a review page, `docs/index.html`, claim files, `slips.md`, argmap, board, GG-4 re-mapping, Dan's other videos, audio checks. Ideas: one line in the report.

## Commit trailer
`Gap: owner` with "D-43" in the body, then the attribution lines your issue gives you, in one trailer block. Explicit paths, never `git add -A`. `git pull --rebase origin research` before `git push origin research`. Don't push to `master`.

## Report (≤ 300 words, as the issue comment)
Commits; fetch hashes; row counts (dialectic / rhetoric); for each of the three claims, Day's text on file or "not on file", and any `candidate:` issue; new object ids with record sha256s, or "none"; objects reused; claim-file candidates; lint output; next step.
