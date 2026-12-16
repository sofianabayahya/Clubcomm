# Voorstel Spoor 1 — aanvulling methodiekregister 0.2 (concept 1.3, 16-12-2026)
# Zet de concepten van werkvolgorde stap 1, 3, 4, 6 en 7 in het register (één inhoudsbron).
# Alles hierin is CONCEPT: eigen formulering ter controle door Sofian. Opnieuw draaien is veilig (overschrijft alleen deze sleutels).
import json, pathlib
HIER = pathlib.Path(__file__).parent
PAD = HIER / 'methodiekregister.json'
R = json.loads(PAD.read_text())
V = R['vaardigheden']

# ---------- stap 1: begrippenlijst (één definitie per woord) ----------
R['begrippen'] = [
    dict(woord='Drukzetten', definitie='Eén speler gaat op de balbezitter af en neemt hem tijd en ruimte af. Die speler heet de jager (een rol).', niet='Jagen (dat doe je samen).', code='V03'),
    dict(woord='Jagen', definitie='Samen drukzetten: meerdere spelers gaan tegelijk vooruit en sluiten de korte opties rond de bal af.', niet='Drukzetten (één speler).', code='V04, V05'),
    dict(woord='Terugjagen', definitie='Direct na balverlies druk zetten om de bal meteen terug te winnen.', niet='Herstellen.', code='V21'),
    dict(woord='Herstellen', definitie='Na balverlies eerst terug achter de bal komen en de weg naar het eigen doel dichtmaken.', niet='Terugjagen.', code='V24, V25'),
    dict(woord='Loeren', definitie='Kijken en geduldig wachten tot er een kans ontstaat om in te grijpen.', niet='Afwachten zonder plan.', code='V04'),
    dict(woord='Uitstappen', definitie='Een verdediger verlaat de laatste lijn om een ontvanger vroeg onder druk te zetten.', niet='Doorstappen (dit woord vervalt).', code='V11'),
    dict(woord='Instappen', definitie='Op het juiste moment op de bal stappen: onderscheppen of het duel aangaan.', niet='Uitstappen (dat gaat over de laatste lijn verlaten).', code='V04, V11'),
    dict(woord='Passlijn', definitie='De denkbeeldige lijn waarlangs de bal van de balbezitter naar een ploeggenoot kan.', niet='', code='A01, V01'),
    dict(woord='Schaduw', definitie='De ruimte achter een verdediger waar de balbezitter niet naartoe kan passen.', niet='', code='A01, A04, V01'),
    dict(woord='Vrijkomen', definitie='Zonder bal een plek kiezen waar je voor de balbezitter bereikbaar bent (H5).', niet='Vrijmaken.', code='H5'),
    dict(woord='Vrijmaken', definitie='Met de bal onder druk de bal speelbaar krijgen voor een volgende actie (H4).', niet='Vrijkomen.', code='H4'),
    dict(woord='Vrije speler', definitie='Een aanvaller zonder directe tegenstander die de balbezitter kan bereiken.', niet='Vrije verdediger.', code='A18'),
    dict(woord='Vrije verdediger', definitie='Een verdediger zonder eigen tegenstander die de ruimte achter de anderen bewaakt.', niet='Vrije speler.', code='V06, V13'),
    dict(woord='Kaats', definitie='De bal in één keer doorspelen: terug naar de passer of door naar een derde speler.', niet='Terugleggen.', code='A12'),
    dict(woord='Terugleggen', definitie='De bal naar achteren spelen naar een ploeggenoot die het spel voor zich heeft.', niet='Kaats.', code='A25'),
    dict(woord='Bounce pass', definitie='Een ingespeelde speler legt de bal direct terug, zodat de eerste balbezitter verder kan vanuit een veranderde situatie (bijvoorbeeld een tegenstander die is uitgestapt). Term van Rodri; concept 16-12.', niet='Geen eigen vaardigheid: een middel bij A02 Lokken of A01 Passlijn openzetten.', code='A02, A01'),
    dict(woord='Tussenstation', definitie='De speler die de bal ontvangt en hem direct doorspeelt naar de derde man.', niet='', code='A08, A12'),
    dict(woord='Derde man', definitie='De speler die de bal via het tussenstation krijgt, met zijn gezicht naar voren.', niet='', code='A04'),
    dict(woord='Lokken', definitie='Met je positie of met de bal een tegenstander verleiden zijn plek te verlaten, zodat er ruimte ontstaat.', niet='Passeren (bij lokken hoeft de bal niet langs hem).', code='A02, A06, A21'),
    dict(woord='Overtal', definitie='Rond de bal meer eigen spelers dan tegenstanders.', niet='', code='A18, A21'),
    dict(woord='Diepte', definitie='De ruimte achter de laatste lijn: aanvallend achter die van de tegenstander, verdedigend achter de eigen.', niet='', code='A10, V13'),
    dict(woord='Rugdekking', definitie='Een ploeggenoot staat schuin achter de speler die drukzet, zodat een passeeractie geen directe kans wordt.', niet='', code='V06'),
    dict(woord='Knijpen', definitie='De verdedigers schuiven naar binnen, zodat de weg door het midden kleiner wordt.', niet='Kantelen.', code='V07'),
    dict(woord='Kantelen', definitie='De hele ploeg schuift mee naar de kant van de bal.', niet='Knijpen.', code='V10'),
    dict(woord='As', definitie='De middenlijn van doel naar doel: keeper, centrale verdedigers, 6, 10 en 9.', niet='', code='V07'),
    dict(woord='Restverdediging', definitie='De spelers die tijdens de eigen aanval achterblijven om een counter op te vangen. Spelerstaal: "de aanval beschermen".', niet='', code='V23'),
    dict(woord='Beslismoment', definitie='Het moment waarop een speler moet kiezen. Elke vaardigheid heeft er één; twee vaardigheden met hetzelfde beslismoment horen in één cluster.', niet='', code='—'),
]

# ---------- stap 3 en 7: kaarten in eigen woorden (twee lagen) ----------
EIGEN = {
 'A04': dict(
    bedoeling='Voorbij de eerste druk komen met een speler die met zijn gezicht naar voren kan verder spelen.',
    signalen=['De directe lijn naar jou is dicht; een ploeggenoot dichter bij de bal kan wél ontvangen.', 'Jouw verdediger kijkt naar de bal, niet naar jou.', 'Achter de jager is ruimte om met de kaats vooruit te gaan.'],
    accenten=[('Voorspel de eerste pass', 'Zie naar wie de balbezitter kan spelen, nog voor hij speelt.'), ('Weet waar je heen wilt', 'Ken je draairuimte voordat de kaats komt.'),
              ('Vertrek uit zijn blikveld', 'Beweeg op het moment dat jouw verdediger naar de bal kijkt.'), ('Wees op tijd bereikbaar', 'Stem je vertrek af op de balsnelheid, de afstand en je tegenstander. Te vroeg is te lezen, te laat is geen optie meer.'),
              ('Open je heupen', 'Sta zo dat je de kaats met je gezicht naar voren meeneemt.')],
    oplossingen=['vrijkomen terwijl de bal naar 6 rolt', 'de 3 speelt de 8 direct in als de lijn opengaat', 'de 3 dribbelt zelf in als de jager de 8 volgt (A06)', 'de 6 draait zelf door als hij ruimte heeft'],
    uitlokken='De jager kiest zelf welke lijn hij sluit. Zijn beide lijnen steeds dicht, maak het vak breder. Laat de jager wisselen tussen volgen en afschermen.',
    gelukt='8 is bereikbaar op het moment dat de 6 kan doorspelen, en ontvangt met zijn gezicht vooruit.', ook='Een directe pass van 3 naar 8 als die lijn open was.',
    speler={'Wat zie je?': 'Wie kan de bal nu wél krijgen?', 'Wat willen we bereiken?': 'Voorbij de spits komen met iemand die vooruit kijkt.',
            'Waar ligt de ruimte?': 'Achter de jager, en naast de verdediger die naar de bal kijkt.', 'Welke mogelijkheden heb je?': 'Direct, via je maat, of ruimte maken voor een ander.',
            'Wat zou jij kiezen?': 'En op welk moment vertrek je?', 'Wat gebeurde er na jouw keuze?': 'Kon je met je gezicht naar voren verder?'},
    situatie='Je maat met de bal kan jou niet direct bereiken. Er staat iemand in de lijn.', rolnr=8),
 'A29': dict(
    bedoeling='Een tegenstander zelf uitspelen op het moment dat dat meer oplevert dan een pass: een kans, ruimte voor een ander of een man meer achter de bal.',
    signalen=['Achter je directe tegenstander is ruimte.', 'Er staat geen tweede verdediger in je looproute, of die is nog te ver weg.', 'Je tegenstander staat recht op je, of op zijn hakken.'],
    accenten=[('Kijk achter je man', 'Weet waar de ruimte is voordat je de bal krijgt.'), ('Ga op hem af', 'Laat hem kiezen: stilstaan of achteruit.'),
              ('Kies zijn zwakke kant', 'Ga langs de kant waar zijn gewicht niet staat.'), ('Verander van tempo', 'Eerst rustig, dan versnellen op het moment dat hij reageert.'),
              ('Na het duel: vooruit', 'Neem de bal mee de ruimte in en kijk meteen wat er vrijkomt.')],
    oplossingen=['zelf passeren en doorgaan richting doel', 'het duel aangaan en afspelen als de tweede verdediger komt (A21)', 'inspelen op een ploeggenoot met meer voordeel', 'de bal houden en wachten op hulp (H4)'],
    uitlokken='Speel 1 tegen 1 met ruimte achter de verdediger. Laat na twee seconden een tweede verdediger starten. Varieer zijn startplek, zodat de aanvaller moet kijken of het duel nog loont.',
    gelukt='De speler gaat het duel aan terwijl er ruimte achter zijn man is en de tweede verdediger nog ver weg is.', ook='Hij gaat het duel niet aan omdat er al een tweede verdediger aankomt, en speelt af.',
    tegenvoorbeeld='Hij gaat het duel aan terwijl een tweede verdediger al dichtbij is en een ploeggenoot vrij staat.',
    speler={'Wat zie je?': 'Hoeveel ruimte is er achter jouw tegenstander?', 'Wat willen we bereiken?': 'Een kans, of ruimte voor een ander.',
            'Waar ligt de ruimte?': 'Achter hem, of aan de kant waar zijn gewicht niet staat.', 'Welke mogelijkheden heb je?': 'Zelf gaan, afspelen, of de bal houden.',
            'Wat zou jij kiezen?': 'En wanneer versnel je?', 'Wat gebeurde er na jouw keuze?': 'Kwam er na het duel iets vrij?'},
    situatie='Jij hebt de bal en één tegenstander staat tegenover je. Achter hem is ruimte.', rolnr=7,
    trainer=dict(wedstrijdmoment='De 7 krijgt de bal aan de zijlijn tegenover de 2 van de tegenstander; de 6 van de tegenstander staat nog ver weg',
                 als_situatie_verandert='Komt de tweede verdediger er al aan, speel dan af of houd de bal tot er hulp is',
                 coachvraag='Wat zag je achter je man voordat je ging?', waar_ik_op_let='Kijkt de speler vóór de aanname achter zijn man, en kiest hij een kant?',
                 oefenvorm='1 tegen 1 naar twee kleine doeltjes, met een late tweede verdediger', variatie='Geef de aanvaller een ploeggenoot die vrij mag lopen; dan wordt het een keuze tussen duel en pass')),
 'V01': dict(
    bedoeling='De tegenstander de pass vooruit afnemen, zodat hij breed of terug moet spelen.',
    signalen=['De balbezitter kijkt op en zoekt een speler achter jou.', 'Een tegenstander biedt zich aan in jouw rug.', 'De balbezitter verplaatst zich, dus de lijn verschuift.'],
    accenten=[('Sta klaar voor beide kanten', 'Sta laag en ingedraaid, zodat je naar links en rechts kunt schuiven.'), ('Weet wie er achter je staat', 'Kijk over je schouder voordat de bal er is.'),
              ('Lees de passer', 'Zijn heupen en standbeen vertellen waar de bal heen gaat.'), ('Schuif mee met de bal', 'Beweegt de balbezitter, dan beweeg jij mee om de lijn dicht te houden.'),
              ('Praat met je achterman', 'Laat hem weten welke lijn jij dicht hebt.')],
    oplossingen=['de lijn dicht houden en meeschuiven', 'de pass onderscheppen als hij toch komt', 'drukzetten als de balbezitter de bal niet onder controle heeft', 'de ruimte bij de ontvanger klein maken als de pass al onderweg is'],
    uitlokken='Speel 3 tegen 3 met een diep aanspeelpunt dat vrij van kant mag wisselen. Een punt voor de verdedigers als de bal drie passes lang niet in de diepte komt.',
    gelukt='De ontvanger in je rug is niet bereikbaar, ook niet nadat de balbezitter zich verplaatst.', ook='Je onderschept de pass of dwingt een breed balletje af.',
    speler={'Wat zie je?': 'Wie staat er in jouw rug?', 'Wat willen we bereiken?': 'Dat hun pass vooruit niet aankomt.',
            'Waar ligt de ruimte?': 'Tussen de balbezitter en de speler achter jou.', 'Welke mogelijkheden heb je?': 'Lijn dicht, onderscheppen of drukzetten.',
            'Wat zou jij kiezen?': 'En wanneer schuif je mee?', 'Wat gebeurde er na jouw keuze?': 'Moest hij breed of terug spelen?'},
    situatie='De tegenstander met de bal wil naar een speler achter jou spelen.', rolnr=6),
 'V11': dict(
    bedoeling='De ontvanger vóór de laatste lijn vroeg storen, zodat hij niet kan draaien, terwijl de ruimte achter jou bewaakt blijft.',
    signalen=['Een spits zakt uit voor de laatste lijn en vraagt de bal.', 'De passer kijkt op en speelt in.', 'Een ploeggenoot staat klaar om jouw plek te bewaken.'],
    accenten=[('Sta klaar om te gaan', 'Sta op je voorvoeten, licht ingedraaid, met de aanvaller in beeld.'), ('Check je rug', 'Weet wie jouw plek overneemt voordat je gaat.'),
              ('Ga op de pass', 'Vertrek als de bal onderweg is, niet als hij er al is.'), ('Rem op tijd', 'Kom op armlengte laag tot stilstand, zodat hij je niet voorbij kan.'),
              ('Pak hem of houd hem met zijn rug naar ons doel', 'Onderschep als het kan; anders laat je hem niet draaien.')],
    oplossingen=['uitstappen en de bal onderscheppen', 'uitstappen en de spits met zijn rug naar het doel houden', 'blijven staan als niemand de diepte bewaakt', 'de spits laten gaan en overgeven aan de 6 (V09)'],
    uitlokken='Speel 3 tegen 3 met een keeper en een spits die mag inzakken. Voeg later een diepe loper vanaf de flank toe, zodat uitstappen zonder dekking zichtbaar wordt bestraft.',
    gelukt='Je stapt uit terwijl een ploeggenoot de diepte bewaakt, en de spits kan niet draaien.', ook='Je blijft staan omdat niemand de diepte bewaakt.',
    speler={'Wat zie je?': 'Wie komt er naar de bal toe, en wie staat er achter jou?', 'Wat willen we bereiken?': 'Dat hun spits niet kan draaien.',
            'Waar ligt de ruimte?': 'Achter jou, als jij uitstapt.', 'Welke mogelijkheden heb je?': 'Gaan, blijven, of overgeven.',
            'Wat zou jij kiezen?': 'En wie zeg je dat je gaat?', 'Wat gebeurde er na jouw keuze?': 'Kon hij draaien? Was je rug gedekt?'},
    situatie='Een spits komt de bal vragen voor jullie laatste lijn.', rolnr=3),
}
for c, x in EIGEN.items():
    V[c]['eigen_1_3'] = x
    V[c]['eigen_formulering_nodig'] = False
V['A29']['cluster'] = 'Duel'  # 16-12: eigen cluster, ander beslismoment dan lokken (akkoord initiatiefnemer)
if not V['A29']['trainer']:
    V['A29']['trainer'] = EIGEN['A29']['trainer']

# ---------- stap 7: vergelijkingskaarten in eigen woorden ----------
TK = {
 'T01': dict(vraag='Ga ik buitenom of binnendoor langs mijn buitenspeler?',
    keuze=[('A13 Overlap', 'buitenom', 'De back van de tegenstander blijft binnen staan; de zijlijn is vrij.'),
           ('A14 Underlap', 'binnendoor', 'De back gaat mee naar buiten; tussen back en centrale verdediger ontstaat een gat.')],
    accenten=[('Vertrek als je maat kan kijken', 'Start pas als de buitenspeler de bal onder controle heeft.'), ('Lees de back', 'Waar hij staat, bepaalt jouw route.'),
              ('Kies een andere lijn', 'Loop niet waar je maat al staat.'), ('Laat je zien in de loop', 'Blijf in zijn blikveld, ook als je versnelt.'),
              ('Zeg waar je de bal wilt', 'Eén woord is genoeg: "buiten" of "binnen".')],
    vraag_speler='Wat deed hun back toen jij vertrok?'),
 'T02': dict(vraag='Op welk moment en op welke plek kom ik vrij voor de voorzet?',
    keuze=[('A23 Eerste paal', 'vroeg en kort', 'De verdediger blijft op de lijn; de ruimte vóór hem is open.'),
           ('A24 Tweede paal', 'laat en ver', 'De verdedigers kijken naar de bal; in hun rug is ruimte.'),
           ('A25 Teruggetrokken voorzet', 'achter de lijn', 'De verdedigers zakken in; de ruimte bij de penaltystip blijft leeg.')],
    accenten=[('Begin waar hij je niet ziet', 'Start in de rug van je verdediger.'), ('Kies een andere plek dan je maat', 'Twee aanvallers op één plek is één kans.'),
              ('Lees de verdedigers', 'Zakken ze in, kom dan terug; blijven ze staan, ga ervoor.'), ('Versnel op het laatste moment', 'Kom pas als de aangever kan geven.'),
              ('Raak hem richting doel', 'Eén keer raken is vaak genoeg.')],
    vraag_speler='Welke plek bleef leeg toen de bal kwam?'),
 'T03': dict(vraag='Hoe maken we samen de ruimte rond de bal klein?',
    keuze=[('V02 Naar een kant dwingen', 'de eerste verdediger', 'De balbezitter heeft nog meer dan één kant om te kiezen.'),
           ('V05 Samen doordekken', 'de tweede en derde', 'De eerste verdediger zet druk; de anderen moeten mee.'),
           ('V07 Knijpen naar de as', 'de laatste lijn', 'De bal is op de flank; het midden moet dicht.'),
           ('V10 Kantelen met de bal', 'de hele ploeg', 'De bal gaat naar de andere kant; iedereen schuift mee.')],
    accenten=[('Kijk wie er naast en achter je staat', 'Weet het voordat je vertrekt.'), ('Lees waar hij heen wil', 'Zijn eerste aanname vertelt zijn plan.'),
              ('Maak het midden dicht', 'Liever een pass naar buiten dan door het hart.'), ('Kom dichter bij elkaar', 'Hoe kleiner de afstand, hoe sneller de hulp.'),
              ('Sluit hem in', 'Zijlijn, ploeggenoot en jij vormen samen de muur.')],
    vraag_speler='Wie hielp jou, en wanneer?'),
}
for c, x in TK.items():
    R['vergelijkingskaarten'][c]['eigen_1_3'] = x
    R['vergelijkingskaarten'][c]['eigen_formulering_nodig'] = False

# ---------- stap 4: jaarplanning (bestaand ● uit 1.2, voorstel ○ voor codes zonder maand) ----------
R['maanden'] = ['augustus', 'september', 'oktober', 'november', 'december', 'januari', 'februari', 'maart', 'april', 'mei']
VOORSTEL = {'augustus': ['A05', 'A02'], 'september': ['A29'], 'oktober': ['A11', 'A22', 'A16'], 'november': ['A20', 'A27', 'A10'],
            'december': ['V12', 'V20', 'V08'], 'januari': ['V24', 'V23'], 'februari': ['V13', 'V14', 'V18', 'V07', 'V10'],
            'maart': ['A18', 'A15', 'A09', 'A17', 'A13', 'A14'], 'april': ['V16', 'V17', 'V19', 'A23', 'A24', 'A25'], 'mei': ['V02', 'V03', 'V09']}
for c in V: V[c].pop('planning_voorstel', None)
for m, codes in VOORSTEL.items():
    for c in codes:
        assert not V[c]['dekking'].get('maanden'), c
        V[c]['planning_voorstel'] = m
R['seizoensdoel'] = 'Alle 54 vaardigheden zijn minimaal Aangeboden (status 2) aan het eind van het seizoen.'

# ---------- stap 6: praktijkkaarten voor 15 veldspelers + 2 keepers ----------
# bron: de negen P-blokken uit clubeditie 1.2 (p. 47–63), letterlijk overgenomen uit de tekstexport
BLOKKEN = json.loads((HIER / 'bron' / 'praktijkblokken_1_2.json').read_text())
# vak = (naam, afmeting, bezetting, aantal spelers incl. keeper)
ORG = {
 'P1': dict(veld='3 vakken van 14 × 12 m, twee poortjes op de verre lijn',
    a=[('Vak 1', '14 × 12', 'K als aangever (3) · 9 · 6 · verdediger · 2 wissels', 6), ('Vak 2', '14 × 12', 'K als aangever (3) · 9 · 6 · verdediger · 2 wissels', 6), ('Vak 3', '14 × 12', '3 · 9 · 6 · verdediger · 1 wissel', 5)],
    b=[('Vak 1', '14 × 12', '3 tegen 3 · K als neutrale aangever', 7), ('Vak 2', '14 × 12', '3 tegen 3 · K als neutrale aangever', 7), ('Vak 3', '14 × 12', '2 tegen 1', 3)],
    keeper='Speelt de spits in; vanaf 12 min neutrale aangever', wissel='De wissel komt in na drie starts', actief='± 85 %'),
 'P2': dict(veld='3 vakken van 20 × 15 m met een eindvak van 3 m',
    a=[('Vak 1', '20 × 15', 'K als 3 · 6 · 8 · 2 jagers · 1 wachtende jager', 6), ('Vak 2', '20 × 15', 'K als 3 · 6 · 8 · 2 jagers · 1 wachtende jager', 6), ('Vak 3', '20 × 15', '3 · 6 · 8 · 2 jagers', 5)],
    b=[('Vak 1', '20 × 15', 'K + 3 aanvallers tegen 4 verdedigers', 8), ('Vak 2', '20 × 15', 'K + 3 aanvallers tegen 4 verdedigers', 8), ('Starter', '—', 'speelt de eerste bal in, wisselt per start', 1)],
    keeper='Opbouwer (3): de echte startpositie', wissel='De wachtende jager wisselt per start', actief='± 90 %'),
 'P3': dict(veld='3 vakken van 18 × 14 m met twee doeltjes, plus vak 4 met een groot doel',
    a=[('Vak 1', '18 × 14', '2 aanvallers · 1 verdediger · 1 wachtend', 4), ('Vak 2', '18 × 14', '2 aanvallers · 1 verdediger · 1 wachtend', 4), ('Vak 3', '18 × 14', '2 aanvallers · 1 verdediger · 1 wachtend', 4), ('Vak 4', '18 × 14', '2 tegen 1 op groot doel · beide keepers', 5)],
    b=[('Vak 1', '18 × 14', '3 tegen 3 op vier doeltjes', 6), ('Vak 2', '18 × 14', '3 tegen 3 op vier doeltjes', 6), ('Vak 4', '18 × 14', '2 tegen 1 op groot doel · beide keepers', 5)],
    keeper='Om de beurt op doel; de ander speelt in', wissel='Keepers wisselen per drie aanvallen', actief='± 85 %'),
 'P4': dict(veld='2 velden van 28 × 24 m met doel en keeper, twee counterpoortjes',
    a=[('Veld 1', '28 × 24', 'K · 2 aanvalstrio’s · 2 verdedigers', 9), ('Veld 2', '28 × 24', 'K · 1 trio · 1 duo · 2 verdedigers', 8)],
    b=[('Veld 1', '28 × 24', '4 tegen 3 met K', 8), ('Veld 2', '28 × 24', '4 tegen 3 met K', 8), ('Aangever', '—', 'rouleert', 1)],
    keeper='Op doel, en counter na balwinst', wissel='Trio’s wisselen per aanval', actief='± 85 %'),
 'P5': dict(veld='2 vakken van 20 × 18 m met doel en keeper',
    a=[('Doel 1', '20 × 18', 'K · 2 golven van 2 aanvallers + 1 verdediger · 1 aangever · 1 wachtend', 9), ('Doel 2', '20 × 18', 'K · 2 golven van 2 aanvallers + 1 verdediger · 1 aangever', 8)],
    b=None, keeper='Op doel; na balwinst scoort hij met een pass naar de aangever', wissel='Golven gaan om en om', actief='± 75 %'),
 'P6': dict(veld='3 vakken van 22 × 16 m met een diep eindvak van 3 m',
    a=[('Vak 1', '22 × 16', 'K + passer + aanspeelpunt tegen 9 en 6 · 1 wachtende jager', 6), ('Vak 2', '22 × 16', 'K + passer + aanspeelpunt tegen 9 en 6 · 1 wachtende jager', 6), ('Vak 3', '22 × 16', '2 passers + aanspeelpunt tegen 9 en 6', 5)],
    b=[('Vak 1', '22 × 16', '3 tegen 3 · K als vaste opbouwer · 1 wissel', 8), ('Vak 2', '22 × 16', '3 tegen 3 · K als vaste opbouwer · 2 wissels', 9)],
    keeper='Opbouwer: wisselt van kant', wissel='De wachtende jager per start; wissels per beurt', actief='± 90 %'),
 'P7': dict(veld='2 flankvakken van 20 × 14 m met twee poorten aan elke kant',
    a=[('Vak 1', '20 × 14', 'K speelt in · 3 opbouwers tegen 3 jagers · 1 wissel', 8), ('Vak 2', '20 × 14', 'K speelt in · 3 opbouwers tegen 3 jagers · 2 wissels', 9)],
    b=None, keeper='Speelt in naar de back: de echte aanleiding', wissel='Wissel na elke start', actief='± 85 %'),
 'P8a': dict(veld='Veld 1: 26 × 20 m met poortjes. Veld 2: twee doelen met keepers',
    a=[('Veld 1', '26 × 20', '4 tegen 4 op poortjes', 8), ('Veld 2', '26 × 20', '3 tegen 3 · beide keepers op doel', 8), ('Wissel', '—', 'rouleert per 3 minuten', 1)],
    b=None, keeper='Op doel, met de eerste pass na een vangbal', wissel='Rouleren per 3 minuten', actief='± 95 %'),
 'P8b': dict(veld='Als P8a. Laatste ronde: veld 1 met grote doelen',
    a=[('Veld 1', '28 × 20', '4 tegen 4 op kleine doelen', 8), ('Veld 2', '28 × 20', '3 tegen 3 · beide keepers op doel', 8), ('Wissel', '—', 'rouleert per 3 minuten', 1)],
    b=[('Veld 1', '28 × 20', '4 tegen 4 · beide keepers op grote doelen', 10), ('Veld 2', '28 × 20', '3 tegen 3 op kleine doelen', 6), ('Wissel', '—', 'rouleert per 3 minuten', 1)],
    keeper='Op doel; snelle uitworp', wissel='Rouleren per 3 minuten', actief='± 95 %'),
}
for p, o in ORG.items():
    for deel in ('a', 'b'):
        if o[deel]:
            n = sum(x[3] for x in o[deel]); assert n == 17, (p, deel, n)
blokken = []
for b in BLOKKEN:
    p = b['p']; o = ORG[p]
    blokken.append(dict(p=p, probleem=R['voetbalproblemen'][p], titel=b['titel'].split('   ', 1)[-1].strip(), doel=b['doel'], organisatie_1_2=b['organisatie'],
        fasen=[dict(tijd='0–4', niveau='Uitvoeren', tekst=b['f1']), dict(tijd='4–12', niveau='Herkennen en kiezen', tekst=b['f2']), dict(tijd='12–24', niveau='Afstemmen', tekst=b['f3'])],
        coachvraag=b['coachvraag'], zaterdag=b['zaterdag'], bron_1_2=b['pagina'],
        veld=o['veld'], indeling_0_12=o['a'], indeling_12_24=o['b'] or o['a'], keeper=o['keeper'], wissel=o['wissel'], actief_schatting=o['actief'],
        kaarten=[c for c, v in sorted(V.items()) if v['p_primair'] == p]))
R['praktijkblokken'] = blokken
R['titel'] = R['titel'].replace('0.1', '0.2') if '0.1' in R['titel'] else R['titel']
R['versie_register'] = '0.2 (16-12-2026): begrippen, eigen formulering A04 A29 V01 V11 T01–T03, planningsvoorstel, praktijkblokken 15 + 2'
PAD.write_text(json.dumps(R, ensure_ascii=False, indent=1))
print('register bijgewerkt:', len(R['begrippen']), 'begrippen,', len(EIGEN), 'kaarten,', len(TK), 'T-kaarten,', sum(len(x) for x in VOORSTEL.values()), 'planningsvoorstellen,', len(R.get('praktijkblokken', [])), 'praktijkblokken')
