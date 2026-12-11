# Brief: build map v2 in two styles, A "Field notebook" and C "Debate ledger" (owner, 2026-12-10, D-48)

Owner, verbatim: "Build both a field notebook and c debate lender" (= mock A and mock C of D-47).
Earlier owner request (same day): icons/avatars for each person making an argument, consistent across maps.
The lead declined caricatures (hard rule 1); the default here is NEUTRAL avatars, identical style for every
person, side shown by position only. No "how they've been described" tab yet (proposed, not approved).

Mock-ups to build from (scratchpad, not in git): /tmp/claude-1000/s/017873491826/scratchpad/mocks/
mock-a.html, mock-c.html, NOTES.md. Published private previews exist; do not republish.

Three parallel tasks, disjoint files:

## T1 (builder, Opus): generator + two pages
- `research/tools/math_map_v2.py`: read-only generator (stdlib + PyYAML), reusing `math_tree_html.collect()` /
  `math_trace.build()`; writes `docs/research/math/notebook.html` (mock A, full tree) and
  `docs/research/math/ledger.html` (mock C, full tree). Self-contained, no CDN / network; target < 3 MB each.
- Full data: all 234 nodes, 162 objects, 1,737 arguments (in panels / lanes, not as drawn nodes where that
  would explode), all ~200 people. ELI5/12/15/21 switch on both pages. Text from
  `docs/research/math/eli-objects.yaml` and `eli-nodes.yaml` (T3 writes the latter; if absent or an id is
  missing, fall back to the node's title/statement and show "plain-language text pending" at ELI5/12/15).
- Keep each mock's extra view (A: Follow an argument, generalised to any argument; C: guided tour) and add
  cross-links between the two pages (same deep-link hash scheme as tree.html: `#M-203`, `#A4`, `#AR-...`,
  plus `#P-<person-key>`).
- Avatars: one per person key in `docs/research/math/people.yaml`, generated deterministically from the key
  (monogram + abstract glyph), same size, weight and palette family for everyone; colour-blind safe; never
  encode side by colour or flattery. Person card: name, side as recorded, argument count, list of arguments.
- Must fix the mock limitations NOTES.md lists (A: tall tree -> collapse by default / branch navigator; phone).
- Verify: `--check` mode (counts drawn vs files of record, every id resolves), `node --check`, headless Firefox
  screenshots at each level, light/dark, phone width; look at them and fix. Write only: the generator, the two
  pages, one row each in `docs/research/math/README.md` and `research/tools/README.md`.

## T2 (Sonnet): readability pass on eli-objects.yaml
- Rewrite `eli12` and `eli15` of all 162 objects in `docs/research/math/eli-objects.yaml` so they read at
  their level: ELI12 like a good school science book (no ids, at most one number, no symbols); ELI15 like a
  quality newspaper science page (key numbers allowed, ids only in brackets, at most one formula in words).
  Keep `eli5`, `eli21` unchanged except for attribution fixes. Respect the sentence caps without semicolon joins.
- Attribution: "Day says" / "Critics say" only for positions the files of record attribute to them; the
  audit's own findings are labelled "The audit found" (e.g. M-910 A5/A3x). Fix at all four levels.
- Keep facts; add none. Remove the DRAFT header lines once done and replace with a one-line note of this pass.
  Write only that file.

## T3 (Sonnet): eli-nodes.yaml for the 234 hierarchy nodes
- New `docs/research/math/eli-nodes.yaml`, same schema as eli-objects.yaml (eli5/eli12/eli15/eli21/basis),
  keyed by node id in `docs/research/hierarchy.yaml` order, from the claim files `docs/research/claims/*.md`
  (statement, three verdicts, R4 paragraphs) and `docs/explain/`. Levels as in T2. Verdicts only as recorded;
  reading-dependent verdicts say so. Neutral: Day's claim and the critics' reply with equal care. Write only
  that file.

## Common rules
- AGENTS.md hard rules. Workstation: one process, < 500 MB, < 1 min per command. Worktree per task; if
  research/.venv is missing, symlink the main one (do not commit; remove before finishing).
- Commit with explicit paths, trailer block `Gap: owner` immediately followed by the Co-Authored-By line.
  Do not push. Report <= 300 words.
