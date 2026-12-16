# Voorstel Spoor 1 — filmkaarten (wedstrijdcasussen) in het methodiekregister, concept 16-12-2026.
# Zet R['filmregel'] en R['filmkaarten'] in methodiekregister.json en maakt de leesbare versie filmkaarten.md.
# De beelden zelf staan NIET in de repository (uitzendmateriaal); alleen bron, tijden, codes en zekerheid.
import json, pathlib
HIER = pathlib.Path(__file__).parent
PAD = HIER / 'methodiekregister.json'
R = json.loads(PAD.read_text())
V = R['vaardigheden']

R['leesregels'] = [
    ('Ontleed in volgorde', 'Aanleiding → actie → reactie van de tegenstander → gevolg. Benoem een vaardigheid pas als het gevolg te zien is (bij lokken: wie stapt uit, en wat verandert er achter hem?).'),
    ('Bedoeling hoeft niet', 'De bedoeling van de passer is vaak niet af te lezen. Dat is niet erg: tel wat je ziet en wat het oplevert.'),
    ('Toeval is geen vaardigheid', 'Een bal die per ongeluk bij iemand komt, koppel je niet aan een inzichtelijke vaardigheid (zoals A25: die vraagt een uitgespeelde situatie).'),
    ('Keuze en uitvoering apart', 'Een goede keuze met een slecht eerste contact is een uitvoeringsfout (H1), geen verkeerde keuze.'),
    ('Kijk naar timing', 'Wie reageert wanneer? Vertrekt de derde man vóór of na de pass?'),
    ('Een middel is geen vaardigheid', 'Een bounce pass, een vooractie of een gebogen aanloop dient een beslissing (lokken, bereikbaar worden, sturen).'),
    ('Versnellen heeft drie vragen', 'Wanneer, wie (met bal, zonder bal, met de balsnelheid) en met welk resultaat? Soms vertraagt één speler juist om de aanval te helpen.'),
    ('Oorzaak vóór oplossing', 'Een stopmoment komt pas als het gevolg of de trigger te zien is. De vraag gaat over oorzaak en gevolg (wat zag de spits, waarom stapt hij uit?), niet over wie er in beweging komt.'),
    ('Kijk naar de spelers zonder bal', 'De kwaliteit van een inzichtelijke vaardigheid is vaak al te zien vóór iemand de bal raakt: wie laat ruimte achter, wie ziet het, wie sluit aan?'),
    ('Geen voetbalhandelingen in de themales', 'De themales gaat over inzichtelijke vaardigheden. Hoe goed iemand aanneemt of passt (H1–H7) hoort bij een andere training; in de filmkaart staat het alleen als "uitvoering".'),
    ('Breedte is ook hoogte', 'Bij breedte bieden ook kijken naar de positie ten opzichte van de laatste lijn: in de lijn, schouder aan schouder, vertragen om vooruit te kunnen aannemen.'),
]
R['filmregel'] = dict(
    regel='Geen code zonder seconde en signaal.',
    uitleg='Een vaardigheid telt pas als "zeker" als het signaal uit het register (veld "signaal" van de kaart) op beeld te zien is, op een benoemde seconde. '
           'Bedoeling, kijkgedrag en praten zijn op uitzendbeeld meestal niet te zien; die tellen niet mee voor "zeker".',
    zekerheid={'zeker': 'het signaal is op de benoemde seconde zichtbaar',
               'waarschijnlijk': 'de situatie past, maar een deel van het signaal is niet goed te zien (afstand, camerahoek)',
               'niet vast te stellen': 'de code kan kloppen, maar het beeld laat het niet zien; niet registreren'})

FK1 = dict(
    id='FK-001', titel='Opbouwen vanuit achteruit', status='concept',
    wedstrijd='Tsjechië – Spanje', competitie='UEFA Nations League', wedstrijdklok='08:11–08:44',
    bron='Schermopname van de uitzending (36 s), aangeleverd door de initiatiefnemer op 16-12-2026. Niet in de repository. Voor een les: naar de bron linken, niet verspreiden.',
    team_in_balbezit='Spanje (wit), speelt van links naar rechts', tegenstander='Tsjechië (rood)',
    einde='Vanaf 0:33.3 staat het beeld stil (pauzeteken). Er volgt geen doelpoging in het fragment.',
    lezingen='Beoordeeld door Claude (beeld voor beeld, 4 beelden per seconde, verre kant vergroot) en door ChatGPT; verschillen opnieuw gecontroleerd op beeld.',
    fasen=[('0:00–0:12', 'P2', 'Vooruitgang creëren', 'Opbouw: indribbelen, vrijkomen achter de eerste druk, lokken en verplaatsen'),
           ('0:12–0:20', 'P1 / P2', 'Bal behouden onder druk, vooruitgang creëren', 'Verre kant onder druk, daarna opnieuw verplaatsen'),
           ('0:20–0:28', 'P3', 'Voordeel uitspelen', 'Vrije ruimte, versnellen, 2 tegen 1'),
           ('0:28–0:33', 'P4', 'Een scoringskans creëren', 'Duel, teruggelegde bal; geen afwerking')],
    # (van, tot, klok, team, code, waarneming, zekerheid, gezien_door)
    versie='2 (16-12-2026): lezing van Sofian leidend; versie 1 van Claude op vier punten gecorrigeerd (zie correcties)',
    momenten=[
        ('0:02.5', '0:08', '8:13–8:19', 'aanval', 'A06', 'De centrale verdediger dribbelt van de zestien tot over de boog. Aanleiding: hij heeft ruimte, de directe lijnen naar de middenvelders zijn dicht.', 'zeker', 'beide + Sofian'),
        ('0:03', '0:08', '8:14–8:19', 'verdediging', 'V08', 'Een rode middenvelder houdt de Spaanse controlerende middenvelder in de schaduw.', 'waarschijnlijk', 'claude'),
        ('0:03', '0:12', '8:14–8:23', 'verdediging', 'V01', 'De lijnen naar de middenvelders zijn dicht; daarom dribbelt de centrale verdediger in.', 'zeker', 'beide'),
        ('0:08.5', '0:10.1', '8:19–8:21', 'aanval', 'A02', 'Actie: een middenvelder wordt ingespeeld en kaatst direct terug (bounce pass). Die kaats is de trigger: de spits ziet de bal terug naar de centrale verdediger gaan.', 'zeker', 'Sofian'),
        ('0:10.1', '0:11.1', '8:21–8:22', 'verdediging', 'V04', 'Reactie: de spits stapt uit op de centrale verdediger (zijn drukmoment is de terugkaats). Gevolg: hij verlaat de 6.', 'zeker', 'Sofian'),
        ('0:08.5', '0:09', '8:19', 'aanval', 'A07', 'De middenvelder die de bounce pass speelt, staat naast/achter de eerste rode linie.', 'waarschijnlijk', 'beide'),
        ('0:11.3', '0:14.5', '8:22–8:25', 'aanval', 'A02', 'Na de pass naar links zakt de linker centrale verdediger uit en gaat breder staan: de afstand tot de spits wordt groter. Dilemma voor de spits: blijft hij bij de 6, dan moet hij een grote afstand overbruggen; gaat hij door, dan gaat de lijn naar de 6 open.', 'zeker', 'Sofian'),
        ('0:14.5', '0:15.5', '8:25–8:26', 'aanval', 'A01', 'De spits kiest voor de centrale verdediger; de 6 (nummer 18) is bereikbaar aan de binnenkant en krijgt de bal.', 'waarschijnlijk', 'Sofian + beeld'),
        ('0:15', '0:16.8', '8:26–8:27', 'aanval', 'A27', 'De speler die naar de bal komt, laat een ruimte achter: daar ontstaat een opening voor de linksbuiten. Kijk naar de speler zónder bal.', 'zeker', 'Sofian'),
        ('0:16.5', '0:18.5', '8:27–8:29', 'aanval', 'A04', 'Zodra de balbezitter de bal onder controle heeft, komt de linksbuiten in de bal (in de vrijgekomen ruimte) en laat hem vallen op de spits. De spits reageert daarop: hij vertrekt pas als de pass onderweg is. De bal komt steeds in de ruimte die vrij is.', 'zeker', 'Sofian'),
        ('0:16.5', '0:19', '8:27–8:30', 'aanval', 'A18', 'De back herkent waar de bal naartoe gaat en sluit aan.', 'waarschijnlijk', 'Sofian'),
        ('0:08', '0:19', '8:19–8:30', 'verdediging', 'V10', 'Tsjechië schuift mee naar de kant van de bal; de andere kant raakt leeg.', 'waarschijnlijk', 'chatgpt'),
        ('0:19.5', '0:20.5', '8:30–8:31', 'aanval', 'A19', 'Gevolg van het lokken naar één kant: lange bal naar de lege rechterkant, waar nummer 12 (rechtsback) instart.', 'zeker', 'beide + Sofian'),
        ('0:20.5', '0:27.5', '8:31–8:38', 'aanval', 'A16', 'Nummer 12 versnelt met de bal. Vragen voor de les: wanneer is het moment om te versnellen, wie versnelt (met bal, zonder bal, met de balsnelheid), en wat is het resultaat (terreinwinst, Tsjechië moet achteruit)?', 'zeker', 'beide + Sofian'),
        ('0:20.5', '0:28', '8:31–8:39', 'aanval', 'A05', 'Nummer 11 houdt de breedte, blijft in de lijn van de vier verdedigers en vertraagt om schouder aan schouder te komen, zodat hij vooruit kan aannemen in de ruimte.', 'zeker', 'Sofian'),
        ('0:21', '0:27', '8:32–8:38', 'verdediging', 'V12', 'De linksback wijkt terug tegenover de opkomende balbezitter terwijl ploeggenoten herstellen.', 'zeker', 'beide'),
        ('0:21', '0:28', '8:32–8:39', 'verdediging', 'V15', 'De rode linie zakt samen terug.', 'waarschijnlijk', 'chatgpt'),
        ('0:21', '0:30', '8:32–8:41', 'verdediging', 'V25', 'Tsjechië sluit weer aan rond de eigen zestien.', 'waarschijnlijk', 'beide'),
        ('0:27.5', '0:28.3', '8:38–8:39', 'aanval', 'A21', 'Nummer 12 dribbelt op de linksback af en speelt nummer 11 in de ruimte aan.', 'waarschijnlijk', 'beide (niet besproken door Sofian)'),
        ('0:28.3', '0:30.3', '8:39–8:41', 'uitvoering', 'H1', 'Nummer 11 neemt vooruit aan in de ruimte (goede keuze), maar het eerste contact is te ver: hij verliest de controle (uitvoering). Keuze en uitvoering apart beoordelen.', 'zeker', 'Sofian'),
        ('0:30.3', '0:32', '8:41–8:43', 'aanval', '—', 'De losse bal komt bij nummer 12, die de voorzet geeft. Geen inzichtelijke vaardigheid: de bal komt er toevallig.', 'zeker', 'Sofian'),
    ],
    correcties=[
        ('A02 i.p.v. alleen terugleggen', '0:08.5–0:10.5', 'Claude zag een terugpass onder druk; het is een bounce pass om de spits te lokken.'),
        ('A02 (tweede keer) i.p.v. A19', '0:11.3–0:14.5', 'Claude zag spel verplaatsen naar de verre kant; het is de linker centrale verdediger die opnieuw lokt, waardoor de 6 vrijkomt.'),
        ('A04 wel zichtbaar', '0:16.5–0:18.5', 'Claude zette de verre kant op "niet vast te stellen"; Sofian ziet de derde man (linksbuiten op de spits) en een timingpunt.'),
        ('A29, V18 en A25 vervallen', '0:28.3–0:32', 'Geen duel en geen teruggelegde bal: nummer 11 neemt te ver aan en verliest de bal; de voorzet van nummer 12 komt uit een losse bal.'),
    ],
    niet_vast_te_stellen=[
        ('A03', '0:00–0:07', 'Geen driehoek in beeld; de middenvelder staat juist in de schaduw.'),
        ('A10', '0:20–0:27', 'Geen loopactie achter de laatste lijn te zien; Tsjechië zakt door de dribbel.'),
        ('A11, A12, A08', '0:13–0:19', 'Verre kant, spelers klein; alleen A04 (door Sofian gezien) is geregistreerd.'),
        ('A27', '0:27–0:32', 'Gaat over een bedoeling; die is op beeld niet te zien.'),
        ('A25', '0:30–0:32', 'Geen uitgespeelde kans: de bal komt toevallig bij de opkomende back.'),
        ('A17', 'hele fragment', 'Posities worden verlaten, maar niet te zien of taken worden overgenomen.'),
        ('Kijkgedrag en praten', 'hele fragment', 'Niet zichtbaar op uitzendbeeld; veel handelingsaccenten gaan juist hierover.'),
    ],
    lessen=[dict(titel='Lokken: oorzaak en gevolg', clip='0:02–0:15.3', codes=['A06', 'A02', 'A01', 'V04'],
                 stops=['0:10.8 De spits stapt uit. Wat zag hij net daarvoor, waardoor hij vertrekt?',
                        '0:13 De linker centrale verdediger gaat breder staan. Welke keuze heeft de spits nu?',
                        '0:15 De spits kiest voor de centrale verdediger. Wie staat er nu vrij?'],
                 vraag='Welke actie lokte de spits, en wat leverde dat op voor de 6?'),
            dict(titel='Ruimte maken en benutten', clip='0:14.5–0:21', codes=['A27', 'A04', 'A18', 'A19'],
                 stops=['0:15.6 De 6 komt naar de bal. Welke ruimte laat hij achter?',
                        '0:16.8 Wie ziet die ruimte? Wanneer komt de linksbuiten?',
                        '0:17.6 Wat doet de spits nu de linksbuiten daar verschijnt?'],
                 vraag='Waar komt de bal steeds terecht, en wie sluit daar aan?'),
            dict(titel='Versnellen en breedte', clip='0:19.5–0:28.3', codes=['A16', 'A05', 'A21', 'V12'],
                 stops=['0:20.5 De druk is uitgespeeld. Wat doet nummer 12 nu?', '0:25 Waarom blijft nummer 11 breed en in de lijn van de verdedigers?'],
                 vraag='Wanneer versnel je, en wanneer vertraag je juist om een ander te helpen?')],
)
R['filmkaarten'] = [FK1]
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))

# leesbare versie
naam = lambda c: V[c]['naam'] if c in V else ({'H1': 'Aannemen en meenemen (hoofdvaardigheid)'}.get(c, ''))
r = R['filmregel']
o = ['# Filmkaarten (wedstrijdcasussen) — concept', '',
     '*Gemaakt met `register/filmkaarten.py` uit `methodiekregister.json`. Spoor 1, niet bewerken met de hand.*', '',
     f'**Regel: {r["regel"]}** {r["uitleg"]}', '', '## Leesregels (geleerd van Sofian, 16-12)', '']
o += [f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(R['leesregels'], 1)] + ['']
o += [f'- **{k}**: {v}' for k, v in r['zekerheid'].items()] + ['']
for f in R['filmkaarten']:
    o += [f'## {f["id"]} {f["titel"]} ({f["status"]})', '',
          f'- **Wedstrijd:** {f["wedstrijd"]}, {f["competitie"]}, wedstrijdklok {f["wedstrijdklok"]}',
          f'- **In balbezit:** {f["team_in_balbezit"]}; tegenstander {f["tegenstander"]}',
          f'- **Bron:** {f["bron"]}', f'- **Einde:** {f["einde"]}', f'- **Lezingen:** {f["lezingen"]}', f'- **Versie:** {f.get("versie", "1")}', '',
          '### Fasen', '', '| Tijd | P | Probleem | Wat er gebeurt |', '|---|---|---|---|']
    o += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in f['fasen']]
    o += ['', '### Momenten', '', '| Tijd | Klok | Team | Code | Vaardigheid | Waarneming | Zekerheid | Gezien door |', '|---|---|---|---|---|---|---|---|']
    for van, tot, klok, team, code, w, z, door in sorted(f['momenten'], key=lambda m: float(m[0].replace('0:', ''))):
        o.append(f'| {van}–{tot} | {klok} | {team} | {code} | {naam(code)} | {w} | {z} | {door} |')
    if f.get('correcties'):
        o += ['', '### Correcties op versie 1 (wat Claude anders las)', '', '| Wat | Tijd | Toelichting |', '|---|---|---|']
        o += [f'| {a} | {b} | {c} |' for a, b, c in f['correcties']]
    o += ['', '### Niet vast te stellen (niet registreren)', '', '| Code | Tijd | Reden |', '|---|---|---|']
    o += [f'| {a} | {b} | {c} |' for a, b, c in f['niet_vast_te_stellen']]
    o += ['', '### Bruikbaar voor een themales', '']
    for l in f['lessen']:
        o.append(f'- **{l["titel"]}** (clip {l["clip"]}; {", ".join(l["codes"])}): *{l["vraag"]}*')
        o += [f'  - stop {x}' for x in l.get('stops', [])]
    o.append('')
(HIER / 'filmkaarten.md').write_text('\n'.join(o))
n = len(FK1['momenten']); z = sum(1 for m in FK1['momenten'] if m[6] == 'zeker')
naam = naam
print(f'filmkaart {FK1["id"]}: {n} momenten ({z} zeker, {n - z} waarschijnlijk), {len(FK1["niet_vast_te_stellen"])} niet vast te stellen')
