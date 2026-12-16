# Voorstel Spoor 1 — filmkaarten (wedstrijdcasussen) in het methodiekregister, concept 16-12-2026.
# Zet R['filmregel'] en R['filmkaarten'] in methodiekregister.json en maakt de leesbare versie filmkaarten.md.
# De beelden zelf staan NIET in de repository (uitzendmateriaal); alleen bron, tijden, codes en zekerheid.
import json, pathlib
HIER = pathlib.Path(__file__).parent
PAD = HIER / 'methodiekregister.json'
R = json.loads(PAD.read_text())
V = R['vaardigheden']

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
    momenten=[
        ('0:02.5', '0:08', '8:13–8:19', 'aanval', 'A06', 'De centrale verdediger dribbelt van de zestien tot over de boog; niemand stapt uit.', 'zeker', 'beide'),
        ('0:03', '0:08', '8:14–8:19', 'verdediging', 'V08', 'Een rode middenvelder houdt de Spaanse controlerende middenvelder in de schaduw; de directe lijn blijft dicht.', 'waarschijnlijk', 'claude'),
        ('0:03', '0:12', '8:14–8:23', 'verdediging', 'V01', 'De lijnen naar de middenvelders zijn dicht, daarom kiest de centrale verdediger voor indribbelen.', 'zeker', 'beide'),
        ('0:08.5', '0:09', '8:19', 'aanval', 'A07', 'Een middenvelder staat naast/achter de eerste rode linie en krijgt de schuine pass.', 'zeker', 'beide'),
        ('0:08.5', '0:09', '8:19', 'aanval', 'A01', 'Dezelfde ontvanger: hij is op dit moment bereikbaar (niet in 0:00–0:07).', 'waarschijnlijk', 'beide'),
        ('0:09', '0:10', '8:20–8:21', 'verdediging', 'V05', 'Twee rode spelers sluiten de ontvanger samen in; hij speelt terug.', 'waarschijnlijk', 'beide'),
        ('0:09', '0:10', '8:20–8:21', 'verdediging', 'V04', 'Druk direct na de aanname.', 'waarschijnlijk', 'beide'),
        ('0:10.5', '0:11.3', '8:21–8:22', 'aanval', 'A02', 'Een rode speler stapt uit op de centrale verdediger.', 'zeker', 'chatgpt'),
        ('0:11.3', '0:12', '8:22–8:23', 'aanval', 'A19', 'De centrale verdediger verplaatst het spel naar de verre kant.', 'zeker', 'beide'),
        ('0:08', '0:19', '8:19–8:30', 'verdediging', 'V10', 'Tsjechië schuift mee met de bal naar de verre kant.', 'waarschijnlijk', 'chatgpt'),
        ('0:19.5', '0:20.5', '8:30–8:31', 'aanval', 'A19', 'Lange bal naar de lege rechterkant, waar nummer 12 instart.', 'zeker', 'beide'),
        ('0:20.5', '0:27.5', '8:31–8:38', 'aanval', 'A16', 'Nummer 12 neemt de bal mee en versnelt ongeveer 40 meter door de vrije ruimte.', 'zeker', 'beide'),
        ('0:20.5', '0:28', '8:31–8:39', 'aanval', 'A05', 'Nummer 11 blijft hoog en breed aan de zijlijn en houdt de linksback vast.', 'zeker', 'beide'),
        ('0:21', '0:27', '8:32–8:38', 'verdediging', 'V12', 'De linksback wijkt terug tegenover de opkomende balbezitter terwijl ploeggenoten herstellen.', 'zeker', 'beide'),
        ('0:21', '0:28', '8:32–8:39', 'verdediging', 'V15', 'De rode linie zakt samen terug.', 'waarschijnlijk', 'chatgpt'),
        ('0:21', '0:30', '8:32–8:41', 'verdediging', 'V25', 'Tsjechië sluit weer aan rond de eigen zestien.', 'waarschijnlijk', 'beide'),
        ('0:27.5', '0:28.3', '8:38–8:39', 'aanval', 'A21', 'Nummer 12 dribbelt op de linksback af; die kiest hem; nummer 12 speelt nummer 11 aan.', 'zeker', 'beide'),
        ('0:28.5', '0:30', '8:39–8:41', 'aanval', 'A29', 'Nummer 11 gaat zelf het duel aan en dribbelt de zestien in.', 'zeker', 'claude'),
        ('0:28.5', '0:30', '8:39–8:41', 'verdediging', 'V18', 'De binnenkant wordt niet afgesloten (tegenvoorbeeld).', 'waarschijnlijk', 'claude'),
        ('0:30.3', '0:31.2', '8:41–8:42', 'aanval', 'A25', 'Nummer 11 legt terug; nummer 12 komt achter de eerste golf vrij. Hij wordt direct ingesloten; geen doelpoging.', 'zeker', 'beide (eerst door Claude onderschat)'),
        ('0:28', '0:32', '8:39–8:43', 'verdediging', 'V17', 'Poging om de bal uit de gevaarlijke zone te houden; nummer 12 wordt ingesloten.', 'waarschijnlijk', 'beide'),
    ],
    niet_vast_te_stellen=[
        ('A03', '0:00–0:07', 'Geen driehoek in beeld; de middenvelder staat juist in de schaduw.'),
        ('A10', '0:20–0:27', 'Geen loopactie achter de laatste lijn te zien; Tsjechië zakt door de dribbel.'),
        ('A11, A12, A04/A08', '0:13–0:19', 'Verre kant, spelers te klein; een derde-mancombinatie is niet vast te stellen.'),
        ('A27', '0:27–0:32', 'Gaat over een bedoeling; die is op beeld niet te zien.'),
        ('A17', 'hele fragment', 'Posities worden verlaten, maar niet te zien of taken worden overgenomen.'),
        ('Kijkgedrag en praten', 'hele fragment', 'Niet zichtbaar op uitzendbeeld; veel handelingsaccenten gaan juist hierover.'),
    ],
    lessen=[dict(titel='Afspelen of zelf gaan?', clip='0:20–0:33', codes=['A16', 'A05', 'A21', 'A29', 'A25'],
                 vraag='Waarom speelt nummer 12 af, en waarom gaat nummer 11 even later zelf?'),
            dict(titel='De lijn is dicht: wat nu?', clip='0:02–0:12', codes=['A06', 'A07', 'A02', 'A19', 'V01', 'V08'],
                 vraag='Waarom speelt de centrale verdediger niet direct naar de middenvelder?')],
)
R['filmkaarten'] = [FK1]
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))

# leesbare versie
naam = lambda c: V[c]['naam'] if c in V else ''
r = R['filmregel']
o = ['# Filmkaarten (wedstrijdcasussen) — concept', '',
     '*Gemaakt met `register/filmkaarten.py` uit `methodiekregister.json`. Spoor 1, niet bewerken met de hand.*', '',
     f'**Regel: {r["regel"]}** {r["uitleg"]}', '']
o += [f'- **{k}**: {v}' for k, v in r['zekerheid'].items()] + ['']
for f in R['filmkaarten']:
    o += [f'## {f["id"]} {f["titel"]} ({f["status"]})', '',
          f'- **Wedstrijd:** {f["wedstrijd"]}, {f["competitie"]}, wedstrijdklok {f["wedstrijdklok"]}',
          f'- **In balbezit:** {f["team_in_balbezit"]}; tegenstander {f["tegenstander"]}',
          f'- **Bron:** {f["bron"]}', f'- **Einde:** {f["einde"]}', f'- **Lezingen:** {f["lezingen"]}', '',
          '### Fasen', '', '| Tijd | P | Probleem | Wat er gebeurt |', '|---|---|---|---|']
    o += [f'| {a} | {b} | {c} | {d} |' for a, b, c, d in f['fasen']]
    o += ['', '### Momenten', '', '| Tijd | Klok | Team | Code | Vaardigheid | Waarneming | Zekerheid | Gezien door |', '|---|---|---|---|---|---|---|---|']
    for van, tot, klok, team, code, w, z, door in sorted(f['momenten'], key=lambda m: float(m[0].replace('0:', ''))):
        o.append(f'| {van}–{tot} | {klok} | {team} | {code} | {naam(code)} | {w} | {z} | {door} |')
    o += ['', '### Niet vast te stellen (niet registreren)', '', '| Code | Tijd | Reden |', '|---|---|---|']
    o += [f'| {a} | {b} | {c} |' for a, b, c in f['niet_vast_te_stellen']]
    o += ['', '### Bruikbaar voor een themales', '']
    o += [f'- **{l["titel"]}** (clip {l["clip"]}; {", ".join(l["codes"])}): *{l["vraag"]}*' for l in f['lessen']]
    o.append('')
(HIER / 'filmkaarten.md').write_text('\n'.join(o))
n = len(FK1['momenten']); z = sum(1 for m in FK1['momenten'] if m[6] == 'zeker')
print(f'filmkaart {FK1["id"]}: {n} momenten ({z} zeker, {n - z} waarschijnlijk), {len(FK1["niet_vast_te_stellen"])} niet vast te stellen')
