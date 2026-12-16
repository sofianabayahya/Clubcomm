# Voorstel Spoor 1 — themales-dia's (16:9) uit het methodiekregister. Gebruik: python3 themales.py ; BRON=themales-derde-man.html node pdf-dia.js
import pathlib
from bouw import REG, V, veld, e, HIER
L = REG['themalessen'][0]
CSS = (HIER / 'stijl-dia.css').read_text()

def kop(sectie, nr, trainer=False):
    return (f'<div class="kopregel"><span><b>Themales</b> · {e(L["cluster"])} · {e(sectie)}</span><span>Leerlijn Sofian · concept</span></div>'
            f'<div class="voetregel"><span>Eigen uitgave · opzet naar de lesvorm van AZ, eigen tekst</span><span>{nr}</span></div>')

def sit(nadruk=(), w=520):
    s = L['situatie']; return veld(s['spelers'], s['tegen'], bal=s['bal'], pijlen=s['pijlen'], w=w, deel=s['deel'], nadruk=nadruk)

def titel():
    return f'''<section class="dia titeldia">{kop('start', 1)}<h1>{e(L["titel"])}</h1>
<p class="zin">{e(L["lesdoel"])}</p><p class="zin"><b>{L["duur_min"]} minuten</b> · kijken · vertellen · lezen · koppelen</p></section>'''

def kijkwijzer():
    k = ''.join(f'<div><span class="n">{i+1}</span><b>{e(a)}</b><span>{e(b)}</span></div>' for i, (a, b) in enumerate(L['kijkpunten']))
    return f'<section class="dia">{kop("kijkwijzer", 2)}<h2>Wat zie je?</h2><p class="zin">Kijk bij elke clip naar deze vijf punten. Vertel het je maat.</p><div class="kijk">{k}</div></section>'

def clip():
    ch = ''.join(f'<span><b>{i+1}</b> {e(a)}</span>' for i, (a, _) in enumerate(L['kijkpunten']))
    return f'''<section class="dia">{kop("clip 1 tot en met 5", 3)}<h2>Clip 1 van 5</h2>
<div class="clipvak">Hier komt het fragment (10–20 seconden)<br>Zet stil bij de eerste pass. Daarna nog een keer afspelen.</div>
<div class="chips">{ch}</div></section>'''

def meenemen():
    return f'''<section class="dia">{kop("mijn meenemen", 4)}<h2>Mijn meenemen</h2>
<p class="groot">Schrijf in één zin wat jij hebt gezien. <b style="color:var(--oranje)">Nog zonder de kaart.</b><br>Wie had de bal, wie hielp, en wat gebeurde er daarna?</p>
<div class="schrijf"><div></div><div></div></div></section>'''

def kaart(code, nr):
    k = L['kaarten'][code]; v = V[code]
    b = ''.join(f'<div class="balk"><i></i><div><b>{e(t)}</b><span>{e(s)}</span></div></div>' for t, s in k['balken'])
    b += f'<div class="balk anders"><i></i><div><b>Kies anders als…</b><span>{e(k["anders"])}</span></div></div>'
    z = k['zin']
    return f'''<section class="dia">{kop(f"kaart {code}", nr)}<div class="twee"><div>
<h2>{e(v["naam"])}</h2><p class="zin">{e(z[0])}<b>{e(z[1])}</b>{e(z[2])}</p><span class="rol">Rol: {e(k["rol"])} ({k["nr"]})</span>{sit(nadruk=(k["nr"],))}</div>
<div class="scheiding meenemen"><h3>Wat neem je mee?</h3>{b}</div></div></section>'''

def koppelen(nr):
    rij = ''.join(f'<tr><td><b>Clip {c["nr"]}</b></td><td class="vak">nr. …</td><td class="vak">nr. …</td><td class="vak">nr. …</td><td class="vak">ja / nee: …</td></tr>' for c in L['clips'])
    return f'''<section class="dia">{kop("koppelen", nr)}<h2>Wie was wie?</h2>
<p class="zin" style="max-width:1100px">Eén clip kan alle drie de kaarten laten zien. Vul per clip in welke speler welke rol had. Ging het goed? Zo niet: welke keuze was beter?</p>
<table class="koppel"><thead><tr><th></th><th>A08 Passer</th><th>A12 Tussenstation</th><th>A04 Derde man</th><th>Goed gegaan?</th></tr></thead><tbody>{rij}</tbody></table></section>'''

def veldwerk(nr):
    return f'''<section class="dia">{kop("deze week op het veld", nr)}<div class="twee"><div><h2>Deze week<br>op het veld</h2>
<p class="zin">{e(L["veld"])}</p><p class="groot" style="color:var(--oranje)">“{e(L["coachvraag_veld"])}”</p>
<p class="zin">Neem je eigen zin mee. Klopt hij na de training nog?</p></div><div>{sit(nadruk=(3, 6, 8))}</div></div></section>'''

def lesplan(nr):
    lp = ''.join(f'<tr><td>{a}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in L['lesplan'])
    cl = ''.join(f'<li><b>Clip {c["nr"]} · {e(c["doel"])}:</b> {e(c["zoek"])}</li>' for c in L['clips'])
    rg = ''.join(f'<li>{e(r)}</li>' for r in L['regels'])
    return f'''<section class="dia">{kop("voor de trainer", nr)}<h2>Lesplan <span class="label">Alleen voor de trainer</span></h2>
<div class="twee" style="grid-template-columns: 600px 1fr; gap: 40px; height:auto"><div><table class="lesplan">{lp}</table></div>
<div><b>Zoek deze vijf clips</b><ul class="klein">{cl}</ul><b style="display:block;margin-top:12px">Afspraken</b><ul class="klein">{rg}</ul></div></div></section>'''

dias = [titel(), kijkwijzer(), clip(), meenemen()]
n = 5
for c in L['codes']:
    dias.append(kaart(c, n)); n += 1
dias += [koppelen(n), veldwerk(n + 1), lesplan(n + 2)]
(HIER / 'themales-derde-man.html').write_text(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Themales Derde man</title><style>{CSS}</style></head><body>{"".join(dias)}</body></html>')
print(len(dias), "dia's")
