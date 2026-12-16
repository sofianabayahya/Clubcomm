# Voorstel Spoor 1 — module Derde man (familie F4), de standaard voor alle andere modules. Concept 16-12-2026.
# Zet A08 en A12 in eigen woorden (twee lagen), "Kies anders als…" bij A04/A08/A12 en R['modules'] in het register.
import json, pathlib
PAD = pathlib.Path(__file__).parent / 'methodiekregister.json'
R = json.loads(PAD.read_text())
V = R['vaardigheden']

V['A08']['eigen_1_3'] = dict(
    rolnr=3, situatie='Je wilt naar je maat verder weg, maar er staat iemand in de lijn.',
    bedoeling='Een ploeggenoot bereiken die je direct niet kunt bereiken, door via een maat te spelen die hem in één keer kan vinden.',
    signalen=['De lijn naar je maat verder weg is dicht: er staat iemand in.', 'Een maat dichterbij kan de bal wél krijgen en heeft de verre maat in zijn blikveld.', 'De verre maat komt al in beweging.'],
    accenten=[('Kijk twee passes vooruit', 'Zie niet alleen wie vrij is, maar ook wie daarna vrij komt.'), ('Speel op de goede voet', 'Geef de bal op de voet waarmee je maat hem meteen kan doorspelen.'),
              ('Kies het tempo', 'Hard genoeg om de druk voor te zijn, zacht genoeg om hem in één keer door te spelen.'), ('Speel als hij vertrekt', 'Wacht tot de derde maat beweegt; te vroeg is makkelijk te lezen.'),
              ('Blijf in het spel', 'Na je pass blijf je aanspeelbaar voor de terugbal of de volgende actie.')],
    oplossingen=['via het tussenstation naar de derde man', 'direct naar de derde man als de lijn toch opengaat', 'zelf indribbelen als de jager de lijn bewaakt (A06)', 'de bal houden en opnieuw beginnen'],
    uitlokken='Laat een jager de directe lijn afschermen. Zet een tweede verdediger op het tussenstation die pas na de eerste pass mag drukken. Wissel de plek van de derde man.',
    gelukt='Twee passes later heeft een maat de bal met zijn gezicht naar voren, voorbij de druk.', ook='De directe pass, als de lijn toch openging.',
    speler={'Wat zie je?': 'Wie kun je niet direct bereiken, en wie wel?', 'Wat willen we bereiken?': 'Dat iemand vooruit kan spelen, voorbij de druk.',
            'Waar ligt de ruimte?': 'Achter de jager, bij je maat verder weg.', 'Welke mogelijkheden heb je?': 'Direct, via een maat, of zelf indribbelen.',
            'Wat zou jij kiezen?': 'En op welk moment speel je?', 'Wat gebeurde er na jouw keuze?': 'Kon je maat in één keer verder?'})
V['A12']['eigen_1_3'] = dict(
    rolnr=6, situatie='Je krijgt de bal met je rug naar het doel. Er staat iemand vlak achter je.',
    bedoeling='Met één aanraking een maat vrijspelen die vooruit kan, als je zelf met je rug naar het doel onder druk staat.',
    signalen=['Je krijgt de bal met je rug naar het doel van de tegenstander.', 'Je tegenstander zit zo dichtbij dat draaien niet lukt.', 'Een maat staat schuin naast of achter je, vrij om door te spelen.'],
    accenten=[('Voel waar hij staat', 'Kijk over je schouder of voel hem, voordat de bal komt.'), ('Maak je breed', 'Zet je lichaam tussen de bal en je tegenstander.'),
              ('Open naar je maat', 'Draai voet en heup zo dat de bal naar hem toe gaat.'), ('Eén keer, zacht', 'Leg de bal met een rustig contact op de goede voet van je maat.'),
              ('Ga opnieuw vrij staan', 'Zoek na je pass meteen een nieuwe plek; je kunt weer aanspeelbaar worden.')],
    oplossingen=['in één keer kaatsen naar de steunspeler', 'zelf opendraaien als de tegenstander afstand houdt', 'de bal afschermen tot er een nieuwe passhoek komt', 'terugspelen naar de passer'],
    uitlokken='Speel 3 tegen 2 met een aanspeelpunt voorin. Laat de verdediger van het aanspeelpunt kiezen: kort op hem of afstand houden. Wissel de kant van de steunspeler.',
    gelukt='De steunspeler kan zonder eerst te controleren verder, met zijn gezicht naar voren.', ook='Zelf opendraaien, omdat de tegenstander afstand hield.',
    speler={'Wat zie je?': 'Hoe dicht zit je tegenstander op je?', 'Wat willen we bereiken?': 'Dat een maat vooruit kan, ook al kun jij niet draaien.',
            'Waar ligt de ruimte?': 'Naast of achter je, bij je maat.', 'Welke mogelijkheden heb je?': 'Kaatsen, zelf draaien, of de bal houden.',
            'Wat zou jij kiezen?': 'En op welke voet speel je hem?', 'Wat gebeurde er na jouw keuze?': 'Kon je maat in één keer verder?'})
for c in ('A08', 'A12'):
    V[c]['eigen_formulering_nodig'] = False
# A04 timing (akkoord Sofian 16-12, na FK-001: de spits vertrekt pas als de pass onderweg is en is toch op tijd)
V['A04'].setdefault('signaal_1_2', V['A04']['signaal'])
V['A04']['signaal'] = 'Is bereikbaar op het moment dat het tussenstation kan doorspelen, en ontvangt met het gezicht vooruit. Het vertrek is afgestemd op balsnelheid, afstand en tegenstander.'

ANDERS = {
 'A08': ['De directe lijn is open. Speel dan direct.', 'Het tussenstation staat onder te veel druk om in één keer door te spelen. Kies een andere maat of houd de bal.',
         'De derde maat is nog niet vrij. Wacht of verplaats de bal.', 'De jager loopt door naar de derde maat. Laat het tussenstation dan zelf draaien.'],
 'A12': ['Je tegenstander staat niet dichtbij. Draai dan zelf.', 'Je steunspeler is gedekt. Scherm de bal af tot er een nieuwe hoek is.',
         'De bal komt te hard of stuitert. Neem hem eerst onder controle (H1).', 'Niemand kan vooruit. Houd de bal en speel terug.'],
 'A04': ['De directe pass is al mogelijk. Vraag hem dan direct.', 'Je maat kan zelf opendraaien. Geef hem dan diepte.',
         'Jouw beweging zit een ploeggenoot in de weg. Blijf staan of kies een andere plek.', 'Je verdediger volgt je. Dan ontstaat elders ruimte voor een ander (A27).'],
}
for c, l in ANDERS.items():
    V[c]['eigen_1_3']['anders_als'] = l

R['modules'] = [dict(
    id='M-F4', familie='F4', naam='Derde man', status='concept', standaard=True,
    kern='Eén situatie, drie rollen. De passer kiest via wie (A08), het tussenstation legt af onder druk (A12), de derde speler komt op tijd vrij (A04). Pass-and-go (A09) hoort bij de familie, maar heeft een eigen moment.',
    rollen=[dict(code='A08', rol='Passer', nr=3, beslissing='Via wie bereik ik de maat die ik direct niet kan bereiken?'),
            dict(code='A12', rol='Tussenstation', nr=6, beslissing='Kaats ik in één keer, draai ik zelf, of houd ik de bal?'),
            dict(code='A04', rol='Derde man', nr=8, beslissing='Wanneer en waar kom ik vrij, zodat het tussenstation mij in één keer vindt?')],
    verschijningsvormen=[
        dict(situatie='Opbouw vanuit de keeper', rollen='K passer · 4 of 3 tussenstation · 6 derde man', accent='Achter de eerste druk vrijkomen'),
        dict(situatie='Opbouw via de centrale verdediger', rollen='3 passer · 6 tussenstation · 8 derde man', accent='Een dichte lijn omzeilen (de basissituatie)'),
        dict(situatie='Middenveld', rollen='6 passer · 10 tussenstation · 8 derde man', accent='Met het gezicht naar voren ontvangen'),
        dict(situatie='Langs de zijlijn', rollen='2 passer · 7 tussenstation · 8 derde man', accent='Onder de druk aan de lijn vandaan komen'),
        dict(situatie='Rond de zestien', rollen='8 passer · 9 tussenstation · 10 derde man', accent='Een schotkans maken')],
    beelden=dict(status='nog te zoeken', regel='Geen code zonder seconde en signaal. FK-001 (Tsjechië – Spanje) telt hier niet: de derde-mancombinatie is daar niet vast te stellen.',
        eisen=[dict(nr=1, soort='Basisvoorbeeld', moet_zien='Alle drie de rollen in beeld; een verdediger staat aantoonbaar in de directe lijn; de derde man is bereikbaar op het moment dat het tussenstation kan doorspelen; hij ontvangt met zijn gezicht naar voren.'),
               dict(nr=2, soort='Andere situatie', moet_zien='Dezelfde drie rollen in een andere verschijningsvorm (zijlijn of rond de zestien).'),
               dict(nr=3, soort='Tegenvoorbeeld', moet_zien='Een combinatie terwijl de directe lijn open was, of een derde man die te laat bereikbaar is (het tussenstation moet wachten of terugspelen).')],
        camera='Bij voorkeur een hoge, brede camera (tactische camera). Altijd naar de bron linken; niet downloaden of verspreiden. Eigen DCG-beelden alleen met toestemming van ouders.'),
    training=dict(praktijkkaart='P2', titel='Direct of via de derde man', themales='TL-derde-man'),
    zaterdag='Kijk zonder voor te zeggen. Noteer per poging: welke rol, wie herkende het (begeleid of zonder hulp), en of de directe lijn open was.',
    sjabloon=['Kern: één situatie, de rollen', 'Per beslissing een kaart in twee lagen (trainer weet / speler ontdekt)', '"Kies anders als…" per kaart',
              'Verschijningsvormen (vijf situaties, één betekenis)', 'Drie beelden: basis, andere situatie, tegenvoorbeeld', 'Koppeling met de praktijkkaart (P-blok)',
              'Themales type 1', 'Zaterdagobservatie']),
]
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))
print('module M-F4 Derde man in het register; A08 en A12 in eigen woorden; "Kies anders als…" bij', ', '.join(ANDERS))
