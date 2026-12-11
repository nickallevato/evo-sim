"""Math map v2 (D-48): two reading-level pages over the full math tree, built from the D-47 mock-ups A and C.

Usage (repo root):
  research/.venv/bin/python -I research/tools/math_map_v2.py            # write notebook.html and ledger.html
  research/.venv/bin/python -I research/tools/math_map_v2.py --check    # also re-read both pages and verify them

Read-only over the files of record; writes TWO files in docs/research/math/:
  notebook.html  "Field notebook" (mock A): one branch at a time in measured columns (claim, replies, details,
                 math objects), collapsed below the first level by default, with a branch navigator; an outline
                 layout at phone width; "Follow an argument" for any of the arguments; a People view.
  ledger.html    "Debate ledger" (mock C): Day and allies in the left lane, claims with recorded verdicts in the
                 centre, critics in the right lane, math objects as tiles in a foundations row per branch; a guided
                 tour generated per branch; a single-column layout at phone width; a People view.
Both pages: self-contained (no CDN, font, image or network call), ELI5/12/15/21 switch, light/dark, deep links
#<node id>, #M-nnn, #AR-xxxxxx, #P-<person key> (same ids as tree.html), cross-links between the two pages
and tree.html.

Data: math_tree_html.collect() (hierarchy.yaml, objects.yaml, arguments.yaml, math_trace.build() tiers,
rooting, gaps); arguments.yaml again for person key, relay flag, steps and arithmetic note (same order);
people.yaml for names and recorded sides; eli-objects.yaml and eli-nodes.yaml for the plain-language texts.
A missing file or id falls back to the record's own title/statement, marked "plain-language text pending" at
ELI5/12/15. Avatars are neutral: one style for every person (monogram plus a ring of ticks derived from the
person key by FNV-1a), one ink colour, no side or judgement encoded. Colour encodes recorded fields only
(tier ramp and verdict words, both always paired with a count or glyph and word). Deterministic output.
"""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import math_tree_html  # noqa: E402  (trusted repo module; -I removes the script dir from sys.path)

ROOT = Path(__file__).resolve().parents[2]
MATH = ROOT / "docs/research/math"
OUT_NB = MATH / "notebook.html"
OUT_LG = MATH / "ledger.html"
STEPS_MAX = 900
BRANCH_ORDER = ["A", "B", "C", "D", "E", "F", "G", "H", "ROOT"]


def sha8(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:8] if Path(p).exists() else "absent"


def load_eli(path):
    if not path.exists():
        return {}
    d = yaml.safe_load(path.read_text()) or {}
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out[str(k)] = [str(v.get(x) or "").strip() for x in ("eli5", "eli12", "eli15", "eli21")]
    return out


def _norm(t):
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", t).strip()


def load_described(people):
    """docs/research/math/described.yaml -> attach to each person a list of
    [speaker key, speaker name, quote, locator, date, ledger id, note]. Every quote must occur verbatim (whitespace and
    quote marks normalised) in slips.md or a quotes-*.md file; every key must exist. Same fields for every person."""
    path = MATH / "described.yaml"
    rows = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("described") or [] if path.exists() else []
    src = ROOT / "docs/research"
    pool = _norm("\n".join(f.read_text(encoding="utf-8") for f in [src / "ledgers/slips.md"] + sorted((src / "sources").glob("quotes-*.md"))))
    for p in people.values():
        p["d"] = []
    for r in rows:
        tgt, spk = r["target"], r.get("speaker") or ""
        assert tgt in people, ("described.yaml: unknown target", tgt)
        assert not spk or spk in people, ("described.yaml: unknown speaker", spk)
        assert spk or r.get("speaker_name"), ("described.yaml: speaker or speaker_name needed", r["quote"][:40])
        for f in ("quote", "locator", "date"):
            assert str(r.get(f) or "").strip(), ("described.yaml: empty " + f, tgt, r["quote"][:40])
        assert _norm(r["quote"]) in pool, ("described.yaml: quote not found verbatim in the ledgers or quotes files", r["quote"][:60])
        people[tgt]["d"].append([spk, r.get("speaker_name") or "", r["quote"], r["locator"], str(r["date"]), r.get("ledger") or "", r.get("note") or ""])
    return len(rows)


def collect_all():
    nodes, objects, args, meta = math_tree_html.collect()
    raw = yaml.safe_load((MATH / "arguments.yaml").read_text())["arguments"]
    assert [a["id"] for a in raw] == [a[0] for a in args], "arguments order changed under collect()"
    for a, r in zip(args, raw):
        a += [r.get("person") or "", bool(r.get("relay")), math_tree_html.trunc(r.get("steps") or "", STEPS_MAX),
              str(r.get("arithmetic") or "")]
    ppl = yaml.safe_load((MATH / "people.yaml").read_text())["people"]
    count = {}
    for a in args:
        count[a[9]] = count.get(a[9], 0) + 1
    people = {k: {"n": v["name"], "s": v["side"], "al": v.get("aliases") or [], "c": count.get(k, 0)} for k, v in ppl.items()}
    n_described = load_described(people)

    eo = load_eli(MATH / "eli-objects.yaml")
    en = load_eli(MATH / "eli-nodes.yaml")
    nids = [n["id"] for n in nodes]
    oids = [o["id"] for o in objects]
    eli = {}
    for i in nids:
        if i in en:
            eli[i] = en[i]
    for i in oids:
        if i in eo:
            eli[i] = eo[i]

    # branches: nodes grouped by their recorded branch; roots = nodes whose parent is in another branch
    byid = {n["id"]: n for n in nodes}
    kids = {}
    for n in nodes:
        if n["id"] != "ROOT":
            kids.setdefault(n["p"], []).append(n["id"])
    branches = []
    for b in BRANCH_ORDER + sorted({n["b"] for n in nodes} - set(BRANCH_ORDER)):
        members = [n["id"] for n in nodes if n["b"] == b]
        if not members:
            continue
        mset = set(members)
        roots = [i for i in members if i == "ROOT" or byid[i]["p"] not in mset]
        roots.sort(key=lambda i: (i != b, nids.index(i)))
        order = []

        def walk(i):
            order.append(i)
            for k in kids.get(i, []):
                if k in mset:
                    walk(k)
        for r in roots:
            walk(r)
        assert sorted(order) == sorted(members), b
        branches.append({"id": b, "roots": roots, "order": order})
    unl = [o["id"] for o in objects if not o["ub"]]
    if unl:
        branches.append({"id": "-", "roots": [], "order": [], "objs": unl})
    meta = dict(meta, described=n_described, eli_objects=len([i for i in oids if i in eo]), eli_nodes=len([i for i in nids if i in en]),
                eli_nodes_file=(MATH / "eli-nodes.yaml").exists())
    return nodes, objects, args, people, eli, branches, meta


# ------------------------------------------------------------------------------------------- shared CSS
CSS_BASE = r"""
:root{color-scheme:light;--bg:#fbf8f1;--card:#fffdf8;--ink:#23201b;--mut:#6b655b;--line:#ddd5c5;--hover:#f2ecdf;--acc:#1b64be;--hl:#b7791f;--lane:#f1ece0;
--neg:#c2410c;--negt:#a8380a;--mid:#7c3aed;--t1:#6aabf1;--t2:#338ced;--t3:#1b64be;--t4:#0e3d7e;--edge:#c9bfab;--shadow:0 1px 2px rgba(60,40,10,.06),0 4px 14px rgba(60,40,10,.06)}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme=light])){color-scheme:dark;--bg:#1b1a17;--card:#24221e;--ink:#ece6da;--mut:#a39b8d;--line:#3d3a33;--hover:#2e2b26;--acc:#6aabf1;--hl:#e0a84a;--lane:#211f1b;
--neg:#e76624;--negt:#f08a55;--mid:#9887ef;--t1:#1757ac;--t2:#257de0;--t3:#519ced;--t4:#9dc8f7;--edge:#4a463d;--shadow:0 1px 2px rgba(0,0,0,.3),0 6px 18px rgba(0,0,0,.25)}}
:root[data-theme=dark]{color-scheme:dark;--bg:#1b1a17;--card:#24221e;--ink:#ece6da;--mut:#a39b8d;--line:#3d3a33;--hover:#2e2b26;--acc:#6aabf1;--hl:#e0a84a;--lane:#211f1b;
--neg:#e76624;--negt:#f08a55;--mid:#9887ef;--t1:#1757ac;--t2:#257de0;--t3:#519ced;--t4:#9dc8f7;--edge:#4a463d;--shadow:0 1px 2px rgba(0,0,0,.3),0 6px 18px rgba(0,0,0,.25)}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;display:flex;flex-direction:column;height:100vh;overflow:hidden}
button,input,select{font:inherit;color:inherit}button{cursor:pointer}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
code,.mono,.loc,.id{font-family:ui-monospace,"SF Mono","Cascadia Mono",Menlo,Consolas,monospace;font-size:.86em}
.mut{color:var(--mut)}a{color:var(--acc)}
.pend{display:inline-block;font-size:11px;border:1px dashed var(--mut);color:var(--mut);border-radius:999px;padding:0 7px;margin-left:4px;vertical-align:1px;font-style:normal;font-weight:400}
.vrow{display:flex;flex-wrap:wrap;gap:4px}
.vchip{display:inline-flex;align-items:baseline;gap:5px;border:1px solid var(--line);border-radius:999px;padding:2px 9px 2px 3px;font-size:12px;line-height:1.35;background:var(--card)}
.vchip i{font-style:normal;display:inline-grid;place-items:center;width:17px;height:17px;border-radius:50%;font-size:11px;font-weight:700;align-self:center;color:var(--card);background:var(--ink);flex:none}
.vchip em{font-style:normal;color:var(--mut)}.vchip b{font-weight:600}
.vchip.neg i{background:var(--neg)}.vchip.neg b{color:var(--negt)}.vchip.mid i{background:var(--mid)}
.vchip.non i{background:transparent;color:var(--mut);border:1px dashed var(--mut)}
.vrow.compact .vchip{padding:1px 7px 1px 2px}.vrow.compact b{font-weight:500}
html[data-lv="5"] .vrow.compact em{display:none}
.meter{display:inline-flex;gap:2px;vertical-align:middle}
.meter i{width:9px;height:14px;border-radius:2px;border:1px solid var(--line);background:transparent}
.meter i.t1{background:var(--t1);border-color:var(--t1)}.meter i.t2{background:var(--t2);border-color:var(--t2)}
.meter i.t3{background:var(--t3);border-color:var(--t3)}.meter i.t4{background:var(--t4);border-color:var(--t4)}
.pips{display:inline-flex;gap:3px;vertical-align:middle;margin-left:6px}
.pips i{width:8px;height:8px;border-radius:50%;border:1.5px solid var(--ink);opacity:.75}.pips i.on{background:var(--ink);opacity:1}
.av{display:inline-block;vertical-align:middle;flex:none;color:var(--ink)}
.av circle.f{fill:var(--card);stroke:currentColor;stroke-width:1.3}.av line{stroke:currentColor;stroke-width:1.6;stroke-linecap:round}
.av text{fill:currentColor;font:650 11px/1 system-ui,sans-serif;text-anchor:middle;dominant-baseline:central;letter-spacing:-.02em}
.who{display:inline-flex;align-items:center;gap:6px}
/* level switch */
[role=radiogroup]{display:inline-flex;border:1px solid var(--line);border-radius:999px;padding:3px;background:var(--card);gap:2px}
[data-lvbtn]{border:0;background:transparent;border-radius:999px;padding:5px 12px;display:flex;flex-direction:column;align-items:center;line-height:1.1}
[data-lvbtn] b{font-size:13px;font-weight:650;letter-spacing:.02em}[data-lvbtn] small{font-size:9.5px;color:var(--mut);white-space:nowrap}
[data-lvbtn][aria-checked=true]{background:var(--ink);color:var(--bg)}[data-lvbtn][aria-checked=true] small{color:inherit;opacity:.8}
@media (max-width:1100px){[data-lvbtn] small{display:none}[data-lvbtn]{padding:6px 10px}}
.ghost{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 12px;font-size:12.5px;white-space:nowrap}
/* search */
.srch{position:relative}.srch input{width:230px;max-width:52vw;border:1px solid var(--line);background:var(--card);border-radius:999px;padding:6px 12px;font-size:13px}
#res{position:absolute;right:0;top:calc(100% + 4px);z-index:20;width:min(460px,94vw);max-height:60vh;overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);display:none}
#res.on{display:block}#res a{display:flex;gap:8px;align-items:center;padding:6px 10px;border-bottom:1px solid var(--line);color:inherit;text-decoration:none;font-size:13px}
#res a:hover,#res a.cur{background:var(--hover)}#res a .id{flex:none;min-width:70px}
/* panel content */
.kick{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);margin:0 0 4px}
.ex{font-size:15px;line-height:1.55;margin:8px 0}.ex2{font-size:13px;line-height:1.5;color:var(--mut);margin:6px 0}
.olist,.gaps,.paps,.alist{list-style:none;padding:0;margin:4px 0}
.olist li{margin:2px 0}.olist a{color:inherit;text-decoration:none;display:flex;gap:8px;align-items:center;padding:4px 6px;border-radius:6px}
.olist a:hover{background:var(--hover)}.olist a span.u{text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:3px}
.gaps li{padding:3px 0 3px 18px;position:relative;font-size:13.5px}.gaps li:before{content:"○";position:absolute;left:0;color:var(--mut)}
.paps li{font-size:13px;margin:2px 0}
.lvl{display:flex;gap:10px;align-items:flex-start}.lvl p{margin:0 0 3px;font-size:13.5px}
.pos2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.pos2>div{border:1px solid var(--line);border-radius:8px;padding:7px 9px;font-size:13px;background:var(--card)}
.pos2 p{margin:3px 0 0;line-height:1.45}@media (max-width:520px){.pos2{grid-template-columns:1fr}}
figure.q{margin:8px 0;padding:0 0 0 12px;border-left:3px solid var(--line)}
figure.q blockquote{margin:0;font-size:13.5px;line-height:1.5}
figure.q blockquote:before{content:"\201C"}figure.q blockquote:after{content:"\201D"}
figure.q figcaption{font-size:12px;color:var(--mut);margin-top:3px;display:flex;flex-wrap:wrap;gap:2px 6px;align-items:center}
figure.q figcaption b{color:var(--ink);font-weight:600}
.xl{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 4px}.xl a{font-size:12.5px;border:1px solid var(--line);border-radius:999px;padding:3px 10px;text-decoration:none;color:var(--acc);background:var(--card)}
.more{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:3px 10px;font-size:12px;margin-top:4px}
/* people view */
.people{flex:1;overflow:auto;padding:20px 24px 40px;display:none}.people.on{display:block}
.people h3{font:600 11px/1.2 system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin:20px 0 8px}
.people .intro{max-width:75ch;margin:0 0 6px;font-size:14.5px;line-height:1.5}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}
.pgrid button{display:flex;gap:10px;align-items:center;text-align:left;border:1px solid var(--line);background:var(--card);border-radius:12px;padding:8px 10px;box-shadow:var(--shadow)}
.pgrid button:hover{border-color:var(--mut)}.pgrid .nm{font-weight:600;font-size:13.5px;line-height:1.25}.pgrid small{display:block;color:var(--mut);font-size:12px}
.pcard{display:flex;gap:14px;align-items:center;margin:4px 0 8px}
.ptabs{display:flex;flex-wrap:wrap;gap:2px;border-bottom:1px solid var(--line);margin:12px 0 8px}.ptabs [role=tab]{border:0;background:none;padding:6px 10px 5px;border-bottom:2px solid transparent;color:var(--mut);font-weight:550;font-size:12.5px}.ptabs [role=tab][aria-selected=true]{color:var(--ink);border-bottom-color:var(--ink)}
.dlist li q{display:block;font-size:14px;margin-bottom:3px}.dlist .loc{font-size:11.5px}
.alist li{border-top:1px solid var(--line);padding:6px 0;font-size:13px}.alist li q{quotes:"\201C" "\201D"}
.alist .lk{font-size:12px;display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:2px}
@media (forced-colors:active){.meter i.t1,.meter i.t2,.meter i.t3,.meter i.t4{background:CanvasText}.pips i.on{background:CanvasText}}
html[data-shot] *{transition:none!important}
"""

# ------------------------------------------------------------------------------------------- shared JS core
JS_CORE = r"""
'use strict';
var D = JSON.parse(document.getElementById('data').textContent);
var N = {}, O = {}, A = {}, P = D.people, ELI = D.eli, KIDS = {}, NOBJ = {}, ABY = {}, APER = {}, BR = {}, BRANCH_OF = {};
D.nodes.forEach(function(n){ N[n.id] = n; });
D.objects.forEach(function(o){ O[o.id] = o; });
D.nodes.forEach(function(n){ if (n.id !== 'ROOT' && N[n.p]) (KIDS[n.p] = KIDS[n.p] || []).push(n.id); });
D.objects.forEach(function(o){ var u = o.ub.filter(function(x){ return N[x]; })[0]; if (u) (NOBJ[u] = NOBJ[u] || []).push(o.id); });
D.args.forEach(function(a){ A[a[0]] = a; var seen = {};
  a[7].concat(a[8]).forEach(function(x){ if (!seen[x]) { seen[x] = 1; (ABY[x] = ABY[x] || []).push(a); } });
  (APER[a[9]] = APER[a[9]] || []).push(a); });
D.branches.forEach(function(b){ BR[b.id] = b; b.order.forEach(function(id){ BRANCH_OF[id] = b.id; }); });
D.objects.forEach(function(o){ var u = o.ub.filter(function(x){ return N[x]; })[0]; BRANCH_OF[o.id] = u ? N[u].b : '-'; });
function primaryNode(oid){ return O[oid].ub.filter(function(x){ return N[x]; })[0]; }
function branchOf(id){ if (BRANCH_OF[id]) return BRANCH_OF[id]; var a = A[id]; if (a) return a[8].length ? N[a[8][0]].b : a[7].length ? BRANCH_OF[a[7][0]] : null; return null; }
function objsOfBranch(b){ if (BR[b] && BR[b].objs) return BR[b].objs.slice(); var out = []; (BR[b] ? BR[b].order : []).forEach(function(id){ (NOBJ[id] || []).forEach(function(o){ out.push(o); }); }); return out; }

/* ---------- reading level and theme (shared keys: the level carries across both pages) ---------- */
var LEVELS = [5, 12, 15, 21], LVNAME = {5:'ELI5', 12:'ELI12', 15:'ELI15', 21:'ELI21'};
var LVHINT = {5:'for a five-year-old', 12:'for a twelve-year-old', 15:'for a fifteen-year-old', 21:'full detail'};
var LV = 12, lvHooks = [], QS = {};
location.search.replace(/^\?/, '').split('&').forEach(function(kv){ if (kv) { var p = kv.split('='); QS[p[0]] = decodeURIComponent((p[1] || '').replace(/\+/g, ' ')); } });
try { var s0 = +localStorage.getItem('mapv2-lv'); if (LEVELS.indexOf(s0) >= 0) LV = s0; } catch (e) {}
if (LEVELS.indexOf(+QS.lv) >= 0) LV = +QS.lv;
if (QS.shot) document.documentElement.setAttribute('data-shot', '1');
function li(){ return LEVELS.indexOf(LV); }
function setLevel(l){
  LV = l; document.documentElement.setAttribute('data-lv', l);
  try { localStorage.setItem('mapv2-lv', l); } catch (e) {}
  document.querySelectorAll('[data-lvbtn]').forEach(function(b){ b.setAttribute('aria-checked', +b.dataset.lvbtn === l ? 'true' : 'false'); b.tabIndex = +b.dataset.lvbtn === l ? 0 : -1; });
  lvHooks.forEach(function(f){ f(l); });
}
function onLevel(f){ lvHooks.push(f); }
function levelSwitch(el){
  el.setAttribute('role', 'radiogroup'); el.setAttribute('aria-label', 'Reading level');
  el.innerHTML = LEVELS.map(function(l){ return '<button type="button" role="radio" data-lvbtn="' + l + '" title="' + LVHINT[l] + '"><b>' + LVNAME[l] + '</b><small>' + LVHINT[l] + '</small></button>'; }).join('');
  el.addEventListener('click', function(e){ var b = e.target.closest('[data-lvbtn]'); if (b) setLevel(+b.dataset.lvbtn); });
  el.addEventListener('keydown', function(e){ var i = li();
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') i = Math.min(3, i + 1); else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') i = Math.max(0, i - 1); else return;
    e.preventDefault(); setLevel(LEVELS[i]); el.querySelector('[data-lvbtn="' + LEVELS[i] + '"]').focus(); });
}
function themeToggle(btn){
  var modes = ['auto', 'light', 'dark'], m = 'auto';
  try { m = localStorage.getItem('mapv2-theme') || 'auto'; } catch (e) {}
  if (modes.indexOf(QS.theme) >= 0) m = QS.theme;
  function apply(){ if (m === 'auto') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme', m);
    btn.textContent = m === 'auto' ? '◐ Auto' : m === 'light' ? '☀ Light' : '☾ Dark'; btn.setAttribute('aria-label', 'Colour theme: ' + m); }
  btn.addEventListener('click', function(){ m = modes[(modes.indexOf(m) + 1) % 3]; try { localStorage.setItem('mapv2-theme', m); } catch (e) {} apply(); });
  apply();
}

/* ---------- vocabulary ---------- */
function esc(s){ return String(s == null ? '' : s).replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
function S(x){ if (x == null) return ''; if (typeof x === 'string') return x; if (typeof x === 'object' && !Array.isArray(x)) return Object.keys(x).map(function(k){ return k + ': ' + S(x[k]); }).join(' | '); return JSON.stringify(x); }
function cut(s, n){ s = String(s || '').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s; }
function L(m){ return m[LV] != null ? m[LV] : LV >= 15 ? (m[15] != null ? m[15] : m[12]) : m[12]; }
function firstSentence(t, n){ var m = String(t || '').match(/^.*?[.!?](?=\s+["“(A-Z0-9]|$)/); return cut(m ? m[0] : t, n); }
var PEND = {5:'plain-language text pending', 12:'plain-language text pending', 15:'plain-language text pending'};
function eliText(id){ var e = ELI[id]; if (!e) return null; var t = e[li()]; return t || null; }
function pendNote(){ var nn = D.nodes.filter(function(n){ return !ELI[n.id]; }).length; if (!nn || LV === 21) return '';
  return ' ' + L({5:'(Easy words for ' + nn + ' of the ideas are still being written; those show the checkers’ own words.)',12:'(Plain-language text for ' + nn + ' claims is pending; they show the record’s wording.)',15:'(Plain-language text pending for ' + nn + ' nodes; record wording shown.)'}); }
function pendTag(id){ return LV < 21 && !eliText(id) ? '<span class="pend">' + PEND[LV] + '</span>' : ''; }
/* the record's own words, used whenever plain text is missing */
function recordText(id){ return N[id] ? N[id].t : O[id] ? O[id].st : ''; }
function headline(id, max){
  max = max || 150; var t = eliText(id);
  if (LV >= 15 || !t) return cut(recordText(id), max);
  return firstSentence(t, max);
}
function expl(id){ var t = eliText(id); return t || recordText(id); }
var SIDE = {
  day: {5:'Vox Day says', 12:'Day', 15:'Day', 21:'day'},
  critic: {5:'A critic says', 12:'Critic', 15:'Critic', 21:'critic'},
  ally: {5:'Someone on Day’s side says', 12:'Day’s side', 15:'Ally', 21:'ally'},
  literature: {5:'A science paper says', 12:'Science paper', 15:'Literature', 21:'literature'},
  unknown: {5:'Someone says', 12:'Unattributed', 15:'Unattributed', 21:'unknown'}
};
function sideWord(s){ return L(SIDE[s] || {12:s}); }
function sideShort(s){ return sideWord(s).replace(/ says$/, '').replace(/^Vox Day$/, 'Day'); }
var VQ = [{5:'Do the sums add up?', 12:'Does the reasoning hold?', 15:'Internal', 21:'internal'},
          {5:'Did they quote it right?', 12:'Fair to the source?', 15:'Fidelity', 21:'fidelity'},
          {5:'Does the real world agree?', 12:'Does the evidence agree?', 15:'External', 21:'external'}];
var VW = {
  holds:['pos','✓',{5:'yes',12:'holds'}], 'arithmetic-error':['neg','✗',{5:'a sum is wrong',12:'arithmetic error'}],
  'non-sequitur':['neg','✗',{5:'a step doesn’t follow',12:'doesn’t follow'}],
  accurate:['pos','✓',{5:'yes',12:'accurate'}], partial:['mid','≈',{5:'partly',12:'partly accurate'}],
  misread:['neg','✗',{5:'no, quoted wrong',12:'misread'}], unverifiable:['non','?',{5:'can’t find it in the source',12:'can’t be found in the source'}],
  supported:['pos','✓',{5:'yes',12:'supported'}], contested:['mid','≈',{5:'still argued',12:'contested'}],
  contradicted:['neg','✗',{5:'no',12:'contradicted'}], untestable:['non','?',{5:'can’t be tested',12:'untestable'}],
  pending:['non','·',{5:'not checked yet',12:'not yet checked'}], 'n/a':['non','–',{5:'doesn’t apply',12:'does not apply'}]
};
function vinfo(w){ var v = VW[w] || ['non','?',{12:String(w)}]; return {cls:v[0], g:v[1], txt: LV >= 15 ? String(w) : L(v[2])}; }
function verdictRow(n, compact){
  if (!n.v || !n.v.length) return '';
  // a scoped value carries its qualifier, '(scoped, leaning ..., ... certainty)', wherever it is shown (EVO-83 MAJOR-7, EVO-74 MAJOR-2)
  return '<div class="vrow' + (compact ? ' compact' : '') + '">' + n.v.map(function(w, i){ var v = vinfo(w), q = (n.vq && n.vq[i]) ? ' ' + n.vq[i] : '';
    return '<span class="vchip ' + v.cls + '" title="' + esc(L(VQ[i]) + ': ' + w + q) + '"><i aria-hidden="true">' + v.g + (q ? '*' : '') + '</i>' +
      (compact ? '' : '<em>' + esc(L(VQ[i])) + '</em>') + '<b>' + esc(v.txt + q) + '</b></span>'; }).join('') + '</div>';
}
var TIER = {
  5:['Not checked yet','Worked out on paper','Worked out, using a real measured number','Tested in one of our checks','Tested with a computer simulation'],
  12:['Mapped only','Worked sum, saved and re-run','Sum with a cited real-world input','Backed by an audit check script','Backed by a simulation'],
  21:['T0 mapped only: open or blocked','T1 resolved with a record (.py with asserts, .json sha256 matches)','T2 T1, and an input cites a study, a verified parameters.yaml key or an R4 result',
      'T3 evidence names an R4 check whose write-up names its script','T4 that script, or the record itself, is stochastic']
};
var ROOTING = {
  5:['No science paper named yet','Papers named, not read in full yet','At least one paper read in full','Every needed paper read and matched'],
  12:['No published paper cited','Papers cited, none held in full text','At least one paper held in full text','Literature complete'],
  21:['R0 cites no published paper','R1 cites papers, none held in full text','R2 cites at least one paper held in full text','R3 literature complete: maths paper(s) held, data paper held, reproduces named, search recorded']
};
function tierName(t){ return LV === 5 ? TIER[5][t] : LV === 12 ? TIER[12][t] : LV === 15 ? 'T' + t + ' · ' + TIER[12][t] : TIER[21][t]; }
function rootName(r){ return LV === 5 ? ROOTING[5][r] : LV === 12 ? ROOTING[12][r] : LV === 15 ? 'R' + r + ' · ' + ROOTING[12][r] : ROOTING[21][r]; }
var GAP = {
  settle:{5:'still an open question',12:'not settled yet',21:'settle: status is not resolved'},
  papers:{5:'needs a paper read in full',12:'needs a cited paper in full text',21:'papers: R3 required, rooting < R2'},
  reproduce:{5:'needs to be matched to the paper’s own sum',12:'not yet matched to a paper equation or table',21:'reproduce: literature.reproduces is empty'},
  search:{5:'needs a library search',12:'no literature search recorded',21:'search: literature.search is empty'},
  variables:{5:'its numbers are not listed yet',12:'inputs not linked to parameters.yaml',21:'variables: R3 required, no variables listed'},
  sim:{5:'needs a computer test',12:'needs a simulation',21:'sim: T4 required, tier < T4'}
};
function gapName(g){ var G = GAP[g]; if (!G) return g; return LV >= 21 ? G[21] : LV === 15 ? g + ': ' + G[12] : L(G); }
var KIND = {formula:{5:'a formula',12:'formula'}, inference:{5:'a reasoning step',12:'reasoning step'}, parameter:{5:'a number',12:'input number'},
  empirical:{5:'a fact about the world',12:'real-world measurement'}, identity:{5:'a sum to re-check',12:'arithmetic identity'}, 'model-choice':{5:'a modelling choice',12:'model choice'}};
function kindName(k){ return LV >= 15 ? k : L(KIND[k] || {12:k}); }
function meterHTML(t, r, only){
  var s = '';
  if (only !== 'r') { s += '<span class="meter" role="img" aria-label="' + esc(tierName(t)) + '">'; for (var i = 1; i <= 4; i++) s += '<i class="' + (i <= t ? 't' + t : '') + '"></i>'; s += '</span>'; }
  if (only !== 't') { s += '<span class="pips" role="img" aria-label="' + esc(rootName(r)) + '"' + (only === 'r' ? ' style="margin-left:0"' : '') + '>'; for (var j = 1; j <= 3; j++) s += '<i class="' + (j <= r ? 'on' : '') + '"></i>'; s += '</span>'; }
  return s;
}
var BRL = {
 A:["The bacteria-lab speed limit","MITTENS rate formula"], B:["Do harmless changes keep pace?","Neutral theory, k = μ"],
 C:["Ancient DNA from Europe","aDNA fixations"], D:["Can proteins be found by chance?","Protein sequence space"],
 E:["Fast change in small groups","Punctuated equilibrium"], F:["How long spreading takes","Kimura fixation time"],
 G:["Too many at once?","Bernoulli Barrier"], H:["The cost of change","Haldane's cost"],
 ROOT:["The big question and side claims","Top claim and side claims"], "-":["Not yet attached","Objects not attached to a claim"]
};
function branchLabel(b){ var l = BRL[b] || [b, b]; return LV <= 12 ? l[0] : LV === 15 ? (b === '-' ? '' : b + ' · ') + l[1] : (b === '-' ? 'unattached' : 'branch ' + b) + ' · ' + l[1]; }

/* ---------- arguments and quotes ---------- */
function qtext(a){ return a[4].replace(/^"/, '').replace(/"\s*(\([^)]*\))?\s*$/, ''); }
function argsFor(id){
  var seen = {}, out = [];
  (ABY[id] || []).forEach(function(a){ var k = qtext(a).slice(0, 120); if (seen[k]) return; seen[k] = 1; out.push(a); });
  return out;
}
function laneOf(a){ return a[2] === 'day' || a[2] === 'ally' ? 'l' : a[2] === 'critic' ? 'r' : 'c'; }
function personName(k, full){ var p = P[k]; if (!p) return k || 'unknown'; return full || LV >= 21 ? p.n : p.n.replace(/\s*\(.*$/, ''); }
function speakerHTML(a){
  var p = P[a[9]], nm = a[1];
  var h = '<a href="#P-' + esc(a[9]) + '" data-go="P-' + esc(a[9]) + '" class="who">' + avatar(a[9], 20) + '<b>' + esc(LV >= 15 ? nm : (p ? personName(a[9]) : nm)) + '</b></a>';
  return h;
}
function quoteHTML(a, opts){
  opts = opts || {};
  var side = sideShort(a[2]);
  return '<figure class="q" data-q="' + a[0] + '"><blockquote>' + esc(qtext(a)) + '</blockquote><figcaption>' + speakerHTML(a) +
    '<span>· ' + esc(side) + (a[10] ? (LV >= 15 ? ' · relay (rule U)' : ' · passing on someone else’s words') : '') + '</span>' +
    (LV >= 15 ? '<span class="loc">' + esc(a[5] + ' ' + a[6]) + '</span>' : '') +
    (LV >= 21 ? '<code>' + a[0] + '</code>' + (a[3] === 'rhetoric' ? '<span>rhetoric</span>' : '') : '') +
    (opts.nofollow ? '' : '<a href="#' + a[0] + '" data-go="' + a[0] + '">' + (LV === 5 ? 'follow it' : 'follow the argument') + ' →</a>') + '</figcaption></figure>';
}

/* ---------- neutral avatars: monogram + ring of ticks from FNV-1a(key); one ink for everyone ---------- */
function fnv(s){ var h = 0x811c9dc5; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return h >>> 0; }
function initials(k){
  var p = P[k]; if (!p) return '?';
  var w = p.n.replace(/\s*\(.*$/, '').replace(/\bet al\.?/g, '').split(/[\s\-]+/).filter(function(x){ return /^[A-ZÀ-ſ]/.test(x) && !/^(Dr|Mr|Ms|Prof)\.?$/.test(x); });
  if (!w.length) return p.n.charAt(0).toUpperCase();
  if (w.length === 1) return w[0].charAt(0) + (w[0].charAt(1) || '').toLowerCase();
  return w[0].charAt(0) + w[w.length - 1].charAt(0);
}
var AVC = {};
function avatar(k, size){
  size = size || 28; var key = k + '|' + size; if (AVC[key]) return AVC[key];
  var h = fnv(String(k)), n = 12, r0 = 12.2, r1 = 15.2, s = '';
  var bits = h & 0xfff; if (((bits >>> 0).toString(2).match(/1/g) || []).length < 4) bits |= 0x249;
  var rot = (h >>> 12) % 30;
  for (var i = 0; i < n; i++) if (bits & (1 << i)) { var t = (i * 30 + rot) * Math.PI / 180; s += '<line x1="' + (16 + r0 * Math.sin(t)).toFixed(2) + '" y1="' + (16 - r0 * Math.cos(t)).toFixed(2) + '" x2="' + (16 + r1 * Math.sin(t)).toFixed(2) + '" y2="' + (16 - r1 * Math.cos(t)).toFixed(2) + '"/>'; }
  var ini = initials(k);
  var out = '<svg class="av" width="' + size + '" height="' + size + '" viewBox="0 0 32 32" aria-hidden="true">' + s + '<circle class="f" cx="16" cy="16" r="10.4"/><text x="16" y="16.5"' + (ini.length > 1 ? ' style="font-size:' + (size < 24 ? 10 : 9.5) + 'px"' : '') + '>' + esc(ini) + '</text></svg>';
  AVC[key] = out; return out;
}

/* ---------- people ---------- */
var PSIDES = ['day', 'ally', 'critic', 'literature', 'unknown'];
var PSH = {day:{5:'Vox Day',12:'Vox Day',15:'Day',21:'side: day'}, ally:{5:'People on Day’s side',12:'Allies of Day',15:'Allies',21:'side: ally'},
  critic:{5:'The critics',12:'Critics',15:'Critics',21:'side: critic'}, literature:{5:'Science papers they cite',12:'Authors of cited papers',15:'Literature',21:'side: literature'},
  unknown:{5:'Not known',12:'Side not recorded',15:'Side not recorded',21:'side: unknown'}};
function peopleHTML(){
  var h = '<p class="intro">' + esc(L({5:'Everyone whose words are in the map. Every picture is made the same way from the person’s name tag, so no one looks better or worse than anyone else. Tap a person to see what they said.',
    12:'Everyone whose words appear in the map, grouped by the side the audit recorded for them. Every badge is drawn the same way from the person’s key (initials plus a pattern of ticks), so the badges say nothing about anyone. Tap a person for their arguments.',
    15:'All speakers in people.yaml, grouped by recorded side, with their argument counts. Badges are generated from the person key (monogram + FNV-1a tick ring), identical in style, size and colour for everyone; they encode no side and no judgement.',
    21:'people.yaml: ' + Object.keys(P).length + ' person keys; arguments.yaml person field. Badge = monogram + 12-position tick ring from FNV-1a(key), one ink, no side encoding.'})) + '</p>';
  PSIDES.forEach(function(sd){
    var ks = Object.keys(P).filter(function(k){ return P[k].s === sd; }).sort(function(a, b){ return P[b].c - P[a].c || (a < b ? -1 : 1); });
    if (!ks.length) return;
    h += '<h3>' + esc(L(PSH[sd])) + ' · ' + ks.length + '</h3><div class="pgrid">' + ks.map(function(k){
      return '<button data-go="P-' + esc(k) + '">' + avatar(k, 34) + '<span><span class="nm">' + esc(personName(k)) + '</span><small>' + P[k].c + ' ' + (LV === 5 ? 'things said' : 'argument' + (P[k].c === 1 ? '' : 's')) + (LV >= 21 ? ' · ' + esc(k) : '') + '</small></span></button>'; }).join('') + '</div>';
  });
  return h;
}
var PMAX = 25;
/* names or labels applied to a person, by anyone, in one format for everyone (docs/research/math/described.yaml; order = file order, no ranking) */
function describedHTML(k, ds){
  var h = '<p class="ex2">' + esc(L({5:'Words other people, or the person, used to name or describe them, copied exactly, with where they were said. Everyone’s list is made the same way. A short list can mean few were written down, not that few exist.',
    12:'Names or labels applied to this person, by others or by themselves, copied exactly with speaker, place and date. One format for every person. The list comes from the audit’s ledger and quote files, which were collected for the mathematics, so a short list means few were recorded, not that few exist.',
    15:'Verbatim names, labels and statements of identity applied to this person (docs/research/math/described.yaml, from slips.md and quotes-*.md). Same fields for every person; file order; no ranking. The quote files were harvested for the mathematics, so absence here is absence from those files.'})) + '</p>';
  if (!ds.length) return h + '<p><b>' + esc(L({5:'None recorded.',12:'None recorded.',15:'None recorded.'})) + '</b></p>';
  return h + '<ul class="alist dlist">' + ds.map(function(d){
    var who = d[0] ? personName(d[0]) : d[1], self = d[0] === k;
    return '<li><q>' + esc(d[2]) + '</q><div class="loc mut">' + esc(L({5:'Said by ',12:'Speaker: ',15:'Speaker: '}) + who + (self ? ' (the same person)' : '') + (d[6] ? ' (' + d[6] + ')' : '')) + '</div>' +
      '<div class="loc mut">' + esc(L({5:'Where: ',12:'Locator: ',15:'Locator: '}) + d[3] + ' · ' + d[4]) + '</div>' +
      '<div class="loc mut">' + esc(L({5:'Audit note: ',12:'Slip ledger: ',15:'Slip ledger: '}) + (d[5] || L({5:'not in the ledger',12:'none (quotes file only)',15:'none (quotes file only)'}))) + '</div></li>'; }).join('') + '</ul>';
}
function personPanel(k, all, ptab){
  var p = P[k]; if (!p) return '<p>Unknown person key ' + esc(k) + '</p>';
  var as = APER[k] || [], rel = as.filter(function(a){ return a[10]; }).length, rh = as.filter(function(a){ return a[3] === 'rhetoric'; }).length;
  var h = '<div class="pcard">' + avatar(k, 64) + '<div><p class="kick">' + esc(LV === 5 ? 'A person in the map' : 'Person') + (LV >= 15 ? ' · <code>P-' + esc(k) + '</code>' : '') + '</p><h2 style="margin:0">' + esc(personName(k)) + '</h2></div></div>';
  if (LV < 21 && /\(/.test(p.n)) h += '<p class="ex2">' + esc(p.n) + '</p>';
  h += '<table class="ptab"><tr><td class="mut">' + esc(L({5:'Side the checkers wrote down',12:'Side as recorded',15:'Side (people.yaml)'})) + '</td><td><b>' + esc(sideShort(p.s)) + '</b></td></tr>' +
    '<tr><td class="mut">' + esc(L({5:'Things said in the map',12:'Arguments in the map',15:'Arguments (arguments.yaml)'})) + '</td><td><b>' + as.length + '</b>' + (rel ? ' (' + rel + ' ' + (LV >= 15 ? 'relayed' : 'passing on others’ words') + ')' : '') + '</td></tr>' +
    (LV >= 15 ? '<tr><td class="mut">Tagged rhetoric (rule RH)</td><td>' + rh + '</td></tr>' : '') +
    (LV >= 21 ? '<tr><td class="mut">Aliases</td><td>' + esc(p.al.join(', ')) + '</td></tr>' : '') + '</table>';
  h += '<p class="ex2">' + esc(L({5:'The picture is made from the name only. It says nothing about the person.',12:'The badge is drawn from the person’s key only. Every person gets the same style; it says nothing about them.',15:'Badge generated from the key; same style for everyone; encodes no side.'})) + '</p>';
  var ds = p.d || [];
  h += '<div class="ptabs" role="tablist">' + [['args', L({5:'What they said',12:'Arguments',15:'Arguments'}) + ' · ' + as.length], ['desc', L({5:'How they have been described',12:'How they’ve been described',15:'How they’ve been described'}) + ' · ' + ds.length]].map(function(t){
    return '<button role="tab" data-ptab="' + t[0] + '" aria-selected="' + ((ptab === 'desc') === (t[0] === 'desc')) + '">' + esc(t[1]) + '</button>'; }).join('') + '</div>';
  if (ptab === 'desc') return h + describedHTML(k, ds);
  if (as.length) {
    var show = all ? as : as.slice(0, PMAX);
    h += '<h3>' + esc(L({5:'What they said',12:'Their arguments',15:'Arguments',21:'Arguments (file order)'})) + '</h3><ul class="alist">' + show.map(function(a){
      var tgt = a[8][0] || a[7][0];
      return '<li><q>' + esc(cut(qtext(a), LV === 5 ? 140 : 220)) + '</q>' + (LV >= 15 ? ' <span class="loc mut">' + esc(a[5] + ' ' + a[6]) + '</span>' : '') +
        '<div class="lk">' + (tgt ? '<a href="#' + tgt + '" data-go="' + tgt + '">' + esc(LV >= 15 ? tgt : (LV === 5 ? 'see it on the map' : 'on the map')) + '</a>' : '<span class="mut">' + esc(LV === 5 ? 'not on the map yet' : 'not attached to a claim or object') + '</span>') +
        '<a href="#' + a[0] + '" data-go="' + a[0] + '">' + esc(LV >= 21 ? a[0] : 'follow it') + ' →</a></div></li>'; }).join('') + '</ul>';
    if (!all && as.length > PMAX) h += '<button class="more" data-allp="' + esc(k) + '">' + esc(LV === 5 ? 'show all ' + as.length : 'Show all ' + as.length + ' arguments') + '</button>';
  }
  return h;
}

/* ---------- detail panel ---------- */
var PAGE = {self:'', other:'', otherName:''};
function crossLinks(id){
  var h = '<div class="xl">';
  h += '<a href="' + PAGE.other + '#' + encodeURIComponent(id) + '">' + esc(LV === 5 ? 'See it in the ' + PAGE.otherName.toLowerCase() : 'Open in the ' + PAGE.otherName.toLowerCase()) + ' →</a>';
  if (N[id] || O[id]) h += '<a href="tree.html#' + encodeURIComponent(id) + '">' + esc(LV === 5 ? 'See it in the big tree' : 'Open in the tree map') + ' →</a>';
  return h + '</div>';
}
var QPANEL = {5:0, 12:4, 15:8, 21:999};
function quotesBlock(id, all){
  var qs = argsFor(id); if (!qs.length || LV === 5 && !all) return LV === 5 && qs.length ? '<h3>What people said</h3><button class="more" data-allq="' + id + '">Show ' + qs.length + ' quotes</button>' : '';
  var by = {l:[], r:[], c:[]}; qs.forEach(function(a){ by[laneOf(a)].push(a); });
  var cap = all ? 999 : QPANEL[LV], h = '<h3>' + esc(L({5:'What people said',12:'In their own words',15:'Quotes (verbatim)',21:'Quotes (verbatim, arguments.yaml)'})) + ' · ' + qs.length + '</h3>';
  [['l', L({5:'Day’s side',12:'Day and allies',15:'Day side'})], ['r', L({5:'The critics',12:'Critics',15:'Critic side'})], ['c', L({5:'Science papers and others',12:'Papers and others',15:'Literature and unattributed'})]].forEach(function(g){
    var xs = by[g[0]]; if (!xs.length) return;
    h += '<p class="kick" style="margin-top:10px">' + esc(g[1]) + ' · ' + xs.length + '</p>' + xs.slice(0, cap).map(function(a){ return quoteHTML(a); }).join('');
  });
  if (!all && qs.length > Math.min(qs.length, cap * 3) || !all && (by.l.length > cap || by.r.length > cap || by.c.length > cap)) h += '<button class="more" data-allq="' + id + '">' + esc('Show all ' + qs.length) + '</button>';
  return h;
}
function xbranch(ko){
  var by = {}, ord = []; ko.forEach(function(k){ var b = N[k].b; if (!by[b]) { by[b] = []; ord.push(b); } by[b].push(k); });
  return '<div class="xb">' + esc(LV === 5 ? 'More answers in another part: ' : 'Replies in other branches: ') + ord.map(function(b){
    if (LV >= 15) return by[b].map(function(k){ return '<a href="#' + k + '" data-go="' + k + '">' + esc(k) + '</a>'; }).join(', ');
    return '<a href="#' + by[b][0] + '" data-go="' + by[b][0] + '">' + esc(branchLabel(b)) + '</a>' + (by[b].length > 1 ? ' (' + by[b].length + ')' : ''); }).join('; ') + '</div>';
}
function nodeLink(u){ var n = N[u]; return '<li><a href="#' + u + '" data-go="' + u + '"><span class="u">' + esc(LV >= 15 ? u + ' · ' + cut(n.t, 90) : sideShort(n.s) + ': ' + headline(u, 90)) + '</span></a></li>'; }
function objLink(x){ var o = O[x]; return '<li><a href="#' + x + '" data-go="' + x + '">' + meterHTML(o.tier, o.root) + ' <span class="u">' + esc(LV >= 15 ? x + ' · ' + cut(o.st, 80) : headline(x, 80)) + '</span></a></li>'; }
/* explanation under a panel title: the level text, or (when missing) a pending note; the full record text when the title was cut */
function exBlock(id, max){
  var t = eliText(id), rec = recordText(id), h = '';
  if (t) h += '<p class="ex">' + esc(t) + '</p>';
  else if (LV < 21) h += '<p class="ex2">' + pendTag(id) + ' ' + esc(L({5:'For now this shows the checkers’ own words.',12:'For now the title is the record’s own wording.',15:'Title = record wording.'})) + '</p>';
  if (rec.length > max || (LV === 21 && t)) h += '<p class="ex2' + (O[id] ? ' mono' : '') + '">' + esc(rec) + '</p>';
  return h;
}
function panelHTML(id, opt){
  opt = opt || {};
  var h = '', n = N[id], o = O[id], a = A[id];
  if (id.indexOf('P-') === 0) return personPanel(id.slice(2), opt.allp, opt.ptab) + crossLinks(id);
  if (n) {
    h += '<p class="kick">' + esc((LV >= 15 ? n.id + ' · ' : '') + sideShort(n.s) + ' ' + (LV === 5 ? 'idea' : 'claim') + (n.lb ? (LV >= 15 ? ' · load-bearing' : ' · important to the argument') : '') + (LV >= 15 ? ' · ' + branchLabel(n.b) : '')) + '</p>';
    h += '<h2>' + esc(headline(id, 220)) + '</h2>' + exBlock(id, 220);
    h += '<h3>' + (LV === 5 ? 'What the checkers found' : LV === 12 ? 'Recorded verdicts' : 'Verdicts (claim file)') + '</h3>' + verdictRow(n);
    if (n.vs) h += '<p class="ex2">Verdict scope (a scoped value holds only within it): ' + esc(S(n.vs)) + '</p>';
    if (LV >= 15 && n.r4.length) h += '<h3>R4 checks</h3><p>' + n.r4.map(function(r){ return '<code>' + esc(r) + '</code>'; }).join(' ') + '</p>';
    var ob = D.objects.filter(function(x){ return x.ub.indexOf(id) >= 0; });
    if (ob.length) h += '<h3>' + (LV === 5 ? 'The maths underneath' : 'Math objects') + ' · ' + ob.length + '</h3><ul class="olist">' + ob.map(function(x){ return objLink(x.id); }).join('') + '</ul>';
    if (N[n.p] && n.id !== 'ROOT') h += '<h3>' + (LV === 5 ? 'It answers' : 'Parent claim') + '</h3><ul class="olist">' + nodeLink(n.p) + '</ul>';
    var ks = KIDS[id] || []; if (ks.length) h += '<h3>' + (LV === 5 ? 'Answers to it' : 'Replies and parts') + ' · ' + ks.length + '</h3><ul class="olist">' + ks.map(nodeLink).join('') + '</ul>';
    h += quotesBlock(id, opt.allq);
    if (LV === 21) { if (n.cf) h += '<h3>Claim file</h3><p><code>' + esc(n.cf) + '</code></p>';
      if (n.ed.length) h += '<h3>Edges</h3><p class="ex2">' + n.ed.map(function(e){ return esc(e[0]) + ' ' + esc(e[1]); }).join(' · ') + '</p>';
      h += '<p class="ex2">sourcing ' + esc(n.src) + ' · status ' + esc(n.st) + ' · tier T' + n.tier + '</p>'; }
  } else if (o) {
    h += '<p class="kick">' + esc((LV >= 15 ? o.id + ' · ' : '') + (LV === 5 ? 'A piece of the maths: ' : 'Math object · ') + kindName(o.k) + (o.status !== 'resolved' ? ' · ' + (LV === 5 ? 'still open' : LV === 12 ? 'open question' : o.status) : '')) + '</p>';
    h += '<h2>' + esc(headline(id, 160)) + '</h2>' + exBlock(id, 160);
    h += '<h3>' + (LV === 5 ? 'How carefully we checked it' : 'How deep the checking goes') + '</h3><div class="lvl">' + meterHTML(o.tier, o.root) + '<div><p>' + esc(tierName(o.tier)) + '</p><p>' + esc(rootName(o.root)) + '</p>' +
      (LV >= 15 ? '<p class="mut">Required: ' + esc(o.req) + '</p>' : '') + '</div></div>';
    if (o.gaps.length) h += '<h3>' + (LV === 5 ? 'Still to do' : 'Gaps') + '</h3><ul class="gaps">' + o.gaps.map(function(g){ return '<li>' + esc(gapName(g)) + '</li>'; }).join('') + '</ul>';
    if (o.bo && LV >= 15) h += '<p class="ex2">Blocked on: ' + esc(S(o.bo)) + '</p>';
    if (LV >= 12 && (o.pos.day || o.pos.critic)) h += '<h3>' + (LV === 12 ? 'What each side says' : 'Positions (objects.yaml)') + '</h3><div class="pos2">' +
      ['day', 'critic'].map(function(s){ return o.pos[s] ? '<div><b>' + esc(s === 'day' ? 'Day' : 'Critics') + '</b><p>' + esc(S(o.pos[s])) + '</p></div>' : ''; }).join('') + '</div>';
    if (LV >= 15) {
      if (o.pap.length) h += '<h3>Papers</h3><ul class="paps">' + o.pap.map(function(p){ return '<li><code>' + esc(p[0]) + '</code> ' + (p[1] ? 'held in full' : '<span class="mut">cited, not held</span>') + '</li>'; }).join('') + '</ul>';
      h += '<h3>Record and checks</h3><p>' + (o.rec ? '<code>' + esc(o.rec) + '</code> ' : '<span class="mut">no record yet</span> ') + o.ev.map(function(e){ return '<code>' + esc(e) + '</code>'; }).join(' ') + '</p>';
    } else if (LV === 12 && o.pap.length) {
      var held = o.pap.filter(function(p){ return p[1]; }).length;
      h += '<p class="mut">' + o.pap.length + ' paper' + (o.pap.length > 1 ? 's' : '') + ' cited, ' + held + ' read in full by the audit.</p>';
    }
    var us = o.ub.filter(function(u){ return N[u]; });
    h += '<h3>' + (LV === 5 ? 'Used by' : 'Claims that use it') + ' · ' + us.length + '</h3>' + (us.length ? '<ul class="olist">' + us.map(nodeLink).join('') + '</ul>' : '<p class="mut">' + esc(LV === 5 ? 'Not linked to a claim yet.' : 'Not attached to a hierarchy node (used_by is empty).') + '</p>');
    h += quotesBlock(id, opt.allq);
    if (LV === 21) { if (o.varm.length) h += '<h3>Variables missing</h3><p class="ex2">' + esc(o.varm.map(S).join('; ')) + '</p>'; if (o.nc) h += '<p class="ex2">New claim: ' + esc(S(o.nc)) + '</p>'; if (o.vo) h += '<p class="ex2">Variant of ' + esc(S(o.vo)) + '</p>'; }
  } else if (a) {
    h += '<p class="kick">' + esc(LV >= 15 ? a[0] + ' · argument' : LV === 5 ? 'Something someone said' : 'An argument') + '</p>' + quoteHTML(a, {nofollow:true});
    if (LV >= 15 && a[11]) h += '<h3>The audit’s reading of the argument</h3><p class="ex2">' + esc(a[11]) + '</p>';
    if (LV >= 15 && a[12] && a[12] !== 'n/a') h += '<h3>Arithmetic note</h3><p class="ex2">' + esc(a[12]) + '</p>';
    if (a[8].length) h += '<h3>' + (LV === 5 ? 'The ideas it is about' : 'Claims') + '</h3><ul class="olist">' + a[8].map(nodeLink).join('') + '</ul>';
    if (a[7].length) h += '<h3>' + (LV === 5 ? 'The maths it rests on' : 'Math objects') + '</h3><ul class="olist">' + a[7].map(objLink).join('') + '</ul>';
    if (!a[7].length && !a[8].length) h += '<p class="mut">' + esc(LV === 5 ? 'Not on the map yet.' : 'Not attached to a claim or math object.') + '</p>';
    h += '<div class="xl"><a href="notebook.html#' + a[0] + '">' + esc(LV === 5 ? 'Follow it step by step' : 'Follow the argument step by step (field notebook)') + ' →</a></div>';
    return h;
  }
  return h + crossLinks(id);
}

/* ---------- search over nodes, objects, people, arguments ---------- */
function searchRun(q){
  q = q.trim().toLowerCase(); if (q.length < 2) return [];
  var out = [], ex = [];
  function push(id, lab, kind){ (id.toLowerCase() === q ? ex : out).push([id, lab, kind]); }
  D.nodes.forEach(function(n){ if (n.id.toLowerCase().indexOf(q) === 0 || n.t.toLowerCase().indexOf(q) >= 0 || (eliText(n.id) || '').toLowerCase().indexOf(q) >= 0) push(n.id, headline(n.id, 90), 'claim'); });
  D.objects.forEach(function(o){ if (o.id.toLowerCase().indexOf(q) >= 0 || o.st.toLowerCase().indexOf(q) >= 0 || (eliText(o.id) || '').toLowerCase().indexOf(q) >= 0) push(o.id, headline(o.id, 90), 'object'); });
  Object.keys(P).forEach(function(k){ var p = P[k]; if (p.n.toLowerCase().indexOf(q) >= 0 || k.indexOf(q) >= 0 || p.al.some(function(x){ return x.toLowerCase() === q; })) push('P-' + k, personName(k), 'person'); });
  D.args.forEach(function(a){ if (a[0].toLowerCase().indexOf(q) === 0 || a[4].toLowerCase().indexOf(q) >= 0) push(a[0], a[1] + ': ' + cut(qtext(a), 80), 'quote'); });
  return ex.concat(out).slice(0, 60);
}
function searchBox(input, res, go){
  var last = [], cur = -1;
  function draw(){ res.innerHTML = last.map(function(r, i){ return '<a href="#' + esc(r[0]) + '" data-i="' + i + '" class="' + (i === cur ? 'cur' : '') + '">' + (r[2] === 'person' ? avatar(r[0].slice(2), 22) : '<span class="id">' + esc(r[2] === 'quote' ? 'quote' : r[0]) + '</span>') + '<span>' + esc(r[1]) + '</span></a>'; }).join('') || '<a class="mut">No match</a>'; res.classList.toggle('on', input.value.trim().length >= 2); }
  input.addEventListener('input', function(){ last = searchRun(input.value); cur = -1; draw(); });
  input.addEventListener('keydown', function(e){
    if (e.key === 'ArrowDown') { cur = Math.min(last.length - 1, cur + 1); draw(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { cur = Math.max(0, cur - 1); draw(); e.preventDefault(); }
    else if (e.key === 'Enter' && last.length) { pick(last[Math.max(cur, 0)][0]); }
    else if (e.key === 'Escape') { res.classList.remove('on'); input.blur(); } });
  res.addEventListener('click', function(e){ var a = e.target.closest('a[data-i]'); if (!a) return; e.preventDefault(); pick(last[+a.dataset.i][0]); });
  function pick(id){ res.classList.remove('on'); navigate(id); }
  document.addEventListener('click', function(e){ if (!e.target.closest('.srch')) res.classList.remove('on'); });
  document.addEventListener('keydown', function(e){ if (e.key === '/' && document.activeElement.tagName !== 'INPUT') { e.preventDefault(); input.focus(); } });
}

/* ---------- routing: every navigation goes through the hash ---------- */
var ROUTE = null;
function navigate(id){ if (decodeURIComponent(location.hash.slice(1)) === id) ROUTE(id); else location.hash = id; }
function clearHash(){ history.replaceState(null, '', location.pathname + location.search); }
function startRouting(go){
  ROUTE = go;
  window.addEventListener('hashchange', function(){ var h = decodeURIComponent(location.hash.slice(1)); if (h) go(h); });
  document.addEventListener('click', function(e){ var g = e.target.closest('[data-go]'); if (!g || e.ctrlKey || e.metaKey) return; e.preventDefault(); navigate(g.dataset.go); });
}
function canonId(id){ var al = (D.meta && D.meta.aliases) || {}; if (al[id]) { id = al[id]; history.replaceState(null, '', location.pathname + location.search + '#' + id); } return id; }
function known(id){ return !!(N[id] || O[id] || A[id] || (id.indexOf('P-') === 0 && P[id.slice(2)])); }

/* ---------- pan / zoom for a transformed world element ---------- */
function panZoom(viewport, world, onChange){
  var v = {x:0, y:0, k:1}, pts = {}, moved = 0, on = true;
  function apply(){ world.style.transform = on ? 'translate(' + v.x + 'px,' + v.y + 'px) scale(' + v.k + ')' : 'none'; if (onChange) onChange(v); }
  function zoomAt(f, cx, cy){ var k = Math.max(0.2, Math.min(3, v.k * f)); f = k / v.k; v.x = cx - (cx - v.x) * f; v.y = cy - (cy - v.y) * f; v.k = k; apply(); }
  viewport.addEventListener('wheel', function(e){ if (!on) return; e.preventDefault();
    var r = viewport.getBoundingClientRect();
    if (e.ctrlKey || e.metaKey) zoomAt(Math.exp(-e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top);
    else if (e.shiftKey) { v.x -= e.deltaY; apply(); }
    else { v.x -= e.deltaX; v.y -= e.deltaY * (e.deltaMode === 1 ? 30 : 1); apply(); } }, {passive:false});
  viewport.addEventListener('pointerdown', function(e){ if (!on) return; if (e.target.closest('button,a,input,select')) return; pts[e.pointerId] = [e.clientX, e.clientY]; moved = 0; viewport.classList.add('drag'); });
  viewport.addEventListener('pointermove', function(e){
    if (!on || !pts[e.pointerId]) return; var p = pts[e.pointerId], ids = Object.keys(pts);
    if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; var d0 = Math.hypot(a[0] - b[0], a[1] - b[1]); pts[e.pointerId] = [e.clientX, e.clientY];
      a = pts[ids[0]]; b = pts[ids[1]]; var d1 = Math.hypot(a[0] - b[0], a[1] - b[1]); var r = viewport.getBoundingClientRect();
      if (d0 > 0) zoomAt(d1 / d0, (a[0] + b[0]) / 2 - r.left, (a[1] + b[1]) / 2 - r.top); moved += 10; return; }
    var dx = e.clientX - p[0], dy = e.clientY - p[1]; moved += Math.abs(dx) + Math.abs(dy);
    if (moved > 4) { if (!viewport.hasPointerCapture(e.pointerId)) try { viewport.setPointerCapture(e.pointerId); } catch (er) {} v.x += dx; v.y += dy; apply(); }
    pts[e.pointerId] = [e.clientX, e.clientY]; });
  function up(e){ delete pts[e.pointerId]; if (!Object.keys(pts).length) viewport.classList.remove('drag'); }
  viewport.addEventListener('pointerup', up); viewport.addEventListener('pointercancel', up);
  viewport.addEventListener('click', function(e){ if (moved > 6) { e.stopPropagation(); e.preventDefault(); } moved = 0; }, true);
  return {
    v: v,
    enable: function(b){ on = b; apply(); },
    zoomAt: zoomAt,
    fit: function(x0, y0, x1, y1, pad, animate){ pad = pad == null ? 24 : pad; var r = viewport.getBoundingClientRect();
      var k = Math.min(1.2, Math.max(0.2, Math.min((r.width - 2 * pad) / (x1 - x0), (r.height - 2 * pad) / (y1 - y0))));
      v.k = k; v.x = (r.width - (x1 - x0) * k) / 2 - x0 * k; v.y = Math.max(pad - y0 * k, (r.height - (y1 - y0) * k) / 2 - y0 * k);
      world.style.transition = animate && !QS.shot ? 'transform .5s cubic-bezier(.2,.7,.2,1)' : ''; apply(); if (animate) setTimeout(function(){ world.style.transition = ''; }, 520); },
    fitTop: function(b, pad, kmin){ var r = viewport.getBoundingClientRect(); var k = Math.max(kmin || 0.5, Math.min(1, (r.width - 2 * pad) / (b[2] - b[0])));
      v.k = k; v.x = Math.max(pad, (r.width - (b[2] - b[0]) * k) / 2) - b[0] * k; v.y = pad - b[1] * k; apply(); },
    center: function(x, y, now, ox, oy){ var r = viewport.getBoundingClientRect(); ox = ox || 0; oy = oy || 0; v.x = ox + (r.width - ox) / 2 - x * v.k; v.y = (r.height - oy) / 2 - y * v.k;
      world.style.transition = now || QS.shot ? '' : 'transform .45s cubic-bezier(.2,.7,.2,1)'; apply(); setTimeout(function(){ world.style.transition = ''; }, 470); },
    zoom: function(f){ var r = viewport.getBoundingClientRect(); zoomAt(f, r.width / 2, r.height / 2); }
  };
}
document.documentElement.setAttribute('data-lv', LV);
"""


# ------------------------------------------------------------------------------------------- page A: field notebook
CSS_NB = r"""
.serif,h1,h2,.ncard .t{font-family:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,serif}
header{padding:12px 20px 8px;display:grid;grid-template-columns:1fr auto;gap:8px 18px;align-items:end;border-bottom:1px solid var(--line)}
header h1{margin:0;font-size:24px;font-weight:600;letter-spacing:-.01em}
header p{margin:2px 0 0;color:var(--mut);max-width:70ch}
.ctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:flex-end}
.tabs{display:flex;gap:2px;padding:0 20px;border-bottom:1px solid var(--line);align-items:center;flex-wrap:wrap}
.tabs [role=tab]{border:0;background:none;padding:9px 12px 8px;border-bottom:2px solid transparent;color:var(--mut);font-weight:550}
.tabs [role=tab][aria-selected=true]{color:var(--ink);border-bottom-color:var(--ink)}
.tabs .xpage{margin-left:auto;font-size:12.5px}
#brnav{display:flex;flex-wrap:wrap;gap:6px;padding:8px 20px;border-bottom:1px solid var(--line);align-items:center}
@media (max-width:760px){#brnav{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:thin}}
#brnav button{flex:none;border:1px solid var(--line);background:var(--card);border-radius:999px;padding:4px 11px;font-size:12.5px;white-space:nowrap}
#brnav button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
#brnav button small{opacity:.7;margin-left:4px}
#brnav .sep{flex:none;width:1px;height:22px;background:var(--line);margin:0 4px}
main{flex:1;display:flex;min-height:0;position:relative}
#mapwrap{flex:1;display:flex;flex-direction:column;min-width:0;min-height:0}
#vp{flex:1;position:relative;overflow:hidden;touch-action:none;cursor:grab;background-image:radial-gradient(var(--line) .8px,transparent .8px);background-size:22px 22px}
#vp.drag{cursor:grabbing}
#vp.narrow{overflow:auto;touch-action:pan-y;cursor:auto;background-image:none}
#world{position:absolute;left:0;top:0;transform-origin:0 0}
#vp.narrow #world{position:relative}
#edges{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
#edges path{fill:none;stroke:var(--edge);stroke-width:1.6}
#edges path.o{stroke-dasharray:1 5;stroke-linecap:round;stroke-width:2}
#edges path.x{stroke-dasharray:4 5;opacity:0;stroke-width:1.2}#edges path.x.hi{opacity:1}
#edges path.hi{stroke:var(--acc);opacity:1;stroke-width:2.4}
.colh{position:absolute;top:-30px;white-space:nowrap;font:600 11px/1 system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mut)}
.ncard,.ocard{position:absolute;width:290px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px 10px;box-shadow:var(--shadow);cursor:pointer;transition:opacity .2s,border-color .2s}
.ncard:hover,.ocard:hover{border-color:var(--mut)}
.ncard.lb{border-left:4px solid var(--ink)}
.ncard .k{font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);display:flex;justify-content:space-between;gap:6px}
.ncard .t{font-size:15px;line-height:1.3;margin:4px 0 8px;font-weight:600}
.ncard .xb{font-size:11.5px;color:var(--mut);margin-top:6px}
.ncard .xb a{color:var(--acc)}
.tog{margin-top:8px;border:1px solid var(--line);background:var(--bg);border-radius:999px;padding:2px 10px;font-size:12px;color:var(--ink)}
.tog:hover{border-color:var(--mut)}
.ocard{width:260px;border-radius:18px;padding:9px 12px;background:var(--bg)}
.ocard.open{border-style:dashed}
.ocard .t{font-size:13.5px;line-height:1.3;margin:5px 0 0;font-weight:550}
.ocard .k{font-size:10.5px;color:var(--mut);display:flex;justify-content:space-between;align-items:center;gap:6px}
.ocard .g{font-size:11px;color:var(--mut);margin-top:4px}
.sel{outline:3px solid var(--acc);outline-offset:2px}
.dim{opacity:.3}
#zoom{flex:none;display:flex;flex-direction:column;gap:4px;padding:12px 8px;border-left:1px solid var(--line);background:var(--bg);z-index:3}
#zoom button{width:34px;height:34px;border-radius:10px;border:1px solid var(--line);background:var(--card);font-size:16px;box-shadow:var(--shadow)}
#zoom button.w{width:auto;font-size:12px;padding:0 8px}
#vp.narrow ~ #zoom{display:none}
#legend{flex:none;background:var(--card);border-top:1px solid var(--line);padding:4px 16px;max-height:38vh;overflow:auto;font-size:12.5px}
#legend summary{cursor:pointer;font:600 11px/1.6 system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
#legend .row{display:flex;align-items:center;gap:8px;margin:4px 0}
#legend details details summary{font-weight:400;letter-spacing:0;text-transform:none;font-size:12px}
#panel{width:430px;max-width:48vw;border-left:1px solid var(--line);background:var(--card);overflow:auto;padding:16px 20px 30px;display:none}
#panel.on{display:block}
#panel h2{font-size:21px;line-height:1.25;margin:2px 0 4px;font-weight:600}
#panel h3{font:600 11px/1.2 system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mut);margin:18px 0 6px}
#panel .x{float:right;border:1px solid var(--line);background:none;border-radius:999px;width:30px;height:30px;margin-left:8px}
#panel .vrow{flex-direction:column;align-items:flex-start}
.ptab td{padding:2px 10px 2px 0;font-size:13px;vertical-align:top}
/* trace view */
#trace{flex:1;overflow:auto;padding:18px 24px 40px;display:none}
#trace.on{display:block}
.tpick{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;margin-bottom:16px;max-width:1100px}
.tpick input{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:7px 14px;width:min(520px,100%)}
.tlist{display:flex;flex-wrap:wrap;gap:6px}
.tlist button{border:1px solid var(--line);background:var(--card);border-radius:12px;padding:5px 10px;display:flex;gap:7px;align-items:center;max-width:360px;text-align:left;font-size:12.5px;line-height:1.3}
.tlist button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.tlist button[aria-pressed=true] .av{color:var(--bg)}.tlist button[aria-pressed=true] .av circle.f{fill:var(--ink)}
.steps{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;position:relative}
.step{position:relative;padding:0 14px 0 0}
.step .n{width:34px;height:34px;border-radius:50%;border:1.5px solid var(--ink);display:grid;place-items:center;font-weight:700;background:var(--bg);position:relative;z-index:1;font-family:Georgia,serif}
.step:not(:last-child):after{content:"";position:absolute;left:34px;right:0;top:17px;border-top:1.5px dashed var(--edge)}
.step h4{margin:10px 0 6px;font:600 11px/1.2 system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.step .box{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;box-shadow:var(--shadow);font-size:13.5px}
.step .box p{margin:4px 0}
.step .box .big{font-family:"Iowan Old Style",Palatino,Georgia,serif;font-size:16px;font-weight:600;line-height:1.3}
.step .vrow{flex-direction:column}.step .vchip{display:flex;width:100%}.step .vchip b{margin-left:auto;text-align:right}
.otabs{display:flex;flex-wrap:wrap;gap:4px;margin-bottom:6px}.otabs button{border:1px solid var(--line);background:var(--bg);border-radius:6px;padding:1px 7px;font-size:11.5px}
.otabs button[aria-pressed=true]{border-color:var(--ink);font-weight:650}
.trail-ex{max-width:80ch;font-size:15px;line-height:1.55;margin:0 0 14px}
@media (max-width:1000px){.steps{grid-template-columns:1fr}.step{padding:0 0 18px 46px}.step .n{position:absolute;left:0;top:0}.step:not(:last-child):after{left:17px;top:34px;bottom:0;right:auto;border-top:0;border-left:1.5px dashed var(--edge)}.step h4{margin-top:8px}}
@media (max-width:760px){header{grid-template-columns:1fr;padding:8px 12px;gap:6px}header h1{font-size:17px}header p{display:none}.ctl{justify-content:flex-start;gap:6px}.srch input{width:120px}
#panel{position:absolute;left:0;right:0;bottom:0;max-width:none;width:auto;height:62%;border-left:0;border-top:1px solid var(--line);border-radius:16px 16px 0 0;z-index:5;box-shadow:0 -8px 30px rgba(0,0,0,.15)}
#legend{display:none}.tabs{padding:0 8px}#brnav{padding:6px 10px}#trace,.people{padding:14px}.tabs .xpage{display:none}}
"""

BODY_NB = """<header>
  <div><h1 id="ttl"></h1><p id="sub"></p></div>
  <div class="ctl"><div class="srch"><input id="q" type="search" placeholder="Search ( / )" aria-label="Search" autocomplete="off"><div id="res"></div></div><div id="lvsw"></div><button class="ghost" id="theme"></button></div>
</header>
<nav class="tabs" role="tablist"><button role="tab" id="tab-map" aria-selected="true">Map</button><button role="tab" id="tab-trace" aria-selected="false">Follow an argument</button><button role="tab" id="tab-people" aria-selected="false">People</button>
<a class="xpage" href="ledger.html" id="xpage">Debate ledger →</a></nav>
<main>
  <div id="mapwrap">
    <div id="brnav" role="group" aria-label="Branches"></div>
    <div style="position:relative;flex:1;display:flex;min-height:0">
      <div id="vp" aria-label="Math tree map: drag or scroll to pan, ctrl+wheel or pinch to zoom">
        <div id="world"><svg id="edges" width="1" height="1"></svg></div>
      </div>
      <div id="zoom"><button id="zi" aria-label="Zoom in">+</button><button id="zo" aria-label="Zoom out">−</button><button id="zf" aria-label="Fit to screen">⤢</button><button class="w" id="xall">Open all</button><button class="w" id="xnone">Fold</button></div>
    </div>
    <div id="legend"></div>
  </div>
  <section id="trace" aria-live="polite"></section>
  <section id="people" class="people"></section>
  <aside id="panel" aria-live="polite"></aside>
</main>
<noscript>This page needs JavaScript (inline, no external scripts) to draw the map.</noscript>
"""

JS_NB = r"""
(function(){
PAGE.self = 'notebook.html'; PAGE.other = 'ledger.html'; PAGE.otherName = 'Debate ledger';
var world = document.getElementById('world'), vp = document.getElementById('vp'), svg = document.getElementById('edges'), panel = document.getElementById('panel');
var trace = document.getElementById('trace'), peopleEl = document.getElementById('people'), mapwrap = document.getElementById('mapwrap');
var pz = panZoom(vp, world), sel = null, box = {}, bounds = [0, 0, 1, 1], tab = 'map', cur = 'A', narrow = false;
var open = {}, panelOpt = {};
var HEAD = {5:['Is there enough time for evolution? A map of the arguments','Each branch is one part of the puzzle. Tap a card to read about it. Colours never mean a side.'],
 12:['The math tree: claims, replies and the maths underneath','Day’s claims and his critics’ replies, one branch at a time, with the audit’s recorded verdicts and the pieces of maths each claim rests on.'],
 15:['Math tree: hierarchy, verdicts and math objects','Every hierarchy node with recorded verdicts, and every math object with check depth (T) and literature rooting (R). One branch at a time.'],
 21:['Math tree · ' + D.nodes.length + ' nodes, ' + D.objects.length + ' objects, ' + D.args.length + ' arguments','hierarchy.yaml nodes by branch; objects.yaml objects under their first used_by; tiers, rooting and gaps from math_trace.build(); arguments.yaml quotes in panels.']};
var COLS = {5:['The big idea','Answers','Replies','More replies','More','More'],12:['Claim','Replies and parts','Details','More detail','More detail','More detail'],15:['Branch claim','Sub-claims','Depth 2','Depth 3','Depth 4','Depth 5'],21:['depth 0','depth 1','depth 2','depth 3','depth 4','depth 5']};
var CW = 330;
function kidsIn(id){ var b = N[id] ? N[id].b : null; return (KIDS[id] || []).filter(function(k){ return N[k].b === b; }); }
function kidsOut(id){ var b = N[id] ? N[id].b : null; return (KIDS[id] || []).filter(function(k){ return N[k].b !== b; }); }
function depthIn(id){ var d = 0, b = N[id].b; while (N[id].p && N[N[id].p] && N[N[id].p].b === b && id !== 'ROOT' && id !== b) { id = N[id].p; d++; } return d; }
function isOpen(id){ return open[id] != null ? open[id] : depthIn(id) === 0; }
function hiddenBelow(id){ var n = 0, o = 0; (function w(x){ kidsIn(x).forEach(function(k){ n++; o += (NOBJ[k] || []).length; w(k); }); })(id); return [n, o]; }
/* ---- branch navigator ---- */
function brnav(){
  var h = D.branches.map(function(b){ var nn = b.order.length, no = objsOfBranch(b.id).length;
    return '<button data-br="' + b.id + '" aria-pressed="' + (b.id === cur) + '">' + esc(branchLabel(b.id)) + '<small>' + (LV >= 15 ? nn + 'n · ' + no + 'o' : nn ? nn + ' claims' : no + ' objects') + '</small></button>'; }).join('');
  document.getElementById('brnav').innerHTML = h;
  var nb = document.querySelector('#brnav [aria-pressed=true]'); if (nb && nb.scrollIntoView && narrowNav()) nb.scrollIntoView({block:'nearest', inline:'center'});
}
function narrowNav(){ var e = document.getElementById('brnav'); return e.scrollWidth > e.clientWidth + 2; }
document.getElementById('brnav').addEventListener('click', function(e){ var b = e.target.closest('[data-br]'); if (!b) return; setBranch(b.dataset.br); var hd = BR[cur].roots[0]; closePanel(); if (hd) clearHash(); });
function setBranch(b, keepView){ if (cur === b && keepView) return; cur = b; brnav(); render(); if (!keepView) home(); }
function home(){ if (narrow) { vp.scrollTop = 0; return; } pz.fitTop(bounds, 28, 0.55); }
/* ---- cards ---- */
function nodeCard(id){ var n = N[id], ki = kidsIn(id), ko = kidsOut(id), hb = hiddenBelow(id);
  var h = '<div class="ncard' + (n.lb ? ' lb' : '') + '" data-id="' + id + '" tabindex="0" role="button" aria-label="' + esc(id + ': ' + n.t) + '"><div class="k"><span>' + esc(LV === 5 ? sideWord(n.s) : sideShort(n.s) + (n.lb ? (LV >= 15 ? ' · load-bearing' : ' · key claim') : '')) + '</span>' + (LV >= 15 ? '<code>' + id + '</code>' : '') + '</div>' +
    '<div class="t">' + esc(headline(id, LV === 21 ? 220 : 150)) + '</div>' + verdictRow(n, true);
  var pr = N[n.p]; if (pr && n.p !== 'ROOT' && pr.b !== n.b) h += '<div class="xb">' + esc(LV === 5 ? 'Answers an idea in another part: ' : 'Replies to ') + '<a href="#' + n.p + '" data-go="' + n.p + '">' + esc(LV >= 15 ? n.p + ' (branch ' + pr.b + ')' : branchLabel(pr.b)) + '</a></div>';
  if (ko.length) h += xbranch(ko);
  if (ki.length) { var op = isOpen(id);
    h += '<button class="tog" data-tog="' + id + '" aria-expanded="' + op + '">' + (op ? '▾ ' + esc(L({5:'Hide the answers',12:'Fold',15:'Fold'})) : '▸ ' + esc(ki.length + ' ' + L({5:ki.length === 1 ? 'answer' : 'answers',12:ki.length === 1 ? 'reply or part' : 'replies and parts',15:'children'}) + (hb[0] > ki.length ? ' (' + hb[0] + ' ' + L({5:'in all',12:'in all',15:'below'}) + ')' : '') + (hb[1] ? ' · ' + hb[1] + ' ' + L({5:'maths',12:'math objects',15:'objects'}) : ''))) + '</button>'; }
  return h + '</div>'; }
function objCard(id){ var o = O[id];
  return '<div class="ocard' + (o.status !== 'resolved' ? ' open' : '') + '" data-id="' + id + '" tabindex="0" role="button" aria-label="' + esc(id + ': ' + o.st) + '"><div class="k"><span>' + meterHTML(o.tier, o.root) + '</span>' +
    (LV >= 15 ? '<code>' + id + (LV === 21 ? ' · T' + o.tier + ' R' + o.root : '') + '</code>' : '<span>' + esc(kindName(o.k)) + '</span>') + '</div><div class="t">' + esc(headline(id, LV === 21 ? 200 : 120)) + '</div>' +
    (o.gaps.length && LV >= 12 ? '<div class="g">' + (LV >= 15 ? 'gaps: ' + o.gaps.join(', ') : o.gaps.length + ' thing' + (o.gaps.length > 1 ? 's' : '') + ' still to do') + '</div>' : '') +
    (o.status !== 'resolved' ? '<div class="g">' + (LV === 5 ? 'still open' : LV === 12 ? 'open question, scheduled later' : 'status: ' + o.status) + '</div>' : '') + '</div>'; }
function visibleOrder(){
  var out = [], b = BR[cur]; if (!b) return out;
  function w(id, d){ out.push([id, d]); if (isOpen(id)) kidsIn(id).forEach(function(k){ w(k, d + 1); }); }
  b.roots.forEach(function(r){ w(r, 0); });
  return out;
}
function render(){
  if (tab !== 'map') return;
  document.getElementById('ttl').textContent = HEAD[LV][0]; document.getElementById('sub').textContent = HEAD[LV][1] + pendNote();
  narrow = vp.parentNode.getBoundingClientRect().width < 700; vp.classList.toggle('narrow', narrow); pz.enable(!narrow);
  world.querySelectorAll('.ncard,.ocard,.colh').forEach(function(e){ e.remove(); });
  var vo = visibleOrder(), objs = [], vis = {};
  vo.forEach(function(x){ vis[x[0]] = 1; (NOBJ[x[0]] || []).forEach(function(o){ objs.push([o, x[0], x[1]]); }); });
  if (BR[cur] && BR[cur].objs) BR[cur].objs.forEach(function(o){ objs.push([o, null, 0]); });
  var maxd = vo.reduce(function(m, x){ return Math.max(m, x[1]); }, 0);
  var html = '';
  if (!narrow) { var cols = COLS[LV]; for (var i = 0; i <= maxd && vo.length; i++) html += '<div class="colh" style="left:' + (i * CW) + 'px">' + esc(cols[i] || ('depth ' + i)) + '</div>';
    html += '<div class="colh" style="left:' + ((vo.length ? maxd + 1 : 0) * CW + 30) + 'px">' + esc(L({5:'The maths underneath',12:'Math objects',15:'Math objects (T · R)',21:'objects.yaml'})) + '</div>'; }
  vo.forEach(function(x){ html += nodeCard(x[0]); }); objs.forEach(function(x){ html += objCard(x[0]); });
  world.insertAdjacentHTML('beforeend', html);
  var el = {}; world.querySelectorAll('[data-id]').forEach(function(e){ el[e.dataset.id] = e; });
  box = {}; var y = 0, maxy = 0, p = '';
  if (narrow) {
    var W = vp.clientWidth - 20;
    vo.forEach(function(x){ var id = x[0], ind = Math.min(x[1], 5) * 14, e = el[id]; e.style.width = (W - ind) + 'px'; e.style.left = (10 + ind) + 'px'; e.style.top = y + 'px';
      box[id] = {x: 10 + ind, y: y, w: W - ind, h: e.offsetHeight}; y += e.offsetHeight + 8;
      (NOBJ[id] || []).forEach(function(o){ var oe = el[o], oi = ind + 18; oe.style.width = (W - oi) + 'px'; oe.style.left = (10 + oi) + 'px'; oe.style.top = y + 'px'; box[o] = {x: 10 + oi, y: y, w: W - oi, h: oe.offsetHeight}; y += oe.offsetHeight + 8; });
      y += 4; });
    objs.forEach(function(x){ if (x[1]) return; var oe = el[x[0]]; oe.style.width = W + 'px'; oe.style.left = '10px'; oe.style.top = y + 'px'; box[x[0]] = {x:10, y:y, w:W, h:oe.offsetHeight}; y += oe.offsetHeight + 8; });
    world.style.height = (y + 20) + 'px'; world.style.width = '100%'; svg.innerHTML = ''; bounds = [0, 0, W, y];
  } else {
    world.style.height = ''; world.style.width = '';
    var GAPY = 16, rowEnd = 0;
    /* tidy layout, top-aligned, measured heights; children start at the parent's top */
    function place(id, d){ var e = el[id], h = e.offsetHeight, top = Math.max(y, 0); box[id] = {x: d * CW, y: top, w: e.offsetWidth, h: h};
      e.style.left = (d * CW) + 'px'; e.style.top = top + 'px';
      var ks = isOpen(id) ? kidsIn(id) : [];
      if (ks.length) { ks.forEach(function(k){ place(k, d + 1); }); y = Math.max(y, top + h + GAPY); } else y = top + h + GAPY; }
    BR[cur].roots.forEach(function(r){ place(r, 0); y += 10; });
    var ox = (vo.length ? maxd + 1 : 0) * CW + 30, yo = 0;
    objs.forEach(function(x){ var e = el[x[0]], want = x[1] ? box[x[1]].y : 0, yy = Math.max(want, yo);
      e.style.left = ox + 'px'; e.style.top = yy + 'px'; box[x[0]] = {x: ox, y: yy, w: e.offsetWidth, h: e.offsetHeight}; yo = yy + e.offsetHeight + 12; });
    function curve(a, b, cls, id){ var x0 = a.x + a.w, y0 = a.y + Math.min(26, a.h / 2), x1 = b.x, y1 = b.y + Math.min(22, b.h / 2), mx = (x0 + x1) / 2;
      p += '<path class="' + cls + '" data-e="' + id + '" d="M' + x0 + ',' + y0 + ' C' + mx + ',' + y0 + ' ' + mx + ',' + y1 + ' ' + x1 + ',' + y1 + '"/>'; }
    vo.forEach(function(x){ if (isOpen(x[0])) kidsIn(x[0]).forEach(function(k){ curve(box[x[0]], box[k], 'n', x[0] + ' ' + k); }); });
    objs.forEach(function(x){ var o = O[x[0]]; o.ub.forEach(function(u, i){ if (vis[u] && box[u]) curve(box[u], box[o.id], u === x[1] ? 'o' : 'o x', u + ' ' + o.id); }); });
    svg.innerHTML = p; maxy = Math.max(y, yo); svg.setAttribute('width', ox + 270); svg.setAttribute('height', maxy);
    bounds = [-10, -50, ox + 270, maxy];
  }
  legend(); highlight(); if (sel) fillPanel(sel, true);
}
var legOpen = QS.legend === '1';
document.getElementById('legend').addEventListener('toggle', function(e){ if (e.target.parentNode.id === 'legend') legOpen = e.target.open; }, true);
function legend(){
  var t = '<details' + (legOpen ? ' open' : '') + '><summary>' + (LV === 5 ? 'How to read the map' : 'Legend') + '</summary>';
  t += '<div class="row">' + meterHTML(4, 3) + '<span>' + esc(LV === 5 ? 'Bars: how carefully the maths was checked. Dots: science papers read.' : LV === 12 ? 'Bars: depth of checking (4 = simulated). Dots: papers behind it.' : 'Bars: tier T0–T4. Dots: rooting R0–R3.') + '</span></div>';
  t += '<div class="row"><span class="vchip"><i>✓</i></span><span class="vchip mid"><i>≈</i></span><span class="vchip neg"><i>✗</i></span><span class="vchip non"><i>·</i></span><span>' +
    esc(LV === 5 ? 'yes · partly or still argued · no · not yet' : LV === 12 ? 'holds · partly / contested · error / misread · pending' : 'internal · fidelity · external, in that order') + '</span></div>';
  if (LV >= 12) t += '<details><summary>' + (LV === 12 ? 'What the bars mean' : 'Tier and rooting definitions') + '</summary>' + [0,1,2,3,4].map(function(i){ return '<div class="row">' + meterHTML(i, 0, 't') + '<span>' + esc(tierName(i)) + '</span></div>'; }).join('') +
    [0,1,2,3].map(function(i){ return '<div class="row">' + meterHTML(0, i, 'r') + '<span>' + esc(rootName(i)) + '</span></div>'; }).join('') + '</details>';
  t += '<p class="mut" style="margin:6px 0 0;font-size:11.5px">' + esc(LV === 5 ? 'Colours never mean a side. Both sides get the same cards.' : 'Colour shows check depth or verdict words only, never a side. A thick left edge marks a load-bearing claim; a dashed object is still open.') + '</p></details>';
  document.getElementById('legend').innerHTML = t;
}
function related(id){ var r = {}; r[id] = 1;
  if (N[id]) { var x = id; while (N[x]) { r[x] = 1; if (x === 'ROOT') break; x = N[x].p; } kidsIn(id).forEach(function(k){ r[k] = 1; }); D.objects.forEach(function(o){ if (o.ub.indexOf(id) >= 0) r[o.id] = 1; }); }
  else if (O[id]) O[id].ub.forEach(function(u){ var x = u; while (N[x]) { r[x] = 1; if (x === 'ROOT') break; x = N[x].p; } });
  return r; }
function highlight(){
  var r = sel && box[sel] ? related(sel) : null;
  world.querySelectorAll('[data-id]').forEach(function(e){ e.classList.toggle('dim', !!(r && !r[e.dataset.id])); e.classList.toggle('sel', e.dataset.id === sel); });
  svg.querySelectorAll('path').forEach(function(p){ var ab = p.dataset.e.split(' '); p.classList.toggle('hi', !!(r && r[ab[0]] && r[ab[1]] && (ab[0] === sel || ab[1] === sel || N[ab[1]]))); });
}
function reveal(id){ var b = box[id]; if (!b) return;
  if (narrow) { vp.scrollTop = Math.max(0, b.y - 12); return; }
  var r = vp.getBoundingClientRect(), v = pz.v, sx = b.x * v.k + v.x, sy = b.y * v.k + v.y;
  if (sx < 10 || sy < 10 || sx + b.w * v.k > r.width - 50 || sy + Math.min(b.h, 200) * v.k > r.height - 10) pz.center(b.x + b.w / 2, b.y + Math.min(b.h, 300) / 2); }
function fillPanel(id, keep){ panel.innerHTML = '<button class="x" aria-label="Close">✕</button>' + panelHTML(id, panelOpt); panel.classList.add('on'); if (!keep) panel.scrollTop = 0; }
function openPanel(id){ sel = id; panelOpt = {}; fillPanel(id); highlight(); }
function closePanel(){ sel = null; panel.classList.remove('on'); highlight(); }
function expandTo(id){ var n = N[id]; if (!n) { var u = O[id] && primaryNode(id); if (!u) return; n = N[u]; open[u] = open[u]; id = u; }
  var x = N[id].p, b = N[id].b; while (N[x] && N[x].b === b) { open[x] = true; if (x === 'ROOT' || x === b) break; x = N[x].p; } }
/* ---- routing ---- */
function go(id){
  id = canonId(id);
  if (!known(id)) return;
  if (A[id]) { tr = id; trObj = A[id][7][0] || null; var ab = branchOf(id); if (ab && BR[ab] && ab !== cur) { cur = ab; brnav(); } trQ = ''; tAll = false; showTab('trace'); return; }
  if (id.indexOf('P-') === 0) { sel = id; panelOpt = {}; fillPanel(id); if (tab === 'map') highlight(); return; }
  if (tab !== 'map') showTab('map');
  var b = branchOf(id); expandTo(id); if (b !== cur) { cur = b; brnav(); } render(); if (b && BR[b] && !box[id]) render();
  openPanel(id); setTimeout(function(){ reveal(id); }, 0);
}
world.addEventListener('click', function(e){ var t = e.target.closest('[data-tog]'); if (t) { e.stopPropagation(); var id = t.dataset.tog; open[id] = !isOpen(id); render(); return; }
  if (e.target.closest('[data-go]')) return; var c = e.target.closest('[data-id]'); if (c) navigate(c.dataset.id); else { closePanel(); clearHash(); } });
world.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' ') { if (e.target.closest('button,a')) return; var c = e.target.closest('[data-id]'); if (c) { e.preventDefault(); navigate(c.dataset.id); } } });
panel.addEventListener('click', function(e){ if (e.target.closest('.x')) { closePanel(); clearHash(); return; }
  var q = e.target.closest('[data-allq]'); if (q) { panelOpt.allq = true; fillPanel(sel, true); return; }
  var pt = e.target.closest('[data-ptab]'); if (pt) { panelOpt.ptab = pt.dataset.ptab; fillPanel(sel, true); return; }
  var pp = e.target.closest('[data-allp]'); if (pp) { panelOpt.allp = true; fillPanel(sel, true); } });
document.getElementById('zi').onclick = function(){ pz.zoom(1.25); }; document.getElementById('zo').onclick = function(){ pz.zoom(0.8); };
document.getElementById('zf').onclick = function(){ pz.fit.apply(null, bounds.concat([24, true])); };
document.getElementById('xall').onclick = function(){ (BR[cur] ? BR[cur].order : []).forEach(function(id){ if (kidsIn(id).length) open[id] = true; }); render(); };
document.getElementById('xnone').onclick = function(){ open = {}; render(); home(); };
/* ---- follow an argument (any argument) ---- */
var tr = null, trObj = null, trQ = '';
function defaultTrail(){ var b = BR[cur], best = null;
  (b ? b.order : []).some(function(id){ return (ABY[id] || []).some(function(a){ if (a[7].length && a[8].length && a[2] !== 'literature') { best = a[0]; return true; } }); });
  return best || D.args[0][0]; }
function trailList(){
  var q = trQ.trim().toLowerCase(), xs;
  if (q.length >= 2) xs = D.args.filter(function(a){ return a[0].toLowerCase().indexOf(q) === 0 || a[4].toLowerCase().indexOf(q) >= 0 || a[1].toLowerCase().indexOf(q) >= 0 || (P[a[9]] && P[a[9]].n.toLowerCase().indexOf(q) >= 0); });
  else { var b = BR[cur], seen = {}; xs = []; (b ? b.order : []).forEach(function(id){ (ABY[id] || []).forEach(function(a){ if (!seen[a[0]] && a[2] !== 'literature' && a[7].length) { seen[a[0]] = 1; xs.push(a); } }); }); }
  if (tr && !xs.some(function(a){ return a[0] === tr; })) xs.unshift(A[tr]);
  return xs;
}
var TMAX = 9, tAll = false;
function renderTrace(){
  if (!tr) tr = defaultTrail(); var a = A[tr]; if (!trObj || a[7].indexOf(trObj) < 0) trObj = a[7][0] || null;
  document.getElementById('ttl').textContent = HEAD[LV][0]; document.getElementById('sub').textContent = HEAD[LV][1];
  var xs = trailList(), shown = tAll ? xs : xs.slice(0, TMAX);
  var h = '<div class="tpick"><p class="trail-ex">' + esc(L({5:'Pick something someone said. Then follow it all the way down: who said it, the maths it rests on, the science papers, our test, and what we found.',
    12:'Pick any argument and follow it all the way down: the quote, the piece of maths it rests on, the papers, the audit’s record or simulation, and the recorded verdict.',
    15:'Any of the ' + D.args.length + ' arguments: quote → math object → literature → record / R4 evidence → verdict. Each step is read from the files of record.',
    21:'arguments.yaml row → objects.yaml (tier, rooting, gaps) → literature keys (held / cited) → record + R4 evidence → hierarchy node verdicts. ' + D.args.length + ' rows.'})) + '</p>' +
    '<input id="tq" type="search" value="' + esc(trQ) + '" placeholder="' + esc(LV === 5 ? 'Find a name or a word' : 'Search by speaker, words or AR id (all ' + D.args.length + ')') + '" aria-label="Search arguments">' +
    '<p class="mut" style="margin:0;font-size:12.5px">' + esc(trQ.trim().length >= 2 ? xs.length + ' ' + (LV === 5 ? 'found' : 'matching arguments') : (LV === 5 ? 'Some things said about ' : 'Arguments on ') + branchLabel(cur) + ' · ' + xs.length) + '</p>' +
    '<div class="tlist" role="group" aria-label="Choose an argument">' + shown.map(function(x){ return '<button aria-pressed="' + (x[0] === tr) + '" data-tr="' + x[0] + '">' + avatar(x[9], 22) + '<span>' + esc(cut(qtext(x), 70)) + ' <span class="mut">· ' + esc(LV >= 15 ? x[1] : personName(x[9])) + '</span></span></button>'; }).join('') +
    (xs.length > shown.length ? '<button data-tmore="1">' + esc('Show all ' + xs.length) + '</button>' : '') + '</div></div>';
  var o = trObj ? O[trObj] : null, steps = [];
  steps.push([L({5:'Who said it',12:'The words'}), quoteHTML(a, {nofollow:true}) + (LV >= 21 && a[11] ? '<p class="mut" style="font-size:12.5px">' + esc(a[11]) + '</p>' : '') + '<p><a href="#' + a[0] + '" data-panel="' + a[0] + '">' + esc(LV === 5 ? 'More about it' : 'Details') + ' →</a></p>']);
  if (o) {
    var ot = a[7].length > 1 ? '<div class="otabs">' + a[7].map(function(x){ return '<button data-tobj="' + x + '" aria-pressed="' + (x === trObj) + '">' + esc(LV >= 15 ? x : (a[7].indexOf(x) + 1) + '') + '</button>'; }).join('') + '</div>' : '';
    steps.push([L({5:'The maths it rests on',12:'Math object'}), ot + '<p class="big">' + esc(headline(o.id, 160)) + '</p><p>' + esc(expl(o.id)) + pendTag(o.id) + '</p>' + (LV === 21 ? '<p class="mono mut">' + esc(o.st) + '</p>' : '') + '<p><a href="#' + o.id + '" data-go="' + o.id + '">' + esc(LV === 5 ? 'Show it on the map' : 'Open on the map') + ' →</a></p>']);
    var held = o.pap.filter(function(p){ return p[1]; });
    steps.push([L({5:'Science papers',12:'Papers'}), (LV === 5 ? '<p class="big">' + (o.pap.length ? o.pap.length + ' paper' + (o.pap.length > 1 ? 's' : '') + ' named, ' + held.length + ' read in full' : 'No paper named') + '</p>' :
      (o.pap.length ? '<ul class="paps">' + o.pap.map(function(p){ return '<li>' + (LV >= 15 ? '<code>' + esc(p[0]) + '</code>' : esc(p[0].replace(/(\D)(\d{4})$/, '$1 $2'))) + ' · ' + (p[1] ? 'held in full' : '<span class="mut">cited, not held</span>') + '</li>'; }).join('') + '</ul>' : '')) +
      '<p>' + meterHTML(0, o.root, 'r') + ' ' + esc(rootName(o.root)) + '</p>']);
    steps.push([L({5:'Our check',12:'Record and simulation'}), '<p>' + meterHTML(o.tier, 0, 't') + ' <b>' + esc(tierName(o.tier)) + '</b></p>' +
      (LV >= 15 ? '<p>' + (o.rec ? '<code>' + esc(o.rec) + '</code><br>' : '<span class="mut">no record yet</span><br>') + o.ev.map(function(e){ return '<code>' + esc(e) + '</code>'; }).join(' ') + '</p>' :
        '<p>' + (o.status !== 'resolved' ? (LV === 5 ? 'Not tested yet: this one is still open.' : 'Still open: the test is scheduled for later.') : (o.tier >= 4 ? (LV === 5 ? 'We tested it with a computer that pretends to be a population having babies.' : 'Backed by a simulation the audit ran.') : o.tier === 3 ? (LV === 5 ? 'We checked it with one of our test programs.' : 'Checked by one of the audit’s check scripts.') : (LV === 5 ? 'We checked it with a saved sum we can run again.' : 'A saved sum the audit can re-run.'))) + '</p>') +
      (o.gaps.length ? '<p class="mut">' + (LV === 5 ? 'Still to do: ' : 'Gaps: ') + esc(o.gaps.map(gapName).join('; ')) + '</p>' : '')]);
  } else {
    var none = '<p class="mut">' + esc(L({5:'This one is not linked to a piece of maths yet.',12:'This argument is not linked to a math object yet, so there is no maths, paper or check to follow.',15:'No math object linked (objects: []).'})) + '</p>';
    steps.push([L({5:'The maths it rests on',12:'Math object'}), none]); steps.push([L({5:'Science papers',12:'Papers'}), '<p class="mut">–</p>']); steps.push([L({5:'Our check',12:'Record and simulation'}), '<p class="mut">–</p>']);
  }
  var n = a[8][0] ? N[a[8][0]] : null;
  steps.push([L({5:'What we found',12:'Verdict'}), n ? '<p class="big">' + esc(LV >= 15 ? n.id + ' · ' + cut(n.t, LV === 21 ? 400 : 140) : sideShort(n.s) + ': ' + headline(n.id, 140)) + '</p>' + verdictRow(n) + '<p>' + esc(cut(expl(n.id), LV === 21 ? 2000 : 600)) + pendTag(n.id) + '</p>' +
      '<p><a href="#' + n.id + '" data-go="' + n.id + '">' + esc(LV === 5 ? 'Show it on the map' : 'Open the claim') + ' →</a></p>' + (a[8].length > 1 ? '<p class="mut" style="font-size:12.5px">' + esc(LV === 5 ? 'It is about ' + (a[8].length - 1) + ' more ideas too: ' : 'Also attached to: ') + '</p><p>' + a[8].slice(1).map(function(x){ return '<a href="#' + x + '" data-go="' + x + '">' + esc(LV >= 15 ? x : headline(x, 50)) + '</a>'; }).join(' · ') + '</p>' : '')
    : '<p class="mut">' + esc(L({5:'This one is not attached to an idea in the tree, so there is no verdict for it.',12:'Not attached to a claim in the hierarchy, so no verdict is recorded for it.',15:'No hierarchy node (nodes: []); no verdict.'})) + '</p>']);
  h += '<div class="steps">' + steps.map(function(s, i){ return '<div class="step"><div class="n">' + (i + 1) + '</div><h4>' + esc(s[0]) + '</h4><div class="box">' + s[1] + '</div></div>'; }).join('') + '</div>';
  h += '<div class="xl"><a href="ledger.html#' + a[0] + '">' + esc(LV === 5 ? 'See it in the debate ledger' : 'Open in the debate ledger') + ' →</a></div>';
  var hadFocus = document.activeElement && document.activeElement.id === 'tq', pos = hadFocus ? document.activeElement.selectionStart : 0;
  trace.innerHTML = h;
  if (hadFocus) { var t = document.getElementById('tq'); t.focus(); try { t.setSelectionRange(pos, pos); } catch (e) {} }
}
trace.addEventListener('click', function(e){ var b = e.target.closest('[data-tr]'); if (b) { e.preventDefault(); navigate(b.dataset.tr); return; }
  var m = e.target.closest('[data-tmore]'); if (m) { tAll = true; renderTrace(); return; }
  var ob = e.target.closest('[data-tobj]'); if (ob) { trObj = ob.dataset.tobj; renderTrace(); return; }
  var pn = e.target.closest('[data-panel]'); if (pn) { e.preventDefault(); sel = pn.dataset.panel; panelOpt = {}; fillPanel(sel); } });
trace.addEventListener('input', function(e){ if (e.target.id === 'tq') { trQ = e.target.value; tAll = false; renderTrace(); } });
function showTab(t){ tab = t;
  ['map', 'trace', 'people'].forEach(function(x){ document.getElementById('tab-' + x).setAttribute('aria-selected', x === t); });
  mapwrap.style.display = t === 'map' ? '' : 'none'; trace.classList.toggle('on', t === 'trace'); peopleEl.classList.toggle('on', t === 'people');
  if (t === 'trace') renderTrace(); else if (t === 'people') { peopleEl.innerHTML = peopleHTML(); document.getElementById('ttl').textContent = HEAD[LV][0]; } else { render(); }
  if (t !== 'map' && sel && (N[sel] || O[sel])) { panel.classList.remove('on'); sel = null; } }
document.getElementById('tab-map').onclick = function(){ showTab('map'); home(); }; document.getElementById('tab-trace').onclick = function(){ showTab('trace'); }; document.getElementById('tab-people').onclick = function(){ showTab('people'); };
levelSwitch(document.getElementById('lvsw')); themeToggle(document.getElementById('theme'));
searchBox(document.getElementById('q'), document.getElementById('res'));
onLevel(function(){ brnav(); if (tab === 'map') render(); else if (tab === 'trace') renderTrace(); else peopleEl.innerHTML = peopleHTML(); if (sel && tab !== 'map') fillPanel(sel, true); });
startRouting(go);
setLevel(LV); brnav();
if (QS.tab === 'trace') showTab('trace'); else if (QS.tab === 'people') showTab('people'); else { render(); home(); }
var h0 = decodeURIComponent(location.hash.slice(1)); if (h0) go(h0);
var rt = null; window.addEventListener('resize', function(){ clearTimeout(rt); rt = setTimeout(function(){ if (tab === 'map') { render(); if (sel && box[sel]) reveal(sel); else home(); } }, 150); });
})();
"""

# ------------------------------------------------------------------------------------------- page C: debate ledger
CSS_LG = r"""
body{font-family:"Inter","Segoe UI Variable","Segoe UI",system-ui,-apple-system,sans-serif}
header{display:flex;align-items:center;gap:8px 12px;padding:9px 16px;border-bottom:1px solid var(--line);background:var(--card);flex-wrap:wrap}
header h1{font-size:16px;margin:0;font-weight:700;letter-spacing:-.01em}
header h1 span{font-weight:400;color:var(--mut)}
.sp{flex:1}
.btn{border:1px solid var(--line);background:var(--card);border-radius:8px;padding:6px 11px;font-size:13px;white-space:nowrap}
.btn.pri{background:var(--ink);color:var(--bg);border-color:var(--ink);font-weight:600}
.btn[aria-pressed=true]{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
select.btn{padding:6px 8px;max-width:260px}
a.btn{text-decoration:none;color:var(--ink)}
main{flex:1;position:relative;min-height:0;display:flex;flex-direction:column}
#stage{flex:1;display:flex;min-height:0;position:relative}
#vp{position:relative;flex:1;min-width:0;overflow:hidden;touch-action:none;cursor:grab}#vp.drag{cursor:grabbing}
#vp.narrow{overflow:auto;touch-action:pan-y;cursor:auto}#vp.narrow #world{position:relative}
#world{position:absolute;left:0;top:0;transform-origin:0 0}
#links{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
#links path{fill:none;stroke:var(--hl);stroke-width:2;opacity:0;transition:opacity .2s}#links path.on{opacity:.9}
.lane{position:absolute;border-radius:22px;background:var(--lane)}
.laneh{position:absolute;white-space:nowrap;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--mut)}
.laneh small{display:block;font-weight:400;letter-spacing:0;text-transform:none;font-size:12px;margin-top:2px}
.claim{position:absolute;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:11px 14px 12px;box-shadow:var(--shadow);cursor:pointer;transition:opacity .25s}
.claim .top{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:11.5px;color:var(--mut)}
.claim .wh{font-weight:600;color:var(--ink)}
.claim h3{margin:5px 0 8px;font-size:15px;line-height:1.3;font-weight:650;letter-spacing:-.005em}
.claim.lb{box-shadow:var(--shadow),inset 3px 0 0 var(--ink)}
.claim .mchips{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px}
.claim .xb{font-size:11.5px;color:var(--mut);margin-top:6px}
.mchip{display:inline-flex;align-items:center;gap:5px;font-size:11.5px;border:1px solid var(--line);border-radius:6px;padding:2px 6px;background:var(--bg);max-width:100%}
.mchip span.l{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.claim .lit{margin-top:8px;font-size:12.5px;color:var(--mut);border-top:1px dashed var(--line);padding-top:6px}
.claim .lit q{color:var(--ink);font-style:italic}
.claim .qn{margin-top:6px;font-size:11.5px;color:var(--mut)}
.rail{position:absolute;border-left:2px solid var(--edge);border-bottom:2px solid var(--edge);border-bottom-left-radius:10px}
.bub{position:absolute;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:9px 12px;font-size:13px;line-height:1.45;box-shadow:var(--shadow);transition:opacity .25s;cursor:pointer}
.bub.l{border-top-right-radius:4px}.bub.r{border-top-left-radius:4px}
.bub .by{font-size:11.5px;color:var(--mut);margin-top:5px;display:flex;flex-wrap:wrap;gap:2px 6px;align-items:center}.bub .by b{color:var(--ink);font-weight:600}
.bub .by a.who{color:inherit;text-decoration:none}
.bub.say{font-size:14.5px;font-weight:600}.bub.say .by{font-weight:400}
.bub.more{font-size:12px;color:var(--acc);padding:5px 12px;border-style:dashed;box-shadow:none}
.bub q{quotes:"\201C" "\201D" "\2018" "\2019"}
.bub .sd{display:none;font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin-bottom:2px}
#vp.narrow .bub .sd{display:block}
.found{position:absolute;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--mut)}
.found small{display:block;font-weight:400;letter-spacing:0;text-transform:none;font-size:12.5px;margin-top:3px;max-width:80ch}
.tile{position:absolute;width:150px;cursor:pointer;transition:opacity .25s}
.tile .stack{height:86px;display:flex;flex-direction:column-reverse;gap:3px;padding:0 40px}
.tile .stack i{display:block;height:18px;border-radius:4px;border:1.5px dashed var(--edge);background:transparent}
.tile .stack i.f1{background:var(--t1);border:0}.tile .stack i.f2{background:var(--t2);border:0}.tile .stack i.f3{background:var(--t3);border:0}.tile .stack i.f4{background:var(--t4);border:0}
.tile .base{border-top:2px solid var(--ink);margin-top:6px;padding-top:6px;text-align:center}
.tile .base .pips{margin:0}
.tile .nm{font-size:12.5px;line-height:1.3;font-weight:600;margin-top:4px;text-align:center}
.tile .sub{font-size:11px;color:var(--mut);text-align:center;margin-top:2px}
.tile.open .stack i{border-color:var(--mut)}
.tile:hover .nm{text-decoration:underline}
.mchip.hl{border-color:var(--hl);box-shadow:0 0 0 2px var(--hl);font-weight:600}
.dim{opacity:.18}
.focus{outline:3px solid var(--hl);outline-offset:3px}
#zoom{flex:none;display:flex;flex-direction:column;gap:4px;padding:14px 8px;border-left:1px solid var(--line);background:var(--bg);z-index:3}
#zoom button{width:34px;height:34px;border-radius:8px;border:1px solid var(--line);background:var(--card);font-size:16px}
#key{flex:none;display:flex;flex-wrap:wrap;gap:2px 22px;align-items:center;background:var(--card);border-top:1px solid var(--line);padding:5px 16px;font-size:12px}
#key .row{display:flex;gap:8px;align-items:center;margin:2px 0}
#panel{position:absolute;left:14px;top:14px;bottom:14px;width:420px;max-width:calc(100% - 28px);background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px 26px;overflow:auto;z-index:5;display:none;box-shadow:0 18px 50px rgba(0,0,0,.16)}
#panel.on{display:block}#panel h2{font-size:19px;margin:2px 0 6px;line-height:1.25}#panel h3{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);margin:16px 0 6px}
#panel .x{float:right;border:1px solid var(--line);background:none;border-radius:8px;width:30px;height:30px;margin-left:8px}#panel .vrow{flex-direction:column;align-items:flex-start}
.ptab td{padding:2px 10px 2px 0;font-size:13px;vertical-align:top}
#people{position:absolute;inset:0;z-index:4;background:var(--bg)}
#tour{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);width:min(640px,calc(100% - 24px));background:var(--ink);color:var(--bg);border-radius:18px;padding:16px 20px 14px;z-index:6;display:none;box-shadow:0 20px 50px rgba(0,0,0,.3)}
#tour.on{display:block}
#tour .st{font-size:11px;letter-spacing:.14em;text-transform:uppercase;opacity:.7}
#tour h2{margin:4px 0 6px;font-size:19px;letter-spacing:-.01em}
#tour p{margin:0 0 12px;font-size:14.5px;line-height:1.5;max-height:30vh;overflow:auto}
#tour .nav{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
#tour .nav button{border:1px solid rgba(127,127,127,.5);background:transparent;color:inherit;border-radius:8px;padding:6px 12px}
#tour .nav button.pri{background:var(--bg);color:var(--ink);border-color:var(--bg);font-weight:600}
#tour .dots{display:flex;gap:5px;margin-right:auto}#tour .dots i{width:7px;height:7px;border-radius:50%;background:currentColor;opacity:.3}#tour .dots i.on{opacity:1}
#tour .pend{border-color:currentColor;color:inherit;opacity:.75}
@media (max-width:1100px){header h1 span{display:none}}
@media (max-width:760px){header{padding:8px 10px;gap:6px}#key{display:none}#zoom{display:none}
#panel{left:0;right:0;top:auto;bottom:0;height:62%;width:auto;max-width:none;border-radius:16px 16px 0 0}#tour{bottom:8px}#tour p{font-size:13.5px}
.srch input{width:150px}select.btn{max-width:150px}}
"""

BODY_LG = """<header>
  <h1>Debate ledger <span id="sub"></span></h1>
  <span class="sp"></span>
  <select class="btn" id="brsel" aria-label="Branch"></select>
  <button class="btn pri" id="go">▶ Take the tour</button>
  <button class="btn" id="ppl" aria-pressed="false">People</button>
  <div class="srch"><input id="q" type="search" placeholder="Search ( / )" aria-label="Search claims, maths, people, quotes" autocomplete="off"><div id="res"></div></div>
  <div id="lvsw"></div><button class="btn" id="theme"></button>
  <a class="btn" href="notebook.html" id="xpage">Field notebook →</a>
</header>
<main>
  <div id="stage">
    <div id="vp" aria-label="Debate ledger: drag or scroll to pan, ctrl+wheel or pinch to zoom"><div id="world"><svg id="links" width="1" height="1"></svg></div></div>
    <div id="zoom"><button id="zi" aria-label="Zoom in">+</button><button id="zo" aria-label="Zoom out">−</button><button id="zf" aria-label="Fit">⤢</button></div>
    <section id="people" class="people"></section>
    <aside id="panel" aria-live="polite"></aside>
    <section id="tour" aria-live="polite"></section>
  </div>
  <div id="key"></div>
</main>
<noscript>This page needs JavaScript (inline, no external scripts) to draw the ledger.</noscript>
"""

JS_LG = r"""
(function(){
PAGE.self = 'ledger.html'; PAGE.other = 'notebook.html'; PAGE.otherName = 'Field notebook';
var vp = document.getElementById('vp'), world = document.getElementById('world'), links = document.getElementById('links'), panel = document.getElementById('panel'), tourEl = document.getElementById('tour'), peopleEl = document.getElementById('people');
var pz = panZoom(vp, world), sel = null, box = {}, bounds = [0, 0, 1, 1], tourAt = -1, cur = 'A', narrow = false, panelOpt = {}, TOUR = [], hlq = null;
var LW = 400, CWID = 480, G = 36, X0 = 0, X1 = LW + G, X2 = LW + G + CWID + G, W = X2 + LW;
var SUB = {5:'who says what, and what the checkers found', 12:'both sides’ words beside each claim, and the maths underneath', 15:'quotes, verdicts, and the math objects they rest on', 21:'arguments.yaml quotes · claim verdicts · objects.yaml tiers'};
var LANE = {5:[['Vox Day and his side','what they say'],['What the checkers found',''],['The critics','what they say']],
 12:[['Day and allies','in their own words'],['The claims','with recorded verdicts'],['Critics','in their own words']],
 15:[['Day side','verbatim quotes (arguments.yaml)'],['Claims','verdicts: internal · fidelity · external'],['Critic side','verbatim quotes (arguments.yaml)']],
 21:[['side: day | ally','AR ids, source, locator'],['hierarchy nodes','claim-file verdicts, R4 ids'],['side: critic','AR ids, source, locator']]};
var FOUND = {5:['The maths underneath','Taller stacks were checked more carefully. Dots show science papers read. Dashed means still open.'],
 12:['Foundations: the math objects','Stack height = how deeply the audit has checked it (up to a simulation). Dots = papers behind it. Dashed = still open.'],
 15:['Math objects','Stack = tier T0–T4; dots = rooting R0–R3; dashed = open. Hover a claim to see which objects it rests on.'],
 21:['objects.yaml (first used_by in this branch)','tier T0–T4 · rooting R0–R3 · required level and gaps in the panel']};
var QMAX = {12:2, 15:3, 21:5};
function depthIn(id){ var d = 0, b = N[id].b; while (N[N[id].p] && N[N[id].p].b === b && id !== 'ROOT' && id !== b) { id = N[id].p; d++; } return d; }
function brsel(){ document.getElementById('brsel').innerHTML = D.branches.map(function(b){ return '<option value="' + b.id + '"' + (b.id === cur ? ' selected' : '') + '>' + esc(branchLabel(b.id)) + '</option>'; }).join(''); }
document.getElementById('brsel').addEventListener('change', function(e){ endTour(); closePanel(); clearHash(); cur = e.target.value; render(); home(); });
function home(){ if (narrow) { vp.scrollTop = 0; return; } pz.fitTop(bounds, 20, 0.5); }
function bubble(a, side, id){
  return '<div class="bub ' + side + '" data-q="' + a[0] + '" data-for="' + id + '" tabindex="0" role="button"><div class="sd">' + esc(sideShort(a[2])) + '</div><q>' + esc(LV === 12 ? cut(qtext(a), 260) : qtext(a)) + '</q><div class="by">' + speakerHTML(a) +
    (a[10] ? '<span>· ' + esc(LV >= 15 ? 'relay' : 'passing on others’ words') + '</span>' : '') + (LV >= 15 ? '<span class="id">' + esc(a[5] + ' ' + a[6]) + '</span>' : '') + (LV === 21 ? '<span class="id">' + a[0] + '</span>' : '') + '</div></div>'; }
function render(){
  document.getElementById('sub').textContent = '· ' + SUB[LV] + ' · ' + branchLabel(cur);
  narrow = vp.parentNode.getBoundingClientRect().width < 700; vp.classList.toggle('narrow', narrow); pz.enable(!narrow);
  world.querySelectorAll('.lane,.laneh,.claim,.bub,.rail,.tile,.found').forEach(function(e){ e.remove(); });
  var b = BR[cur], order = b ? b.order : [], h = '', Lh = LANE[LV];
  var vw = vp.clientWidth;
  if (narrow) { W = vw - 20; } else { W = X2 + LW; }
  if (!narrow && order.length) {
    h += '<div class="laneh" style="left:' + (X0 + 18) + 'px;top:-58px">' + esc(Lh[0][0]) + '<small>' + esc(Lh[0][1]) + '</small></div>';
    h += '<div class="laneh" style="left:' + (X1 + 4) + 'px;top:-58px">' + esc(Lh[1][0]) + '<small>' + esc(Lh[1][1]) + '</small></div>';
    h += '<div class="laneh" style="left:' + (X2 + 18) + 'px;top:-58px">' + esc(Lh[2][0]) + '<small>' + esc(Lh[2][1]) + '</small></div>';
  }
  order.forEach(function(id){ var n = N[id], d = Math.min(depthIn(id), 5), ob = D.objects.filter(function(o){ return o.ub.indexOf(id) >= 0; });
    var ind = narrow ? d * 10 : d * 22, cx = narrow ? 10 + ind : X1 + ind, cw = narrow ? W - ind : CWID - ind;
    var c = '<div class="claim' + (n.lb ? ' lb' : '') + '" data-id="' + id + '" tabindex="0" role="button" style="left:' + cx + 'px;width:' + cw + 'px" aria-label="' + esc(id + ': ' + n.t) + '">';
    var qs = argsFor(id), nq = qs.filter(function(a){ return laneOf(a) !== 'c'; }).length;
    if (LV === 5) {
      c += '<div class="top"><span>' + (d === 0 ? 'A big idea' : d === 1 ? 'An answer' : 'A reply') + ' · ' + esc(sideWord(n.s)) + '</span></div>' + (narrow ? '<h3>' + esc(headline(id, 150)) + pendTag(id) + '</h3>' : '') + verdictRow(n);
    } else {
      c += '<div class="top"><span><span class="wh">' + esc(sideShort(n.s)) + '</span>' + (n.lb ? (LV >= 15 ? ' · load-bearing' : ' · key claim') : '') + '</span>' + (LV >= 15 ? '<span class="id">' + id + '</span>' : '') + '</div>';
      c += '<h3>' + esc(headline(id, LV === 21 ? 260 : 170)) + (LV === 12 ? pendTag(id) : '') + '</h3>' + verdictRow(n, LV !== 12);
      if (LV >= 15 && n.r4.length) c += '<div class="id" style="margin-top:6px">' + n.r4.join(' · ') + '</div>';
      var lit = qs.filter(function(a){ return a[2] === 'literature'; })[0];
      if (lit) c += '<div class="lit">' + esc(personName(lit[9])) + ': <q>' + esc(cut(qtext(lit), 220)) + '</q></div>';
    }
    var pr = N[n.p]; if (pr && n.p !== 'ROOT' && pr.b !== n.b) c += '<div class="xb">' + esc(LV === 5 ? 'Answers an idea in another part: ' : 'Replies to ') + '<a href="#' + n.p + '" data-go="' + n.p + '">' + esc(LV >= 15 ? n.p + ' (branch ' + pr.b + ')' : branchLabel(pr.b)) + '</a></div>';
    var ko = (KIDS[id] || []).filter(function(k){ return N[k].b !== n.b; }); if (ko.length) c += xbranch(ko);
    if (ob.length) c += '<div class="mchips">' + ob.map(function(o){ return '<span class="mchip" data-m="' + o.id + '">' + meterHTML(o.tier, o.root, 't') + '<span class="l">' + esc(LV >= 15 ? o.id : headline(o.id, 46)) + '</span></span>'; }).join('') + '</div>';
    if (LV >= 12 && nq) c += '<div class="qn">' + esc(nq + ' ' + (nq === 1 ? 'quote' : 'quotes') + (LV >= 15 ? ' on this node' : ' from the two sides')) + '</div>';
    h += c + '</div>';
    if (LV === 5) { if (n.s !== 'literature') h += '<div class="bub say ' + (n.s === 'critic' ? 'r' : 'l') + '" data-for="' + id + '"><div class="sd">' + esc(sideWord(n.s)) + '</div>' + esc(headline(id, 160)) + pendTag(id) + '<div class="by">' + esc(sideWord(n.s)) + '</div></div>'; }
    else { var lft = qs.filter(function(a){ return laneOf(a) === 'l'; }), rgt = qs.filter(function(a){ return laneOf(a) === 'r'; }), mx = QMAX[LV];
      lft.slice(0, mx).forEach(function(a){ h += bubble(a, 'l', id); }); rgt.slice(0, mx).forEach(function(a){ h += bubble(a, 'r', id); });
      if (lft.length > mx) h += '<div class="bub more l" data-for="' + id + '" data-allq="' + id + '" role="button" tabindex="0">+ ' + (lft.length - mx) + ' ' + esc(LV >= 15 ? 'more' : 'more from this side') + '</div>';
      if (rgt.length > mx) h += '<div class="bub more r" data-for="' + id + '" data-allq="' + id + '" role="button" tabindex="0">+ ' + (rgt.length - mx) + ' ' + esc(LV >= 15 ? 'more' : 'more from this side') + '</div>'; }
  });
  world.insertAdjacentHTML('beforeend', h);
  var y = 0, RG = 22, el = {}; box = {};
  world.querySelectorAll('.claim').forEach(function(e){ el[e.dataset.id] = e; });
  var bubs = {}; world.querySelectorAll('.bub[data-for]').forEach(function(e){ (bubs[e.dataset.for] = bubs[e.dataset.for] || []).push(e); });
  order.forEach(function(id){ var c = el[id], top = y;
    if (narrow) {
      c.style.top = top + 'px'; var ch = c.offsetHeight; box[id] = {x: parseFloat(c.style.left), y: top, w: c.offsetWidth, h: ch}; y = top + ch + 8;
      (bubs[id] || []).forEach(function(b){ var r = b.classList.contains('r'), bx = r ? 40 : 10; b.style.width = (W - 30) + 'px'; b.style.left = bx + 'px'; b.style.top = y + 'px'; y += b.offsetHeight + 8; });
      y += 14; return; }
    var ch2 = c.offsetHeight; c.style.top = top + 'px'; box[id] = {x: parseFloat(c.style.left), y: top, w: c.offsetWidth, h: ch2};
    var ly = top, ry = top;
    (bubs[id] || []).forEach(function(b){ var r = b.classList.contains('r');
      b.style.width = (LW - 30) + 'px'; b.style.left = (r ? X2 + 14 : X0 + 16) + 'px'; var yy = r ? ry : ly; b.style.top = yy + 'px';
      if (r) ry += b.offsetHeight + 10; else ly += b.offsetHeight + 10; });
    y = Math.max(top + ch2, ly - 10, ry - 10) + RG; });
  var rows = y, rh = '';
  if (!narrow) order.forEach(function(id){ var p = N[id].p; if (!box[p] || !N[p]) return; var a = box[p], bb = box[id], x = bb.x - 14;
    rh += '<div class="rail" style="left:' + x + 'px;top:' + (a.y + a.h) + 'px;width:14px;height:' + Math.max(0, bb.y + 22 - a.y - a.h) + 'px"></div>'; });
  if (!narrow && order.length) world.insertAdjacentHTML('afterbegin', '<div class="lane" style="left:' + X0 + 'px;top:-70px;width:' + LW + 'px;height:' + (rows + 70) + 'px"></div><div class="lane" style="left:' + X2 + 'px;top:-70px;width:' + LW + 'px;height:' + (rows + 70) + 'px"></div>');
  world.insertAdjacentHTML('beforeend', rh);
  /* foundations: this branch's objects as tiles, wrapped in rows */
  var objs = objsOfBranch(cur), fy = order.length ? rows + 50 : 0, Fh = FOUND[LV];
  var tiles = '<div class="found" style="left:' + (narrow ? 10 : 0) + 'px;top:' + fy + 'px;width:' + W + 'px">' + esc(Fh[0]) + ' · ' + objs.length + '<small>' + esc(Fh[1]) + '</small></div>';
  var tw = 150, cols = Math.max(1, Math.floor((W + 12) / (tw + 12))), tg = cols > 1 ? (W - cols * tw) / (cols - 1) : 0, ty = fy + 70, th = 0;
  objs.forEach(function(oid, i){ var o = O[oid], x = (narrow ? 10 : 0) + (i % cols) * (tw + tg), st = '';
    for (var k = 1; k <= 4; k++) st += '<i class="' + (k <= o.tier ? 'f' + o.tier : '') + '"></i>';
    tiles += '<div class="tile' + (o.status !== 'resolved' ? ' open' : '') + '" data-id="' + oid + '" tabindex="0" role="button" aria-label="' + esc(oid + ': ' + o.st) + '" data-row="' + Math.floor(i / cols) + '" style="left:' + x + 'px"><div class="stack" aria-hidden="true">' + st + '</div><div class="base">' + meterHTML(0, o.root, 'r') +
      '<div class="nm">' + esc(LV >= 15 ? oid : headline(oid, 60)) + '</div><div class="sub">' + esc(LV >= 15 ? (LV === 21 ? 'T' + o.tier + ' R' + o.root + ' · req ' + o.req : cut(o.st, 60)) : (o.status !== 'resolved' ? (LV === 5 ? 'still open' : 'open question') : kindName(o.k))) + '</div></div></div>'; });
  world.insertAdjacentHTML('beforeend', tiles);
  var rowH = {}; world.querySelectorAll('.tile').forEach(function(t){ var r = +t.dataset.row; rowH[r] = Math.max(rowH[r] || 0, t.offsetHeight); });
  var rowY = {}, yy = ty; Object.keys(rowH).sort(function(a, b){ return a - b; }).forEach(function(r){ rowY[r] = yy; yy += rowH[r] + 22; });
  world.querySelectorAll('.tile').forEach(function(t){ var r = +t.dataset.row; t.style.top = rowY[r] + 'px'; box[t.dataset.id] = {x: parseFloat(t.style.left), y: rowY[r], w: tw, h: t.offsetHeight}; });
  var bottom = yy;
  bounds = [-10, narrow ? 0 : -80, W + 10, bottom];
  if (narrow) { world.style.height = (bottom + 20) + 'px'; world.style.width = '100%'; } else { world.style.height = ''; world.style.width = ''; }
  var lp = '';
  if (!narrow) objs.forEach(function(oid){ O[oid].ub.forEach(function(u){ if (!box[u]) return; var a = box[u], bb = box[oid], x0 = a.x + a.w / 2, y0 = a.y + a.h, x1 = bb.x + bb.w / 2, y1 = bb.y;
    lp += '<path data-e="' + u + ' ' + oid + '" d="M' + x0 + ',' + y0 + ' C' + x0 + ',' + (y0 + 160) + ' ' + x1 + ',' + (y1 - 160) + ' ' + x1 + ',' + y1 + '"/>'; }); });
  links.innerHTML = lp; links.setAttribute('width', W); links.setAttribute('height', bottom);
  key(); TOUR = buildTour(); applyFocus();
  if (sel) fillPanel(sel, true);
}
function key(){
  document.getElementById('key').innerHTML = '<div class="row">' + meterHTML(4, 0, 't') + '<span>' + esc(LV === 5 ? 'more filled = checked more carefully' : LV === 12 ? 'how deeply checked (4 = simulated)' : 'tier T1–T4 (empty = T0)') + '</span></div>' +
    '<div class="row">' + meterHTML(0, 3, 'r') + '<span>' + esc(LV === 5 ? 'science papers read' : LV === 12 ? 'papers behind it' : 'rooting R0–R3') + '</span></div>' +
    '<div class="row"><span class="vchip" style="padding-right:3px"><i>✓</i></span><span class="vchip mid" style="padding-right:3px"><i>≈</i></span><span class="vchip neg" style="padding-right:3px"><i>✗</i></span><span class="vchip non" style="padding-right:3px"><i>·</i></span><span>' + esc(LV === 5 ? 'yes · partly · no · not yet' : 'holds · partial or contested · error or misread · pending') + '</span></div>' +
    '<div class="row mut">' + esc(LV === 5 ? 'Both sides get the same boxes and colours.' : 'Sides differ by position only, never by colour. Badges are drawn the same way for everyone.') + '</div>';
}
var focusSet = null;
function rel(id){ var r = {}; r[id] = 1; if (N[id]) { D.objects.forEach(function(o){ if (o.ub.indexOf(id) >= 0) r[o.id] = 1; }); } else if (O[id]) O[id].ub.forEach(function(u){ r[u] = 1; }); else if (A[id]) { A[id][8].forEach(function(u){ r[u] = 1; }); A[id][7].forEach(function(u){ r[u] = 1; }); } return r; }
function applyFocus(){
  var f = focusSet || (sel && (box[sel] || A[sel]) ? rel(sel) : null);
  world.querySelectorAll('.claim,.tile').forEach(function(e){ e.classList.toggle('dim', !!(f && !f[e.dataset.id])); e.classList.toggle('focus', !!(focusSet ? focusSet[e.dataset.id] : e.dataset.id === sel)); });
  world.querySelectorAll('.bub').forEach(function(e){ e.classList.toggle('dim', !!(f && !f[e.dataset.for])); e.classList.toggle('focus', !!(hlq && e.dataset.q === hlq)); });
  links.querySelectorAll('path').forEach(function(p){ var ab = p.dataset.e.split(' '); p.classList.toggle('on', !!(f && f[ab[0]] && f[ab[1]])); });
  world.querySelectorAll('.mchip').forEach(function(m){ m.classList.toggle('hl', !!(f && f[m.dataset.m] && (focusSet || sel))); });
}
function reveal(id, el){ var b = box[id]; if (el) b = {x: el.offsetLeft, y: el.offsetTop, w: el.offsetWidth, h: el.offsetHeight}; if (!b) return;
  if (narrow) { var r0 = vp.getBoundingClientRect(); vp.scrollTop = Math.max(0, b.y - 12); return; }
  var r = vp.getBoundingClientRect(), v = pz.v, off = r.width > 760 && panel.classList.contains('on') ? 440 : 0;
  var sx = b.x * v.k + v.x, sy = b.y * v.k + v.y; if (sx > off + 10 && sx + b.w * v.k < r.width - 60 && sy > 10 && sy + Math.min(b.h, 200) * v.k < r.height - 10) return;
  pz.center(b.x + b.w / 2, b.y + Math.min(b.h, 260) / 2, false, off, 0); }
function fillPanel(id, keep){ panel.innerHTML = '<button class="x" aria-label="Close">✕</button>' + panelHTML(id, panelOpt); panel.classList.add('on'); if (!keep) panel.scrollTop = 0; }
function openPanel(id){ sel = id; panelOpt = {}; fillPanel(id); applyFocus(); }
function closePanel(){ sel = null; hlq = null; panel.classList.remove('on'); applyFocus(); }
function go(id){
  id = canonId(id);
  if (!known(id)) return;
  showPeople(false);
  if (id.indexOf('P-') === 0) { endTour(); sel = id; hlq = null; panelOpt = {}; fillPanel(id); applyFocus(); return; }
  var target = id, bq = null;
  if (A[id]) { hlq = id; target = A[id][8][0] || A[id][7][0]; } else hlq = null;
  endTour();
  var b = target ? branchOf(target) : null;
  if (b && b !== cur) { cur = b; brsel(); render(); }
  sel = id; panelOpt = {}; fillPanel(id); applyFocus();
  if (A[id]) bq = world.querySelector('.bub[data-q="' + id + '"]');
  setTimeout(function(){ if (bq) reveal(null, bq); else if (target) reveal(target); }, 0);
}
world.addEventListener('click', function(e){ if (tourAt >= 0) return; if (e.target.closest('[data-go]')) return;
  var m = e.target.closest('[data-allq]'); if (m) { navigate(m.dataset.allq); panelOpt.allq = true; fillPanel(m.dataset.allq, true); return; }
  var q = e.target.closest('.bub[data-q]'); if (q) { navigate(q.dataset.q); return; }
  var c = e.target.closest('[data-id]'); if (c) navigate(c.dataset.id); else { closePanel(); clearHash(); } });
world.addEventListener('keydown', function(e){ if (e.key !== 'Enter' && e.key !== ' ') return; if (e.target.closest('a')) return; var q = e.target.closest('.bub[data-q]'), c = e.target.closest('[data-id]');
  if (q) { e.preventDefault(); navigate(q.dataset.q); } else if (c) { e.preventDefault(); navigate(c.dataset.id); } });
world.addEventListener('mouseover', function(e){ if (sel || tourAt >= 0) return; var c = e.target.closest('.claim'); links.querySelectorAll('path').forEach(function(p){ p.classList.toggle('on', !!(c && p.dataset.e.split(' ')[0] === c.dataset.id)); }); });
panel.addEventListener('click', function(e){ if (e.target.closest('.x')) { closePanel(); clearHash(); return; }
  var q = e.target.closest('[data-allq]'); if (q) { panelOpt.allq = true; fillPanel(sel, true); return; }
  var pt = e.target.closest('[data-ptab]'); if (pt) { panelOpt.ptab = pt.dataset.ptab; fillPanel(sel, true); return; }
  var pp = e.target.closest('[data-allp]'); if (pp) { panelOpt.allp = true; fillPanel(sel, true); } });
document.getElementById('zi').onclick = function(){ pz.zoom(1.25); }; document.getElementById('zo').onclick = function(){ pz.zoom(0.8); };
document.getElementById('zf').onclick = function(){ pz.fit.apply(null, bounds.concat([20, true])); };
/* ---------- people view ---------- */
function showPeople(on){ var b = document.getElementById('ppl'); b.setAttribute('aria-pressed', on); peopleEl.classList.toggle('on', on); if (on) { endTour(); peopleEl.innerHTML = peopleHTML(); } }
document.getElementById('ppl').onclick = function(){ showPeople(!peopleEl.classList.contains('on')); };
peopleEl.addEventListener('click', function(e){ var g = e.target.closest('[data-go]'); if (g) { e.preventDefault(); e.stopPropagation(); var id = g.dataset.go; showPeople(false); navigate(id); } }, true);
/* ---------- guided tour, generated for the branch on screen ---------- */
function buildTour(){
  var b = BR[cur], steps = [];
  if (!b) return steps;
  var objs = objsOfBranch(cur);
  var tc = [0,0,0,0,0]; objs.forEach(function(o){ tc[O[o].tier]++; });
  steps.push({focus:[], h:{5:'A tour of “' + branchLabel(cur) + '”', 12:'Tour: ' + branchLabel(cur), 15:'Tour: ' + branchLabel(cur), 21:'Tour · ' + branchLabel(cur)},
    t:{5:'Day’s side is on the left and the critics are on the right. In the middle is what the checkers found. We will look at the main ideas one at a time.',
       12:'Day and his allies are quoted on the left, critics on the right, and each claim sits in the middle with the audit’s three recorded verdicts. This tour steps through the main claims of this branch, then the maths underneath.',
       15:'Left lane: Day and allies; right lane: critics; centre: hierarchy nodes with internal / fidelity / external verdicts. ' + b.order.length + ' nodes and ' + objs.length + ' math objects in this branch. The tour visits the branch claim, its direct replies (load-bearing first), then the foundations.',
       21:'Branch ' + cur + ': ' + b.order.length + ' nodes, ' + objs.length + ' objects (T0..T4 = ' + tc.join('/') + '). Steps generated from hierarchy order; text from eli-nodes.yaml / eli-objects.yaml, else the record.'}});
  var heads = b.roots.slice(0, 3);
  heads.forEach(function(r){ steps.push(nodeStep(r)); });
  var kids = []; heads.slice(0, 1).forEach(function(r){ (KIDS[r] || []).forEach(function(k){ if (N[k].b === cur) kids.push(k); }); });
  kids.sort(function(a, c){ return (N[c].lb - N[a].lb); });
  kids.slice(0, 5).forEach(function(k){ steps.push(nodeStep(k)); });
  if (objs.length) {
    var deep = objs.slice().sort(function(a, c){ return O[c].tier - O[a].tier || O[c].root - O[a].root; })[0];
    var opn = objs.filter(function(o){ return O[o].status !== 'resolved'; });
    steps.push({focus:objs.slice(), h:{5:'The maths underneath', 12:'Foundations', 15:'Foundations · ' + objs.length + ' objects', 21:'objects · ' + objs.length},
      t:{5:'Each stack is one piece of maths. A taller stack was checked more carefully. ' + (opn.length ? opn.length + ' still need work.' : ''),
         12:'Each tile is a piece of maths the claims rest on. ' + tc[4] + ' are backed by a simulation, ' + tc[3] + ' by a check script, ' + (tc[1] + tc[2]) + ' by a saved sum, and ' + tc[0] + ' are only mapped so far.',
         15:'Tier counts T0..T4 = ' + tc.join(' / ') + '. ' + opn.length + ' open or blocked. Click any tile for its gaps, papers and record.',
         21:'T0..T4 = ' + tc.join('/') + '; open or blocked: ' + (opn.join(', ') || 'none') + '.'}});
    steps.push(objStep(deep));
    if (opn.length) steps.push(objStep(opn[0]));
  }
  steps.push({focus:[], h:{5:'That’s the tour', 12:'End of the tour', 15:'End', 21:'End'},
    t:{5:'Tap any box to read more, or pick another part of the puzzle at the top.', 12:'Click any claim, quote or tile to read more. Pick another branch at the top, or follow one argument step by step in the field notebook.',
       15:'Pick another branch at the top; every claim, quote, object and person has a deep link. The field notebook follows any argument from quote to verdict.', 21:'Deep links: #<node>, #M-nnn, #AR-xxxxxx, #P-<key>; same ids in notebook.html and tree.html.'}});
  return steps;
}
function nodeStep(id){ var n = N[id], vv = n.v.map(function(w, i){ return vinfo(w).txt + (n.vq && n.vq[i] ? ' ' + n.vq[i] : ''); }).join(' / ');
  return {focus:[id], node:id, h:{5:headline(id, 80), 12:sideShort(n.s) + ': ' + headline(id, 90), 15:id + ' · ' + cut(n.t, 90), 21:id + ' · ' + cut(n.t, 120)},
    t:null}; }
function objStep(id){ return {focus:[id], h:{5:headline(id, 80), 12:headline(id, 90), 15:id + ' · ' + cut(O[id].st, 90), 21:id + ' · T' + O[id].tier + ' R' + O[id].root}, t:null}; }
function stepText(s){ if (s.t) return esc(L(s.t)); var id = s.focus[0];
  if (N[id]) { var vv = N[id].v.map(function(w, i){ return L(VQ[i]) + ' ' + vinfo(w).txt + (N[id].vq && N[id].vq[i] ? ' ' + N[id].vq[i] : ''); }).join(' · ');
    return esc(cut(expl(id), LV === 21 ? 700 : 420)) + pendTag(id) + '<br><small style="opacity:.8">' + esc(vv) + '</small>'; }
  return esc(cut(expl(id), LV === 21 ? 700 : 420)) + pendTag(id); }
function showStep(i){
  if (!TOUR.length) return; i = Math.max(0, Math.min(TOUR.length - 1, i)); tourAt = i; var s = TOUR[i]; sel = null; hlq = null; panel.classList.remove('on');
  focusSet = s.focus.length ? s.focus.reduce(function(m, id){ m[id] = 1; return m; }, {}) : null; applyFocus();
  tourEl.innerHTML = '<div class="st">' + (LV === 5 ? 'Step ' : 'Tour · ') + (i + 1) + ' / ' + TOUR.length + '</div><h2>' + esc(L(s.h)) + '</h2><p>' + stepText(s) + '</p>' +
    '<div class="nav"><div class="dots">' + TOUR.map(function(_, k){ return '<i class="' + (k === i ? 'on' : '') + '"></i>'; }).join('') + '</div><button data-t="x">' + (LV === 5 ? 'Stop' : 'End tour') + '</button>' +
    (i ? '<button data-t="p">← Back</button>' : '') + (i < TOUR.length - 1 ? '<button class="pri" data-t="n">Next →</button>' : '<button class="pri" data-t="x">Done</button>') + '</div>';
  tourEl.classList.add('on');
  var fn = s.focus, x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  if (narrow) { var f0 = fn[0] && box[fn[0]]; vp.scrollTop = f0 ? Math.max(0, f0.y - 12) : 0; return; }
  fn.forEach(function(id){ var b = box[id]; if (!b) return; x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y); x1 = Math.max(x1, b.x + b.w); y1 = Math.max(y1, b.y + b.h); });
  fn.forEach(function(id){ if (!N[id]) return; world.querySelectorAll('.bub[data-for="' + id + '"]').forEach(function(b){ x0 = Math.min(x0, b.offsetLeft); x1 = Math.max(x1, b.offsetLeft + b.offsetWidth); y1 = Math.max(y1, Math.min(b.offsetTop + b.offsetHeight, y0 + 520)); }); });
  if (!fn.length || x0 > x1) { x0 = bounds[0]; y0 = bounds[1]; x1 = bounds[2]; y1 = Math.min(bounds[3], bounds[1] + 900); }
  var r = vp.getBoundingClientRect(), th = tourEl.offsetHeight + 30;
  var k = Math.min(1.1, Math.max(0.3, Math.min((r.width - 60) / (x1 - x0), (r.height - th - 40) / (y1 - y0))));
  pz.v.k = k; pz.v.x = (r.width - (x1 - x0) * k) / 2 - x0 * k; pz.v.y = Math.max(20 - y0 * k, (r.height - th - (y1 - y0) * k) / 2 - y0 * k);
  world.style.transition = QS.shot ? '' : 'transform .6s cubic-bezier(.2,.7,.2,1)'; world.style.transform = 'translate(' + pz.v.x + 'px,' + pz.v.y + 'px) scale(' + k + ')'; setTimeout(function(){ world.style.transition = ''; }, 620);
}
function endTour(){ if (tourAt < 0) return; tourAt = -1; focusSet = null; tourEl.classList.remove('on'); applyFocus(); }
tourEl.addEventListener('click', function(e){ var b = e.target.closest('[data-t]'); if (!b) return; var t = b.dataset.t; if (t === 'n') showStep(tourAt + 1); else if (t === 'p') showStep(tourAt - 1); else endTour(); });
document.addEventListener('keydown', function(e){ if (tourAt < 0) return; if (e.key === 'ArrowRight' && tourAt < TOUR.length - 1) showStep(tourAt + 1); else if (e.key === 'ArrowLeft' && tourAt > 0) showStep(tourAt - 1); else if (e.key === 'Escape') endTour(); });
document.getElementById('go').onclick = function(){ showPeople(false); closePanel(); clearHash(); showStep(0); };
levelSwitch(document.getElementById('lvsw')); themeToggle(document.getElementById('theme'));
searchBox(document.getElementById('q'), document.getElementById('res'));
onLevel(function(){ brsel(); render(); if (peopleEl.classList.contains('on')) peopleEl.innerHTML = peopleHTML(); if (tourAt >= 0) showStep(tourAt); });
startRouting(go);
if (QS.branch && BR[QS.branch]) cur = QS.branch;
setLevel(LV); brsel(); home();
var h0 = decodeURIComponent(location.hash.slice(1)); if (h0) go(h0);
if (QS.people) showPeople(true);
if (QS.tour) showStep(+QS.tour - 1);
var rt = null; window.addEventListener('resize', function(){ clearTimeout(rt); rt = setTimeout(function(){ render(); if (tourAt >= 0) showStep(tourAt); else if (sel && box[sel]) reveal(sel); else home(); }, 150); });
})();
"""


def page(title, desc, css, body, js, data, srcs, gen_note):
    return (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
        "<meta name=\"color-scheme\" content=\"light dark\">\n"
        f"<title>{title} - evo-sim audit</title>\n"
        f"<meta name=\"description\" content=\"{desc}\">\n"
        "<!-- GENERATED by research/tools/math_map_v2.py from " + ", ".join(f"{k}@{v}" for k, v in srcs.items())
        + f". {gen_note} Do not edit by hand. -->\n"
        f"<style>{CSS_BASE}{css}</style></head><body>\n{body}\n"
        f"<script id=\"data\" type=\"application/json\">{data}</script>\n"
        "<script>" + JS_CORE + js + "</script>\n</body></html>\n"
    )


def render(nodes, objects, args, people, eli, branches, meta, srcs):
    data = json.dumps({"nodes": nodes, "objects": objects, "args": args, "people": people, "eli": eli,
                       "branches": branches, "meta": meta}, separators=(",", ":"), default=str, ensure_ascii=False)
    data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    note = (f"ELI text: {meta['eli_objects']}/{len(objects)} objects, {meta['eli_nodes']}/{len(nodes)} nodes"
            + ("" if meta["eli_nodes_file"] else " (eli-nodes.yaml absent: node text falls back to the record)") + ".")
    nb = page("Math map: field notebook", "Field-notebook map of the math tree: claims, replies and math objects by branch, with a reading-level switch and a view that follows any argument from quote to verdict.",
              CSS_NB, BODY_NB, JS_NB, data, srcs, note)
    lg = page("Math map: debate ledger", "Debate-ledger map of the math tree: Day and allies on the left, critics on the right, claims with recorded verdicts in the centre, math objects underneath, with a reading-level switch and a guided tour.",
              CSS_LG, BODY_LG, JS_LG, data, srcs, note)
    return nb, lg


def check(text, name, nodes, objects, args, people, eli):
    """Re-read one written page: embedded JSON loads, counts equal the files of record, every id resolves."""
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', text, re.S)
    d = json.loads(m.group(1))
    hier = yaml.safe_load((ROOT / "docs/research/hierarchy.yaml").read_text())["nodes"]
    objs = yaml.safe_load((MATH / "objects.yaml").read_text())["objects"]
    raw = yaml.safe_load((MATH / "arguments.yaml").read_text())["arguments"]
    ppl = yaml.safe_load((MATH / "people.yaml").read_text())["people"]
    assert len(d["nodes"]) == len(hier) == len(nodes), (name, "nodes")
    assert len(d["objects"]) == len(objs) == len(objects), (name, "objects")
    assert len(d["args"]) == len(raw) == len(args), (name, "args")
    assert len(d["people"]) == len(ppl), (name, "people")
    nids = {n["id"] for n in d["nodes"]}
    oids = {o["id"] for o in d["objects"]}
    aids = {a[0] for a in d["args"]}
    pids = {"P-" + k for k in d["people"]}
    spaces = [nids, oids, aids, pids]
    for i in range(4):
        for j in range(i + 1, 4):
            assert not (spaces[i] & spaces[j]), (name, "deep-link id collision", sorted(spaces[i] & spaces[j])[:5])
    bad = [(o["id"], u) for o in d["objects"] for u in o["ub"] if u not in nids]
    badp = [(n["id"], n["p"]) for n in d["nodes"] if n["id"] != "ROOT" and n["p"] not in nids]
    bada = [a[0] for a in d["args"] if any(x not in oids for x in a[7]) or any(x not in nids for x in a[8])]
    badper = [a[0] for a in d["args"] if a[9] not in d["people"]]
    bade = [k for k in d["eli"] if k not in nids and k not in oids]
    drawn_nodes = [i for b in d["branches"] for i in b["order"]]
    drawn_objs = [i for b in d["branches"] for i in b.get("objs", [])] + [o["id"] for o in d["objects"] if o["ub"]]
    assert sorted(drawn_nodes) == sorted(nids), (name, "branch navigator does not cover every node once")
    assert sorted(drawn_objs) == sorted(oids), (name, "objects not all reachable")
    assert not (bad or badp or bada or badper or bade), (name, bad[:5], badp[:5], bada[:5], badper[:5], bade[:5])
    yd = (yaml.safe_load((MATH / "described.yaml").read_text(encoding="utf-8")) or {}).get("described") or []
    assert sum(len(p.get("d") or []) for p in d["people"].values()) == len(yd), (name, "described entries differ from described.yaml")
    pc = sum(p["c"] for p in d["people"].values())
    assert pc == len(raw), (name, "person counts do not sum to the argument count")
    code = text.replace(m.group(1), "").replace("http://www.w3.org/2000/svg", "")
    for bad_pat in ("http://", "https://", "src=", "@import", "url(", "<link", "fetch(", "XMLHttpRequest", "import(", "//cdn"):
        assert bad_pat not in code, (name, "external reference: " + bad_pat)
    size = len(text.encode())
    assert size < 3_000_000, (name, "page over 3 MB", size)
    js = re.findall(r"<script>(.*?)</script>", text, re.S)
    node_ok = "node not found"
    try:
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "page.js"
            f.write_text("\n".join(js), encoding="utf-8")
            r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True, timeout=30)
            assert r.returncode == 0, (name, "node --check failed", r.stderr[:500])
            node_ok = "node --check ok"
    except FileNotFoundError:
        pass
    neli = sum(1 for k in d["eli"] if k in nids)
    oeli = sum(1 for k in d["eli"] if k in oids)
    return (f"{name}: {size / 1e6:.2f} MB; nodes {len(nids)}, objects {len(oids)}, arguments {len(aids)}, people {len(pids)}; "
            f"branches {len(d['branches'])}; ELI text nodes {neli}/{len(nids)}, objects {oeli}/{len(oids)}; ids resolve; {node_ok}")


def main(argv):
    nodes, objects, args, people, eli, branches, meta = collect_all()
    srcs = {"hierarchy": sha8(ROOT / "docs/research/hierarchy.yaml"), "objects": sha8(MATH / "objects.yaml"),
            "arguments": sha8(MATH / "arguments.yaml"), "people": sha8(MATH / "people.yaml"),
            "described": sha8(MATH / "described.yaml"), "eli-objects": sha8(MATH / "eli-objects.yaml"), "eli-nodes": sha8(MATH / "eli-nodes.yaml")}
    nb, lg = render(nodes, objects, args, people, eli, branches, meta, srcs)
    OUT_NB.write_text(nb, encoding="utf-8")
    OUT_LG.write_text(lg, encoding="utf-8")
    for p, t in ((OUT_NB, nb), (OUT_LG, lg)):
        print(f"wrote {p.relative_to(ROOT)}: {len(t.encode()) / 1e6:.2f} MB")
    print(f"{len(nodes)} nodes, {len(objects)} objects, {len(args)} arguments, {len(people)} people, {len(branches)} branches; "
          f"ELI text for {meta['eli_objects']} objects and {meta['eli_nodes']} nodes"
          + ("" if meta["eli_nodes_file"] else " (eli-nodes.yaml absent)"))
    if "--check" in argv:
        print("check ok: " + check(OUT_NB.read_text(encoding="utf-8"), "notebook", nodes, objects, args, people, eli))
        print("check ok: " + check(OUT_LG.read_text(encoding="utf-8"), "ledger", nodes, objects, args, people, eli))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
