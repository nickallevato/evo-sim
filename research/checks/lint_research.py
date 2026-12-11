"""Research lint (THROWAWAY tooling).

Checks docs/research/claims/*.md front-matter and cross-references:
  - required fields present and enum values valid
  - every edge target / parent exists (claims or hierarchy.yaml)
  - every claim has a Statement quote and a source line
  - every claim has three verdicts (pending allowed)
  - each side has claims (balance count)
  - a verdict field whose YAML comment carries a scope (SCOPE_RE) has a one-line
    `verdict_scope:` entry keyed by field name (B-R21; yaml.safe_load drops comments, so the
    scope must be data to travel into hierarchy.yaml and the board). An entry beginning
    `none:` (NO_SCOPE_RE) is the ruled answer "the current value carries no scope" and must
    say why: the scope text belongs to a superseded value, or the reading-dependence is on a
    rhetoric tag and not on the value (B-R22, B-R27; ruling 2026-10-18). Consumers must not
    render a `none:` entry as a scope on the value.
With --write-hierarchy, regenerates docs/research/hierarchy.yaml from claim front-matter
(nodes in hierarchy.yaml without a claim file are kept and marked `claim_file: missing`).
Exit 1 on errors.
"""
import os, sys, re, glob, argparse, collections
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CLAIMS = os.path.join(ROOT, "docs", "research", "claims")
HIER = os.path.join(ROOT, "docs", "research", "hierarchy.yaml")

SIDES = {"day", "critic", "ally", "literature"}
EDGE_TYPES = {"supports", "attacks", "revises", "supersedes", "depends-on"}
V_INT = {"holds", "arithmetic-error", "non-sequitur", "pending", "n/a"}
V_FID = {"accurate", "partial", "misread", "unverifiable", "pending", "n/a"}
V_EXT = {"supported", "contested", "contradicted", "untestable", "pending", "n/a"}
FIELDS = ("internal", "fidelity", "external")
# Survey of the corpus 2026-10-17 (EVO-84). Bare "scope" is not matched: it also occurs as
# "out of scope" / "in-scope readings" (rule S), which are not scopes on a value.
SCOPE_RE = re.compile(r"SCOPED|scoped to|conditional on|reading-dependent|only under", re.I)
# A ruled "no scope on the current value" entry (B-R22, B-R27): the entry is required, so the
# ruling is on the record as data, but it states no scope and no consumer may render one.
NO_SCOPE_RE = re.compile(r"^\s*none\b\s*[:\-]", re.I)
# A field whose current value is one of these has no verdict to scope and nothing to publish.
NO_VALUE = {"pending", "n/a"}
VOCAB = {"internal": V_INT, "fidelity": V_FID, "external": V_EXT}
# Qualifiers a scope line may carry on the value itself (EVO-74 MAJOR-2: A2e's lean and
# certainty travel with the value). The lean must name a word of the field's own vocabulary,
# so reading labels such as "S-U leaning critic" (F2, Gc) are not taken as a lean on the value.
LEAN_RE = re.compile(r"\bleaning (?:to(?:wards?)? )?([a-z-]+)", re.I)
CERT_RE = re.compile(r"\b(very[- ]low|low|moderate|high)[- ]certainty\b", re.I)


def verdict_value(rec, field):
    """First word of rec's verdict on `field` ('' if absent). rec: claim front matter or a
    hierarchy.yaml node (both carry `verdicts` and, where ruled, `verdict_scope`)."""
    v = (rec.get("verdicts") or {}).get(field)
    return str(v).split()[0] if v else ""


def scope_text(rec, field):
    """The ruled scope on rec's current value of `field`, whitespace-normalised, or None: no
    entry, a `none:` entry (B-R22/B-R27), or a current value that is `pending` / `n/a`."""
    if verdict_value(rec, field) in NO_VALUE | {""}:
        return None
    t = (rec.get("verdict_scope") or {}).get(field)
    if not isinstance(t, str) or not t.strip() or NO_SCOPE_RE.match(t):
        return None
    return re.sub(r"\s+", " ", t.strip())


def verdict_label(rec, field, qualifiers=True):
    """The value as every reader must show it (EVO-83 MAJOR-7/8): bare when unscoped, else
    '<value> (scoped)'; with qualifiers, '<value> (scoped, leaning <word>, <level> certainty)'
    where the scope line states them. Tallies use qualifiers=False, so a scoped value is
    counted under its own key '<value> (scoped)' and never adds to the bare count."""
    val, s = verdict_value(rec, field), scope_text(rec, field)
    if s is None:
        return val
    q = ["scoped"]
    if qualifiers:
        lean = next((m.group(1).lower() for m in LEAN_RE.finditer(s)
                     if m.group(1).lower() in VOCAB.get(field, set()) - NO_VALUE - {val}), None)
        if lean:
            q.append("leaning " + lean)
        c = CERT_RE.search(s)
        if c:
            q.append(c.group(1).lower().replace(" ", "-") + " certainty")
    return f"{val} ({', '.join(q)})"


def verdict_comments(raw):
    """Map field -> comment text for the `verdicts:` block (inline and following own-line comments)."""
    out, inv, cur = {}, False, None
    for ln in raw.split("\n"):
        if re.match(r"verdicts:", ln):
            inv = True
            continue
        if inv and re.match(r"\S", ln):
            inv = False
        if not inv:
            continue
        f = re.match(r"\s+(internal|fidelity|external):(.*)", ln)
        if f:
            cur, txt = f.group(1), f.group(2)
        elif re.match(r"\s+#", ln) and cur:
            txt = ln
        else:
            continue
        if "#" in txt:
            out[cur] = out.get(cur, "") + " " + txt.split("#", 1)[1]
    return out


def parse(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    if not m:
        return None, txt
    fm = yaml.safe_load(m.group(1)) or {}
    if isinstance(fm, dict):
        fm["_comments"] = verdict_comments(m.group(1))
    return fm, m.group(2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-hierarchy", action="store_true")
    a = ap.parse_args()
    errs, warns = [], []
    claims = {}
    for p in sorted(glob.glob(os.path.join(CLAIMS, "*.md"))):
        if os.path.basename(p).startswith("_"):
            continue
        name = os.path.relpath(p, ROOT)
        try:
            fm, body = parse(p)
        except yaml.YAMLError as ex:
            errs.append(f"{name}: YAML front-matter error: {str(ex).splitlines()[0]}"); continue
        if fm is None:
            errs.append(f"{name}: no YAML front-matter"); continue
        cid = str(fm.get("id", ""))
        if not cid:
            errs.append(f"{name}: missing id"); continue
        if cid in claims:
            errs.append(f"{name}: duplicate id {cid} (also {claims[cid]['_file']})")
        fm["_file"] = name
        claims[cid] = fm
        if fm.get("side") not in SIDES:
            errs.append(f"{name}: side={fm.get('side')!r} not in {sorted(SIDES)}")
        v = fm.get("verdicts") or {}
        for k, allowed in (("internal", V_INT), ("fidelity", V_FID), ("external", V_EXT)):
            val = str(v.get(k, "")).split()[0] if v.get(k) else ""
            if val not in allowed:
                errs.append(f"{name}: verdicts.{k}={v.get(k)!r} not in {sorted(allowed)}")
        vs = fm.get("verdict_scope")
        if vs is not None and not isinstance(vs, dict):
            errs.append(f"{name}: verdict_scope must be a map keyed by {list(FIELDS)}")
            vs = None
        vs = vs or {}
        for k, t in vs.items():
            if k not in FIELDS:
                errs.append(f"{name}: verdict_scope key {k!r} not in {list(FIELDS)}")
            elif not isinstance(t, str) or not t.strip() or "\n" in t.strip():
                errs.append(f"{name}: verdict_scope.{k} must be one non-empty line of text")
        for k, c in fm["_comments"].items():
            if SCOPE_RE.search(c) and not (isinstance(vs.get(k), str) and vs[k].strip()):
                errs.append(f"{name}: verdicts.{k} comment carries a scope ({SCOPE_RE.search(c).group(0)!r}) but there is no verdict_scope.{k} entry")
        if "## Statement" not in body or ">" not in body.split("## Statement", 1)[1][:2000]:
            errs.append(f"{name}: no quoted statement")
        if not re.search(r"Source:|source:", body):
            warns.append(f"{name}: no 'Source:' line")
        if fm.get("sourcing") not in ("firsthand", "secondhand"):
            warns.append(f"{name}: sourcing={fm.get('sourcing')!r}")

    hier = yaml.safe_load(open(HIER)) if os.path.exists(HIER) else {"nodes": []}
    hier_ids = {str(n["id"]) for n in hier.get("nodes", [])}
    known = set(claims) | hier_ids
    for cid, fm in claims.items():
        par = fm.get("parent")
        if par and str(par) not in known:
            errs.append(f"{fm['_file']}: parent {par} unknown")
        for e in fm.get("edges") or []:
            if not isinstance(e, dict):
                errs.append(f"{fm['_file']}: malformed edge {e!r}"); continue
            if e.get("type") not in EDGE_TYPES:
                errs.append(f"{fm['_file']}: edge type {e.get('type')!r}")
            if str(e.get("target")) not in known:
                errs.append(f"{fm['_file']}: edge target {e.get('target')} unknown")
    missing = sorted(hier_ids - set(claims))

    by_side = collections.Counter(fm.get("side") for fm in claims.values())
    verdict_counts = collections.Counter()
    for fm in claims.values():
        for k in (fm.get("verdicts") or {}):
            # a scoped value is its own key, '<value> (scoped)' (EVO-83 MAJOR-8), never bare
            verdict_counts[(k, verdict_label(fm, k, qualifiers=False))] += 1
    print(f"claims: {len(claims)}  by side: {dict(by_side)}")
    print(f"hierarchy nodes without claim file: {len(missing)} {missing[:20]}")
    print("verdicts:", ", ".join(f"{k}:{v}={n}" for (k, v), n in sorted(verdict_counts.items())))
    print("load-bearing:", sorted(c for c, fm in claims.items() if fm.get("load_bearing") is True))
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("ERROR", e)

    if a.write_hierarchy and not errs:
        nodes = []
        for cid, fm in sorted(claims.items()):
            nodes.append({k: fm[k] for k in ("id", "title", "side", "branch", "parent", "edges", "load_bearing", "sourcing", "status", "verdicts", "verdict_scope") if k in fm} | {"claim_file": fm["_file"]})
        for n in hier.get("nodes", []):
            if str(n["id"]) in missing:
                nodes.append(dict(n) | {"claim_file": "missing"})
        with open(HIER, "w") as f:
            f.write("# GENERATED by research/checks/lint_research.py --write-hierarchy from claim front-matter.\n")
            yaml.safe_dump({"nodes": nodes}, f, sort_keys=False, allow_unicode=True, width=140)
        print(f"wrote {HIER} ({len(nodes)} nodes)")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
