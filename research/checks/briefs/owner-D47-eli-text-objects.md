# Brief: four-level explanations for all 162 math objects (owner, 2026-12-10, D-47)

Owner: "use another subagent if it helps". The v2 map (mock-ups: owner-D47-math-tree-mocks.md) needs an
ELI5 / ELI12 / ELI15 / ELI21 explanation for every node and object. This task covers the 162 math objects only;
claim nodes come later. It does not depend on which visual direction the owner picks.

## Deliverable
`docs/research/math/eli-objects.yaml`: one entry per M-id, in objects.yaml order:
```yaml
M-203:
  eli5:  "..."   # <= 2 short sentences, everyday words, no numbers unless essential, no jargon
  eli12: "..."   # <= 3 sentences; may name the idea (e.g. "fixation") and say it once in plain words
  eli15: "..."   # <= 4 sentences; the quantity, what it depends on, why it matters to the argument
  eli21: "..."   # <= 5 sentences; formula or model in words/symbols, variables, status, what is still open
  basis: [objects.yaml, claims/B1c-....md]   # files the text was written from
```
Plus a generator-free validator run: every M-id in objects.yaml present, no extra ids, all four levels non-empty.

## Rules
- Write only from the files of record: the object's entry in `docs/research/math/objects.yaml`, its record
  `records/M-NNN.py/.json` docstring, the claim files in its `used_by`, `docs/explain/` wording. Use
  `research/tools/arg_map.py objinfo M-NNN` for a compact view. Never add a number, verdict, paper or claim the
  files do not give; when the object is open, blocked or contested, say so at every level.
- Neutral (hard rule 1): where the object carries a dispute, state what Day says and what critics say with equal
  care at every level, including ELI5. No loaded words ("debunked", "destroys", "crank", "proves").
- Simplifications must stay true. If a level cannot be made simple without becoming false, say less.
- Work in your worktree; commit with explicit paths, trailer block `Gap: owner` then the Co-Authored-By line with
  no blank line between. Do not push. Workstation limits: one process, <500 MB, <1 min.
- Report <= 300 words: commit, counts, objects where you had to say "open/contested", any where the files of
  record disagree with each other (list ids, do not fix them).
