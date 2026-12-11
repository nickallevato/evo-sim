# Brief: D-49 batch ("do it all, use a couple subagents", 2026-12-10)

Hard rules in AGENTS.md apply. One agent per task, disjoint files, worktree each, commit with explicit paths,
trailer block `Gap: owner` then Co-Authored-By (no blank line), do not push; reports <= 300 words.
Workstation: one process, < 500 MB, < 1 min. Math-map work and lookups: seeded spot check by the lead, no review.

## Batch 1
- **W1 (Sonnet) F3:** tag each defeater in `docs/research/argmap/defeaters.yaml` and each mini-form in
  `standard-forms.md` with the math object(s) it attacks, as an annotation file
  `docs/research/math/annotations/defeaters-F3.yaml` (`dNNN: {objects: [M-...], basis: "..."}`; `objects: []`
  with a reason where none applies). Do not edit the argmap files. Validate ids.
- **W2 (Sonnet) F4 + F5:** (a) generate `docs/research/math/VARIABLES.md` from `variables:` /
  `variables_missing:` in objects.yaml: one row per variable, objects using it, parameters.yaml key or
  "no source"; a small generator `research/tools/var_list.py`. (b) annotation
  `docs/research/math/annotations/params-F5.yaml` proposing parameters.yaml entries for missing inputs
  (value, source locator from files of record, `verified: false`); do not edit parameters.yaml directly
  (the lead merges). Verify the literature parameters whose full text is held in `sources/raw/`
  (grep the held text; quote verbatim with page).
- **W3 (Sonnet) F9 + F11 + F12:** F9: records that quote-check raw files not present report "skip (raw not
  held)" instead of stale; arg_map test treats that as pass-with-note. F11: extend
  `research/tools/people_pages.py` (person pages: arguments, AR-ids, objects, tier/rooting). F12: next board
  patch `research/tools/board/updN.py` adding a tier/rooting panel (do not publish; the lead publishes).
- **W4 (operator, Sonnet) F1:** run-on-host skill on builder: install pinned `research/requirements.txt` into
  builder's venv (owner-approved, D-49), rsync scripts and `results/raw/l5` inputs, hostsmoke 4, then main
  with workers = min(6, floor(available RAM / peak)), then analyse; launch async and return with the collect
  commands. Never commit from builder.

## Batch 2 (after batch 1 reports)
- **W5 (Sonnet) map polish + "called" tab:** fix zoom buttons/legend overlap on wide screens; person card tab
  "How they've been described": verbatim names/labels applied to the person by anyone (both sides, same
  format), each with speaker, locator and slip-ledger entry, from `docs/research/ledgers/slips.md` and the
  quotes files. No images. Regenerate pages.
- **W6 (Sonnet) F6:** second literature search for the objects outside the 16 families
  (brief like owner-D44-lit-search-1.md), appending to `literature-candidates.md`.
- **W7 (analyst, Opus) F8:** design and pre-register the manifest part-2 cross-checks (M-105, M-120, M-205,
  M-208, M-212, M-216, M-217, M-126, M-507, M-606), smoke on a host with free slots, queue the mains.
