#!/usr/bin/env python3
"""Make the chapter presentation brochure (PDF, A4, English) from the same data as the site.
Run:  python3 tools/brochure.py   (needs Playwright with Chromium)
Writes marketing/brochure/brochure.html and assets/docs/unsc-chapter-brochure.pdf."""
import json, os, html, subprocess, sys, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import journey_svg, dunes_band

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
load = lambda n: json.load(open(os.path.join(ROOT, "data", n), encoding="utf-8"))
SITE, TEAM, ACTS = load("site.json"), load("team.json"), load("activities.json")
logo = base64.b64encode(open(os.path.join(ROOT, "assets/img/logo-official-512.png"), "rb").read()).decode()

board = "".join(f'<li><b>{e(m["name"])}</b><span>{e(m["role"]["en"])} · {e(m["focus"]["en"])}</span></li>' for m in TEAM["board"])
acts = "".join(f'<div class="act"><p class="k">{e(a["kind"]["en"])} · {e(a["when"]["en"])}</p><h3>{e(a["title"]["en"])}</h3><p>{e(a["text"]["en"])}'
               + (" " + ", ".join(e(x["en"]) for x in a["items"]) + "." if a["items"] else "") + "</p></div>" for a in ACTS)
res = "".join(f'<div class="act"><h3>{e(r["title"]["en"])}</h3><p>{e(r["text"]["en"])}</p></div>' for r in SITE["research"])

doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&family=Merriweather:wght@400;700;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;font:400 11pt/1.5 "Source Sans 3",sans-serif;color:#1D2340}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#FBF7EF}}
.cover .scene{{position:absolute;inset:0}} .cover .top{{position:relative}} .cover .scene svg{{width:100%;height:100%}}
.cover .top{{padding:18mm 18mm 0}} .cover img{{width:42mm;height:42mm}}
h1{{font:900 30pt/1.08 Merriweather,serif;color:#2E375E;margin:8mm 0 4mm}} h1 span{{color:#448F78}}
h2{{font:700 16pt/1.2 Merriweather,serif;color:#2E375E;margin:0 0 4mm}} h3{{font:700 11.5pt/1.3 Merriweather,serif;color:#2E375E;margin:0 0 1mm}}
.k,.eyebrow{{font:500 8pt/1.4 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6F6250;margin:0 0 1mm}}
.lead{{font-size:13pt;font-weight:600;max-width:150mm}}
.stats{{position:absolute;left:0;right:0;bottom:0;background:#2E375E;color:#fff;display:flex;gap:10mm;padding:7mm 18mm}}
.stats b{{font:900 18pt Merriweather,serif;display:block}} .stats .code{{font:500 13pt "IBM Plex Mono";color:#E9B51A}} .stats span{{font-size:9pt;opacity:.85}}
.inner{{padding:16mm 18mm}} .cols{{display:grid;grid-template-columns:1fr 1fr;gap:8mm}} .act{{margin:0 0 5mm}} .act p{{margin:0}}
ul{{list-style:none;padding:0;margin:0}} li{{margin:0 0 2.5mm}} li b{{display:block;color:#2E375E}} li span{{font-size:9.5pt;color:#6F6250}}
.box{{background:#fff;border:1px solid #E2D6C2;border-radius:3mm;padding:6mm;margin-bottom:6mm}}
.cta{{background:#2E375E;color:#fff;border-radius:3mm;padding:7mm}} .cta h2{{color:#fff}} .cta a{{color:#E9B51A}}
.foot{{position:absolute;left:18mm;right:18mm;bottom:10mm;font-size:8pt;color:#6F6250;border-top:1px solid #E2D6C2;padding-top:3mm}}
.tri{{position:absolute;left:0;right:0;bottom:0;height:2mm;background:linear-gradient(90deg,#D01C1F 0 33.3%,#00A95C 33.3% 66.6%,#E9B51A 66.6%)}}
</style></head><body>
<section class="page cover">
<div class="scene">{journey_svg([])}</div>
<div class="top"><img src="data:image/png;base64,{logo}" alt="">
<p class="eyebrow" style="margin-top:8mm">First EAGE Student Chapter in Mauritania</p>
<h1>EAGE University of Nouakchott <span>Student Chapter</span> (UNSC)</h1>
<p class="lead">Bridging academic excellence in Petroleum Engineering &amp; Geosciences with the energy industry in Mauritania.</p></div>
<div class="stats"><div><b>{e(SITE["members"])}</b><span>Active members</span></div><div><b>FST</b><span>Faculty of Sciences and Technology</span></div><div><b class="code">{e(SITE["chapter_code"])}</b><span>Official chapter code</span></div></div>
</section>
<section class="page"><div class="inner">
<div class="cols">
<div><p class="eyebrow">Who we are</p><h2>Students of FST, part of the EAGE network</h2>
<p>We are a student chapter of the European Association of Geoscientists and Engineers (EAGE) at the Faculty of Sciences and Technology, University of Nouakchott. Faculty advisor: <b>{e(TEAM["advisor"]["name"])}</b>.</p>
<p class="eyebrow" style="margin-top:6mm">Executive board</p><ul>{board}</ul></div>
<div><p class="eyebrow">Roadmap 2026–2027</p><h2>What we are building</h2>{acts}</div>
</div>
<div class="box"><p class="eyebrow">Research focus</p><div class="cols">{res}</div></div>
<div class="cta"><h2>Partner with us</h2>
<p>Give a talk or a webinar, co-teach a bootcamp module, offer internships, or sponsor the Geoscience &amp; Reservoir Engineering Day at FST.</p>
<p><b>Email:</b> <a href="mailto:{e(SITE["email"])}">{e(SITE["email"])}</a> &nbsp;·&nbsp; <b>Web:</b> <a href="https://eage-un-chapter.vercel.app">eage-un-chapter.vercel.app</a></p></div>
</div>
<p class="foot">The EAGE University of Nouakchott Student Chapter is an officially recognized student organization affiliated with the European Association of Geoscientists and Engineers (EAGE).</p>
<div class="tri"></div></section>
</body></html>'''
out_html = os.path.join(ROOT, "marketing/brochure/brochure.html")
os.makedirs(os.path.dirname(out_html), exist_ok=True)
open(out_html, "w", encoding="utf-8").write(doc)
out_pdf = os.path.join(ROOT, SITE["brochure"])
os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{out_html}',{{waitUntil:'networkidle'}});
await p.evaluate(()=>{{document.querySelectorAll('.j-layer').forEach(g=>g.setAttribute('transform','translate('+(-0.42*g.dataset.travel)+',0)'));const s=document.querySelector('.j-sun');s.setAttribute('transform','translate(1100,330)');}});
await p.pdf({{path:'{out_pdf}',format:'A4',printBackground:true}});await b.close();}})();"""
subprocess.run(["node", "-e", js], check=True)
print("wrote", out_pdf)
