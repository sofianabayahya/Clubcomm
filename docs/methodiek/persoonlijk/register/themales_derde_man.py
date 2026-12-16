# Voorstel Spoor 1 — themales "Derde man" (concept 1.3, 16-12-2026)
# Lesvorm Kijken – vertellen – lezen – koppelen, naar de opzet van de AZ-lessen, in eigen woorden.
# Zet de les in het methodiekregister onder 'themalessen'. Opnieuw draaien is veilig.
import json, pathlib
PAD = pathlib.Path(__file__).parent / 'methodiekregister.json'
R = json.loads(PAD.read_text())

LES = dict(
    id='TL-derde-man', cluster='Derde man', codes=['A08', 'A12', 'A04'], p='P2', duur_min=20, status='concept',
    titel='Eén situatie, drie rollen',
    lesdoel='Spelers herkennen in een wedstrijdbeeld wie de passer, het tussenstation en de derde man is, en of een andere keuze beter was.',
    nodig=['scherm of tablet', '5 korte clips (10–20 seconden)', 'per duo een kaart met het koppelschema', 'pen'],
    kijkpunten=[
        ('Tegenstander', 'Waar kijkt hij naar? Welke lijn sluit hij?'),
        ('Ik', 'Stel je voor dat jij de balbezitter bent. Wat zie je?'),
        ('Medespeler', 'Wie is vrij, en wie niet?'),
        ('Plek', 'Waar op het veld gebeurt het? Waar is de ruimte?'),
        ('Gevolg', 'Wat gebeurde er daarna? Kwam iemand met zijn gezicht naar voren?')],
    # 3 heeft de bal; de jager sluit de lijn naar 8; 6 staat met zijn rug naar het doel met druk in de rug; 8 vertrekt uit het blikveld van zijn verdediger
    situatie=dict(spelers=[(44, 88, 3), (40, 72, 6), (20, 70, 8), (60, 74, 2), (36, 50, 10)], tegen=[(40.5, 66.5), (32, 79), (16, 63), (50, 62), (34, 46)],
                  bal=(44, 88), pijlen=[(44, 88, 40.5, 74.5, 'pass'), (39, 71.5, 27.5, 66.5, 'pass'), (20, 70, 25, 67, 'loop')], deel=(40, 96)),
    kaarten={
        'A08': dict(rol='Passer', nr=3, zin=('Door via een ploeggenoot te spelen, ', 'bereiken we een speler', ' die we direct niet kunnen bereiken.'),
            balken=[('Sta open', 'Zet je lichaam zo dat je beide ploeggenoten ziet.'), ('Herken', 'De lijn naar de vrije speler is dicht. Een maat dichterbij is wél vrij.'),
                    ('Kies het moment', 'Speel als de derde speler al vertrekt.'), ('Speel slim in', 'Op de voet waarmee je maat hem in één keer door kan spelen.')],
            anders='De directe lijn is open. Speel dan direct.'),
        'A12': dict(rol='Tussenstation', nr=6, zin=('Door in één keer af te leggen als je met je rug naar het doel staat, ', 'speel je een maat vrij', ' die vooruit kan.'),
            balken=[('Voel de druk', 'Weet waar je tegenstander staat voordat de bal komt.'), ('Herken', 'Wie staat schuin naast of achter je, vrij om door te spelen?'),
                    ('Kies het moment', 'Leg af voordat je tegenstander bij de bal is.'), ('Speel rustig af', 'Zacht contact, op de goede voet van je maat.')],
            anders='Je tegenstander staat niet dichtbij. Draai dan zelf.'),
        'A04': dict(rol='Derde man', nr=8, zin=('Door vrij te komen via een tweede speler, ', 'krijg je de bal achter de druk', ' met je gezicht naar voren.'),
            balken=[('Sta in beeld', 'Sta zo dat het tussenstation je kan zien.'), ('Herken', 'Jouw lijn is dicht, die van je maat is open.'),
                    ('Kies het moment', 'Wees bereikbaar als je maat kan doorspelen. Vertrek als je verdediger naar de bal kijkt.'), ('Neem hem mee', 'Open je heupen en ga met de bal naar voren.')],
            anders='Je maat kan zelf draaien. Geef hem dan diepte.'),
    },
    clips=[
        dict(nr=1, zoek='Een geslaagde derde-mancombinatie in de opbouw: passer, tussenstation en derde man zijn alle drie goed te zien.', doel='Rollen benoemen'),
        dict(nr=2, zoek='Een spits of middenvelder die met zijn rug naar het doel in één keer aflegt op een opkomende speler.', doel='A12 apart zien'),
        dict(nr=3, zoek='Een derde man die al vertrekt voordat het tussenstation de bal heeft.', doel='Het moment (A04)'),
        dict(nr=4, zoek='Een combinatie via een tussenstation terwijl de directe pass open was, of een derde man die te laat vertrekt.', doel='Tegenvoorbeeld: andere keuze was beter'),
        dict(nr=5, zoek='Het tussenstation krijgt de bal, maar draait zelf weg omdat er geen druk is.', doel='"Kies anders als…"'),
    ],
    lesplan=[('0–2', 'Start', 'Vertel het doel: "We gaan kijken wie welke rol heeft." Nog geen namen van vaardigheden.'),
             ('2–12', 'Kijken en vertellen', 'Vijf clips, elk twee keer. Zet stil bij de eerste pass. Duo’s vertellen met de vijf kijkpunten. De trainer vraagt door en geeft geen antwoord.'),
             ('12–14', 'Mijn meenemen', 'Iedere speler schrijft in één zin wat hij heeft gezien. Nog zonder kaart.'),
             ('14–18', 'Lezen en koppelen', 'Toon de drie kaarten. Duo’s vullen per clip in wie welke rol had, en of het goed ging.'),
             ('18–20', 'Afsluiten', 'Vergelijk je eigen zin met de kaart. Wat zei jij anders? Deze week op het veld: P2.')],
    regels=['Link naar de bron van een clip; download en verspreid geen beelden.', 'Beelden van eigen (minderjarige) spelers alleen met toestemming van ouders en volgens de afspraken van de club.',
            'Zeg de oplossing niet voor. Vraag: "Wat zag je?" en "Wat gebeurde er daarna?"'],
    veld='Praktijkkaart P2 · Direct of via de derde man',
    coachvraag_veld='Wie was jij: passer, tussenstation of derde man?',
)
R['themalessen'] = [LES]
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))
print('themales toegevoegd:', LES['id'])
