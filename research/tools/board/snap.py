"""Snapshot claim verdicts to JSON for a board patch: id -> side, three values, and the ruled scopes.

A scoped value is written as '<value> (scoped[, leaning ..., ... certainty])' and its verbatim
`verdict_scope` line goes under 'scope', so a board patch built from the snapshot cannot carry
it bare (EVO-83 MAJOR-7; EVO-74 MAJOR-2). Usage: snap.py <out.json>
"""
import glob, json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "checks"))
import lint_research as L

out = {}
for p in sorted(glob.glob(os.path.join(L.CLAIMS, "*.md"))):
    if os.path.basename(p).startswith('_'): continue
    fm, _ = L.parse(p)
    rec = {'side': fm['side'], **{k: L.verdict_label(fm, k) for k in L.FIELDS}}
    scope = {k: L.scope_text(fm, k) for k in L.FIELDS if L.scope_text(fm, k)}
    if scope:
        rec['scope'] = scope
    out[str(fm['id'])] = rec
json.dump(out, open(sys.argv[1], 'w'), indent=0)
