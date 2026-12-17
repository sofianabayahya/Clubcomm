# Voorstel Spoor 1 — magneetborden (16:9) uit register/videolessen/*-magneten.json.
# Gebruik: python3 magneten.py ../register/videolessen/fk001-magneten.json  -> magneten-<id>.html ; daarna BRON=... node pdf-dia.js
import json, sys, html, pathlib
HIER = pathlib.Path(__file__).parent
D = json.loads(pathlib.Path(sys.argv[1]).read_text()); e = html.escape
X0, Y0, S = 34, 96, 8.3          # veld 105 x 68 m -> 903 x 585 px
P = lambda x, y: (X0 + x * S, Y0 + y * S)

def veld(b):
    o = [f'<svg width="1280" height="720" style="position:absolute;left:0;top:0">',
         '<defs><radialGradient id="ge" cx="35%" cy="30%"><stop offset="0" stop-color="#ffb27a"/><stop offset="1" stop-color="#e65100"/></radialGradient>',
         '<radialGradient id="gt" cx="35%" cy="30%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#a9b4c2"/></radialGradient>',
         '<filter id="sch" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="2" dy="3" stdDeviation="2.5" flood-opacity=".45"/></filter>']
    for n, k in (('pass', '#ffffff'), ('loop', '#ffd23f'), ('dribbel', '#5ee8f0')):
        o.append(f'<marker id="m{n}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="{k}"/></marker>')
    o.append('</defs>')
    a, c = P(0, 0); w, h = 105 * S, 68 * S
    o.append(f'<rect x="{a-14}" y="{c-14}" width="{w+28}" height="{h+28}" rx="10" fill="#d9dde2"/><rect x="{a}" y="{c}" width="{w}" height="{h}" fill="#2f7a4f"/>')
    for i in range(0, 105, 15):
        if i % 30 == 0: o.append(f'<rect x="{P(i,0)[0]}" y="{c}" width="{15*S}" height="{h}" fill="#2a7047"/>')
    L = 'fill="none" stroke="#fff" stroke-width="2" opacity=".85"'
    o.append(f'<rect x="{a}" y="{c}" width="{w}" height="{h}" {L}/><line x1="{P(52.5,0)[0]}" y1="{c}" x2="{P(52.5,0)[0]}" y2="{c+h}" {L}/>')
    o.append(f'<circle cx="{P(52.5,34)[0]}" cy="{P(52.5,34)[1]}" r="{9.15*S}" {L}/>')
    for x0, dx in ((0, 1), (105, -1)):
        xa = P(x0, 0)[0]; xb = P(x0 + dx * 16.5, 0)[0]; xc = P(x0 + dx * 5.5, 0)[0]
        o.append(f'<rect x="{min(xa,xb)}" y="{P(0,13.85)[1]}" width="{abs(xb-xa)}" height="{40.3*S}" {L}/><rect x="{min(xa,xc)}" y="{P(0,24.85)[1]}" width="{abs(xc-xa)}" height="{18.3*S}" {L}/>')
    o.append(f'<text x="{P(2,66)[0]}" y="{P(2,66)[1]}" fill="#fff" opacity=".7" style="font:600 13px TekstK">eigen doel</text><text x="{P(103,66)[0]}" y="{P(103,66)[1]}" text-anchor="end" fill="#fff" opacity=".7" style="font:600 13px TekstK">speelrichting →</text>')
    eig = {**D['basis']['eigen'], **b['eigen']}; teg = {**D['basis']['tegen'], **b['tegen']}
    for x, y, r in b.get('ruimte', []):
        X, Y = P(x, y); o.append(f'<circle cx="{X}" cy="{Y}" r="{r*S}" fill="rgba(255,210,63,.18)" stroke="#ffd23f" stroke-width="2" stroke-dasharray="6 5"/><text x="{X}" y="{Y+r*S+16}" text-anchor="middle" fill="#ffd23f" style="font:700 14px TekstK">ruimte</text>')
    for t, ei in b.get('schaduw', []):
        (bx, by), (tx, ty), (ex, ey) = P(*eig[b['bal']]), P(*teg[t]), P(*eig[ei])
        o.append(f'<line x1="{bx}" y1="{by}" x2="{ex}" y2="{ey}" stroke="#ff5a5a" stroke-width="3" stroke-dasharray="5 6" opacity=".9"/>')
        o.append(f'<text x="{(bx+ex)/2}" y="{(by+ey)/2+26}" text-anchor="middle" fill="#ffb3b3" style="font:700 14px TekstK">lijn dicht</text>')
    for soort, a1, a2 in b['pijlen']:
        (A, B), (C, Dd) = P(*a1), P(*a2)
        k = {'pass': '#ffffff', 'loop': '#ffd23f', 'dribbel': '#5ee8f0'}[soort]; da = {'pass': '', 'loop': 'stroke-dasharray="10 7"', 'dribbel': 'stroke-dasharray="3 6"'}[soort]
        o.append(f'<line x1="{A}" y1="{B}" x2="{C}" y2="{Dd}" stroke="{k}" stroke-width="4" stroke-linecap="round" {da} marker-end="url(#m{soort})"/>')
    def mag(x, y, tekst, eigen, ring):
        X, Y = P(x, y); r = 15
        if ring: o.append(f'<circle cx="{X}" cy="{Y}" r="{r+8}" fill="none" stroke="#ffd23f" stroke-width="4"/>')
        o.append(f'<circle cx="{X}" cy="{Y}" r="{r}" fill="url(#{"ge" if eigen else "gt"})" stroke="{"#fff" if eigen else "#5b6775"}" stroke-width="2" filter="url(#sch)"/>')
        o.append(f'<text x="{X}" y="{Y+5}" text-anchor="middle" fill="{"#fff" if eigen else "#24303d"}" style="font:800 {15 if len(tekst) < 3 else 11}px KopK">{e(tekst)}</text>')
    for k, (x, y) in teg.items(): mag(x, y, '' if k[0] in 'SMV' else k, False, k in b.get('ringen', []))
    for k, (x, y) in eig.items(): mag(x, y, 'K' if k == '1' else k, True, k in b.get('ringen', []))
    bx, by = (P(*b['balpos'])[0]-13, P(*b['balpos'])[1]-11) if 'balpos' in b else P(*eig[b['bal']]); o.append(f'<circle cx="{bx+13}" cy="{by+11}" r="6" fill="#fff" stroke="#111" stroke-width="1.5" filter="url(#sch)"/>')
    o.append('</svg>')
    return ''.join(o)

CSS = (HIER / 'stijl-dia.css').read_text() + '''.paneel{position:absolute;left:945px;top:96px;width:272px}.paneel .nr{font:800 64px KopK;color:var(--oranje);line-height:1}
.paneel h2{font-size:36px;margin:4px 0 6px}.paneel .tijd{font:600 15px TekstK;color:var(--zacht)}.paneel .codes{display:inline-block;margin-top:8px;border:2px solid var(--oranje);color:var(--oranje);font:800 15px KopK;padding:2px 8px;letter-spacing:.06em}
.paneel p{font-size:18px;line-height:1.38;margin:14px 0}.paneel .vraag{border-top:2px solid var(--oranje);padding-top:12px;font-weight:700;font-size:19px}
.kopbalk{position:absolute;left:34px;top:22px;right:34px;display:flex;justify-content:space-between;align-items:baseline}.kopbalk h1{font-size:40px}.kopbalk span{font-size:13px;color:var(--zacht)}
.leg{position:absolute;left:34px;bottom:16px;display:flex;gap:22px;font-size:13px;color:var(--zacht);align-items:center}.leg i{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:6px;vertical-align:-2px}
.leg b{display:inline-block;width:26px;border-top:3px solid;margin-right:6px;vertical-align:3px}
.dia::before{display:none}'''
def dia(i, b, n):
    return f'''<section class="dia">{veld(b)}<div class="kopbalk"><h1>{e(D["titel"])}</h1><span>{e(D["wedstrijd"])}</span></div>
<div class="paneel"><div class="nr">{i+1}<span style="font-size:24px;color:var(--zacht)">/{n}</span></div><h2>{e(b["titel"])}</h2><div class="tijd">filmpje {e(b["tijd"])}</div><span class="codes">{e(b["codes"])}</span>
<p>{e(b["tekst"])}</p><p class="vraag">{e(b["vraag"])}</p></div>
<div class="leg"><span><i style="background:#ff6600"></i>Spanje (rolnummer)</span><span><i style="background:#c9d3dd"></i>Tsjechië</span><span><b style="border-color:#fff"></b>pass</span><span><b style="border-color:#ffd23f;border-top-style:dashed"></b>loopactie</span><span><b style="border-color:#5ee8f0;border-top-style:dotted"></b>dribbel</span><span>{e(D["let_op"].split(":")[0])} · {e(D["rugnummers"])}</span></div></section>'''

if __name__ == '__main__':
    n = len(D['borden'])
    dias = [dia(i, b, n) for i, b in enumerate(D['borden'])]
    uit = HIER / f'magneten-{D["id"].lower()}.html'
    uit.write_text(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>{e(D["titel"])}</title><style>{CSS}</style></head><body>{"".join(dias)}</body></html>')
    print(uit.name, n, 'borden')
