"""rd_count.py: re-derive the reading-dependent (RD) counts from the claim files (B76, D-70).

Method (one rule, stated so the count can be redone):
 1. Read each docs/research/claims/*.md (not _TEMPLATE) and take the YAML front matter.
 2. Inside the first `verdicts:` block, a FIELD is a line `  internal|fidelity|external: <value>  # <comment>`.
    It counts as a reading-dependent verdict field when its comment (the text after the first `#`) BEGINS
    with `reading-dependent` (the declaration form) and the value is not `pending` / `n/a`. A passing mention
    ('SCOPED, not reading-dependent'; 'RH-18's tag is reading-dependent') is not a field. Comment lines under
    the block and the `verdict_scope:` block are not fields. One count per (claim, field).
 3. Claims = distinct files with at least one such field.
 4. RH-tag items are counted separately: claims with no RD verdict field that have a line (front
    matter or body) with an `RH-<n>` ledger id and `reading-dependent` not preceded by `not `.
Prints the list. Total reading-dependent verdicts = fields + RH-tag items.
Run: python3 -I research/tools/rd_count.py   (reads files only; <1 s)
"""
import re, glob, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'research', 'claims')
RD = re.compile(r'(?<!not )reading-dependent', re.I)
fields, claims, rh = [], set(), []
for f in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(f)
    if name.startswith('_'): continue
    lines = open(f, encoding='utf-8').read().split('\n')
    if lines[0].strip() != '---': continue
    end = lines.index('---', 1)
    fm = lines[1:end]
    seen, inv = set(), False
    for l in fm:
        if re.match(r'^verdicts:', l): inv = True; continue
        if inv and re.match(r'^\S', l): inv = False
        m = re.match(r'^  (internal|fidelity|external):\s*(.*)$', l)
        if inv and m and m.group(1) not in seen:
            seen.add(m.group(1))
            val = m.group(2).split('#')[0].strip().strip('"\'')
            if re.match(r'\s*reading-dependent', l.partition('#')[2], re.I) and val not in ('pending', 'n/a'):
                fields.append((name, m.group(1), val)); claims.add(name)
for f in sorted(glob.glob(os.path.join(root, '*.md'))):
    name = os.path.basename(f)
    if name.startswith('_') or name in claims: continue
    for i, l in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
        m = re.search(r'RH-\d+', l)
        if m and RD.search(l):
            rh.append((name, m.group(0), i)); break
for x in fields: print('field', *x)
for x in rh: print('rh-tag', *x)
print(f'{len(claims)} claims, {len(fields)} verdict fields, {len(rh)} RH-tag items, {len(fields)+len(rh)} in all')
