"""Merge a mapping annotation file into docs/research/math/objects.yaml without reformatting it.

Usage (repo root): research/.venv/bin/python -I research/tools/apply_annotations.py FILE [--check]
  FILE   docs/research/math/annotations/<pass>.yaml: {M-NNN: {key: value, ...}, ...}
  --check  validate only; write nothing

Only mapping keys are accepted (no verdicts, no statuses, no numbers):
  family, variables, variables_missing, evidence, evidence_loc, required_tier, required_reason, literature
literature may hold: math, experiment, related (bib-literature keys), candidates (free-text citations not yet in bib),
search (where and when the search was done), reproduces (paper equation/table -> record assert; only with the record change in the same commit, MATH-TEAM.md).
Each key is appended at the end of the object's block as text; an object that already has the key is refused
unless --replace is given. Validation: every id exists; evidence ids are R4 files; variables are parameters.yaml keys;
literature math/experiment/related are bib-literature keys; the result still parses and math_map --lint passes.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OBJ = ROOT / "docs/research/math/objects.yaml"
ALLOWED = {"family", "variables", "variables_missing", "evidence", "evidence_loc", "evidence_rejected", "required_tier", "required_reason", "literature"}
LIT = {"math", "experiment", "related", "candidates", "search", "reproduces"}


def pkeys():
    out = set()

    def walk(d, p=""):
        if isinstance(d, dict):
            if "verified" in d or "value" in d:
                out.add(p)
            for k, v in d.items():
                if isinstance(v, dict):
                    walk(v, f"{p}.{k}" if p else k)
    walk(yaml.safe_load((ROOT / "docs/research/parameters.yaml").read_text()))
    return out


def bibkeys():
    keys = set()
    for f in (ROOT / "docs/research/sources").glob("bib-*.md"):
        for line in f.read_text().splitlines():
            if line.startswith("| ") and not line.startswith("| key"):
                keys.add(line.strip("|").split("|")[0].strip())
    return keys


def main(argv):
    files = [a for a in argv if not a.startswith("--")]
    check, replace = "--check" in argv, "--replace" in argv
    ann = yaml.safe_load(Path(files[0]).read_text()) or {}
    text = OBJ.read_text()
    ids = {o["id"] for o in yaml.safe_load(text)["objects"]}
    r4 = {f.stem for f in (ROOT / "research/checks/results").glob("R4-*.md")}
    pk, bk = pkeys(), bibkeys()
    errs = []
    for oid, a in ann.items():
        if oid not in ids:
            errs.append(f"{oid}: not an object")
            continue
        for k, v in (a or {}).items():
            if k not in ALLOWED:
                errs.append(f"{oid}: key {k} not allowed")
        for e in a.get("evidence") or []:
            if e not in r4:
                errs.append(f"{oid}: evidence {e} is not an R4 file")
        for v in a.get("variables") or []:
            if v not in pk:
                errs.append(f"{oid}: variable {v} not a parameters.yaml key")
        lit = a.get("literature") or {}
        for k in lit:
            if k not in LIT:
                errs.append(f"{oid}: literature.{k} not allowed")
        for f in ("math", "experiment", "related"):
            for k in lit.get(f) or []:
                if k not in bk:
                    errs.append(f"{oid}: literature.{f} {k} not a bib key (put it under candidates)")
    if errs:
        print("\n".join("ERROR " + e for e in errs))
        return 1
    lines = text.splitlines(keepends=True)
    starts = [i for i, l in enumerate(lines) if l.startswith("- id: ")]
    starts.append(len(lines))
    out, n = lines[:starts[0]], 0
    for j in range(len(starts) - 1):
        block = lines[starts[j]:starts[j + 1]]
        oid = block[0].split(":", 1)[1].strip()
        a = ann.get(oid)
        if a:
            present = {m.group(1) for l in block for m in [re.match(r"  ([a-z_]+):", l)] if m}
            clash = present & set(a)
            if clash and not replace:
                print(f"ERROR {oid}: already has {sorted(clash)} (use --replace)")
                return 1
            if clash:  # drop old key blocks
                keep, skip = [], False
                for l in block:
                    m = re.match(r"  ([a-z_]+):", l)
                    if m:
                        skip = m.group(1) in clash
                    if not skip:
                        keep.append(l)
                block = keep
            while block and not block[-1].strip():
                block.pop()
            for k, v in a.items():  # one key at a time: a scalar-only mapping must not collapse to {k: v}
                if isinstance(v, (dict, list)):
                    frag = yaml.safe_dump({k: v}, sort_keys=False, allow_unicode=True, width=10**9, default_flow_style=None)
                    if frag.startswith("{"):
                        frag = f"{k}:\n" + "".join("  " + l + "\n" for l in yaml.safe_dump(v, sort_keys=False, allow_unicode=True, width=10**9, default_flow_style=False).splitlines())
                else:
                    frag = f"{k}: " + yaml.safe_dump(v, allow_unicode=True, width=10**9).replace("\n...\n", "").strip() + "\n"
                block += ["  " + l + "\n" for l in frag.splitlines()]
            n += 1
        out.extend(block)
    new = "".join(out)
    yaml.safe_load(new)
    if check:
        print(f"OK: {n} objects would be annotated")
        return 0
    OBJ.write_text(new)
    lint = subprocess.run([str(ROOT / "research/.venv/bin/python"), "-I", str(ROOT / "research/tools/math_map.py"), "--lint"], capture_output=True, text=True)
    if lint.returncode:
        OBJ.write_text(text)
        print("lint failed, reverted:\n" + lint.stdout[-2000:])
        return 1
    print(f"applied to {n} objects; math_map --lint ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
