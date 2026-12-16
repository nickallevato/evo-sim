"""Argument <-> math map: every mapped argument gets a citable id and a one-command test.

Usage (repo root, local, seconds):
  research/.venv/bin/python -I research/tools/arg_map.py index            # write docs/research/math/arguments.yaml + ARGUMENTS.md
  research/.venv/bin/python -I research/tools/arg_map.py show  <ref>      # trace: argument -> steps -> objects -> records/checks/papers -> node verdicts
  research/.venv/bin/python -I research/tools/arg_map.py test  <ref> [--run]
  research/.venv/bin/python -I research/tools/arg_map.py objinfo [M-2 | M-205 ...] [--gap link]   # compact object view for mapping agents
  research/.venv/bin/python -I research/tools/arg_map.py cards            # write docs/research/math/worklist/M-NNN.md, one work card per object short of standard

<ref> is an argument id (AR-xxxxxx), a math object (M-205), a hierarchy node (B2b), or a person key from
people.yaml (vox-day). `test` lists the record scripts that settle the arguments' maths; with --run it runs
each one in check mode (each record asserts its numbers and checks its saved .json; seconds each; a record
whose raw files are not held here prints "skip (raw not held)" and counts as PASS with a note). Simulation
checks (R4) are never run here: they are listed with their script, for the operator on the compute host.

Argument ids are a stable hash of (source map, locator, quote): AR- + 6 hex. They change only if the row's
text changes; `index` reports any id that disappeared since the last index. Ids are never renumbered: when an id
disappears and exactly one new row has the same source map and quote (or the same source map and locator with a
changed quote), `index` appends old -> new to docs/research/math/arg-aliases.yaml (append-only, committed) and
prints it; `show <old id>` follows the aliases (chains too) and says so. Mapping only: nothing here computes new
maths, moves a verdict or edits a source map.

Argument-level judgements (D-75) live in the sidecar docs/research/math/judgements.yaml, keyed by AR id (old ids
follow the aliases), so no source-map row changes shape. `index` validates each entry, copies it into its row in
arguments.yaml as `judgement:` (rows with no entry are written exactly as before) and prints "judged: N of M" in
ARGUMENTS.md; an invalid entry makes `index` exit 1.
"""
import datetime
import hashlib
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import math_trace  # noqa: E402

ROOT = math_trace.ROOT
MATH = math_trace.MATH
SRC = MATH / "sources"
PY = str(ROOT / "research/.venv/bin/python")
ALIASES = MATH / "arg-aliases.yaml"
ALIAS_HDR = ("# Alias registry for argument ids (research/tools/arg_map.py index appends; append-only, never edit or delete an entry).\n"
             "# An id is a hash of (source map, locator, quote); correcting a locator or quote changes it. old -> new keeps old citations resolvable.\n"
             "aliases:\n")
JUDGE = MATH / "judgements.yaml"
J_ARITH = ("holds", "error", "n/a")
J_SUPPORT = ("supports", "does-not-support", "depends-on-reading", "not-yet-computed", "no-maths")
J_KEYS = ("implied", "arithmetic", "math_support", "record", "date", "digest", "note")


def load_aliases():
    """old id -> new id, from the committed registry."""
    if not ALIASES.exists():
        return {}
    return {a["old"]: a["new"] for a in (yaml.safe_load(ALIASES.read_text()) or {}).get("aliases") or []}


def canon(ref, aliases=None):
    """Follow alias chains old -> ... -> current; returns (id, hops)."""
    aliases = load_aliases() if aliases is None else aliases
    hops, seen = [], {ref}
    while ref in aliases and aliases[ref] not in seen:
        ref = aliases[ref]
        hops.append(ref)
        seen.add(ref)
    return ref, hops


def record_aliases(old_rows, rows, gone):
    """For each vanished id, match exactly one new row (same source + quote, else same source + locator); append to the registry."""
    known = load_aliases()
    new_rows = [r for r in rows if r["id"] not in old_rows]
    out = []
    for g in gone:
        if g in known:
            continue
        o = old_rows[g]
        cands = [r for r in new_rows if r["source"] == o["source"] and r["quote"] == o["quote"]]
        by_quote = len(cands) == 1
        if not by_quote:
            cands = [r for r in new_rows if r["source"] == o["source"] and r["locator"] == o["locator"]]
        if len(cands) == 1:
            out.append((g, cands[0]["id"], by_quote, o, cands[0]))
    if out:
        text = ALIASES.read_text() if ALIASES.exists() else ALIAS_HDR
        today = datetime.date.today().isoformat()
        for g, n, by_quote, o, r in out:
            if by_quote:
                detail = f"locator corrected (same source map and quote): {o['locator']} -> {r['locator']}"
            else:
                detail = f"quote corrected (same source map and locator {o['locator']})"
            text += (f"  - old: {g}\n    new: {n}\n    date: '{today}'\n    source: {o['source']}\n"
                     f"    reason: {yaml.safe_dump(detail, width=10**6, allow_unicode=True).strip()}\n")
        ALIASES.write_text(text)
    return out


def people():
    reg = yaml.safe_load((MATH / "people.yaml").read_text()) or {}
    reg = reg.get("people", reg)
    alias = {}
    for key, p in reg.items():
        for a in [key, p.get("name", "")] + list(p.get("aliases") or []):
            alias[a.lower()] = (key, p.get("side", "?"))
    return alias


def who(speaker, alias):
    s = speaker.split("(")[0].strip().lower()
    relay = "relay" in speaker.lower()
    if s in alias:
        return alias[s] + (relay,)
    for a, v in alias.items():
        # whole-token match only (a substring match let "Jon" catch "John_Harshman")
        if a and len(a) > 2 and re.search(r"(?<![\w.'])" + re.escape(a) + r"(?![\w.'])", s):
            return v + (relay,)
    return ("unregistered:" + speaker.split("(")[0].strip()[:30], "?", relay)


def parse_sources():
    alias = people()
    rows = []
    for f in sorted(SRC.glob("*.md")):
        for line in f.read_text().splitlines():
            if not line.startswith("| ") or line.startswith("| Locator") or set(line) <= set("|- "):
                continue
            c = line.strip().strip("|").split(" | ")
            if len(c) < 8:  # malformed row: keep it, flag it
                c = c + [""] * (8 - len(c))
                flag = "short-row"
            elif len(c) > 8:  # a '|' inside the quote
                c = c[:2] + [" | ".join(c[2:len(c) - 5])] + c[-5:]
                flag = "merged-quote"
            else:
                flag = ""
            loc, spk, quote, rh, steps, objs, node, arith = [x.strip() for x in c]
            aid = "AR-" + hashlib.sha1(f"{f.stem}|{loc}|{quote}".encode()).hexdigest()[:6]
            person, side, relay = who(spk, alias)
            rows.append(dict(id=aid, source=f.stem, locator=loc, speaker=spk, person=person, side=side, relay=relay,
                             rh=rh, quote=quote[:300], steps=steps, objects=sorted(set(re.findall(r"M-\d{3}", objs))),
                             nodes=[n for n in re.split(r"[,;\s]+", node) if n and n not in ("-", "none", "n/a", "new")],
                             arithmetic=arith, flag=flag))
    return rows


def attach_judgements(rows):
    """D-75 sidecar: validate judgements.yaml and attach each entry to its row as `judgement`. Returns the problems."""
    if not JUDGE.exists():
        return []
    data = (yaml.safe_load(JUDGE.read_text()) or {}).get("judgements") or {}
    by_id, aliases, bad = {r["id"]: r for r in rows}, load_aliases(), []
    for key, j in data.items():
        aid, _ = canon(key, aliases)
        j, r = j or {}, by_id.get(aid)
        probs = []
        if r is None:
            probs.append("no such argument")
        elif "judgement" in r:
            probs.append(f"judged twice (as {aid})")
        elif r["rh"].startswith("rhetoric"):
            probs.append("rhetoric row: keeps its RH tag, not judged")
        probs += [f"unknown key {k}" for k in j if k not in J_KEYS]
        if not str(j.get("implied", "")).strip():
            probs.append("implied is empty (write 'none: <reason>')")
        if j.get("arithmetic") not in J_ARITH:
            probs.append(f"arithmetic must be one of {', '.join(J_ARITH)}")
        if j.get("math_support") not in J_SUPPORT:
            probs.append(f"math_support must be one of {', '.join(J_SUPPORT)}")
        elif j["math_support"] != "no-maths" and not str(j.get("record", "")).strip():
            probs.append("record is empty (the M-NNN record or open object behind math_support)")
        if not j.get("date"):
            probs.append("date is empty")
        if probs:
            bad += [f"{key}: {p}" for p in probs]
        else:
            r["judgement"] = {k: str(j[k]) for k in J_KEYS if k in j}
    return bad


def judged_line(rows, jbad=()):
    """The D-75 coverage line: judged: N of M, with counts by field when any are judged."""
    js = [r["judgement"] for r in rows if "judgement" in r]
    rh = sum(1 for r in rows if r["rh"].startswith("rhetoric"))
    line = (f"- Math judgement (D-75, `judgements.yaml`): judged: {len(js):,} of {len(rows):,} "
            f"({len(rows) - rh:,} judgeable; {rh:,} rhetoric-tagged rows are not judged); invalid sidecar entries: {len(jbad)}.")
    for f, vals in (("math_support", J_SUPPORT), ("arithmetic", J_ARITH)):
        if js:
            line += f" {f}: " + ", ".join(f"{v} {sum(1 for j in js if j[f] == v)}" for v in vals) + "."
    return line


def write_index(rows, orows, nrows, jbad=()):
    out = MATH / "arguments.yaml"
    old_rows = {}
    if out.exists():
        old_rows = {a["id"]: a for a in (yaml.safe_load(out.read_text()) or {}).get("arguments", [])}
    old = set(old_rows)
    ids = [r["id"] for r in rows]
    dup = {i for i in ids if ids.count(i) > 1}
    hdr = ("# GENERATED by research/tools/arg_map.py index from docs/research/math/sources/*.md. Do not edit; edit the source map.\n"
           "# `judgement:` (judged rows only) is copied from docs/research/math/judgements.yaml (D-75); edit it there.\n")
    out.write_text(hdr + yaml.safe_dump({"arguments": rows}, sort_keys=False, allow_unicode=True, width=200))
    gone = sorted(old - set(ids))
    new_aliases = record_aliases(old_rows, rows, gone)
    for g, n, by_quote, *_ in new_aliases:
        print(f"alias recorded: {g} -> {n} ({'same source + quote' if by_quote else 'same source + locator'})")
    unmapped = [g for g in gone if g not in {a[0] for a in new_aliases} and g not in load_aliases()]
    if unmapped:
        print(f"ids gone with no unique match (not aliased): {', '.join(unmapped)}")
    nmap = {n["id"]: n for n in nrows}
    by_obj = {}
    for r in rows:
        for o in r["objects"]:
            by_obj.setdefault(o, []).append(r)
    L = ["# Arguments and their maths", "",
         "GENERATED by `research/tools/arg_map.py index`. Every mapped argument (a located, verbatim statement from a source map) has a citable id `AR-xxxxxx`. "
         "Trace one with `arg_map.py show AR-xxxxxx`; re-test its maths with `arg_map.py test AR-xxxxxx --run`.", "",
         "## Coverage", "",
         f"- Arguments: {len(rows)} from {len({r['source'] for r in rows})} source maps; with at least one math object: {sum(1 for r in rows if r['objects'])}; "
         f"rhetoric-tagged: {sum(1 for r in rows if r['rh'].startswith('rhetoric'))}; dialectic with no object: "
         f"{sum(1 for r in rows if not r['objects'] and not r['rh'].startswith('rhetoric'))}.",
         f"- Speakers not in people.yaml: {len({r['person'] for r in rows if r['person'].startswith('unregistered')})}; malformed rows: {sum(1 for r in rows if r['flag'])}; duplicate ids: {len(dup)}.",
         f"- Ids gone since the last index: {', '.join(gone) if gone else 'none'}.",
         judged_line(rows, jbad), "",
         "## By math object (which arguments rest on each object)", "",
         "| Object | Tier | Rooting | Required | Arguments (person: id) |", "|---|---|---|---|---|"]
    for oid in sorted(orows):
        r = orows[oid]
        args = by_obj.get(oid, [])
        cell = "; ".join(f"{a['person']}: {a['id']}" for a in args[:12]) + (f"; +{len(args) - 12} more" if len(args) > 12 else "")
        L.append(f"| {oid} | T{r['tier']} | R{r['rooting']} | {r['required']} | {cell} |")
    L += ["", "## By person", "", "| Person | Side | Arguments | With maths | Objects touched |", "|---|---|---|---|---|"]
    per = {}
    for r in rows:
        per.setdefault((r["person"], r["side"]), []).append(r)
    for (p, s), rs in sorted(per.items(), key=lambda kv: -len(kv[1])):
        L.append(f"| {p} | {s} | {len(rs)} | {sum(1 for r in rs if r['objects'])} | {len({o for r in rs for o in r['objects']})} |")
    L += ["", "## Dialectic arguments with no math object (map gap)", "", "| Id | Source | Locator | Speaker | Node |", "|---|---|---|---|---|"]
    for r in rows:
        if not r["objects"] and not r["rh"].startswith("rhetoric"):
            L.append(f"| {r['id']} | {r['source']} | {r['locator'][:50]} | {r['speaker'][:30]} | {', '.join(r['nodes'])} |")
    (MATH / "ARGUMENTS.md").write_text("\n".join(L) + "\n")
    return dup, gone


def resolve(ref, rows, orows, nrows):
    alias = people()
    if ref.startswith("AR-"):
        new, hops = canon(ref)
        if hops:
            print(f"note: {ref} is an old id; it now resolves to {new} (docs/research/math/arg-aliases.yaml)")
        return [r for r in rows if r["id"] == new]
    if re.fullmatch(r"M-\d{3}", ref):
        return [r for r in rows if ref in r["objects"]] or [dict(id="(no argument)", objects=[ref], quote="", speaker="", locator="", nodes=[], source="", rh="", steps="", person="", side="")]
    if ref in {n["id"] for n in nrows}:
        return [r for r in rows if ref in r["nodes"]] or [dict(id="(node)", objects=[o for o, v in orows.items() if ref in v["used_by"]], quote="", speaker="", locator="", nodes=[ref], source="", rh="", steps="", person="", side="")]
    key = alias.get(ref.lower(), (ref,))[0]
    return [r for r in rows if r["person"] == key]


def show(sel, orows, nrows, defe):
    nmap = {n["id"]: n for n in nrows}
    for a in sel:
        print(f"{a['id']}  {a['person']} ({a['side']})  {a['source']} · {a['locator']}  [{a['rh']}]")
        if a["quote"]:
            print(f"  \"{a['quote'][:200]}\"")
        if a["steps"]:
            print(f"  steps: {a['steps'][:200]}")
        if a.get("judgement"):
            j = a["judgement"]
            print(f"  judged {j['date']}: implied {j['implied'][:160]} | arithmetic {j['arithmetic']} | "
                  f"math_support {j['math_support']} ({j.get('record', '-')})")
        for o in a["objects"]:
            r = orows.get(o)
            if not r:
                print(f"  {o}: not in objects.yaml")
                continue
            print(f"  {o} [{r['kind']}, {r['status']}] tier T{r['tier']} rooting R{r['rooting']} required {r['required']}"
                  f" | record {'yes' if r['record'] else 'no'} | checks {', '.join(r['evidence']) or '-'} | papers {', '.join(r['papers']) or '-'}")
        for n in a["nodes"]:
            if n in nmap:
                v = nmap[n]["v"]
                print(f"  node {n}: internal {v.get('internal')}, fidelity {v.get('fidelity')}, external {v.get('external')}; defeaters {', '.join(defe.get(n, [])) or '-'}")
                for k, t in (nmap[n].get("vs") or {}).items():
                    print(f"    scope ({k}): {t}")


def test(sel, orows, run, only=None):
    objs = [only] if only else sorted({o for a in sel for o in a["objects"]})
    fails = 0
    for o in objs:
        r = orows.get(o, {})
        py = MATH / f"records/{o}.py"
        if py.exists():
            cmd = [PY, "-I", str(py)]
            if run:
                p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
                ok = p.returncode == 0
                fails += not ok
                # a record whose raw files are not held on this host says "skip (raw not held)": pass, with a note
                note = " (note: skip, raw not held on this host; held-text quotes and raw-dependent json values not re-checked)" if ok and "skip (raw not held)" in p.stdout else ""
                print(f"{o}: record {'PASS' if ok else 'FAIL'}{note}" + ("" if ok else f"\n  {(p.stderr or p.stdout).strip()[-300:]}"))
            else:
                print(f"{o}: record  -> {' '.join(cmd[1:])}")
        else:
            print(f"{o}: no record ({r.get('status', '?')})")
        for e in r.get("evidence", []):
            print(f"{o}: check {e} (host run; scripts in its write-up; not run here)")
    return fails


def cards(orows, nrows, rows):
    d = MATH / "worklist"
    d.mkdir(exist_ok=True)
    for old in d.glob("M-*.md"):
        old.unlink()
    objs = {o["id"]: o for o in yaml.safe_load((MATH / "objects.yaml").read_text())["objects"]}
    nmap = {n["id"]: n for n in nrows}
    index = []
    for oid, r in sorted(orows.items()):
        gaps = r["gaps"]
        if not gaps:
            continue
        o = objs[oid]
        args = [a for a in rows if oid in a["objects"]]
        lb = [u for u in r["used_by"] if nmap.get(u, {}).get("lb")]
        size = "S" if set(gaps) <= {"link", "variables", "search"} else "M" if "sim" not in gaps else "L (CPU)"
        index.append((0 if lb else 1, oid, gaps, size, lb))
        L = [f"# Work card {oid}", "", "GENERATED by `research/tools/arg_map.py cards`; regenerate after any change. One card = one issue for the math team.", "",
             f"**Statement:** {o['statement']}", "",
             f"- Kind / resolution / status: {o['kind']} / {o['resolution']} / {o['status']}" + (f" (blocked on: {o.get('blocked_on')})" if o.get("blocked_on") else ""),
             f"- Now: tier T{r['tier']}, rooting R{r['rooting']}; required: {r['required']}. **Gaps:** {', '.join(gaps)}. Size: {size}.",
             f"- Used by nodes: {', '.join(r['used_by']) or '-'}" + (f" (load-bearing: {', '.join(lb)})" if lb else ""),
             f"- Record: {'docs/research/math/records/' + oid + '.py' if r['record'] else 'none'}; checks linked: {', '.join(r['evidence']) or 'none'}; papers cited: {', '.join(r['papers']) or 'none'} (held in full: {', '.join(r['papers_held']) or 'none'})",
             f"- Positions: Day: {o['positions']['day'][:300]}", f"  Critic: {o['positions']['critic'][:300]}", "",
             f"## Arguments that rest on it ({len(args)})", ""]
        L += [f"- {a['id']} {a['person']} ({a['side']}), {a['source']} · {a['locator'][:60]}" for a in args[:25]]
        if len(args) > 25:
            L.append(f"- +{len(args) - 25} more: `arg_map.py show {oid}`")
        L += ["", "## What closes each gap", ""]
        what = {
            "papers": "Find and cite the published work: a paper with the maths (derivation or model) and, where the object is a quantity, a paper with experiments or data. Record keys in bib-literature.md, quotes verbatim with locators in quotes-literature.md, then `literature:` on the object. Not held -> owner fetch list (no paywall bypass, hard rule 6).",
            "search": "Record a search for other research with maths on this argument (`literature.search`: date, where, query, what was found, including 'none found').",
            "reproduce": "Extend the record so it reproduces the paper's own equation or table (assert against the quoted numbers, `literature.reproduces`).",
            "link": "Add `evidence:` for each R4 check that computes this object, after confirming the R4 section actually tests this statement.",
            "variables": "Fill `variables:` with parameters.yaml keys; add missing keys with source and `verified:`.",
            "sim": "Simulation cross-check: design-check (both sides' bands reachable, pre-registered) then run on the compute host; see compute-manifest.md. CPU: only when the owner frees it.",
            "settle": "Object is open or blocked: settle it (derivation/lookup) or record the blocker for the owner card.",
        }
        L += [f"- **{g}**: {what[g]}" for g in gaps]
        L += ["", f"Test now: `research/.venv/bin/python -I research/tools/arg_map.py test {oid} --run`"]
        (d / f"{oid}.md").write_text("\n".join(L) + "\n")
    index.sort()
    W = ["# Math worklist", "", "GENERATED by `research/tools/arg_map.py cards`. One card per object short of the standard (README, 'Traceability standard').",
         "The math team takes cards one at a time, as issues come up. Order: load-bearing first, then small before large. A card is closed when `math_trace.py` shows no gaps for it.", "",
         f"Cards: {len(index)}; load-bearing: {sum(1 for x in index if x[0] == 0)}; needing CPU: {sum(1 for x in index if 'sim' in x[2])}.", "",
         "| Card | Load-bearing nodes | Gaps | Size |", "|---|---|---|---|"]
    W += [f"| [{oid}](worklist/{oid}.md) | {', '.join(lb)} | {', '.join(g)} | {s} |" for _, oid, g, s, lb in index]
    (MATH / "WORKLIST.md").write_text("\n".join(W) + "\n")
    return len(index)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    orows, nrows, *_ = math_trace.build()
    rows = parse_sources()
    jbad = attach_judgements(rows)
    defe = {}
    for d in (yaml.safe_load((ROOT / "docs/research/argmap/defeaters.yaml").read_text()) or []):
        defe.setdefault(d.get("target"), []).append(d["id"])
    cmd = argv[0]
    if cmd == "objinfo":  # compact view for mapping agents: objinfo M-001 M-205 ... | objinfo M-1 (prefix) | objinfo --gap link
        objs = {o["id"]: o for o in yaml.safe_load((MATH / "objects.yaml").read_text())["objects"]}
        want = argv[1:]
        gap = want[want.index("--gap") + 1] if "--gap" in want else None
        pre = [w for w in want if not w.startswith("--") and w != gap]
        for oid, r in sorted(orows.items()):
            if pre and not any(oid.startswith(w) for w in pre):
                continue
            if gap and gap not in r["gaps"]:
                continue
            o = objs[oid]
            print(f"{oid} | {o['kind']}/{o['resolution']}/{o['status']} | used_by {','.join(r['used_by'])} | req {r['required']} | gaps {','.join(r['gaps'])}")
            print(f"  S: {o['statement'][:260]}")
            print(f"  papers: {','.join(r['papers']) or '-'} | near checks: {','.join(r.get('near', [])) or '-'} | linked: {','.join(r['evidence']) or '-'}")
        return 0
    if cmd == "index":
        dup, gone = write_index(rows, orows, nrows, jbad)
        for b in jbad:
            print(f"judgements.yaml: {b}")
        print(f"{len(rows)} arguments, {sum(1 for r in rows if r['objects'])} with maths; duplicates {len(dup)}; gone {len(gone)}; "
              f"judged {sum(1 for r in rows if 'judgement' in r)}; invalid judgements {len(jbad)}")
        return 1 if dup or jbad else 0
    if cmd == "cards":
        print(f"{cards(orows, nrows, rows)} cards written")
        return 0
    if cmd in ("show", "test") and len(argv) > 1:
        sel = resolve(argv[1], rows, orows, nrows)
        if not sel:
            print("no match")
            return 1
        if cmd == "show":
            show(sel, orows, nrows, defe)
            return 0
        only = argv[1] if re.fullmatch(r"M-\d{3}", argv[1]) else None
        return 1 if test(sel, orows, "--run" in argv, only) else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
