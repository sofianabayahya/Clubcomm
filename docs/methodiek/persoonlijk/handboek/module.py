# Voorstel Spoor 1 — module Derde man (M-F4) als PDF, uit het methodiekregister. Gebruik: python3 module.py ; BRON=module-derde-man.html node pdf.js
from bouw import REG, V, veld, e, HIER, vaardigheid, kopw, praktijkkaart, CSS
M = next(m for m in REG['modules'] if m['id'] == 'M-F4')
S = REG['themalessen'][0]['situatie']
sit = lambda nadruk=(), w=300: veld(S['spelers'], S['tegen'], bal=S['bal'], pijlen=S['pijlen'], w=w, deel=S['deel'], nadruk=nadruk)

def overzicht(pnr):
    sj = ''.join(f'<li><span class="st {"ok" if KLAAR.get(x, True) else "open"}">{"✓" if KLAAR.get(x, True) else "○"}</span>{e(x)}{"" if KLAAR.get(x, True) else " <i>(nog te zoeken)</i>"}</li>' for x in M['sjabloon'])
    return f'''<section class="pagina">{kopw('Module Derde man', pnr)}
<p class="eyebrow">Module · familie {M["familie"]} · standaard voor alle modules · concept</p><h2 class="paginatitel">Derde man</h2>
<p class="lead">{e(M["kern"])}</p>
<div class="kader"><h3>Wat zit er in elke module</h3><ol class="checklist">{sj}</ol></div>
<p class="bron">Deze module legt de vorm vast. Elke andere familie (F1–F11) wordt op dezelfde manier gevuld.</p></section>'''

def drie_rollen(pnr):
    rij = ''.join(f'<tr><td class="c">{r["code"]}</td><td><b>{e(r["rol"])}</b> ({r["nr"]})<small>{e(V[r["code"]]["naam"])}</small></td><td>{e(r["beslissing"])}</td><td>“{e(V[r["code"]]["trainer"]["coachvraag"])}”</td></tr>' for r in M['rollen'])
    return f'''<section class="pagina">{kopw('Module Derde man · de kern', pnr)}
<p class="eyebrow">Eén situatie</p><h2 class="paginatitel">Drie rollen</h2>
<figure class="breed">{sit(nadruk=(3, 6, 8), w=640)}<figcaption>3 kan de 8 niet direct bereiken: de jager staat in de lijn. 6 staat met zijn rug naar het doel, met druk in zijn rug. 8 vertrekt terwijl de bal naar 6 rolt.</figcaption></figure>
<table class="tabel rollen"><thead><tr><th>Code</th><th>Rol</th><th>De beslissing</th><th>Coachvraag</th></tr></thead><tbody>{rij}</tbody></table></section>'''

def anders_en_vormen(pnr):
    kol = ''.join(f'<div class="kader"><h3>{c} {e(V[c]["naam"])}</h3><ul>{"".join(f"<li>{e(a)}</li>" for a in V[c]["eigen_1_3"]["anders_als"])}</ul></div>' for c in ('A08', 'A12', 'A04'))
    vr = ''.join(f'<tr><td><b>{e(x["situatie"])}</b></td><td>{e(x["rollen"])}</td><td>{e(x["accent"])}</td></tr>' for x in M['verschijningsvormen'])
    return f'''<section class="pagina">{kopw('Module Derde man · keuzes en vormen', pnr)}
<p class="eyebrow">Geen vast patroon</p><h2 class="paginatitel klein">Kies anders als…</h2>
<div class="drie anders">{kol}</div>
<h2 class="paginatitel klein" style="margin-top:8mm">Vijf verschijningsvormen</h2>
<p class="lead">De betekenis blijft hetzelfde, de plek en de spelers veranderen. Daarom is er geen nieuwe vaardigheid per plek nodig.</p>
<table class="tabel"><thead><tr><th>Situatie</th><th>Rollen (voorbeeld)</th><th>Accent</th></tr></thead><tbody>{vr}</tbody></table></section>'''

def beelden(pnr):
    b = M['beelden']
    rij = ''.join(f'<tr><td class="c">{x["nr"]}</td><td><b>{e(x["soort"])}</b></td><td>{e(x["moet_zien"])}</td><td><span class="chip ontbreekt">nog zoeken</span></td></tr>' for x in b['eisen'])
    return f'''<section class="pagina">{kopw('Module Derde man · beelden en zaterdag', pnr)}
<p class="eyebrow">Beeldbibliotheek</p><h2 class="paginatitel klein">Drie beelden</h2>
<p class="lead"><b>{e(b["regel"])}</b></p>
<table class="tabel"><thead><tr><th>#</th><th>Soort</th><th>Wat je moet zien</th><th>Status</th></tr></thead><tbody>{rij}</tbody></table>
<div class="kader"><h3>Camera en gebruik</h3><p>{e(b["camera"])}</p></div>
<h2 class="paginatitel klein" style="margin-top:8mm">Training en zaterdag</h2>
<div class="twee"><div class="kader"><h3>Training</h3><p>Praktijkkaart {M["training"]["praktijkkaart"]} · <b>{e(M["training"]["titel"])}</b> (volgende pagina's). Themales: <b>Eén situatie, drie rollen</b> (dia's).</p></div>
<div class="kader"><h3>Zaterdag</h3><p>{e(M["zaterdag"])}</p></div></div></section>'''

MOMENT = {'A08': 'De 3 kan de 8 niet direct bereiken: de jager staat in de lijn. De 6 kan wel ontvangen en ziet de 8.',
          'A12': 'De 6 krijgt de bal met zijn rug naar het doel; zijn tegenstander zit vlak achter hem. De 8 staat schuin vrij.',
          'A04': 'De 8 is afgeschermd voor de 3. De 6 kan wel ontvangen; de 8 vertrekt terwijl de bal naar de 6 rolt.'}
KLAAR = {'Drie beelden: basis, andere situatie, tegenvoorbeeld': False}
blok = next(b for b in REG['praktijkblokken'] if b['p'] == M['training']['praktijkkaart'])
pag = [overzicht(1), drie_rollen(2)]
n = 3
for r in M['rollen']:
    pag.append(vaardigheid(r['code'], n, tekening=S, nadruk=(r['nr'],), moment=MOMENT[r['code']])); n += 2
pag += [anders_en_vormen(n), beelden(n + 1), praktijkkaart(blok, n + 2)]
EXTRA = '''.checklist .st{font-weight:800;color:var(--oranje)}.checklist .st.open{color:var(--zacht)}.tabel.rollen td{font-size:10pt;padding:2.4mm 2mm}.tabel.rollen small{display:block;color:var(--zacht);font-size:8.5pt}.drie.anders{grid-template-columns:repeat(3,1fr);gap:3mm}.drie.anders .kader{margin-top:2mm}.drie.anders li{font-size:9.3pt}.drie.anders h3{font-size:9.5pt}'''
(HIER / 'module-derde-man.html').write_text(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Module Derde man</title><style>{CSS}{EXTRA}</style></head><body>{"".join(pag)}</body></html>')
print('module-derde-man.html:', n + 3, "pagina's")
