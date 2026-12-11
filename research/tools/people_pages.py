"""Per-person argument pages from the math map (read-only over the map; writes docs/people/).

Usage (repo root): research/.venv/bin/python -I research/tools/people_pages.py [MAPDIR ...]
  default MAPDIR = docs/research/math/sources. Each map's objects come from the objects.yaml
  beside its sources/ folder (docs/research/math/objects.yaml for the real map).
Writes docs/people/<slug>.md (every argument the person made: AR-id, quote, locator, RH tag, steps,
math objects with status, record, computation tier T0-T4, rooting R0-R3, required level and open gaps; a
tier/rooting summary on top) and docs/people/README.md (index with the same counts). With the default map the
tiers come from math_trace.build() and the AR-ids from arg_map.parse_sources() (the traceability standard,
docs/research/math/README.md); with a custom MAPDIR (smoke tests) both are omitted. Speakers resolve through
docs/research/math/people.yaml; unknown speakers are listed in the index as "unregistered".
"""
import collections
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/people"


def registry():
    reg = yaml.safe_load((ROOT / "docs/research/math/people.yaml").read_text())["people"]
    alias = {}
    for slug, p in reg.items():
        for a in p["aliases"] + [p["name"], slug]:
            alias[a.lower()] = slug
    return reg, alias


def parse_map(path):
    lines = path.read_text().splitlines()
    title = next((l.lstrip("# ").strip() for l in lines if l.startswith("# ")), path.stem)
    hdr, rows = None, []
    for l in lines:
        if not l.startswith("|"):
            continue
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if hdr is None and "Speaker" in cells:
            hdr = [c.lower() for c in cells]
            continue
        if hdr and set(l) <= set("|-: "):
            continue
        if hdr and len(cells) > len(hdr) and "quote" in hdr:  # a '|' inside the quote cell: re-join it
            q, tail = hdr.index("quote"), len(hdr) - hdr.index("quote") - 1
            cells = cells[:q] + [" | ".join(cells[q:len(cells) - tail])] + cells[len(cells) - tail:]
        if hdr and len(cells) >= len(hdr):
            rows.append(dict(zip(hdr, cells)))
    return title, rows


def objects_for(mapdir):
    f = mapdir.parent / "objects.yaml"
    if not f.exists():
        return {}
    data = yaml.safe_load(f.read_text()) or {}
    objs = data["objects"] if isinstance(data, dict) else data
    return {o["id"]: o for o in objs or []}


def trace_data():
    """({object id: math_trace row}, {(source stem, locator, quote[:80]): AR-id}) for the real map."""
    import arg_map
    import math_trace
    orows = math_trace.build()[0]
    rows = arg_map.parse_sources()
    ids = {(r["source"], r["locator"], r["quote"][:80]): r["id"] for r in rows}
    loc = collections.defaultdict(list)  # fallback when the quote cell differs by an escaped '|'
    for r in rows:
        loc[(r["source"], r["locator"])].append(r["id"])
    ids.update({k: v[0] for k, v in loc.items() if len(v) == 1})
    return orows, ids


def tag(t):
    """'T2 R1 (req T2+R3; gaps papers, search)' for one math_trace row."""
    if not t:
        return ""
    gaps = f"; gaps {', '.join(t['gaps'])}" if t["gaps"] else ""
    return f"T{t['tier']} R{t['rooting']} (req {t['required']}{gaps})"


def summary(objs, orows):
    """Counts of the distinct objects by tier and rooting, and how many fall short of their required level."""
    rows = [orows[i] for i in objs if i in orows]
    tc, rc = collections.Counter(r["tier"] for r in rows), collections.Counter(r["rooting"] for r in rows)
    short = sum(1 for r in rows if r["gaps"])
    t = ", ".join(f"T{k} {tc[k]}" for k in sorted(tc)) or "none"
    r = ", ".join(f"R{k} {rc[k]}" for k in sorted(rc)) or "none"
    return t, r, short, len(rows)


def main(argv):
    dirs = [Path(a) for a in argv] or [ROOT / "docs/research/math/sources"]
    orows, arids = trace_data() if not argv else ({}, {})
    reg, alias = registry()
    per = collections.defaultdict(list)
    unknown = collections.Counter()
    for d in dirs:
        d = d if d.is_absolute() else ROOT / d
        objs = objects_for(d)
        for m in sorted(d.glob("*.md")):
            title, rows = parse_map(m)
            for r in rows:
                sp = r.get("speaker", "")
                mm = re.match(r"\s*([^()]+?)\s*(?:\((?:relaying|relay of)\s+([^)]+)\))?\s*$", sp)
                who, relay = (mm.group(1), mm.group(2)) if mm else (sp, None)
                slug = alias.get(who.strip().lower())
                if not slug:
                    unknown[who] += 1
                    continue
                ids = re.findall(r"M-\d{3}", r.get("objects", ""))
                per[slug].append({"source": title, "map": m.relative_to(ROOT).as_posix(), "relay": relay,
                                  "row": r, "objs": [(i, objs.get(i)) for i in ids],
                                  "ar": arids.get((m.stem, r.get("locator", ""), r.get("quote", "")[:80])) or arids.get((m.stem, r.get("locator", "")), "")})
    OUT.mkdir(parents=True, exist_ok=True)
    idx = ["# People and their arguments", "",
           "Generated by `research/tools/people_pages.py` from the math map. Do not edit by hand.", "",
           "| Person | Side | Statements | Math objects | Open objects |" + (" By tier | By rooting | Short of required |" if orows else ""),
           "|---|---|---|---|---|" + ("---|---|---|" if orows else "")]
    for slug in sorted(per, key=lambda s: (reg[s]["side"], reg[s]["name"])):
        p, items = reg[slug], per[slug]
        allobj = {i: o for it in items for i, o in it["objs"]}
        nopen = sum(1 for o in allobj.values() if o and o.get("status") != "resolved")
        tcount, rcount, short, nrow = summary(allobj, orows)
        idx.append(f"| [{p['name']}]({slug}.md) | {p['side']} | {len(items)} | {len(allobj)} | {nopen} |"
                   + (f" {tcount} | {rcount} | {short} of {nrow} |" if orows else ""))
        out = [f"# {p['name']} ({p['side']})", "",
               "Generated by `research/tools/people_pages.py` from the math map. Do not edit by hand.", ""]
        if orows:
            out += ["## Tier and rooting of the objects behind these arguments", "",
                    f"{len(allobj)} distinct math objects ({nrow} graded). Computation tier: {tcount}. Rooting: {rcount}. "
                    f"{short} short of the required level for their kind. T0 mapped only, T1 record, T2 record with a study/parameter input, "
                    "T3 R4 check linked, T4 stochastic; R0 no paper, R1 papers cited, R2 a paper held in full, R3 literature complete "
                    "(`docs/research/math/README.md`, Traceability standard).", ""]
        for src in dict.fromkeys(it["source"] for it in items):
            out += [f"## {src}", ""]
            for it in [x for x in items if x["source"] == src]:
                r = it["row"]
                loc = r.get("locator", "")
                rel = f" *(relaying {it['relay']})*" if it["relay"] else ""
                arid = f"`{it['ar']}` " if it["ar"] else ""
                out.append(f"- {arid}**{loc}**{rel} [{r.get('rh', '')}]: {r.get('quote', '')}")
                if r.get("steps"):
                    out.append(f"  - Steps: {r['steps']}")
                for i, o in it["objs"]:
                    if o:
                        rec = f"; record `{o['resolved_by']}`" if o.get("resolved_by") else ""
                        var = f"; variant of {o['variant_of']}" if o.get("variant_of") else ""
                        tg = f"; {tag(orows.get(i))}" if i in orows else ""
                        out.append(f"  - {i} ({o.get('kind')}, {o.get('status')}, settle by {o.get('resolution')}{var}{rec}{tg}): {str(o.get('statement'))[:160]}")
                    else:
                        out.append(f"  - {i} (not in objects file)")
                if r.get("arithmetic") and r["arithmetic"] not in ("n/a", "-"):
                    out.append(f"  - Arithmetic: {r['arithmetic']}")
            out.append("")
        (OUT / f"{slug}.md").write_text("\n".join(out) + "\n")
    if unknown:
        idx += ["", "Unregistered speakers (add them to `docs/research/math/people.yaml`): " +
                ", ".join(f"{k} ({v})" for k, v in unknown.most_common())]
    (OUT / "README.md").write_text("\n".join(idx) + "\n")
    print("\n".join(idx[4:]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
