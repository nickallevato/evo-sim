# Brief: interactive math-tree map (owner request, 2026-12-10, D-46)

Owner, verbatim: "have a subagent genrate a visual, browsable, scrollable, zoomable, clickable 'map' of the 'math tree'"

## Deliverable
1. `research/tools/math_tree_html.py`: a read-only generator (stdlib + PyYAML only, as already used by
   `research/tools/math_trace.py` / `arg_map.py`) that reads the files of record and writes ONE
   self-contained page, `docs/research/math/tree.html`. Reuse `math_trace.build()` for tiers, rooting and gaps
   instead of recomputing them.
2. `docs/research/math/tree.html`: generated output. No CDN, no external scripts, fonts or network calls
   (the repo is public and the page is served by GitHub Pages from `master` `/docs`); inline vanilla JS + SVG
   or canvas. Target size under ~2 MB.

## What the map shows
- **Tree:** hierarchy nodes from `docs/research/hierarchy.yaml` (root -> branches A..F etc. -> sub-claims),
  with each math object M-NNN from `docs/research/math/objects.yaml` hung under the nodes in its `used_by`
  (an object under several nodes appears linked to each; pick a layout that does not explode: e.g. place once,
  draw extra edges faintly, or show "also used by" in the panel). Arguments (`arguments.yaml`, AR-ids) are NOT
  drawn as nodes (1,737 of them); show their count on each object and list them in the click panel.
- **Encodings:** load-bearing nodes marked; node verdicts (internal / fidelity / external) as small badges;
  objects coloured by computation tier T0..T4 and marked by rooting R0..R3, with "meets required level" visible.
  A legend.
- **Interaction:** pan (drag), zoom (wheel / pinch / +- buttons), fit-to-screen, collapse/expand subtrees,
  click any node or object -> side panel with: id, title/statement, kind, status, tier, rooting, gaps, required
  level, variables, literature (papers held / not held), evidence (R4 check ids), record path, linked arguments
  (AR-id, speaker, short quote, source), and parents/children as clickable links that pan to them.
  Search box (id or text) that pans to and highlights matches. Filters: by tier, rooting, gap, branch,
  load-bearing only. URL hash `#M-203` / `#A4` deep-links to an item.
- Readable in light and dark (`prefers-color-scheme`), works on a phone.

## Allowed paths
Write only: `research/tools/math_tree_html.py`, `docs/research/math/tree.html`, and one row each in the files
table of `docs/research/math/README.md` and `research/tools/README.md`. Do not touch objects.yaml, hierarchy,
claims, records, or any other shared file. Do not regenerate other generated files.

## Rules
- Neutral (hard rule 1): no side-coloured judgement beyond the recorded verdict fields; quotes in the panel are
  verbatim from `arguments.yaml`/source maps, truncated with an ellipsis only.
- Workstation only for generation: one process, <500 MB, <1 min. No compute hosts needed.
- Check the page parses (e.g. a quick `python -I -c` that the embedded JSON loads and every `used_by` id
  resolves) and report counts drawn vs counts in the files of record. If a headless browser is available,
  take one screenshot; otherwise say it was not visually checked.
- Commit in your worktree with explicit paths, trailer block `Gap: owner` immediately followed by the
  Co-Authored-By line (no blank line between). Do not push; the lead merges.
- Report <= 300 words: commit hashes, file sizes, counts, what was and was not verified, known limitations.
