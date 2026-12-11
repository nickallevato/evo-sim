"""Interactive map of the math tree: hierarchy nodes with math objects hung under them (D-46).

Usage (repo root):
  research/.venv/bin/python -I research/tools/math_tree_html.py            # write docs/research/math/tree.html
  research/.venv/bin/python -I research/tools/math_tree_html.py --check    # also re-read the page and verify its embedded data

Read-only over the files of record; writes ONE file, docs/research/math/tree.html: self-contained, no CDN,
no external script, font or network call (the repo is public and the page is served by GitHub Pages).
Data: docs/research/hierarchy.yaml (nodes), docs/research/math/objects.yaml (objects),
docs/research/math/arguments.yaml (arguments, listed in the click panel, never drawn as nodes),
and research/tools/math_trace.build() for tiers T0-T4, rooting R0-R3, gaps and required level
(not recomputed here). Colours encode recorded fields only (verdict words, tier, rooting); no field
encodes a side. Deterministic: no timestamps, same inputs give the same bytes.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import math_trace  # noqa: E402  (trusted repo module; -I removes the script dir from sys.path)

ROOT = Path(__file__).resolve().parents[2]
MATH = ROOT / "docs/research/math"
OUT = MATH / "tree.html"
QUOTE_MAX = 300


def trunc(s, n=QUOTE_MAX):
    s = str(s or "")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def sha8(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:8]


def collect():
    hier = yaml.safe_load((ROOT / "docs/research/hierarchy.yaml").read_text())["nodes"]
    objs = yaml.safe_load((MATH / "objects.yaml").read_text())["objects"]
    args = yaml.safe_load((MATH / "arguments.yaml").read_text())["arguments"]
    orows, nrows, _prow, r4, _orph, _unl = math_trace.build()
    nrow = {r["id"]: r for r in nrows}
    nids = {n["id"] for n in hier}
    oids = {o["id"] for o in objs}

    nodes = []
    for n in hier:
        r = nrow[n["id"]]
        nodes.append({
            "id": n["id"], "t": n["title"], "s": n["side"], "b": n["branch"], "p": n["parent"],
            "lb": bool(n.get("load_bearing")), "src": n.get("sourcing"), "st": n.get("status"),
            "v": [n["verdicts"].get("internal"), n["verdicts"].get("fidelity"), n["verdicts"].get("external")],
            # ruled scopes only (no `none:` entry, nothing on pending/n/a), and the qualifier each
            # scoped value is shown with, '(scoped, leaning ..., ... certainty)' (EVO-83 MAJOR-7, EVO-74 MAJOR-2)
            "vs": r["vs"] or None,
            "vq": [(str(r["v"][k] or "").split(" ", 1) + [""])[1] for k in ("internal", "fidelity", "external")],
            "cf": n.get("claim_file"),
            "ed": [[e["type"], e["target"]] for e in n.get("edges") or []],
            "tier": r["tier"], "ot": r["obj_tier"], "ct": r["claim_tier"], "r4": r["r4"], "oo": r["open_objs"],
        })

    objects = []
    for o in objs:
        r = orows[o["id"]]
        lit = o.get("literature") or {}
        rec = MATH / f"records/{o['id']}.py"
        objects.append({
            "id": o["id"], "k": o["kind"], "st": o["statement"], "pos": o.get("positions") or {},
            "res": o["resolution"], "status": o["status"], "rb": o.get("resolved_by"),
            "bo": o.get("blocked_on") or "", "ub": o.get("used_by") or [],
            "var": o.get("variables") or [], "varm": o.get("variables_missing") or [],
            "lit": {k: lit[k] for k in ("math", "experiment", "related", "reproduces", "search", "candidates") if lit.get(k)},
            "ev": r["evidence"], "evr": o.get("evidence_rejected") or {}, "req": r["required"],
            "tier": r["tier"], "root": r["rooting"], "gaps": r["gaps"], "near": r.get("near", []),
            "pap": [[k, k in r["papers_held"]] for k in r["papers"]],
            "rec": f"records/{o['id']}.py" if rec.exists() else "", "vo": o.get("variant_of"),
            "src": o.get("sources") or [], "nc": o.get("new_claim") or "", "fam": o.get("family"),
        })

    arglist = []
    for a in args:
        arglist.append([a["id"], a["speaker"], a["side"], a["rh"], trunc(a["quote"]), a["source"], a["locator"],
                        [x for x in a["objects"] if x in oids], [x for x in a["nodes"] if x in nids]])
    import arg_map  # alias registry: old #AR-id deep links redirect to the current id
    live = {a["id"] for a in args}
    aliases = {}
    for old in arg_map.load_aliases():
        new, _ = arg_map.canon(old)
        if new in live and new != old:
            aliases[old] = new
    return nodes, objects, arglist, dict(
        aliases=aliases,
        unresolved_arg_nodes=sorted({x for a in args for x in a["nodes"] if x not in nids}),
        n_args=len(args), r4=len(r4))


# ---------------------------------------------------------------- page template
CSS = r"""
:root{color-scheme:light dark;--bg:#fafaf8;--fg:#1d2127;--mut:#5b6470;--line:#b8bec7;--card:#ffffff;--bd:#d3d8de;--acc:#1f5fa8;--hl:#e7a600;
--nfill:#ffffff;--nstroke:#7c8693;--lbstroke:#1d2127;
--t0:#edf0f4;--t1:#cfe0f3;--t2:#93bde6;--t3:#4d8fd0;--t4:#1d5aa0;--t0f:#1d2127;--t1f:#1d2127;--t2f:#10243b;--t3f:#ffffff;--t4f:#ffffff;
--pos:#1b8a6b;--neg:#c2410c;--mid:#8a5cc2;--non:#9aa3ae;--ok:#1b8a6b;--gap:#c2410c}
@media (prefers-color-scheme:dark){:root{--bg:#14171b;--fg:#e4e8ed;--mut:#9aa4b0;--line:#4a525c;--card:#1d2228;--bd:#363d46;--acc:#79b4f2;--hl:#f2b93b;
--nfill:#1d2228;--nstroke:#7c8693;--lbstroke:#e4e8ed;
--t0:#2a3038;--t1:#31475f;--t2:#3f6c9b;--t3:#6aa3dc;--t4:#a8cdf3;--t0f:#e4e8ed;--t1f:#e4e8ed;--t2f:#ffffff;--t3f:#0d1b2b;--t4f:#0d1b2b;
--pos:#3fc79f;--neg:#f08a55;--mid:#b794e6;--non:#6b7480;--ok:#3fc79f;--gap:#f08a55}}
*{box-sizing:border-box}html,body{height:100%;margin:0}
body{font:14px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--fg);display:flex;flex-direction:column;overflow:hidden}
header{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;padding:6px 10px;border-bottom:1px solid var(--bd);background:var(--card)}
header h1{font-size:15px;margin:0 6px 0 0;white-space:nowrap}
button,select,input[type=search]{font:inherit;color:inherit;background:var(--card);border:1px solid var(--bd);border-radius:5px;padding:3px 8px}
button{cursor:pointer}button:hover{border-color:var(--acc)}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--acc);outline-offset:1px}
#q{width:210px;max-width:46vw}
#filters{display:none;flex-wrap:wrap;gap:6px 14px;align-items:center;padding:6px 10px;border-bottom:1px solid var(--bd);background:var(--card);font-size:13px}
#filters.on{display:flex}#filters fieldset{border:0;margin:0;padding:0;display:flex;gap:6px;align-items:center}#filters legend{float:left;margin-right:4px;color:var(--mut)}
#counts{color:var(--mut);font-size:12px;margin-left:auto}
#main{flex:1;display:flex;min-height:0;position:relative}
#cv{flex:1;min-width:0;position:relative;background:var(--bg)}
svg{width:100%;height:100%;display:block;touch-action:none;cursor:grab;user-select:none}svg.drag{cursor:grabbing}
#panel{width:400px;max-width:46vw;border-left:1px solid var(--bd);background:var(--card);overflow:auto;padding:10px 12px;display:none}
#panel.on{display:block}
#panel h2{font-size:15px;margin:0 0 2px}#panel h3{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);margin:12px 0 3px}
#panel .x{float:right}#panel p{margin:3px 0}#panel code{font-size:12px;word-break:break-all}
#panel table{border-collapse:collapse;font-size:13px;width:100%}#panel td{padding:1px 6px 1px 0;vertical-align:top}#panel td:first-child{color:var(--mut);white-space:nowrap}
a.lk{color:var(--acc);cursor:pointer;text-decoration:underline;text-decoration-thickness:1px}
.chip{display:inline-block;border:1px solid var(--bd);border-radius:10px;padding:0 7px;font-size:12px;margin:1px 2px 1px 0}
.ar{border-top:1px solid var(--bd);padding:4px 0;font-size:12.5px}.ar q{display:block;color:var(--fg);quotes:none}.ar small{color:var(--mut)}
.vb{display:inline-block;min-width:1.6em;text-align:center;border-radius:4px;padding:0 5px;color:#fff;font-size:12px}
.vb.pos{background:var(--pos)}.vb.neg{background:var(--neg)}.vb.mid{background:var(--mid)}.vb.non{background:var(--non)}
#res{position:absolute;left:0;top:0;z-index:5;max-height:50vh;overflow:auto;background:var(--card);border:1px solid var(--bd);border-radius:6px;display:none;width:min(420px,92vw);font-size:13px}
#res div{padding:3px 8px;cursor:pointer;border-bottom:1px solid var(--bd)}#res div:hover,#res div.cur{background:var(--t1)}
#leg{position:absolute;left:8px;bottom:8px;background:var(--card);border:1px solid var(--bd);border-radius:6px;padding:6px 10px;font-size:12px;max-width:min(430px,92%);max-height:70%;overflow:auto;display:none}
#leg.on{display:block}#leg h4{margin:6px 0 2px;font-size:12px;color:var(--mut)}#leg .row{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center}
.sw{display:inline-block;width:16px;height:12px;border-radius:6px;border:1px solid var(--nstroke);vertical-align:-2px;margin-right:3px}
.t0{fill:var(--t0)}.t1{fill:var(--t1)}.t2{fill:var(--t2)}.t3{fill:var(--t3)}.t4{fill:var(--t4)}
.ob text.f0{fill:var(--t0f)}.ob text.f1{fill:var(--t1f)}.ob text.f2{fill:var(--t2f)}.ob text.f3{fill:var(--t3f)}.ob text.f4{fill:var(--t4f)}
.sw.t0{background:var(--t0)}.sw.t1{background:var(--t1)}.sw.t2{background:var(--t2)}.sw.t3{background:var(--t3)}.sw.t4{background:var(--t4)}
.nd rect.b{fill:var(--nfill);stroke:var(--nstroke);stroke-width:1}.nd.lb rect.b{stroke:var(--lbstroke);stroke-width:2.4}
.ob rect.b{stroke:var(--nstroke);stroke-width:1}
.nd text,.ob text{font-size:11.5px;fill:var(--fg);pointer-events:none}.nd text.id{font-weight:700}.ob text.id{font-weight:700}
.ob text.mt{font-size:10.5px}
.ed{fill:none;stroke:var(--line);stroke-width:1.3}.ed.x{stroke-dasharray:4 3;opacity:.28;stroke-width:1}.ed.hi{stroke:var(--acc);opacity:1;stroke-width:2}
.dim{opacity:.16}.faint{opacity:.55}
.sel rect.b{stroke:var(--acc)!important;stroke-width:3!important}.mt-hit rect.b{stroke:var(--hl)!important;stroke-width:3!important}
.chev{cursor:pointer}.chev circle{fill:var(--card);stroke:var(--nstroke)}.chev text{font-size:11px;text-anchor:middle;fill:var(--fg)}
.vg{font-size:8px;text-anchor:middle;fill:#fff;font-weight:700}.vc.pos{fill:var(--pos)}.vc.neg{fill:var(--neg)}.vc.mid{fill:var(--mid)}.vc.non{fill:var(--non)}
.ok{fill:var(--ok)!important;font-weight:700}.gp{fill:var(--gap)!important;font-weight:700}
.pip{fill:none;stroke:currentColor;stroke-width:1}.pip.f{fill:currentColor}
@media (max-width:760px){#panel{position:absolute;left:0;right:0;bottom:0;top:auto;width:auto;max-width:none;height:52%;border-left:0;border-top:2px solid var(--bd);z-index:6}
#q{width:140px}header h1{font-size:13px}}
noscript{padding:20px}
"""

JS = r"""
(function(){
'use strict';
var D=JSON.parse(document.getElementById('data').textContent);
var NODES=D.nodes,OBJS=D.objects,ARGS=D.args;
var NW=304,NH=26,CW=356,RH=32,SVGNS='http://www.w3.org/2000/svg';
var byId={},kids={},parentOf={},kind={},arg={},argsFor={};
NODES.forEach(function(n){byId[n.id]=n;kind[n.id]='n'});
OBJS.forEach(function(o){byId[o.id]=o;kind[o.id]='o'});
var UN={id:'UNLINKED',t:'Math objects not attached to a hierarchy node (used_by is empty)',virt:true,p:'ROOT',v:[],ed:[],b:'-',s:'-',lb:false,tier:0,r4:[],oo:[]};
byId.UNLINKED=UN;kind.UNLINKED='n';
function addKid(p,c){(kids[p]=kids[p]||[]).push(c);parentOf[c]=p}
NODES.forEach(function(n){if(n.id!=='ROOT')addKid(n.p,n.id)});
var hasUn=false;
OBJS.forEach(function(o){if(!o.ub.length){hasUn=true}});
if(hasUn)addKid('ROOT','UNLINKED');
OBJS.forEach(function(o){addKid(o.ub.length?o.ub[0]:'UNLINKED',o.id)});
var objBranches={};
OBJS.forEach(function(o){var s={};o.ub.forEach(function(u){if(byId[u])s[byId[u].b]=1});objBranches[o.id]=s});
var nodeObjs={};OBJS.forEach(function(o){o.ub.forEach(function(u){(nodeObjs[u]=nodeObjs[u]||[]).push(o.id)})});
ARGS.forEach(function(a){arg[a[0]]=a;a[7].forEach(function(x){(argsFor[x]=argsFor[x]||[]).push(a)});a[8].forEach(function(x){(argsFor[x]=argsFor[x]||[]).push(a)})});
var depth={};(function d(id,k){depth[id]=k;(kids[id]||[]).forEach(function(c){d(c,k+1)})})('ROOT',0);
function descCount(id){var c=0;(kids[id]||[]).forEach(function(k){c+=1+descCount(k)});return c}
var dcache={};function dc(id){return dcache[id]===undefined?(dcache[id]=descCount(id)):dcache[id]}

var collapsed={};
function defaultCollapse(){collapsed={};Object.keys(kids).forEach(function(id){if(depth[id]>=1&&kids[id].length)collapsed[id]=1})}
defaultCollapse();

var F={tier:{},root:{},gap:'',branch:'',lb:false,prune:true,cross:true};
var matchSet=null,hitSet={},sel=null,view={x:20,y:20,k:1};
var VG={internal:{holds:['✓','pos'],'arithmetic-error':['✗','neg'],'non-sequitur':['✗','neg'],pending:['·','non'],'n/a':['–','non']},
fidelity:{accurate:['✓','pos'],partial:['≈','mid'],misread:['✗','neg'],unverifiable:['?','non'],pending:['·','non'],'n/a':['–','non']},
external:{supported:['✓','pos'],contested:['≈','mid'],contradicted:['✗','neg'],untestable:['?','non'],pending:['·','non'],'n/a':['–','non']}};
var VK=['internal','fidelity','external'];
function vg(i,w){return (VG[VK[i]]||{})[w]||['?','non']}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function S(x){if(typeof x==='string')return x;if(x&&typeof x==='object'&&!Array.isArray(x))return Object.keys(x).map(function(k){return k+': '+S(x[k])}).join(' | ');return JSON.stringify(x)}
function cut(s,n){s=String(s||'').replace(/\s+/g,' ');return s.length>n?s.slice(0,n-1)+'…':s}

/* ---------- layout ---------- */
var pos={},vis={},shown=[];
function visibleSet(){
  if(!matchSet||!F.prune)return null;
  var keep={};Object.keys(matchSet).forEach(function(id){var x=id;while(x){keep[x]=1;x=parentOf[x]}});return keep;
}
function layout(){
  pos={};shown=[];var row=0,keep=visibleSet();
  function go(id,dep){
    var ks=(kids[id]||[]).filter(function(c){return !keep||keep[c]});
    var open=ks.length&&(keep?true:!collapsed[id]);
    var y;
    if(open){var ys=ks.map(function(c){return go(c,dep+1)});y=(ys[0]+ys[ys.length-1])/2}
    else{y=row*RH;row++}
    pos[id]={x:dep*CW,y:y,open:open,nk:ks.length};shown.push(id);return y;
  }
  go('ROOT',0);
}
/* ---------- render ---------- */
var svg=document.getElementById('svg'),gE,gN;
function el(n,a,p){var e=document.createElementNS(SVGNS,n);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function setup(){
  var g=el('g',{id:'vp'},svg);gE=el('g',{},g);gN=el('g',{},g);
}
function edgePath(x1,y1,x2,y2){var dx=Math.max(30,Math.abs(x2-x1)/2);return 'M'+x1+','+y1+'C'+(x1+dx)+','+y1+' '+(x2-dx)+','+y2+' '+x2+','+y2}
function nodeG(id){
  var n=byId[id],p=pos[id],g=el('g',{'class':'nd'+(n.lb?' lb':''),'data-id':id,transform:'translate('+p.x+','+(p.y-NH/2)+')'});
  var t=document.createElementNS(SVGNS,'title');t.textContent=id+(n.virt?'':'  ['+n.s+']')+'\n'+n.t+(n.lb?'\n(load-bearing)':'');g.appendChild(t);
  el('rect',{'class':'b',width:NW,height:NH,rx:4},g);
  var x0=6;
  if(kids[id]&&kids[id].length){
    var c=el('g',{'class':'chev','data-act':'tog','data-id':id,transform:'translate(14,'+NH/2+')'},g);
    el('circle',{r:8,cx:0,cy:0},c);var tt=el('text',{y:4},c);tt.textContent=p.open?'−':'+';x0=28;
  }
  var lab=el('text',{'class':'id',x:x0,y:17},g);lab.textContent=(n.lb?'★ ':'')+id;
  var w=(n.lb?13:0)+id.length*8.1+7;
  var tx=el('text',{x:x0+w,y:17},g);tx.textContent=cut(n.t,Math.max(8,Math.floor((NW-x0-w-(n.virt?8:86))/6.1)));
  if(!n.virt){
    for(var i=0;i<3;i++){var q=vg(i,n.v[i]);
      var cx=NW-54+i*16+8;el('circle',{'class':'vc '+q[1],cx:cx,cy:NH/2,r:6.5},g);
      var gl=el('text',{'class':'vg',x:cx,y:NH/2+3},g);gl.textContent=q[0];}
    var tr=el('text',{x:NW-58,y:17,'text-anchor':'end'},g);tr.setAttribute('style','font-size:9.5px;fill:var(--mut)');tr.textContent='T'+n.tier;
  }
  if(!p.open&&kids[id]&&kids[id].length){
    var bd=el('text',{x:NW+4,y:17},g);bd.setAttribute('style','font-size:10.5px;fill:var(--mut)');bd.textContent='+'+dc(id);
  }
  return g;
}
function objG(id){
  var o=byId[id],p=pos[id],g=el('g',{'class':'ob','data-id':id,transform:'translate('+p.x+','+(p.y-NH/2)+')'});
  var t=document.createElementNS(SVGNS,'title');t.textContent=id+'  ['+o.k+', '+o.status+', T'+o.tier+', R'+o.root+', required '+o.req+']\n'+o.st+(o.gaps.length?'\ngaps: '+o.gaps.join(', '):'\nmeets required level');g.appendChild(t);
  el('rect',{'class':'b t'+o.tier,width:NW,height:NH,rx:13},g);
  var l=el('text',{'class':'id f'+o.tier,x:10,y:17},g);l.textContent=id;
  var tx=el('text',{'class':'f'+o.tier,x:10+id.length*8.1+7,y:17},g);tx.textContent=cut(o.st,Math.floor((NW-10-id.length*8.1-7-112)/6));
  var mt=el('text',{'class':'mt f'+o.tier,x:NW-106,y:17},g);mt.textContent='T'+o.tier+' R'+o.root;
  var cx=NW-56;
  var pc=o.tier>=3?'var(--t'+o.tier+'f)':'var(--fg)';
  for(var i=0;i<3;i++){el('circle',{'class':'pip'+(o.root>i?' f':''),cx:cx+i*8,cy:NH/2,r:2.8,style:'color:'+pc},g)}
  el('circle',{cx:NW-14,cy:NH/2,r:9,style:'fill:var(--card);stroke:var(--nstroke);stroke-width:.8'},g);
  var ok=el('text',{'class':o.gaps.length?'gp':'ok',x:NW-14,y:17,'text-anchor':'middle'},g);
  ok.textContent=o.gaps.length?'!'+o.gaps.length:(o.req==='none'?'–':'✓');
  if(o.ub.length>1){var b=el('text',{x:NW+4,y:17},g);b.setAttribute('style','font-size:10px;fill:var(--mut)');b.textContent='×'+o.ub.length}
  return g;
}
function render(){
  gE.textContent='';gN.textContent='';
  var shownSet={};shown.forEach(function(i){shownSet[i]=1});
  var selEdges={};
  shown.forEach(function(id){
    if(id==='ROOT')return;var pp=parentOf[id];if(!pos[pp]||!shownSet[pp])return;
    var a=pos[pp],b=pos[id];
    var e=el('path',{'class':'ed','d':edgePath(a.x+NW,a.y,b.x,b.y),'data-e':pp+'>'+id},gE);
  });
  if(F.cross||sel){OBJS.forEach(function(o){
    if(!shownSet[o.id])return;var b=pos[o.id];
    o.ub.forEach(function(u,i){
      if(i===0||!shownSet[u])return;
      var isSel=sel&&(sel===o.id||sel===u);if(!F.cross&&!isSel)return;
      var a=pos[u];el('path',{'class':'ed x'+(isSel?' hi':''),d:edgePath(a.x+NW,a.y,b.x,b.y)},gE);
    });
  })}
  shown.forEach(function(id){
    var g=kind[id]==='n'?nodeG(id):objG(id);
    var cls=g.getAttribute('class');
    if(sel===id)cls+=' sel';
    if(hitSet[id])cls+=' mt-hit';
    if(matchSet&&!matchSet[id]){cls+=F.prune?' faint':' dim'}
    g.setAttribute('class',cls);gN.appendChild(g);
  });
  if(sel){var pp=parentOf[sel];gE.querySelectorAll('path').forEach(function(p){var e=p.getAttribute('data-e');if(e&&(e.split('>')[1]===sel||e.split('>')[0]===sel))p.setAttribute('class','ed hi')})}
  applyView();stats();
}
function applyView(){document.getElementById('vp').setAttribute('transform','translate('+view.x+','+view.y+') scale('+view.k+')')}
function stats(){
  var nn=0,no=0;shown.forEach(function(i){if(kind[i]==='n'&&!byId[i].virt)nn++;else if(kind[i]==='o')no++});
  document.getElementById('counts').textContent='drawn '+nn+'/'+NODES.length+' nodes, '+no+'/'+OBJS.length+' objects ('+ARGS.length+' arguments in panels)'+(matchSet?'; '+Object.keys(matchSet).length+' match':'');
}
/* ---------- view ---------- */
function box(){var r=svg.getBoundingClientRect();return {w:r.width,h:r.height}}
function fit(){
  if(!shown.length)return;var x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  shown.forEach(function(i){var p=pos[i];x0=Math.min(x0,p.x);x1=Math.max(x1,p.x+NW+30);y0=Math.min(y0,p.y-NH);y1=Math.max(y1,p.y+NH)});
  var b=box(),pad=24,k=Math.min((b.w-2*pad)/(x1-x0),(b.h-2*pad)/(y1-y0),1.6);k=Math.max(k,0.03);
  view.k=k;view.x=pad-x0*k+(b.w-2*pad-(x1-x0)*k)/2;view.y=pad-y0*k+(b.h-2*pad-(y1-y0)*k)/2;applyView();
}
function fitIds(ids){
  ids=ids.filter(function(i){return pos[i]});if(!ids.length)return;
  var x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  ids.forEach(function(i){var p=pos[i];x0=Math.min(x0,p.x);x1=Math.max(x1,p.x+NW+30);y0=Math.min(y0,p.y-NH);y1=Math.max(y1,p.y+NH)});
  var b=box(),pad=30,k=Math.min((b.w-2*pad)/(x1-x0),(b.h-2*pad)/(y1-y0),1.1);k=Math.max(k,0.3);
  view.k=k;view.x=b.w/2-((x0+x1)/2)*k;view.y=b.h/2-((y0+y1)/2)*k;applyView();
}
function zoomAt(f,cx,cy){var nk=Math.min(4,Math.max(0.03,view.k*f));f=nk/view.k;view.x=cx-(cx-view.x)*f;view.y=cy-(cy-view.y)*f;view.k=nk;applyView()}
function panTo(id,keepK){
  var p=pos[id];if(!p)return;var b=box();
  if(!keepK&&view.k<0.7)view.k=0.9;
  var hh=(matchMedia('(max-width:760px)').matches&&document.getElementById('panel').classList.contains('on'))?b.h*0.46:b.h;
  view.x=b.w/2-(p.x+NW/2)*view.k;view.y=hh/2-p.y*view.k;applyView();
}
function reveal(id){var x=parentOf[id];while(x){delete collapsed[x];x=parentOf[x]}}
/* ---------- selection and panel ---------- */
function link(id,label){return '<a class="lk" data-go="'+esc(id)+'">'+esc(label||id)+'</a>'}
function vb(i,w){var q=vg(i,w);return '<span class="vb '+q[1]+'">'+q[0]+'</span> '+esc(w)}
function row(k,v){return v===''||v==null?'':'<tr><td>'+k+'</td><td>'+v+'</td></tr>'}
function argList(id){
  var L=argsFor[id]||[];if(!L.length)return '<p>none mapped</p>';
  var N=40,h='<p>'+L.length+' mapped (AR-id, speaker, source locator)</p><div>';
  function one(a){return '<div class="ar"><b>'+esc(a[0])+'</b> <small>'+esc(a[1])+' ('+esc(a[2])+', '+esc(a[3])+') · '+esc(a[5])+' '+esc(a[6])+'</small><q>'+esc(a[4])+'</q></div>'}
  h+=L.slice(0,N).map(one).join('')+'</div>';
  if(L.length>N)h+='<p><a class="lk" data-more="'+esc(id)+'">show all '+L.length+'</a></p>';
  return h;
}
function lst(a){return a&&a.length?'<ul style="margin:2px 0;padding-left:18px">'+a.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>':''}
function panelNode(n){
  var h='<h2>'+esc(n.id)+(n.lb?' ★':'')+'</h2><p>'+esc(n.t)+'</p>';
  if(n.virt)return h+'<h3>Objects</h3><p>'+(kids[n.id]||[]).map(function(c){return link(c)}).join(' ')+'</p>';
  h+='<table>'+row('side',esc(n.s))+row('branch',esc(n.b))+row('load-bearing',n.lb?'yes':'no')+row('status',esc(n.st))+row('sourcing',esc(n.src))+
   row('parent',n.p&&byId[n.p]?link(n.p):esc(n.p))+row('tier (best of objects / claim file)','T'+n.tier+' (T'+n.ot+' / T'+n.ct+')')+'</table>';
  h+='<h3>Verdicts</h3><table>'+VK.map(function(k,i){return row(k,vb(i,n.v[i])+(n.vq&&n.vq[i]?' '+esc(n.vq[i]):''))}).join('')+'</table>';
  if(n.vs){h+='<h3>Verdict scope (recorded)</h3>'+Object.keys(n.vs).map(function(k){return '<p><b>'+esc(k)+':</b> '+esc(n.vs[k])+'</p>'}).join('')}
  var ks=(kids[n.id]||[]).filter(function(c){return kind[c]==='n'});
  if(ks.length)h+='<h3>Children ('+ks.length+')</h3><p>'+ks.map(function(c){return link(c)}).join(' ')+'</p>';
  var os=nodeObjs[n.id]||[];
  if(os.length)h+='<h3>Math objects ('+os.length+')</h3><p>'+os.map(function(c){var o=byId[c];return link(c)+' <small>T'+o.tier+' R'+o.root+(o.gaps.length?' !'+o.gaps.length:'')+'</small>'}).join('<br>')+'</p>';
  if(n.oo&&n.oo.length)h+='<h3>Open objects</h3><p>'+n.oo.map(function(c){return link(c)}).join(' ')+'</p>';
  if(n.ed.length){var by={};n.ed.forEach(function(e){(by[e[0]]=by[e[0]]||[]).push(e[1])});
    h+='<h3>Relations</h3><table>'+Object.keys(by).map(function(k){return row(esc(k),by[k].map(function(t){return byId[t]?link(t):esc(t)}).join(' '))}).join('')+'</table>'}
  var inc=[];NODES.forEach(function(m){m.ed.forEach(function(e){if(e[1]===n.id)inc.push(e[0]+' ← '+m.id)})});
  if(inc.length)h+='<h3>Incoming relations ('+inc.length+')</h3><p>'+inc.map(function(s){var a=s.split(' ← ');return esc(a[0])+' '+link(a[1])}).join('<br>')+'</p>';
  if(n.r4.length)h+='<h3>R4 checks named in claim file</h3><p>'+n.r4.map(function(x){return '<span class="chip">'+esc(x)+'</span>'}).join('')+'</p>';
  h+='<h3>Record</h3><p><code>'+esc(n.cf)+'</code></p>';
  h+='<h3>Arguments mapped directly to this node</h3>'+argList(n.id);
  return h;
}
function panelObj(o){
  var h='<h2>'+esc(o.id)+'</h2><p>'+esc(o.st)+'</p>';
  var req=o.req;
  h+='<table>'+row('kind',esc(o.k))+row('resolution',esc(o.res))+row('status',esc(o.status))+
   row('tier','T'+o.tier)+row('rooting','R'+o.root)+row('required level',esc(req))+
   row('meets required level',req==='none'?'n/a (rhetoric)':o.gaps.length?'<b style="color:var(--gap)">no</b>':'<b style="color:var(--ok)">yes</b>')+
   row('gaps',o.gaps.length?o.gaps.map(function(g){return '<span class="chip">'+esc(g)+'</span>'}).join(''):'none')+
   row('blocked on',esc(o.bo))+row('variant of',o.vo?(byId[o.vo]?link(o.vo):esc(o.vo)):'')+row('family',o.fam==null||o.fam==='none'?'':esc(o.fam))+'</table>';
  if(o.nc)h+='<h3>New claim</h3><p>'+esc(o.nc)+'</p>';
  h+='<h3>Positions (both recorded)</h3><p><b>Day:</b> '+esc(o.pos.day)+'</p><p><b>Critic:</b> '+esc(o.pos.critic)+'</p>';
  if(o.var.length)h+='<h3>Variables (parameters.yaml keys)</h3>'+lst(o.var);
  if(o.varm.length)h+='<h3>Variables not yet keyed</h3>'+lst(o.varm);
  h+='<h3>Literature</h3>';
  if(o.pap.length)h+='<p>'+o.pap.map(function(p){return '<span class="chip">'+esc(p[0])+(p[1]?' ✓ held in full':' ✗ not held')+'</span>'}).join('')+'</p>';else h+='<p>no paper cited</p>';
  var L=o.lit;h+='<table>'+['math','experiment','related'].map(function(k){return L[k]?row(k,esc(L[k].join(', '))):''}).join('')+row('reproduces',esc(S(L.reproduces)))+row('search',esc(S(L.search)))+row('candidates',L.candidates?lst(L.candidates):'')+'</table>';
  h+='<h3>Evidence (R4 checks)</h3>'+(o.ev.length?'<p>'+o.ev.map(function(x){return '<span class="chip">'+esc(x)+'</span>'}).join('')+'</p>':'<p>none linked at object level</p>');
  if(o.near.length)h+='<p>Computed checks named only at node level: '+o.near.map(esc).join(', ')+'</p>';
  var er=Object.keys(o.evr);if(er.length)h+='<p><small>Considered and rejected: '+er.map(function(k){return esc(k)+' ('+esc(o.evr[k])+')'}).join('; ')+'</small></p>';
  h+='<h3>Record</h3><p>'+(o.rb?'<code>'+esc(o.rb)+'</code>':'none')+(o.rec?'<br><code>'+esc(o.rec)+'</code>':'')+'</p>';
  h+='<h3>Used by</h3><p>'+(o.ub.length?o.ub.map(function(u){return byId[u]?link(u):esc(u)}).join(' '):'no node')+'</p>';
  if(o.src.length)h+='<h3>Sources</h3><p><small>'+o.src.map(esc).join(', ')+'</small></p>';
  h+='<h3>Arguments</h3>'+argList(o.id);
  return h;
}
function showPanel(id){
  var p=document.getElementById('panel');var it=byId[id];
  p.innerHTML='<button class="x" data-act="close" aria-label="Close panel">×</button>'+(kind[id]==='n'?panelNode(it):panelObj(it));
  p.classList.add('on');p.scrollTop=0;
}
var hashLock=false;
function select(id,opts){
  opts=opts||{};if(!byId[id])return false;
  reveal(id);sel=id;layout();render();showPanel(id);
  if(opts.pan!==false)setTimeout(function(){fit0=false;panTo(id)},0);
  if(!opts.nohash){hashLock=true;location.hash=id;setTimeout(function(){hashLock=false},0)}
  return true;
}
var fit0=true;
function deselect(){sel=null;document.getElementById('panel').classList.remove('on');layout();render();hashLock=true;history.replaceState(null,'',location.pathname+location.search);setTimeout(function(){hashLock=false},0)}
function toggle(id){
  var before=pos[id]&&{x:pos[id].x,y:pos[id].y};
  if(collapsed[id])delete collapsed[id];else collapsed[id]=1;
  layout();render();
  if(before&&pos[id]){view.x+=(before.x-pos[id].x)*view.k;view.y+=(before.y-pos[id].y)*view.k;applyView()}
}
/* ---------- filters and search ---------- */
function objPasses(o){
  if(F.lb&&!o.ub.some(function(u){return byId[u]&&byId[u].lb}))return false;
  if(F.branch&&!objBranches[o.id][F.branch])return false;
  var ta=Object.keys(F.tier).filter(function(k){return F.tier[k]});if(ta.length&&!F.tier[o.tier])return false;
  var ra=Object.keys(F.root).filter(function(k){return F.root[k]});if(ra.length&&!F.root[o.root])return false;
  if(F.gap==='any'&&!o.gaps.length)return false;if(F.gap==='none'&&o.gaps.length)return false;
  if(F.gap&&F.gap!=='any'&&F.gap!=='none'&&o.gaps.indexOf(F.gap)<0)return false;
  return true;
}
function applyFilters(){
  var objOnly=Object.keys(F.tier).some(function(k){return F.tier[k]})||Object.keys(F.root).some(function(k){return F.root[k]})||F.gap;
  var active=objOnly||F.branch||F.lb;
  if(!active){matchSet=null}
  else{matchSet={};
    OBJS.forEach(function(o){if(objPasses(o))matchSet[o.id]=1});
    if(!objOnly)NODES.forEach(function(n){if((!F.lb||n.lb)&&(!F.branch||n.b===F.branch))matchSet[n.id]=1});
  }
  layout();render();fit();
}
function searchRun(q){
  hitSet={};var res=[];q=q.trim().toLowerCase();var out=document.getElementById('res');
  if(q.length<2){out.style.display='none';layout();render();return res}
  var seen={};
  function add(id,why){if(!seen[id]&&byId[id]){seen[id]=1;res.push([id,why])}}
  var idq=q.toUpperCase();
  Object.keys(byId).forEach(function(id){if(id.toLowerCase()===q)add(id,'id')});
  Object.keys(byId).forEach(function(id){if(id.toLowerCase().indexOf(q)===0)add(id,'id')});
  Object.keys(byId).forEach(function(id){var it=byId[id];var tx=(it.t||it.st||'');if(tx.toLowerCase().indexOf(q)>=0)add(id,'text')});
  ARGS.forEach(function(a){
    if(a[0].toLowerCase()===q||a[4].toLowerCase().indexOf(q)>=0||a[1].toLowerCase().indexOf(q)>=0){a[7].concat(a[8]).forEach(function(x){add(x,'argument '+a[0])})}
  });
  res.forEach(function(r){hitSet[r[0]]=1;});
  res.slice(0,200).forEach(function(r){reveal(r[0])});
  out.innerHTML=res.length?res.slice(0,40).map(function(r,i){var it=byId[r[0]];return '<div data-go="'+esc(r[0])+'"><b>'+esc(r[0])+'</b> '+esc(cut(it.t||it.st,70))+' <small>('+esc(r[1])+')</small></div>'}).join('')+(res.length>40?'<div><small>+'+(res.length-40)+' more highlighted</small></div>':''):'<div>no match</div>';
  out.style.display='block';layout();render();return res;
}
/* ---------- events ---------- */
function bind(){
  var ptrs={},moved=false,start=null,dtarget=null;
  svg.addEventListener('pointerdown',function(e){if(!Object.keys(ptrs).length)dtarget=e.target;svg.setPointerCapture(e.pointerId);ptrs[e.pointerId]={x:e.clientX,y:e.clientY};moved=false;start={x:e.clientX,y:e.clientY};svg.classList.add('drag')});
  svg.addEventListener('pointermove',function(e){
    var p=ptrs[e.pointerId];if(!p)return;var ks=Object.keys(ptrs);
    if(ks.length===1){var dx=e.clientX-p.x,dy=e.clientY-p.y;if(Math.abs(e.clientX-start.x)+Math.abs(e.clientY-start.y)>5)moved=true;view.x+=dx;view.y+=dy;applyView()}
    else if(ks.length===2){var o=ptrs[ks.find(function(k){return +k!==e.pointerId})];var d0=Math.hypot(p.x-o.x,p.y-o.y);var d1=Math.hypot(e.clientX-o.x,e.clientY-o.y);
      var r=svg.getBoundingClientRect();if(d0>0){zoomAt(d1/d0,(e.clientX+o.x)/2-r.left,(e.clientY+o.y)/2-r.top)}moved=true}
    p.x=e.clientX;p.y=e.clientY;
  });
  function up(e){
    var was=ptrs[e.pointerId];delete ptrs[e.pointerId];svg.classList.remove('drag');
    if(!was||moved||Object.keys(ptrs).length)return;
    var t=dtarget&&dtarget.closest&&dtarget.closest('[data-id]');
    if(!t){return}
    var act=dtarget.closest('[data-act="tog"]');
    if(act){toggle(act.getAttribute('data-id'));return}
    select(t.getAttribute('data-id'),{pan:false});
  }
  svg.addEventListener('pointerup',up);svg.addEventListener('pointercancel',function(e){delete ptrs[e.pointerId];svg.classList.remove('drag')});
  svg.addEventListener('wheel',function(e){e.preventDefault();var r=svg.getBoundingClientRect();zoomAt(Math.exp(-e.deltaY*(e.ctrlKey?0.01:0.0015)),e.clientX-r.left,e.clientY-r.top)},{passive:false});
  svg.addEventListener('dblclick',function(e){var t=e.target.closest&&e.target.closest('[data-id]');if(t&&kind[t.getAttribute('data-id')]==='n'&&kids[t.getAttribute('data-id')])toggle(t.getAttribute('data-id'))});
  document.addEventListener('click',function(e){
    var g=e.target.closest&&e.target.closest('[data-go]');
    if(g){var id=g.getAttribute('data-go');document.getElementById('res').style.display='none';select(id);return}
    var m=e.target.closest&&e.target.closest('[data-more]');
    if(m){var id=m.getAttribute('data-more');var L=argsFor[id];m.parentNode.previousElementSibling.innerHTML=L.map(function(a){return '<div class="ar"><b>'+esc(a[0])+'</b> <small>'+esc(a[1])+' ('+esc(a[2])+', '+esc(a[3])+') · '+esc(a[5])+' '+esc(a[6])+'</small><q>'+esc(a[4])+'</q></div>'}).join('');m.parentNode.remove();return}
    var a=e.target.closest&&e.target.closest('[data-act]');
    if(a&&a.tagName!=='g'){var k=a.getAttribute('data-act');if(k==='close')deselect()}
  });
  function B(id,f){document.getElementById(id).addEventListener('click',f)}
  B('zin',function(){var b=box();zoomAt(1.3,b.w/2,b.h/2)});B('zout',function(){var b=box();zoomAt(1/1.3,b.w/2,b.h/2)});
  B('fit',fit);B('expall',function(){collapsed={};layout();render();fit()});
  B('coll',function(){defaultCollapse();layout();render();fit()});
  B('legb',function(){document.getElementById('leg').classList.toggle('on')});
  B('filb',function(){document.getElementById('filters').classList.toggle('on');setTimeout(fit,0)});
  var q=document.getElementById('q'),cur=-1,last=[];
  q.addEventListener('input',function(){last=searchRun(q.value);cur=-1;fitIds(last.map(function(r){return r[0]}))});
  q.addEventListener('keydown',function(e){
    if(e.key==='Enter'&&last.length){cur=(cur+1)%last.length;select(last[cur][0],{nohash:true});var rs=document.querySelectorAll('#res div');rs.forEach(function(d,i){d.classList.toggle('cur',i===cur)})}
    if(e.key==='Escape'){q.value='';last=searchRun('');}
  });
  document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q&&!/INPUT|SELECT/.test(document.activeElement.tagName)){e.preventDefault();q.focus()}});
  document.getElementById('f-lb').addEventListener('change',function(e){F.lb=e.target.checked;applyFilters()});
  document.getElementById('f-prune').addEventListener('change',function(e){F.prune=e.target.checked;applyFilters()});
  document.getElementById('f-cross').addEventListener('change',function(e){F.cross=e.target.checked;render()});
  document.getElementById('f-branch').addEventListener('change',function(e){F.branch=e.target.value;applyFilters()});
  document.getElementById('f-gap').addEventListener('change',function(e){F.gap=e.target.value;applyFilters()});
  document.querySelectorAll('[data-ft]').forEach(function(c){c.addEventListener('change',function(e){F.tier[e.target.getAttribute('data-ft')]=e.target.checked;applyFilters()})});
  document.querySelectorAll('[data-fr]').forEach(function(c){c.addEventListener('change',function(e){F.root[e.target.getAttribute('data-fr')]=e.target.checked;applyFilters()})});
  document.getElementById('f-clear').addEventListener('click',function(){
    F.tier={};F.root={};F.gap='';F.branch='';F.lb=false;
    document.querySelectorAll('#filters input[type=checkbox]').forEach(function(c){if(c.id!=='f-prune'&&c.id!=='f-cross')c.checked=false});
    document.getElementById('f-branch').value='';document.getElementById('f-gap').value='';applyFilters()});
  window.addEventListener('resize',function(){});
  window.addEventListener('hashchange',function(){if(hashLock)return;fromHash()});
}
function fromHash(){
  var h=decodeURIComponent(location.hash.replace(/^#/,''));if(!h)return;
  var al=(D.meta&&D.meta.aliases)||{};if(al[h]){h=al[h];history.replaceState(null,'','#'+h)}
  if(byId[h])return void select(h,{nohash:true});
  if(arg[h]){var a=arg[h];var t=a[7][0]||a[8][0];if(t)select(t,{nohash:true})}
}
function init(){
  setup();
  var br={};NODES.forEach(function(n){br[n.b]=1});
  document.getElementById('f-branch').innerHTML='<option value="">any branch</option>'+Object.keys(br).sort().map(function(b){return '<option>'+esc(b)+'</option>'}).join('');
  var gp={};OBJS.forEach(function(o){o.gaps.forEach(function(g){gp[g]=1})});
  document.getElementById('f-gap').innerHTML='<option value="">any</option><option value="any">has any gap</option><option value="none">meets required level</option>'+Object.keys(gp).sort().map(function(g){return '<option value="'+esc(g)+'">gap: '+esc(g)+'</option>'}).join('');
  bind();layout();render();fit();fromHash();
  /* optional deep-link filters: ?tier=0,1&root=2&gap=sim&branch=B&lb=1&q=text */
  var qs={};location.search.replace(/^\?/,'').split('&').forEach(function(kv){if(kv){var a=kv.split('=');qs[a[0]]=decodeURIComponent((a[1]||'').replace(/\+/g,' '))}});
  var any=false;
  if(qs.tier){qs.tier.split(',').forEach(function(t){F.tier[t]=true;var c=document.querySelector('[data-ft="'+t+'"]');if(c)c.checked=true});any=true}
  if(qs.root){qs.root.split(',').forEach(function(t){F.root[t]=true;var c=document.querySelector('[data-fr="'+t+'"]');if(c)c.checked=true});any=true}
  if(qs.gap){F.gap=qs.gap;document.getElementById('f-gap').value=qs.gap;any=true}
  if(qs.branch){F.branch=qs.branch;document.getElementById('f-branch').value=qs.branch;any=true}
  if(qs.lb){F.lb=true;document.getElementById('f-lb').checked=true;any=true}
  if(any){document.getElementById('filters').classList.add('on');applyFilters()}
  if(qs.q){document.getElementById('q').value=qs.q;var rr=searchRun(qs.q);fitIds(rr.map(function(r){return r[0]}))}
}
init();
})();
"""

BODY = """<header>
<h1>Math tree map</h1>
<input id="q" type="search" placeholder="search id or text ( / )" aria-label="Search id or text" autocomplete="off">
<button id="zin" title="Zoom in" aria-label="Zoom in">+</button><button id="zout" title="Zoom out" aria-label="Zoom out">&minus;</button>
<button id="fit" title="Fit to screen">Fit</button><button id="expall">Expand all</button><button id="coll">Collapse</button>
<button id="filb">Filters</button><button id="legb">Legend</button>
<span id="counts"></span>
</header>
<div id="filters">
<fieldset><legend>tier</legend><label><input type="checkbox" data-ft="0">T0</label> <label><input type="checkbox" data-ft="1">T1</label> <label><input type="checkbox" data-ft="2">T2</label> <label><input type="checkbox" data-ft="3">T3</label> <label><input type="checkbox" data-ft="4">T4</label></fieldset>
<fieldset><legend>rooting</legend><label><input type="checkbox" data-fr="0">R0</label> <label><input type="checkbox" data-fr="1">R1</label> <label><input type="checkbox" data-fr="2">R2</label> <label><input type="checkbox" data-fr="3">R3</label></fieldset>
<fieldset><legend>gap</legend><select id="f-gap" aria-label="Gap filter"></select></fieldset>
<fieldset><legend>branch</legend><select id="f-branch" aria-label="Branch filter"></select></fieldset>
<label><input type="checkbox" id="f-lb">load-bearing only</label>
<label><input type="checkbox" id="f-prune" checked>show only matches and their ancestors</label>
<label><input type="checkbox" id="f-cross" checked>cross-links</label>
<button id="f-clear">Clear filters</button>
<small style="color:var(--mut)">Tier, rooting and gap apply to math objects; branch and load-bearing apply to nodes and objects.</small>
</div>
<div id="main"><div id="cv"><div id="res"></div>
<svg id="svg" role="img" aria-label="Interactive tree of hierarchy nodes and math objects"></svg>
<div id="leg">
<h4>Nodes (rectangles)</h4>
<div class="row"><span><svg width="26" height="14" style="vertical-align:-3px"><rect x="1" y="2" width="24" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2.4"/></svg> thick outline + &#9733; = load-bearing</span><span>+/&minus; circle = collapse/expand; &quot;+N&quot; = hidden items below</span></div>
<div class="row"><span>three discs = recorded verdicts: internal, fidelity, external</span></div>
<div class="row"><span><span class="vb pos">&#10003;</span> holds / accurate / supported</span><span><span class="vb mid">&#8776;</span> partial / contested</span><span><span class="vb neg">&#10007;</span> arithmetic-error, non-sequitur / misread / contradicted</span><span><span class="vb non">?</span> unverifiable / untestable &middot; pending &middot; n/a</span></div>
<div class="row"><span>T&#8203;n at right = best computation tier of the node's objects and claim-file checks</span></div>
<h4>Math objects (pills), fill = computation tier</h4>
<div class="row"><span><i class="sw t0"></i>T0 mapped only</span><span><i class="sw t1"></i>T1 record</span><span><i class="sw t2"></i>T2 rooted input</span><span><i class="sw t3"></i>T3 R4 check</span><span><i class="sw t4"></i>T4 simulation</span></div>
<div class="row"><span>three pips = rooting R0..R3 (filled count), e.g. R2 = two filled</span></div>
<div class="row"><span><b style="color:var(--ok)">&#10003;</b> meets required level</span><span><b style="color:var(--gap)">!n</b> n gaps against it</span><span>&ndash; no standard (rhetoric)</span><span>&times;n = used by n nodes</span></div>
<h4>Edges</h4>
<div class="row"><span>solid = hierarchy parent / first node using the object</span><span>dashed faint = other nodes using the object</span></div>
<h4>Neutrality</h4>
<div class="row"><span>Colour and marks encode recorded fields only (verdict words, tier, rooting, gaps). No field encodes the side of a claim. Arguments are not nodes; each panel lists them.</span></div>
</div>
</div>
<aside id="panel" aria-live="polite"></aside></div>
<noscript>This page needs JavaScript (inline, no external scripts) to draw the map.</noscript>
"""


def render(nodes, objects, args, meta, srcs):
    data = json.dumps({"nodes": nodes, "objects": objects, "args": args, "meta": meta}, separators=(",", ":"), default=str)
    data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
        "<meta name=\"color-scheme\" content=\"light dark\">\n"
        "<title>Math tree map - evo-sim audit</title>\n"
        "<!-- GENERATED by research/tools/math_tree_html.py from " + ", ".join(f"{k}@{v}" for k, v in srcs.items())
        + ". Do not edit by hand. -->\n"
        f"<style>{CSS}</style></head><body>\n{BODY}\n"
        f"<script id=\"data\" type=\"application/json\">{data}</script>\n"
        "<script>" + JS + "</script>\n</body></html>\n"
    )


def check(text, nodes, objects, args):
    """Re-read the written page: embedded JSON loads, every used_by / parent / edge id resolves, counts match."""
    m = re.search(r'<script id="data" type="application/json">(.*?)</script>', text, re.S)
    d = json.loads(m.group(1))
    nids = {n["id"] for n in d["nodes"]}
    oids = {o["id"] for o in d["objects"]}
    bad = [(o["id"], u) for o in d["objects"] for u in o["ub"] if u not in nids]
    badp = [(n["id"], n["p"]) for n in d["nodes"] if n["id"] != "ROOT" and n["p"] not in nids]
    bade = [(n["id"], e[1]) for n in d["nodes"] for e in n["ed"] if e[1] not in nids]
    bada = [a[0] for a in d["args"] if any(x not in oids for x in a[7]) or any(x not in nids for x in a[8])]
    assert len(d["nodes"]) == len(nodes) and len(d["objects"]) == len(objects) and len(d["args"]) == len(args)
    assert not (bad or badp or bade or bada), (bad[:5], badp[:5], bade[:5], bada[:5])
    code = text.replace(m.group(1), "").replace("http://www.w3.org/2000/svg", "")  # the data block may quote URLs; the code may not load any
    for bad_pat in ("http://", "https://", "src=", "@import", "url(", "<link", "fetch(", "XMLHttpRequest", "import("):
        assert bad_pat not in code, "external reference: " + bad_pat
    return len(d["nodes"]), len(d["objects"]), len(d["args"])


def main(argv):
    nodes, objects, args, meta = collect()
    srcs = {"hierarchy": sha8(ROOT / "docs/research/hierarchy.yaml"), "objects": sha8(MATH / "objects.yaml"),
            "arguments": sha8(MATH / "arguments.yaml")}
    text = render(nodes, objects, args, meta, srcs)
    OUT.write_text(text, encoding="utf-8")
    nu = sum(1 for o in objects if not o["ub"])
    print(f"wrote {OUT.relative_to(ROOT)}: {len(text.encode()) / 1e6:.2f} MB; {len(nodes)} nodes, {len(objects)} objects "
          f"({nu} unattached, drawn under a virtual group), {len(args)} arguments listed")
    print(f"argument node ids not in hierarchy (dropped from links): {meta['unresolved_arg_nodes']}")
    if "--check" in argv:
        print("check ok: nodes %d, objects %d, arguments %d" % check(OUT.read_text(encoding="utf-8"), nodes, objects, args))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
