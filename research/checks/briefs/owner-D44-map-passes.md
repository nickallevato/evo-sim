# Brief owner-D44-map-passes: map, don't calculate (D-44)

Owner, 2026-12-10, verbatim: "can you map it but not calc it?" The task is to fill every **mapping** gap on the work cards (`docs/research/math/WORKLIST.md`) and **compute nothing**: no new numbers, no record changes, no simulations, no verdict or status moves. The calculating gaps (`reproduce`, `sim`, and settling open objects) stay with the math team (`MATH-TEAM.md`).

All passes are run by a general-purpose agent on Sonnet, one pass at a time (one agent per shared file). A pass writes **only its annotation file** under `docs/research/math/annotations/`. It never edits `objects.yaml` directly. The lead applies the file with `research/tools/apply_annotations.py`, which validates keys, ids, bib keys and parameter keys, then spot-checks a seeded sample of 8 entries (D-38).

## Tools (local, seconds)
- `research/.venv/bin/python -I research/tools/arg_map.py objinfo M-2` prints a compact view of every object whose id starts with M-2: statement, used_by, required level, gaps, papers already cited, and the R4 checks named near it. `objinfo --gap link` lists only the objects with that gap.
- `arg_map.py show M-205` lists the arguments (with quotes) that rest on the object.
- Grep `docs/research/sources/bib-literature.md` for bib keys and `docs/research/parameters.yaml` for parameter keys. Never read the big files whole.
- `docs/research/math/literature-candidates.md` holds the search results for 16 math families. Read only the section you need (grep `^## `).

## Annotation file format
```yaml
M-205:
  family: 4                                   # 1-16 from literature-candidates.md, or "none"
  variables: [population.Ne_modern_human]     # existing parameters.yaml keys only (full dotted path)
  variables_missing: ["offspring variance Vk, human"]   # inputs with no key (the math team adds keys)
  required_tier: T2+R3                        # ONLY if the default (objinfo 'req') is wrong for this object
  required_reason: "every input uncited (rule F): a simulation would show only the input"
  literature:
    math: [CrowKimura1970]                    # bib-literature keys only
    experiment: []                            # bib keys only
    related: []                               # bib keys only, either side
    candidates: ["Wright 1938, Genetics 23:216 (literature-candidates.md §4, S)"]   # not in bib yet: citation + section + evidence tag
    search: "literature-candidates.md §4 (2026-12-10)"   # only if that section really covers this object's maths
  evidence: [R4-F2-A]                         # pass 2 only
  evidence_loc: {R4-F2-A: "§ 'A interpretation', l.120-134: tests a = ln R / ln 100"}   # pass 2 only
```
Omit any key you have nothing for. Do not invent bib keys or parameter keys. A paper goes under `math`/`experiment`/`related` **only** if it is in bib-literature.md **and** it actually bears on this object (its maths, or data on this quantity). Otherwise it goes under `candidates`. Speaker texts (Day, critics) are not literature.

## Pass 1a and 1b: families, variables, literature (pass 1a: objects M-0, M-1, M-2, M-3; pass 1b: M-4 to M-9)
For each object in range whose gaps include `papers`, `search` or `variables`:
- Assign a family, or "none".
- Map variables to existing parameter keys, and list the missing inputs.
- Fill `literature` from bib-literature and literature-candidates.
- Fill `search` only when the family section covers the object's maths.
- Set `required_tier` only with a reason. The defaults are in `docs/research/math/README.md` ("Traceability standard").
- Identities, arithmetic of a speaker's figures and rhetoric get `family: none`, no literature, and no search. List any object you are unsure of at the end of the report.

Output: `annotations/map-1a.yaml` or `annotations/map-1b.yaml`.

## Pass 2: evidence links (objects with gap `link`: `objinfo --gap link`)
For each such object, check whether each nearby R4 check **actually computes or simulates this object's statement**:
- Grep the R4 write-up (`research/checks/results/<id>.md`) for the object's key quantity. Read only the matching section.
- If it does, add the R4 id to `evidence` and add a section locator (heading plus line range, and what it tests) to `evidence_loc`.
- If it does not, leave the object out of the file and list it as "rejected: <object> <R4>" at the end of the report.
- The X1 files (R4-X1-*) and RHclose files are scoring or rule notes. They are not evidence.

Output: `annotations/evidence-2a.yaml` (M-0 to M-3) or `evidence-2b.yaml` (M-4 to M-9).

## Pass 3: argument gaps (`docs/research/math/ARGUMENTS.md`)
1. **The 61 dialectic rows with no math object.** For each, read the row in its source map. Then either put existing object id(s) in the row's Objects column (the row's text and quote are unchanged), or, when no object fits, list a proposed new object in `annotations/new-objects-3.yaml`: statement, kind, both positions, used_by, sources. The lead adds it. Rhetoric rows that were mis-tagged are listed, not retagged.
2. **The 94 speakers missing from people.yaml.** Add aliases or persons, with side, following the file's comments. Names come from the row; nothing is invented.
3. **The 9 malformed rows** (7 in camestros-cf.md, 2 in branch-E.md). Fix only the table syntax (pipes inside quotes become `\|`). Change no words.

Allowed paths: `docs/research/math/sources/*.md` (the Objects column and table syntax only), `docs/research/math/people.yaml`, `annotations/new-objects-3.yaml`.

## Rules for every pass
- Hard rules 1-4, 6 and 8 of `AGENTS.md` apply.
- Compute nothing and fetch nothing. Pass 1 may run at most 10 web searches, and only to place an object that has no family. Record each one under `candidates` with evidence tag S.
- Commit only the allowed paths with explicit paths, on branch `research`. End with one trailer block: `Gap: owner`, then a `Co-Authored-By` line. Put "D-44" in the body. Do not push.
- Report in at most 300 words: the commit, objects annotated, family "none" count, rejected links (pass 2), uncertain items, and failures.
