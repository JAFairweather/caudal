#!/usr/bin/env python3
"""Caudal network kit: gives each water network's site the same set of identity pieces,
all generated from one JSON file in networks/.

  emblem   a round badge drawn from the network's own elevation profile (source, tank, community)
  colours  one network colour, its deep shade and one accent
  lockup   emblem + network name in the header, with an "A Caudal network" link home
  strip    a line of standard facts under the header (place, connections, source, tank, operator)
  footer   "Part of Caudal" with links back to the project and the savings page
  card     the block that lists the network on caudal.earth

Usage:  python3 kit.py networks/esterones.json WIKI_DIR [PROJECT_DIR]
Re-run after every wiki rebuild; it replaces what it added before."""
import json, re, sys, os, html

MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M46.1 14.6A22 22 0 1 0 46.1 49.4" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round"/><path d="M26 32h30" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" opacity=".75"/><circle cx="26" cy="32" r="5.5" fill="currentColor"/></svg>'

T = {
 "part": {"en": "A Caudal network", "es": "Una red Caudal", "de": "Ein Caudal-Netz"},
 "run": {"en": "Run by", "es": "Operado por", "de": "Betrieben von"},
 "no": {"en": "Caudal network no.", "es": "Red Caudal n.º", "de": "Caudal-Netz Nr."},
 "since": {"en": "since", "es": "desde", "de": "seit"},
 "foot": {"en": "Part of Caudal, open tools for community water systems.",
          "es": "Parte de Caudal, herramientas abiertas para acueductos comunales.",
          "de": "Teil von Caudal, offenen Werkzeugen für gemeinschaftliche Wassersysteme."},
 "saved": {"en": "Water and power saved", "es": "Agua y energía ahorradas", "de": "Gespartes Wasser und Strom"},
}

def emblem(c):
    pts = c["profile"]; top = max(e for _, e in pts)
    X = lambda x: 4 + x * 112
    Y = lambda e: 90 - e / top * 50
    xy = [(X(x), Y(e)) for x, e in pts]
    hill = "M4 120 L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in xy) + " L116 120 Z"
    flow = "M" + " L".join(f"{x:.1f} {y - 3:.1f}" for x, y in xy[c["source_at"]:])
    sx, sy = xy[c["source_at"]]; tx, ty = xy[c["tank_at"]]
    sea = ('<path d="M4 97 q7 -5 14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 V120 H4 Z" fill="#fff" opacity=".22"/>'
           '<path d="M4 105 q7 -5 14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0" fill="none" stroke="#fff" stroke-width="1.6" opacity=".5"/>') if c.get("coastal") else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="{html.escape(c["name"])} water network">
<defs><clipPath id="r"><circle cx="60" cy="60" r="54"/></clipPath></defs>
<circle cx="60" cy="60" r="58" fill="{c["deep"]}"/>
<g clip-path="url(#r)">
<circle cx="60" cy="60" r="54" fill="{c["colour"]}"/>
<circle cx="88" cy="30" r="9" fill="{c["accent"]}"/>
<path d="{hill}" fill="{c["deep"]}"/>
{sea}
<path d="{flow}" fill="none" stroke="{c["accent"]}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{sx:.1f}" cy="{sy - 3:.1f}" r="4" fill="{c["accent"]}"/>
<rect x="{tx - 6:.1f}" y="{ty - 13:.1f}" width="12" height="10" rx="1.5" fill="#fff"/>
</g>
<circle cx="60" cy="60" r="56" fill="none" stroke="{c["accent"]}" stroke-width="2"/>
</svg>
'''

def strip_old(s):
    return re.sub(r'<!--ck:start-->.*?<!--ck:end-->\n?', '', s, flags=re.S)

def apply_wiki(c, d):
    p = os.path.join(d, "index.html"); s = strip_old(open(p, encoding="utf-8").read())
    os.makedirs(os.path.join(d, "img"), exist_ok=True)
    open(os.path.join(d, "img", "emblem.svg"), "w", encoding="utf-8").write(emblem(c))
    wave = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='28'%3E%3Cpath d='M0 14 q20 -12 40 0 t40 0 t40 0 t40 0' fill='none' stroke='%23ffffff' stroke-opacity='.09' stroke-width='2'/%3E%3C/svg%3E\")"
    css = f'''<!--ck:start--><link rel="icon" type="image/svg+xml" href="img/emblem.svg"/>
<style>/* Caudal network kit: identity for {c["name"]} */
:root{{--ck:{c["colour"]};--ck-deep:{c["deep"]};--ck-accent:{c["accent"]}}}
header{{background:var(--ck-deep) {wave};border-bottom:4px solid var(--ck-accent)}}
.ck-emblem{{flex:none;line-height:0}}.ck-emblem img{{width:52px;height:52px;display:block}}
.ck-part{{display:inline-flex;align-items:center;gap:6px;font:600 13px "Source Sans 3",sans-serif;color:#fff;text-decoration:none;padding:7px 10px;border:1px solid #ffffff55;border-radius:999px;white-space:nowrap}}
.ck-part svg{{width:16px;height:16px}}.ck-part:hover{{background:#ffffff1f}}
.ck-strip{{background:light-dark(#eef3f6,#111e27);border-bottom:1px solid var(--line);padding:9px max(4vw,16px);display:flex;flex-wrap:wrap;gap:6px 8px;align-items:center;font:500 13.5px "Source Sans 3",sans-serif;color:var(--mute)}}
.ck-strip .pl{{font-weight:700;color:var(--ink);margin-right:6px}}
.ck-strip span.f{{padding:3px 8px;border-radius:6px;background:var(--bg);border:1px solid var(--line)}}.ck-strip b{{color:var(--ink)}}
.ck-foot{{border-top:4px solid var(--ck-accent);background:var(--ck-deep);color:#ffffffd9;padding:18px max(4vw,16px);display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;font:400 14px "Source Sans 3",sans-serif}}
.ck-foot a{{color:#fff}}.ck-foot svg{{width:20px;height:20px;flex:none}}
</style><!--ck:end-->
'''
    s = s.replace("</head>", css + "</head>", 1)
    facts = "".join(f'<span class="f"><b>{f["n"]}</b> <span data-ck=\'{json.dumps({k: f[k] for k in ("en","es","de")}, ensure_ascii=False)}\'>{f["en"]}</span></span>' for f in c["facts"])
    def tr(k): return f'<span data-ck=\'{json.dumps(T[k], ensure_ascii=False)}\'>{T[k]["en"]}</span>'
    emb = '<!--ck:start--><a class="ck-emblem" href="#home"><img src="img/emblem.svg" alt=""/></a><!--ck:end-->\n'
    part = f'<!--ck:start--><a class="ck-part" href="https://caudal.earth/">{MARK}{tr("part")}</a><!--ck:end-->\n'
    strip = (f'<!--ck:start--><div class="ck-strip"><span class="pl">{c["place"]}</span>{facts}'
             f'<span class="f">{tr("run")} <b>{c["operator"]}</b></span>'
             f'<span class="f">{tr("no")} <b>{c["number"]}</b>, {tr("since")} <span data-ck=\'{json.dumps(c["since"], ensure_ascii=False)}\'>{c["since"]["en"]}</span></span></div><!--ck:end-->\n')
    foot = (f'<!--ck:start--><footer class="ck-foot">{MARK}<span>{tr("foot")}</span>'
            f'<a href="https://caudal.earth/">caudal.earth</a><a href="https://caudal.earth/impact/">{tr("saved")}</a></footer>\n'
            "<script>{const f=()=>{const l=document.documentElement.lang||'en';document.querySelectorAll('[data-ck]').forEach(e=>{const d=JSON.parse(e.dataset.ck);e.textContent=d[l]||d.en})};new MutationObserver(f).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});f()}</script><!--ck:end-->\n")
    assert "<header>\n" in s and "</header>\n" in s and '<div id="lb">' in s
    s = s.replace("<header>\n", "<header>\n" + emb, 1)
    s = s.replace("</header>\n", part + "</header>\n" + strip, 1)
    s = s.replace('<div id="lb">', foot + '<div id="lb">', 1)
    open(p, "w", encoding="utf-8").write(s)

def card(c):
    facts = "".join(f'<li><b>{f["n"]}</b> {f["en"]}</li>' for f in c["facts"])
    return (f'<div class="netcard" style="--net:{c["colour"]}"><img class="emblem" src="networks/{c["id"]}.svg" alt="">'
            f'<div><h3>{c["name"]}</h3><p class="place">{c["place"]} · Caudal network no. {c["number"]}, since {c["since"]["en"]}</p>'
            f'<ul class="facts">{facts}<li>Run by <b>{c["operator"]}</b></li></ul>'
            f'<a href="{c["url"]}">Open the {c["name"]} wiki</a> · <a href="{c["url"]}?lang=es">en español</a></div></div>')

if __name__ == "__main__":
    c = json.load(open(sys.argv[1], encoding="utf-8"))
    apply_wiki(c, sys.argv[2])
    if len(sys.argv) > 3:
        os.makedirs(os.path.join(sys.argv[3], "networks"), exist_ok=True)
        open(os.path.join(sys.argv[3], "networks", c["id"] + ".svg"), "w", encoding="utf-8").write(emblem(c))
        open(os.path.join(sys.argv[3], "networks", c["id"] + ".card.html"), "w", encoding="utf-8").write(card(c))
    print("ok")
