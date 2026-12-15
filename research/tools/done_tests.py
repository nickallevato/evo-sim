"""Done tests: one measurable test per R5 exit criterion, at a LOW and a HIGH standard.
Usage (repo root, local, seconds):
  research/.venv/bin/python -I research/tools/done_tests.py
Read-only over the files of record. Computes nothing scientific. Definitions: docs/research/DONE.md
(written 2026-12-14 at the owner's request, D-73; approved as the PLAN.md R5 exit tests on 2026-12-15, D-74: LOW gates exit, HIGH is reported).
Exit code 0 when every criterion passes at LOW, else 1.
"""
import collections
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from math_trace import build, DYNAMIC  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
MATH = ROOT / "docs/research/math"
PENDING = {"pending", "None", ""}


def first(v):
    return str(v).split()[0] if v else ""


def blockers():
    rows = yaml.safe_load((ROOT / "docs/research/gap-blockers.yaml").read_text())
    rows = rows if isinstance(rows, list) else rows.get("items", rows)
    return {r["id"]: r for r in rows}


def math_low(r, o, lb_ids):
    """LOW standard: settled with a record; parameters/empirical on a load-bearing node cite a study (T2);
    dynamic formulas/model choices on a load-bearing node have a computed check (T3). No rooting, no search."""
    if r["required"] == "none":
        return True
    if r["status"] != "resolved" or r["tier"] < 1:
        return False
    if not (set(r["used_by"]) & lb_ids):
        return True
    if r["kind"] in ("parameter", "empirical"):
        return r["tier"] >= 2
    if r["kind"] in ("formula", "model-choice") and DYNAMIC.search(o.get("statement", "")):
        return r["tier"] >= 3
    return True


def main():
    orows, nrows, prow, r4, _, _ = build()
    objs = {o["id"]: o for o in yaml.safe_load((MATH / "objects.yaml").read_text())["objects"]}
    lb = [n for n in nrows if n["lb"]]
    lb_ids = {n["id"] for n in lb}
    bl = blockers()
    out = []

    def row(cid, name, low_ok, low_txt, high_ok, high_txt):
        out.append((cid, name, low_ok, low_txt, high_ok, high_txt))

    # C1 load-bearing claims: three settled fields
    exempt = {i for i, b in bl.items() if b.get("blocker") == "outside" or str(b.get("next", "")).startswith("Decided")}
    pend = [n["id"] for n in lb if n["id"] not in exempt and any(first(v) in PENDING for v in n["v"].values())]
    weak = []
    for n in lb:
        cf = next((h.get("claim_file") for h in yaml.safe_load((ROOT / "docs/research/hierarchy.yaml").read_text())["nodes"] if h["id"] == n["id"]), None)
        if cf and (ROOT / cf).exists() and re.search(r"weak probe|review pending \(D-72\)", (ROOT / cf).read_text(errors="replace"), re.I):
            weak.append(n["id"])
    below4 = [n["id"] for n in lb if n["tier"] < 4]
    row("C1", "load-bearing claims: reviewed, three verdicts", not pend,
        f"{len(lb) - len(pend)}/{len(lb)} with no pending field (exempt by record: {', '.join(sorted(exempt & lb_ids)) or 'none'}); pending: {', '.join(pend) or 'none'}",
        not pend and not weak and not below4,
        f"also: 'weak probe'/'review pending' notes on {len(weak)} ({', '.join(weak) or 'none'}); below T4: {len(below4)}")

    # C2 arguments mapped
    args = yaml.safe_load((MATH / "arguments.yaml").read_text())["arguments"]
    dia_noobj = [a["id"] for a in args if not a.get("objects") and not str(a.get("rh", "")).startswith("rhetoric")]
    any_noobj = [a["id"] for a in args if not a.get("objects")]
    unreg = sorted({a["person"] for a in args if str(a.get("person", "")).startswith("unregistered")})
    row("C2", "every critic and ally argument mapped", not dia_noobj,
        f"{len(args) - len(dia_noobj)}/{len(args)} arguments mapped (dialectic ones need an object); dialectic with no object: {len(dia_noobj)}",
        not any_noobj and not unreg,
        f"also rhetoric mapped: arguments with no object {len(any_noobj)}; speakers not in people.yaml: {len(unreg)}")

    # C3 gap list
    xg = bl.get("X-GAPS", {})
    row("C3", "gap list closed or recorded inaccessible", bool(xg.get("done")),
        f"X-GAPS blocker: {xg.get('blocker')}; done: {bool(xg.get('done'))}",
        False, "also every ROADMAP D4 paper held (none recorded inaccessible): checked by hand at R5")

    # C4 variable list
    sens = ROOT / "docs/research/R5-sensitivity.md"
    lb_objs = [o for o in objs.values() if set(o.get("used_by") or []) & lb_ids and orows[o["id"]]["required"] != "none"]
    lb_missing = [o["id"] for o in lb_objs if o.get("variables_missing")]
    keys = {v for o in lb_objs for v in (o.get("variables") or [])}
    pver = {p["key"]: p["verified"] for p in prow}
    unver = sorted(k for k in keys if not pver.get(k))
    all_missing = [o["id"] for o in objs.values() if o.get("variables_missing") and orows[o["id"]]["required"] != "none"]
    row("C4", "variable list final (R5 sensitivity table)", sens.exists() and not lb_missing,
        f"table {'exists' if sens.exists() else 'missing'}; load-bearing objects with unkeyed inputs: {len(lb_missing)}/{len(lb_objs)}",
        sens.exists() and not all_missing and not unver,
        f"also all objects keyed: {len(objs) - len(all_missing)}/{len(objs)}; keys on load-bearing objects not verified: {len(unver)}/{len(keys)}")

    # C5 criticality pass
    passes = sorted((ROOT / "docs/research/criticality").glob("*R5*"))
    row("C5", "criticality pass on the R5 draft", False,
        f"R5-draft pass files: {len(passes)} (no CRITICAL open, MAJORs closed or owner-accepted; checked by hand)",
        False, "also the outside review (D-67) returned and every finding answered")

    # M math standard (feeds C1 and C4)
    low_ok = [r["id"] for r in orows.values() if math_low(r, objs[r["id"]], lb_ids)]
    high_ok = [r["id"] for r in orows.values() if not r["gaps"]]
    gl = collections.Counter(g for r in orows.values() for g in r["gaps"])
    row("M", "math objects at the required tier", len(low_ok) == len(orows),
        f"{len(low_ok)}/{len(orows)} meet LOW",
        len(high_ok) == len(orows),
        f"{len(high_ok)}/{len(orows)} meet HIGH (D-44 default, reported not gating); gaps: " + ", ".join(f"{g} {n}" for g, n in gl.most_common()))

    print("| Id | Criterion | LOW | LOW measure | HIGH | HIGH measure (adds to LOW) |\n|---|---|---|---|---|---|")
    for c, name, lo, lt, hi, ht in out:
        print(f"| {c} | {name} | {'pass' if lo else 'FAIL'} | {lt} | {'pass' if hi else 'FAIL'} | {ht} |")
    return 0 if all(r[2] for r in out) else 1


if __name__ == "__main__":
    sys.exit(main())
