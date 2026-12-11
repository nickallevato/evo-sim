"""Math traceability: does each claim's maths trace to a record, a study and a computed check?

Usage (repo root):
  research/.venv/bin/python -I research/tools/math_trace.py            # print summary
  research/.venv/bin/python -I research/tools/math_trace.py --write    # also write docs/research/math/TRACEABILITY.md

Read-only over the files of record. Computes nothing scientific: it reads objects.yaml,
records/*.json, hierarchy.yaml, claim files, parameters.yaml and R4 write-ups, and grades the
chain. Standard and tiers: docs/research/math/README.md ("Traceability standard").

Tiers (per object; a node takes the best tier of its objects and its claim file's R4 checks):
  T0  mapped only: object open or blocked, no record
  T1  record: a script + saved output reproduce the arithmetic; inputs cite only the speakers' text
  T2  rooted: T1 and at least one input cites a study, a parameters.yaml key or an R4 result
  T3  computed: a linked R4 check whose write-up names its script(s) (calculation or simulation)
  T4  simulated: a linked script, or the record itself, is stochastic (random draws / forward simulation)
Heuristics are stated in TRACEABILITY.md; links inferred through claim files are node-level,
not object-level, until objects carry an `evidence:` list (README, schema).
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "checks"))
from lint_research import FIELDS, verdict_label, scope_text  # noqa: E402  (scope travels with the value, EVO-83 MAJOR-7)

ROOT = Path(__file__).resolve().parents[2]
MATH = ROOT / "docs/research/math"
RES = ROOT / "research/checks/results"
CHK = ROOT / "research/checks"
STOCH = re.compile(r"np\.random|numpy\.random|default_rng|import random|random\.|fwdpy11|msprime|slim|binomial\(|poisson\(")
SPEAKER = re.compile(r"(Q\d+|evo\d+|Z\d{6,}|B20\d\d|vid\d|jg\d|gg\d|kt@|jb1|mc\d@|cf\d|re\d@|pm\d|smokescreen|mailvox|gene-flow@|\bday\b|PZ|MITTENS|claim file|formal statement|\d\.\d s\d)", re.I)
STUDY = re.compile(r"(parameters[ .]|[A-Z][a-z]+ (et al\.? )?\(?(19|20)\d\d|[A-Z][a-z]+(19|20)\d\d|quotes-literature|R4-|results/|RESULTS)")


def load_yaml(p):
    return yaml.safe_load(Path(p).read_text())


def input_classes(rec):
    c = collections.Counter()
    for i in rec.get("inputs") or []:
        cite = str(i.get("cite", "")) if isinstance(i, dict) else ""
        if not cite:
            c["uncited"] += 1
        elif STUDY.search(cite):
            c["study"] += 1
        elif SPEAKER.search(cite):
            c["speaker"] += 1
        else:
            c["other"] += 1
    return c


def r4_index():
    idx = {}
    for f in RES.glob("R4-*.md"):
        t = f.read_text(errors="replace")
        scripts = sorted({s for s in re.findall(r"([A-Za-z0-9_]+\.py)", t) if (CHK / s).exists()})
        stoch = [s for s in scripts if STOCH.search((CHK / s).read_text(errors="replace"))]
        idx[f.stem] = {"scripts": scripts, "stochastic": stoch, "raw": "raw/" in t}
    return idx


def literature_bib():
    """bib-literature.md -> {key: held_in_full}. Held in full = a local file and sha256, and not a landing page/abstract."""
    bib = {}
    for line in (ROOT / "docs/research/sources/bib-literature.md").read_text().splitlines():
        if not line.startswith("| ") or line.startswith("| key"):
            continue
        c = [x.strip() for x in line.strip("|").split("|")]
        if len(c) < 7 or set(c[0]) <= set("- "):
            continue
        note = (c[6] + " " + (c[9] if len(c) > 9 else "")).lower()
        held = c[4] not in ("-", "") and c[5] not in ("-", "")
        bib[c[0]] = held and not re.search(r"landing|abstract only|preview|not the paper", note)
    return bib


def cited_papers(text, bib):
    keys = {k for k in bib if re.search(r"\b" + re.escape(k) + r"\b", text)}
    for k in bib:
        m = re.match(r"([A-Z][A-Za-z]+?)(?:Etal)?((?:19|20)\d\d)[a-z]?$", k)
        if m and re.search(m.group(1) + r"[^\n]{0,20}" + m.group(2), text):
            keys.add(k)
    return sorted(keys)


DYNAMIC = re.compile(r"fixation|sweep|drift|N_?e\b|selection|substitution|probability|P\(fix|waiting|latency|interference|throughput|load", re.I)


def required_for(o):
    """Default required standard by kind (README, Traceability standard); `required_tier:` on the object overrides."""
    if o.get("resolution") == "rhetoric":
        return "none"
    if o.get("required_tier"):
        return str(o["required_tier"])
    if o["kind"] == "identity":
        return "T1"
    if o["kind"] in ("parameter", "empirical"):
        return "T2+R3"
    if o["kind"] in ("formula", "model-choice") and DYNAMIC.search(o.get("statement", "")):
        return "T4+R3"
    return "T2+R3"


def build():
    objs = load_yaml(MATH / "objects.yaml")["objects"]
    bib = literature_bib()
    nodes = load_yaml(ROOT / "docs/research/hierarchy.yaml")["nodes"]
    r4 = r4_index()
    orows = {}
    for o in objs:
        oid = o["id"]
        py, js = MATH / f"records/{oid}.py", MATH / f"records/{oid}.json"
        rec = json.loads(js.read_text()) if js.exists() else None
        cls = input_classes(rec) if rec else collections.Counter()
        sha_ok = bool(rec and py.exists() and rec.get("script_sha256") == hashlib.sha256(py.read_bytes()).hexdigest())
        rb = o.get("resolved_by") or ""
        ev = list(o.get("evidence") or [])
        m = re.search(r"(R4-[A-Za-z0-9-]+)\.md", rb)
        if m:
            ev.append(m.group(1))
        ev = [e for e in dict.fromkeys(ev) if e in r4]
        tier = 0
        if o["status"] == "resolved" and (rec or ev or o["resolution"] == "rhetoric"):
            tier = 1
        if tier and cls.get("study"):
            tier = 2
        if tier and any(r4[e]["scripts"] for e in ev):  # an open/blocked object stays T0 even if a check bears on part of it
            tier = 3
        if (tier and any(r4[e]["stochastic"] for e in ev)) or (tier and py.exists() and STOCH.search(py.read_text(errors="replace"))):
            tier = 4  # a linked stochastic check, or the record itself simulates
        lit = o.get("literature") or {}
        text = yaml.safe_dump(o) + (js.read_text() if js.exists() else "") + (py.read_text() if py.exists() else "")
        papers = sorted(set(cited_papers(text, bib)) | {k for f in ("math", "experiment", "related") for k in (lit.get(f) or []) if k in bib})
        held = [k for k in papers if bib[k]]
        rooting = 0 if not papers else 2 if held else 1
        if lit.get("math") and all(bib.get(k) for k in lit.get("math") or []) and lit.get("search") and lit.get("reproduces") \
                and (o["kind"] not in ("parameter", "empirical") or lit.get("experiment")):
            rooting = 3
        req = required_for(o)
        gaps = []
        if o["status"] != "resolved":
            gaps.append("settle")
        if req != "none":
            if "R3" in req and rooting < 2:
                gaps.append("papers")
            if "R3" in req and not lit.get("reproduces"):
                gaps.append("reproduce")
            if not lit.get("search"):
                gaps.append("search")
            if "R3" in req and not o.get("variables"):
                gaps.append("variables")
            if req.startswith("T4") and tier < 4:
                gaps.append("sim")
        orows[oid] = dict(id=oid, kind=o["kind"], res=o["resolution"], status=o["status"], used_by=o.get("used_by") or [],
                          record=bool(rec), sha_ok=sha_ok, inputs=dict(cls), evidence=ev, tier=tier,
                          variables=len(o.get("variables") or []), blocked_on=(o.get("blocked_on") or "")[:80],
                          papers=papers, papers_held=held, rooting=rooting, required=req, gaps=gaps,
                          rejected=sorted((o.get("evidence_rejected") or {}).keys()))
    nrows = []
    for n in nodes:
        cf = ROOT / n["claim_file"] if n.get("claim_file") else None
        t = cf.read_text(errors="replace") if cf and cf.exists() else ""
        refs = [x for x in dict.fromkeys(re.findall(r"R4-[A-Za-z0-9][A-Za-z0-9-]*[A-Za-z0-9]", t)) if x in r4]
        mine = [orows[o["id"]] for o in objs if n["id"] in (o.get("used_by") or [])]
        otier = max((r["tier"] for r in mine), default=0)
        ctier = 4 if any(r4[x]["stochastic"] for x in refs) else 3 if any(r4[x]["scripts"] for x in refs) else 0
        nrows.append(dict(id=n["id"], side=n["side"], lb=bool(n.get("load_bearing")),
                          v={k: verdict_label(n, k) or (n.get("verdicts") or {}).get(k) for k in FIELDS},
                          vs={k: scope_text(n, k) for k in FIELDS if scope_text(n, k)},
                          objs=[r["id"] for r in mine], obj_tier=otier, claim_tier=ctier, tier=max(otier, ctier),
                          r4=refs, open_objs=[r["id"] for r in mine if r["status"] != "resolved"]))
    for r in orows.values():
        near = {x for n in nrows if n["id"] in r["used_by"] for x in n["r4"] if r4[x]["scripts"]}
        if r["tier"] < 3 and near and r["required"] != "none" and not r.get("rejected"):
            r["gaps"].insert(0, "link")
            r["near"] = sorted(near)
    params = load_yaml(ROOT / "docs/research/parameters.yaml")
    prow = []

    def walk(d, p=""):
        if isinstance(d, dict):
            if "verified" in d:
                prow.append(dict(key=p, source=str(d.get("source", "")), verified=d["verified"] is True))
            else:
                for k, v in d.items():
                    walk(v, f"{p}.{k}" if p else k)
    walk(params)
    linked = {e for r in orows.values() for e in r["evidence"]} | {x for r in nrows for x in r["r4"]}
    orphans = sorted(k for k in r4 if k not in linked)
    obj_unlinked = sorted(k for k in r4 if k not in {e for r in orows.values() for e in r["evidence"]} and r4[k]["scripts"])
    return orows, nrows, prow, r4, orphans, obj_unlinked


def is_speaker_param(p):
    return bool(re.match(r"(day|audit|a2e|.*_provenance)", p["key"].split(".")[-1])) or bool(re.match(r"(Z\d|B20|evo|R4-)", p["source"]))


def render(orows, nrows, prow, r4, orphans, obj_unlinked):
    C = collections.Counter
    L = ["# Math traceability matrix", "",
         "GENERATED by `research/tools/math_trace.py --write`. Do not edit by hand. Standard and tiers: `README.md` (Traceability standard).",
         "Heuristics: an input is a *study* input when its cite names a dated author, a `parameters` key, `quotes-literature` or an R4 result; "
         "a check is *computed* when its write-up names a script under `research/checks/`, and *simulated* when that script draws random numbers or calls a forward simulator. "
         "Node-level links come from R4 ids named in the claim file; object-level links from `resolved_by` and `evidence:`.", ""]
    ot = C(r["tier"] for r in orows.values())
    nt = C(r["tier"] for r in nrows)
    L += ["## Summary", "", "| Tier | Meaning | Objects | Nodes (best of objects and claim-file checks) |", "|---|---|---|---|"]
    names = {0: "mapped only (open/blocked)", 1: "record, speaker inputs only", 2: "record rooted in a study/parameter", 3: "computed R4 check linked", 4: "stochastic simulation linked"}
    for t in range(5):
        L.append(f"| T{t} | {names[t]} | {ot.get(t, 0)} | {nt.get(t, 0)} |")
    L.append(f"| | total | {len(orows)} | {len(nrows)} |")
    rt = C(r["rooting"] for r in orows.values())
    L += ["", "Rooting in published work (owner, D-44: a paper with the maths, a paper with experiments or data, and a search for other related research):", "",
          "| Rooting | Meaning | Objects |", "|---|---|---|",
          f"| R0 | cites no published paper | {rt.get(0, 0)} |", f"| R1 | cites papers, none held in full text | {rt.get(1, 0)} |",
          f"| R2 | cites at least one paper held in full text | {rt.get(2, 0)} |",
          f"| R3 | `literature:` complete: maths paper (and experiment paper for quantities) held, record reproduces it, search recorded | {rt.get(3, 0)} |", "",
          "Gaps against the standard (an object can have several): " + ", ".join(f"{g} {n}" for g, n in C(g for r in orows.values() for g in r["gaps"]).most_common())
          + f". Objects meeting the standard: {sum(1 for r in orows.values() if not r['gaps'])} of {len(orows)}.", ""]
    lb = [r for r in nrows if r["lb"]]
    L += ["", f"Load-bearing nodes: {len(lb)}; by tier " + ", ".join(f"T{t} {n}" for t, n in sorted(C(r['tier'] for r in lb).items())) + ".",
          f"Objects with `variables:` filled: {sum(1 for r in orows.values() if r['variables'])} of {len(orows)}. "
          f"Objects with an object-level computed-check link: {sum(1 for r in orows.values() if r['evidence'])}.",
          f"Parameters: {len(prow)} entries, {sum(p['verified'] for p in prow)} verified; literature (non-speaker) entries unverified: "
          f"{sum(1 for p in prow if not p['verified'] and not is_speaker_param(p))}.",
          f"R4 write-ups: {len(r4)}; computed (name a script): {sum(1 for v in r4.values() if v['scripts'])}; stochastic: {sum(1 for v in r4.values() if v['stochastic'])}. "
          f"Computed R4 checks with no object-level link: {len(obj_unlinked)}. R4 write-ups linked nowhere (no object, no claim file): {len(orphans)}.", ""]
    L += ["## Settled external verdicts below T3 (rooted only in text or a record)", "",
          "| Node | LB | Side | External | Tier | Objects |", "|---|---|---|---|---|---|"]
    for r in nrows:
        if str(r["v"].get("external")).split()[0] in ("supported", "contested", "contradicted") and r["tier"] < 3:
            L.append(f"| {r['id']} | {'yes' if r['lb'] else ''} | {r['side']} | {r['v']['external']} | T{r['tier']} | {', '.join(r['objs'])} |")
    L += ["", "## Load-bearing nodes", "", "| Node | Int | Fid | Ext | Tier (obj / claim) | Open objects | Checks named in claim file |", "|---|---|---|---|---|---|---|"]
    for r in lb:
        v = r["v"]
        L.append(f"| {r['id']} | {v.get('internal')} | {v.get('fidelity')} | {v.get('external')} | T{r['tier']} (T{r['obj_tier']} / T{r['claim_tier']}) | {', '.join(r['open_objs'])} | {', '.join(r['r4'][:6])} |")
    shown = {r["id"] for r in lb} | {r["id"] for r in nrows if str(r["v"].get("external")).split()[0] in ("supported", "contested", "contradicted") and r["tier"] < 3}
    sc = [(r["id"], k, r["v"][k], t) for r in nrows if r["id"] in shown for k, t in r["vs"].items()]
    if sc:
        L += ["", "## Scoped values in the tables above", "", "A value marked `(scoped)` holds only within its ruled `verdict_scope`, printed here verbatim; it is never read bare.", "",
              "| Node | Field | Value | Scope |", "|---|---|---|---|"] + [f"| {i} | {k} | {v} | {t.replace('|', '/')} |" for i, k, v, t in sc]
    L += ["", "## Objects", "", "| Object | Kind | Resolution | Status | Tier | Rooting | Required | Gaps | Inputs (study/speaker/other/uncited) | Object-level checks | Papers (held in full marked *) | Used by |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in orows.values():
        i = r["inputs"]
        pp = ", ".join(k + ("*" if k in r["papers_held"] else "") for k in r["papers"])
        L.append(f"| {r['id']} | {r['kind']} | {r['res']} | {r['status']} | T{r['tier']} | R{r['rooting']} | {r['required']} | {', '.join(r['gaps'])} | {i.get('study', 0)}/{i.get('speaker', 0)}/{i.get('other', 0)}/{i.get('uncited', 0)} | {', '.join(r['evidence'])} | {pp} | {', '.join(r['used_by'][:6])} |")
    L += ["", "## Computed R4 checks with no object-level link", "", ", ".join(obj_unlinked), "",
          "## Parameters not verified against raw text", "", "| Key | Source | Kind |", "|---|---|---|"]
    for p in prow:
        if not p["verified"]:
            L.append(f"| `{p['key']}` | {p['source']} | {'speaker' if is_speaker_param(p) else 'literature'} |")
    return "\n".join(L) + "\n"


def main(argv):
    out = build()
    text = render(*out)
    if "--write" in argv:
        (MATH / "TRACEABILITY.md").write_text(text)
    print("\n".join(text.splitlines()[5:30]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
