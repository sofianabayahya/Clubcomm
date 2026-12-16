# Voorstel Spoor 1 — stijlvoorbeeld handboek Leerlijn Sofian (versie 1.3, concept)
# Maakt voorbeeld.html uit het methodiekregister (één inhoudsbron). PDF: node pdf.js
import json, html, pathlib
HIER = pathlib.Path(__file__).parent
REG = json.loads((HIER.parent / 'register' / 'methodiekregister.json').read_text())
V = REG['vaardigheden']
e = html.escape

# ---------- veldtekening (SVG): eigen ploeg rood met nummer, tegenstander lichtblauw zonder nummer ----------
def veld(spelers, tegen, bal=None, pijlen=(), w=300, deel=None, vakken=(), nadruk=()):
    # coördinaten in meters: x 0–68, y 0–105, eigen doel onder; deel=(y0,y1) toont een deel van het veld
    y0, y1 = deel or (0, 105)
    s = w / 68
    h = (y1 - y0) * s
    P = lambda x, y: (x * s, (y - y0) * s)
    o = [f'<svg viewBox="0 0 {w:.0f} {h:.0f}" width="100%" role="img" class="veld">']
    o.append(f'<rect width="{w}" height="{h}" fill="var(--gras)"/>')
    for i in range(0, 105, 7):
        if i % 14 == 0:
            a, b = P(0, i); o.append(f'<rect x="0" y="{b:.1f}" width="{w}" height="{7*s:.1f}" fill="var(--gras2)"/>')
    lijn = 'fill="none" stroke="var(--kalk)" stroke-width="1.4" opacity=".85"'
    a, b = P(1, 1); c, d = P(67, 104)
    o.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{c-a:.1f}" height="{d-b:.1f}" {lijn}/>')
    mx, my = P(34, 52.5); o.append(f'<line x1="{a:.1f}" y1="{my:.1f}" x2="{c:.1f}" y2="{my:.1f}" {lijn}/><circle cx="{mx:.1f}" cy="{my:.1f}" r="{9.15*s:.1f}" {lijn}/>')
    for yy, dy in ((1, 1), (104, -1)):
        x0, yA = P(13.8, yy); x1, yB = P(54.2, yy + dy * 16.5)
        o.append(f'<rect x="{x0:.1f}" y="{min(yA,yB):.1f}" width="{x1-x0:.1f}" height="{abs(yB-yA):.1f}" {lijn}/>')
    for (vx, vy, vw, vh, label) in vakken:
        a, b = P(vx, vy); o.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{vw*s:.1f}" height="{vh*s:.1f}" fill="rgba(255,255,255,.10)" stroke="var(--kalk)" stroke-width="1.6" stroke-dasharray="5 4"/>')
        o.append(f'<text x="{a+5:.1f}" y="{b+14:.1f}" class="vaklabel">{e(label)}</text>')
    for (x1, y1_, x2, y2, soort) in pijlen:
        A, B = P(x1, y1_); C, D = P(x2, y2)
        stijl = {'pass': 'stroke="var(--kalk)" stroke-width="2.4"', 'loop': 'stroke="var(--geel)" stroke-width="2.4" stroke-dasharray="6 5"',
                 'dribbel': 'stroke="var(--cyaan)" stroke-width="2.2" stroke-dasharray="2 4"'}[soort]
        kleur = {'pass': 'var(--kalk)', 'loop': 'var(--geel)', 'dribbel': 'var(--cyaan)'}[soort]
        o.append(f'<line x1="{A:.1f}" y1="{B:.1f}" x2="{C:.1f}" y2="{D:.1f}" {stijl} marker-end="url(#pk-{soort})"/>')
        o.append(f'<defs><marker id="pk-{soort}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{kleur}"/></marker></defs>')
    for (x, y) in tegen:
        A, B = P(x, y); o.append(f'<circle cx="{A:.1f}" cy="{B:.1f}" r="{min(max(6,2.3*s),8):.1f}" fill="var(--tegen)" stroke="#fff" stroke-width="1.5"/>')
    for (x, y, nr) in spelers:
        A, B = P(x, y); r = min(max(8, 2.7 * s), 9.5)
        if nr in nadruk: o.append(f'<circle cx="{A:.1f}" cy="{B:.1f}" r="{r+5:.1f}" fill="none" stroke="#fff" stroke-width="2.6"/>')
        o.append(f'<circle cx="{A:.1f}" cy="{B:.1f}" r="{r:.1f}" fill="var(--rood)" stroke="#fff" stroke-width="1.6"/><text x="{A:.1f}" y="{B+4:.1f}" class="nr">{e(str(nr))}</text>')
    if bal:
        A, B = P(*bal); o.append(f'<circle cx="{A+7:.1f}" cy="{B+7:.1f}" r="3.6" fill="#fff" stroke="#111" stroke-width="1.2"/>')
    o.append('</svg>')
    return ''.join(o)

LEGENDA = '''<div class="legenda"><span><i class="sw rood"></i>Eigen ploeg (rol + nummer)</span><span><i class="sw blauw"></i>Tegenstander</span>
<span><i class="ln pass"></i>Pass</span><span><i class="ln loop"></i>Loopactie</span><span><i class="ln drib"></i>Dribbel</span></div>'''

def rolnaam(nr):
    return REG['posities'].get(str(nr), str(nr))

# ---------- pagina's ----------
def kop(sectie, pnr):
    return f'<header class="kop"><span>{e(sectie)}</span><span>Leerlijn Sofian · O12–O13</span></header><footer class="voet"><span>Concept 1.3 · te controleren door Sofian</span><span>{pnr}</span></footer>'

def omslag():
    tek = veld([(34, 101, 1), (24, 88, 4), (44, 88, 3), (62, 74, 2), (6, 74, 5), (40, 72, 6), (22, 62, 8), (36, 50, 10), (60, 46, 7), (8, 46, 11), (34, 34, 9)],
               [(32, 76), (46, 64), (26, 52), (40, 57), (18, 40), (50, 40), (34, 26), (10, 60), (58, 62), (34, 12)],
               bal=(44, 88), pijlen=[(44, 88, 40, 73.5, 'pass'), (22, 62, 30, 66, 'loop')], w=330)
    return f'''<section class="pagina omslag"><div class="omslag-tekst">
<p class="eyebrow">Opleidingshandboek · O12 naar O13 · van 8 tegen 8 naar 11 tegen 11</p>
<h1>Leerlijn<br>Sofian</h1>
<p class="ondertitel">Spelers die zien waar de druk vandaan komt, een oplossing durven kiezen en elkaar helpen als het misgaat.</p>
<p class="versie">Versie 1.3 · concept · stijlvoorbeeld</p><p class="colofon">Eigen uitgave · geen uitgave van de KNVB</p></div>
<div class="omslag-veld">{tek}<p class="bijschrift"><b>A04 Derde man worden</b> · 8 komt vrij terwijl de bal naar 6 rolt.</p></div></section>'''

def inhoud():
    hfd = [('1', 'Waar deze leerlijn vandaan komt', 'DCG, AZ, de KNVB-opleidingen en eigen doorontwikkeling'),
           ('2', 'Mijn opleidingsvisie', 'Initiatief, lef in het duel en elkaar helpen'),
           ('3', 'Speelwijze en posities', 'Van 1-2-3-2 naar 1-3-4-3, met internationale positienamen'),
           ('4', 'Het spel ontleden', 'Van voetbalprobleem naar handeling, in twee richtingen'),
           ('5', 'Acht voetbalproblemen', 'P1–P8, met wedstrijdbeeld en zaterdagobservatie'),
           ('6', 'Zeven hoofdvaardigheden en collectief verdedigen', 'Individuele handelingen naast collectieve verantwoordelijkheden'),
           ('7', 'Vierenvijftig inzichtelijke vaardigheden', '53 vastgelegd en 1 concept, in clusters'),
           ('8', 'Zo ontwerp ik een training', 'Twee trainingsmodellen en de beslisboom'),
           ('9', 'Ontwikkeling volgen', 'Vijf statussen, los van de vijf leerniveaus'),
           ('10', 'Teamkompas en begeleiding', 'Van de spelers zelf'),
           ('11', 'Jaarplanning en dekking', 'Iedere vaardigheid gekoppeld aan weken, problemen en lessen'),
           ('12', 'Een andere club gebruikt de leerlijn', 'Wat blijft, wat lokaal mag veranderen'),
           ('', 'Verantwoording en bronnen', 'Eigen keuzes, bronnen en wat (nog) niet is aangetoond')]
    rijen = ''.join(f'<li><span class="hnr">{n}</span><span><b>{e(t)}</b><small>{e(s)}</small></span></li>' for n, t, s in hfd)
    uitg = [('Opleidingshandboek', 'TD, HJO, trainers', '60–80 p.'), ('Voetbalencyclopedie', 'trainers, opleiders', '110–150 p.'),
            ('Praktijkhandboek', 'trainers op het veld', '50–80 p.'), ('Spelersboek', 'O12–O13', '30–50 p.'),
            ('Onderzoeks- en ontwikkelregister', 'Sofian, reviewers', 'doorlopend'), ('Internationale presentatie', 'clubs, commissies', '15–25 dia\'s')]
    u = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in uitg)
    return f'''<section class="pagina">{kop('Inhoud', 2)}
<h2 class="paginatitel">Inhoud</h2><ol class="inhoud">{rijen}</ol>
<div class="kader"><h3>Eén bron, zes uitgaven</h3><p>Alle uitgaven komen uit hetzelfde <b>methodiekregister</b>. Verandert een begrip, dan verandert het overal tegelijk.</p>
<table class="tabel"><thead><tr><th>Uitgave</th><th>Voor wie</th><th>Richtlijn</th></tr></thead><tbody>{u}</tbody></table></div></section>'''

def twee_lagen():
    return f'''<section class="pagina">{kop('7 · Vierenvijftig inzichtelijke vaardigheden', 3)}
<p class="eyebrow">Zo lees je een vaardigheid</p><h2 class="paginatitel">De trainer weet.<br>De speler ontdekt.</h2>
<p class="lead">Elke vaardigheid heeft twee lagen. De trainer kent de details, zodat hij oefenomstandigheden kan maken waarin het moment vanzelf ontstaat. De speler krijgt een beeld en vragen. De oplossing vindt hij zelf.</p>
<div class="lagen"><div class="laag trainer"><h3>De trainer weet</h3><ol>
<li><b>Definitie en betekenis</b> wat bedoelen we precies?</li><li><b>Spelbedoeling</b> wat willen we ermee bereiken?</li>
<li><b>Herkenningssignalen</b> wat zie je op het veld vóór het moment?</li><li><b>Handelingsaccenten</b> de details van de uitvoering</li>
<li><b>Mogelijke oplossingen</b> meer dan één, ook buiten de kaart</li><li><b>Observatiecriteria</b> telt als gelukt, telt ook, tegenvoorbeeld</li></ol></div>
<div class="laag speler"><h3>De speler ontdekt</h3><ol>{''.join(f'<li><b>{e(q)}</b></li>' for q in REG['spelersvragen'])}</ol>
<p class="noot">Er is altijd meer dan één goede oplossing.</p></div></div>
<div class="statusbalk"><h3>Ontwikkeling volgen <small>los van de vijf methodische leerniveaus</small></h3><ol>{''.join(f'<li><span>{s["nr"]}</span><b>{e(s["naam"])}</b><small>{e(s["betekenis"])}</small></li>' for s in REG['ontwikkelstatus_speler'])}</ol></div>
</section>'''

# tekeningen per kaart (coördinaten in meters; eigen doel onder)
TEKENINGEN = {
 'A04': dict(spelers=[(24, 88, 4), (44, 88, 3), (62, 74, 2), (40, 72, 6), (22, 62, 8), (36, 50, 10), (8, 70, 5)], tegen=[(32, 76), (46, 64), (26, 54), (40, 57), (18, 44), (50, 44)],
             bal=(44, 88), pijlen=[(44, 88, 40, 74, 'pass'), (22, 62, 30, 65, 'loop'), (40, 72, 31, 64.5, 'pass')], deel=(38, 98)),
 'A29': dict(spelers=[(60, 42, 7), (38, 46, 10), (34, 24, 9), (46, 58, 8)], tegen=[(56, 35), (42, 27), (28, 28), (40, 52), (20, 38)],
             bal=(60, 42), pijlen=[(60, 42, 64, 25, 'dribbel'), (34, 24, 42, 16, 'loop')], deel=(10, 62)),
 'V01': dict(spelers=[(37, 70, 6), (26, 88, 4), (44, 88, 3), (20, 66, 8), (58, 72, 2)], tegen=[(40, 58), (34, 80), (18, 56), (56, 62), (50, 84)],
             bal=(40, 58), pijlen=[(40, 58, 47, 59, 'dribbel'), (37, 70, 42, 71, 'loop')], deel=(48, 100)),
 'V11': dict(spelers=[(40, 88, 3), (26, 88, 4), (30, 68, 6), (58, 84, 2)], tegen=[(42, 56), (38, 74), (54, 70), (20, 64)],
             bal=(42, 56), pijlen=[(42, 56, 38.5, 72, 'pass'), (40, 88, 39, 78, 'loop'), (26, 88, 34, 91, 'loop')], deel=(48, 100)),
}
SECTIE = {'aanvallen': 'Aanvallen', 'verdedigen': 'Verdedigen'}

CLUSTERTEKST = {
 'Derde man': 'Passer → A08 Derde-mancombinatie · tussenstation → A12 Kaatsen onder druk · derde speler → A04. Dezelfde wedstrijdsituatie, een andere rol en een ander beslismoment.',
 'Lokken': 'A02 Een tegenstander lokken (hoofdbegrip) · A06 Indribbelen om te lokken · A21 Een verdediger lokken in 2 tegen 1. Je lokt om ruimte te maken of af te spelen.',
 'Duel': 'A29 Het duel kiezen. Eigen cluster: het beslismoment is zelf gaan of niet. Verwant: A21 (lokken in 2 tegen 1, waar je ook zelf mag gaan) en H3 Passeren.',
 'Passlijn dicht': 'V01 Passlijn dichtzetten (hoofddefinitie) · V08 Passlijn tussen de linies afsluiten · V22 Eerste voorwaartse pass blokkeren. Hetzelfde idee op een andere plek en een ander moment.',
}

def vaardigheid(code, pnr, tekening=None, nadruk=(), moment=None):
    v = V[code]; x = v['eigen_1_3']; t = tekening or TEKENINGEN[code]
    tek = veld(t['spelers'], t['tegen'], bal=t['bal'], pijlen=t['pijlen'], w=300, deel=t['deel'], nadruk=nadruk)
    bron12 = f'Clubeditie 1.2 p. {v["bron_1_2"]["paginas"][0]}–{v["bron_1_2"]["paginas"][1]}' if v['bron_1_2'] else 'nieuw in 1.3 (concept)'
    tv = x.get('tegenvoorbeeld') or v['tegenvoorbeeld']
    clus = CLUSTERTEKST.get(v['cluster'] or '', '')
    acc = ''.join(f'<li><b>{e(t)}</b> {e(s)}</li>' for t, s in x['accenten'])
    sp = ''.join(f'<li><b>{e(k)}</b><span>{e(q)}</span></li>' for k, q in x['speler'].items())
    hk = ', '.join([v['h_primair']] + v['h_ook'])
    blad1 = f'''<section class="pagina vaardigheidspagina">{kop(f'7 · Inzichtelijke vaardigheden · {SECTIE[v["soort"]]}', pnr)}
<div class="vkop"><span class="code">{code}</span><div><h2>{e(v["naam"])}</h2><p class="meta">{e(v["p_primair"])} {e(REG["voetbalproblemen"][v["p_primair"]])} · {e(hk)} {(' · cluster <b>' + e(v["cluster"]) + '</b>') if v["cluster"] else ''} · rol: {e(rolnaam(x["rolnr"]))}{' · <span class="chip concept">concept</span>' if v['status_code'] == 'concept' else ''}</p></div></div>
<p class="lead">{e(v["betekenis"])}</p>
<div class="raster"><figure>{tek}{LEGENDA}<figcaption><b>Wedstrijdmoment</b> {e(moment or v["trainer"]["wedstrijdmoment"] + ".")}</figcaption></figure>
<div class="laag speler compact"><h3>De speler ontdekt</h3><ol class="vragen">{sp}</ol><p class="noot">Er is meer dan één goede oplossing.</p></div></div>
<div class="kader"><h3>Observatiecriteria</h3><div class="drie"><div><b>Telt als gelukt</b><p>{e(x["gelukt"])}</p></div><div><b>Telt ook</b><p>{e(x["ook"])}</p></div><div><b>Tegenvoorbeeld</b><p>{e(tv)}</p></div></div></div>
<p class="coach">“{e(v["trainer"]["coachvraag"])}”</p>
<p class="bron">Verwant: {e(v["verwant"])} · {bron12}</p></section>'''
    blad2 = f'''<section class="pagina vaardigheidspagina">{kop(f'7 · {code} {v["naam"]} · trainer', pnr + 1)}
<p class="eyebrow">{code} · verdieping voor de trainer</p><h2 class="paginatitel">De trainer weet</h2>
<div class="twee trainerblad"><div><h4>Spelbedoeling</h4><p>{e(x["bedoeling"])}</p><h4>Herkenningssignalen</h4><ul>{''.join(f'<li>{e(s)}</li>' for s in x["signalen"])}</ul>
<h4>Handelingsaccenten</h4><ol class="acc">{acc}</ol></div>
<div><h4>Mogelijke oplossingen</h4><ul>{''.join(f'<li>{e(s)}</li>' for s in x["oplossingen"])}</ul><h4>Zo lok je de keuze uit</h4><p>{e(x["uitlokken"])}</p>
{('<h4>Kies anders als…</h4><ul>' + ''.join(f'<li>{e(a)}</li>' for a in x['anders_als']) + '</ul>') if x.get('anders_als') else f'<h4>Als de situatie verandert</h4><p>{e(v["trainer"]["als_situatie_verandert"])}.</p>'}<h4>Waar ik op let</h4><p>{e(v["trainer"]["waar_ik_op_let"])}</p>
<h4>Oefenvorm en variatie</h4><p>{e(v["trainer"]["oefenvorm"])}. {e(v["trainer"]["variatie"])}.</p></div></div>
{f'<div class="kader"><h3>Cluster {e(v["cluster"])}</h3><p>{e(clus)}</p></div>' if clus else ''}
<p class="bron">Eigen formulering (concept 1.3, te controleren door Sofian). Handelingsaccenten: zie de technische onderbouw in de Voetbalencyclopedie.</p></section>'''
    return blad1 + blad2

# het spelersbeeld toont alleen de situatie, geen looplijn of oplossing
SPELERSBEELD = {
 'A04': dict(spelers=[(44, 88, 3), (40, 72, 6), (22, 62, 8)], tegen=[(32, 76), (26, 54), (46, 64)], bal=(44, 88), pijlen=[(44, 88, 40, 74, 'pass')], deel=(46, 98)),
 'A29': dict(spelers=[(60, 42, 7), (38, 46, 10)], tegen=[(56, 35), (42, 27), (40, 52)], bal=(60, 42), pijlen=[], deel=(14, 62)),
}

def spelerskaart(code, pnr):
    v = V[code]; x = v['eigen_1_3']; t = TEKENINGEN[code]
    sp_ = SPELERSBEELD.get(code, t)
    tek = veld(sp_['spelers'], sp_['tegen'], bal=sp_['bal'], pijlen=sp_['pijlen'], w=300, deel=sp_['deel'])
    naam = v['naam'].split(' ', 1); titel = f'{e(naam[0])}<br>{e(naam[1])}' if len(naam) > 1 else e(v['naam'])
    vr = list(x['speler'].items())
    return f'''<section class="pagina spelerspagina">{kop('Spelersboek · voorbeeld', pnr)}
<p class="eyebrow">Spelerskaart · {code}</p><h2 class="paginatitel groot">{titel}</h2>
<div class="raster"><figure>{tek}<figcaption>{e(x["situatie"])}</figcaption></figure>
<div class="vraagblok">{''.join(f'<div class="vraag"><span>{i+1}</span><div><b>{e(k)}</b><p>{e(q)}</p></div></div>' for i,(k,q) in enumerate(vr[:3]))}</div></div>
<div class="vraagrij">{''.join(f'<div class="vraag"><span>{i+4}</span><div><b>{e(k)}</b><p>{e(q)}</p></div></div>' for i,(k,q) in enumerate(vr[3:]))}</div>
<div class="spelerslint"><b>Na de training</b> Teken op de achterkant wanneer jij vertrok, en waar de bal naartoe ging.</div></section>'''

def praktijk(pnr):
    vakken = [(4, 57, 20, 15, 'Vak 1'), (24, 57, 20, 15, 'Vak 2'), (44, 57, 20, 15, 'Vak 3')]
    sp = [(8, 70, 'K'), (18, 66, 6), (8, 61.5, 8), (28, 70, 'K'), (38, 66, 6), (28, 61.5, 8), (48, 70, 3), (58, 66, 6), (48, 61.5, 8)]
    tg = [(13, 65), (19, 61), (33, 65), (39, 61), (53, 65), (59, 61), (22, 70.5), (42, 70.5)]
    tek = veld(sp, tg, w=640, deel=(54, 74), vakken=vakken)
    rij = [('0–4', 'Uitvoeren', 'Zonder jagers. Beide routes: direct en via de derde man.'), ('4–12', 'Herkennen en kiezen', 'Twee jagers; de jager kiest zelf welke lijn hij sluit.'),
           ('12–24', 'Afstemmen', '2 vakken: (K + 3 aanvallers) tegen 4 verdedigers, tweede bal met een vierde verdediger. 1 starter.')]
    rol = [('Vak 1', 'K (als 3) · 6 · 8 · 2 jagers · 1 wachtende jager', '6'), ('Vak 2', 'K (als 3) · 6 · 8 · 2 jagers · 1 wachtende jager', '6'), ('Vak 3', '3 · 6 · 8 · 2 jagers', '5')]
    return f'''<section class="pagina">{kop('Praktijkhandboek · P2 Vooruitgang creëren', pnr)}
<p class="eyebrow">Praktijkkaart · P-blok · 24 minuten · 15 veldspelers + 2 keepers</p><h2 class="paginatitel">Direct of via<br>de derde man</h2>
<figure class="breed">{tek}<figcaption>Drie vakken van 20 × 15 m met een eindvak van 3 m. Wachtende jagers (lichtblauw, rechtsonder in vak 1 en 2) wisselen na elke start.</figcaption></figure>
<table class="tabel"><thead><tr><th>Vak</th><th>Wie (0–12 min)</th><th>Spelers</th></tr></thead><tbody>{''.join(f'<tr><td><b>{a}</b></td><td>{e(b)}</td><td>{c}</td></tr>' for a,b,c in rol)}<tr class="totaal"><td colspan="2">Totaal</td><td>17</td></tr></tbody></table>
<ol class="tijdlijn">{''.join(f'<li><span class="tijd">{a} min</span><b>{e(b)}</b><p>{e(c)}</p></li>' for a,b,c in rij)}</ol>
<div class="twee klein"><div class="kader"><h3>Ik zeg niets</h3><p>zolang de 8 kan kijken. Ik pas het veld aan als beide lijnen steeds dicht zijn.</p></div>
<div class="kader"><h3>Zaterdag · kijk zonder voor te zeggen</h3><p>Zet stil als de 3 opkijkt. Noteer per poging: begeleid of zonder hulp.</p></div></div>
<p class="bron">Kaarten A04 · A08 · A12 · A01 · V01 · Actief: schatting, nog niet gemeten.</p></section>'''

def register_pagina(pnr):
    rijen = ''
    for c in sorted(V)[:22]:
        v = V[c]; st = v['dekking']['status']
        rijen += f'<tr><td class="c">{c}</td><td>{e(v["naam"])}</td><td>{e(v["p_primair"])}{(" · " + ", ".join(v["p_ook"])) if v["p_ook"] else ""}</td><td>{e(v["h_primair"])}</td><td>{e(v["cluster"] or "—")}</td><td><span class="chip {st}">{st}</span></td></tr>'
    return f'''<section class="pagina">{kop('Methodiekregister · uittreksel', pnr)}
<p class="eyebrow">Eén inhoudsbron</p><h2 class="paginatitel">Methodiekregister</h2>
<p class="lead">Per vaardigheid: probleem, hoofdvaardigheid of collectieve verantwoordelijkheid, cluster en dekking in de planning. Hieruit worden alle uitgaven gemaakt.</p>
<table class="tabel reg"><thead><tr><th>Code</th><th>Vaardigheid</th><th>P</th><th>H</th><th>Cluster</th><th>Dekking</th></tr></thead><tbody>{rijen}</tbody></table>
<p class="bron">Uittreksel (22 van 54). Volledig: register/methodiekregister.json.</p></section>'''

# ================= Werkversie 1.3 — deel 1 (concepten uit de werkvolgorde) =================
def kopw(sectie, pnr):
    return f'<header class="kop"><span>{e(sectie)}</span><span>Leerlijn Sofian · werkversie 1.3</span></header><footer class="voet"><span>Concept · te controleren door Sofian</span><span>{pnr}</span></footer>'

def omslag_werk():
    stukken = ['Begrippenlijst: één definitie per woord', 'A29 Het duel kiezen (concept)', 'A04, V01 en V11 in eigen woorden', 'T01–T03 vergelijkingskaarten in eigen woorden',
               'Jaarplanning: alle 54 vaardigheden', 'Negen praktijkkaarten voor 15 + 2']
    return f"""<section class="pagina omslag werkomslag"><div class="omslag-tekst">
<p class="eyebrow">Werkversie 1.3 · deel 1 · concept</p><h1>Leerlijn<br>Sofian</h1>
<p class="ondertitel">Bouwstenen voor versie 1.3, gemaakt uit het methodiekregister. Nog niet opgemaakt als handboek.</p>
<ol class="werklijst">{''.join(f'<li>{e(x)}</li>' for x in stukken)}</ol>
<p class="versie">Register {e(REG.get('versie_register', '').split(' ')[0])} · 16-12-2026</p><p class="colofon">Eigen uitgave · geen uitgave van de KNVB</p></div></section>"""

def leeswijzer(pnr):
    rij = [('Begrippenlijst', '1', 'Nieuw. Eén woord, één betekenis; ook wat je níet bedoelt.'), ('A29 Het duel kiezen', '3', 'Nieuw, concept. Jouw definitie; de rest is mijn voorstel.'),
           ('A04, V01, V11, T01–T03', '7', 'Herschreven in eigen woorden. De inhoud van 1.2 blijft; de formulering is nieuw.'),
           ('Jaarplanning', '4', '● staat al in 1.2. ○ is mijn voorstel voor de 34 vaardigheden zonder maand.'),
           ('Praktijkkaarten 15 + 2', '6', 'Oefenstof uit 1.2 (p. 47–63). Nieuw: de indeling, de fasenamen en de taak van de keeper.')]
    return f"""<section class="pagina">{kopw('Leeswijzer', pnr)}
<p class="eyebrow">Wat staat hierin</p><h2 class="paginatitel">Leeswijzer</h2>
<p class="lead">Dit zijn de stappen uit de werkvolgorde die ik al kon voorbereiden. Alles is een <b>concept</b>: jij controleert, schrapt en verbetert. Daarna gaat het pas het handboek in.</p>
<table class="tabel"><thead><tr><th>Onderdeel</th><th>Stap</th><th>Wat is nieuw</th></tr></thead><tbody>{''.join(f'<tr><td><b>{e(a)}</b></td><td>{b}</td><td>{e(c)}</td></tr>' for a,b,c in rij)}</tbody></table>
<div class="kader"><h3>Eén bron</h3><p>Alle tekst komt uit <b>register/methodiekregister.json</b>. Pas je daar iets aan, dan verandert het in elke uitgave. Het script <b>register/aanvulling_1_3.py</b> laat zien wat ik heb toegevoegd.</p></div>
<div class="kader"><h3>Wat nog niet gemeten is</h3><p>De percentages "actief" op de praktijkkaarten zijn <b>schattingen</b>. Ze worden pas cijfers als je ze in een training meet (stopwatch: wachttijd per speler, balcontacten van de keeper).</p></div>
<div class="kader"><h3>Huisstijl</h3><p>Oranje accent en vette koppen naar de stijl van knvb.nl, zonder logo en zonder de eigen letter van de KNVB. De kleuren zijn een benadering: knvb.nl was in deze sessie niet bereikbaar.</p></div></section>"""

def begrippen(pnr):
    B = REG['begrippen']; helft = len(B) // 2 - 1; uit = ''  # eerste pagina heeft ook de inleiding
    for i, deel in enumerate((B[:helft], B[helft:])):
        rij = ''.join(f'<tr><td class="w">{e(b["woord"])}</td><td>{e(b["definitie"])}{f"<small>Niet: {e(b["niet"])}</small>" if b["niet"] else ""}</td><td class="c2">{e(b["code"])}</td></tr>' for b in deel)
        uit += f"""<section class="pagina">{kopw('Begrippenlijst', pnr + i)}
{'<p class="eyebrow">Stap 1 van de werkvolgorde</p><h2 class="paginatitel">Begrippen</h2><p class="lead">Eén woord heeft één betekenis, in het hele handboek, op het veld en in ClubComm. Waar twee woorden op elkaar lijken, staat erbij wat je níet bedoelt.</p>' if i == 0 else '<h2 class="paginatitel klein">Begrippen <small>vervolg</small></h2>'}
<table class="tabel begr"><thead><tr><th>Woord</th><th>Betekenis</th><th>Kaart</th></tr></thead><tbody>{rij}</tbody></table></section>"""
    return uit

def tkaart(code, pnr):
    t = REG['vergelijkingskaarten'][code]; x = t['eigen_1_3']
    keuze = ''.join(f'<div class="keuze"><b>{e(a)}</b><span class="wanneer">{e(b)}</span><p>{e(c)}</p></div>' for a, b, c in x['keuze'])
    acc = ''.join(f'<li><b>{e(a)}</b> {e(b)}</li>' for a, b in x['accenten'])
    return f"""<section class="pagina">{kopw('7 · Vergelijkingskaart', pnr)}
<div class="vkop"><span class="code">{code}</span><div><h2>{e(t["naam"])}</h2><p class="meta">{e(t["p_primair"])} {e(REG["voetbalproblemen"][t["p_primair"]])} · varianten {e(", ".join(t["varianten"]))}</p></div></div>
<p class="lead">{e(t["betekenis"])}</p>
<div class="kader vraagkader"><h3>De keuze</h3><p class="grotevraag">{e(x["vraag"])}</p></div>
<div class="keuzes k{len(x["keuze"])}">{keuze}</div>
<div class="twee"><div><h4>Handelingsaccenten</h4><ol class="acc">{acc}</ol></div>
<div class="laag speler compact"><h3>De speler ontdekt</h3><p>Er is niet één goede route. De speler kiest wat de verdediging openlaat.</p><p class="coach">“{e(x["vraag_speler"])}”</p></div></div>
<p class="bron">Eigen formulering (concept 1.3, te controleren door Sofian). Clubeditie 1.2 p. {t["bron_1_2"]["paginas"][0]}.</p></section>"""

def planning(soort, pnr, titel):
    M = REG['maanden']; kort = [m[:3] for m in M]
    rijen = ''
    for c, v in sorted(V.items()):
        if v['soort'] != soort: continue
        bestaand = v['dekking'].get('maanden', []); vs = v.get('planning_voorstel')
        cel = ''.join(f'<td class="m">{"●" if m in bestaand else ("○" if m == vs else "")}</td>' for m in M)
        rijen += f'<tr><td class="c">{c}</td><td class="n">{e(v["naam"])}</td><td>{e(v["p_primair"])}</td><td>{e(v["h_primair"].replace("Collectief verdedigen", "CV"))}</td>{cel}</tr>'
    n_b = sum(1 for v in V.values() if v['soort'] == soort and v['dekking'].get('maanden')); n_v = sum(1 for v in V.values() if v['soort'] == soort and v.get('planning_voorstel'))
    return f"""<section class="pagina">{kopw('11 · Jaarplanning', pnr)}
<p class="eyebrow">Stap 4 · seizoensdoel: alle 54 minimaal "Aangeboden"</p><h2 class="paginatitel klein">{e(titel)}</h2>
<p class="legenda-p"><b>●</b> staat al in de jaarplanning van 1.2 ({n_b}) &nbsp; <b class="o">○</b> voorstel 1.3 ({n_v}) &nbsp; CV = collectief verdedigen</p>
<table class="tabel matrix"><thead><tr><th>Code</th><th>Vaardigheid</th><th>P</th><th>H</th>{''.join(f'<th class="m">{k}</th>' for k in kort)}</tr></thead><tbody>{rijen}</tbody></table>
<p class="bron">Voorstel: elke vaardigheid wordt minstens één maand aangeboden. Ik heb de maand gekozen naast verwante vaardigheden die er al staan (zelfde P of cluster). Een voorstel, geen berekening: te bespreken met de trainers.</p></section>"""

def indeling(vakken, w=640):
    # schematische veldindeling: vakken naast elkaar op schaal, met het aantal spelers
    maat = []
    for naam, afm, bez, n in vakken:
        try: bx, by = [float(x) for x in afm.replace(' ', '').split('×')]
        except ValueError: bx, by = 6, 6
        maat.append((naam, afm, bez, n, bx, by))
    tot = sum(m[4] for m in maat) + 3 * (len(maat) - 1)
    s = min((w - 20) / tot, 110 / max(m[5] for m in maat)); h = max(m[5] for m in maat) * s + 34
    o = [f'<svg viewBox="0 0 {w} {h:.0f}" width="100%" class="veld indeling" role="img"><rect width="{w}" height="{h:.0f}" fill="var(--gras)" rx="8"/>']
    x = (w - tot * s) / 2
    for naam, afm, bez, n, bx, by in maat:
        ww, hh = bx * s, by * s
        klein = afm == '—'
        o.append(f'<rect x="{x:.1f}" y="24" width="{ww:.1f}" height="{hh:.1f}" fill="rgba(255,255,255,.12)" stroke="var(--kalk)" stroke-width="1.6" {"stroke-dasharray=\'4 3\'" if klein else ""} rx="3"/>')
        o.append(f'<text x="{x+3:.1f}" y="16" class="vaklabel">{e(naam)}{"" if klein else " · " + e(afm) + " m"}</text>')
        o.append(f'<text x="{x+ww/2:.1f}" y="{24+hh/2+9:.1f}" class="vakgetal">{n}</text>')
        x += ww + 3 * s
    o.append('</svg>'); return ''.join(o)

def praktijkkaart(b, pnr):
    zelfde = b['indeling_12_24'] == b['indeling_0_12']
    tab = lambda vak: ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(c)}</td><td class="r">{n}</td></tr>' for a, _, c, n in vak) + f'<tr class="totaal"><td colspan="2">Totaal (15 veldspelers + 2 keepers)</td><td class="r">{sum(x[3] for x in vak)}</td></tr>'
    ind = f"""<figure>{indeling(b["indeling_0_12"])}<figcaption>{'0–24 min' if zelfde else '0–12 min'} · {e(b["veld"])}</figcaption></figure>""" + ('' if zelfde else f'<figure>{indeling(b["indeling_12_24"])}<figcaption>12–24 min</figcaption></figure>')
    tabel = f'<table class="tabel org"><thead><tr><th>{"0–24" if zelfde else "0–12"}</th><th>Wie</th><th class="r">N</th></tr></thead><tbody>{tab(b["indeling_0_12"])}</tbody></table>'
    if not zelfde: tabel += f'<table class="tabel org"><thead><tr><th>12–24</th><th>Wie</th><th class="r">N</th></tr></thead><tbody>{tab(b["indeling_12_24"])}</tbody></table>'
    fasen = ''.join(f'<li><span class="tijd">{f["tijd"]} min</span><b>{e(f["niveau"])}</b><p>{e(f["tekst"])}</p></li>' for f in b['fasen'])
    kop1 = kopw(f'Praktijkhandboek · {b["p"]} {b["probleem"]}', pnr)
    blad1 = f"""<section class="pagina praktijk">{kop1}
<p class="eyebrow">Praktijkkaart {b["p"]} · 1 Organisatie · 24 minuten · 15 veldspelers + 2 keepers</p><h2 class="paginatitel klein">{e(b["titel"])}</h2>
<p class="lead">{e(b["doel"])}</p>
<div class="indelingen">{ind}</div>
<div class="twee org2"><div>{tabel}</div><div><dl class="feiten"><dt>Keeper</dt><dd>{e(b["keeper"])}</dd><dt>Wachten en wissel</dt><dd>{e(b["wissel"])}</dd><dt>Actief</dt><dd>{e(b["actief_schatting"])} <i>(schatting, niet gemeten)</i></dd></dl></div></div>
<p class="bron">Nieuw in 1.3: indeling voor 15 + 2 en de taak van de keeper. Opzet van het vak: clubeditie 1.2 p. {b["bron_1_2"]}.</p></section>"""
    blad2 = f"""<section class="pagina praktijk">{kopw(f'Praktijkhandboek · {b["p"]} {b["probleem"]}', pnr + 1)}
<p class="eyebrow">Praktijkkaart {b["p"]} · 2 Verloop</p><h2 class="paginatitel klein">{e(b["titel"])}</h2>
<ol class="tijdlijn verticaal">{fasen}</ol>
<p class="coach">“{e(b["coachvraag"])}”</p>
<div class="kader"><h3>Zaterdag · kijk zonder voor te zeggen</h3><p>{e(b["zaterdag"])}</p></div>
<p class="bron">Kaarten {e(" · ".join(b["kaarten"]))} · Oefenstof: clubeditie 1.2 p. {b["bron_1_2"]}. Fasenamen in 1.3 naar de leerniveaus (was: Uitvoeren / Kiezen / Vrijer spelen).</p></section>"""
    return blad1 + blad2

def controle(pnr):
    punten = ['Kloppen de definities in de begrippenlijst met hoe jij de woorden gebruikt?', 'A29: herken je de signalen, accenten en oefenvorm? Of wil je andere?',
              'Klinken A04, V01, V11 en T01–T03 als jouw taal? Wat moet anders?', 'Jaarplanning: kloppen de voorgestelde maanden met de opbouw van je seizoen?',
              'Praktijkkaarten: werkt de indeling op jullie veld (aantal vakken, materiaal)?', 'Meet in één training de wachttijd en de balcontacten van de keeper.']
    return f"""<section class="pagina">{kopw('Controle', pnr)}
<p class="eyebrow">Voor Sofian</p><h2 class="paginatitel">Wat ik van je<br>nodig heb</h2>
<ol class="checklist">{''.join(f'<li><span class="vak"></span>{e(x)}</li>' for x in punten)}</ol>
<div class="kader"><h3>Daarna</h3><p>Wat je goedkeurt, zet ik in het register op "vastgelegd". Daarna volgen de andere stappen uit de werkvolgorde: de overige 47 kaarten in twee lagen, het hoofdstuk over het ontstaan van de methodiek, en de eerste uitgave (het Opleidingshandboek).</p></div></section>"""

def werkversie():
    pag = [omslag_werk(), leeswijzer(2)]
    pag.append(begrippen(3))
    n = 5
    for c in ('A29',):
        pag.append(vaardigheid(c, n)); n += 2; pag.append(spelerskaart(c, n)); n += 1
    for c in ('A04', 'V01', 'V11'):
        pag.append(vaardigheid(c, n)); n += 2
    for c in ('T01', 'T02', 'T03'):
        pag.append(tkaart(c, n)); n += 1
    pag.append(planning('aanvallen', n, 'Jaarplanning aanvallen')); n += 1
    pag.append(planning('verdedigen', n, 'Jaarplanning verdedigen')); n += 1
    for b in REG['praktijkblokken']:
        pag.append(praktijkkaart(b, n)); n += 2
    pag.append(controle(n))
    return pag

import sys
STIJL = 'eigen' if '--eigen' in sys.argv else 'knvb'
CSS = (HIER / 'stijl.css').read_text() + (HIER / 'stijl-werk.css').read_text() + ((HIER / 'stijl-knvb.css').read_text() if STIJL == 'knvb' else '')
def schrijf(naam, titel, paginas):
    (HIER / naam).write_text(f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>{titel}</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>')
if __name__ == '__main__':
    paginas = [omslag(), inhoud(), twee_lagen(), vaardigheid('A04', 4), spelerskaart('A04', 6), praktijk(7), register_pagina(8)]
    schrijf('voorbeeld.html', 'Leerlijn Sofian 1.3 — stijlvoorbeeld', paginas)
    w = werkversie()
    schrijf('werkversie-1.3-deel1.html', 'Leerlijn Sofian — werkversie 1.3 deel 1', w)
    print('voorbeeld.html en werkversie-1.3-deel1.html gemaakt')
