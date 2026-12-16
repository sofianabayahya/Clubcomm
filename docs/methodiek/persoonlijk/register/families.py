# Voorstel Spoor 1 — begrippenfamilies in het methodiekregister (akkoord initiatiefnemer 16-12-2026: "alles akkoord").
# Zet per code 'rol' en 'hoort_bij', en R['families'] en R['dilemmas']. Er wordt geen code verwijderd of hernummerd.
import json, pathlib
PAD = pathlib.Path(__file__).parent / 'methodiekregister.json'
R = json.loads(PAD.read_text())
V, T = R['vaardigheden'], R['vergelijkingskaarten']

FAM = [
 ('F1', 'Bereikbaar worden', 'A01', {'A07': 'plek: achter de eerste linie', 'A11': 'plek: tussen de linies (let op: schouderblik naar de laatste lijn)'}, {}, []),
 ('F2', 'Loskomen van je verdediger', None, {}, {'A22': ['A01', 'A20', 'A10']}, ['A20']),
 ('F3', 'Lokken', 'A02', {'A06': 'middel: dribbel', 'A21': 'situatie: overtal 2 tegen 1'}, {}, ['A15']),
 ('F3b', 'Duel', None, {}, {}, ['A29']),
 ('F4', 'Derde man', None, {}, {}, ['A08', 'A12', 'A04', 'A09']),
 ('F5', 'Over- of underlap', 'T01', {'A13': 'route buitenom', 'A14': 'route binnendoor'}, {}, []),
 ('F6', 'Vrijkomen in de scoringszone', 'T02', {'A23': 'zone: eerste paal', 'A24': 'zone: tweede paal', 'A25': 'zone: terug, achter de lopers'}, {}, []),
 ('F7', 'Passlijn dicht', 'V01', {'V08': 'plek: tussen de linies', 'V22': 'fase: na balverlies (let op: eerste reactie)'}, {}, []),
 ('F8', 'Sturen en drukzetten', None, {}, {'V03': ['V02', 'V01']}, ['V02', 'V04', 'V18']),
 ('F9', 'Ruimte verkleinen', 'V10', {'V07': 'de verre kant knijpt naar de as'}, {}, ['V05']),
 ('F10', 'Overnemen en overgeven', 'V09', {'V14': 'diep: meelopen of overnemen'}, {}, []),
 ('F11', 'Moment van druk', None, {}, {}, ['V04', 'V21']),
]
for c in V:
    V[c].pop('hoort_bij', None); V[c]['rol'] = 'beslissing'; V[c]['familie'] = None
for t in T.values():
    t.pop('rol', None)
fams = []
for fid, naam, hoofd, toep, acc, eigen in FAM:
    if hoofd in V:
        V[hoofd]['rol'] = 'hoofdbegrip'; V[hoofd]['familie'] = fid
    elif hoofd in T:
        T[hoofd]['rol'] = 'beslissing (hoofdbegrip)'; T[hoofd]['familie'] = fid
    for c, wat in toep.items():
        V[c].update(rol='toepassing', hoort_bij=hoofd, toepassing=wat, familie=fid)
    for c, bij in acc.items():
        V[c].update(rol='uitvoeringsaccent', hoort_bij=bij, familie=fid)
    for c in eigen:
        V[c]['familie'] = V[c]['familie'] or fid
    fams.append(dict(id=fid, naam=naam, hoofdbegrip=hoofd, toepassingen=list(toep), uitvoeringsaccenten=list(acc), beslissingen=eigen))
T['T03']['rol'] = 'vergelijkingskaart (naslag)'
R['families'] = fams
R['rollen'] = {'beslissing': 'eigen beslismoment: eigen leerdoel, plek in de planning, themales type 1, eigen beelden',
               'hoofdbegrip': 'beslissing met toepassingen eronder',
               'toepassing': 'dezelfde beslissing op een andere plek, in een andere fase of situatie: naslag en voorbeeld, geen eigen leerdoel',
               'uitvoeringsaccent': 'een hoe, geen beslissing: wordt een handelingsaccent op de kaart(en) bij hoort_bij'}
R['familietoets'] = ['Beslist dezelfde speler op hetzelfde moment over hetzelfde?', 'Is het signaal hetzelfde?', 'Verandert de les niet als je de tweede code weglaat?']
R['dilemmas'] = [dict(paar=p, keuze=k) for p, k in [
    (['A21', 'A29'], 'Afspelen of zelf gaan'), (['A05', 'A18'], 'Breed blijven of aansluiten'), (['A10', 'A11'], 'Diep of tussen de linies'),
    (['A17', 'V23'], 'Roteren of de aanval beschermen'), (['V21', 'V25'], 'Terugjagen of weer compact staan'),
    (['V11', 'V13'], 'Uitstappen of de diepte bewaken'), (['V17', 'V18'], 'Voorzet voorkomen of de binnenkant dicht')]]
R['families_status'] = 'akkoord initiatiefnemer 16-12-2026 (alles akkoord); twijfelgevallen A11 en V22 als toepassing met "let op"'
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))
from collections import Counter
n = Counter(v['rol'] for v in V.values())
besl = n['beslissing'] + n['hoofdbegrip'] + sum(1 for t in T.values() if t.get('rol', '').startswith('beslissing'))
print(dict(n), '| beslissingen totaal (incl. T01, T02):', besl)
assert besl == 41, besl
