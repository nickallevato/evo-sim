# 2026-12-10 (D-49, F12): board patch adding a "Traceability" panel: how well each side's arguments are rooted. Computation tier
# T0-T4 and rooting R0-R3 of the math objects (docs/research/math/README.md, Traceability standard; owner definition of "rooted"
# 2026-12-10), by side and for the people with at least 5 objects, plus the load-bearing nodes by tier. All numbers are computed
# at run time from math_trace.build() and arg_map.parse_sources(), the same code that writes TRACEABILITY.md and docs/people/.
# Both sides are shown in the same columns. The panel is inserted before "Roadmap: everything outstanding".
# NOT a refresh of the rest of the page: counts elsewhere on the board were last patched by upd24 (2026-10-18) and are untouched; no
# verdict value moves and no verdict field is set. Run from docs/research/:
#   ../../research/.venv/bin/python -I ../../research/tools/board/upd25.py
# then research/tools/board/scope_guard.py. Patches status.html in place; the anchor assert stops a second run. Do not publish
# before the board's other counts are brought to the files of record (the lead publishes).
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path('../../research/tools').resolve()))
import arg_map, math_trace

p = 'status.html'; s = open(p).read()
assert 'upd25' not in s and 'upd24 applied' in s

orows, nrows, *_ = math_trace.build()
rows = arg_map.parse_sources()
C = collections.Counter
TN = {0: 'mapped only', 1: 'record, speaker inputs', 2: 'record rooted in a study or parameter', 3: 'R4 check linked', 4: 'stochastic simulation linked'}
RN = {0: 'cites no paper', 1: 'papers cited, none held', 2: 'a cited paper held in full', 3: 'literature complete (maths and experiment held, reproduced, search recorded)'}

def objs_of(sel):
    return sorted({o for r in sel for o in r['objects'] if o in orows})

def cells(objs):
    t, r = C(orows[o]['tier'] for o in objs), C(orows[o]['rooting'] for o in objs)
    short = sum(1 for o in objs if orows[o]['gaps'])
    return ''.join(f'<td>{t[k]}</td>' for k in range(5)) + ''.join(f'<td>{r[k]}</td>' for k in range(4)) + f'<td>{short}</td>'

HEAD = ('<thead><tr><th scope="col">{what}</th><th scope="col">Objects</th>'
        + ''.join(f'<th scope="col">T{k}</th>' for k in range(5)) + ''.join(f'<th scope="col">R{k}</th>' for k in range(4))
        + '<th scope="col">Short of required</th></tr></thead>')

side_name = {'day': 'Day', 'critic': 'Critics', 'ally': 'Allies of Day', 'literature': 'Literature (cited papers)'}
body = ''
for side in ('day', 'critic', 'ally', 'literature'):
    o = objs_of([r for r in rows if r['side'] == side])
    if o:
        body += f'      <tr><th scope="row">{side_name[side]}</th><td>{len(o)}</td>{cells(o)}</tr>\n'
allobj = sorted(orows)
body += f'      <tr><th scope="row">All {len(allobj)} objects</th><td><b>{len(allobj)}</b></td>{cells(allobj)}</tr>\n'

import yaml
reg = yaml.safe_load((math_trace.MATH / 'people.yaml').read_text())
reg = reg.get('people', reg)
by = collections.defaultdict(list)
for r in rows:
    if not r['person'].startswith('unregistered'):
        by[r['person']].append(r)
prow = ''
for k in sorted(by, key=lambda k: (-len(objs_of(by[k])), k)):
    o = objs_of(by[k])
    if len(o) < 5:
        continue
    nm = reg[k]['name'].split(' (')[0]
    prow += f'      <tr><th scope="row">{nm} <span class="mono">({reg[k]["side"]})</span></th><td>{len(o)}</td>{cells(o)}</tr>\n'

lb = [r for r in nrows if r['lb']]
lbt = C(r['tier'] for r in lb)
nt = C(r['tier'] for r in nrows)
gaps = C(g for r in orows.values() for g in r['gaps'])
met = sum(1 for r in orows.values() if not r['gaps'])

panel = f'''<section>
  <h2>Traceability: how well each side's arguments are rooted</h2>
  <p>Every math object (a formula, parameter, inference or empirical claim that an argument rests on) is graded on two axes. <b>Computation tier</b>: T0 mapped only, T1 a record with asserts, T2 the record has an input from a study or a verified parameter, T3 an R4 check with a script is linked, T4 the check or record is stochastic. <b>Rooting</b> (owner definition, 2026-12-10: a paper with experiments and math, and whatever other research exists with math on the argument): R0 cites no paper, R1 cites papers, none held in full, R2 a cited paper is held in full, R3 the literature is complete and the record reproduces the paper's equation or table. Each object has a required level by its kind; "short of required" counts objects with at least one open gap. An object that several people use is counted once per row.</p>
  <table class="rm">
    {HEAD.format(what='Side')}
    <tbody>
{body}    </tbody>
  </table>
  <p><b>By person</b> (registered speakers with at least 5 objects; every person with an argument has a page in <span class="mono">docs/people/</span> with the same grading per statement):</p>
  <table class="rm">
    {HEAD.format(what='Person')}
    <tbody>
{prow}    </tbody>
  </table>
  <p>Hierarchy nodes by best tier of their objects and R4 checks: {', '.join(f'T{k} {nt[k]}' for k in sorted(nt))} ({len(nrows)} nodes). Load-bearing nodes ({len(lb)}): {', '.join(f'T{k} {lbt[k]}' for k in sorted(lbt))}. Objects meeting their required level: {met} of {len(orows)}. Open gaps (an object can have several): {', '.join(f'{g} {n}' for g, n in gaps.most_common())}.</p>
  <p>Read the table for both sides alike: a low tier or rooting means the audit has not yet reproduced or sourced the maths behind that argument, not that the argument is wrong; the verdicts above are unchanged. Generated by <span class="mono">research/tools/board/upd25.py</span> from <span class="mono">math_trace.py</span> (the same grading as <span class="mono">docs/research/math/TRACEABILITY.md</span>).</p>
</section>

'''

anchor = '<section>\n  <h2>Roadmap: everything outstanding</h2>'
assert s.count(anchor) == 1
s = s.replace(anchor, panel + anchor, 1)
assert s.count('<!-- upd24 applied 2026-10-18 -->') == 1
s = s.replace('<!-- upd24 applied 2026-10-18 -->', '<!-- upd25 applied 2026-12-10 -->\n<!-- upd24 applied 2026-10-18 -->', 1)
open(p, 'w').write(s)
print(f'upd25: panel inserted ({len(allobj)} objects, {len(prow.splitlines())} person rows)')
