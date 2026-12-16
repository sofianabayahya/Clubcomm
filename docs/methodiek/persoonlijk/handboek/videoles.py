# Voorstel Spoor 1 — videoles (mp4) uit een lesbeschrijving in register/videolessen/*.json.
# Overlays worden als HTML getekend (Playwright, transparant) en met ffmpeg op het beeld gelegd.
# Gebruik: python3 videoles.py <les.json> <bron.mp4> <uitmap>
import json, sys, subprocess, pathlib, html
HIER = pathlib.Path(__file__).parent
LES = json.loads(pathlib.Path(sys.argv[1]).read_text()); BRON = sys.argv[2]; UIT = pathlib.Path(sys.argv[3]); UIT.mkdir(parents=True, exist_ok=True)
e = html.escape
FX, FY, SC = 32, 150, 0.75          # beeldvak: bron 1920x1028 -> 1440x771 op (32,150)
STAPPEN = ['Kijk eerst', 'Stoppen', 'Terugkijken', 'Meenemen']
KLEUR = {'oranje': '#ff6600', 'turquoise': '#2ee6d6', 'wit': '#ffffff', 'geel': '#ffd23f'}
FONTS = (HIER / 'fonts').resolve().as_uri()
CSS = f'''@font-face{{font-family:K;src:url('{FONTS}/BarlowCondensed-800-normal.woff2')}}@font-face{{font-family:T;src:url('{FONTS}/Barlow-600-normal.woff2');font-weight:600}}
@font-face{{font-family:T;src:url('{FONTS}/Barlow-400-normal.woff2');font-weight:400}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1920px;height:1080px;background:transparent;overflow:hidden;font-family:T;color:#f4f4f4}}
.vlak{{position:absolute;background:#16181c}}.k{{font-family:K;text-transform:uppercase;line-height:.95}}
.label{{font:600 22px T;letter-spacing:.16em;text-transform:uppercase;color:#ff6600}}'''

def p(x, y): return FX + x * SC, FY + y * SC

def kader(stap, rechts='', stops_actief=None):
    # alles behalve het beeldvak is donker; beeldvak blijft transparant
    chips = ''.join(f'<span style="padding:8px 18px;border-radius:30px;margin-left:10px;font:600 22px T;{"background:#ff6600;color:#fff" if i == stap else "border:2px solid #444;color:#9aa"}">{i+1} · {s}</span>' for i, s in enumerate(STAPPEN))
    dots = ''
    if stops_actief is not None:
        a, b = LES['clip']
        for i, s in enumerate(LES['stops']):
            x = FX + (s['t'] - a) / (b - a) * 1440
            dots += f'<div style="position:absolute;left:{x-14}px;top:962px;width:28px;height:28px;border-radius:50%;{"background:#ff6600" if i == stops_actief else "background:#2a2d33;border:3px solid #ff6600"}"></div><div style="position:absolute;left:{x-60}px;top:1000px;width:120px;text-align:center;font:600 20px T;color:{"#fff" if i == stops_actief else "#9aa"}">{e(s["naam"])}</div>'
    return f'''<div class="vlak" style="left:0;top:0;width:1920px;height:{FY}px"></div><div class="vlak" style="left:0;top:{FY}px;width:{FX}px;height:771px"></div>
<div class="vlak" style="left:{FX+1440}px;top:{FY}px;width:{1920-FX-1440}px;height:771px"></div><div class="vlak" style="left:0;top:{FY+771}px;width:1920px;height:{1080-FY-771}px"></div>
<div style="position:absolute;left:{FX}px;top:34px"><div class="label">Themales · {e(LES["wedstrijd"])}</div><div class="k" style="font-size:66px;margin-top:6px">{e(LES["titel"])}</div></div>
<div style="position:absolute;right:30px;top:50px">{chips}</div>
<div style="position:absolute;left:{FX}px;top:{FY+771+40}px;width:1440px;height:4px;background:#333"></div>{dots}
<div style="position:absolute;left:{FX+1440+28}px;top:{FY}px;width:{1920-FX-1440-56}px;height:771px">{rechts}</div>'''

def svg(stop, antwoord=False, licht=True):
    o = [f'<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><defs><mask id="m"><rect x="0" y="0" width="1920" height="1080" fill="white"/>']
    for x, y, r in stop.get('licht', []):
        X, Y = p(x, y); o.append(f'<circle cx="{X}" cy="{Y}" r="{r*SC}" fill="black"/>')
    o.append('</mask><marker id="pk" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>')
    for n, k in KLEUR.items():
        o.append(f'<marker id="p{n}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{k}"/></marker>')
    o.append('</defs>')
    if licht and stop.get('licht'):
        o.append(f'<rect x="{FX}" y="{FY}" width="1440" height="771" fill="rgba(0,0,0,.55)" mask="url(#m)"/>')
    if antwoord and stop.get('kegel'):
        pts = ' '.join(f'{p(x, y)[0]},{p(x, y)[1]}' for x, y in stop['kegel'])
        o.append(f'<polygon points="{pts}" fill="rgba(255,210,63,.28)" stroke="#ffd23f" stroke-width="2" stroke-dasharray="8 6"/>')
        kx = sum(p(x, y)[0] for x, y in stop['kegel']) / 3; ky = sum(p(x, y)[1] for x, y in stop['kegel']) / 3
        o.append(f'<text x="{kx}" y="{ky}" text-anchor="middle" fill="#ffd23f" style="font:800 26px K;text-transform:uppercase;paint-order:stroke;stroke:#000;stroke-width:5px">kijkrichting</text>')
    if antwoord:
        for x1, y1, x2, y2, soort in stop.get('pijlen', []):
            A, B = p(x1, y1); C, D = p(x2, y2)
            k = {'pass': 'wit', 'voorzet': 'wit', 'loop': 'turquoise', 'dribbel': 'oranje'}[soort]
            dash = {'pass': '14 10', 'voorzet': '10 8', 'loop': '', 'dribbel': '4 8'}[soort]
            o.append(f'<line x1="{A}" y1="{B}" x2="{C}" y2="{D}" stroke="{KLEUR[k]}" stroke-width="6" stroke-linecap="round" {"stroke-dasharray=%s" % repr(dash) if dash else ""} marker-end="url(#p{k})"/>')
    for ring in stop.get('ringen', []):
        x, y, r, kl, tekst = ring[:5]; onder = len(ring) > 5
        X, Y = p(x, y); k = KLEUR[kl]
        o.append(f'<ellipse cx="{X}" cy="{Y+r*SC*0.55}" rx="{r*SC*1.15}" ry="{r*SC*0.45}" fill="none" stroke="{k}" stroke-width="5"/>')
        if tekst:
            o.append(f'<text x="{X}" y="{Y + r*SC*2.1 if onder else Y - r*SC*1.25}" text-anchor="middle" fill="{k}" style="font:800 26px K;text-transform:uppercase;paint-order:stroke;stroke:#000;stroke-width:5px">{e(tekst)}</text>')
    o.append('</svg>')
    return ''.join(o)

def blok(label, tekst, groot=True, kleur='#ff6600'):
    return f'<div style="margin-bottom:34px"><div class="label" style="color:{kleur}">{e(label)}</div><div style="font:600 {38 if groot else 32}px/1.22 T;margin-top:10px">{e(tekst)}</div></div>'

def pagina(binnen): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{binnen}</body></html>'

def kaart(binnen):  # volledig scherm, ondoorzichtig
    return pagina(f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 75% 30%,#2a2d33,#111214 70%)"></div>{binnen}')

def veldje():
    # mini-veld: verdediger kijkt naar de bal, loper in de dode hoek
    return '''<svg width="760" height="520" viewBox="0 0 760 520" style="position:absolute;right:120px;top:260px"><rect x="10" y="10" width="740" height="500" rx="10" fill="none" stroke="#3a3f46" stroke-width="3"/>
<rect x="520" y="130" width="230" height="260" fill="none" stroke="#3a3f46" stroke-width="3"/><polygon points="360,250 690,120 690,420" fill="rgba(255,210,63,.18)" stroke="#ffd23f" stroke-dasharray="8 6" stroke-width="2"/>
<polygon points="360,250 120,90 120,410" fill="rgba(46,230,214,.12)"/><text x="150" y="470" fill="#2ee6d6" style="font:600 24px T">uit het zicht</text><text x="560" y="460" fill="#ffd23f" style="font:600 24px T">kijkrichting</text>
<circle cx="680" cy="270" r="14" fill="#fff"/><circle cx="360" cy="250" r="26" fill="#fff"/><circle cx="230" cy="215" r="26" fill="#ff6600"/>
<path d="M230 215 Q 380 160 560 230" fill="none" stroke="#2ee6d6" stroke-width="6" marker-end="url(#a)"/><defs><marker id="a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2ee6d6"/></marker></defs>
<text x="360" y="300" text-anchor="middle" fill="#ccc" style="font:600 22px T">verdediger</text><text x="230" y="270" text-anchor="middle" fill="#ff9a55" style="font:600 22px T">jij</text></svg>'''

# ---------- overlays maken ----------
ov = {}
ov['teaser1'] = kaart(f'<div style="position:absolute;left:120px;top:250px"><div class="label">Themales · inzichtelijke vaardigheid A20</div><div class="k" style="font-size:190px;margin-top:20px">{e(LES["titel"])}</div><div style="font:600 46px T;margin-top:30px;color:#ff6600">{e(LES["ondertitel"])}</div></div>{veldje()}')
ov['teaser2'] = kaart(f'<div style="position:absolute;left:120px;top:250px"><div class="label">Themales · inzichtelijke vaardigheid A20</div><div class="k" style="font-size:190px;margin-top:20px">{e(LES["titel"])}</div><div style="font:600 46px T;margin-top:30px;color:#ff6600">{e(LES["ondertitel"])}</div><div style="font:600 56px/1.2 T;margin-top:110px;max-width:900px">{e(LES["teaservraag"])}</div></div>{veldje()}')
ov['kijkeerst'] = pagina(kader(0, blok('1 · Kijk eerst', 'Nog geen uitleg. Kijk de hele aanval.') + blok('Daarna', 'Wat valt je op? Vertel het je maat.', False, '#9aa')))
for i, s in enumerate(LES['stops']):
    kop = f'<div class="label" style="margin-bottom:26px;color:#9aa">Stop {i+1} van {len(LES["stops"])} · {e(s["naam"])}</div>'
    hint = '<div style="position:absolute;bottom:0;font:600 24px T;color:#9aa;border-top:2px solid #333;padding-top:16px">❚❚ Zet op pauze en bespreek</div>'
    ov[f'stop{i}a'] = pagina(kader(1, kop + blok('Kijk', s['kijk']) + hint, i) + svg(s))
    ov[f'stop{i}b'] = pagina(kader(1, kop + blok('Kijk', s['kijk']) + blok('Denk verder', s['denk'], False, '#2ee6d6') + hint, i) + svg(s))
    ov[f'ant{i}'] = pagina(kader(2, f'<div class="label" style="margin-bottom:26px;color:#9aa">Terugkijken · {e(s["naam"])}</div>' + blok('Wat je kon zien', s['antwoord'], True, '#ffd23f'), i) + svg(s, antwoord=True, licht=False))
ov['speel'] = pagina(kader(1, blok('2 · Stoppen', 'We kijken opnieuw en stoppen op vier momenten.') + blok('Volg', 'Nummer 18 en de loper in het midden.', False, '#2ee6d6')))
ov['traag'] = pagina(kader(2, blok('3 · Terugkijken', 'Vertraagd, met wat je kon zien.', True, '#ffd23f')))
ov['anders'] = kaart(f'<div style="position:absolute;left:120px;top:110px;width:1680px"><div class="label">Geen vast patroon</div><div class="k" style="font-size:110px;margin:16px 0 50px">Kies anders als…</div>' +
    ''.join(f'<div style="display:grid;grid-template-columns:720px 1fr;gap:40px;padding:30px 0;border-top:2px solid #333"><div style="font:600 40px/1.25 T">{e(a)}</div><div style="font:600 40px/1.25 T;color:#2ee6d6">→ {e(b)}</div></div>' for a, b in LES['anders']) + '</div>')
m = LES['meenemen']
ov['meenemen'] = kaart(f'<div style="position:absolute;left:120px;top:100px;width:1680px"><div class="label">4 · Meenemen naar het veld</div><div class="k" style="font-size:120px;margin:16px 0 30px">{e(LES["titel"])}</div><div style="font:600 46px/1.3 T;color:#ff6600;max-width:1500px">{e(m["kern"])}</div>' +
    ''.join(f'<div style="display:flex;gap:30px;align-items:baseline;padding:22px 0;border-top:2px solid #333;margin-top:{40 if i == 0 else 0}px"><span class="k" style="font-size:60px;color:#ff6600">0{i+1}</span><span style="font:600 44px T">{e(q)}</span></div>' for i, q in enumerate(m['vragen'])) +
    f'<div style="margin-top:40px;font:600 32px T;color:#9aa">{e(m["veld"])}</div></div>')

import tempfile
tmp = UIT / 'overlays'; tmp.mkdir(exist_ok=True)
js = tmp / 'render.js'
js.write_text('''const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
 for (const f of fs.readdirSync(process.argv[2]).filter(f => f.endsWith('.html'))) { await p.goto('file://' + path.join(process.argv[2], f)); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(process.argv[2], f.replace('.html', '.png')), omitBackground: true }); } await b.close(); })();''')
for n, h in ov.items():
    (tmp / f'{n}.html').write_text(h)
subprocess.run(['node', str(js), str(tmp)], check=True)

# ---------- video in stukken ----------
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '25']
BG = 'color=c=0x16181c:s=1920x1080:r=25'
stukken = []
def kaartstuk(naam, png, duur, png2=None, wissel=None):
    uit = UIT / f'{len(stukken):02d}_{naam}.mp4'
    if png2:
        ff('-loop', '1', '-t', str(duur), '-i', str(tmp / png), '-loop', '1', '-t', str(duur), '-i', str(tmp / png2), '-filter_complex',
           f"[0][1]overlay=enable='gte(t,{wissel})',fade=t=in:st=0:d=0.4,format=yuv420p", *ENC, '-t', str(duur), str(uit))
    else:
        ff('-loop', '1', '-t', str(duur), '-i', str(tmp / png), '-vf', 'fade=t=in:st=0:d=0.4,format=yuv420p', *ENC, '-t', str(duur), str(uit))
    stukken.append(uit)
def speelstuk(naam, van, tot, png, traag=1.0):
    uit = UIT / f'{len(stukken):02d}_{naam}.mp4'
    duur = (tot - van) * traag
    ff('-f', 'lavfi', '-i', BG, '-ss', str(van), '-t', str(tot - van), '-i', BRON, '-i', str(tmp / png), '-filter_complex',
       f'[1:v]setpts={traag}*(PTS-STARTPTS),crop=1920:1028:0:0,scale=1440:771[v];[0][v]overlay={FX}:{FY}:shortest=1[a];[a][2]overlay,format=yuv420p', *ENC, '-t', str(duur), str(uit))
    stukken.append(uit)
def stilstuk(naam, t, png, duur, png2=None, wissel=None):
    uit = UIT / f'{len(stukken):02d}_{naam}.mp4'
    beeld = UIT / f'still_{t}.png'
    ff('-ss', str(t), '-i', BRON, '-frames:v', '1', str(beeld))
    extra = ['-loop', '1', '-t', str(duur), '-i', str(tmp / png2)] if png2 else []
    fc = f'[1]crop=1920:1028:0:0,scale=1440:771[v];[0][v]overlay={FX}:{FY}[a];[a][2]overlay[b]'
    fc += f";[b][3]overlay=enable='gte(t,{wissel})',format=yuv420p" if png2 else ';[b]format=yuv420p'
    ff('-f', 'lavfi', '-t', str(duur), '-i', BG, '-loop', '1', '-t', str(duur), '-i', str(beeld), '-loop', '1', '-t', str(duur), '-i', str(tmp / png), *extra,
       '-filter_complex', fc, *ENC, '-t', str(duur), str(uit))
    stukken.append(uit)

a, b = LES['clip']
kaartstuk('teaser', 'teaser1.png', 7, 'teaser2.png', 2.6)
speelstuk('kijkeerst', a, b, 'kijkeerst.png')
vorige = 2.0
for i, s in enumerate(LES['stops']):
    speelstuk(f'naar{i}', vorige, s['t'], 'speel.png' if i == 0 else f'stop{i-1}b.png'.replace(f'stop{i-1}b', 'speel'))
    stilstuk(f'stop{i}', s['t'], f'stop{i}a.png', 10, f'stop{i}b.png', 4)
    vorige = s['t']
speelstuk('uitloop', vorige, b, 'speel.png')
vorige = 3.5
for i, s in enumerate(LES['stops']):
    speelstuk(f'traag{i}', vorige, s['t'], 'traag.png', 2.0)
    stilstuk(f'ant{i}', s['t'], f'ant{i}.png', 6)
    vorige = s['t']
speelstuk('traagslot', vorige, b, 'traag.png', 2.0)
kaartstuk('anders', 'anders.png', 9)
kaartstuk('meenemen', 'meenemen.png', 11)
lijst = UIT / 'lijst.txt'; lijst.write_text(''.join(f"file '{s.name}'\n" for s in stukken))
eind = UIT / f'Themales_{LES["titel"].replace(" ", "_")}.mp4'
ff('-f', 'concat', '-safe', '0', '-i', str(lijst), '-c', 'copy', '-movflags', '+faststart', str(eind))
print('klaar:', eind)
