"""Builds docs/index.html (GitHub Pages) with rules.json embedded. Run: python build_web.py"""
import json, pathlib
rules = json.loads(pathlib.Path("dpdp_check/rules.json").read_text(encoding="utf-8"))
tpl = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DPDP Notice Check</title>
<style>
body{font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;color:#111827}
h1{margin:0 0 4px}p.sub{color:#6b7280;margin-top:0}textarea{width:100%;height:220px;padding:10px;font:14px monospace;box-sizing:border-box}
button{background:#1d4ed8;color:#fff;border:0;padding:10px 18px;border-radius:6px;font-size:15px;cursor:pointer;margin:8px 8px 8px 0}
button.alt{background:#e5e7eb;color:#111827}.score{font-size:42px;font-weight:700;margin:16px 0 0}.band{color:#6b7280;margin-bottom:12px}
.row{padding:8px 10px;border-left:4px solid #ef4444;background:#fef2f2;margin:6px 0;border-radius:4px}.row.ok{border-color:#16a34a;background:#f0fdf4}
.hint{color:#6b7280;font-size:14px}small{color:#6b7280}
</style></head><body>
<h1>DPDP Notice Check</h1><p class="sub">Paste a privacy policy. Runs in your browser; nothing is uploaded.</p>
<textarea id="t" placeholder="Paste privacy policy text here..."></textarea><br>
<button id="go">Check against Rule 3 themes</button><button class="alt" id="s1">Load legacy-style sample</button><button class="alt" id="s2">Load modern-style sample</button>
<div id="out"></div>
<p><small>Heuristic screen based on published summaries of DPDP Rules 2025 Rule 3. Not legal advice; verify against the official text. Open source (MIT).</small></p>
<script>
const R=__RULES__;
const S1=__S1__, S2=__S2__;
function ev(ps,t,n){const o=[];for(const p of ps){const m=new RegExp(p,"i").exec(t);if(m){const s=Math.max(0,m.index-50);o.push(t.slice(s,m.index+m[0].length+50).replace(/\s+/g," "));if(o.length>=n)break}}return o}
function cnt(ps,t){return ps.filter(p=>new RegExp(p,"i").test(t)).length}
function analyze(t){let got=0,tot=0;const res=R.checks.map(c=>{tot+=c.weight;let ok,e=[];
 if(c.type==="min_distinct_terms"){const f=R[c.terms].filter(x=>new RegExp("\\b"+x.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"\\b","i").test(t));ok=f.length>=c.min;e=f.slice(0,10)}
 else if(c.type==="absent_patterns"){e=ev(c.patterns,t,3);ok=!e.length}
 else if(c.type==="min_patterns"){ok=cnt(c.patterns,t)>=c.min;e=ev(c.patterns,t,2)}
 else{ok=cnt(c.patterns,t)>=1;e=ev(c.patterns,t,1)}
 if(ok)got+=c.weight;return{title:c.title,ok,hint:ok?"":c.fail_hint,e}});
 const sc=Math.round(100*got/tot);return{sc,band:sc>=80?"Ready":sc>=50?"Partial":"High policy debt",res}}
const esc=s=>s.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
document.getElementById("go").onclick=()=>{const r=analyze(document.getElementById("t").value);
 document.getElementById("out").innerHTML=`<div class="score">${r.sc}/100</div><div class="band">${r.band}</div>`+
 r.res.map(x=>`<div class="row ${x.ok?"ok":""}"><b>${x.ok?"&#10003;":"&#10007;"} ${esc(x.title)}</b>${x.ok?"":`<div class="hint">${esc(x.hint)}</div>`}</div>`).join("")};
document.getElementById("s1").onclick=()=>document.getElementById("t").value=S1;
document.getElementById("s2").onclick=()=>document.getElementById("t").value=S2;
</script></body></html>'''
s1=pathlib.Path("samples/legacy_policy.txt").read_text(); s2=pathlib.Path("samples/modern_policy.txt").read_text()
html=tpl.replace("__RULES__",json.dumps(rules)).replace("__S1__",json.dumps(s1)).replace("__S2__",json.dumps(s2))
pathlib.Path("docs/index.html").write_text(html,encoding="utf-8")
print("built docs/index.html",len(html))
