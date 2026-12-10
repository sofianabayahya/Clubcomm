# ClubComm — Besluiten

Hier leggen we vast wat we samen besluiten over hoe ClubComm (versie 2) moet werken.
Dit is de bouwlijst: wat hier staat, bouwen we.

Laatst bijgewerkt: 10 december 2026 (t/m Besluit NNN)

## Hoe dit bestand werkt (borging)
- **Het nieuwste besluit geldt.** Verandert een nieuw besluit iets aan een ouder besluit, dan krijgt het oude besluit bovenaan de regel *"◐ Deels herzien door Besluit X"* (of *"✖ Vervangen door …"*), en passen we het **register** hieronder aan. Zo wordt een oude afspraak nooit meer los gebruikt.
- **Afgewezen is afgewezen.** Ideeën die we bewust niet doen, staan onderaan bij **Afgewezen ideeën**, met de reden. Voordat er een nieuw idee wordt voorgesteld, kijken we eerst daar. Komt een afgewezen idee toch terug, dan zeggen we dat erbij ("dit was afgewezen in Besluit X, omdat …") en beslist de initiatiefnemer opnieuw.
- **Ideeën en open vragen** staan onderaan bij *Later / ideeën* en *Nog te bespreken*, elk met een status. Wordt een idee een besluit of afgewezen, dan verhuist het.
- **Volgorde in dit bestand:** eerst de ontwerpprincipes en de basis (Besluit 1 t/m 13 en 16), daarna van nieuw naar oud (95, 94, … 14). Het register hierboven staat altijd op nummer.
- **Voorstellen** (nog geen besluit) staan in `docs/onderzoek/`.
- **Gericht lezen (29-10):** dit bestand blijft de enige bron van waarheid, maar wordt niet bij elke opdracht helemaal gelezen. Begin bij `docs/kaart.md` (welke besluiten bij welk onderwerp), zoek dan op `## Besluit N` en op een zoekwoord, en zoek altijd een zoekwoord in *Afgewezen ideeën*. Lees het hele Register en de geraakte besluiten bij een nieuw besluit, nieuwe functionaliteit of een wijziging die meer modules raakt. Borgen gebeurt naar de maat van de opdracht (S, M, L in `CLAUDE.md`): een kleine aanpassing (S) krijgt geen besluit.
- **Drie sporen (29-10):** alleen Spoor 3 (ClubComm) geeft een besluitnummer en werkt dit register bij. Spoor 1 (persoonlijk) en Spoor 2 (Swift) schrijven *"Voorstel Spoor X — …"* in hun eigen map (`docs/methodiek/…`). Een nieuw besluit heet tijdens het werk *Besluit 159*; het nummer (het eerstvolgende vrije, `npm run check`) komt pas vlak vóór samenvoegen, bij het bijwerken van de overdracht (werkafspraak 04-11, `docs/onderzoek/besluitnummers/voorstel.md`). Een kop `## Besluit 159` hoort nooit op `main`.

## Register
◐ = een deel geldt nog; lees het nieuwere besluit erbij. ✖ = geldt niet meer (alleen geschiedenis).

**Spoor** (sinds 29-10, zie `docs/sporen.md`): 3 = ClubComm (platform, alle clubs); 1 · 3 = inhoud van Spoor 1 (persoonlijke methodiek, nu via het DCG-clubprofiel) die in het platform is gebouwd; 2 = Swift (nog geen). Oudere besluiten staan op 3 tenzij ze over de methodiek gaan.

| Nr | Spoor | Onderwerp | Status | Herzien |
|---|---|---|---|---|
| NNN | 3 | Wedstrijden bijhouden uit de Sportlink-agenda (iCal) per team: de HJO/clubbeheerder koppelt de link één keer (Teams → team → *Wedstrijdagenda*); de link staat in een afgeschermde tabel en komt nooit terug in de app (migratie 038). De server haalt de agenda op woensdag, donderdag en zaterdag vanaf 07:30 op (een nieuwe link meteen). Nieuw = erbij; andere tijd of dag en afgelast = bijgewerkt via de regels van Besluit 184, met bericht aan de ouders (zelfde dag binnen 7 dagen, andere dag altijd, nieuw binnen 7 dagen); verdwenen = vraag bij *Actie nodig* van trainer en teamleider; zelf afgelast gaat nooit vanzelf weer door; lukt ophalen twee keer niet, dan een melding. Plakken (Besluit 168) blijft | ✅ geldt |  |
| 186 | 3 | Berichten: ontvangers (ook ouders) kunnen weer lezen, antwoorden en archiveren. De bewaker liet bij een bericht van een ander alleen *gelezen* en *antw* toe, terwijl `bericht_bij` ook *gelezenOp* en *archief* schrijft; daardoor werd elke poging geweigerd en meldde de app steeds *Geen verbinding*. Migratie 036: `bericht_bij` mag het (alleen eigen id, alleen dit bericht); een rechtstreekse wijziging blijft beperkt. De app probeert een geweigerde berichtwijziging niet eindeloos opnieuw | ✅ geldt |  |
| 185 | 3 | Uitleg via ⓘ uit het opleidingsprofiel: in de trainingskaart naast het voetbalprobleem, gereedschap A en B en de leerniveaus, en naast *Leerniveau* in het venster van een plek (daar klapt de uitleg ter plekke open). De tekst komt alleen uit het profiel: geen invoer, geen kopie; zonder tekst geen ⓘ. Niet bij filters en keuzes | ✅ geldt | |
| 184 | 3 | Wedstrijd verplaatsen of afgelasten, één wedstrijd met drie standen: (1) zelfde dag, andere tijd: afmeldingen en taken blijven, verzamelen schuift mee, binnen 7 dagen *Opslaan en ouders inlichten*; (2) andere dag of *verplaatst, datum volgt*: afmeldingen, taken en vervoer van de oude dag vervallen (bewaard, niet gewist) en de ouders krijgen altijd een bericht; (3) afgelast via Teams en via de teamleider hetzelfde, met bericht. De teamleider kan datum en aftrap zelf aanpassen. Label *Gewijzigd · was …* / *Verplaatst · was …* bij de ouder | ✅ geldt |  |
| 183 | 3 | Varianten zonder verschuiven, en de variant van vandaag op het veld: een variant heeft een **vaste code** en een plek in een training bewaart die code (niet meer de plaats in de lijst); een plek met een volgnummer van vóór dit besluit blijft leesbaar en krijgt bij opslaan de code. **Weghalen = verbergen**: niet meer te kiezen voor nieuwe trainingen, wel zichtbaar waar hij al gekozen was (*niet meer in gebruik*). Geopend vanuit een training met een variant: bovenaan *Vandaag: …* met wat anders is en de tekening van de variant (of de basis als de variant geen eigen tekening heeft), de basisvorm ingeklapt; ook in het tekeningetje van de regel en op de print. Keuze in het venster van de plek: *Welke uitvoering vandaag?*. Geen migratie, geen omzetscript (productie 17-11: 0 plekken met een variant), rechten ongewijzigd. Bekend risico H5 blijft: de inhoud en tekening van een vorm of variant aanpassen verandert ook wat een gegeven training toont | ✅ geldt | |
| 182 | 3 | Wedstrijdarchief: het tabblad Wedstrijd heeft *Vandaag · Gespeeld · Seizoen*; onder *Gespeeld* per wedstrijd de uitslag (doelpunten met minuut), de basis op positie, de wissels (▲ erin, ▼ eruit) en voor de trainer de minuten; staf past basis, wissels en doelpunten achteraf aan en de seizoensminuten worden opnieuw uitgerekend zonder dubbel tellen | ✅ geldt |  |
| 181 | 3 | Wedstrijd bijhouden zonder iets kwijt te raken: (1) de timekeeper kan via de app echt opslaan (migratie 035: de bewaker weigerde elke upsert van een niet-stafslid, ook als de wedstrijd al bestond); (2) doelpunten en uitslag ook als reservekopie op de telefoon, teruggezet als verversen ze wegneemt; (3) op het scorebord *Opgeslagen* of *Nog niet opgeslagen · staat veilig op deze telefoon*; (4) het scherm blijft aan zolang het scorebord van een lopende wedstrijd open staat; (5) wie de uitslag niet mag opslaan, stuurt geen uitslagbericht: dat gaat bij *Overnemen* door de trainer | ✅ geldt |  |
| 180 | 3 | Huisstijl ClubComm (*Krijtbord*, variant C2.1-wit): het bestaande logo ongewijzigd en het sterkste kleuraccent; **witte navigatie** met het gekozen item als lichtblauwe afgeronde rechthoek; werkgebied lichtgrijs; navy alleen voor tekst en kleine vlakken; eigen letter **Archivo** (lokaal, rem-maten); één betekenis per kleur en vorm (pion = wacht op jou, haltes, krijtlijnen, trainingsbalk); pion **#EA580C**; clubkleur alleen in embleem en thuis-teken. Uitgewerkt in `docs/DESIGN.md`; invoeren in vijf stappen, elk een eigen pull request met voorbeeld. Geen functie, gegevens of rechten | ✅ geldt |  |
| 179 | 3 | Opstelling per kleur, geen namen in de tekening: de tekening toont alleen de nummers (namen erin werd te druk). Onder de tekening **Rood · Geel** (met *ingedeeld / plekken*); tik een kleur en zie die lijst: nummer, positie en naam, keeper eerst. Indelen door een regel of een speler in de tekening te tikken; wisselen zoals Besluit 175; tik je een speler van de andere kleur, dan toont de lijst die kleur. Blok heet *Opstelling*, ingeklapt tot er namen zijn. Op het veld: tekening zonder namen en dezelfde lijst per kleur om te lezen (*Opstelling aanpassen*; *Zonder namen* vervalt). Print: tekening zonder namen, lijst per team met alleen de ingevulde namen. Geen migratie, rechten ongewijzigd | ✅ geldt | |
| 178 | 3 | De volgende stap achter elke trainer in de lijst Trainers (pakket): **③ traject starten** en **④ eerste moment plannen** in blauw (wat de HO per trainer doet); grijs *kennismaking nog niet gestuurd*, *wacht op kennismaking*, *traint vooral voor het plezier*; met een moment zoals eerder (*traject 1/2 · volgend …*). Bovenaan één regel *n trainers zonder kennismaking · Nodig ze in één keer uit* en *n trainers wachten op een stap van jou (③ of ④)*. Niet gesorteerd: de lijst blijft op naam. Geen nieuwe gegevens of rechten | ✅ geldt |  |
| 177 | 3 | De stappen van de HO per trainer op één plek (pakket *Trainers begeleiden*): in het snelvenster en het dossier *Van start tot eerste moment* (① Toegevoegd ② Kennismaking ③ Traject starten ④ Eerste begeleidingsmoment) met één knop voor de volgende stap, weg zodra er een moment is. *Trainer toevoegen*: kennismaking meteen in de welkomstmail (standaard aan). *Traject starten* in eenvoudige taal volgens de HO-A (voorbereiding → planningsgesprek → praktijk → reflectiegesprek → nazorg); *Vragen vooraf (de voorbereiding)*: kort 4 of uitgebreid 8 (training) / 9 (wedstrijd), voorstel uit de kennismaking (uitgebreid bij KNVB-diploma of opleiding); meteen het eerste moment kiezen (of later). Geen nieuwe gegevens of rechten | ✅ geldt | aangevuld door 178 (de volgende stap ook in de lijst) |
| 175 | 3 | Opstelling met namen in de tekening: *Wie speelt waar* staat bij elke vorm met spelers in de tekening **ingeklapt** (*namen erbij*) en staat open zodra er namen zijn. Indelen alleen via de tekening (rood en geel samen, ook spelers **zonder nummer**): tik een speler, tik een naam; staat die naam al ergens, dan wisselen ze. Onder de tekening de **lijst per team** (nummer = positie: *Rood: K Bram · 2 Daan …*), ook Op het veld en op de print. Op het veld: een tik op de vorm toont tekening en lijst (*Namen aanpassen*, *Zonder namen*); geopend vanuit een training *Namen erbij*. Namen horen bij de training, niet bij de vorm. Geen migratie, rechten ongewijzigd | ◐ deels herzien | door 179 (geen namen in de tekening; lijst per kleur, Rood of Geel; blok heet Opstelling) |
| 176 | 3 | Tabbladen van Training heten naar wat je doet: **Op het veld · Voorbereiden · Vormen · Seizoen** (was Week · Plannen · Vormenbank · Lijn). Zelfde schermen en volgorde; op de telefoon staat Op het veld eerst, op de laptop Seizoen · Voorbereiden · Op het veld · Vormen | ✅ geldt | |
| 174 | 3 | Vormenbank op de laptop (vanaf 1100 px): compacte lijst links (kleine tekening, naam, spelers, minuten; zoeken, filter en *Nieuwe oefenvorm* erboven), de gekozen vorm rechts met dezelfde inhoud als het venster (tekening, *Zet in een training…*, *Dupliceren*, *Printen*, *Bewerken*, organisatie, coachpunten, materiaal); zonder keuze de eerste vorm open; 1 tik per vorm. Smaller dan 1100 px en op de telefoon ongewijzigd (kaarten en het venster). Geen nieuwe gegevens of rechten | ◐ deels herzien | door 176 (het tabblad Vormenbank heet Vormen) |
| 173 | 3 | Wie speelt waar: per training, bij de vorm waar je het wilt (meestal de partij), per nummer uit de tekening (teamkleur + rugnummer, keeper = K) de speler die die rol vandaag speelt, uit wie er is. ClubComm stelt niemand voor; het toont hoe vaak iemand trainde (laatste 6) en wat hij vorige keer speelde. Zichtbaar in het venster van de plek, op de regel in Plannen, als link in Week en op de print onder de tekening. Bewaard in de training (scope eigen); geen migratie, rechten ongewijzigd | ◐ deels herzien | door 175 (de indeling staat in de tekening zelf, ook spelers zonder nummer; wisselen in twee tikken; Week toont de tekening met namen in plaats van een link) |
| 172 | 3 | Keepers tellen mee en het nummerbalkje blijft open. Uit de aanwezigheid (anders: niet afgemeld) telt ClubComm **veldspelers en keepers apart** (*13 spelers + 2 keepers verwacht*); een vorm **past** als het totaal klopt (spelers + keepers van de vorm), een extra keeper **speelt mee in het veld** (één zin, geen waarschuwing). Tekentool: met het paneel *Spelers* open een **speler** tikken houdt het paneel open en kiest die speler; een leeg stuk veld sluit het (Besluit 152 blijft) | ✅ geldt | |
| 171 | 3 | Lijst en detail naast elkaar op de laptop (vanaf 1100 px): **Trainers** (HO en TC bij het pakket) = lijst links, dossier van de gekozen trainer rechts (1 tik per trainer, geen snelvenster); **Berichten** (elke rol) = lijst links, gesprek rechts met het reactievak, het eerste gesprek dat op je wacht staat meteen open. Gekozen regel blauw gemarkeerd; het menu links blijft staan. Smaller dan 1100 px en op de telefoon ongewijzigd (Besluit 113). Geen nieuwe gegevens of rechten | ✅ geldt |  |
| 170 | 3 | Lange beheerlijsten ingeklapt met zoeken: **Rollen** = mensen per rol ingeklapt (*Trainers (15) · Teamleiders · … · Ouders*; iemand met twee rollen in beide), zoeken op naam, team of rol (opent de groep met de treffer), één oranje regel *n teams zonder trainer of teamleider* (buiten het pakket ook teamleider) die per team *Persoon toevoegen* opent met de rol al gekozen. **Seizoen** (en Teams van de HO) = teams per bouw ingeklapt met *n zonder trainer* in de kop, zoeken bij meer dan 6 teams; bij weinig teams of één bouw open. Open of dicht blijft zo zolang de app open is. Geen nieuwe gegevens of rechten | ✅ geldt |  |
| 169 | 3 | Plannen op de laptop als gesplitst scherm: de afspraak van de vorige training, *Waarom deze training* en de tijd staan rechts naast de training, open (geen tikken). Op de telefoon blijft het zoals Besluit 167. Geen vaste kop, geen kloktijden | ✅ geldt | |
| 168 | 3 | Wedstrijden aanpassen en Mijn traject als tijdlijn: in het teamvenster (Teams) is elke wedstrijd tikbaar (tegenstander, datum, aftrap, thuis/uit, veld; *Afgelast* aan/uit; *Verwijderen* met bevestiging, niet zolang er een begeleidingsmoment op staat); verandert datum of aftrap, dan schuift het moment mee en krijgt de trainer één bericht. Opnieuw plakken vergelijkt per datum: *gelijk*, **gewijzigd** (*was …*) of **nieuw**, één knop; wat niet meer in het programma staat, blijft staan. Trainer: *Mijn ontwikkeling* toont *Mijn traject* als tijdlijn van oud naar nieuw (kennismaking, momenten, trainingen met feedback, het volgende moment *nu*, afronden; na 6 afgeronde stappen *Eerder*). Geen nieuwe gegevens of rechten | ◐ deels herzien | 184 |
| 167 | 3 | Plannen minder dubbel: afspraak van de vorige training los bovenaan, onderbouwing ingeklapt (*Waarom deze training · voetbalprobleem*), tijd in één regel (*✓ 68 van 68 min ingepland*, open bij te veel), vormen die niet bij het aantal spelers passen één keer benoemd met per plek *past niet* (geen *gemaakt voor …* op elke regel), geen *x van y plekken ingevuld*, Vormenbank op de telefoon ingeklapt | ◐ deels herzien | door 169 (op de laptop rechts en open); door 172 (de melding *past niet* telt keepers mee) |
| 166 | 3 | Home van begeleider en trainer bij het pakket Trainers begeleiden: **begeleider (HO, TC)** = Vandaag · *Actie nodig* (begeleidingsmomenten deze week, uitgewerkte trainingen van trainers zonder feedback als meekijken aan staat, max. 3, tot 7 dagen na de datum; *n trainers zonder kennismaking* met eerst een venster) · *Mijn trajecten* (één regel per trainer: *1 van 2 · volgend*, balk, label *plannen*; tik = dossier) · *Deze week* als één regel met **Week** (de week van Besluit 146 erachter). **Trainer** = *Actie nodig* · *Mijn volgende training* (**Training maken/openen**, **Nieuwe oefenvorm**, zin over meekijken) · *Van je begeleider* (laatste feedback, 14 dagen) · *Mijn traject* (stand en leerdoel, *Alles over mijn begeleiding*). Geen nieuwe gegevens of rechten | ✅ geldt |  |
| 165 | 3 | Week rustiger, oefenvorm sneller invullen: in Week geen *min gepland* en geen tijdsbalk (alleen de waarschuwing bij te veel ingepland; de tijd blijft in Plannen), de afspraak van de vorige training bovenaan, de onderbouwing ingeklapt onder *Waarom deze training* (samenvatting A/B en leerniveau). Bewerken: *Opzet* (spelers, keepers, minuten, afmeting) ingeklapt met samenvatting, hulpvraag in het lege vak, varianten en groepsgroottes ingeklapt met aantal. *Uit je tekening*: spelers per kleur en keepers overnemen met één tik, alleen in lege velden | ◐ deels herzien | door 167 (Plannen volgt dezelfde lijn) |
| 164 | 3 | Oefenvorm invoeren: compacte basis (naam, tekening, spelers/minuten/keepers, afmeting, doel, **organisatie**, **spelverloop**, **spelregels**, coachpunten); *Kenmerken* ingeklapt met samenvatting (open zolang een club met leerdoelen nog geen hoofdleerdoel heeft), *Eigen notities* ingeklapt; **schakelvorm** als kenmerk, ook bij *wisselende rollen of richtingen*, zichtbaar op kaart en print en vindbaar met zoeken; speelrichting *meer*. Bestaande tekst wordt niet gesplitst | ◐ deels herzien | door 165 (hulpvraag in het lege vak in plaats van een regel eronder) |
| 163 | 3 | Plannen: een vorm weghalen zonder de plek kwijt te raken. In het venster van een vorm op een plek staat **Vorm uit A1 halen** (de plek blijft, leeg, met zijn minuten); een lege plek heeft **Plek A1 verwijderen**; een vorm **zonder plek** krijgt in één tik weer een plek (een lege plek, of een plek die volgens het sjabloon **ontbreekt**, op de plaats uit het sjabloon). Elke manier van weghalen heeft **Ongedaan maken**, alleen als de training intussen niet is veranderd. Geen nieuw veld, geen migratie | ✅ geldt |  |
| 162 | 3 | Tekentool: een hoedje is ongeveer 70% van een speler (schaal 0,6 in plaats van 0,85); plek, kleuren, menuknop en aantikken (tikvlak, Besluit 160) blijven; bestaande tekeningen vanzelf | ✅ geldt |  |
| 161 | 3 | Trainerspilot: trainers tekenen en bewaren zelf oefenvormen (geen plicht om trainingen digitaal uit te werken of te delen); clubbibliotheek niet in gebruik, geen automatische publicatie, publiceren alleen met toestemming of deelafspraak, de HJO selecteert later; geen bouwprioriteit | ✅ geldt | |
| 160 | 3 | Tekentool: met *Kies* heeft elk object een **onzichtbaar tikvlak van 44 px**: een tik net naast een object kiest het dichtstbijzijnde binnen 22 px. Met een gereedschap aan zoals het was. Op alle schermen; de tekening verandert niet. Gemeten op de telefoon: raak 97–98% (was 15–40%) | ✅ besloten (wacht op samenvoegen) |  |
| 159 | 3 | Meekijken met trainingen in de app: trainingen en de vormen erin `trainerplan` (rest `eigen`); begeleider van de bouw leest in het dossier (*Trainingen*, met tekeningen), alleen lezen; feedback per training (`trainingFeedback`, bericht aan de trainer); trainer ziet feedback en dat er wordt meegekeken; Regels → Meekijken | ✅ geldt | |
| 158 | 3 | Tekentool, drie verbeteringen op de telefoon en daarbuiten: op de telefoon staand staan **Kopie** en **Weg** voor de gekozen speler in de **kop van het paneel** *Spelers* (de balk onder het veld lag daar achter het paneel) en het veld krimpt mee als het paneel hoger wordt; de **kleurrondjes** bij *kleur wijzigen* krijgen een **tikvlak van 44 px** (het rondje blijft ± 28 px; met schermlezernaam en *aan/uit*); de **tip** op de telefoon wijkt zolang het paneel *Spelers* open is, zodat het veld ook de eerste keer volledig zichtbaar is | ✅ besloten (wacht op samenvoegen) |  |
| 157 | 3 | Tekentool, telefoon **gekanteld** (breed en lager dan 500 px): eigen indeling met de rail **links**, de bovenbalk op **één regel**, geen tip en geen hulptekst, het veld **past in de hoogte**; het paneel *Spelers* ligt **rechts naast het veld** (hoogstens 330 px, scrollt). Staand, tablet en laptop ongewijzigd | ✅ besloten (wacht op samenvoegen) |  |
| 156 | 3 | Tekentool, paneel *Spelers*: één team tegelijk met zes teamkleuren (nieuw: **oranje** en **roze**), per team **rondje of driehoek**, nummers 1–11 en *Zonder nummer* voor **elk** team, *＋ Losse speler*, Trainer en Keeper in het paneel. Telefoon: het paneel ligt **vast onderaan** en het veld blijft erboven zichtbaar; bovenbalk in twee regels (↶ ↷); de tip blijft weg na wegtikken. Laptop: hetzelfde paneel naast de rail. Oude tekeningen ongewijzigd | ◐ deels herzien | door 157 (gekanteld ligt het paneel rechts naast het veld) |
| 155 | 3 | Korte evaluatie en labels uit het profiel: `evaluatie.kort` bepaalt welke vragen na de training open staan en in welke volgorde (DCG: doel/situatie · gedrag · toepassing · volgende leerstap; *Weerstand* naar Verdiepende analyse); zonder `kort` alles zoals voorheen; vraagteksten en antwoorden ongewijzigd. *Handelingen in gekozen vormen* in plaats van *Accenten*. DCG-profiel v4: *Loskomen uit de dekkingsschaduw*, *Afremmen* (codes ongewijzigd); database-update apart akkoord | geldt (profiel v4 in de database sinds 04-11) | — |
| 154 | 3 | Begeleider (HO, TC) ziet alleen trainers in zijn werkgebied, ook in de database: werkgebied leeg = hele club, anders een gedeelde bouw met een team waar de persoon trainer is (berekend uit het team, niets opgeslagen); geldt voor `trainerzelf`, `trainerdossier` en straks `trainerplan`; geen toewijzing per begeleider; `admin` telt hier niet; uitvoering (034) apart | ✅ geldt (nog niet gebouwd) | |
| 153 | 3 | Tekentool, veldlijnen: **penaltystip** (11 m), **halve maan** (9,15 m rond de stip, buiten de 16), **hoekschopboogjes** (1 m) en **middenstip** op 11×11 (liggend en staand) en Half veld; niet op 8×8, 6×6 en Vak (pupillenvelden pas met hun KNVB-maat). Bestaande tekeningen krijgen de lijnen vanzelf; gegevens ongewijzigd | ✅ besloten (wacht op samenvoegen) |  |
| 152 | 3 | Tekentool: een menu sluiten zet niets onbedoeld neer. **×** = klaar (het gereedschap gaat uit, in elk menu); het menu **Spelers** zet bij openen geen gereedschap aan (losse speler = kleur tikken, dan het veld; sneltoetsen ongewijzigd). De snelle route *Hoedjes → tik op het veld* blijft. Geen gegevenswijziging | ◐ deels herzien | door 172 (een speler tikken met het paneel Spelers open sluit het paneel niet) |
| 151 | 3 | Documentatie en presentatie: functiekaarten in docs/handleiding (nieuw) als enige bron (blokken per niveau, bundels per uitgave); drie statussen (Concept · Gereed · Gepubliceerd, alleen wat in productie is); blok Documentatie-impact in elke pull request; borging pas na de bevestigde release; vast scenario bestuursdemo | ✅ geldt | |
| 150 | 3 | Eerste keuzes en meldingen (onder Besluit 149): een lege training vraagt *Hoe wil je beginnen?* met *Eerdere training gebruiken* (alleen als er een is) en *Zelf samenstellen* (oefenvorm, spacing met uitleg, sjabloon als het profiel er een heeft); ⋯, Kopiëren en Printen pas bij een gevulde training; lege Vormenbank: één kaart *Nieuwe oefenvorm maken* met *Wat gebeurt er?* en geen lege bankstrook; overal *oefenvorm*; een melding vangt de tik zelf en vervaagt 0,25 s zichtbaar, geen welkomstmelding | ✅ geldt |  |
| 149 | 3 | Vrijwilligersprincipe (algemene ontwerpstandaard): *een trainer krijgt altijd hulp aangeboden, maar hoeft niets onnodig in te vullen*. Drie lagen als gebruiksmogelijkheden (Draaien · Trainen · Ontwikkelen), geen rollen of niveaus en nooit invloed op rechten; vrijwillig behalve beveiliging, gegevensintegriteit en afspraken tussen mensen (bijv. minimale voorbereiding bij een aangekondigde observatie); tien ontwerpregels en vier toetsvragen | ✅ geldt |  |
| 148 | 3 | Tekentool, rugnummers: een nummerknop **verwijdert nooit** meer; staat het nummer er al, dan **kiest** hij die speler (bij een dubbel nummer eerst de eerst neergezette, nog een keer = de volgende). Een met de knop gekozen speler houdt zijn nummer; nummer wijzigen = de speler op het veld aantikken en dan een nummer (dubbel mag, geen ruil meer) of *Ander nummer…* (1–99). Nieuwe speler = **eerste vrije** nummer. *Opstelling* gebruikt de nummers van de balk (keeper hoort bij het team en is 1; spits 3-3-1 = 9). Oude tekeningen ongewijzigd, geen migratie | ✅ besloten (wacht op samenvoegen) |  |
| 147 | 3 | Gereedschap vastleggen bij een gegeven training: per plek een momentopname (`vast`: gereedschap, *ook*, vaardigheden met hun leerlijn van toen, profiel en versie, datum, bron) bij de eerste keer *gegeven*. Daarna telt die, ook als de koppeling in de Vormenbank verandert. Ongeldige momentopname = minuten bij geen gereedschap, nooit stil terugvallen op de koppeling van nu. Terugzetten bewaart; opnieuw aanvinken legt niets nieuws vast. Correctie (andere vorm, toevoegen, ook na terugzetten) = meteen vastleggen; plek zonder momentopname op een vastgelegde training = niet toegerekend; kopiëren neemt niets mee, ook geen vastlegdatum van de doeltraining. Oude gegeven trainingen blijven ongewijzigd. Melding in de Vormenbank | geldt | — |
| 146 | 3 | Begeleider bij het pakket Trainers begeleiden: HO = *Home · Trainers · Teams · Berichten*, TC = *Home · Trainers · Berichten*. Home = Actie nodig + de week van je trainers (dagknoppen met aantal, bouwfilter, *Wedstrijden · Trainingen · Beide*, *Alleen thuis*; per regel tijd · team · trainer · thuis/uit · tegenstander · veld) met *Begeleiden* in 2 tikken. Trainers = compacte lijst (één regel per trainer, *Alle (n) · Traject (n)*, zoeken) met een snelvenster; de grote trajectkaart wordt één regel. Geen nieuwe gegevens of rechten | ◐ deels herzien | door 166 (Home = Actie nodig · Mijn trajecten · Deze week als één regel; de week staat achter **Week**) |
| 145 | 3 | Een geplaatste vorm verplaatsen: in het venster van de vorm *Verplaatsen naar* Start · A1 · A2 · B1 · B2 · Partij; lege plek = erheen, bezette plek = wisselen; minuten, variant, notitie, vastgezet leerniveau en fase gaan mee, de plek houdt code en voorstellen; tijd blijft gelijk; ongedaan maken. Start is niet verplicht. Geen nieuw veld | ◐ deels herzien | aangevuld door 163 (een vorm zonder plek krijgt weer een plek); door 173 (de indeling *wie speelt waar* gaat mee met de vorm) |
| 144 | 3 | Trainingskaart in Plannen: vijf vaste regels *Wat · Waar · Welke · Niveau · Mee uit vorige*, elk met herkomst (*Eigen · Periodisering · Weekvoorstel*); het weekvoorstel staat apart en vult nooit vanzelf in; *Accenten in gekozen vormen* (geen trainingsaccent); *Mee uit vorige* toont alleen een zin die begint met *Afspraak:* plus de bestaande evaluatiegegevens, met een link; wedstrijdsituatie apart van het dagthema; één momentopname *Oorspronkelijke planning* bij de eerste wijziging van een concept; weekplan alleen weekvelden. Bestaande trainingen en weekplannen ongewijzigd | ◐ deels herzien (bestaande weekplannen: correctie wacht op akkoord) | door 155 (*Accenten in gekozen vormen* heet *Handelingen in gekozen vormen*); door 165 (in Week ingeklapt onder *Waarom deze training*; *Mee uit vorige* bovenaan); door 167 (in Plannen ingeklapt; *Mee uit vorige* los erboven) |
| 143 | 3 | De trainer is eigenaar van zijn eigen teksten (kennismaking, vragenlijst vooraf, reflectie): HO, TC en beheerder kunnen ze niet namens hem schrijven, wijzigen of verwijderen; alleen *gevraagd* zetten. Overnemen uit het evaluatieformulier = **begeleiderstekst** in het moment; de trainer kan die zelf overnemen en aanpassen. Een clubbeheerder zonder begeleidersrol heeft geen toegang tot het begeleidingsdossier. Migratie 033 (bewaker + beperkende regel, `cc_mag` ongewijzigd, samen met 032 in elke volgorde) | ✅ besloten (wacht op samenvoegen en migratie) |  |
| 142 | 3 | Tijd vóór de training, voor elke club: bovenaan Plannen *veldtijd (kalender) − organisatie (de bestaande regel ombouw, door de trainer aan te passen, ook zonder sjabloon) = oefentijd*, de gekleurde balk met de grens, en een waarschuwing als de ingeplande minuten de oefentijd overschrijden (nooit blokkeren). Organisatie telt één keer. Geen nieuw veld; DCG-sjabloon 68 + 7 blijft. Geen registratie of samenvatting van uitloop | ◐ deels herzien | door 165 (in Week alleen de waarschuwing, niet de tijdsbalk); door 167 (in Plannen één regel, open bij te veel) |
| 141 | 3 | Trainingsmodule stap 1: Lijn (ontwikkeling) · Plannen (voorbereiden) · Week (uitvoeren en evalueren) · Vormenbank (oefenstof, voor alle clubs). Lijn: weekdetail met *Opbouw van de week*, *Beheer* met *Periodeplanning vastleggen* (niets vergrendeld). Plannen: *Stap x van y*, blok *Toepassing · partij*. Week: vier minutengetallen (optie A, de berekening blijft) met *inclusief nog niet gecontroleerde minuten*, echte minuten leeg = *nog niet gecontroleerd*, *Klopt zoals gepland*, label in Lijn; oude trainingen (vóór 30-10, gelijk aan gepland) = *niet zeker gecontroleerd*, gegevens ongewijzigd; Transfer naar vrij spel bij Toepassing (zelfde antwoord, *Niet beoordeeld*). Geen nieuw veld | ◐ deels herzien | door 142 (*75 van 75 min gepland* en de losse regel ombouw staan nu in de tijdsbalk; ombouw heet organisatie); door 144 (Lijn toont het leerniveau alleen van de training zelf, niet uit het weekplan); door 147 (bij een gegeven training tellen de minuten op het vastgelegde gereedschap van toen); door 176 (de tabbladen heten Op het veld · Voorbereiden · Vormen · Seizoen) |
| 140 | 3 | Trainer uitnodigen bij pakket Trainers begeleiden: welkomstmail met de bedoeling (begeleiden, ontwikkelen niet beoordelen; wie ziet wat) en de functie van de HO; aanmelden altijd via e-mail, WhatsApp als persoonlijk seintje (nu en later opnieuw vanuit de trainerkaart) | ✅ geldt |  |
| 139 | 3 | Eén oefenvormkiezer voor elke club: dezelfde bediening, inhoud uit het profiel (gereedschap, vaardigheid, leerniveau alleen als het profiel ze heeft); compacte regel per vorm met redenen, meer achter ⓘ; niets uitgesloten (past het best · past deels · alle andere); *Ongedaan maken* na het plaatsen; leerniveau bij een vorm alleen ter informatie (nooit oranje of lager) | ◐ deels herzien | door 141 (*Mijn vormen* heet *Vormenbank*; blok Partij heet *Toepassing · partij*); door 145 (een geplaatste vorm verplaatsen zonder opnieuw te kiezen); aangevuld door 150 |
| 138 | 1 · 3 | Tabblad Training bij de DCG-methodiek: *Mijn lijn* als één overzicht per week (bolletjes per training, leerniveau begin → eind, uitgevoerde minuten), vaststellen, afgelaste training één keer signaleren (doorschuiven of laten vervallen), titel = hoofdthema, vaardigheden per gereedschap (profiel), lege plek opent *Vorm kiezen* gefilterd op gereedschap, vaardigheid en aantal spelers | ◐ deels herzien | door 139 (één oefenvormkiezer voor elke club; geen knop *past bij*, niets uitgesloten); door 141 (tik op een week = weekdetail; *Vaststellen* heet *Periodeplanning vastleggen*, status *Vastgelegd*; knoppen onder *Beheer*) |
| 137 | 1 · 3 | DCG-periodisering O13 invoeren: kolommen van het Excel-spoorboekje werken direct; hoofdthema, teamfunctie en ondersteunend gereedschap erbij (in de onderbouwing); contrathema gekoppeld aan één probleem (+ eventueel een ondersteunend) met behoud van de eigen tekst, nooit op losse woorden; handelingsketen vrije tekst; contra telt niet mee in de minuten | ◐ deels herzien | door 144 (hoofdthema, leerniveaus en route horen bij de dag, niet bij het weekplan; contrathema als *Weekvoorstel*) |
| 136 | 3 | Teams, trainingsdagen en wedstrijden zelf beheren (clubbeheerder en HO): team toevoegen, trainer koppelen, trainingen pas in de kalender als er een trainer is, wedstrijden plakken van voetbal.nl, trainingsschema laden (vanaf een gekozen leeftijd) | ✅ geldt | aangevuld door 168 (wedstrijden aanpassen, opnieuw plakken werkt bij); 170 (teams per bouw ingeklapt) |
| 135 | 3 | Tabblad Training in de volgorde van het werk (laptop: Lijn · Plannen · Week · Vormen), regel *Je zit in* (week, thema, A/B; tik = Lijn), geen dubbelingen (maandoverzicht alleen in Lijn, evalueren in Week), weekthema met A/B voor clubs zonder periodisering | ◐ deels herzien | door 138 (Lijn bij de DCG-methodiek: één overzicht); door 141 (Vormen heet Vormenbank); door 176 (de tabbladen heten Op het veld · Voorbereiden · Vormen · Seizoen) |
| 134 | 3 | Trainers begeleiden (KNVB): begeleiden en ontwikkelen, niet beoordelen; begeleider (HO of TC met traject) ziet het hele seizoen de trainingen van de trainer, kijkt en geeft feedback; club beslist; invoeren per club in te stellen; trainer deelt zelf vormen in een clubbank. Gebouwd: moment verplaatsen en *niet doorgegaan*. Meekijken: gebouwd met Besluit 159 (database 032 en 034 toegepast 4-11); clubbank in de app nog niet | ◐ deels herzien | door 161 (clubbank voorlopig niet in gebruik, geen bouwprioriteit) |
| 133 | 1 · 3 | DCG-methodiek als profiel v3 (kerndocument leidend); methodiekblok compact; leerniveau per blok; status berekend; evaluatiekaart (3 open + verdiepend); periodisering laden uit CSV met voorbeeld; observatiepunten bij de wedstrijd; uitgebreide vormvelden | ◐ deels herzien | door 137 (contrathema, handelingsketen, extra kolommen); uitleg 29-10: inhoud persoonlijk (Spoor 1), technisch via het DCG-profiel; door 144 (methodiekblok = trainingskaart met vijf regels; weekplan alleen weekvelden); door 155 (welke evaluatievragen open staan komt uit het profiel, `evaluatie.kort`) |
| 132 | 3 | Training: Week (telefoon, controleren) · Plannen (laptop: vormen · training in blokken · week) · Vormen · Lijn; vorm in Rinus-stijl met *Zet in een training…* en materiaal uit de tekening; printen; kopiëren naar een andere dag | ◐ deels herzien | door 135 (volgorde op de laptop, geen weeklijst en maandoverzicht in Plannen, evalueren in Week); door 164 (kaart en print: *Organisatie*, *Spelverloop*, *Spelregels* apart) |
| 131 | 1 · 3 | Oefenvormen geclassificeerd (8 hoofdtypes, weerstand vanuit het hoofdleerdoel, omschakeling met richting), opbouw in blokken met sjabloon DCG 75 en fase-voorstel, gepland en uitgevoerd, filters; laptop vanaf 900 px | ◐ deels herzien | door 132 (geen leerdoel-chips meer in de kop van een training; vorm opent in Rinus-stijl); door 141 (echte minuten leeg = nog niet gecontroleerd; vier minutengetallen); aangevuld door 164 (schakelvorm ook bij wisselende rollen of richtingen; speelrichting *meer*) |
| 130 | 3 | Trainer: eigen tabblad Training (week met de training bovenaan, aanwezigheid in een venster, Vormen); ook bij AVV Swift, daar trainingen op datum | ◐ deels herzien | door 132 (Training heeft Week · Plannen · Vormen · Lijn; de training staat op de laptop in Plannen) |
| 129 | 3 | Observeren: klok en turven bovenaan, snelle notities met minuut en onderwerp, aandachtspunten na afloop | ✅ geldt |  |
| 128 | 3 | Trainingsmodule (proef): eigen oefenvormen en trainingen met spacing, varianten en aantallen | ◐ deels herzien | door 130 (de training staat in het tabblad Training) en 131 (soort → vormtype, vorm opent als venster); 134 (de begeleider ziet de trainingen, na akkoord op de rechten) |
| 127 | 3 | Tekentool: loopactie en pass met boog als vaste soort | ✅ geldt |  |
| 126 | 3 | Tekentool clean (rail met menu's, Veld/Opstelling/⚙ boven) en pijlen met boog en aanpasbare lengte | ◐ deels herzien | door 152 (Spelers zet bij openen geen gereedschap aan; × zet het gereedschap uit); door 156 (telefoon: het paneel Spelers ligt onderaan, niet meer over het veld) |
| 125 | 3 | Tekentool: rondje of driehoek per team kiezen; nummerbalk in- en uitklappen | ◐ deels herzien | door 126 (in- en uitklappen = het menu Spelers openen en sluiten); door 156 (vorm kiezen in het paneel per team, voor zes teamkleuren) |
| 124 | 3 | Tekentool: nummerbalk (rugnummers 1–11 en zonder nummer per team, op hun plek in de 1-4-3-3) en rood schijfje | ◐ deels herzien | door 126 (de nummerbalk staat in het menu Spelers); door 148 (een bestaand nummer tikken kiest de speler in plaats van verwijderen; geen ruil meer; eerste vrije nummer); door 156 (nummers voor elk team, één team tegelijk) |
| 123 | 1 · 3 | Opleidingsprofiel als gegevens; DCG-fundament ingevoerd (rest open), KNVB-standaard als bestand | ◐ deels herzien | door 131 (DCG-profiel versie 2: kant per leerlijn, 8 plekken spelprincipes, sjabloon DCG 75) |
| 122 | 3 | Tabbladen gelijk (Home links, Berichten rechts), één keer signaleren, Regels en Inzicht ingeklapt, laptop met menu links | ◐ deels herzien | door 130 (trainer met module Trainingen: Training in plaats van Planning) en 131 (laptop vanaf 900 px) |
| 121 | 3 | Richting trainingsmodule: opleidingsprofiel per club (standaard KNVB), vorm ≠ uitvoering, bouwen in fases, ClubComm stelt voor en de trainer kiest | ✅ geldt |  |
| 120 | 3 | Inrichten: clubbeheerder op de laptop met startlijst; ClubComm-adviseur met overzicht van alle clubs | ✅ geldt |  |
| 119 | 3 | Rechtentest per rol tegen de echte database, elke nacht, met alarm via de bewaking | ✅ geldt |  |
| 118 | 3 | Tikvlakken minimaal 44 pt: keuze- en filterknoppen, balkjes, rolwissel, profielknop | ✅ geldt |  |
| 117 | 3 | Vangnet: mag de timekeeper iets niet opslaan, dan gaat het als voorstel naar de trainer (één tik overnemen) | ◐ deels herzien | ◐ deels herzien door 181 (het uitslagbericht gaat pas bij Overnemen, niet meteen) |
| 116 | 3 | De timekeeper slaat de wedstrijd echt op; minuten en speeltijd ziet alleen de trainer | ✅ geldt | aangevuld door 181 (opslaan werkte in de app niet: upsert; migratie 035) |
| 115 | 3 | "Vervanger nodig" naar teamleider en coördinator (HO alleen als terugval); coördinator in de rondleiding | ✅ geldt |  |
| 114 | 3 | De demo is één verhaal (een week bij de democlub); het bestuur kiest de hoofdstukken; afmelden gebeurt echt | ✅ geldt |  |
| 113 | 3 | Drie lagen: tabblad → venster → pagina; spelerskaart, trainerkaart en "Aangekomen bij" als venster, vegen om te sluiten | ◐ deels herzien | door 131 (venster in het midden vanaf 900 px); aangevuld door 171 (laptop: lijst en detail naast elkaar) |
| 112 | 3 | Anoniem tellen welke schermen gebruikt worden; overzicht voor de clubbeheerder | ✅ geldt |  |
| 111 | 3 | App-controle: dubbel tikken, Beperk beweging, kleur statusbalk, notch op de inlogpagina | ◐ deels herzien | door 120 (laptop met kolommen voor de schermen van de clubbeheerder); 122 (laptop: menu als kolom links) |
| 110 | 3 | Verzamelen voor wedstrijden is clubbeleid, per leeftijd | ✅ geldt |  |
| 109 | 3 | Posities in procenten van de gespeelde minuten | ◐ deels herzien | door 116 (alleen de trainer ziet de procenten en minuten) |
| 108 | 3 | Verzameltijd per team: thuis en uit zoveel minuten voor de aftrap | ◐ deels herzien | door 110 (geen instelling per team meer: clubregel per leeftijd) |
| 107 | 3 | Elk bericht komt aan (push of e-mail, ook antwoorden) en je ziet hoe; teamleider zet oefenwedstrijden in | ✅ geldt |  |
| 106 | 3 | Eigen wisselschema voor selectieteams (opstelling 1-4-3-3, wissels, minuten en posities); speelvorm per team | ◐ deels herzien | door 116 (de timekeeper houdt het bij en slaat het op; minuten alleen voor de trainer) |
| 105 | 3 | Aanwezigheid: pas een kleur en signaal vanaf 6 keer gemeten | ✅ geldt |  |
| 104 | 3 | Rol wisselen met één tik in de kop, met per rol wat er wacht | ✅ geldt |  |
| 103 | 3 | Automatisch bewaren in formulieren; Rollen opgeschoond | ✅ geldt | aangevuld door 170 (mensen per rol ingeklapt, zoeken) |
| 102 | 3 | Snelle winsten: dringend bovenaan, Observeren op de dag zelf, unieke knopnamen | ✅ geldt |  |
| 101 | 3 | Voorgesprek als voormeting: eigen vragen voor training en wedstrijd | ✅ geldt | aangevuld door 177 (kort of uitgebreid met een voorstel uit de kennismaking; tekst 8 of 9 vragen) |
| 100 | 3 | Technisch coördinator, werkgebied per HO en TC, pakket "Alleen Trainers begeleiden" | ◐ deels herzien | door 101 (vragen kort en uitgebreid per soort); 143 (overgenomen reflectie is begeleiderstekst); 146 (tabbladen van HO en TC: Home met de week, Trainers compact, Teams eigen tabblad); aangevuld door 154 (werkgebied ook in de database); 166 (Home van de trainer in het pakket: volgende training, feedback, traject) |
| 99 | 3 | Trainers begeleiden via een traject, met de KNVB-begeleidingscyclus; tabblad Trainers | ◐ deels herzien | door 100 (vragenlijst kort of uitgebreid per niveau; notities gedeeld per bouw met de TC); door 101 (vragenlijst vooraf per soort); 129 (observeren: snelle notities tijdens, aandachtspunten na afloop); 134 (moment verplaatsen of *niet doorgegaan*); 143 (kennismaking en reflectie alleen door de trainer; geen toegang voor een beheerder zonder begeleidersrol); aangevuld door 177 (de stappen per trainer, kennismaking in de welkomstmail) |
| 98 | 3 | Verantwoordelijkheid: iedere rol doet zijn eigen werk, de laag erboven is het vangnet | ✅ geldt |  |
| 97 | 3 | Bouwen, werkgebied en focus, signalen die ertoe doen, trainersdossier | ◐ deels herzien | door 99 (traject per trainer in plaats van 2 + 2; tabblad Trainers; VOG en diploma bij de coördinator); door 100 (werkgebied bij de rol, rol TC gebouwd) |
| 96 | 3 | Eén aanspreekpunt: de clubbeheerder (van de club) en de ClubComm-adviseur (van ons) | ◐ deels herzien | door 120 (startlijst en Inrichten voor de clubbeheerder, Mijn clubs voor de adviseur; meekijken alleen met toestemming) |
| 95 | 3 | Twee lijnen: voetbal (HO) en organisatie (coördinator) | ◐ deels herzien | door 96 (clubbeheerder en ClubComm-adviseur), 97 (bouwen, focus, dossier; nieuwe bouwvolgorde), 99 (traject per trainer in plaats van 2 + 2 voor iedereen) |
| 94 | 3 | Training afgelasten met eigen toelichting | ◐ deels herzien | door 95 (de HJO-knop Afgelasten ligt nu bij de coördinator) |
| 93 | 3 | Evaluatieformulier praktijkbegeleiding coach (testcase, mijnclubcomm.nl/evaluatie) | ◐ deels herzien | door 95 (wordt later de module Trainers begeleiden in de app), 97 (in het trainersdossier) |
| 92 | 3 | Oefenwedstrijd: thuis of uit, verzamelen, verzamelpunt en adres | ◐ deels herzien | door 107 (ook de teamleider zet een oefenwedstrijd in), 108 (standaard verzameltijd per team) |
| 91 | 3 | Aanwezigheid: alleen dagen die nog iets vragen, met adres | ✅ geldt |  |
| 90 | 3 | Adres en verzamelpunt zichtbaar waar de ouder kijkt | ✅ geldt |  |
| 89 | 3 | Demo met rondleiding voor besturen, alleen op uitnodiging | ◐ deels herzien | door 95 (coördinator en HO in de rondleiding: gedaan met 114 en 115) en 114 (de rondleiding is één verhaal) |
| 88 | 3 | Vangnet: automatische tests en bewaking | ✅ geldt |  |
| 87 | 3 | Trainingsrooster: per dag eigen tijd en veld, ingangsdatum, veilig bijwerken | ✅ geldt |  |
| 86 | 3 | Trainersportaal: elk scherm één taak; alle teamleiders zichtbaar | ◐ deels herzien | door 105 (Vraagt aandacht pas vanaf 6 keer gemeten) |
| 85 | 3 | Wedstrijddag: alles wordt vastgelegd, niemand valt tussen wal en schip | ✅ geldt |  |
| 84 | 3 | Eerst de pilot bij DCG afmaken, daarna een tweede club (SCPB) | ✅ geldt |  |
| 83 | 3 | Zien wie pushmeldingen aan heeft; de teamleider spreekt ouders aan | ✅ geldt |  |
| 82 | 3 | Berichten verdwijnen vanzelf als ze niet meer belangrijk zijn | ✅ geldt |  |
| 81 | 3 | Lijsten tonen eerst wat nu speelt | ✅ geldt |  |
| 80 | 3 | Berichtencentrum overzichtelijk houden | ✅ geldt |  |
| 79 | 3 | Berichten: gesprek afronden, automatisch archiveren, ouderportaal zonder staf-berichten | ✅ geldt |  |
| 78 | 3 | Gelezen via e-mail: niet meten; wel een oproep om meldingen aan te zetten | ✅ geldt |  |
| 77 | 3 | Automatisch werk vanaf de server | ✅ geldt |  |
| 76 | 3 | Minder handelingen: wat de app zelf doet, en wat bewust een mens blijft doen | ✅ geldt |  |
| 75 | 3 | Vaste clubberichten volledig automatisch; zo min mogelijk handelingen voor vrijwilligers | ✅ geldt |  |
| 74 | 3 | Communicatieplan DCG: vakantie 7 dagen; klaargezette berichten ook op de trainer-Home | ✅ geldt |  |
| 73 | 3 | Home trainer: wedstrijddag; vakanties zichtbaar in de planning | ✅ geldt |  |
| 72 | 3 | Ontwikkelgegevens bewaren zolang het kind lid is | ✅ geldt |  |
| 71 | 3 | Ontwikkeling over de seizoenen heen, keepers, afgelaste training, HJO-signaal | ✅ geldt |  |
| 70 | 3 | Gesprekken plannen rond de training; de trainer is leidend | ✅ geldt |  |
| 69 | 3 | Ontwikkelgesprekken vanaf O12 | ✅ geldt |  |
| 68 | 3 | Ontwikkelgesprek: het kind stuurt, de trainer vraagt door; minder werk voor vrijwilligers | ✅ geldt |  |
| 67 | 3 | Ontwikkelgesprek: het kind is eigenaar, woorden in plaats van cijfers, de kijk van de trainer blijft bij de staf | ◐ deels herzien | door 68 (kijk van de trainer kort, geen vergelijkingstabel) |
| 66 | 3 | Gesprekspagina voor het ontwikkelgesprek | ◐ deels herzien | door 67/68 (woorden in plaats van cijfers, geen vergelijkingstabel, ouders zien de kijk van de trainer niet) |
| 65 | 3 | Ontwikkelgesprekken: Start en Voorjaar, plannen na de training | ◐ deels herzien | door 70 (plannen rond de training, de trainer kiest) |
| 64 | 3 | Trainer en teamleider tellen als meehelpen | ✅ geldt |  |
| 63 | 3 | Veiligheid, leesbaarheid en onderhoud (uit de app-analyse van 26-09) | ✅ geldt |  |
| 62 | 3 | Scorebord en uitslag | ✅ geldt |  |
| 61 | 3 | Spelerpagina: actie eerst, info in de kop | ◐ deels herzien | door 86 (Uitzonderingen in plaats van Geschiedenis) |
| 60 | 3 | Speelduur per leeftijd volgens de KNVB | ✅ geldt |  |
| 59 | 3 | Gesprekken als tekstballonnen: zie wie wat zei | ✅ geldt |  |
| 58 | 3 | Reageren met alinea's | ✅ geldt |  |
| 57 | 3 | Berichtenpagina: gesprekken, opruimen en één e-mail per onderwerp | ◐ deels herzien | door 79 (gesprek afronden, automatisch archiveren), 80/82 (berichten verdwijnen vanzelf), 107 (antwoorden per e-mail als de pushmelding niet lukt) |
| 56 | 3 | Meldingen blijven komen na uitloggen | ✅ geldt |  |
| 55 | 3 | Meldingen: meteen vragen bij de eerste keer | ✅ geldt |  |
| 54 | 3 | Profiel opgeschoond | ✅ geldt |  |
| 53 | 3 | Pushmeldingen (stap 1) | ◐ deels herzien | door 57 (e-mail als vangnet), 77 (herinneringen vanaf de server), 97 (push bij bevestigd trainer niet gekomen) |
| 52 | 3 | Inloggen alleen met de code, geen knop in de mail | ✅ geldt |  |
| 51 | 3 | Geen dubbele aanmelding voor hetzelfde kind | ✅ geldt |  |
| 50 | 3 | Actie nodig altijd zichtbaar, materiaalbericht bij Verstuurd, geen filters bij spelers | ✅ geldt |  |
| 49 | 3 | HJO: vierde knop Ouders onder Teams | ✅ geldt |  |
| 48 | 3 | Verversen elke 30 seconden | ✅ geldt |  |
| 47 | 3 | Aanmeldingen: teamleider eerst, trainer kan altijd | ✅ geldt |  |
| 46 | 3 | Telefoonnummer al bij het aanmelden | ✅ geldt |  |
| 45 | 3 | Gegevens van een ander wijzigen: alleen HJO/clubbeheerder | ✅ geldt |  |
| 44 | 3 | Meer trainers en teamleiders per team; rollen pas opslaan na bevestigen | ✅ geldt |  |
| 43 | 3 | Adres aanvullen tijdens het typen | ✅ geldt |  |
| 42 | 3 | Stafleden zonder kind: de club voegt ze toe | ◐ deels herzien | door 140 (welkomsttekst bij pakket Trainers begeleiden; uitnodiging opnieuw delen) |
| 41 | 3 | Vastgezette berichten ook voor nieuwe ouders; welkomstbericht bij goedkeuren | ✅ geldt |  |
| 40 | 3 | Telefoonnummer vult de ouder zelf in | ◐ deels herzien | door 46 (telefoonnummer bij het aanmelden) |
| 39 | 3 | Wisselschema: de club kiest om de hoeveel minuten, de trainer past zelf aan | ◐ deels herzien | door 60 (speelduur per leeftijd), 106 (selectie: zelf maken in plaats van een voorstel) |
| 38 | 3 | Start pilot: het O12 talententeam | ✅ geldt |  |
| 37 | 3 | Klaar voor de ouders: privacy, installeren, feedback en back-up | ◐ deels herzien | door 63 (foutregistratie gebouwd) |
| 36 | 3 | Communicatieplan: aankondigen, herinneren, noodberichten en wanneer een e-mail | ◐ deels herzien | door 57 (e-mail), 74 (vakantie 7 dagen), 75 (vaste berichten automatisch), 77 (vanaf de server) |
| 35 | 3 | Pilot RKSV DCG: activiteiten, taken per leeftijd en e-mailmeldingen | ◐ deels herzien | door 38 (start pilot), 53/57 (pushmeldingen, e-mail als vangnet) |
| 34 | 3 | Informatie is geen taak; profielen per rol | ◐ deels herzien | door 95 (teamleider-profiel zonder trainer registreren); aangevuld door 149 |
| 33 | 3 | Teamleider: alles over de wedstrijd op één plek, en eerlijke speeltijd | ◐ deels herzien | door 39/60 (wisselen en speelduur), 106 (selectieteam mag het schema zelf maken; geen eerlijke verdeling), 95 (trainer registreren niet bij de teamleider), 97 (trainer niet gekomen: standaard bevestigt de coördinator) |
| 32 | 3 | Kaarten: afmelden zoals op het veld, te laat komen apart | ◐ deels herzien | door 95 (wie belt en praat: trainer, coördinator, HO) |
| 31 | 3 | Vervoer: iedereen brengt zijn eigen kind | ◐ deels herzien | door 85 (bericht aan chauffeur), 92 (oefenwedstrijd uit bij Vervoer) |
| 30 | 3 | Volgorde en rust op elk scherm | ✅ geldt | aangevuld door 149 |
| 29 | 3 | Waardering voor trainers en teamleiders | ◐ deels herzien | door 54 (telling trainer niet in het profiel) |
| 28 | 3 | Wie helpt er mee? (taken en rijden) | ◐ deels herzien | door 33 (Wie helpt er mee staat bij Team), 64 (staf telt als meehelpen) |
| 27 | 3 | Wanneer verdwijnt een actie? | ◐ deels herzien | door 34 (geen Gezien-knoppen) |
| 26 | 3 | Home van HJO en coördinator: te doen en ter informatie | ◐ deels herzien | door 34 (geen losse spelers, geen Gezien-knoppen), 36 (vaste berichten), 75 (automatisch), 95 (HO-Home alleen trainers) |
| 25 | 3 | Taken per rol (de club bepaalt) | ◐ deels herzien | door 95 (nieuwe standaard, eigenaar en terugval), 97 (werkgebied per bouw) |
| 24 | 3 | Wie ziet wat (per rol) | ✖ vervangen | door 25 (Wat zie je in de takenlijst) |
| 23 | 3 | Beoordelingsmomenten en ontwikkelgesprekken | ◐ deels herzien | door 65 (Start en Voorjaar), 67/68 (woorden in plaats van cijfers, het kind stuurt), 70 (plannen rond de training) |
| 22 | 3 | Signalen afdoen | ◐ deels herzien | door 34 (geen Gezien-knoppen bij ter informatie), 95 (afgedane signalen controleert de coördinator) |
| 21 | 3 | Afwezigheid van trainers signaleren | ◐ deels herzien | door 54 (telling niet meer in het profiel), 95 (niet gekomen: niet door de teamleider; de app signaleert, coördinator of HO bevestigt), 97 (pushmelding aan HO/TC bij bevestigd niet gekomen) |
| 20 | 3 | Periode afmelden en "trainer kan niet" | ◐ deels herzien | door 95 (vervanger zoeken: coördinator, de teamleider helpt met ouders) en 115 (het bericht gaat ook echt naar de coördinator) |
| 19 | 3 | Clubberichten, urgent en vastzetten | ◐ deels herzien | door 30 (vastgezet niet op Home), 95 (clubberichten: coördinator) |
| 18 | 3 | Agenda-abonnement | ✅ geldt |  |
| 17 | 3 | Module Materiaal | ◐ deels herzien | door 50 (bericht van de trainer); herziening open bij Nog te bespreken |
| 16 | 3 | Pilot: de onderbouw | ✖ vervangen | door 35/38 (pilot is het O12 talententeam van DCG). De vuistregel voor nieuwe ideeën blijft gelden. |
| 15 | 3 | Fases en opschaling | ◐ deels herzien | door 32 (kaarten per seizoen), 25/95 (stap 3 trainer of coördinator, stap 4 coördinator, stap 5 HO), 105 (zones pas vanaf 6 keer gemeten) |
| 14 | 3 | Uitschrijven en account verwijderen | ◐ deels herzien | door 72 (ontwikkelgegevens meteen gewist) |
| 13 | 3 | Planning: weekrooster in plaats van losse trainingen | ◐ deels herzien | door 87 (rooster per dag, veilig bijwerken), 95 (rooster en afgelasten: coördinator) |
| 12 | 3 | Rollen en clubbeheerder | ◐ deels herzien | door 25 (taken per rol), 95 (twee lijnen), 96 (clubbeheerder is het enige aanspreekpunt, ClubComm-adviseur), 97 (bouwen in plaats van groepen) |
| 11 | 3 | HJO-portaal | ◐ deels herzien | door 26 (Home), 30 (snelknoppen weg), 95 (organisatie naar de coördinator) |
| 10 | 3 | Aanwezigheidsnorm en zones | ◐ deels herzien | door 33 (teamleider volgt spelers standaard niet), 34 (HJO geen losse spelers), 61 (langdurig meldt de ouder), 95 (team in de zone: coördinator, HO kijkt mee) |
| 9 | 3 | Teamleiderportaal | ◐ deels herzien | door 31 (vervoer), 33 (vier knoppen, Regelen in Wedstrijd) |
| 8 | 3 | Vaste app-structuur en namen (alle rollen) | ◐ deels herzien | door 12 (rollen coördinator en clubbeheerder), 33 (teamleider vier knoppen), 104 (rol wisselen in de kop, niet in het profiel); 122 (Home links, Berichten rechts bij elke rol; tabbladen per rol) |
| 7 | 3 | Trainerportaal | ◐ deels herzien | door 33 (wedstrijdbegeleider vervallen), 39/60 (speeltijd), 50 (geen filters), 57 (berichten), 67/68 (ontwikkelgesprek), 86 (Spelers en Overzicht), 95 (de HO ziet niet alles); 122 (tabbladen trainer: Home · Planning · Wedstrijd · Spelers · Berichten) |
| 6 | 3 | Instellingen per club en per team | ✅ geldt |  |
| 5 | 3 | Aanwezigheid, stiptheid en kaarten | ◐ deels herzien | door 15 (opschaling), 32 (kaarten) |
| 4 | 3 | Ouderportaal | ◐ deels herzien | door 30 (Home), 31 (vervoer), 32 (kaarten), 54 (profiel), 57 (berichten) |
| 3 | 3 | Taal | ✅ geldt | nog niet gebouwd (alleen in de demo) |
| 2 | 3 | Aanmelden van ouders en kinderen | ◐ deels herzien | door 12 (coördinator is een eigen rol), 47 (teamleider eerst, trainer kan altijd), 95 (na 48 uur: coördinator) |
| 1 | 3 | Inloggen | ◐ deels herzien | door 52 (alleen code), 54 (één knop Uitloggen) |

---

## Ontwerpprincipes (gelden voor elke pagina)

1. **Telefoon eerst.** Bijna iedereen gebruikt ClubComm op de telefoon. Elke pagina ontwerpen we eerst voor een telefoonscherm (± 400 px breed), daarna pas voor de computer.
2. **Simpel en weinig scrollen.** Het belangrijkste staat bovenaan en is in één oogopslag te zien. Minder knoppen, minder tekst, grote aanraakvlakken.
3. **Geen dubbel werk.** Gegevens worden één keer ingevoerd, door degene die ze het beste kent. Niemand typt iets over.
4. **ClubComm detecteert, communiceert en documenteert. Mensen beslissen.** Geen automatische straffen.
5. **Zo min mogelijk gegevens.** We vragen alleen wat we echt nodig hebben (AVG, gegevens van kinderen).
6. **Tweetalig voorbereid.** Alle teksten staan vanaf het begin in een taalbestand (zie Besluit 3).
7. **Er is altijd een vervanger.** Bij een amateurvereniging ontbreekt soms een teamleider of trainer, of traint een trainer alleen en gaat hij niet mee naar wedstrijden. Elke taak heeft daarom een vaste volgorde van wie het overneemt, en rollen kunnen tijdelijk (bijv. per wedstrijd) aan iemand worden toegewezen.
8. **Iedereen ziet alleen wat van hem is.** Ouders zien alleen gegevens van hun eigen kind (aanwezigheid, kaarten, beoordelingen) — nooit van andere kinderen. Trainers en teamleiders zien hun eigen team. Coördinator en HO zien hun teams, met wat ze voor hun taak nodig hebben (Besluit 25, 95). Dit wordt server-side afgedwongen.
9. **Elke taak heeft een eigenaar: één duidelijke lijn.** De club bepaalt welke rol welke taak heeft (Besluit 25). Een taak die aan een rol hangt, moet ook aan een persoon zijn toegewezen, zodat hij wordt opgepakt. ClubComm laat zien waar een taak geen eigenaar heeft. Ook de communicatie volgt die lijn: een signaal gaat naar wie de taak heeft, niet naar iedereen.
10. **Overzichtelijk en precies, nooit een overkill.** Voor elke rol en elke betrokkene blijft de app overzichtelijk. We informeren en signaleren secuur: alleen wat iemand nodig heeft, op het moment dat het ertoe doet, één keer. Liever één goed signaal dan tien meldingen; wie te veel krijgt, zet alles uit en mist dan ook het belangrijke. Elk nieuw idee toetsen we hieraan (uitgewerkt in Besluit 30, 34, 53 en 95).

---

## Besluit 1 — Inloggen
> **◐ Deels herzien door Besluit 52 (alleen code), 54 (één knop Uitloggen)** (zie Register).

**Voor iedereen: geen wachtwoorden.**

- Je vult je e-mailadres in en krijgt één mail met:
  - ~~een **magische link** (klikken = ingelogd), én~~ *(vervallen, Besluit 52)*
  - een **code van 6 cijfers** om over te typen.
  De code is nodig omdat een link soms op het verkeerde apparaat opent (mail op de laptop, app op de telefoon) of al "gebruikt" is door een virusscanner.
- **Ouders blijven ingelogd** tot ze zelf uitloggen, met vangnetten:
  - na **6 maanden** niets doen moet je opnieuw inloggen;
  - ~~knop **"Uitloggen op alle apparaten"**~~ → één knop **Uitloggen** die overal uitlogt (Besluit 54);
  - teamleider, trainer of HJO kan de toegang van een account **intrekken**.
- **Trainers en teamleiders:** zelfde als ouders.
- **HJO:** ziet gegevens van alle kinderen, daarom opnieuw inloggen na **30 dagen**.
- **Eén account per persoon**, rollen zijn toewijzingen. Een ouder die ook trainer is, heeft één account met een rolwisselaar.

---

## Besluit 2 — Aanmelden van ouders en kinderen
> **◐ Deels herzien door Besluit 12 (coördinator is een eigen rol), 47 (teamleider eerst, trainer kan altijd), 95 (na 48 uur: coördinator)** (zie Register).

### Wie is verantwoordelijk voor een team?

Eén vaste volgorde voor **delen** en **goedkeuren**:

> **Teamleider → Trainer → HJO**

- Alle drie kunnen de team-uitnodiging altijd delen.
- Goedkeuren ligt bij de eerste in de rij die er is. Heeft een team geen teamleider, dan de trainer; heeft het ook geen trainer, dan de HJO.
- Ligt een aanmelding **48 uur** stil, dan krijgt de volgende in de rij een melding.
- De "coördinator" uit eerdere plannen = de **teamleider**.

### Pilot (nu, zonder Sportlink)

1. De teamleider (of trainer/HJO) deelt de **team-uitnodiging**.
2. De ouder opent de link of scant de QR-code en vult in: **eigen e-mailadres + voor- en achternaam van het kind**.
3. De ouder krijgt de inlogmail (link + code).
4. De teamleider krijgt een melding en tikt op **Goedkeuren** (of past een typfout aan / wijst af met reden).
5. Pas na goedkeuring ziet de ouder gegevens van het kind en het team.

De coördinator hoeft vooraf **geen spelerslijst** te maken: ouders voeren hun kind zelf in, de teamleider keurt alleen goed. Goedkeuren blijft nodig, zodat niemand zich aan een willekeurig kind kan koppelen.

### Uitnodiging delen — drie knoppen

In het teamleider-, trainer- én HJO-portaal, bij **"Ouders uitnodigen"**:

| Knop | Wat het doet | Wanneer handig |
|---|---|---|
| **Delen** | Opent het deelmenu van de telefoon (WhatsApp, mail, sms…) met tekst + link | Teamapp/WhatsApp-groep |
| **QR tonen** | Grote QR-code op het scherm | Langs de lijn bij de training: ouders scannen ter plekke |
| **QR printen** | A4 met QR, teamnaam en korte uitleg | Kantine, kleedkamer |

- In WhatsApp delen we de **link**, niet het plaatje van de QR (een ouder kan geen QR scannen die op zijn eigen scherm staat).
- De uitnodiging bevat een onraadbare code, **verloopt na 14 dagen** en kan met één klik **vernieuwd** worden.

### Gezinnen en bijzondere situaties

- **Meerdere kinderen:** één account; "Kind toevoegen" in het profiel of de QR van het andere team scannen.
- **Twee ouders (ook gescheiden):** ieder een eigen account, beide gekoppeld en goedgekeurd. Ze zien elkaars e-mailadres niet.
- **Dubbele aanmelding** van hetzelfde kind (net anders gespeld): bij goedkeuren vraagt de app "Is dit hetzelfde kind?".
- **Kind hangt aan de ouder, niet aan het team.** Nieuw seizoen = alleen de teamindeling verandert; opnieuw aanmelden is niet nodig.
- **Na goedkeuring:** welkomstmail ("Je bent gekoppeld aan Jesse, O10-1") met uitleg hoe je de app op je beginscherm zet.
- **Toestemming:** één zin bij het aanmelden + link naar de privacyverklaring. Foto-toestemming pas als er een fotofunctie komt.

### Later: import uit Sportlink

Een Sportlink-export bevat: voornaam, achternaam, geboortedatum, **bondsnummer** en **e-mailadressen van ouders**.

- De HJO importeert de export één keer per seizoen. Teamindeling komt dan rechtstreeks uit Sportlink.
- ClubComm stuurt elke ouder automatisch een uitnodiging per mail. Omdat het e-mailadres uit Sportlink komt, is **goedkeuren niet meer nodig**.
- Spelers uit de pilot worden **herkend** (op naam + team) en krijgen alsnog hun bondsnummer; bij twijfel toont de app een lijstje "Is dit dezelfde speler?" voor de HJO. Zo ontstaan er geen dubbele spelers.
- Daarom heeft elke speler in de database vanaf het begin een (in de pilot nog leeg) veld **bondsnummer**.
- Voordat we Sportlink-gegevens gebruiken: afspraken met de club over het delen van ledengegevens (AVG).

---

## Besluit 3 — Taal

- ClubComm wordt **Nederlands en Engels** (veel clubs hebben expat-ouders).
- **Taalknop op de inlogpagina** en een taalinstelling in het profiel.
- **Niet in het huidige prototype** (te veel werk in pagina's die we opnieuw bouwen), **wel vanaf dag één in versie 2**: alle teksten in een apart taalbestand.

---

## Besluit 4 — Ouderportaal
> **◐ Deels herzien door Besluit 30 (Home), 31 (vervoer), 32 (kaarten), 54 (profiel), 57 (berichten)** (zie Register).

**Doel:** de ouder meldt af en ziet wat er komt. Alles wat de ouder invoert (afmeldingen, redenen, vervoer, taken) wordt informatie voor trainer, teamleider en HJO.

### Navigatie
- Onderaan vijf knoppen: **Home · Planning · Vervoer · Berichten · Taken**.
- **Profiel altijd rechtsboven** op elke pagina (niet alleen op Home).

### Home — alles in één scherm, zonder scrollen
1. **Komende 3 activiteiten**, elk met een eigen knop **Afmelden** (afmelden gebeurt altijd direct bij de activiteit, geen aparte datumkeuze).
2. **Statusregel:** aanwezigheid in % en kaarten, op één regel. Positieve bevestiging blijft ("Betrouwbare speler!").
3. **Actie nodig** — verschijnt alleen als er iets te doen is (ongelezen persoonlijk bericht, een ander kind zoekt vervoer voor de uitwedstrijd, open taak).

### Afmelden
- Tik op Afmelden bij de activiteit → kies een **reden** → klaar.
- **Vaste redenen:** Ziek · Blessure · School/huiswerk · Vakantie · Familie · Andere sport · Overig (+ optionele opmerking). Vaste redenen zijn nodig om te kunnen tellen.
- De afmelding gaat direct naar **trainer en teamleider**.
- **Intrekken** kan zolang de afmelddeadline niet voorbij is (kind is toch beter).
- De afmelddeadline is **instelbaar** (zie Besluit 6), niet vast in de code.

### Aanwezigheid en kaarten (overzicht voor de ouder)
- Eén scherm, bereikbaar via de **statusregel op Home** en via **Planning**; keuze **deze fase / heel seizoen**.
- Toont: aanwezigheid %, trainingen en wedstrijden die geweest zijn, en per soort: **te laat gekomen** (oranje), **te laat afgemeld** (geel, 1 punt), **niet afgemeld en niet gekomen** (geel, 2 punten), met hoeveel daarvan alleen een herinnering waren.
- Plus de stand deze fase, de **volgende stap** in de opschaling (Besluit 15) en de **afmeldgeschiedenis** met reden.
- Dezelfde cijfers als de HJO ziet (transparant, geen verrassingen).

### Planning
- **Komende 2 weken als lijst** + knop "Verder vooruit". **Geen maandkalender** (onleesbaar op de telefoon).
- Per activiteit: dag, tijd, veld; bij wedstrijden ook verzameltijd, thuis/uit, tegenstander, adres (link naar kaart) en eventueel tenue. Afmeldingen zijn direct zichtbaar.
- **Seizoensoverzicht** (ingeklapt): aanwezigheid %, aantal trainingen / wedstrijden / toernooien.
- **Afmeldgeschiedenis** (ingeklapt): datum, reden, te laat of niet.
- Later mogelijk: planning automatisch uit **voetbal.nl** (uitzoeken welke gegevens en in welke vorm). Tot dan voert teamleider/HJO de planning in.

### Vervoer
*Herzien in Besluit 31: iedereen brengt zijn eigen kind, tenzij de ouder om een plek vraagt.*
- Hangt aan een **uitwedstrijd**. De ouder kan **vervoer vragen**; andere ouders reageren met **"Kan met mij mee"** en spreken daarna samen af.
- Melding op Home alleen als een ander kind vervoer zoekt (en jouw kind ook gaat). De teamleider heeft hier geen taak in.

### Berichten
- **Pushmeldingen** (webapp op het beginscherm), met **mail als reserve**. Zonder meldingen worden berichten niet gelezen.
- Twee tabbladen: **Persoonlijk** (trainer / teamleider / HJO → ouder) en **Nieuws** (team en club), elk met teller voor ongelezen.
- Volgorde: ongelezen en urgent bovenaan, daarna nieuwste eerst.
- **Reageren** alleen op persoonlijke berichten; nieuws is alleen-lezen.
- **Vraag aan trainer of teamleider** (aanvulling 24 september 2026): een ouder kan zelf een vraag stellen aan de trainer en teamleider van het eigen team (niet aan andere ouders, geen groepschat). Het gesprek staat bij Persoonlijk; afmelden blijft via de knop Afmelden.
- **Geplande berichten:** HJO schrijft één keer en kiest wanneer het verstuurd wordt (bijv. aftellen naar de zomervakantie).
- Afzender ziet **wie het gelezen heeft** ("gelezen door 11 van 12").

### Taken
- Taken per wedstrijd/training: spelbegeleider, coach, fotograaf, barmedewerker, wastas, enz.
- Ouder meldt zich aan met één tik; **teamleider beheert** en ziet wie vaak en wie nooit helpt.
- **Automatische oproep** als een taak open staat, bijv. 2 dagen van tevoren: *"Nog geen spelbegeleider voor zaterdag. Kun jij?"* met knop "Ik doe het" (push, mail als reserve).

### Profiel
- Eigen gegevens (naam, e-mail, telefoon)
- Mijn kinderen + **Nog een kind aanmelden** (alleen bij meer teams; Besluit 54)
- **Tweede ouder uitnodigen**
- Meldingen (wat, via push of mail)
- Taal (Nederlands / Engels)
- Rolwisselaar (als je ook trainer/teamleider bent)
- Privacy en toestemming
- Uitloggen (overal; Besluit 54)

Weg uit het profiel: nep-statistieken en "Training geschiedenis" (staat al bij Planning).

### Koppelingen

| Van → naar | Wat |
|---|---|
| Ouder → trainer en teamleider | afmelding + reden, vervoer, taken |
| Trainer → ouder | aanwezigheid, te laat, kaarten, persoonlijke berichten |
| Teamleider → ouder | wedstrijdinformatie, taken, vervoer, berichten |
| HJO → ouder | clubnieuws, geplande berichten, instellingen (deadline, drempels) |
| Alles → HJO | aanwezigheid + redenen per kind, team en seizoen |

---

## Besluit 5 — Aanwezigheid, stiptheid en kaarten
> **◐ Deels herzien door Besluit 15 (opschaling), 32 (kaarten)** (zie Register).

### Kaart = registratie van een feit, geen straf
Het systeem legt feiten vast. Een **gevolg** (zoals een gesprek) besluit altijd een mens. Ouders reageren niet op kaarten: het zijn feitelijke registraties.

### Aanwezigheid registreren
- **Ouder:** afmelden met reden.
- **Trainer:** bevestigt aanwezigheid met één tik per training ("iedereen aanwezig, behalve…") en markeert **te laat** of **afwezig**.
- **Systeem:** berekent het percentage. Afgelaste activiteiten tellen niet mee.
- **Aanwezigheid en stiptheid zijn twee aparte cijfers.** Te laat gekomen telt als aanwezig (het kind heeft getraind), maar wordt apart geteld: *"Aanwezigheid 92% · 4× te laat dit blok"*.
- Ouders zien **dezelfde cijfers** van hun kind als de HJO (geen verrassingen in een gesprek). De HJO ziet ook de **redenen**, zodat 80% door blessure iets anders is dan 80% door andere sport.

### Soorten gebeurtenissen
*Herzien in Besluit 32 (geel/rood zoals op het veld, te laat komen geen kaart, telling per seizoen). De tabel en "Kansen geven" hieronder zijn vervangen.*

| Gebeurtenis | Wie registreert | Kaart | Telt voor drempel |
|---|---|---|---|
| Te laat gekomen op de training | trainer | 🟧 oranje | 1 |
| Te laat afgemeld (na deadline) | systeem | 🟨 geel | 1 |
| Niet afgemeld én niet gekomen | trainer "afwezig" + geen afmelding | 🟨 geel | 2 |

### Kansen geven
- Het seizoen is verdeeld in **4 fases**, gelijk aan de competitie-indeling in de jaarplanning (zie Besluit 15).
- **Eerste keer per fase:** geen kaart, maar een **vriendelijke herinnering** (automatisch, push + mail).
- Vanaf de tweede keer: kaart, met melding en uitleg aan de ouder ("Wat betekent dit?").
- Bij een nieuwe fase gaat de **teller terug naar nul**; de geschiedenis blijft zichtbaar.

### Escalatie
- Vervangen door de **opschaling in Besluit 15** (herinneren → waarschuwen → bellen/appen → gesprek HJO → clubbesluit).
- Toon blijft: *"Kunnen we je ergens mee helpen?"*

### Tekst eerste waarschuwing (concept, club kan aanpassen)
> Beste ouder van [kind],
> [Kind] was vandaag niet bij de training van [team], en we hadden geen afmelding ontvangen. Geen probleem, het kan iedereen gebeuren! Wil je in het vervolg [kind] via ClubComm afmelden als hij/zij niet kan? Dat helpt de trainer enorm bij de voorbereiding. Afmelden kan tot [deadline] voor de training.
> Sportieve groet, [teamleider]

---

## Besluit 6 — Instellingen per club en per team

ClubComm moet later aan meerdere clubs aangeboden kunnen worden; elke club heeft eigen regels.

- **Club** stelt de **standaard** in; de **HJO kan per team afwijken** (bijv. selectieteam strenger dan breedteteam).
- Instelbaar: afmelddeadline, drempels voor kaarten, blokken, waarschuwingsteksten, wanneer automatische oproepen voor taken uitgaan.
- Alle gegevens hebben een `club_id`.
- **Modules** die een club aan/uit kan zetten (voor later): bijv. Vervoer, Beloningen.

---

## Besluit 7 — Trainerportaal
> **◐ Deels herzien door Besluit 33 (wedstrijdbegeleider vervallen), 39/60 (speeltijd), 50 (geen filters), 57 (berichten), 67/68 (ontwikkelgesprek), 86 (Spelers en Overzicht), 95 (de HO ziet niet alles); 122 (tabbladen trainer: Home · Planning · Wedstrijd · Spelers · Berichten)** (zie Register).

### Navigatie
- Onderaan: **Home · Aanwezigheid · Berichten · Spelers · Speeltijd** (Speeltijd alleen als de module aan staat).
- Instellingen zitten in het **profiel rechtsboven**.

### Home
1. **Teamnaam + eerstvolgende training** (dag, tijd, veld).
2. **Verwacht: 10 van 12**, met daaronder **wie zich heeft afgemeld + reden**.
3. Knop **Aanwezigheid opnemen** — alleen zichtbaar op de dag van de training.
4. **Actie nodig** (bijv. nieuwe berichten) — alleen als er iets is.

Niet op Home: snelknoppen, aantallen te laat, uitgedeelde kaarten.

### Aanwezigheid
Bovenaan een **weekstrook** met de trainingen/wedstrijden van deze en volgende week; tik op een dag.

**A. Aanwezigheid opnemen (per activiteit)**
- Lijst van alle spelers, standaard **aanwezig**.
- **Tik op een naam** om te wisselen: ✓ aanwezig → ⏰ te laat → ✗ afwezig.
- Afgemelde spelers staan al grijs met reden; komt een afgemeld kind toch, dan tikt de trainer het aan als aanwezig.
- Eén knop **Opslaan** → systeem verwerkt waarschuwingen, kaarten en percentages (Besluit 5).
- Past op één telefoonscherm. **Invullen en corrigeren kan vanaf de dag zelf tot 48 uur na de start** (clubinstelling bij Regels, standaard 48 uur). Daarna staat de lijst vast, zodat ouders niet achteraf nog een kaart krijgen.
- Is de aanwezigheid van een eerdere training nog niet ingevuld, dan ziet de trainer op Home **"Aanwezigheid nog niet ingevuld"** met tot wanneer het nog kan (24 sep 2026).
- Bij **wedstrijden** neemt de **wedstrijdbegeleider** de aanwezigheid op (zie Speeltijd), niet per se de trainer.

**B. Overzicht per speler**
- Per speler één regel: naam · aanwezigheid % · aantal te laat · kaarten, met kleurbolletje (groen/oranje/rood).
- Gesorteerd van laagste naar hoogste aanwezigheid.
- Periode: dit blok / heel seizoen.
- Tik op een speler → geschiedenis met datums, redenen en kaarten.

### Berichten
- **Inbox bovenaan**, ongelezen eerst.
- Eén knop **+ Nieuw bericht** → kies: groep · individueel · trainingswijziging · herinnering (met ingevuld sjabloon).
- Een **trainingswijziging** past ook echt de **planning** aan en stuurt ouders een pushmelding.

### Planning wijzigen
- De **trainer mag de planning wijzigen** en **oefenwedstrijden inplannen**.
- **HJO en teamleider** krijgen daarvan een **niet-urgente melding** in hun berichtenbox, zodat ze op de hoogte zijn.

### Spelers (beoordeling + ontwikkeling samengevoegd)
- Per speler: aanwezigheid, beoordelingen en notities van de trainer.
- Beoordelen in **seizoensfasen**; per speler óf **per vaardigheid voor het hele team** (sneller en eerlijker).
- **Zichtbaarheid:** ouders zien alleen de beoordeling van hun eigen kind; de HJO ziet alles.
- **Niveau hangt af van de leeftijdscategorie** (club kan de indeling aanpassen). Indeling volgens de KNVB:

| Categorie | Teams | Speelvorm | Beoordeling (voorstel) |
|---|---|---|---|
| Mini's | O6–O7 | — | eenvoudig: plezier, balgevoel (of geen beoordeling) |
| Onderbouw | O8–O10 | 6 tegen 6 | basistechniek (passen, aannemen, dribbelen, schieten) + inzet; 3 smileys |
| Onderbouw | O11–O12 | 8 tegen 8 | + positie kiezen, overzicht, samenwerken; schaal 1–5 |
| Middenbouw | vanaf O13 | 11 tegen 11 | alle categorieën (techniek, tactiek, fysiek, mentaal, sociaal); uitgebreider |

- De inhoud per niveau baseren we op de **KNVB-leerlijnen** (uitzoeken bij de bouw).
- Onderbouw: **2 beoordelingsmomenten per seizoen** met een ontwikkelgesprek (zie Besluit 23).

### Speeltijd (module)
- Doel: **eerlijke speeltijd** bij wedstrijden.
- **Voor de wedstrijd:** app weet wie er komt (afmeldingen) en maakt automatisch een **wisselschema per blok**, inclusief roulerende keepers; spelers met minder speeltijd dit seizoen krijgen voorrang. De speelvorm (6 tegen 6, 8 tegen 8) volgt uit de leeftijdscategorie.
- **Tijdens de wedstrijd:** grote knop "Volgend blok" → wie erin, wie eruit.
- **Na de wedstrijd:** bevestigen wat er echt gebeurde → seizoenstotalen bijgewerkt.
- **Eén gedeelde pagina** voor trainer en teamleider (nu bestaat hij dubbel).

### Wedstrijdbegeleider (tijdelijke rol per wedstrijd)
Niet elke trainer gaat mee naar wedstrijden. Per wedstrijd is er daarom een **wedstrijdbegeleider**, die aanwezigheid en speeltijd voor die wedstrijd doet:

> **Teamleider → Trainer → ouder die zich via Taken als "Coach" heeft aangemeld**

- De ouder met de taak "Coach" krijgt **alleen voor die wedstrijd** toegang tot aanwezigheid en speeltijd; daarna vervalt die toegang automatisch.
- Is er twee dagen voor de wedstrijd nog niemand, dan gaat de automatische oproep uit (Besluit 4, Taken).

### Rollen koppelen
- Veel ouders zijn ook trainer of teamleider. De **HJO koppelt rollen** aan een bestaand account (ouder + trainer), met rolwisselaar in de app. (Uitwerken bij het HJO-portaal.)

---

- **Aanvulling (23 september 2026): spelers filteren en sorteren** (tabblad Spelers bij trainer, Team bij teamleider). Filters: alle · komt / afgemeld voor de volgende activiteit · oranje/rood · kaarten · langdurig · niet beoordeeld (alleen voor wie beoordelingen mag zien). Sorteren: op naam, aanwezigheid laagste of hoogste eerst, meeste kaarten eerst. Het aantal staat erbij ("3 van 12").

## Besluit 8 — Vaste app-structuur en namen (alle rollen)
> **◐ Deels herzien door Besluit 12 (rollen coördinator en clubbeheerder), 33 (teamleider vier knoppen), 104 (rol wisselen in de kop, niet in het profiel); 122 (Home links, Berichten rechts bij elke rol; tabbladen per rol)** (zie Register).

### Elke pagina, in elke rol, dezelfde structuur
- **Bovenaan:** waar ben ik (bijv. *"Jesse · O10-1"* voor een ouder, *"O10-1"* voor een trainer) + **profielknop [👤] rechtsboven**, op elke pagina.
- **Onderaan:** altijd **5 knoppen**; de eerste is altijd **Home**. De andere vier hangen af van de rol.
- **Achter het profiel** zit alles wat je zelden nodig hebt: gegevens, kinderen, meldingen, taal, rolwisselaar, privacy en **uitloggen**.
- **Uitloggen staat alleen in het profiel**, niet op elke pagina (ouders blijven ingelogd; voorkomt per ongeluk uitloggen).
- Geen "Terug"-links naar de inlogpagina.
- **Rode bolletjes met aantal** op de knop Berichten en op andere knoppen waar iets nieuws is (bijv. "2 aanmeldingen" bij Team). Pushmelding op de telefoon en het aantal ook op het **app-icoon** op het beginscherm. Geldt voor alle rollen.

### Namen
- De woorden **"dashboard" en "portaal" komen niet in de app** (dat zijn bouwerswoorden). De gebruiker opent gewoon "ClubComm".
- Eerste knop onderaan: **Home** (bekend, werkt in NL en EN).
- Paginatitels zeggen **waar het over gaat** (kind/team), niet "Ouder Dashboard".
- Rollen heten: **Ouder · Trainer · Teamleider · HJO**. Wisselen via de rolwisselaar in het profiel; de huidige rol/team staat altijd bovenaan.
- In onze eigen documenten gebruiken we "ouderportaal", "trainerportaal" enz. wel als werknamen.

---

## Besluit 9 — Teamleiderportaal
> **◐ Deels herzien door Besluit 31 (vervoer), 33 (vier knoppen, Regelen in Wedstrijd)** (zie Register).
*Deels herzien in Besluit 33 (vier knoppen, Regelen opgegaan in Wedstrijd).*

**Rol:** de regelaar rond wedstrijden (genoeg spelers, vervoer, taken, begeleiding) en de beheerder van het team (wie hoort erbij, welke ouders, wie is nog niet aangemeld).

### Navigatie
**Home · Wedstrijd · Regelen · Berichten · Team**

### Home — één overzicht, elke regel klikbaar
- Eerstvolgende wedstrijd: datum, tegenstander, thuis/uit, verzameltijd.
- Vier regels, elk klikbaar naar de juiste plek:
  - **Spelers** — 10 van 12 (wie komt / afgemeld)
  - **Taken** — 3 van 5 bezet
  - **Begeleider** — wie is wedstrijdbegeleider
- **Actie nodig** (bijv. "2 aanmeldingen goedkeuren") — alleen als er iets is.
- Geen snelknoppen (die verwezen naar dezelfde plekken als de balk onderaan → dubbel).
- Kleur alleen bij een probleem (oranje als er iets ontbreekt).

### Wedstrijd
- Wedstrijdinfo: verzameltijd, adres, tenue (teamleider vult aan).
- Wie komt / wie is afgemeld (met reden).
- Wedstrijdbegeleider (Besluit 7).
- **Speeltijd** (module) — één gedeelde pagina met de trainer.
- Na afloop: uitslag.

### Regelen (taken)
- Per wedstrijd: welke taken open staan. Vervoer regelen ouders onderling (Besluit 31).
- Overzicht wie vaak en wie nooit helpt.
- **Herinneringen gaan automatisch** (oproep voor open taken), volgens de clubinstellingen (Besluit 6). Geen herinneringsknop nodig.

### Berichten
- Zoals bij de trainer: inbox bovenaan, "+ Nieuw bericht" met sjablonen.

### Team
- Spelers met hun ouders.
- **Aanmeldingen goedkeuren** (Besluit 2).
- **Ouders uitnodigen**: Delen / QR tonen / QR printen.
- Overzicht wie nog niet is aangemeld (tweede ouder, ontbrekende spelers).
- **Van team wisselen** is een clubbeslissing → blijft bij de HJO.

### WhatsApp — ClubComm is de bron, WhatsApp de megafoon
- **Delen-knop** bij wedstrijdinfo, uitnodigingen en open taken: maakt een net bericht met link om in de teamgroep te plakken.
- **"WhatsApp ouder"** bij een speler: opent direct een chat met die ouder (alleen teamleider en trainer zien telefoonnummers).
- **Niet:** automatisch in WhatsApp-groepen posten (WhatsApp staat dat voor groepen niet toe; zakelijke koppeling kost geld en compliceert privacy).

---

## Besluit 10 — Aanwezigheidsnorm en zones
> **◐ Deels herzien door Besluit 33 (teamleider volgt spelers standaard niet), 34 (HJO geen losse spelers), 61 (langdurig meldt de ouder), 95 (team in de zone: coördinator, HO kijkt mee)** (zie Register).

### Iedereen komt, tenzij afgemeld
- Geldt voor **alle teams** (breedte én selectie), bij **trainingen én wedstrijden**.
- Ouders hoeven nooit actief aan te melden. Norm: je kind speelt bij een club; kan het niet, dan meld je af. (Aanmelden zou vrijblijvendheid uitstralen.)
- Het verschil tussen breedte en selectie zit in de **drempels**, niet in de werkwijze.

### Teamtype
- De HJO geeft elk team een **teamtype**: *breedte* of *selectie*.
- Per teamtype gelden eigen zones en drempels (instelbaar per club, Besluit 6).

### Zones (voorbeeldwaarden, club stelt in)

| Zone | Breedte | Selectie |
|---|---|---|
| 🟢 Groen | ≥ 80% | ≥ 90% |
| 🟠 Oranje (let op) | 75–80% | 85–90% |
| 🔴 Rood | < 75% | < 85% |

De oranje zone geeft een seintje vóórdat het rood wordt, zodat een gesprek preventief kan zijn.

### Speler of team?
Het systeem vergelijkt de **speler met zijn eigen team**:
- **Eén speler in rood, team groen** → individueel signaal aan **teamleider en trainer** (HJO ziet het ook). Mogelijk gevolg: gesprek met de ouders.
- **Teamgemiddelde in oranje/rood** → signaal aan de **HJO**: waarschijnlijk iets in het team (trainingstijd, trainer, onvrede).
- Signalen tonen ook **patronen**, bijv. *"Jesse: 70% (team: 88%) — vooral afwezig op vrijdag."*
- Het systeem signaleert; een mens beslist.

### Ziekte en blessure — alles telt mee, alles valt op
- **Alle afwezigheid telt mee** in het percentage, ook ziek en blessure. Anders verdwijnt het uit beeld en wordt het een uitweg.
- **Het signaal noemt de reden**, bijv. *"Jesse: 4× afwezig in 3 weken, waarvan 3× blessure."* Zo weet de teamleider/trainer of eerst een vraag past ("hoe gaat het?") of een gesprek over aanwezigheid.
- **Langdurige blessure of ziekte wordt gemeld** als *"langdurig afwezig"* met verwachte terugkeerdatum (door de ouder, of door de teamleider na een gesprek):
  - melding gaat naar **trainer, teamleider en HJO** (zo ontstaat het gesprek);
  - in die periode hoeft de ouder niet per training af te melden en komen er **geen kaarten**;
  - het blijft zichtbaar: *"Aanwezigheid 70%, waarvan 6 weken langdurig geblesseerd."*
- **Patronen vallen op:** een reeks korte ziek-/blessuremeldingen (bijv. steeds op vrijdag, of vlak voor uitwedstrijden) geeft een signaal aan de teamleider. Een mens beslist over een eventueel gesprek.
- Doel: het systeem houdt de **communicatielijn** tussen trainer, teamleider en HJO open en maakt overzichtelijk wat er speelt.

---

## Besluit 11 — HJO-portaal
> **◐ Deels herzien door Besluit 26 (Home), 30 (snelknoppen weg), 95 (organisatie naar de coördinator)** (zie Register).

**Rol:** de HJO **bewaakt en stuurt**, maar voert niet uit. Teamleiders en trainers doen het dagelijkse werk; de HJO ziet signalen, grijpt in waar nodig en maakt clubbrede keuzes.

### Navigatie
**Home · Teams · Planning · Inzicht · Berichten**

### Home — "wat vraagt vandaag mijn aandacht?"
- Club in één regel: aantal teams · aantal spelers · clubbrede aanwezigheid.
- **Aandacht nodig** (vervangt "Recente meldingen"): de signalen uit de andere rollen, elk klikbaar:
  - teams in oranje/rode zone (Besluit 10)
  - spelers in rode zone
  - voorgestelde gesprekken (kaartendrempel, Besluit 5)
  - teams zonder teamleider of trainer
  - aanmeldingen die langer dan 48 uur openstaan (Besluit 2)
  - planningswijzigingen door trainers (niet-urgent, Besluit 7)
  - meldingen langdurig afwezig (Besluit 10)
- Niets aan de hand → *"Niets bijzonders 👍"*.
- **Twee snelle acties** (clubbreed en tijdgevoelig): **Bericht aan club** en **Afgelasten** (vorst, veld afgekeurd: één tik → alle betrokken teams krijgen direct een pushmelding).

### Teams
- Lijst van alle teams met stipjes: aanwezigheid (zone), staf compleet, openstaande aanmeldingen.
- **Tik op een team** → alles van dat team op één plek: staf toewijzen (trainer, teamleider — uit bestaande ouders of extern), spelers, rooster, statistieken, teamtype (breedte/selectie), afwijkende instellingen.
- **Alle spelers:** zoeken in de hele club, speler naar ander team verplaatsen, speler handmatig toevoegen.
- **Rollen koppelen** (bijv. ouder + trainer op één account) vanaf de persoon.
- Vervangt de losse knoppen uit het prototype (teams beheren, spelersdatabase, ouderrollen, teamschema's).

### Inzicht (was "Analytics Hub")
Drie vragen, van club → team → speler:
1. **Waar gaat het goed of mis?** Teams per zone, slechtste bovenaan.
2. **Waarom?** Verdeling van afmeldredenen per team.
3. **Hoe ontwikkelt het zich?** Trend per blok.
- Tik op team → spelers; tik op speler → volledige geschiedenis.
- **Export naar PDF** (onderbouwing bij teamindeling, gesprek met ouders, bestuur).
- Extra: **percentage gelezen berichten** per team.
- Weg: financiën, winstpercentages en andere grafieken die niet bij het doel passen.

### Berichten
- Zoals bij de andere rollen; daarnaast **clubbrede berichten** en **geplande berichten** (Besluit 4).

---

- **Aanvulling (23 september 2026): teams filteren en sorteren, Inzicht per groep.** Teams-tab: filters alle · oranje/rood · zonder staf · open aanmeldingen · per groep van de coördinator (O6–O9, O10–O12) · selectie; sorteren op naam, aanwezigheid laagste eerst, meeste signalen, minste gezinnen die meehelpen. Inzicht: bovenaan een keuze "Hele club" of een groep, zodat de HJO met de coördinator naar diens teams kan kijken. Op teamniveau; een clubbrede lijst van rode spelers komt er bewust niet (Besluit 26).

## Besluit 12 — Rollen en clubbeheerder
> **◐ Deels herzien door Besluit 25 (taken per rol), 95 (twee lijnen), 96 (clubbeheerder is het enige aanspreekpunt, ClubComm-adviseur), 97 (bouwen in plaats van groepen)** (zie Register).

### Rollen
**Ouder · Trainer · Teamleider · Coördinator (optioneel) · HJO · Clubbeheerder**

- **Vaste rollen met een bereik**, geen zelf te verzinnen rollen (houdt de app eenvoudig).
- **Coördinator:** laag tussen trainer en HJO voor een **groep teams** (bijv. O10–O12). Optioneel; de clubbeheerder bepaalt of de club deze rol gebruikt. Welke taken hij heeft, bepaalt de club (Besluit 25).
- **Naam van de rol aanpasbaar per club:** de ene club zegt "coördinator", de andere "HJO". De rechten blijven gelijk, alleen het label verschilt.
- Eén account kan meerdere rollen hebben (rolwisselaar in het profiel).

### Clubbeheerder vs HJO

| | Clubbeheerder | HJO |
|---|---|---|
| Soort werk | systeem inrichten (± 1× per seizoen) | jeugd sturen (wekelijks) |
| Wat | rollen in gebruik, modules aan/uit, clubstandaarden (deadlines, drempels, blokken), seizoen en vakanties, logo, Sportlink-import | teams, staf, signalen, planning, clubberichten |
| Wie | vaak bestuurslid/secretaris | technisch jeugdcoördinator |

- Bij een kleine club is dit **dezelfde persoon** (één account, twee rollen).
- Bij aanbieden aan meerdere clubs is de clubbeheerder het aanspreekpunt van de club.

---

## Besluit 13 — Planning: weekrooster in plaats van losse trainingen
> **◐ Deels herzien door Besluit 87 (rooster per dag, veilig bijwerken), 95 (rooster en afgelasten: coördinator)** (zie Register).

Doel: de HJO voert niet elke training in; het werk ligt waar het hoort.

1. **Clubbeheerder (1× per seizoen):** seizoensstart en -einde. **Schoolvakanties worden automatisch opgehaald** (open data van de Rijksoverheid, per regio; Amsterdam = regio Noord). Per vakantie kiest de club: wel of niet trainen. Ook eigen stops (bijv. winterstop) toe te voegen.
2. **HJO (1× per seizoen): veldindeling / weekrooster per team.**
   - **In bulk** in de app: teams selecteren → dagen kiezen (bijv. wo + vr) → per team tijd en veld.
   - Of via een **Excel-importsjabloon** als de veldindeling al klaarligt.
3. **Systeem** maakt alle trainingen van het seizoen aan (vakanties en stops overgeslagen).
4. **Trainers/teamleiders** doen alleen **uitzonderingen**: verplaatsen, extra training, oefenwedstrijd → niet-urgente melding aan HJO (Besluit 7).
5. **Wedstrijden:** later automatisch via Sportlink/voetbal.nl; in de pilot voert de teamleider ze in.
6. **Clubbrede afgelasting** door de HJO met één knop (Besluit 11).

---

## Besluit 16 — Pilot: de onderbouw
> **✖ Vervangen door Besluit 35/38 (pilot is het O12 talententeam van DCG). De vuistregel voor nieuwe ideeën blijft gelden.** (zie Register).

- De pilot draait voor de **onderbouw: mini's (O6–O7) tot en met O12**. Daar spelen ouders de grootste rol en zijn ze nieuw bij de club; zij moeten begeleid worden.
- Punten die alleen voor O13 en ouder gelden (speler zelf bij het gesprek, dalingssignaal O13+) zijn geparkeerd tot na de pilot.
- Later kan ClubComm uitgroeien tot een **volledige clubapp** (middenbouw, bovenbouw, senioren).
- De demo in het prototype bevat alleen onderbouwteams.

### Vuistregel voor nieuwe ideeën
Een idee komt in de app als het (1) helpt bij monitoren, signaleren of oplossen, (2) duidelijk maakt wie het doet, (3) de ouder geen extra werk kost en (4) klein is of als module aan/uit kan. Anders gaat het naar "Later / ideeën".

---

## Besluit NNN — Wedstrijden bijhouden uit de Sportlink-agenda (Spoor 3, maat L)
> Akkoord 10 december 2026 op het voorstel in de chat (voorstel D, versie 5: `docs/onderzoek/sportlink-agenda/voorstel.md`; versie 4 van 20-11 met *andere dag als vraag* is nooit besloten). Aanleiding: de wedstrijden van 12 en 19 december stonden niet in ClubComm. Het programma was op 17 oktober één keer ingeladen; een koppeling bestond niet. De gebruiker vroeg om ophalen op woensdag en donderdag. Vult Besluit 136 en 168 aan (plakken blijft) en gebruikt Besluit 184 (verplaatsen, afgelasten).

**Wat.**
1. **Instellen, één keer per seizoen:** Teams → team → *Wedstrijdagenda*. Alleen de HJO of clubbeheerder plakt de agenda-link van voetbal.nl of de Sportlink-app (`https://data.sportlink.com/…`; `webcal://` wordt `https://`). Daarna toont ClubComm alleen *gekoppeld sinds … · laatst opgehaald … · uitkomst*, nooit de link. *Andere link* (nieuw seizoen) en *Ontkoppelen* blijven mogelijk.
2. **Ophalen:** de bestaande automaat (Besluit 77, elk kwartier) haalt de agenda op **woensdag, donderdag en zaterdag vanaf 07:30**, één keer per dag (dus na de nachtrust: berichten gaan nooit 's nachts). Een net gekoppelde link meteen (overdag), zodat de beheerder ziet dat het werkt.
3. **Vergelijken** per team, alleen wedstrijden van vandaag en later zonder uitslag: (a) zelfde dag en tegenstander, (b) zelfde kenmerk uit Sportlink, (c) zelfde dag, (d) zelfde tegenstander en thuis/uit op een andere dag (alleen als er precies één past). Het kenmerk alleen is niet genoeg: het kan per export veranderen.
4. **Wat ClubComm zelf doet** (feiten van de bond), namens de teamleider (anders de trainer) en met de regels van Besluit 184 (`CC.wedOpslaan`):
   - **nieuw:** erbij, verzamelen volgens de clubregel (Besluit 110), uitadres uit de agenda; binnen 7 dagen een bericht aan de ouders;
   - **andere tijd, zelfde dag:** bijwerken, verzamelen schuift mee; binnen 7 dagen een bericht;
   - **andere dag:** bijwerken; afmeldingen, taken en vervoer van de oude dag vervallen (bewaard) en de ouders krijgen altijd een bericht;
   - **afgelast in Sportlink:** afgelast met bericht.
   - Elk bericht zegt *Bijgewerkt vanuit het wedstrijdprogramma op voetbal.nl.*
5. **Wat ClubComm níet zelf doet** (*ClubComm signaleert, mensen beslissen*):
   - een wedstrijd uit Sportlink die verdwijnt zonder reden: regel bij *Actie nodig* van trainer en teamleider, *Staat niet meer in het programma*, met *Verplaatst, datum volgt* · *Afgelast* · *Gaat gewoon door*;
   - een zelf afgelaste wedstrijd gaat nooit vanzelf weer door;
   - zelf toegevoegde wedstrijden (oefenwedstrijden, zonder kenmerk uit Sportlink) blijven buiten beeld;
   - lukt ophalen twee keer achter elkaar niet: regel *Wedstrijdagenda … werkt niet meer* bij *Actie nodig* en een melding in het teamvenster. De wedstrijden blijven zoals ze waren.

**Gegevens en rechten (maat L).**
- **Welke gegevens:** alleen het wedstrijdprogramma (datum, tijd, tegenstander, adres van het sportpark, kenmerk). Geen namen van kinderen of ouders. De link is geheim (er zit een code in).
- **Waar en wie:** tabel `agenda_link` met rijbeveiliging aan en zonder leesregels; alleen de server leest de link. Zetten en weghalen via `agenda_link_zetten` en `agenda_link_weg` (alleen HJO/clubbeheerder, alleen een team van de eigen club, alleen een Sportlink-adres, zodat de server geen willekeurig adres ophaalt). De staf van het team ziet de stand via `agenda_stand` (zonder link).
- **Hoe lang:** tot de beheerder de link vervangt of ontkoppelt. Per team één regel uitkomst (bijv. *1 nieuw, 1 gewijzigd*); de rest staat bij de wedstrijd zelf (label *Gewijzigd · was …*).
- **Server:** schrijft naast wedstrijden en berichten alleen de afmeldingen en taken van een wedstrijd die hij in deze ronde naar een andere dag zette, en haalt alleen het vervoer van die wedstrijd weg.
- **Rechtentest lokaal:** `supabase/tests/lokaal/agenda-link.sql`, 25 van 25. Tests: `tests/agenda.test.mjs` (nagemaakte agenda: lezen, nieuw, andere tijd, andere dag, afgelast, verdwenen, twee keer hetzelfde, op tijd) en `tests/wedstrijdagenda.spec.js` (koppelen, link komt niet terug, vraag bij Actie nodig).

**Niet.** Geen automatisch afgelasten of weghalen bij een verdwenen wedstrijd. Geen wedstrijden van andere teams (de link is per team). Geen import van spelers of ouders (dat blijft Besluit 2, *Later*).

---

## Besluit 186 — Berichten: ouders kunnen weer lezen, antwoorden en archiveren (Spoor 3, maat L)
> Gevonden 3 december 2026 bij het uitzoeken waarom de uitnodiging voor de voorjaarsgesprekken niet aankwam (die bleek de eerste keer niet verstuurd; de tweede keer wel). Herstelt Besluit 57 (gesprekken, archief) en 82 (gelezen op) voor iedereen die geen beheerder is.

**Wat er mis was.**
- De bewaker in de database (`priv.cc_bewaak`) laat bij een bericht van een ander alleen de velden *gelezen* en *antw* veranderen.
- De databasefunctie `bericht_bij` (Besluit 57 en 82), waarlangs de app lezen, antwoorden en archiveren opslaat, schrijft daarbij altijd ook *gelezenOp* en *archief*.
- Daardoor weigerde de database **elke** poging van een ontvanger die geen beheerder is. De app zag dat als een verbindingsfout: *Geen verbinding*, elke 15 seconden opnieuw.
- **In productie** (alleen gelezen, 03-12): van de 33 berichten aan DCG-ouders heeft geen ouder ooit geantwoord of gearchiveerd; op 03-12 kregen twee telefoons de fout steeds opnieuw.
- **Lokaal bewezen:** zonder de oplossing worden 4 van 4 handelingen van een ouder geweigerd.

**Wat.**
1. **Migratie 036:**
   - `bericht_bij` zet voor de duur van de eigen wijziging een kenmerk (`cc.bericht_bij` = het id van dat bericht) en zet het daarna meteen weer uit;
   - de bewaker slaat dan de veldcontrole over;
   - `bericht_bij` voegt alleen je **eigen** id toe of haalt het weg (gelezen, archief), voegt alleen je **eigen** antwoorden toe, en alleen bij berichten aan of van jou.
2. **Een rechtstreekse wijziging** (upsert vanuit de app of van buitenaf) blijft beperkt tot *gelezen* en *antw*, zoals voorheen.
3. **De app** (`live.js`): wordt een berichtwijziging geweigerd, dan onthoudt de app dat en probeert hij het niet elke 15 seconden opnieuw. Er staat geen onterechte *Geen verbinding* meer.

**Gegevens en rechten (maat L).**
- **Welke gegevens:** per bericht wie het las (en wanneer), wie het archiveerde en de antwoorden. Er komt niets bij.
- **Wie:** alleen de afzender en de ontvangers van dat bericht; ieder alleen voor zichzelf.
- **Hoe lang:** zoals de berichten zelf (Besluit 80).
- **Rechtentest lokaal:** `supabase/tests/lokaal/bericht-bij.sql`, 9 van 9.
  - Mag: lezen, archiveren, antwoorden en terughalen uit het archief.
  - Geweigerd blijft: de tekst wijzigen, het archief van een ander wijzigen, een ontvanger toevoegen, en een bericht aan een ander lezen of archiveren.
  - Daarnaast zijn alle bestaande rechtentests en de clubscheiding groen.
- **Toegepast in productie** op 4 december 2026, na akkoord van de gebruiker. De controlesom van `priv.cc_bewaak` en `public.bericht_bij` in productie is gelijk aan het bestand; `anon` mag `bericht_bij` niet aanroepen.

**Ook gevonden (03-12), apart voorstel nodig:**
- Gesprekstijden (`ontwGesprek`) zijn gedeeld met het hele team. De telefoon van een ouder krijgt dus ook binnen welk kind welke tijd heeft; het scherm toont dat niet.
- De database laat een ouder elke tijd van het team wijzigen, niet alleen die van het eigen kind.

---

## Besluit 185 — Uitleg via ⓘ uit het opleidingsprofiel (Spoor 3, maat M)
> Audit `docs/onderzoek/vormenbank-audit/README.md` (I3). Onderzoek en voorbeelden op 390 px: `docs/onderzoek/uitleg-i3/voorstel.md`. Akkoord van de initiatiefnemer 20-11 (*"akkoord, bouw I3 zoals B"*). Vult Besluit 144 (trainingskaart) aan.

**Waarom.** Het opleidingsprofiel beschrijft wat een leerniveau, een gereedschap en een voetbalprobleem betekenen, maar de app liet alleen de namen zien. De trainer las *Kiezen* of *Aannemen en meenemen* zonder te kunnen nalezen wat ermee bedoeld wordt.

**Wat.**
1. **Vier plekken, alleen waar je leest:** in de trainingskaart (*Waarom deze training*) naast het voetbalprobleem (Wat), naast gereedschap A en B (Welke) en één ⓘ voor de leerniveaus samen (Niveau); en naast de kop *Leerniveau* in het venster van een plek. Niet bij filters en keuzes (Principe 10).
2. **Inhoud uit het profiel:** voetbalprobleem = definitie, centrale vraag, *wat de speler waarneemt*, ingeklapt keuzes, oplossingen en opbouw; gereedschap = omschrijving, vraag voor de speler, principe, vaardigheden, ingeklapt de technische onderbouwing; leerniveaus = alle niveaus met hun omschrijving.
3. **Op een pagina** opent de ⓘ een venster. **In een venster** (de plek) klapt de uitleg ter plekke open en weer dicht, zodat wat je invulde blijft staan.
4. **Geen tekst, geen ⓘ.** Zonder profiel of zonder omschrijving bij dat begrip staat er geen knop.

**Niet gedaan.** Geen nieuwe velden of invoer, geen kopie van de tekst (verandert het profiel, dan verandert de uitleg mee). Geen ⓘ bij filters, chips of de termen (*jagen*, *lokken*): de termen pas als Spoor 1 ze afmaakt; dat is een profielwijziging met eigen akkoord.

**Privacy en gegevens.** Geen persoonsgegevens; het profiel wordt alleen gelezen. Geen migratie, rechten ongewijzigd.

**Getest:** `tests/uitleg.spec.js` (3 tests): de vier ⓘ openen de juiste tekst, tikvlak 44 × 44 en 390 px breed; in het venster van een plek klapt de uitleg open zonder dat ingevulde minuten verdwijnen; geen ⓘ zonder omschrijving en geen enkele zonder profiel.

---

## Besluit 184 — Wedstrijd verplaatsen of afgelasten: één wedstrijd, drie standen (Spoor 3, maat L)
> Akkoord 14 november 2026 op stap 1 van `docs/onderzoek/sportlink-agenda/voorstel.md` (versie 3, voorbeeld `voorbeeld-stap1.html`, 390 px). Aanleiding: de wedstrijd van 14-11 werd op voetbal.nl verplaatst (12:45 → 11:35) en ClubComm wist het niet; de teamleider kon de aftrap niet zelf aanpassen. Vult Besluit 168 aan (◐), en Besluit 85/117 (afgelasten).

**Waarom.** Afmeldingen, taken en vervoer horen bij **één dag**. Wie op zaterdag kan rijden of vlaggen, kan dat op woensdag misschien niet. Tot nu toe gingen ze bij *Aanpassen* via Teams (Besluit 168) gewoon mee naar de nieuwe dag, zonder bericht aan de ouders. En afgelast via Teams stuurde geen bericht, afgelast via de teamleider wel.

**Wat.**
1. **Zelfde dag, andere tijd:** de wedstrijd blijft met afmeldingen en taken. **Verzamelen schuift mee** met hetzelfde aantal minuten (tenzij je verzamelen zelf verandert) en het einde wordt opnieuw berekend. Binnen **7 dagen** is de hoofdknop **Opslaan en ouders inlichten**, met daarnaast *Alleen opslaan* (voor een kleine correctie). Meer dan 7 dagen vooraf: *Opslaan*, zonder bericht.
2. **Andere dag:** dezelfde wedstrijd krijgt de nieuwe datum. Afmeldingen, taken (de persoon) en vervoer van de oude dag **vervallen**. Dat staat vóór het opslaan op het scherm (*vervalt: 1 afmelding, 2 taken, 1× vervoer*). De ouders krijgen **altijd** een bericht: *Kan je kind niet op de nieuwe dag? Meld het opnieuw af.*
3. **Verplaatst, datum volgt** (knop naast *Afgelast*): telt als niet gespeeld, net als afgelast. Wat bij die dag hoorde, vervalt. De ouders krijgen een bericht (*Je hoeft nu niets te doen*) en zien *Verplaatst · nieuwe datum volgt*. Vult de teamleider de nieuwe datum in, dan is het weer een gewone wedstrijd en krijgen de ouders opnieuw een bericht.
4. **Afgelast:** via Teams nu hetzelfde venster als bij de teamleider (reden, bericht aan de ouders). *Gaat toch door* (via Teams) stuurt ook een bericht. Taken en vervoer blijven bij afgelasten bewaard, zodat ze terug zijn bij *Gaat toch door* (wijkt af van het voorstel, dat ze liet vervallen; een afgelaste wedstrijd vraagt niemand iets).
5. **De ouder ziet** bij de wedstrijd, tot na de wedstrijd: *Gewijzigd op 12 nov · was 12:45* of *Verplaatst · was za 14 nov*.
6. De trainer krijgt ter informatie een melding. Wie al een bericht kreeg over een begeleidingsmoment dat meeschuift (Besluit 168), krijgt geen tweede.

**Niet.** Geen tweede, dubbele wedstrijd. Niets wordt gewist. Geen automatisch bericht zonder dat iemand opslaat; dat volgt pas met de Sportlink-agenda (voorstel D, eigen akkoord).

**Gegevens en rechten (maat L).**
- **Welke gegevens:** afmeldingen (kind, reden), taken (wie), vervoer (wie rijdt) van de oude dag.
- **Hoe:** ze worden niet gewist. Een afmelding krijgt `vervallen: {actId, datum, op}` en hoort niet meer bij de wedstrijd (`actId` leeg). Een taak houdt de taak en zet `personId` leeg, met `vervallen.personId`. Het vervoer gaat naar `vervallenVervoer` bij de wedstrijd (zelfde lezers als het vervoer: het team).
- **Wie:** alleen de staf van het team (trainer, teamleider, coördinator, beheerder), net als nu. Dit is bestaand recht, en er is geen migratie nodig.
- **Rechtentest lokaal:** `supabase/tests/lokaal/wedstrijd-verplaatsen.sql`, 8 van 8. De teamleider van het eigen team mag het, inclusief een upsert met lege `act_id` en het vervoer van een ouder weghalen. De teamleider van een ander team en een ouder worden geweigerd. Daarnaast alle bestaande rechtentests en de clubscheiding 12/12.
- **Hoe lang:** zoals de andere gegevens van het seizoen.

**Code en tests.** `public/app/wedverplaats.js` (nieuw: `CC.wedOpslaan`, `CC.wedDatumVolgt`, `CC.wedGaatDoor`, `CC.wedLabel`), `teamleider.js` (datum en aftrap, knoppen), `teamsbeheer.js` (via dezelfde weg), `core.js`/`data.js`/`ouder.js` (*Verplaatst*), `app.css`. Tests: `tests/wedstrijd-verplaatsen.spec.js` (5) en `tests/wedstrijden-tijdlijn.spec.js` (aangepast: afgelasten via het venster, het bericht aan de trainer apart geteld).
## Besluit 183 — Varianten zonder verschuiven, en de variant van vandaag op het veld (Spoor 3, maat M met de controles van L)
> Audit `docs/onderzoek/vormenbank-audit/README.md` (H3, H4, H5; § 11 uitkomst van de beoordeling). Voorstel en prototype: `docs/onderzoek/varianten-h3-h4/voorstel.md`. Akkoord van de initiatiefnemer 17-11 (*"Akkoord om H3 en H4 uit te werken tot een pull request"*), met drie controles (zie Getest). Vult Besluit 147, 165, 175 en 179 aan.

**Waarom.** Twee fouten bij varianten. (1) Een plek bewaarde de variant als plaats in de lijst (0 = A, 1 = B). Haalde je variant A weg, dan wees een training met *B* stil naar een andere variant of naar geen, ook bij al gegeven trainingen. (2) Op het veld stond in de regel *B*, maar het venster van de vorm toonde de basistekening en de print ook.

**Wat.**
1. **Vaste code.** Elke variant krijgt een vaste code. Een plek bewaart die code. Een code ontstaat pas als hij nodig is (nieuwe variant, kiezen voor een plek, weghalen); bestaande vormen veranderen niet bij het openen van de app.
2. **Oude gegevens.** Een plek met een volgnummer (van vóór dit besluit) wordt gelezen als de variant op die plaats. Omdat weghalen niet meer schuift, blijft dat kloppen. Bij het opslaan van de plek komt er de code. Er is **geen omzetscript**: productie had op 17-11 nul plekken met een variant (alleen gelezen).
3. **Weghalen = verbergen.** Een weggehaalde variant verdwijnt uit Bewerken en uit *Welke uitvoering vandaag?* bij elke plek die hem niet al gekozen had. Waar hij al gekozen was, blijft hij zichtbaar met *(niet meer in gebruik)*: in de regel, in het venster van de vorm, op de print en als gekozen uitvoering in het venster van de plek.
4. **Vandaag op het veld.** Geopend vanuit een training met een gekozen variant staat bovenaan *Vandaag: B: …* met *makkelijker* of *moeilijker* en *wat is anders*. De grote tekening is die van de variant; heeft de variant geen eigen tekening, dan de basis met de zin *Deze variant heeft geen eigen tekening*. Heeft hij er wel een, dan staat de basis ingeklapt onder *Basisvorm (zonder variant)*. Organisatie, regels en coachpunten blijven die van de vorm. Vanuit Vormen (zonder training) verandert niets.
5. **Regel en print.** Het tekeningetje in de regel (Op het veld, Voorbereiden) en de tekening op de print zijn die van de gekozen variant; de print noemt *vandaag variant …* en *Anders bij deze variant: …*.
6. **Woord.** *Variant (context vorm)* heet *Welke uitvoering vandaag?*.

**Niet gedaan (bekend risico H5).** De inhoud en tekening van een vorm of variant aanpassen verandert nog steeds wat een al gegeven training toont; alleen het gereedschap ligt vast (Besluit 147). De historische uitvoering moet uiteindelijk betrouwbaar terug te vinden zijn; dat krijgt een eigen voorstel (maat L). Geregistreerd in *Openstaand* (`docs/productie-en-groei.md`).

**Privacy en gegevens.** Geen nieuwe persoonsgegevens; de code staat in de bestaande vorm en plek (rijen `vormen` en `trainingsplannen`). Geen migratie, rechten ongewijzigd. Een verborgen variant blijft bewaard (net als een verwijderde vorm).

**Getest:** `tests/varianten.spec.js` (6 tests): weghalen verschuift geen geplande of gegeven training; oude gegevens met volgnummer; een verborgen variant zichtbaar waar hij gebruikt is en niet te kiezen bij een nieuwe training (controle 2); regel, venster en print met en zonder eigen varianttekening en zonder variant (controle 3); en het bekende risico H5 vastgelegd als test (controle 1).

---

## Besluit 182 — Wedstrijdarchief: wie begon, wie wisselde, achteraf aanpassen (Spoor 3, maat M)
> Akkoord 11 november 2026 op het voorbeeld `docs/onderzoek/wedstrijd-bijhouden/archief-voorbeeld.html` (390 px). Aanleiding: na de wedstrijd van 7 november wilde de trainer kunnen terugvinden met wie hij begon en wie hij wisselde, en dat ook na de wedstrijd nog kunnen aanpassen. Vult Besluit 106 (eigen wisselschema) en 116 (minuten alleen voor de trainer) aan.

**Wat.**
1. **Tabblad Wedstrijd: Vandaag · Gespeeld · Seizoen.** *Vandaag* is het scherm van altijd (scorebord, wisselschema), zonder de seizoenscijfers. *Seizoen* toont de speeltijd en posities dit seizoen (alleen de trainer, Besluit 116). *Gespeeld* is nieuw. Ook de teamleider ziet deze drie, zonder minuten.
2. **Gespeeld:** alle gespeelde (oefen)wedstrijden van het team, nieuwste bovenaan, per maand. Per regel: datum · thuis/uit/oefen, tegenstander, *n in de basis · m wissels*, rechts de uitslag. Onderaan *Komend*: de volgende wedstrijd, tik = naar Vandaag.
3. **Eén wedstrijd:** de uitslag met de doelpunten (minuut, stand, maker) en of het bericht naar de ouders ging; de **basis** op positie (1 = keeper); de **wissels** op volgorde (*rust* bij de rust) met **▲ erin** en **▼ eruit**. De minuten per speler ziet alleen de trainer. Een wisselschema dat de app eerlijk verdeelde (zonder posities), toont de basis en wissels afgeleid uit de blokken.
4. **Aanpassen (alleen staf van het team), ook dagen later:** venster met *Basis* (per positie een speler; kies je iemand die al op een andere plek staat, dan ruilen ze), *Wissels* (minuut, erin, eruit, kruisje om weg te halen, *+ Wissel toevoegen*) en *Doelpunten* (minuut, maker, tegen of eigen doelpunt tegenstander).
   - Vóór opslaan controleert de app de wissels in volgorde: wie eruit gaat moet op dat moment in het veld staan, wie erin komt niet.
   - **Niet dubbel tellen:** was de speeltijd al vastgelegd, dan gaan eerst de oude minuten, keeperbeurt en mogelijke minuten van het seizoen af, daarna komen de nieuwe erbij (zelfde rekenwerk als *Overnemen*, Besluit 117). De uitslag volgt uit de doelpunten.
   - Was er geen opstelling, dan legt *Aanpassen* die alsnog vast. Een eerlijk schema wordt bij aanpassen een eigen schema (basis + wissels).
5. **Weghalen met een kruisje**, niet met vegen (het voorbeeld noemde vegen): een kruisje van 44 pt is vindbaar en werkt ook met toetsenbord en schermlezer.

**Niet.** Geen nieuwe tabel of rechten: het archief leest de wedstrijden en wisselschema's die er al zijn. Ouders zien het archief niet (het zit in het staftabblad).

**Code en tests.** `public/app/wedarchief.js` (nieuw), `trainer.js` (`CC.speeltijdHtml` met `deel`, `CC.speeltijdTerug`), `app.css`. Test: `tests/wedstrijdarchief.spec.js` (archief, aanpassen zonder dubbel tellen, controle van de wissels, geen minuten en geen Aanpassen voor een ouder).

---

## Besluit 181 — Wedstrijd bijhouden zonder iets kwijt te raken (Spoor 3, maat L)
> Akkoord 10 november 2026 op stap A van het voorstel `docs/onderzoek/wedstrijd-bijhouden/voorstel.md`. Aanleiding: wedstrijd O13 talententeam op 7 november; de timekeeper hield alles bij, maar er werd niets opgeslagen en de ouders kregen *0-0* (het werd 7-2). Herziet Besluit 117 (uitslagbericht) en vult Besluit 116 aan.

**Wat er misging (onderzocht, alleen gelezen in productie, nagebootst in de lokale testdatabase).**
- De ouder stond in de app goed als **Timekeeper** bij de wedstrijd. De database herkende haar ook goed.
- Toch werd elke wijziging van de wedstrijd geweigerd. De app slaat op met **upsert** (invoegen, of bijwerken als hij al bestaat). Bij een upsert draait de bewaker eerst als *invoegen*, en die zei voor iedereen buiten de staf *"Alleen staf kan activiteiten toevoegen"*, ook als de wedstrijd al bestond.
- Besluit 116 werkte in de app daardoor nooit. De rechtentest probeerde alleen een gewone update en zag het niet. Migratie 033 had hetzelfde probleem al opgelost voor de trainerteksten.
- Daarna ververste de app elke 30 seconden met de stand van de server, en verdwenen de ingevoerde doelpunten steeds weer. Bij het afsluiten was de stand 0-0, en het uitslagbericht ging meteen naar de ouders.

**Wat.**
1. **Migratie 035** (`supabase/migrations/035_timekeeper_upsert.sql`, toegepast in productie op 11-11 na akkoord): bestaat de wedstrijd al, dan beslist alleen de controle bij bijwerken. Die controle blijft streng: een niet-stafslid mag alleen vervanger en begeleider wijzigen, en de timekeeper of trainer-coach ook doelpunten en uitslag. Extra: wie geen staf is, mag het team van een activiteit niet wijzigen. Test: `supabase/tests/lokaal/timekeeper-upsert.sql` (8 van 8 met 035, 2 fout zonder).
2. **Reservekopie op de telefoon** (`wedvangnet.js`): doelpunten en uitslag van een wedstrijd van gisteren, vandaag of morgen staan ook op het toestel.
   - Haalt het verversen ze weg, terwijl de kopie er meer heeft en niets wat de kopie niet kent, dan zet de app ze terug en probeert opnieuw op te slaan. Lukt dat niet, dan gaat het als voorstel naar de trainer (Besluit 117), nu met alle doelpunten.
   - De kopie wordt na 2 dagen gewist.
3. **Op het scorebord:** *Opgeslagen ✓* of *Nog niet opgeslagen · staat veilig op deze telefoon*.
4. **Scherm aan:** zolang het scorebord van een lopende wedstrijd (vandaag, uitslag nog niet opgeslagen) open staat, gaat het scherm niet op slot (Wake Lock; waar dat niet kan, gebeurt er niets).
5. **Uitslagbericht (herziet Besluit 117):** wie de uitslag niet mag opslaan (geen staf, geen timekeeper of trainer-coach van deze wedstrijd), stuurt het bericht niet meteen. Het gaat mee in het voorstel, en de trainer stuurt het bij **Overnemen**, met de stand die hij overneemt.

**Gegevens en rechten.**
- Niemand mag meer dan in Besluit 116; alleen de manier van controleren verandert.
- De reservekopie bevat alleen doelpunten (wie scoorde) en de uitslag van een wedstrijd van het eigen team, op de eigen telefoon, hooguit 2 dagen.

**Tests:** `tests/wedstrijd-vangnet.spec.js`:
- geweigerd en ververst: de doelpunten blijven en gaan met het voorstel mee; zonder terugzetten faalt de test;
- geen uitslagbericht zonder recht, wel na overnemen;
- het scorebord toont *Opgeslagen*.

Daarnaast de lokale rechtentest met 035.

**Nog niet (volgende stappen in het voorstel):** achteraf invullen en verbeteren, en een minuut bij een doelpunt (B3/B4); het overzicht basis en wissels (B1/B2); een reden bij minder speeltijd (C).

---

## Besluit 180 — Huisstijl ClubComm: witte navigatie, het bestaande logo voorop, één betekenis per kleur en vorm (Spoor 3, maat M)
> Akkoord 7 november 2026 na onderzoek in vier rondes: vier richtingen, keuze *Krijtbord*, een kritische review (C2 → C2.1), een kleuronderzoek van de navigatie (navy, blauw, lichtblauw, wit) en de keuze *wit met lichtblauw accent*. Stukken: `docs/onderzoek/merkidentiteit/` (README, `c21/REVIEW.md`, `c21/KLEUR-NAVIGATIE.md`, prototype `c21/c21.html`). Uitwerking: **`docs/DESIGN.md`**. Werkt de regel *Huisstijl* bij *Nog te bespreken* uit; past bij Besluit 63 (contrast) en Besluit 100 (groen vinkje = klaar, blauw = bezig, grijs = open).

**Waarom.** ClubComm werkte goed, maar zag eruit als een standaarddashboard: systeemletter, overal dezelfde witte kaarten met schaduw, blauw voor alles en labels in hoofdletters. ClubComm moet herkenbaar, vriendelijk, toegankelijk en jarenlang uit te breiden zijn, voor trainers, HJO's én ouders. De herkenning zit volgens de gebruiker in het huidige blauw en het bestaande logo.

**Wat.**
1. **Logo:** het bestaande logo blijft **ongewijzigd** en is in de navigatie het sterkste kleuraccent. Geen nieuwe logo's, geen andere logokleuren.
2. **Navigatie wit** (laptop: menu links; telefoon: kop en menubalk). Het gekozen item is **één afgeronde rechthoek in lichtblauw** (`--blauw-l`) om icoon en woord. Het werkgebied is lichtgrijs, gescheiden door een rand en een zachte schaduw. **Navy** alleen voor tekst en kleine informatievlakken, niet voor grote navigatievlakken.
3. **Eigen letter:** Archivo, lokaal gehost (niet via Google); alle maten in `rem`, zodat grotere tekst op de telefoon werkt.
4. **Eén betekenis per kleur en vorm** (`docs/DESIGN.md` §5):
   - blauw = doen en kiezen;
   - **oranje pion = wacht op jou**, nieuwe kleur **#EA580C** (haalt 3:1 op alle gebruikte achtergronden);
   - grijze pion = wacht op een ander;
   - groen vinkje = klaar, blauwe ring = nu of gepland, grijs = open (Besluit 100);
   - rood = fout of afgelast;
   - rondje = een persoon, zonder status erin.
5. **Voetbalbeeldtaal, alleen functioneel:** pion, haltes, gestippelde krijtlijnen tussen regels, de trainingsbalk met de bestaande rekenregel en bloksoortkleuren. Het groene veld alleen in tekeningen. Geen decoratie.
6. **Clublaag:** de club krijgt het embleem (rechts) en het thuis-teken; nooit knoppen, status of menu.
7. **Invoeren in vijf stappen**, elk een eigen pull request met voor- en na-schermen op 390 px en de volledige test:
   1. fundament (tokens, letter, `rem`);
   2. bouwstenen (kop en menu, rij, knoppen, haltes, trainingsbalk);
   3. Home-schermen;
   4. Trainers, Teams, Training en de tekentool;
   5. de rest, print, e-mails en een 200 %-controle.

**Wat niet verandert.** Geen functie, menu-indeling, woorden, gegevens of rechten. De menu's per rol, de blokken op Home en de trainingsbalk blijven zoals ze zijn; alleen het uiterlijk verandert. De Lucide-iconen blijven. De app blijft altijd licht.

**Niet gedaan** (zie *Afgewezen ideeën*): navy navigatie, blauwe navigatie, een nieuw logo, het lettertype via Google Fonts. Functionele ideeën uit het onderzoek (weekband, gereedschap in twee rijen, begintijden per blok, uitleg in de tekentool zonder Shift/Ctrl, tegels op de HJO-Home) zijn **geen** onderdeel van dit besluit; elk vraagt een eigen besluit.

**Gegevens en rechten.** Niets. Het lettertype staat op de eigen server, dus er gaat geen IP-adres naar Google.

**Tests:** nu niets gebouwd. Bij elke stap: de volledige test, schermen op 390 px en laptop, contrast en tikvlakken, en 200 % tekst op 360, 390 en 430 px.

---

## Besluit 179 — Opstelling per kleur, geen namen in de tekening (Spoor 3, maat M)
> Voorbeeld op 390 px (06-11, branch `voorbeeld/opstelling-kleur`). Akkoord van de initiatiefnemer 06-11 (*"akkoord, bouw het voorbeeld"*). Herziet Besluit 175 deels.

**Waarom.** *"Ik wil geen namen op de tekening, dat wordt te druk. Ik wil dat als ik opstelling druk, kleur rood met daaronder de namen en de nummers. En als ik kleur geel doe, verschijnen de namen van het gele team."* De nummers zijn gekoppeld aan posities; de opstelling is alleen voor grote partijvormen, om de teams tegen elkaar weg te zetten.

**Wat.**
1. Het blok heet **Opstelling** (was *Wie speelt waar*). Het staat bij elke vorm met spelers in de tekening, ingeklapt (*Opstelling · namen erbij*) tot er namen zijn (Besluit 175).
2. **De tekening toont alleen de nummers**, zonder namen. Tikvlakken op de spelers blijven (indelen kan via de tekening).
3. Onder de tekening twee (of meer) knoppen per kleur: **● Rood 6/6 · ● Geel 5/6** (ingedeeld van het aantal plekken). Tik een kleur en daaronder staat de lijst van dat team: nummer (in de kleur), positie en naam, de keeper eerst, dan op nummer, een speler zonder nummer achteraan (*–*). Een lege plek toont *+ naam*.
4. **Indelen:** tik een regel in de lijst of een speler in de tekening, kies een naam; staat die al ergens, dan wisselen ze (Besluit 175). Na het kiezen toont de lijst de kleur van die speler.
5. **Op het veld:** de tekening zonder namen en dezelfde knoppen per kleur met de lijst, alleen om te lezen; daaronder *Opstelling aanpassen* (of *Opstelling maken*). *Zonder namen / Met namen* vervalt.
6. **Print:** de tekening zonder namen, daaronder per team de ingevulde namen (zoals #158).

**Niet gedaan.** *Zoals vorige training* (zie *Afgewezen ideeën*).

**Privacy.** Geen nieuwe gegevens; dezelfde indeling in `trainingsplannen` als Besluit 173 en 175. Geen migratie, rechten ongewijzigd.

**Tests:** `tests/wie-speelt-waar.spec.js` (telefoon en laptop: ingeklapt, geen namen in de tekening, kleuren met telling, volgorde keeper eerst, indelen via lijst en tekening, wisselen, verhuizen, leeg laten, Op het veld alleen lezen, print).

---

## Besluit 178 — De volgende stap achter elke trainer in de lijst Trainers (Spoor 3, maat M)
> Voorstel en voorbeelden op 390 px: `docs/onderzoek/volgende-stap/voorstel.md` (akkoord op variant B, niet sorteren, 6 november 2026). Vult Besluit 177 aan (de stappen per trainer) en Besluit 146 (de compacte lijst).

**Waarom.** In de lijst stond de stand (*kennismaking nog niet gevraagd*), niet wat de HO moet doen. Dat zag je pas na het openen van elke trainer.

**Wat (pakket *Trainers begeleiden*, lijst *Alle*).**
1. Achter elke naam de volgende stap, dezelfde als in het venster (Besluit 177):
   - **③ traject starten** en **④ eerste moment plannen** in blauw: keuzes die je per trainer maakt;
   - grijs: *kennismaking nog niet gestuurd*, *wacht op kennismaking*, *traint vooral voor het plezier*;
   - heeft de trainer al een begeleidingsmoment, dan zoals eerder: *traject 1/2 · volgend …*.
2. Bovenaan, onder het zoekveld: één regel **n trainers zonder kennismaking · Nodig ze in één keer uit** (opent eerst een venster met de namen, Besluit 166), en de zin **n trainers wachten op een stap van jou (③ of ④)**. Onderaan blijven *Kennismaking: x van y ingevuld* en *Lege vragenlijst printen*.
3. **Niet gesorteerd**: de lijst blijft op naam, zodat je iemand snel terugvindt.

**Niet gedaan.** Elke stap blauw (variant A: aan het begin van het seizoen is dan bijna alles blauw en valt niets meer op).

**Gegevens en rechten.** Niets nieuws; alleen de tekst in de lijst.

**Tests:** `tests/ho-stappen.spec.js` (③ en ④ blauw, wacht en niet gestuurd grijs, met moment zoals eerder, de telling, op naam, de regel bovenaan); `tests/ho-week.spec.js` bijgewerkt.

---

## Besluit 177 — De stappen van de HO per trainer op één plek (Spoor 3, maat M)
> Voorstel A en voorbeelden op 390 px: `docs/onderzoek/ho-stappen/voorstel.md` (akkoord op A, de nieuwe tekst en het voorstel kort/uitgebreid, 6 november 2026). Vult Besluit 99 (trainers begeleiden) en 101 (vragen vooraf) aan. KISS: simpel en gericht, met het doel voor ogen.

**De visie (HO-A).** Eerst de trainer **leren kennen**, dan **samen afspreken** wat hij wil leren (traject en leerdoel), dan een paar **begeleidingsmomenten**, elk volgens de HO-A: voorbereiding → planningsgesprek → praktijk → reflectiegesprek → nazorg.

**Waarom.** Per trainer waren het ±13 tikken en 3 losse berichten, verspreid over 3 schermen; nergens stond welke stap de volgende was. De keuzelijst zei *9 vragen*, terwijl een training er 8 heeft.

**Wat (bij het pakket *Trainers begeleiden*).**
1. **Van start tot eerste moment** in het snelvenster en het dossier van elke trainer: ① Toegevoegd ② Kennismaking (ingevuld met datum, ambitie en KNVB-diploma, of *gevraagd · wacht op …*, of *nog niet gestuurd*) ③ Traject starten ④ Eerste begeleidingsmoment. Klaar = vinkje. **Eén knop** voor de volgende stap: *Kennismaking sturen*, *Traject starten* of *Eerste moment plannen*. Het blok verdwijnt zodra er een begeleidingsmoment is. Wacht de kennismaking nog, dan mag het traject al (de HO beslist).
2. **Trainer toevoegen**: *Kennismaking meteen meesturen* staat standaard aan. De trainer krijgt **één mail**: welkom plus *vul na het inloggen de korte kennismaking in*; op zijn Home staat de vragenlijst.
3. **Traject starten** in eenvoudige taal:
   - één zin: *een paar begeleidingsmomenten dit seizoen, elk volgens de HO-A …*;
   - **Wedstrijden** en **Trainingen**, **Leerdoel van [naam] (mag later)** (ingevuld uit de kennismaking);
   - **Vragen vooraf (de voorbereiding)**: *Kort · 4 vragen · voor starters* of *Uitgebreid · 8 (training) of 9 (wedstrijd) vragen · ervaren of in opleiding*, met een **voorstel uit de kennismaking**: uitgebreid bij een KNVB-diploma of als de trainer een opleiding wil volgen of doorgroeien, anders kort. De HO beslist;
   - **Eerste moment**: de eerstvolgende wedstrijden (daarna trainingen) van zijn team in 4 weken, of *Later kiezen*. Kies je er een, dan staat het moment meteen gepland en krijgt de trainer de vragen vooraf (zoals *Begeleiden* in de week, Besluit 146).

**Tikken en berichten per trainer.** ±13 → ±8 tikken; 3 → 2 berichten; 3 plekken → 1 (het venster van de trainer).

**Niet gedaan.** Een stappenplan in één keer (voorstel B: het traject zou vóór de kennismaking gekozen worden). De volgende stap in de lijst Trainers (voorgesteld, nog niet besloten).

**Gegevens en rechten.** Niets nieuws: kennismaking (`gevraagd`, `ingevuld`), traject (`plan`, `leerdoel`, `niveau`) en het moment bestaan al. Geen migratie.

**Tests:** `tests/ho-stappen.spec.js` (kennismaking sturen → traject met eerste moment → blok weg; voorstel uitgebreid bij diploma; *Later kiezen*; toevoegen met en zonder kennismaking in de mail; zonder pakket geen blok).

---

## Besluit 175 — Opstelling met namen in de tekening (Spoor 3, maat L)
> **◐ Deels herzien door Besluit 179** (geen namen in de tekening; de lijst per kleur, Rood of Geel; het blok heet *Opstelling*; *Zonder namen* vervalt).
> Onderzoek en tekeningen: `docs/onderzoek/opstelling-namen/voorstel.md`. Akkoord van de initiatiefnemer 06-11 (*"akkoord, bouw het voorstel en kies tabbladen A"*). Herziet Besluit 173 deels.

**Waarom.** Na de eerste echte training met *Wie speelt waar* (Besluit 173): de trainer kon niet schakelen tussen het rode en het gele team, en wilde sneller kunnen wisselen. In zijn tekening hadden de gele spelers geen nummer, dus die stonden er niet bij. Hij wil de namen in de tekening zelf zien, ook bij het voorbereiden en op het veld.

**Wat.**
1. **Venster van de plek:** *Wie speelt waar* staat bij elke vorm met spelers in de tekening, maar **ingeklapt** (*Wie speelt waar · namen erbij*): bij vaardigheidsvormen mix je, dus daar hoort geen extra blok. Zodra je namen invult, staat het voor die training open (*x van y ingedeeld*). Het aantal nummers in de tekening beslist dit niet, want ook vormen waarin je mixt kunnen nummers hebben. Open toont het de **tekening zelf**, met onder elke speler de naam (of *+ naam*). Rood en geel staan samen in één beeld. Ook een speler **zonder nummer** krijgt een naam. Het nummer blijft de standaard (overzichtelijk en positiegebonden); zonder nummer is een vangnet.
2. **Kiezen of wisselen in twee tikken:** tik een speler in de tekening en tik een naam. Staat die naam al ergens, dan **wisselen** ze. Per naam staat ter informatie: *vrij · x van 6 getraind · vorige keer …* of *nu rood 3 · wisselt*. *Leeg laten* maakt de plek vrij. **ClubComm stelt niemand voor.**
3. **Lijst per team** onder de tekening, om te lezen: *Rood: K Bram · 2 Daan · 4 Finn …* (keeper eerst, dan op nummer, zonder nummer achteraan met *–*, een lege plek grijs als *8 …*). Het nummer is de positie, dus de lijst zegt ook waar iemand staat; je ziet in één oogopslag hoe de teams tegen elkaar verdeeld zijn. Indelen gebeurt alleen in de tekening (geen tweede manier).
4. **Op het veld:** een tik op de vorm toont de tekening **met namen** en de lijst per team, met *Namen aanpassen* (opent het venster van de plek) en *Zonder namen* (de namen uit de tekening; de lijst blijft; *Met namen* zet ze terug). Open je de vorm vanuit een training zonder indeling, dan staat er *Namen erbij*.
5. **Print:** de namen staan in de tekening, met de lijst per team eronder; op papier alleen de ingevulde namen, zonder lege plekken (*8 …*) (aanvulling 06-11, maat S).
6. De namen horen bij **de training**, niet bij de vorm: de tekening in Vormen verandert niet.

**Niet gedaan.** Geen vaste posities per speler, geen voorstel, geen *Zoals vorige training*. Dat kan later met een eigen besluit.

**Privacy (maat L).**
- **Welke gegevens:** dezelfde koppeling als Besluit 173 (*plek in de tekening → speler*), nu ook voor spelers zonder nummer (sleutel *kleur + volgnummer*). Er komen geen nieuwe persoonsgegevens bij.
- **Wie ziet het:** wie de training ziet (trainer, scope *eigen*; begeleider bij meekijken, Besluit 159). Ouders en andere trainers niet.
- **Hoe lang:** zolang de training bestaat.
- **Opslag:** in de bestaande rij `trainingsplannen`. Geen migratie; rechten ongewijzigd.
- **Getest:** `npm run test:veilig` lokaal op 06-11: rechten per rol 56/56, clubscheiding 12/12, vaste regels 86/86 (en de begeleidingscontroles). Allemaal goed.

**Tests:** `tests/wie-speelt-waar.spec.js` (telefoon en laptop: ingeklapt zonder namen, indelen, wisselen, verhuizen, leeg laten, lijst per team, Op het veld met en zonder namen, print).

---

## Besluit 176 — Tabbladen van Training heten naar wat je doet (Spoor 3, maat M)
> Onderzoek: `docs/onderzoek/opstelling-namen/voorstel.md` (deel B, optie A). Akkoord van de initiatiefnemer 06-11. Herziet Besluit 135 en 141 deels; ook in Besluit 174 heet *Vormenbank* nu *Vormen*.

**Waarom.** *"Waarom heet Week, Week?"* De oude namen zeiden waar je bent (een week, een lijn), niet wat je er doet.

**Wat.** Op het veld (was Week) · Voorbereiden (was Plannen) · Vormen (was Vormenbank) · Seizoen (was Lijn). Dezelfde schermen en dezelfde volgorde: op de telefoon staat *Op het veld* eerst, op de laptop *Seizoen · Voorbereiden · Op het veld · Vormen*. De vier namen passen op 390 px op één regel. Teksten in de app die naar een tabblad verwijzen, gebruiken de nieuwe namen. In de code en in oudere besluiten blijven de oude namen staan (geschiedenis).

**Nog te doen (apart akkoord):** de snelstart-pdf's en schermafbeeldingen met de nieuwe namen opnieuw maken.

**Tests:** `tests/app.spec.js` (volgorde en namen van de tabbladen), `tests/eerste-keuzes.spec.js`, `tests/plannen-rustiger.spec.js`.

---

## Besluit 174 — Vormenbank op de laptop: compacte lijst links, de vorm rechts (Spoor 3, maat M)
> **◐ Deels herzien door Besluit 176** (het tabblad Vormenbank heet nu Vormen).
> Voorstel en voorbeelden op 1366 px: `docs/onderzoek/vormenbank-laptop/voorstel.md` (akkoord op 1 en 2, 6 november 2026). Zelfde patroon als Besluit 171 (Trainers en Berichten) en 169 (Plannen).

**Waarom.** Op de laptop stonden de vormen als grote kaarten (4 in beeld). Elke vorm opende een venster dat je weer moest sluiten: 2 tikken per vorm, en vergelijken was lastig.

**Wat (vanaf 1100 px breed, tabblad Training → Vormenbank).**
1. De tabbladen *Lijn · Plannen · Week · Vormenbank* blijven bovenaan.
2. **Links** zoeken, *Filter* en *Nieuwe oefenvorm*, daaronder een **compacte lijst**: kleine tekening (± 84 × 54 px), naam, spelers en minuten. Ongeveer 8 vormen in beeld.
3. **Rechts** de gekozen vorm met dezelfde inhoud als het venster: tekening, *Zet in een training…*, *Dupliceren*, *Printen*, *Bewerken*, organisatie, coachpunten en het materiaal uit de tekening. *Bewerken* en *Ook voor …* werken zoals eerder.
4. Zonder keuze staat de **eerste vorm** open. De gekozen vorm is blauw gemarkeerd (`aria-current`); zoeken en filteren houden de keuze zolang de vorm in de lijst staat.
5. **Smaller dan 1100 px en op de telefoon** niets veranderd: grote kaarten en het venster. Vanuit Plannen opent een vorm nog steeds in het venster.

**Tikken.** Vijf vormen na elkaar bekijken: 10 → 5.

**Niet gedaan.** Een label *in training* in de lijst (voorgesteld, nog niet besloten). Grote kaarten links met de vorm rechts (afgeraden: 1 kaart per scherm).

**Gegevens en rechten.** Niets nieuws; alleen de plek op het scherm. De vormen blijven van de trainer (Besluit 159).

**Tests:** `tests/vormenbank-laptop.spec.js` (laptop: eerste vorm open, wisselen zonder venster, compact, zoeken houdt de keuze, *Bewerken*; 1000 px: kaarten en het venster zoals eerder).

---

## Besluit 173 — Wie speelt waar, per training (Spoor 3, maat L)
> **◐ Deels herzien door Besluit 175** (de indeling staat in de tekening zelf, ook spelers zonder nummer; wisselen in twee tikken; Week toont de tekening met namen).
> Onderzoek en tekeningen: `docs/onderzoek/nummers-keepers/voorstel.md` (*Aanvulling 06-11*). Akkoord van de initiatiefnemer 06-11. Bouwt voort op het besluit *keepers tellen mee* (#153). Vult Besluit 145 aan.

**Waarom.** Bij het wegzetten van een grote partijvorm noemt de trainer per nummer een speler. Elke training ziet dat er anders uit: wie er is, welke posities iemand speelt en wat hij die week moet leren. Een vast nummer per speler werkt dus niet; per training vult elke speler een rol in. De trainer wil dat vóór de training klaarzetten en op de print hebben.

**Wat.**
1. **Venster van de plek** (meestal de partij): *Wie speelt waar · x van y ingedeeld*. Daarin staan de nummers **uit de tekening** van die vorm, per teamkleur, met de rol uit de 1-4-3-3 (*2 rechtsachter, 7 rechtsbuiten …*; de keeper = K). Onderaan staan *Nog niet ingedeeld* en *Afgemeld*. Een vorm zonder genummerde spelers in de tekening toont niets.
2. **Kiezen:** tik een nummer. Je ziet wie er is en nog vrij is. Per speler staat ter informatie hoe vaak hij de laatste 6 keer trainde en welke rol hij vorige keer had. Wie al een rol heeft, staat onder *Al ingedeeld*; kies je hem toch, dan verhuist hij. *Niemand* laat het nummer leeg. **ClubComm stelt niemand voor.**
3. **Zien:** op de regel in Plannen (*wie speelt waar 15/15*), als link in Week onder de vormen (*Wie speelt waar · P · 15/15 ingedeeld ›*) en op de print onder de tekening van die vorm (*Rood: K Jesse · 2 Daan …*).
4. De indeling hoort bij de vorm op die plek: bij *Verplaatsen* gaat hij mee, bij *Vorm uit A1 halen* gaat hij weg (Besluit 145 en 163).

**Niet gedaan.** Geen vast nummer per speler. Geen voorstel of automatische verdeling. Geen nieuw gegeven *posities per speler*: daarvoor is een eigen besluit nodig.

**Privacy (maat L).**
- **Welke gegevens:** per training de koppeling *nummer en teamkleur → speler*. Er komen geen nieuwe persoonsgegevens bij.
- **Wie ziet het:** wie de training ziet: de trainer zelf (scope *eigen*) en, als meekijken aan staat, de begeleider (Besluit 159). Ouders en andere trainers zien het niet.
- **Hoe lang:** zolang de training bestaat.
- **Opslag:** in de bestaande rij `trainingsplannen`, dus geen migratie. De rechten zijn ongewijzigd.
- **Getest:** `npm run test:veilig` lokaal op 06-11: rechten per rol 56/56 (waaronder *HJO ziet training van de trainer: weigert*), clubscheiding 12/12, vaste regels 86/86. Allemaal goed.

**Tests:** `tests/wie-speelt-waar.spec.js` (telefoon en laptop).

---

## Besluit 172 — Keepers tellen mee; het nummerbalkje blijft open (Spoor 3, maat M)
> Onderzoek en tekeningen: `docs/onderzoek/nummers-keepers/voorstel.md` (deel 1 en *het nummerbalkje*). Akkoord van de initiatiefnemer 06-11. Herziet deels Besluit 152 en 167.

**Waarom.** Op vr 06-11 zei Plannen dat de A2-vorm (14 spelers + 1 keeper) niet paste, terwijl er 15 spelers kwamen: 13 veldspelers en 2 keepers, van wie één meespeelt in het veld. ClubComm telde iedereen samen en vergeleek dat met alleen de veldspelers van de vorm. In de tekentool ging het paneel *Spelers* dicht zodra je een andere speler op het veld tikte, waardoor je het voor elk nummer opnieuw moest openen.

**Wat.**
1. **Tellen.** Uit de aanwezigheid (anders: wie zich niet afmeldde) telt ClubComm veldspelers en keepers (positie *keeper*) apart: *13 spelers + 2 keepers verwacht* of *aanwezig*. Zelf ingevuld bij *Thema en aantallen*: spelers + keepers.
2. **Past.** Een vorm past als het totaal binnen *spelers + keepers* van de vorm valt. Een keeper die niet op doel hoeft, speelt mee in het veld: één zin op de regel (*1 keeper speelt mee in het veld*), geen waarschuwing. De melding *past niet* noemt de keepers (*gemaakt voor 14 spelers + 1 keeper; er zijn 13 spelers + 2 keepers verwacht*). De oefenvormkiezer ook (*voor 14 spelers + 1 keeper*).
3. **Tekentool.** Staat het paneel *Spelers* open en tik je een speler op het veld, dan blijft het paneel open en is die speler gekozen; het volgende nummer gaat meteen naar hem. Een leeg stuk veld of × sluit het paneel en zet niets neer (Besluit 152 blijft).

**Gegevens.** Niets nieuws: de positie *keeper* bestaat al per speler. Geen migratie.

**Tests:** `tests/keepers-tellen.spec.js`, `tests/tekentool-nummerbalk-open.spec.js` (390 en 1366 px).

---

## Besluit 171 — Lijst en detail naast elkaar op de laptop: Trainers en Berichten (Spoor 3, maat M)
> Voorstel en voorbeelden op 1366 px: `docs/onderzoek/laptop-lijst-detail/voorstel.md` (voorstel 3 uit `docs/onderzoek/kliks/README.md`; akkoord op 1, 2 en 3, 6 november 2026). Vult Besluit 113 aan (drie lagen); zelfde patroon als Besluit 169 (Plannen op de laptop).

**Waarom.** Op de laptop stond de lijst smal in het midden en bleef de rest van het scherm leeg. Elke trainer of elk gesprek opende op een eigen pagina; voor de volgende moest je terug. Vijf trainers bekijken kostte 15 tikken, drie gesprekken beantwoorden 6.

**Wat (vanaf 1100 px breed).**
1. **Trainers** (HO en TC bij het pakket *Trainers begeleiden*): links de lijst (*Alle · Traject*, bouw, zoeken), rechts het **dossier** van de gekozen trainer (traject, momenten, trainingen, kennismaking, notities). Een tik op een trainer kiest hem; er komt geen snelvenster. Zonder keuze staat rechts *Kies links een trainer*.
2. **Berichten** (elke rol): links de lijst, rechts het **gesprek** met het reactievak. Het eerste gesprek dat **op je wacht** staat meteen open; staat er niets te wachten, dan *Kies links een gesprek*.
3. De gekozen regel is blauw gemarkeerd (`aria-current`). De lijst blijft staan als je rechts scrolt. Het menu links blijft zichtbaar, ook met een reactievak in beeld.
4. **Smaller dan 1100 px** (kleine laptop, tablet staand, telefoon): niets verandert; daar blijft het lijst → venster → pagina (Besluit 113). Wordt het venster smaller of breder, dan past de indeling zich meteen aan.

**Tikken.** Vijf trainers na elkaar: 15 → 5. Drie gesprekken beantwoorden: 6 → 3.

**Niet gedaan.** Vormenbank en Rollen in hetzelfde patroon (later, apart). Een eigen terugknop of browsergeschiedenis per keuze (niet nodig: je kiest links).

**Gegevens en rechten.** Niets nieuws: alleen de plek op het scherm. De HO ziet precies wat hij al zag (werkgebied, Besluit 154). Een gesprek dat rechts openstaat, telt als gelezen, net als wanneer je het opende.

**Tests:** `tests/lijstdetail.spec.js` (laptop Trainers: dossier rechts, wisselen, geen venster, actie in het dossier; 1000 px: snelvenster zoals eerder; laptop Berichten: eerste wachtende gesprek open, wisselen, reageren, menu zichtbaar; telefoon: gesprek op een eigen pagina).

---

## Besluit 170 — Lange beheerlijsten ingeklapt met zoeken: Rollen en Seizoen (Spoor 3, maat M)
> Onderzoek met metingen en voorbeelden op 390 px: `docs/onderzoek/kliks/README.md` (akkoord: 1 met de regel, 2 per bouw, 5 november 2026). Vult Besluit 103 (Rollen) en Besluit 136 (teams) aan.

**Waarom.** De dagelijkse pagina's zijn al rustig (ongeveer één scherm). De lange pagina's zaten bij het beheer: **Rollen** was 3,2 schermen met 138 knoppen, **Seizoen** 3,5 schermen. Iemand of een team vinden betekende lang scrollen.

**Wat.**
1. **Rollen** (clubbeheerder):
   - Bovenaan *Persoon toevoegen* en **Zoek naam, team of rol**. Zoeken laat alleen de treffers zien en opent de groepen waarin ze staan; leegmaken zet alles terug. Niets gevonden: één zin met *Persoon toevoegen*.
   - De mensen staan **per rol ingeklapt**: *Trainers · Teamleiders · Coördinatoren · Technisch coördinatoren · Hoofd jeugd · Clubbeheerders · Ouders*, met het aantal. Wie twee rollen heeft, staat in beide groepen. Ouders staan er nu ook (met de namen van hun kinderen), zodat je een ouder snel een rol kunt geven.
   - **Signaleren:** één oranje regel *n teams zonder trainer of teamleider* (bij het pakket alleen trainer). Tik → per team *Persoon toevoegen* met het team en de rol al gekozen.
   - De vaste blokken (namen van rollen, rollen in gebruik, bouwen, profielen, taken per rol) blijven ingeklapt eronder.
2. **Seizoen** (clubbeheerder) en **Teams** (HO bij het pakket): de teams staan **per bouw ingeklapt**, zoals het werkgebied (Besluit 154), met in de kop het aantal en *n zonder trainer*. Bij meer dan 6 teams staat er **Zoek team of trainer**. Bij hooguit 6 teams of één bouw staat alles open.
3. Een groep die je opent of sluit, blijft zo zolang de app open is (zoals Besluit 165).

**Gemeten (demo, 390 px).** Rollen: het deel met mensen past op ongeveer één scherm (was 3,2). Seizoen: 3,5 → 2,3 schermen (de rest is vakanties en fasen, ongewijzigd).

**Niet gedaan.** Een vaste maat voor woorden per pagina als regel (beslispunt in het onderzoek, nog open). Groeperen per leeftijd (minder passend bij het werkgebied). Lijst en detail naast elkaar op de laptop (voorstel 3, later).

**Gegevens en rechten.** Niets nieuws: alleen de indeling van twee beheerpagina's. De regel *zonder trainer of teamleider* telt bestaande rollen. Geen migratie.

**Tests:** `tests/beheerlijsten.spec.js` (Rollen ingeklapt en kort, zoeken met treffer, niets gevonden en terugzetten, persoon openen; regel *teams zonder* met de rol al gekozen; Seizoen per bouw met *zonder trainer*, zoeken en team openen); `tests/app.spec.js` bijgewerkt (TC zoeken in Rollen).

---

## Besluit 169 — Plannen op de laptop: onderbouwing rechts, open (Spoor 3, maat M)
> Onderzoek en voorbeeld (1366 px): `docs/onderzoek/navigatie-technieken/voorstel.md`, voorstel C. Herziet deels Besluit 167.

**Waarom.** Op de laptop bleef de rechterkolom van Plannen leeg, terwijl de onderbouwing ingeklapt in de smalle middenkolom stond. Je plant op de laptop; daar hoort alles zonder tikken in beeld te staan.

**Wat.** Op een scherm vanaf 900 px staan de afspraak van de vorige training, **Waarom deze training** (Wat · Waar · Welke · Niveau, met het potlood) en de tijd (veldtijd − organisatie = oefentijd, de balk, de waarschuwing) rechts naast de training, open en onder elkaar. In de smalle kolom staan de koppen boven de tekst. In het midden staat alleen de training. Op de telefoon verandert niets (Besluit 167).

**Niet gedaan** (bewust, *niet te veel*): geen vaste kop, geen kloktijden, geen paneel van rechts, geen veldmodus. Regels, Rollen en Seizoen inklappen volgt bij stap 7 (Inrichten en Rollen).

**Gegevens.** Niets; alleen de plek op het scherm verandert.

**Tests:** `tests/plannen-rustiger.spec.js` (laptop: rechts, open; telefoon ongewijzigd); `tests/app.spec.js` en `tests/trainingskaart.spec.js` zoeken de tijd en de afspraak in de hele planning.

---

## Besluit 168 — Wedstrijden aanpassen en Mijn traject als tijdlijn (Spoor 3, maat M)
> **◐ Deels herzien door Besluit 184** (een wedstrijd naar een andere dag: afmeldingen, taken en vervoer vervallen en de ouders krijgen een bericht; afgelasten via Teams met bericht).
> Voorstel en voorbeelden op 390 px: `docs/onderzoek/tijdlijn-wedstrijden/voorstel.md` (akkoord op 1, 2 en 3, 5 november 2026). Vult Besluit 136 (wedstrijden) en Besluit 166 (*Alles over mijn begeleiding*) aan.

**Waarom.** Een geplakt programma verandert: de tegenstander of het eigen team verzet een wedstrijd. Aanpassen kon niet; je kon alleen toevoegen. En de trainer zag zijn begeleiding als losse lijsten, niet als één traject.

**Wat.**
1. **Wedstrijden aanpassen** (tabblad Teams → team; bij het pakket de HO, verder wie teams beheert):
   - Alle komende wedstrijden staan in het teamvenster (eerste 4, de rest onder *Toon alles*), ook afgelaste; elke regel is tikbaar. Een wedstrijd met een begeleidingsmoment staat erbij.
   - **Wedstrijd aanpassen:** tegenstander, datum, aftrap, thuis/uit, veld. **Afgelast** (en *Gaat toch door*). **Verwijderen** na bevestiging, maar niet zolang er een open begeleidingsmoment op staat (eerst afgelast of het moment verplaatsen; geen gegevensverlies).
   - Verandert de **datum of aftrap** van een wedstrijd met een open begeleidingsmoment, dan schuift het moment mee en krijgt de trainer **één bericht** (*Wedstrijd verplaatst*). Andere wijzigingen (veld, tegenstander) geven geen bericht.
2. **Opnieuw plakken werkt bij:** ClubComm vergelijkt per datum met wat er staat: *gelijk*, **gewijzigd** (tijd, tegenstander of thuis/uit, met *was …*) of **nieuw**. Eén knop (*1 nieuw toevoegen · 1 wijzigen*); een wijziging gaat via dezelfde weg als het venster (moment mee, één bericht). Een wedstrijd die niet meer in het programma staat, haalt ClubComm **niet** vanzelf weg.
3. **Mijn traject als tijdlijn** (trainer, *Mijn ontwikkeling*): van oud naar nieuw *Kennismaking* → begeleidingsmomenten (dezelfde regel en tik als eerder: verslag, vragenlijst) → trainingen met **feedback** van de begeleider (de tekst erbij) → het volgende moment (*nu*) → *Afronden* (als het traject loopt). Na 6 afgeronde stappen klappen de oudste in onder *Eerder*. De bol is extra; de tekst zegt wat klaar is.

**Niet gedaan.** Wedstrijden vanzelf weghalen die niet meer in het programma staan. Een bericht bij elke wijziging (alleen bij een verplaatst begeleidingsmoment). Een regel *Moment verplaatsen* bij een afgelaste wedstrijd (voorgesteld, nog niet besloten).

**Herstel (19-11).** Bij een andere aftrap (venster of opnieuw plakken) schuift **Verzamelen** even ver mee; is er nog geen verzameltijd of wisselt thuis/uit, dan geldt de clubregel (Besluit 110). Een nieuwe wedstrijd (knop *Wedstrijd* of plakken) krijgt de verzameltijd van de club, en thuis het eigen sportpark als adres. Aanleiding: AGB 21-11, aftrap naar 10:30, verzamelen bleef 11:30. Test in `tests/wedstrijden-tijdlijn.spec.js`.

**Gegevens en rechten.** Bestaande velden van de wedstrijd (`datum`, `tijd`, `eind`, `tegen`, `thuis`, `veld`, `afgelast`) en de datum van een gekoppeld moment; een bericht aan de trainer zoals bij de kennismaking. Wie wedstrijden mag toevoegen, mag ze aanpassen. De tijdlijn toont alleen wat de trainer al zag. Geen migratie.

**Tests:** `tests/wedstrijden-tijdlijn.spec.js` (aanpassen met moment en bericht, opgeslagen in de nep-database, alleen veld = geen bericht, verwijderen geweigerd met moment, afgelast heen en terug, verwijderen na bevestigen; opnieuw plakken gelijk/gewijzigd/nieuw; tijdlijn met 5 stappen in volgorde).

---

## Besluit 167 — Plannen minder dubbel (Spoor 3, maat M)
> Analyse, voorstel 1 en voorbeeld op 390 px: `docs/onderzoek/training-tabbladen/voorstel.md` (akkoord op punt 1 t/m 6). Herziet deels Besluit 142 (tijd), 144 (trainingskaart) en 165 (dezelfde lijn als Week).

**Waarom.** Plannen had op de telefoon 372 woorden en was 4,3 schermen lang. A en B stonden er 4 keer, het leerniveau 3 keer en minuten op 5 manieren. *gemaakt voor 8–12 spelers* en het label *aantal* stonden op elke regel waar de vorm niet past.

**Wat.**
1. De afspraak van de vorige training staat los bovenaan, zoals in Week.
2. Wat · Waar · Welke · Niveau staan ingeklapt onder **Waarom deze training · voetbalprobleem** (of dagthema). Het potlood om aan te passen staat erin.
3. De tijd staat in één regel (*✓ 68 van 68 min ingepland*, of *nog x min vrij*). Een tik opent de balk en de organisatie. Bij te veel minuten staat de regel vanzelf open, met de waarschuwing.
4. Passen vormen niet bij het aantal spelers, dan zegt één regel bovenaan hoeveel en waarvoor ze gemaakt zijn (*3 vormen zijn gemaakt voor 8–12 spelers; er worden er 4 verwacht*). Per plek staat alleen **past niet**. Wat de trainer voor dit aantal schreef (Besluit 131), blijft op de regel staan.
5. *x van y plekken ingevuld* is weg; de lijst laat het zelf zien.
6. Op de telefoon staat de Vormenbank onder de training ingeklapt (*Vormenbank · n vormen · zoeken*). Op de laptop blijft het een kolom.

Een uitklapper die je opent of sluit, blijft zo zolang de app open is (zoals Besluit 165).

**Gemeten** (telefoon, voorbeeld): van 372 naar 219 woorden, van 4,3 naar 2,7 schermen.

**Gegevens.** Niets. Alleen de weergave verandert.

**Tests:** `tests/plannen-rustiger.spec.js` (telefoon en laptop); `tests/app.spec.js` en `tests/trainingskaart.spec.js` openen eerst de uitklapper.

---

## Besluit 166 — De Home van de begeleider (actie eerst) en van de trainer (mijn volgende stap) (Spoor 3, maat M)
> Voorstel met metingen en voorbeelden op 390 px: `docs/onderzoek/dashboards/README.md` (akkoord op HO-A en trainer-A, 5 november 2026). Herziet deels Besluit 146 (Home van de begeleider) en Besluit 100 (Home van de trainer in het pakket).

**Waarom.** De Home van de HO was een rooster: 37 tikbare dingen, 2,4 schermen, en wat de HO moest doen stond er niet tussen. Een training van een trainer bekijken kostte 4 tikken, en je moest zelf weten dat er iets nieuws was. De trainer zag zijn traject, maar niet zijn volgende training of de feedback van zijn begeleider.

**Wat (voor elke club met het pakket *Trainers begeleiden*).**
1. **Begeleider (HO en TC), Home** in deze volgorde, op één scherm:
   - *Vandaag* (observeren, zoals het was).
   - **Actie nodig** (altijd zichtbaar, Besluit 50): de begeleidingsmomenten van de komende 7 dagen; **Training van … bekijken** voor een uitgewerkte training van een trainer met een traject dit seizoen, alleen als de club meekijken aan heeft (Besluit 159), zolang er geen feedback op is en tot 7 dagen na de datum (hoogstens 3, daarna één regel *Nog n trainingen*); **n trainers zonder kennismaking** opent eerst een venster met de namen en pas daarna *Uitnodigen*. Een regel verdwijnt zodra hij gedaan is; er is geen *Gezien*-knop (Besluit 34).
   - **Mijn trajecten**: één regel per trainer in traject, op volgorde van het volgende moment: *1 van 2 · volgend: vr 13 nov*, een balk (het getal staat er altijd bij), label *plannen* als er nog een moment moet komen. Tik = het dossier.
   - **Deze week**: één regel (*n wedstrijden · n trainingen · n thuis*, de komende 7 dagen) met **Week**. Daarachter de week van Besluit 146, ongewijzigd (dagknoppen, bouw, filters, *Begeleiden*).
2. **Trainer in het pakket, Home**:
   - **Actie nodig** (zoals het was).
   - **Mijn volgende training** (met de module Training): datum, tijd en team, *nog leeg* of thema en aantal onderdelen, en de zin *je begeleider kan meekijken* als dat zo is. Knoppen **Training maken** (of **Training openen**) en **Nieuwe oefenvorm**.
   - **Van je begeleider**: de laatste feedback op een training, **14 dagen** op Home; daarna staat hij alleen nog bij die training.
   - **Mijn traject**: *1 van 2 momenten · volgend*, balk en leerdoel, en **Alles over mijn begeleiding** (momenten, reflecties, kennismaking). De kennismaking staat dus niet meer op Home.

**Tikken (gemeten in de demo).** Training van een trainer bekijken 4 → 1. Dossier van een trainer in traject 3 → 1. Een bezoek kiezen 2 → 3 (één tik meer, bewust: de week is een keuzelijst, geen taak). Trainer: volgende training maken 2–3 → 1, feedback lezen 2–3 → 0.

**Niet gedaan.** Een kaart per trainer op Home (voorstel B: groeit mee met het aantal trajecten). De tijdlijn van het traject op de Home van de trainer (voorstel B); die kan later het scherm achter *Alles over mijn begeleiding* worden. Percentages of ranglijsten van trainers (Besluit 28, 29, 62).

**Spoor 2 (Swift).** De indeling is voor elke club. Wat bij Swift eigen is (het aantal momenten per traject, de woorden van leerdoel en ontwikkelpunt, de bouwen), zijn instellingen en inhoud, geen code.

**Gegevens en rechten.** Niets nieuws: trajecten, momenten, trainingen (scope `trainerplan`, alleen als meekijken aan staat), feedback (`trainerdossier`). Geen migratie. De begeleider ziet op Home alleen trainers in zijn werkgebied (`CC.inWerkgebied`, zoals de database, Besluit 154).

**Tests:** `tests/startscherm.spec.js` (HO: actie, feedback laat de regel verdwijnen, kennismaking via venster, Week, dossier in 1 tik, meekijken uit; trainer: training maken, feedback 14 dagen, Alles); `tests/ho-week.spec.js` en `tests/app.spec.js` bijgewerkt (de week via **Week**).

---

## Besluit 165 — Week rustiger, oefenvorm sneller invullen, overnemen uit de tekening (Spoor 3, maat M)
> Voorstel en voorbeelden op 390 px: `docs/onderzoek/planning-week-vorm/voorstel.md` (akkoord op A, D en E; B tijdsjabloon wacht op inhoud uit Spoor 1). Herziet deels Besluit 142 (tijd in Week), 144 (trainingskaart in Week) en 164 (hulpvragen).

**Waarom.** In Week stond te veel: de geplande minuten, de tijdsbalk en de hele onderbouwing vóór de vormen. Op het veld heb je de afspraak en de vormen nodig. Bewerken was een lange rij velden met onder elk vak een extra regel uitleg. De tekening weet al hoeveel spelers er staan; dat hoefde je niet nog eens te typen.

**Wat.**
1. **Week.** Geen *· 75 min gepland* in de kop en geen tijdsbalk. Is er te veel ingepland, dan staat alleen de waarschuwing er (*ClubComm signaleert*); de tijd blijft in Plannen (Besluit 142). De afspraak van de vorige training staat bovenaan, vóór de vormen. *Wat · Waar · Welke · Niveau* staan ingeklapt onder de training: **Waarom deze training** met een samenvatting (A, B en leerniveau). De minuten per plek en *Klopt zoals gepland* (Besluit 141) blijven.
2. **Bewerken.** Spelers, keepers, minuten en afmeting staan samen onder **Opzet**, ingeklapt met een samenvatting (open bij een nieuwe vorm). De hulpvraag staat in het lege vak. *Makkelijker, moeilijker en varianten* en *Bij andere groepsgroottes* zijn ingeklapt met het aantal in de kop. Een uitklapper die je opent of sluit, blijft zo zolang de app open is.
3. **Uit je tekening.** Staan er minstens twee veldspelers in de tekening, dan toont ClubComm wat erin staat (*6 spelers: 4 oranje, 2 roze → 4 tegen 2 · 1 keeper · materiaal*) met **Overnemen** en **Niet nu**. Overnemen vult alleen lege velden: spelers van–tot, keepers en de aantallen per groepje (grootste kleur = aanval, tweede = verdediging, de rest neutraal; daaruit volgt de weerstand, Besluit 131). De trainer wordt niet meegeteld. Afmeting komt niet uit de tekening (die kent geen meters).

**Niet gedaan.** Geen instelling per trainer om minuten te verbergen (een keuze die niemand terugvindt). Het tijdsjabloon *zonder en met weerstand* (voorstel B) volgt pas als de inhoud in Spoor 1 vastligt.

**Gegevens.** Geen nieuw veld en geen migratie. *Overnemen* schrijft bestaande velden van de eigen vorm (`spelersMin/Max`, `keepersMin/Max`, `aantal`). *Niet nu* en open of dicht onthoudt alleen de app zolang hij open is.

**Tests:** `tests/week-vorm.spec.js` (telefoon en laptop); `tests/app.spec.js` bijgewerkt (waarschuwing en onderbouwing in Week).

---

## Besluit 164 — Oefenvorm invoeren: organisatie, spelverloop en spelregels apart, kenmerken ingeklapt, schakelvorm als kenmerk (Spoor 3, maat M)
> Voorstel en voorbeelden op 390 px: `docs/onderzoek/oefenvorm-velden/voorstel.md`. Vult Besluit 131 aan (schakelvorm is een kenmerk, geen type) en herziet een deel van Besluit 132 (de secties van de vormkaart). Neemt punt 4 van het voorstel *Lijn en vaktaal* over (classificatie inklappen).

**Waarom.** Eén tekstvak *Organisatie en spelregels* mengde drie dingen: hoe het klaarstaat, hoe een actie loopt en wat de regels zijn. Een beginnende trainer weet dan niet wat erin hoort; een ervaren trainer kan het niet terugvinden. De classificatie stond midden in het formulier en voelde verplicht.

**Wat.**
1. **Basis** (altijd open, in deze volgorde): naam · tekening · spelers, minuten en keepers · afmeting · doel (één zin) · **Organisatie** (*hoe staat het klaar*) · **Spelverloop** (*hoe begint, loopt en eindigt een actie*) · **Spelregels** (*wat mag, moet of mag niet; wanneer is het een punt*) · coachpunten. Elk veld heeft één korte hulpvraag.
2. **Kenmerken** (vormtype, aantallen, speelrichting, schakelen, leerdoel, fase …) staan ingeklapt met een samenvatting in de kop (*★ leerdoel · type · schakelvorm · speelrichting*, of *mag leeg*). Ze staan **open** zolang de club leerdoelen heeft en de vorm nog geen hoofdleerdoel: dat bepaalt de minuten in Lijn. **Eigen notities** (*wat ik anders doe*, eigen woorden) staan ingeklapt.
3. **Schakelvorm (optie B).** Het kenmerk heet *Schakelen (schakelvorm)* en krijgt de keuze **wisselende rollen of richtingen** naast aanval → verdediging, verdediging → aanval en beide. Elke keuze behalve *geen* maakt de vorm een **schakelvorm**: dat woord staat in de soortregel van de kaart en de print en wordt gevonden met zoeken. Speelrichting krijgt **meer** (meer dan twee richtingen). Geen nieuw vormtype (Besluit 131 blijft).
4. **Bestaande tekst wordt nooit vanzelf gesplitst.** Zolang spelverloop en spelregels leeg zijn, heet het blok op kaart en print nog *Organisatie en spelregels*. Heeft het organisatieveld meer dan 3 regels, dan staat eronder: *"Staan hierboven ook het spelverloop of spelregels? Zet ze zelf in de velden hieronder. ClubComm verplaatst niets vanzelf."*
5. Varianten heten *Makkelijker, moeilijker en varianten*.

**Gegevens.** Twee nieuwe tekstvelden in de vorm (`verloop`, `regels`), in dezelfde rij als de rest van de vorm (`S.vormen`, scope eigen). Geen migratie, geen nieuwe rechten, geen persoonsgegevens. Een vorm openen verandert niets aan zijn gegevens.

**Spoor.** Dit is algemene software (Spoor 3). Er staat geen DCG-begrip in de code; de leerdoelen komen uit het clubprofiel, en een club zonder profiel ziet kenmerken ingeklapt.

**Tests:** `tests/oefenvorm-velden.spec.js` (390 en 1366 px).

---

## Besluit 163 — Plannen: een vorm weghalen zonder de plek kwijt te raken (Spoor 3, maat M)
> Vult Besluit 145 aan (verplaatsen) en voert regel 10 van Besluit 149 uit (*Ongedaan maken* bij verwijderen).

*Besloten 5 november 2026, na het voorstel `docs/onderzoek/plek-weghalen/voorstel.md` (branch `onderzoek/plek-weghalen`, voorbeelden op 390 px) en het akkoord van de initiatiefnemer. Aanleiding: bij DCG haalde de trainer per ongeluk de vorm op A1 weg. *Weghalen* haalde de hele plek A1 weg, zonder *Ongedaan maken*. Een vorm die daarna werd toegevoegd, kwam zonder plek onder *"Opbouw"*, en A1 was niet meer terug te zetten.*
- **Vorm op een plek** (Start, A1, A2, B1, B2, Partij): de knop heet **Vorm uit A1 halen**.
  - Alleen de vorm gaat eruit, met wat er bij *Verplaatsen* meegaat (`MEE`): variant, leerniveau, fase, echte minuten, notitie en de vastlegging (Besluit 147).
  - De plek blijft staan, met code, naam en geplande minuten.
  - Onder de knop staat één zin uitleg.
- **Lege plek** (via de kiezer → *Minuten en leerniveau van A1*): **Plek A1 verwijderen**. Start blijft *niet verplicht* (Besluit 145).
- **Vorm zonder plek** in een training met plekken: bovenaan het venster staat **"Deze vorm heeft geen plek. Zet hem op"**. Je kiest uit:
  - de plekken die volgens het sjabloon van de training (`sjabloon`) **ontbreken**: de vorm komt op de plaats uit het sjabloon, een spacing hoort bij de plek ervoor;
  - de **lege** plekken: de vorm gaat erheen, en de regel zonder plek verdwijnt.

  Minuten, variant, leerniveau en notitie gaan mee.
- **Ongedaan maken bij elke manier van weghalen** (ook bij een spacing en bij een training zonder plekcodes, zoals bij Swift; daar blijft *Weghalen*). De melding blijft 8 seconden staan. *Ongedaan maken* werkt alleen als de opbouw van die training intussen niet is veranderd; anders verschijnt *"Niet ongedaan gemaakt: de training is intussen veranderd"*.
- **Gegevens:** geen nieuw veld, geen migratie. Alleen de bestaande velden van de regels binnen dezelfde training. De Vormenbank, andere trainingen, evaluaties, Week en Lijn veranderen niet.
- **Niet gekozen:** een extra vraag *"Weet je het zeker?"*. *Ongedaan maken* is sneller en past bij Besluit 149.
- **Tests:** `tests/plek-weghalen.spec.js` (390 en 1366 px).

---

## Besluit 162 — Tekentool: hoedjes kleiner dan spelers (Spoor 3, maat M)
*Besloten 5 november 2026: de initiatiefnemer koos voorbeeld A (een hoedje ongeveer 70% van een speler), na een vergelijking op laptop en telefoon (nu · A 70% · B de helft). Alleen hoe een hoedje getekend wordt; geen gegevens, database of rechten.*
- **Probleem:** een hoedje was op het veld even breed als een speler (laptop 28 tegen 30 px, telefoon 13 tegen 13,5 px). Bij het bouwen werden de spelers een kwart kleiner gemaakt; de hoedjes niet. Daardoor leek een hoedje even belangrijk als een speler en oogde het veld vol.
- **Wat:** een hoedje op het veld is nu ongeveer **70%** van een speler: schaal 0,6 in plaats van 0,85 (20 tegen 25 breed in de tekening; op de laptop ± 20 px, op de telefoon staand ± 9 px). Geldt voor alle kleuren, ook de hoedjes van *Vak met hoedjes*, en overal waar een tekening staat (tekentool, Vormenbank, training, printen).
- **Blijft:** de plek van elk hoedje (bestaande tekeningen krijgen vanzelf de nieuwe maat, er verschuift niets), het knopje in het menu, de kleuren en het aantikken: met *Kies* kiest een tik naast een hoedje het hoedje (tikvlak 44 px, Besluit 160).
- **Niet gekozen:** B (ongeveer de helft, ± 7 px op de telefoon): dichter bij de echte verhouding, maar op de telefoon bijna een stip.
- Tests: `tests/tekentool-hoedjes.spec.js` (verhouding hoedje/speler, alle kleuren, aantikken met *Kies* op de telefoon).

---

## Besluit 161 — Trainerspilot: trainers tekenen zelf oefenvormen; de clubbibliotheek is voorlopig niet in gebruik (Spoor 3, maat S)
> Herziet Besluit 134 deels (clubbank: geen bouwprioriteit; publiceren alleen met toestemming en via de HJO).
*Besloten 5 november 2026 door de initiatiefnemer (HJO). Alleen een afbakening: er verandert niets aan de app, de database of de rechten. Onderzoek: `docs/onderzoek/trainerspilot/README.md`.*
- **Wat trainers nu doen:** zelfstandig oefenvormen **tekenen en bewaren** in hun Vormenbank. Hoe je daarmee een training ontwerpt, legt de HJO uit op een trainersbijeenkomst.
- **Geen verplichtingen:** trainingen hoeven niet volledig digitaal te worden uitgewerkt, en een trainer hoeft zijn oefenvormen niet met collega's te delen.
- **Clubbibliotheek:** niet in gebruik en geen automatische publicatie. Een persoonlijke oefenvorm wordt nooit clubbreed gepubliceerd zonder bewuste toestemming van de trainer of een passende deelafspraak. **De HJO bepaalt** later welke oefenvormen geschikt zijn voor de clubbibliotheek. Uitbreiden van de clubbibliotheek krijgt voorlopig **geen bouwprioriteit**.
- **Wat al geldt, blijft:** meekijken door de eigen begeleider (Besluit 159) is geen publicatie; het staat per club aan of uit en de trainer ziet het.
- **Tekentool klaar voor de bijeenkomst:** de vijf punten (spelers en nummers, materiaal, verplaatsen en verwijderen, bewaren en opnieuw openen, telefoon en laptop) zijn getest (`tests/trainerspilot.spec.js`). De vier aandachtspunten op de telefoon vangen we op met de snelstart (Kort-blok van de functiekaart `docs/handleiding/tekentool.md`, als PDF `docs/presentaties/pdf/ClubComm-snelstart-tekenen.pdf`), niet met nieuwe functies.

---

## Besluit 160 — Tekentool: een onzichtbaar tikvlak van 44 px rond elk object (Spoor 3, maat M)
*Besloten 5 november 2026: de initiatiefnemer koos advies A uit `docs/onderzoek/tekentool/tikvlak.md`, met de adviezen (alleen met *Kies*; op alle schermen; inzoomen eventueel later apart).*
- **Probleem (gemeten):** een speler is op de telefoon 9–16 px; een vingertik raakte maar in 15–40% van de keren de bedoelde speler (norm: tikvlak 44 pt, `docs/app-controle.md`). Mis je, dan begon er een selectievak of koos je een buurspeler.
- **Wat:** met *Kies* (geen gereedschap aan) kiest een tik die niet precies op een object valt het **dichtstbijzijnde object binnen 22 schermpunten** (samen een cirkel van 44 px). Dat geldt voor spelers, hoedjes, schijfjes, ballen, doelen, kaatsborden, nummers en tekst. Pijlen, lijnen en vakken hadden al een brede rand (Besluit 126) en blijven zoals ze zijn. Kiezen, slepen en Shift+klik werken met het tikvlak zoals met een directe tik.
- **Blijft:** met een gereedschap aan zet een tik naast een speler gewoon iets neer. Een selectievak begint op een lege plek die meer dan 22 px van een object ligt.
- **Gemeten met echte tikken** (spreiding 7 px, 16 spelers, 11×11 en Half veld op 390 en 360 px): 97–98% raak; er kwam niets bij en er verschoof niets.
- Geen gegevens; de tekening en opgeslagen tekeningen veranderen niet. Tests: `tests/tekentool-tikvlak.spec.js` (op de oude code falen er drie van de vier; de vierde controleert dat het met een gereedschap aan gelijk blijft).

---

## Besluit 159 — Meekijken met trainingen in de app: alleen lezen, feedback per training, schakelaar bij Regels (Spoor 3, maat L)
> Vult Besluit 134 aan (meekijken gebouwd) en gebruikt Besluit 154 (werkgebied).
*Besloten 4 november 2026: "Akkoord 1 en 2, alleen tekeningen in een training". Aanleiding: bij AVV Swift vroeg een trainer of zijn HO zijn tekening kon nakijken; dat kon niet, want trainingen en vormen stonden als 'eigen'. Database: migratie 033, 032 en 034 toegepast in productie op 4-11 (rechtentest 56/56).*
- **Opslag:** een training (niet de weekplannen) en de oefenvormen die in een training staan krijgen scope `trainerplan`; alle andere vormen blijven `eigen` (privé). Bestaande trainingen zet de app van de trainer zelf één keer om zodra hij inlogt (alleen zijn eigen rijen, nooit die van een ander); alleen de trainer schrijft.
- **Wie leest:** de trainer zelf, en een HO of TC van zijn bouw (Besluit 154) als de club meekijken aanzet én de trainer dit seizoen een traject heeft (gehad). In de database afgedwongen (032, 034); de app toont hetzelfde.
- **Begeleider:** in het dossier van de trainer het blok *Trainingen* (nieuwste eerst, max. 12): datum, thema, minuten, oefenvormen. Tik = de hele training met per oefenvorm de **tekening**, organisatie en coachpunten. Alleen lezen. Staat meekijken uit of is er geen traject, dan staat er waarom.
- **Feedback:** onder de training *Jouw feedback aan …* → *Feedback sturen*. Bewaard bij het dossier (`trainingFeedback`, scope `trainerdossier`: de begeleider schrijft, de trainer leest) en de trainer krijgt een bericht.
- **Trainer:** bij zijn training het blok *Feedback van je begeleider*, en eerlijk de regel *"Je begeleider kan deze training lezen (de club heeft meekijken aangezet). Alleen jij kunt hem wijzigen."*
- **Regels → Meekijken** (clubbeheerder): één vinkje, standaard uit. Voor Swift zet de clubbeheerder het zelf aan.
- **Niet:** losse tekeningen die in geen training staan (blijven privé; delen kan later via de clubbank, Besluit 134); de begeleider wijzigt nooit een training.
## Besluit 158 — Tekentool: Kopie en Weg in het paneel Spelers; kleurrondjes met een tikvlak van 44 px; de tip wijkt voor het paneel (Spoor 3, maat M)
*Besloten 4 november 2026: de initiatiefnemer vroeg de twee verbeteringen te bouwen die na Besluit 157 werden voorgesteld, en koos daarna advies B uit `docs/onderzoek/tekentool/balk-paneel.md` (met de adviezen: kleur wijzigen blijft zoals het is; *Kopie* en *Weg* met een pictogram).*
- **Kopie en Weg in het paneel (telefoon staand):** kies je een speler terwijl het paneel *Spelers* open is, dan toont de kop *Speler 6 · Kopie · Weg · ×* (ook *Keeper* of *Trainer*). De balk onder het veld (*Dupliceren · kleuren · Verwijderen*) lag daar achter het paneel en is weg zolang het paneel open is. *Weg* = *Verwijderen* (ongedaan te maken), *Kopie* = *Dupliceren*; de schermlezer noemt die namen. Het veld krimpt mee als het paneel hoger wordt (was: de onderste 48 px achter het paneel). Kleur wijzigen: paneel dicht, dan de balk onder het veld (zoals nu). Laptop en gekanteld: zoals het was.
- **Kleur wijzigen:** elk kleurrondje in de balk onder het veld is nu een knop van 44 × 44 px (norm `docs/app-controle.md`); het rondje zelf blijft ± 28 px. De schermlezer noemt *Kleur rood* enzovoort, en welke kleur aan staat. Was 26 × 26 px, op laptop en telefoon.
- **Tip op de telefoon:** zolang het paneel *Spelers* open is, neemt de tip *"tekenen gaat sneller op een laptop"* geen ruimte in; zo ligt het hele veld boven het paneel, ook de eerste keer. Gaat het paneel dicht, dan komt de tip terug tot je hem wegtikt (Besluit 156).
- Geen gegevens; opgeslagen tekeningen ongewijzigd. Tests: `tests/tekentool-tip-kleuren.spec.js` (4).

---

## Besluit 157 — Tekentool: een eigen indeling voor de gekantelde telefoon (Spoor 3, maat M)
> Herziet Besluit 156 deels (gekanteld ligt het paneel *Spelers* rechts, niet onderaan).
*Besloten 4 november 2026: de initiatiefnemer koos advies A uit `docs/onderzoek/tekentool/gekanteld.md`, met de adviezen bij de keuzes (grens lager dan 500 px; een tablet en een Pro Max gekanteld houden hun huidige indeling).*
- **Probleem (gemeten):** met een gekantelde telefoon was maar 13–32% van het veld zichtbaar en kon je niet scrollen naar de rest; met het paneel *Spelers* open 0%. Bovenaan stonden de bovenbalk, de tip, de rail als rij en de hulptekst onder elkaar, samen ± 75% van de hoogte.
- **Wanneer:** smaller dan 900 px, breder dan hoog en lager dan 500 px. Een tablet en een grote telefoon die gekanteld breder is dan 900 px (zoals een Pro Max) houden de laptopindeling; daar past het veld al.
- **Indeling:** de rail staat links (zoals op de laptop). De bovenbalk staat op één regel (*Annuleren · Veld · Opstelling · ⚙ · ↶ ↷ · Opslaan*). De tip en de hulptekst vallen weg. Het veld past in de hoogte die over is. Het paneel *Spelers* ligt rechts naast het veld, onder de bovenbalk (hoogstens 330 px breed, en het scrollt). De andere menu's openen naast de rail.
- **Gemeten:** 100% van het veld zichtbaar op 667 × 375, 780 × 360 en 844 × 390, met en zonder paneel. Spelers zijn gekanteld ± 12–14 px (staand ± 9 px).
- **Draaien** met het paneel open: het veld en het paneel gaan vanzelf naar hun nieuwe plek.
- Staand (Besluit 156), tablet en laptop blijven gelijk. Geen gegevens; opgeslagen tekeningen ongewijzigd.
- Tests: `tests/tekentool-gekanteld.spec.js` (op de oude code falen ze alle drie).

---

## Besluit 156 — Tekentool: paneel Spelers met één team tegelijk, oranje en roze, en het veld zichtbaar op de telefoon (Spoor 3, maat M)
> **◐ Deels herzien door Besluit 157:** met de telefoon gekanteld ligt het paneel rechts naast het veld, niet onderaan.
> Herziet de Besluiten 124, 125 en 126 deels.
*Besloten 4 november 2026: de initiatiefnemer koos A + A+ uit `docs/onderzoek/tekentool/spelers-mobiel.md` en vroeg er roze en oranje als team bij; voorbeeld op 390 px en laptop in §6 van dat document. Keuzes: op de laptop hetzelfde paneel; alleen rondje en driehoek (geen vierkant, op verzoek van de initiatiefnemer).*
- **Probleem (gemeten):** op elke telefoon bedekte het menu *Spelers* het hele veld; op 360 px en gekanteld waren de knoppen van de tegenstander niet te bereiken (het menu was langer dan het scherm). De tip *"tekenen gaat sneller op een laptop"* kwam bij elke tekening terug.
- **Paneel *Spelers*** (laptop en telefoon gelijk):
  - **Zes teams:** *Eigen team* (rood), *Tegenstander* (geel), lichtblauw en blauw, en **nieuw oranje en roze**. De knoppen tonen kleur en vorm; er staat één team tegelijk open. Het team volgt de gekozen speler, anders het laatst gekozen team.
  - **Vorm per team:** rondje of driehoek, per tekening bewaard (`vormen`, zoals in Besluit 125). Standaard is oranje een rondje en roze een driehoek. Een vierkant is er bewust niet.
  - **Nummers 1–11, *Zonder nummer* en *Ander nummer…*** voor het gekozen team, dus nu voor **elk** team. De regels van Besluit 148 gelden voor alle teams. Alleen *Tegenstander* staat gespiegeld; de andere teams gebruiken de plekken van het eigen team.
  - ***＋ Losse speler*** (in het gekozen team; daarna tik je op het veld, zoals in Besluit 152), **Trainer** en **Keeper**.
- **Telefoon (A):** het paneel ligt vast onderaan (hoogstens 62% van het scherm, en het scrollt als dat nodig is). Het veld schuift erboven; de hulptekst boven het veld verdwijnt zolang het paneel open is. Gemeten: op 390 px is het veld volledig zichtbaar, op 360 px ongeveer 70% (was 0%); elke knop is bereikbaar, ook gekanteld.
- **Telefoon (A+):** de bovenbalk staat in twee regels (*Annuleren · ↶ ↷ · Opslaan* en *Veld · Opstelling · ⚙*); de schermlezer noemt de pijlen nog steeds *Ongedaan maken* en *Opnieuw*. Een weggetikte tip blijft op dat toestel weg.
- **Oranje en roze:** `#FFA000` en `#F06292` met donkere cijfers (contrast ± 10 : 1 en ± 6,5 : 1); bewust een andere tint dan de oranje en roze hoedjes. Ze tellen op het materiaalbriefje mee als hesjes. Ze zijn ook te kiezen bij *kleur wijzigen* van een gekozen speler, met de sneltoetsen 5 en 6.
- **Bestaande tekeningen:** ongewijzigd; geen migratie.
- **Niet in dit besluit:** gekanteld staat het veld zelfs zonder menu grotendeels onder de rand (prioriteit 6); spelers zijn op de telefoon ± 9 px (zoomen of een minimummaat); een team met nummers dat geen *Tegenstander* is (bijv. oranje) gebruikt de plekken van het eigen team, zodat oranje 1 op de plek van de eigen keeper komt.
- Tests: `tests/tekentool-paneel.spec.js`, plus de aangepaste tests in `tests/tekentool-nummering.spec.js` en `tests/app.spec.js`.

---

## Besluit 155 — Korte evaluatie en labels uit het profiel (Spoor 3, maat M)
*Besloten 4 november 2026, na het voorstel `docs/onderzoek/stap3-labels/voorstel.md` (branch `onderzoek/stap3-labels`, voorbeelden op 390 px) en het akkoord van de initiatiefnemer. De begrippen komen uit de begrippenlijst v2.1 van Spoor 1 (*akkoord als uitgangspunt*, 04-11); de functie geldt voor elke club. Herziet Besluit 133 en 144 deels.*
- **Korte evaluatie uit het profiel:** het profiel kan in `evaluatie.kort` zeggen welke vragen na de training open staan, en in welke volgorde. De rest staat onder *Verdiepende analyse*. De transfervraag (*Toepassing*) blijft één blok bij de partij en staat op haar plek in die volgorde; ze komt niet nog eens onder Verdiepende analyse.
  - **DCG (profiel v4):** *Probleem vaak genoeg ontstaan?* · *Gewenst gedrag zichtbaar?* · *Toepassing* · *Volgende training*. *Weerstand* gaat naar Verdiepende analyse.
  - **Zonder `kort`** (andere clubs, Swift): alles precies zoals voorheen (Toepassing, probleem, gedrag, weerstand).
- **Oude gegevens:** antwoorden worden bewaard als code en keuze, niet als tekst. De vraagteksten veranderen niet, dus oude antwoorden houden hun betekenis. Een al beantwoorde vraag die niet meer open staat, blijft zichtbaar: Verdiepende analyse klapt dan vanzelf open met het aantal.
- **Woorden:** *Accenten in gekozen vormen* heet **Handelingen in gekozen vormen** (trainingskaart en Toepassing). Het woord *accent* is voor het trainingsaccent per plek (later).
- **DCG-profiel v4** (`supabase/profielen/dcg.json`): `vh-vrijmaken-uit-de-dekkingsschaduw` heet **Loskomen uit de dekkingsschaduw**; `vh-vertragen` heet **Afremmen** (de handeling; *vertragen* is het beoogde effect). De codes blijven, dus vormen, filters en vastgelegd gereedschap (Besluit 147) veranderen niet.
- **Database:** het profiel in Supabase gaat pas naar v4 na een **apart akkoord**, met `supabase/scripts/2026-11-04_dcg_profiel_v4.sql.voorstel` (alleen als het profiel nog exact v3 is) en de reservekopie `supabase/backups/2026-11-04_dcg_profiel_v3.json`. Terugdraaien: `…_v4_terug.sql.voorstel`. Beide lokaal getest (6 van 6). Tot die stap ziet DCG alleen *Handelingen in gekozen vormen*; de labels en de korte evaluatie komen met het profiel. **Uitgevoerd op 4-11-2026** (na akkoord): `supabase/scripts/2026-11-04_dcg_profiel_v4_uitgevoerd.sql`, een gerichte variant met hetzelfde resultaat (controlesom gelijk aan `dcg.json`).
- **Niet in dit besluit:** de naam *voetbalprobleemcategorie* in de app en de omschakelcodes op *vervallen* (technische punten T3, later).
- **Tests:** `tests/korte-evaluatie.spec.js` (390 px).

---

## Besluit 154 — Begeleider ziet alleen trainers in zijn werkgebied, ook in de database (Spoor 3, maat L)
> Vult Besluit 100 aan (werkgebied) en raakt Besluit 134 (meekijken, voorstel 032) en 143 (migratie 033).
*Besloten 4 november 2026: de initiatiefnemer koos richting A uit `docs/onderzoek/hjo-werkgebied-rechten/voorstel.md`. Aanleiding: bij de controle van het benchmarkrapport bleek dat het werkgebied (Besluit 100) in de app geldt, maar in de database alleen bij de notities. Dit besluit legt de regel vast; de databasewijziging zelf is nog niet gebouwd of toegepast.*
- **De regel.** Een HO of TC leest en schrijft de gegevens van een trainer alleen als zijn werkgebied **leeg** is (de hele club) of een **bouw deelt** met een team waar die persoon **trainer** is. Dit geldt voor kennismaking en eigen reflectie (`trainerzelf`), dossier, traject en begeleidingsmomenten (`trainerdossier`) en straks de trainingen bij meekijken (`trainerplan`, voorstel 032). De notities (`hoprive`) werkten al zo.
- **De bouw wordt in de database berekend** uit het team van de trainer (de leeftijd in de categorie of teamcode) en de bouwen van de club, net als `CC.bouwVan` in de app. Niets wordt bij de rij opgeslagen; na een teamwissel of een andere indeling van de bouwen volgt de zichtbaarheid vanzelf.
- **Het werkgebied ís de toewijzing.** Geen aparte toewijzing per begeleider (`traject.door`) en geen extra regel voor de oude begeleider na een teamwissel: HO en TC van dezelfde bouw werken samen en kunnen elkaar vervangen (Besluit 98, 100).
- **Randgevallen:** trainer van teams in twee bouwen → beide werkgebieden; trainer zonder team of zonder leeftijd in de teamnaam → *Overig*, alleen een begeleider van de hele club; de trainer ziet altijd zijn eigen gegevens.
- **`admin` telt hier niet meer.** De rol `hjo` geeft via `admin` geen toegang tot deze trainersgegevens buiten het werkgebied; de clubbeheerder zonder begeleidersrol ziet ze niet (zoals met 033).
- **Privacy:** het gaat om gegevens over volwassen vrijwilligers (kennismaking, reflectie, observaties, ontwikkelpunt), geen spelersgegevens. Na de wijziging: de trainer zelf en de HO's en TC's van zijn bouw of van de hele club. Een bewaartermijn voor trainersdossiers is nog niet afgesproken (zie *Nog te bespreken*).
- **Uitvoering, elk na apart akkoord:** (1) migratie 034 als voorstel, met de lokale tests uit het voorstel (gebouwd 4-11: via de beperkende regel `rij_begeleiding` van 033, `priv.cc_mag` blijft gelijk, dus 032 hoeft niet te worden aangepast); (2) toepassen in productie samen met of na 033, daarna `priv.rechtentest()` en de app nalopen. Vooraf alleen lezen: welke bouwen DCG en Swift ingesteld hebben (bij Swift past *HJO bovenbouw O14–O19* niet vanzelf op de standaard Middenbouw 13–15 · Bovenbouw 16–19) en of er nu een HO of TC met een kleiner werkgebied is.
- **Nog niet besloten:** of de rol `hjo` met een werkgebied voor de clubgegevens (regels, teams, signalen) nog de rechten van de hele club houdt (`priv.cc_admin()`). Apart bespreken.

---

## Besluit 153 — Tekentool: penaltystip, halve maan, hoekschopboogjes en middenstip (Spoor 3, maat M)
*Besloten 4 november 2026: de initiatiefnemer miste deze lijnen; voorstel met proefbeelden `docs/onderzoek/tekentool/veldlijnen.md`; gekozen: middenstip ja, alleen 11×11 en Half veld.*
- **Op schaal** (± 10 beeldpunten per meter): penaltystip op 11 m van de doellijn; halve maan met straal 9,15 m (gelijk aan de middencirkel) rond de stip, alleen het deel buiten het strafschopgebied; hoekschopboogje van 1 m in elke hoek (op Half veld alleen bij de doellijn); middenstip.
- **Velden:** 11×11 liggend, 11×11 staand en Half veld. **Niet** op 8×8 en 6×6: die velden hebben nog niet de KNVB-maat (prioriteit 3, veldcoördinaten), en of 6×6 een strafschopgebied heeft is een voetbalvraag. **Vak** blijft een vrij vak zonder lijnen.
- **Bestaande tekeningen:** de lijnen worden bij elke weergave uit de gegevens getekend, dus ook oude tekeningen (tegel, vormkaart, printen) tonen ze; de gegevens veranderen niet. In productie (4-11): 5 tekeningen *11×11 liggend* en 3 *Half veld*; de 11 op *Vak* blijven gelijk.
- Dezelfde lijndikte en kleur als de bestaande lijnen; niet aan te tikken.
- Tests: `tests/tekentool-veld.spec.js`.

---

## Besluit 152 — Tekentool: een menu sluiten zet niets onbedoeld neer (Spoor 3, maat M)
> Herziet Besluit 126 deels.
*Besloten 4 november 2026: de initiatiefnemer koos advies A + B uit het onderzoek `docs/onderzoek/tekentool/menu-sluiten.md` (gemeten op laptop en telefoon). Alleen bediening; geen gegevens, database of rechten.*
- **Probleem (gemeten):** een menu openen zette meteen het laatst gekozen gereedschap aan, en sluiten zette het niet uit. Een tik op het veld (om het menu weg te klikken, of na ×) zette daardoor een speler, hoedje, schijfje, doel of volgordenummer neer. Bij *Spelers*, dat je vooral voor de nummerknoppen opent, was dat bijna altijd onbedoeld.
- **A — × = klaar:** sluiten met × zet in elk menu ook het gereedschap uit (net als *Kies*).
- **B — Spelers zet bij openen niets aan:** een losse speler plaats je door in het menu een kleur te tikken en dan het veld. Stond er gereedschap van een ander menu aan, dan gaat dat uit. Sneltoetsen (1–4, T, K) werken zoals voorheen.
- **Blijft:** de snelle route uit Besluit 126 (*Hoedjes*, tik op het veld = hoedje in de laatste kleur; ook bij Schijfjes, Doelen en Markeren). Esc sluit eerst het menu, een tweede Esc zet het gereedschap uit.
- **Niet in dit besluit:** op de telefoon bedekt het menu *Spelers* bijna het hele veld (prioriteit 6, mobiele bediening).
- Tests: `tests/tekentool-menu.spec.js` (laptop en telefoon, elk menu).

---

## Besluit 151 — Documentatie en presentatie: functiekaarten als enige bron, statussen en borging (Spoor 3, maat S)
*Besloten 4 november 2026: de initiatiefnemer ging akkoord met de functiekaarten uit het voorstel voor ontwikkelgebied F (`docs/onderzoek/documentatie-borging/README.md`). Alleen werkwijze: er verandert niets aan de app, de database, de rechten of aan de bestaande PowerPoints en PDF's.*
- **Documentatie hoort bij "afgerond".** Een wijziging is pas af als de documentatie is bijgewerkt, of als er uitdrukkelijk *Geen documentatie-impact* staat.
- **Productie is leidend.** Een functie op een onderzoeksbranch of in een open pull request staat nooit in gepubliceerde documentatie. In een bestuursdemo mag hij alleen op de dia *In ontwikkeling*.
- **Eén bron: functiekaarten.** Per functie één Markdown-kaart in een nieuwe map docs/handleiding.
  - **Bovenaan:** de status in de app (*In productie* met commit · *In open pull request #…* · *Onderzoek*), de besluiten, de schermafbeeldingen en de doelgroepen.
  - **Blokken per niveau,** alleen wat nodig is: *Kort* (beginner trainer, hoogstens vijf handelingen), *Meer* (ervaren trainer: methodiek, leerlijnen, periodisering, tekentool), *HJO*, *Beheerder*, *Let op* (uitzonderingen).
  - **Bundels** bepalen welke kaarten in welke uitgave komen (snelstart, handleiding trainer, HJO, clubbeheerder, ouders, teamleider, bestuursdemo). Een instructie wordt op één plek aangepast; alle uitgaven worden daaruit opnieuw gemaakt. Dezelfde tekst wordt nooit los in meerdere PDF's bijgewerkt.
  - **Hergebruik:** besluiten geven het *waarom* (de kaart verwijst ernaar en herhaalt ze niet); `docs/kaart.md` wordt het register van de kaarten; `docs/presentaties/maak.js` en `shots*.js` maken de dia's, PDF's en beelden (demo, alleen verzonnen namen).
- **Drie statussen per uitgave:** *Concept* (intern) → *Gereed voor publicatie* (klopt met de klaarstaande pull request) → *Gepubliceerd* (klopt met productie; versieregel met datum en commit). Een gepubliceerde bundel bevat alleen kaarten met *In productie*.
- **Vrijwilligersprincipe (Besluit 149):** geen één groot handboek. De niveaus volgen de lagen (Draaien, Trainen, Ontwikkelen); HJO en clubbeheerder krijgen een eigen uitgave. Wat niet hoeft, staat er als *mag*.
- **Documentatie-impact in elke pull request:** zes vragen (handeling, navigatie, knopnaam, scherm, wat een trainer of HJO moet weten, wat de bestuursdemo toont). Bij een *ja*: welke kaarten, PDF's, demo-onderdelen en schermafbeeldingen, en of alleen de techniek of ook de taak van de gebruiker verandert. Anders uitdrukkelijk *Geen documentatie-impact*.
- **Werkwijze:** Inbox → Onderzoek → Besluit → Bouw → Controle → **Borging** → Afgerond. Bij de bouw wordt de kaart bijgewerkt op dezelfde branch (*Concept*); bij de controle *Gereed*. Bij de borging, **pas na de bevestigde release** (`list_deployments`): instructies nalopen tegen productie (alleen kijken), schermafbeeldingen controleren, demo nalopen, uitgaven opnieuw maken met versieregel, oude versies archiveren. Versturen alleen na akkoord van de initiatiefnemer.
- **Wie:** Spoor 3 houdt kaarten, bundels, generator, controles en statussen bij en zet uitgaven klaar. Spoor 1 en 2 leveren het blok *Meer* (en voor Swift het blok *HJO*) per clubprofiel aan als *"Voorstel Spoor X — …"*; inhoud van Spoor 1 komt nooit in een uitgave voor een andere club. De initiatiefnemer beslist over publiceren en versturen.
- **Bestuursdemo, vast scenario:** het probleem · tijdwinst voor vrijwilligers · een training voorbereiden · de HJO begeleidt een trainer · kennis blijft in de club · *Nu / In ontwikkeling*. Nalopen na elke relevante release. Nieuwe stappen in de rondleiding (`public/app/demo.js`) zijn een appwijziging (maat M) en gaan apart.
- **Overgang:** de bestaande PowerPoints en PDF's blijven staan tot hun opvolger gepubliceerd is, en worden niet aangepast zonder apart akkoord.
- **Volgende stappen (elk apart, na akkoord):** sjabloon voor pull requests met het blok Documentatie-impact · de eerste 5–6 trainerskaarten + *Snelstart vrijwillige trainer* als Concept · `maak.js` laten lezen uit de kaarten (PDF via de Chromium van de tests) · handleiding HJO en clubbeheerder · rondleiding aanvullen.

---

## Besluit 150 — Eerste keuzes bij een lege training, lege oefenvormkiezer en meldingen zonder onbedoelde handelingen (Spoor 3, maat M)
*Besloten 4 november 2026, na de schermontwerpen op 390 px en laptop (map docs/onderzoek/ux-audit op branch `onderzoek/ux-audit`) en het akkoord van de initiatiefnemer. Werkt Besluit 149 (vrijwilligersprincipe, regels 2, 3, 4 en 9) uit; vult Besluit 139 aan. Geen nieuwe gegevens, geen rechten, geen migratie.*
- **Lege training (Plannen):** in plaats van losse knoppen één blok **Hoe wil je beginnen?**
  - **Eerdere training gebruiken:** alleen als de trainer al een eigen training met inhoud heeft; noemt de laatste (*Laatst: Vrijlopen (2 oefenvormen)*); knop *Kies een eerdere training* (bestaande keuze).
  - **Zelf samenstellen:** *Sjabloon …* (alleen als het clubprofiel er een heeft), *+ Oefenvorm*, *+ Spacing*, met de uitleg *Spacing = een kort ander oefeningetje tussen twee oefenvormen, bijvoorbeeld 2 minuten hooghouden*.
  - Bij een lege training staan er **geen** ⋯, *Kopiëren naar…* en *Printen* (niet relevant, eerder uitgeschakeld of dubbel). Vanaf het eerste onderdeel is alles **precies als voorheen** (⋯ met *Eerdere training overnemen* en *Training leegmaken*).
  - Een lege Vormenbank toont op de telefoon geen bankstrook (*Geen oefenvorm gevonden* en een tweede *Nieuwe oefenvorm*); het tabblad Vormenbank blijft.
  - *Kies een complete training* (clubbibliotheek) is een aparte vervolgstap.
- **Oefenvormkiezer (één kiezer, Besluit 139):**
  - lege Vormenbank: geen lege groepen, wel één kaart **Nieuwe oefenvorm maken** (*Je Vormenbank is nog leeg…*) met **Wat gebeurt er?** (*Je opent een scherm voor deze oefenvorm: geef hem een naam en beschrijf hoe hij werkt; tekenen mag. Wat je invult, wordt vanzelf bewaard. Met ‹ ga je terug naar je training.*);
  - met oefenvormen: dezelfde groepen en volgorde, een zin *Aanbevolen voor deze plek · geen verplichting*, en onderaan dezelfde kaart (*Staat er niets bij dat past?…*).
  - Het opruimen van een lege nieuwe oefenvorm (tijdelijk concept) is **niet** in dit besluit: apart voorstel.
- **Woorden:** overal **oefenvorm** in knoppen, zoekvelden en meldingen van Plannen, kiezer en Vormenbank; de bank heet *Vormenbank*.
- **Meldingen (`CC.toast`):** een zichtbare melding vangt een tik zelf op (tik = sluiten; *Ongedaan maken* doet zijn werk). Bij het verdwijnen vervaagt hij **0,25 s zichtbaar** en vangt hij de tik nog op; daarna blokkeert hij niets meer (geen onzichtbare nalooptijd). Hij verschijnt zonder te schuiven, op dezelfde plek boven de tabbalk; tabbalk en kop blijven bereikbaar. Met *Beperk beweging* blijft hij volledig zichtbaar tot hij weg is. Geen welkomstmelding meer na het inloggen.
- **Getest:** `tests/eerste-keuzes.spec.js` (beginner en ervaren trainer, 390 en 1366 px, profiel met sjabloon, gevulde training byte-gelijk) en `tests/meldingen.spec.js` (op het moment van verschijnen, zichtbaar, tijdens het vervagen, daarna; Ongedaan maken; snel na elkaar; tabbalk en kop; Beperk beweging; 390 en 1366 px). Volledige `npm test` groen.

---

## Besluit 149 — Vrijwilligersprincipe: ClubComm biedt aan en verplicht niets onnodigs (Spoor 3, algemene ontwerpstandaard)
*Besloten 4 november 2026, na de integrale UX-audit (map docs/onderzoek/ux-audit op branch `onderzoek/ux-audit`) en twee beoordelingsrondes van de initiatiefnemer ("akkoord als algemeen ontwerpbesluit"). Vult Besluit 30 en 34 en Principe 10 aan. **Dit is een ontwerpstandaard; het akkoord geldt niet automatisch voor code- of databasewijzigingen.***

**Uitgangspunt:** *"Een trainer krijgt altijd hulp aangeboden, maar hoeft niets onnodig in te vullen."* Trainers, teamleiders en begeleiders zijn vrijwilligers, ook als ze een diploma hebben; hoeveel tijd en ambitie iemand heeft, verschilt. ClubComm beperkt de administratieve belasting en werkt zonder extra trainingsadministratie. Een vereniging kan wel afspraken maken over begeleiding en de voorbereiding die daarvoor nodig is.

**1. Drie lagen: gebruiksmogelijkheden, geen rollen of niveaus**
| Laag | Wat de gebruiker kan doen | Ontwerpdoel voor eenvoudige digitale taken |
|---|---|---|
| **Draaien** | niets extra: rooster, afmelden, berichten, vervoer en taken werken vanzelf | 0 min extra |
| **Trainen** | een training voorbereiden, een oefenvorm kiezen of tekenen, printen | een eenvoudige taak (eerdere training kiezen, printen) in ± 2 min |
| **Ontwikkelen** | begeleiding, reflectie, ontwikkelafspraak, periodisering, Lijn, publiceren in de clubbibliotheek | korte invoer (3 reflectievragen) in ± 5 min |
- Geen rollen, geen diploma- of ambitieniveaus: een trainer kiest zelf hoeveel hij gebruikt, en kan dat per week anders doen.
- De tijden zijn ontwerpdoelen voor eenvoudige digitale taken, geen limiet voor een volledige voorbereiding of een begeleidingsgesprek.
- Laag, diploma, ambitie en ondersteuningsniveau veranderen **nooit rechten** en zetten nooit functies uit.

**2. Vrijwillig, met drie uitzonderingen.** Vrijwillig blijven onder meer: normale trainingen voorbereiden, een oefenvorm tekenen, periodiseren en de Lijn, reflecteren buiten een afgesproken begeleiding, echte minuten (Besluit 141), publiceren in de clubbibliotheek. Wel nodig, en alleen dit:
1. **Beveiliging en privacy** (inloggen, rechten, clubscheiding, wat een trainer privé houdt): "niets blokkeert" geldt hier nooit.
2. **Gegevensintegriteit**: geen opslag die gegevens beschadigt; vastgelegde gegevens blijven gelijk (bijv. Besluit 147); bevestiging of *Ongedaan maken* bij verwijderen.
3. **Afspraken tussen mensen**: wat een ander nodig heeft om zijn werk te doen. Bij een **aangekondigde observatie** mag de vereniging een minimale voorbereiding afspreken (Swift: voetbalprobleem, doelstelling en gekozen oefenvormen). De app vraagt daar op het moment zelf om, legt uit waarom en toont wat ontbreekt; een gesprek of observatie blokkeert hij daar niet om.

**3. Tien ontwerpregels (voor elk scherm)**
1. **Aanbieden op het moment zelf**: een functie verschijnt waar de gebruiker al is, niet als taak op Home.
2. **Leeg is goed, en helpt**: een lege toestand = één zin uitleg, één duidelijke hoofdactie, aangevuld met alleen relevante keuzes. Een keuze die in deze situatie niets doet, staat er niet. Geen *"(0)"*, geen *"x van y ingevuld"*, geen herinnering om iets te vullen.
3. **Eén primaire knop per toestand**: geen dubbele actie op hetzelfde scherm; geen uitgeschakelde knop zonder uitleg (liever verbergen tot hij zin heeft).
4. **Zelfde handeling = zelfde woord**: *oefenvorm* in knoppen en vensters; de bank heet *Vormenbank*.
5. **Vaktaal met uitleg**: woorden uit een opleidingsprofiel alleen met één zin uitleg waar de gebruiker ze moet gebruiken; zonder profiel gewone woorden.
6. **Navigatie blijft gelijk**: tabbladen verdwijnen niet per club of laag (Besluit 122, 141); een onderdeel zonder inhoud toont een begrijpelijke lege toestand.
7. **Eén hoofdstatus per regel**; details in het venster.
8. **De begeleider beoordeelt niet op invoer**: geen overzicht met aantallen ingevoerde trainingen per trainer; wat de trainer zelf aangeeft (ambitie, tijd, gewenste hulp) is leidend.
9. **Meldingen veroorzaken nooit een onbedoelde handeling**: een tik op of vlak na een melding bedient nooit iets eronder; de navigatie blijft bereikbaar.
10. **Normen** (`docs/app-controle.md`): tikvlak 44 pt (WCAG 2.2 AA: minimaal 24 px), leestekst 16 px, contrast 4,5 : 1, *Ongedaan maken* bij verwijderen of vervangen.

**4. Vier toetsvragen** (elk voorstel van maat M of L beantwoordt ze in één regel):
1. In welke laag valt het?
2. Wordt er iets verplicht? Zo ja: welke van de drie uitzonderingen?
3. Hoeveel tikken kost de eenvoudigste route op 390 px?
4. Verandert het rechten, gegevens of de navigatie?

**Niet in dit besluit:** de clubbibliotheek (rechten, maat L), de drie startroutes (wachten op de bibliotheek), de lege toestand van de Lijn (apart ontwerp), het opruimen van een lege nieuwe oefenvorm (apart voorstel). Uitwerking en metingen: README.md en voorstel-drie-kleine-verbeteringen.md in docs/onderzoek/ux-audit (branch `onderzoek/ux-audit`).

---

## Besluit 148 — Tekentool: rugnummers voorspelbaar (kiezen in plaats van verwijderen, eerste vrije nummer, één nummersysteem) (Spoor 3, maat M)
> Herziet Besluit 124 deels.
*Besloten 4 november 2026: de initiatiefnemer keurde de richting van voorstel A goed (`docs/onderzoek/tekentool/reparatie-nummering.md`), na drie extra controles (dubbel nummer, keeper, selectie op de telefoon). Geen database-, rechten- of opslagwijziging.*
- **Begrippen apart:** een speler is een object op het veld; het **rugnummer** (`n`) is alleen een label dat je mag aanpassen en dat bewust dubbel mag; de **teamkleur** (`c`) is iets anders.
- **Nummerknop, nummer staat er nog niet:** de speler komt op zijn plek in de 1-4-3-3 (gelijk aan Besluit 124).
- **Nummerknop, nummer staat er al:** die speler wordt **gekozen** (verplaatsen, nummer wijzigen, bewust verwijderen). Een nummerknop verwijdert **nooit**; verwijderen gaat alleen met *Verwijderen* (of Delete) en kan ongedaan worden gemaakt.
  - **Dubbel nummer:** eerst de speler die het eerst is neergezet; nog een keer tikken = de volgende met dat nummer, daarna weer de eerste. Kiezen verandert niets aan de tekening.
  - Een speler die **met een knop** is gekozen, **houdt zijn nummer**: een volgende knop kiest of zet neer (5 en dan 7 tikken = speler 7 kiezen, niet speler 5 hernummeren).
- **Nummer wijzigen:** tik de speler **op het veld** aan en tik een nummer (geen ruil meer; dubbel mag, de knop toont *2×*). Dat is **één** wijziging: daarna kiest of plaatst de volgende knop weer (nog eens wijzigen = de speler opnieuw aantikken). Of *Ander nummer…*: alleen een **heel getal van 1 tot en met 99** (`12abc`, `3.5`, `0` en `100` worden geweigerd), leeg = zonder nummer; werkt ook na kiezen met een knop, handig op de telefoon. Een knop van het **andere team** wijzigt de gekozen speler niet.
- **Nieuwe speler** (gereedschap, dupliceren, ander team kiezen): het **eerste vrije** nummer in dat team, niet meer *hoogste + 1*.
- **Opstelling** gebruikt de nummers van de balk: elke plek heeft een vast nummer uit de 1-4-3-3 (2-1-2 = 3, 4, 6, 8, 10; 3-3-1 = 2, 3, 5, 6, 8, 9, 10 met de spits 9); de keeper hoort bij zijn team (nieuw, optioneel `team`) en telt als nummer 1. Is een nummer al bezet, dan het dichtstbijzijnde vrije. Staan er meer keepers van één team, dan telt elke keeper als 1 (de knop toont *2×*) en kiest de knop ze om de beurt.
- **Bestaande tekeningen:** de tekencode en het opslagformaat zijn niet veranderd. Openen en opslaan geeft precies dezelfde gegevens; oude dubbele nummers, nummer 12 en een keeper zonder team blijven zoals ze zijn (zo'n keeper telt nergens mee). Geen migratie.
- **Niet in dit besluit** (apart bespreken, prioriteiten 3–6 in de chat *Ontwikkeling Tekentool*): het kleine aanraakvlak op de telefoon, het menu dat op de telefoon het veld bedekt, veld wisselen verplaatst spelers, objectverhoudingen en veldweergaven.
- Tests: `tests/tekentool-nummering.spec.js` (11) en `tests/app.spec.js` (*nummerbalk en rood schijfje*).

---

## Besluit 147 — Gereedschap vastleggen bij een gegeven training (Spoor 3, maat M)
*Besloten 4 november 2026, na het bouwvoorstel `docs/onderzoek/methodiek-aansluiting/t1-bouwvoorstel-gereedschap-vastleggen.md` (branch `analyse/methodiek-aansluiting`) en het akkoord van de initiatiefnemer met drie aanvullingen. Werkt Besluit 121 uit voor de minuten (*"een uitvoering is een momentopname"*); herziet Besluit 141 deels. Geen migratie, geen nieuwe rechten; geen versiebeheer van vormen.*
- **Probleem:** de minuten per gereedschap werden steeds opnieuw berekend uit de **huidige** koppeling van een vorm. Een koppeling aanpassen in de Vormenbank veranderde dus ongemerkt de minuten van trainingen die al gegeven waren.
- **Momentopname per plek (`vast`):** bij de **eerste** keer *Training is gegeven* krijgt elke plek met een vorm: `{ v, vormId, pid, pv, gs, ook, vh: [{ id, ll }], op, bron: 'gegeven' }`, en de training `vastOp` (datum). Daarna tellen minuten, maandtelling, Lijn, het weekdetail, de blokkop *uit gekozen vorm* en *Toepassing* op deze momentopname.
- **Classificatie van toen:** vaardigheden worden bewaard **met de leerlijn waaronder ze toen stonden** en de **profielversie** (`pv`). Een latere indeling (bijvoorbeeld de derde man als gezamenlijke oplossing) legt een oude vaardigheidscode dus niet anders uit.
- **Ongeldige momentopname** (past niet bij de vorm op die plek, ander profiel, of onvolledig): ClubComm valt **nooit stil terug** op de koppeling van nu. Die minuten tellen bij geen gereedschap, en bij Minuten staat: *"… min niet toegerekend: op die plek staat geen geldig vastgelegd gereedschap van toen. ClubComm vult dit niet zelf in."* De momentopname blijft staan zoals hij is. Hetzelfde geldt voor een plek **zonder** momentopname op een training die al vastgelegd is (controle 4-11).
- **Terugzetten** (vinkje uit): de momentopname blijft bewaard. Telt niet mee, want alleen gegeven trainingen tellen. **Opnieuw aanvinken legt niets nieuws vast.** Een vorm die je toevoegt of vervangt terwijl de training teruggezet is, is een **bewuste correctie** en wordt op het moment van toevoegen vastgelegd (`bron: 'correctie'`), net als bij een gegeven training (controle 4-11). Zo is er per plek één herkomst: `gegeven` (eerste keer gegeven), `correctie` (later bewust gewijzigd door de trainer), of geen momentopname (oude training: volgt de vorm; vastgelegde training: niet toegerekend).
- **Correcties op een gegeven training:**
  - minuten, niveau, fase of notitie: de momentopname blijft;
  - een **andere vorm** op een plek of **achteraf een vorm toevoegen** = correctie: de nieuwe vorm wordt meteen vastgelegd (`bron: 'correctie'`); *Ongedaan maken* zet de oude momentopname terug;
  - **verwijderen**: de momentopname gaat mee weg;
  - **dupliceren**: dezelfde vorm, dezelfde momentopname;
  - **kopiëren naar een andere training**: gaat niet mee (een kopie is nieuwe planning). Ook de **vastlegdatum** van een doeltraining die al gegeven was, vervalt bij *Vervangen*: de nieuwe planning wordt bij *gegeven* gewoon vastgelegd (controle 4-11);
  - **eerdere training overnemen** in een training die al eens gegeven is: de nieuwe plekken zijn een correctie.
- **Verplaatsen (Besluit 145, PR #107):** de momentopname gaat mee met de vorm (`'vast'` in de lijst `MEE`; staat in PR #107 zelf, zodat de volgorde van samenvoegen niet uitmaakt). Zonder die regel geldt de veilige kant: *niet toegerekend*, nooit de koppeling van nu.
- **Oude gegeven trainingen** (van vóór dit besluit, zoals DCG 27, 29 en 30 oktober): blijven **ongewijzigd** en volgen de vorm zoals voorheen. Ze krijgen **niet** vanzelf een momentopname, ook niet bij uit- en weer aanvinken (`vastOp: 'oud'`). Er wordt geen herstel- of vastlegscript uitgevoerd. De twee onzekere koppelingen (6v6 op 27-10, A2 op 29-10) blijven als onzeker gedocumenteerd in het bouwvoorstel.
- **Clubs zonder profiel** (zoals Swift): geen momentopname; alles werkt zoals voorheen.
- **Vormenbank:** onder het hoofdgereedschap, alleen als de vorm in een gegeven training staat: *"Staat in 1 gegeven training. Die houdt het gereedschap van toen; een wijziging geldt voor nieuwe en geplande trainingen."* en zo nodig *"1 gegeven training van vóór deze regel volgt de vorm nog wel."* Informatie, geen vraag; 16 px.
- **Niet in dit besluit:** versies van vormen (Besluit 121, fase 2), naam en tekening vastleggen, de momentopname tonen.
- **Tests:** `tests/vastleggen.spec.js` (390 px en 1366 px).

---

## Besluit 146 — De week van de begeleider: Home, compacte trainerslijst en het tabblad Teams (Spoor 3)
> **◐ Deels herzien door Besluit 166**: op Home staat de week als één regel *Deze week* met de knop **Week**; de week zelf (dagknoppen, filters, *Begeleiden*) is ongewijzigd.
*Besloten 1 november 2026, na voorbeelden op 390 px (Home met de week, Trainers compact, snelvenster) en het akkoord van de initiatiefnemer. Aanleiding: bij AVV Swift staan nu vier trainers met hun trainingen en wedstrijden; de HO wil op één plek zien wie wanneer en waar speelt en daaruit kiezen. Herziet Besluit 100 deels (tabbladen).*
- **Doel:** de begeleider kiest in een paar tikken welke training of wedstrijd hij bezoekt, ook met veel trainers. Voor elke club met het pakket *Trainers begeleiden*.
- **Tabbladen:** HO = **Home · Trainers · Teams · Berichten**; TC = **Home · Trainers · Berichten**. Een club die alles gebruikt, had al Home · Trainers · Teams · Inzicht · Berichten: dezelfde plekken, dus er verschuift niets als een club meer modules gaat gebruiken.
- **Home = Actie nodig + de week van je trainers.** Dagknoppen *ma … zo* met het aantal; pijlen voor vorige en volgende week. Standaard: vandaag, of de eerstvolgende dag met iets (op zondag zonder wedstrijden meteen de volgende week). Filters: de bouw (dezelfde keuze als bij Trainers, binnen je werkgebied), *Wedstrijden* (standaard) · *Trainingen* · *Beide*, en *Alleen thuis*.
  - Per regel: tijd · team · trainer · *Thuis* of *Uit* · tegenstander · veld. Afgelast staat erbij. Alleen teams met een trainer in ClubComm (Besluit 136).
  - **Begeleiden in 2 tikken:** tik op de regel → bevestigen. Het begeleidingsmoment staat meteen op die training of wedstrijd en de trainer krijgt de vragenlijst, net als bij plannen vanuit het traject. Staat er al een moment, dan opent de regel dat moment.
  - Wat er was onder *Deze week* (begeleidingsmomenten) zit nu in de regels; een moment op een losse datum staat bij die dag.
- **Thuis of uit is genoeg.** Geen adres, kaart of reistijd: de begeleider kiest meestal een thuiswedstrijd (zie ook *Afgewezen ideeën*, Besluit 43).
- **Trainers = compacte lijst.** *Alle (n) · Traject (n)* (bij het pakket standaard *Alle*), bouwfilter, zoeken. Eén regel per trainer: naam · team · bouw · stand (*traject 1/4 · volgend: za 7 nov*, *kennismaking gevraagd*). De grote kaart met *in traject / gedaan* wordt één regel: *Traject: 2 van 6 momenten gedaan dit seizoen*. Kennismaking uitnodigen en de lege vragenlijst staan in één regel onderaan.
  - **Snelvenster** bij een tik: team, bouw, traject of kennismaking, de komende en de laatste momenten, en de knoppen *Begeleidingsmoment plannen* (of *Traject starten*) en *Volledig dossier*.
  - Zonder het pakket (club met spelers) blijft *Alle trainers* het bestaande overzicht met afmeldingen en zones.
- **Teams** is een eigen tabblad voor de HO (teams, trainingsdagen, wedstrijden plakken, trainer toevoegen); het blok onderaan Trainers vervalt.
- **Gegevens en rechten:** niets nieuws. De begeleider leest datum, tijd, tegenstander, thuis/uit en veld al (Besluit 100), nooit spelers. Geen migratie.
- **Niet gedaan:** adres, kaart of reistijd bij uitwedstrijden; een eigen tabblad *Week* (de week hoort op Home, actie eerst).
- **Getest** (`tests/ho-week.spec.js`, vaste datum): vier tabbladen; za 7 nov met afgelast, thuis en uit, zonder het team zonder trainer; *Alleen thuis*; bouwfilter; trainingen op een andere dag; *Begeleiden* maakt het moment op de juiste wedstrijd; vorige/volgende week; Trainers compact met aantallen en snelvenster; Teams; een TC met werkgebied Bovenbouw ziet alleen zijn bouw.

---

## Besluit 145 — Een geplaatste vorm naar een andere plek verplaatsen (Spoor 3)
> **Aangevuld door Besluit 163**: een vorm zonder plek krijgt in het venster weer een plek (ook een plek die volgens het sjabloon ontbreekt).
*Besloten 30 oktober 2026, na het voorstel `docs/onderzoek/verplaatsen/voorstel.md` met voorbeelden op 390 px. Aanleiding: een droge technische vorm voor *Aannemen en meenemen* stond op Start en kon niet naar A1 zonder opnieuw te kiezen. ↑/↓ schoof de hele regel mee, inclusief de code. Herziet Besluit 139 deels.*
- **In het venster van een geplaatste vorm** staat bovenaan **Verplaatsen naar** met de plekken van de training: Start · A1 · A2 · B1 · B2 · Partij (geen spacing). Per plek staat wat er nu op staat (*leeg · 6 min* of de naam van de vorm); de huidige plek is grijs.
- **Eén tik:** een lege plek → de vorm gaat erheen, de oude plek wordt leeg. Een bezette plek → de twee wisselen. Daarna *Naar A1 verplaatst · Ongedaan maken*.
- **De vorm neemt mee:** de vorm, de minuten (gepland en echt), de variant, de notitie, het vastgezette leerniveau en de vastgezette fase. Bij een gegeven training gaat ook het **vastgelegde gereedschap** mee (`vast`, Besluit 147; aangevuld 4-11). **De plek houdt:** de code, de naam van de plek, het leerniveauvoorstel uit de periodisering en het fasevoorstel uit het sjabloon. Het totaal en de tijdsbalk (Besluit 142) blijven gelijk.
- **Start is niet verplicht.** Een trainer mag direct met A1 beginnen, en een droge technische vorm mag op A1 staan; ClubComm waarschuwt daar niet over. Een lege Start toont *niet verplicht · kies een vorm of haal weg*; weghalen kan met de bestaande knop *Weghalen* (via *Minuten en leerniveau van de plek*).
- **Zonder plekcodes** (een training zonder sjabloon, bijv. Swift) is er geen rij plekken; ↑/↓ blijft.
- **Gegevens:** geen nieuw veld, geen migratie; alleen velden van twee regels binnen dezelfde training wisselen. De Vormenbank, evaluaties en andere trainingen veranderen niet.
- **Later en apart:** slepen van een geplaatste regel naar een andere plek op de laptop.
- **Getest:** DCG-sjabloon op 390 px: vorm van Start naar A1 (minuten 8, variant, leerniveau, notitie mee; A1 houdt zijn plek; Start leeg met 6 min), tijd gelijk, ongedaan maken, wisselen met een bezette plek, opgeslagen; club zonder sjabloon: geen rij plekken, ↑/↓ blijft.

---

## Besluit 144 — Trainingskaart: vijf regels met herkomst, weekvoorstel apart, oorspronkelijke planning (Spoor 3)
> **◐ Deels herzien door Besluit 155** (*Accenten in gekozen vormen* heet *Handelingen in gekozen vormen*; het woord accent is voor het trainingsaccent).
*Besloten 30 oktober 2026, na het onderzoek op branch `onderzoek/trainingsweergave` (schermen op telefoon en laptop met echte DCG O13-gegevens van 27, 29 en 30 oktober) en het akkoord van de initiatiefnemer. Vergelijking oud en nieuw: `docs/onderzoek/trainingskaart/README.md`. Herziet de Besluiten 133, 137 en 141 deels. De inhoud (DCG-methodiek) is van Spoor 1; de functie geldt voor elke club.*
- **Doel:** de trainer ziet in één blok **wat** hij vandaag traint en **waar het vandaan komt**, zonder dat ClubComm iets voor hem invult. "ClubComm signaleert, mensen beslissen."
- **Eén kaart in Plannen** (telefoon en laptop), boven de blokken. Bovenaan de stand: *Concept uit de periodisering · nog niet aangepast* of *· door jou aangepast*, *Eigen voorbereiding*, of *Eigen voorbereiding – periodisering niet toegepast*. Daaronder vijf vaste regels:
  1. **Wat** — het voetbalprobleem (teamfunctie, probleem, eventueel ondersteunend).
  2. **Waar** — het dagthema. Een **wedstrijdsituatie** staat er los onder (*Wedstrijdsituatie za: …*); het hoofdthema van de wedstrijd vervangt nooit het dagthema. Het **contrathema** blijft een eigen regel bij het weekvoorstel.
  3. **Welke** — gereedschap (A/B), gewenst gedrag, en **Accenten in gekozen vormen**: de vaardigheden van de vormen die al op de training staan. Dit is uitdrukkelijk **niet** het trainingsaccent; dat komt later per trainingsplek.
  4. **Niveau** — de beoogde leerroute van de training zelf (leerniveaus), plus wat de gekozen vormen aan niveaus hebben.
  5. **Mee uit vorige** — alleen een zin uit de evaluatie van de vorige training die letterlijk begint met *Afspraak:* of *Concrete afspraak:*, en de bestaande gestructureerde gegevens (zoals *volgende keer: behouden*), met een link *Hele evaluatie*. Geen afspraak gevonden: *Geen afspraak herkend bij …* met de link. **Geen samenvatting en nooit standaard de hele evaluatie.**
- **Herkomst per regel:** een klein label *Eigen* (door de trainer gezet of gewijzigd), *Periodisering* (zo geladen, nog onveranderd) of *Weekvoorstel* (uit het weekplan, niet toegepast). Kleur alleen om te onderscheiden, niet als waarschuwing.
- **Weekvoorstel apart:** wat in het weekplan staat (probleem, teamfunctie, contrathema, gereedschap, gewenst gedrag) toont de kaart als *Weekvoorstel*, los van de training. Het vult **nooit vanzelf** in. In het venster *Methodiek* staat de knop *Weekvoorstel overnemen*; die vult alleen lege velden.
- **Blokkop A/B (30-10):** de kop van een blok toont waar het gereedschap vandaan komt: eigen keuze gewoon (*A · Passen*), uit de eerste vorm *A · Passen · uit gekozen vorm*, uit het weekplan *A · weekvoorstel: Passen* (schuin). In het venster van de kop staat een weekvoorstel nooit als gekozen; één tik neemt het over. De planning zelf (oefenvormkiezer, filters, toepassing) werkt zoals eerder; alleen de weergave verandert, geen gegevens. Bij *Verwacht gedrag* in de toepassing heten de vaardigheden *accenten in gekozen vormen*.
- **Oorspronkelijke planning:** bij de **eerste** wijziging van een geïmporteerd concept bewaart ClubComm één momentopname (`origineel`: dagthema, methodiek, gereedschap per blok, bron en datum) op de training. Daarna verandert die niet meer. Geen versiebeheer, geen geschiedenis. Tik *Oorspronkelijke planning ›* = een venster om te lezen. Concepten die nog niet gewijzigd zijn, krijgen niets; al gewijzigde concepten (vóór dit besluit) krijgen ook niets, omdat het origineel niet meer bekend is.
- **Weekplan en dag gescheiden:** het weekplan (`wk-…`) bevat alleen weekvelden. Hoofdthema, leerniveaus en route horen bij de training van die dag. Is een eigen training niet overschreven bij het laden, dan bewaart het weekplan de periodisering voor die dag apart (`dagen[datum]`), en de kaart toont die als *Periodisering voor deze dag (niet toegepast)*.
- **Wedstrijd:** bij het laden komt het hoofdthema van de wedstrijdrij als `wedstrijd.context` bij het weekplan. Bestaande observatiepunten (met uitkomsten) worden **nooit** overschreven.
- **Clubs zonder profiel** (zoals Swift): dezelfde kaart, alleen met wat er is: het weekvoorstel (als de training geen eigen thema of A/B heeft) en *Mee uit vorige*. Geen lege regels.
- **Gegevens:** twee velden erbij in bestaande JSON-rijen, geen migratie: `origineel` op een training, `dagen` en `wedstrijd.context` op een weekplan. Bestaande trainingen worden **niet achteraf ingevuld**. De acht bestaande DCG-weekplannen hebben nog dagvelden; de correctie staat als voorstel klaar (`supabase/scripts/2026-10-30_dcg_weekplannen_correctie.sql.voorstel`, gecontroleerd tegen de CSV) en wordt pas uitgevoerd na een apart akkoord.
- **Getest:** DCG op telefoon en laptop (vijf regels met herkomst, weekvoorstel apart en niets ingevuld, wedstrijdsituatie, periodisering voor een niet toegepaste dag, Lijn zonder weekniveau); origineel bij de eerste wijziging na herladen, ongewijzigd bij de tweede, opnieuw laden behoudt observatiepunten; een club zonder profiel.

---

## Besluit 143 — De trainer is eigenaar van zijn eigen teksten; geen begeleidingsdossier voor een beheerder zonder begeleidersrol (Spoor 3, maat L)
*Besloten 29 oktober 2026, na het onderzoek *Beveiliging begeleidingsroute* (branch `onderzoek/swift-trainersontwikkeling`, map docs/onderzoek) en het inhoudelijk akkoord van de initiatiefnemer (Spoor 2/3, ronde 5). Gebouwd en getest op een eigen branch; **de migratie wordt pas toegepast na een apart akkoord**. Herziet Besluit 99 en 100 deels.*
- **Aanleiding (lokaal aangetoond):**
  - met de huidige rechten kon een HO, TC of clubbeheerder de reflectie van een trainer wijzigen, verwijderen en op zijn naam aanmaken;
  - een clubbeheerder zonder begeleidersrol kon het hele begeleidingsdossier lezen;
  - *Overnemen uit het evaluatieformulier* schreef de reflectie in de rij van de trainer, zonder dat dat zichtbaar was;
  - opnieuw uitnodigen met een verouderde kopie kon ingevulde kennismakingsantwoorden overschrijven.
- **Regel:**
  - De **trainer** schrijft, wijzigt en verwijdert zijn eigen kennismaking, vragenlijst vooraf en reflectie (scope `trainerzelf`). Hij kan zijn rij niet op naam van een ander of in een andere scope zetten.
  - **HO en TC** lezen die teksten, maar schrijven ze niet. Ze mogen alleen *gevraagd* zetten (uitnodigen) en een lege rij aanmaken. Een verouderde kopie terugsturen wordt geweigerd: bestaande antwoorden blijven staan.
  - De **begeleider** legt zijn eigen observatie, feedback en aantekeningen vast in het moment en het dossier (scope `trainerdossier`, ongewijzigd).
  - Een **clubbeheerder zonder begeleidersrol** (geen `hjo` of `tc`) heeft geen toegang tot `trainerzelf` en `trainerdossier`.
  - **Vertrouwde serverprocessen** (databaserol `service_role` of de eigenaar) worden niet tegengehouden. Een gewone gebruiker valt daar nooit onder, ook niet zonder gebruikers-id of met een nagemaakte claim.
- **Overnemen uit het evaluatieformulier:**
  - de reflectie wordt **begeleiderstekst** in het moment (`reflectieBegeleider`: tekst, wie, wanneer);
  - de trainer ziet *Genoteerd door [naam] (niet door jou)* met **Neem over als mijn reflectie**; daarna past hij het aan en tikt op Klaar. Pas dan is het zijn reflectie;
  - de begeleider ziet beide, elk met wie het schreef.
- **Techniek:** migratie `033_eigen_reflectie.sql`, met een bewaker (`priv.cc_bewaak_trainerzelf`, drie triggers) en een beperkende regel (`rij_begeleiding`).
  - **`priv.cc_mag` blijft ongewijzigd**, zodat dit samengaat met rechtenvoorstel 032 in elke volgorde.
  - Herhaald toepassen geeft geen fout.
  - Hoe je terugdraait, staat bovenin de migratie.
- **Gevolgen voor huidige gebruikers** (productie 29-10, alleen gelezen):
  - DCG en Swift hebben elk één clubbeheerder, en die heeft ook de rol HO: zij zien niets minder;
  - er staan nog **0 reflecties**, dus er hoeft niets te worden omgezet;
  - wat verandert: een begeleider kan de teksten van een trainer niet meer wijzigen.
- **Getest** (lokaal, `npm run test:veilig`):
  - 55 controles op het begeleidingsdossier: 10 rollen, ook opslaan met upsert zoals de app doet, en de serveruitzondering;
  - 10 controles op de **rijen die de app werkelijk opslaat**: `tests/eigen-reflectie.spec.js` legt ze vast in `app-opslag.json`, en `app-opslag.sql` speelt ze af;
  - zonder 033 wijken 20 + 2 controles af, en met de oude app-werking faalt de app-opslagtest;
  - ook goed: 033 → 032 en 032 → 033 (56/56 rechtentest), en 033 twee keer toepassen.
- **Niet in dit besluit:**
  - de werkaantekeningen van begeleiders (scope `hoprive`; eerst besluit 07-E in Spoor 2);
  - het delen van een training;
  - TJC per werkgebied.

---

## Besluit 142 — Tijd vóór de training: veldtijd, organisatie en oefentijd (Spoor 3)
*Besloten 29 oktober 2026, na het onderzoek `docs/onderzoek/tijdsplanning/analyse.md` (branch `onderzoek/tijdsplanning`, voorbeelden op 390 px en laptop) en de bijstelling van de initiatiefnemer: **alleen een realistische planning vooraf**, geen registratie of analyse achteraf. Aanleiding: bij DCG O13 duurde een vorm van 10 minuten er 18, en de partij verviel. Herziet Besluit 141 deels.*
- **Doel:** de trainer ziet vóór de training of zijn programma realistisch binnen de veldtijd past. Voor elke club hetzelfde (DCG, Swift en andere); de tijd leest alleen minuten, geen methodiek.
- **Bovenaan het midden van Plannen** (telefoon en laptop): *75 veldtijd − 10 organisatie ✎ = 65 oefentijd*, daaronder de bestaande gekleurde balk over de veldtijd met een streep op de grens van de oefentijd. Organisatie is grijs gearceerd, wat erover gaat oranje gearceerd. In Week staat hetzelfde klein in de weekkaart (alleen lezen).
  - **Veldtijd** = begin- en eindtijd in de kalender. Zonder tijden (losse training) telt ClubComm alleen de minuten op en waarschuwt niet.
  - **Organisatie** (uitleg, wissels, drinken, ombouw) = de bestaande regel *Ombouw, wissels, afsluiting* (`overig`). Tik = het venster *Organisatie*, ook bij een training zonder sjabloon (*+ organisatie*). Keuzes alleen uit eigen waarden: *vorige training* en *het sjabloon van de club*. **Geen standaard en nooit automatisch ingevuld.**
  - **Oefentijd** = veldtijd − organisatie. **Ingepland** = alle plekken (start, vormen, spacing, partij). **De organisatie telt één keer:** niet bij ingepland, wel bij de geplande trainingsduur (Besluit 141).
- **Waarschuwing, nooit een blokkade:** *⚠ 68 van 65 min ingepland: 3 te veel. In de organisatietijd valt: P Partij (laatste 3 min). Je kunt zo doorgaan.* Past het: *✓ 45 van 52 min ingepland · nog 7 min vrij*. Zo ziet de trainer meteen dat de afsluitende partij in de knel komt.
- **Weg (dubbel):** de losse regel *Ombouw* onderaan Plannen en *75 van 75 min gepland*; onderaan staat alleen nog *x van y plekken ingevuld*.
- **Gegevens:** past volledig in de bestaande structuur. Veldtijd uit de kalender, organisatie = `overig` (bij een training zonder sjabloon gemaakt als *Organisatie*), minuten van de plekken. **Geen nieuw veld, geen migratie.** Bestaande trainingen, periodisering en CSV blijven gelijk. **Het DCG-sjabloon blijft 68 + 7**; 10 minuten organisatie kies je per training.
- **Niet gedaan** (zie *Afgewezen ideeën*): uitloopredenen, een automatische uitloopsamenvatting, extra evaluatievelden voor minuten, tijdsrapportages of dashboards, de duur van een vorm automatisch aanpassen, ombouwminuten berekenen, een vaste norm. De echte minuten van Besluit 141 blijven zoals ze zijn.
- **Getest:** DCG-sjabloon 75 − 7 = 68 (*past precies*), organisatie 10 → *3 te veel* met de partij genoemd (gegevens: organisatie 10, plekken samen 68), Week alleen lezen; een club zonder profiel (zoals Swift) met 60 min: *+ organisatie*, 8 → *nog 7 min vrij*, overschrijding met de naam van de laatste plek; een losse training zonder tijden: alleen de som.

---

## Besluit 141 — Trainingsmodule stap 1: Lijn · Plannen · Week · Vormenbank, minuten eerlijk benoemd, Toepassing (Spoor 3)
> **◐ Deels herzien door Besluit 176** (de tabbladen heten nu Op het veld · Voorbereiden · Vormen · Seizoen).
> **◐ Deels herzien door Besluit 142** (*75 van 75 min gepland* en de losse regel ombouw staan nu in de tijdsbalk; ombouw heet organisatie).
> **◐ Deels herzien door Besluit 144** (Lijn toont het leerniveau alleen van de training zelf, niet uit het weekplan).
> **◐ Deels herzien door Besluit 147** (bij een gegeven training tellen de minuten op het vastgelegde gereedschap van toen, niet op de koppeling van nu).
*Besloten 29 oktober 2026, na het ontwerp v2 (branch `onderzoek/trainingsmodule-herontwerp`, `ontwerp-v2.md` met voorbeelden op 390 px) en het akkoord van de initiatiefnemer op stap 1. Herziet Besluit 131, 135, 138 en 139 deels. Stap 2 (weekevaluatie) en stap 3 (herinnering na de training) volgen pas na beoordeling van stap 1.*
- **Elk tabblad één taak**, voor elke club dezelfde bediening: **Lijn** = het ontwikkelproces, **Plannen** = de voorbereiding, **Week** = uitvoeren en evalueren, **Vormenbank** = de oefenstof. *Vormen* en *Mijn vormen* heten voortaan **Vormenbank**, bij alle clubs (ook het segment bij de trainer, Besluit 128). De functies blijven gelijk.
- **Lijn (bij de methodiek uit het profiel):**
  - de week van vandaag staat open; tik op een week klapt het **weekdetail** open of dicht (was: naar Plannen);
  - weekdetail: ondersteunend gereedschap, **Opbouw van de week** (per training dag, leerniveau begin → eind, status; tik = Plannen van die training), de wedstrijd (beoordeelde observatiepunten) en de minuten met hun echte naam;
  - laden, vastleggen en verwijderen staan onder **Beheer ▾**, elk met wat het echt doet. *Vaststellen* heet **Periodeplanning vastleggen**, de status **Vastgelegd**. In het venster staat uitdrukkelijk dat **trainingen niet worden vergrendeld**. *Terugdraaien* heet **Geladen concepten verwijderen**, *Weer concept* heet **Weer op concept zetten**.
- **Plannen:** onder de titel **Stap x van y** met het leerniveau (bij meer trainingen in de week); het blok Partij heet **Toepassing · partij** met *kijk of A en B terugkomen*; onderaan *75 van 75 min gepland · 6 van 8 plekken ingevuld*.
- **Minuten: optie A.** De berekening blijft precies zoals hij was (`totaal`, `uitMin`, `CC.minutenPerLeerdoel`); alleen de namen en de uitleg veranderen. In Week, na *Training is gegeven*, vier getallen met *Wat betekenen deze getallen?*:
  1. **Geplande trainingsduur:** alle plekken en de ombouw;
  2. **Werkelijke trainingsduur:** alleen wat echt is ingevuld (*x min geregistreerd*), met erbij hoeveel minuten gepland zijn zonder registratie; niets ingevuld = *nog niet gecontroleerd*;
  3. **Uitgevoerd in oefenvormen:** de oefenvormen zonder start en spacing, echt anders gepland, met *waarvan x min nog zoals gepland, niet gecontroleerd*. Dit getal staat ook in Lijn (*x min uitgevoerd*);
  4. **Toegerekend aan een gereedschap:** dezelfde minuten bij het hoofdgereedschap **van de vorm** (niet van het blok), per gereedschap.

  Start, spacing en ombouw horen bij de trainingsduur maar tellen niet voor de leerlijn. **Er is niets weggehaald:** de start met een vorm blijft aan te passen (*telt niet voor de leerlijn*); spacing en ombouw hadden al geen invulvak. Minuten zijn een registratie van oefentijd, geen bewijs van leren. Optie C (tellen per bedoeling van het blok) is **niet** gebouwd en vraagt een eigen besluit.
- **Gegeven is niet gecontroleerd.** *Training is gegeven* en *de echte minuten* zijn twee dingen. De vakjes voor de echte minuten zijn **leeg**, met het geplande getal schuin en grijs erin. Leeg (`minUit` niet ingevuld) = **nog niet gecontroleerd**; pas na invullen of **Klopt zoals gepland** (zet de geplande minuten expliciet als echte minuten) staat er *Gecontroleerd*. **Geen nieuw veld nodig.**
- **Lijn laat het zien:** bij een gegeven training in *Opbouw van de week* staat het label **Minuten nog niet gecontroleerd** zolang een oefenvorm geen echte minuten heeft. Het verdwijnt vanzelf na controleren. Geen melding, geen extra invoer.
- **Geen misleidende totalen** (aanvulling na beoordeling, 29-10). De berekening blijft optie A, maar:
  - *Uitgevoerd in oefenvormen* en *Toegerekend aan een gereedschap* zeggen **Inclusief x nog niet gecontroleerde minuten (geteld als gepland)**, ook in Lijn (*deels niet gecontroleerd*) en in het maandoverzicht;
  - *Werkelijke trainingsduur* heet *x min ingevuld* en zegt altijd hoeveel van de geplande minuten **niet geregistreerd** zijn (start zonder vorm, spacing, ombouw, lege plekken): *dit is dus niet de volledige trainingsduur*.
- **Bestaande trainingen: geen zekerheid claimen, niets veranderen.** Tot dit besluit vulde het scherm de geplande minuten vooraf in en bewaarde die bij elke wijziging. Regel, zonder gegevens te wijzigen: bij een training **van vóór 30 oktober 2026** geldt een ingevuld getal dat **gelijk is aan gepland** als **niet zeker gecontroleerd** (*Niet zeker gecontroleerd*, met de uitleg waarom); een getal dat afwijkt van gepland is wel door de trainer ingevuld. Die minuten tellen in de totalen mee als *nog niet gecontroleerd*. Dit kan niet worden opgelost zonder een nieuw veld, en dat is voor een paar oude trainingen niet nodig; ze blijven zo staan (bij DCG nu één training, 29 okt). Het label in Lijn verschijnt alleen bij lege minuten, omdat de trainer daar iets aan kan doen.
- **Toepassing (Week, alleen als het profiel de vraag *Transfer naar vrij spel* heeft):** bij de partij de vraag *Kwam het gewenste gedrag uit de eerdere trainingsblokken terug in het partijspel?*, met het verwachte gedrag van A en B (gereedschap en de vaardigheden van de vormen in dat blok) en het gewenste gedrag van de training. Antwoorden *duidelijk · gedeeltelijk · niet zichtbaar* plus **Niet beoordeeld** (geen antwoord; wordt niet als negatief gelezen). **Hetzelfde antwoord** (`ev-transfer`), niet dubbel opgeslagen; onder *Verdiepende analyse* staat het ter info (*kies bij Toepassing*). Zonder partijvorm kan de trainer het vrije spel elders beoordelen. Clubs zonder die vraag zien alleen de minuten.
- **Niet in stap 1:** de weekevaluatie in Lijn (stap 2), de herinnering na de training (stap 3), optie C, een tweede controlecode bij het laden en *vergelijken met het bestand* (aparte voorstellen).
- **Getest:** DCG-profiel met de echte conceptperiodisering (week 45: di Uitvoeren → Herkennen, do Herkennen → Kiezen, vr Kiezen → Afstemmen; Stap 2 van 3), vastleggen, verwijderen, afgelaste training, evaluatie met Transfer, en een club zonder uitgebreid profiel (pakket Trainers begeleiden, zoals Swift): dezelfde minutenkaart, geen Toepassing.

---

## Besluit 140 — Trainer uitnodigen bij pakket Trainers begeleiden: welkomstmail met de bedoeling, WhatsApp als seintje (Spoor 3)
*Besloten 29 oktober 2026. Aanleiding: de HO van AVV Swift voegt trainers toe en wil ze ook via WhatsApp kunnen uitnodigen.*
- **Aanmelden gaat altijd via e-mail.** Inloggen werkt met een code van 6 cijfers per mail (Besluit 52); zonder juist e-mailadres kan een trainer niet binnenkomen, en de mail is het vaste spoor. Geen inloglink met een geheime code via WhatsApp.
- **WhatsApp is een persoonlijk seintje van de HO erbij:** direct na het toevoegen (*Deel de inloglink*) en later opnieuw vanuit de trainerkaart (*Uitnodiging opnieuw delen*, voor HO en clubbeheerder). De tekst zegt dat er een mail van ClubComm komt (kijk ook in je spam) en hoe je inlogt.
- **Welkomstmail bij het pakket Trainers begeleiden** (afzender *[club] via ClubComm*, onderwerp *Welkom bij ClubComm – [club]*): wie hem toevoegde en met welke functie, wat de bedoeling is (dit seizoen begeleid worden, samen kijken naar trainingen en wedstrijden, ontwikkelen en niet beoordelen), wat je in ClubComm vindt, **wie ziet wat je over jezelf invult** (jij, je begeleiders HO en TC, en de clubbeheerder; gecontroleerd tegen de rechten van migratie 024/025), en in vier stappen hoe je begint.
- **Functie van de HO** (bijv. *HJO bovenbouw*): een vrij veld bij *Staflid toevoegen*, onder in de mail. Dit toestel onthoudt het voor de volgende keer; het wordt niet in de database bij de persoon opgeslagen.
- Bij andere pakketten en andere rollen blijft de welkomstmail zoals hij was (Besluit 42).
- **Niet gedaan:** zien of een trainer al heeft ingelogd ("nog niet ingelogd"). Dat is een nieuw gegeven over personen (maat L) en vraagt eerst een voorstel.

---

## Besluit 139 — Eén oefenvormkiezer voor elke club (Spoor 3)
> **◐ Deels herzien door Besluit 141** (*Mijn vormen* heet *Vormenbank*; blok Partij heet *Toepassing · partij*). En door **Besluit 145** (een geplaatste vorm verplaatsen zonder opnieuw te kiezen).
> **◐ Aangevuld door Besluit 150** (lege Vormenbank: één kaart *Nieuwe oefenvorm maken*; zin *Aanbevolen voor deze plek*; overal *oefenvorm*).
*Besloten 29 oktober 2026, na het voorbeeld op 390 px. Vervangt de drie manieren van kiezen: *Vorm kiezen* van de DCG-methodiek (Besluit 138), de eenvoudige lijst voor andere clubs, en het voorstel uit PR #92 (dat nooit is samengevoegd). Uitgangspunt: consistente bediening, profielafhankelijke inhoud (`docs/architectuur.md`).*
- **Eén venster, twee tikken.** Een lege plek aantikken opent *Kies oefenvorm · [plek]*, bij elke club (ook zonder methodiek). Een vorm aantikken zet hem op de plek. Ook *+ Vorm* en *Kies een vorm* in het venster van een plek openen dit venster.
- **Compact.** Per vorm één regel: tekening, naam en in één regel waarom hij past (✓) of minder past (oranje, vooraan). Meer staat achter **ⓘ**: soort, aantallen en duur, de minimumvariant bij te weinig spelers, *Zet in …* of bewust *Toch in … zetten*, en *Vorm bekijken*.
- **ClubComm adviseert, de trainer beslist.** Niets wordt uitgesloten:
  - **Past het best:** het doel van de plek (gereedschap van het blok; bij Start en Partij het passende vormtype), de gekozen vaardigheid en het aantal spelers kloppen;
  - **Past deels:** wel het doel, maar een ander aantal of een andere vaardigheid (met de reden);
  - **Alle andere vormen:** ingeklapt, met zoeken (met de reden, bijv. *ander gereedschap*).
  - Binnen een groep: eerst de vaardigheid (en de fase) van de plek, dan de duur die het dichtst bij de minuten van de plek ligt. **Het leerniveau telt niet mee** (correctie 29-10, zie hieronder). *Vorige week ook* staat erbij, niet als oordeel.
- **Wat uit het profiel komt, alleen als het profiel het heeft:** gereedschap (leerlijnen), vaardigheden per gereedschap (één regel om opzij te schuiven), leerniveau van de plek en het aanbevolen leerniveau van een vorm. Zonder die onderdelen (zoals AVV Swift nu) is het hetzelfde venster zonder die regels.
- **Ongedaan maken.** Na het plaatsen staat 8 seconden *In A1 gezet · Ongedaan maken*. Alleen die plek gaat terug (vorm en minuten); de rest van de training blijft precies gelijk. Ook bij *+* in *Mijn vormen* en *Zet in een training…*.
- **Leerniveau bij een vorm alleen ter informatie** (correctie van de initiatiefnemer, 29-10): het leerniveau hoort bij het leerproces van de speler en de opdracht van de plek, niet als vaste eigenschap van een vorm. In het vormvenster optioneel *Vaak gebruikt bij leerniveau*; in de kiezer staat *meestal …* als informatie, **nooit oranje en zonder invloed op de volgorde**. Geen oproep in *Vormen* om het aan te vullen (informatie is geen taak); het filter *nog geen leerniveau* blijft. Wat een vorm wel lager of oranje maakt: ander gereedschap, andere vaardigheid, ander aantal spelers.
- **Blijft zoals het was:** de blokcodes Start · A · B · S · Partij (die staan nog in de code, zie `docs/architectuur.md`; aparte ronde), slepen en *+* in *Mijn vormen* op de laptop, *Nieuwe vorm* met het gekozen gereedschap en de vaardigheid, *Minuten en leerniveau van de plek*.
- **Getest:** regressietests vóór de wijziging (`tests/kiezer.spec.js`, groen op de oude kiezer en ongewijzigd groen op de nieuwe) met het DCG-profiel op 390 en 1366 px en zonder profiel (zoals Swift), plus tests voor de nieuwe delen.

---

## Besluit 138 — Tabblad Training bij de DCG-methodiek: Mijn lijn, vaststellen, afgelaste training, vorm kiezen vanuit de vaardigheid
> **◐ Deels herzien door Besluit 139 (één oefenvormkiezer voor elke club; geen knop *past bij*: wat niet past staat lager, niet weg)** en **Besluit 141** (tik op een week = weekdetail; *Periodeplanning vastleggen*; knoppen onder *Beheer*) (zie Register).
*Besloten 29 oktober 2026. De initiatiefnemer vroeg om een analyse van het tabblad Training (`docs/onderzoek/trainingstab-2026-10-29.md`) en zei daarna: "beantwoord zelf de vragen, je weet hoe ik denk". Alles hieronder geldt **alleen bij de DCG-methodiek** (profiel met voetbalproblemen en leerniveaus); andere clubs merken er niets van. Herziet Besluit 135 deels (Lijn).*
- **Lijn = Mijn lijn, één overzicht.** Per week één regel: voetbalprobleem, A en B, het leerniveau van begin tot eind van de week, een bolletje per training (○ gepland · ◐ uitgewerkt · ● gegeven · ✕ afgelast), de wedstrijd (beoordeeld x/3) en de echt uitgevoerde minuten. Tik op een week = Plannen. Ook weken met een eigen training zonder periodisering staan erin. *Per week* en de tabel met rode leerdoelen zijn weg (dubbel en alarm zonder reden); de minuten van deze maand staan ingeklapt eronder zodra er iets gegeven is.
- **Vaststellen:** de trainer stelt de periodisering vast (*Vastgesteld 29 okt*). Dan kan er niet meer worden teruggedraaid; elke training blijft vrij aan te passen. *Weer concept* kan altijd.
- **Afgelaste training:** in Plannen één keer een melding met het doel van die training. Eerste knop **Doorschuiven** (elke volgende training krijgt het doel van de training ervoor, tot een training die al is aangepast of gegeven; het laatste doel valt weg en dat staat in de melding), tweede knop *Laten vervallen*. Nooit automatisch.
- **Titel van de training = het hoofdthema** (anders het voetbalprobleem). Het probleem staat in het methodiekblok eronder, dus niet meer dubbel.
- **Vaardigheden per gereedschap** staan in het DCG-profiel (gegevens): een startlijst van 37 uit de eigen woorden van het kerndocument (*Keuze WAT* en *oplossingen*, plus passeren, dreigen, beschermen, vrijlopen, vrijmaken). **Concept: de initiatiefnemer schrapt of vult aan.** Een vorm krijgt naast het hoofdgereedschap één of meer vaardigheden. Minuten tellen alleen voor het hoofdgereedschap (nooit dubbel).
- **Vorm kiezen vanuit de plek:** een lege plek aantikken opent meteen *Vorm kiezen*, al gefilterd op het gereedschap van het blok, de vaardigheden en *past bij … spelers*. Ander gereedschap zit ingeklapt. *Nieuwe vorm maken* neemt het gereedschap en de vaardigheid mee. Op de laptop heeft *Mijn vormen* na *A = …* ook de vaardigheden.
- **Spacing:** de laatst gebruikte spacing (max. 3) staat als voorstel in het venster van een lege spacingplek.
- **Gekozen, nog niet gebouwd:**
  - **Vormvenster in drie stappen** (*Wat · Organisatie · Varianten*; varianten als context van de vorm, *makkelijker/moeilijker*; *Bij andere groepsgroottes* wordt een soort variant; classificatie ingeklapt onder *Meer kenmerken*). Het vormvenster is van alle clubs: eerst een voorbeeld.
  - **Delen en overdragen:** de periodisering leesbaar voor de staf van het team en de HO; een training of periode overdragen aan een vervanger (eigen kopie, met de bron). Dit is een rechtenwijziging: ClubComm-chat (rechtenvoorstel Besluit 134).
  - **Menu op de laptop als bovenbalk** in plaats van de kolom links (Besluit 122): raakt de hele app, dus ClubComm-chat, eerst een voorbeeld.

## Besluit 137 — DCG-periodisering O13 invoeren: extra velden, contraprobleem en vrije handelingsketen
> **◐ Deels herzien door Besluit 144** (hoofdthema, leerniveaus en route horen bij de dag, niet bij het weekplan; het contrathema staat als *Weekvoorstel* in de trainingskaart).
*Besloten 29 oktober 2026, na de controle van de conceptperiodisering (29-10 t/m 18-12, uitgewerkt met ChatGPT) tegen de echte kalender. Vult Besluit 133 aan. Alleen DCG; andere clubs merken er niets van (alles hangt aan het DCG-profiel).*
- **Kolommen van het Excel-spoorboekje werken direct** (`centraal_voetbalprobleem`, `gereedschap_A`, `beoogd_leerniveau`, `wedstrijd_observatie_1..3` enz.); de oude kolomnamen blijven werken. Kolommen die ClubComm niet gebruikt (tijden, tegenstander, video/themales, opmerking, oefenvormen) worden genegeerd: **de kalender en de tijden veranderen nooit door de import.**
- **Nieuw in de import en per training aan te passen:** *hoofdthema*, *teamfunctie* en *ondersteunend gereedschap* (één of meer; de eigen tekst blijft bewaard). Ze staan onder **Onderbouwing**; het compacte blok op de telefoon blijft gelijk.
- **Contrathema = gekoppeld probleem + eigen omschrijving.** Kolom `contra_probleem` (nummer 1–8) beslist; optioneel `contra_ondersteunend`. Zonder die kolom koppelt ClubComm alleen bij een exacte naam of een nummer, **nooit op losse woorden**; twijfel staat in het voorbeeld als *ter controle*. Weergave: eigen omschrijving met *(probleem 6)*.
- **Geen dubbele minuten:** het contraprobleem (en het ondersteunende gereedschap) telt niet mee; minuten gaan alleen naar het hoofdleerdoel van de vorm.
- **Handelingsketen is vrije tekst** (een combinatie van gereedschappen, verschilt per probleem). De ketens in het profiel zijn alleen voorbeelden (keuzelijst bij het typen); er komen geen nieuwe vaste categorieën.
- **Reparaties:** de kaart *Periodisering* in Lijn had dezelfde opmaaknaam als het fase-label (stippelrand, tekst brak niet af), waardoor de pagina op de telefoon breder werd dan het scherm; *Fase* stond dubbel in de onderbouwing; de waarschuwingen in het voorbeeld staan nu één keer per soort. Daarna (29-10): de stempel waarmee de app ziet of een concept is aangepast, bleef niet gelijk na herladen uit de database (jsonb verandert de volgorde); nu met gesorteerde velden en een korte controlecode.
- **Niet nu:** de dinsdagse Veo-besprekingen en themalessen blijven in het Excel-spoorboekje.

## Besluit 136 — Teams, trainingsdagen en wedstrijden zelf beheren; trainingen pas bij een trainer
> **Aangevuld door Besluit 168**: wedstrijden aanpassen in het teamvenster; opnieuw plakken toont *gelijk*, *gewijzigd* en *nieuw*.
*Besloten 29 oktober 2026 ("bouw ze alle drie"), na voorbeelden (`docs/onderzoek/teams-zelf/`). Aanleiding: bij AVV Swift kon een nieuwe trainer (zondag O16-2) niet aan zijn team gekoppeld worden, omdat het team niet bestond, en teams, trainingsdagen en wedstrijden kon alleen Claude invoeren.*
- **Wie:** de **clubbeheerder** (bovenaan *Seizoen*) én de **HO** (pakket Trainers begeleiden: onder *Trainers* de regels *Teams, trainingsdagen en wedstrijden* en *Trainer toevoegen*). Een TC niet.
- **Teams en trainingsdagen:** knoppen bovenaan (*Team toevoegen*, *Trainingsschema laden*), daaronder per team trainer · dagen · aantal wedstrijden; ontbreekt iets, dan in oranje.
- **Venster van een team:** naam, leeftijd, soort, trainer (kiezen of *Nieuwe trainer toevoegen* met dit team al gekozen), trainingsdagen (het bestaande roosterscherm), komende wedstrijden met *+ Wedstrijd* en *Wedstrijden plakken*.
- **Trainingen pas als er een trainer is** (pakket Trainers begeleiden): het rooster wordt klaargezet; zodra een trainer aan het team wordt gekoppeld (venster, Rollen of Staflid toevoegen), komen de trainingen tot het eind van het seizoen in de kalender, vakanties overgeslagen. Zo staan er geen duizenden trainingen voor teams die ClubComm niet gebruiken (principe 10).
- **Wedstrijden plakken:** het programma van voetbal.nl kopiëren en plakken, per team (want "Swift O15-1" kan ZA of ZO zijn). ClubComm leest datum, aftrap, tegenstander; het eigen team is de naam die in elke wedstrijd staat, eerst genoemd = thuis. Dubbele regels één keer; een wedstrijd op een dag waarop er al een staat, wordt overgeslagen. Eerst een voorbeeld.
- **Trainingsschema laden:** de tabel uit Excel kopiëren en plakken (of een CSV kiezen). ClubComm herkent per dag de velden en per tijdvak de teams (gescheiden door "/"; opmerkingen tussen haakjes vallen weg; "JO19-ZO3" = JO19-3 ZO), voegt aansluitende tijdvakken samen en toont per team dagen, tijden en velden. **Kies de leeftijd** (bijv. *Vanaf O14*: alleen midden- en bovenbouw; de keuze wordt onthouden). Niet herkende regels staan apart en worden niet geladen. Nieuwe teams krijgen hun rooster (nog zonder trainingen); een team met trainingen wordt veilig bijgewerkt (afmeldingen blijven, Besluit 87).
- **Tekst uit een PDF** werkt meestal, maar niet altijd (cellen die in de PDF tegen elkaar staan, vallen samen); Excel is betrouwbaarder.
- **Ingevoerd voor Swift (29-10):** team JO16-2 ZO met trainer Fabian (wo en vr 18:15–19:30, veld 1; 53 trainingen) en 6 wedstrijden; 6 wedstrijden van JO15-1 ZA (`supabase/scripts/2026-10-29_swift_*`).

## Besluit 135 — Tabblad Training in de volgorde van het werk; "Je zit in"; weekthema
> **◐ Deels herzien door Besluit 138** (Lijn bij de DCG-methodiek: één overzicht *Mijn lijn*) en **Besluit 141** (Vormen heet Vormenbank).
> **◐ Deels herzien door Besluit 176** (de tabbladen heten nu Op het veld · Voorbereiden · Vormen · Seizoen).
*Besloten 28 oktober 2026 ("pak maar alles aan"), na de vraag van de initiatiefnemer: "wat is een logische volgorde, is het dubbel, hoe weet ik in welke leerlijn ik zit?" Herziet Besluit 132 deels.*
- **Volgorde op de laptop = de coachcyclus:** *Lijn* (waar zit ik) → *Plannen* (training invullen) → *Week* (de dag zelf: aanwezigheid, uitvoeren, evalueren) → *Vormen* (de bibliotheek). Training opent op de laptop nog steeds op *Plannen*; de telefoon houdt *Week · Plannen · Vormen · Lijn* en opent op *Week*.
- **Regel "Je zit in"** bovenaan Plannen en Week (en bij trainingen op datum): *Week 45 · thema of voetbalprobleem · A … · B …*, uit het weekplan (periodisering of weekthema). Tik = naar Lijn. Leeg: *nog geen weekthema*.
- **Bepalend zijn A en B (de hoofdleerdoelen)**, niet de vrije tekst van het thema. Heeft een training zelf geen A of B, dan komt die als **voorstel uit de week** (niet opgeslagen; bewust leeg gemaakt blijft leeg).
- **Geen dubbelingen:** in Plannen geen tweede weeklijst (de weekstrook staat al bovenaan; alleen bij trainingen op datum zonder kalender een lijst), het **maandoverzicht alleen in Lijn**, **evalueren alleen in Week** (een afgelopen training in Plannen heeft de knop *Evalueren (Week)*; een losse training zonder kalender evalueer je in Plannen).
- **Weekthema** (clubs zonder periodisering, zoals de KNVB-standaard): in Lijn per week een thema en A/B, niet verplicht. Opslag als weekplan (zelfde soort als de periodisering, scope `eigen`). Zonder leerdoelen in het profiel kan alleen het thema.
- **Reparaties na de beoordeling (28-10, "A, bouw punt 2"):** geen knop *Aanwezigheid* bij een team zonder spelers (zoals Swift); *Printen* en *Kopiëren naar…* pas als er iets in de training staat; op de telefoon geen "sleep" (werkt daar niet), alleen *+*; de uitleg bij het weekthema noemt A en B alleen als het profiel leerdoelen heeft. Beoordeling: DCG laptop 7,5, telefoon 7, Swift 5,5 (vooral door het lege KNVB-profiel).
- **Gevonden (niet opgelost):** het KNVB-profiel in ClubComm is nog leeg (geen leerlijnen, leerdoelen of sjablonen). Daardoor heeft Swift nog geen A/B en geen minuten per leerdoel. Vullen vraagt gecontroleerde KNVB-inhoud; zie *Nog te bespreken*.

## Besluit 134 — Trainers begeleiden vanuit de KNVB: wat de begeleider ziet en mag; moment verplaatsen
> **◐ Deels herzien door Besluit 161** (clubbank: voorlopig niet in gebruik en geen bouwprioriteit; publiceren alleen met toestemming of deelafspraak, de HJO selecteert).
> **◐ Aangevuld door Besluit 159** (meekijken gebouwd in de app: alleen lezen, feedback per training, schakelaar bij Regels; database toegepast 4-11).
*Besloten 28 oktober 2026, na gerichte vragen aan de initiatiefnemer (HO-A, KNVB-begeleidingscyclus) en voorbeelden (`docs/onderzoek/ho-ziet-training/`). Aanleiding: bij AVV Swift stonden drie momenten open in het verleden (19-10, 24-10, 27-10), en de HO kon de training van de trainer niet zien. Herziet Besluit 99 en 128 deels.*
- **Rol:** de HO **begeleidt en ontwikkelt**, hij beoordeelt niet. Een **TC met de trainer in zijn traject** telt ook als begeleider. Teamstaf en anderen kijken niet mee.
- **Waarom meekijken:** observatie voorbereiden (planningsgesprek), clublijn bewaken, feedback op afstand, goede vormen verspreiden.
- **Wat:** de begeleider ziet **alle trainingen** van trainers in zijn traject, **het hele seizoen** (ook na het traject); de oefenvormen zoals ze in die trainingen staan, **niet de hele bank**.
- **Doen:** kijken + **korte feedback** bij een training of vorm; aanpassen doet alleen de trainer. De trainer ziet de feedback **bij de training** (geen melding).
- **De club beslist** (clubinstelling); de trainer hoort het via het trainersbeleid van de club, niet via de app.
- **Training invoeren bij een begeleidingsmoment:** per club in te stellen (verplicht of vrijwillig).
- **Clubbank:** de trainer zet zelf een vorm in de bank van de club (zonder goedkeuring); alle trainers zien hem.
- **Gebouwd 28-10: verplaatsen en niet doorgegaan.** Een moment dat voorbij is zonder observatie heet *verlopen*: op de pagina een kaart *Verplaatsen naar …* / *Niet doorgegaan*, bij de HO/TC één regel bij *Te doen* (vanaf 3 gebundeld). Verplaatsen bewaart alles wat al is ingevuld en stuurt de trainer **één bericht** met de nieuwe datum (alleen als hij de vragenlijst al had). Een toekomstig moment heeft de knop *Verplaatsen*. *Niet doorgegaan* telt nergens meer mee (traject, Deze week, herinnering, Home van de trainer) en kan weer geopend worden.
- **Rechtenvoorstel klaar (29-10):** `docs/onderzoek/ho-ziet-training/rechtenvoorstel.md` en script `supabase/migrations/032_begeleider_kijkt_mee.sql` (lokaal getest: rechtentest 56/56). Niet uitgevoerd.
- **Nog niet gebouwd (rechtenwijziging, wacht op akkoord):** meekijken (nieuwe leesregel voor trainingen: trainer + begeleider met traject dit seizoen; schrijven alleen de trainer), feedback in het dossier (bestaande scope), en de clubbank (nieuwe scope). Eerst het precieze rechtenvoorstel en voorbeelden, dan de rechtentest, dan pas de database.

## Besluit 133 — DCG-methodiek in ClubComm: profiel v3, periodisering als concepten, evaluatie en observatie
> **◐ Deels herzien door Besluit 144** (het methodiekblok is de trainingskaart met vijf regels en herkomst; het weekplan bevat alleen weekvelden).
> **◐ Deels herzien door Besluit 155** (welke evaluatievragen open staan, en in welke volgorde, komt uit het profiel: `evaluatie.kort`; DCG: *Weerstand* naar Verdiepende analyse).

> **Uitleg 29-10-2026 (drie sporen).** Naast elkaar, zodat de geschiedenis zichtbaar blijft:
> | | Tekst van 28-10 | Hoe het nu gelezen wordt |
> |---|---|---|
> | Van wie is de methodiek? | "DCG-methodiek", "geldt alleen voor DCG" | **Inhoudelijk persoonlijk** (Spoor 1): de eigen methodiek van de initiatiefnemer; DCG O13 is de oefenomgeving |
> | Hoe draait het technisch? | Profiel v3 van de club DCG | **Ongewijzigd:** via het DCG-clubprofiel (id `dcg`), tot een apart besluit over een persoonlijk trainersprofiel |
> | Andere clubs | "Andere clubs volgen de KNVB" | Ongewijzigd; Swift krijgt een eigen spoor (Spoor 2) en neemt niets uit Spoor 1 over zonder uitdrukkelijke toestemming |
> | Documenten | `docs/methodiek/dcg/` | Hernoemd naar `docs/methodiek/persoonlijk/` (paden hieronder bijgewerkt; inhoud ongewijzigd) |
>
> Dit is een uitleg, geen nieuw besluit: er verandert niets aan de app, het profiel of de rechten.
> **◐ Deels herzien door Besluit 137** (contrathema met gekoppeld probleem en eigen tekst; handelingsketen vrije tekst; hoofdthema, teamfunctie en ondersteunend gereedschap).
*Besloten 28 oktober 2026, na de audit (`docs/methodiek/persoonlijk/audit-2026-10-28.md`) en vijf voorbeelden, beoordeeld met ChatGPT (`docs/onderzoek/periodisering-o13/stap2/`). **Het kerndocument van 26-09-2026 is leidend** (`docs/methodiek/persoonlijk/`); het geldt **alleen voor DCG**, andere clubs volgen de KNVB. De Excel-periodisering van de initiatiefnemer blijft de inhoudelijke bron; ClubComm neemt die over en spreekt haar niet tegen.*
- **Profiel v3** (`supabase/profielen/dcg.json`):
  - 6 gereedschappen (Afwerken – benutten als `ll-6`), Ball Mastery als onderbouw;
  - 8 voetbalproblemen volledig uitgewerkt, 5 leerniveaus, 5 leeromgevingen;
  - mengpaneel, handelingsketens, 15 ontwerpprincipes;
  - periodisering met het weekformat, de evaluatiekaart;
  - twee sjablonen (spacing en afwisselend), spacing gedefinieerd;
  - fasen optioneel naast de leerniveaus; **contrathema optioneel** (zie onder).

  De invoer in de database gebeurt met een controlesom en een terugdraai-script, na akkoord.
- **Methodiekblok per training:** compact (probleem, A/B, beoogd leerniveau, één regel gewenst gedrag); het volledige weekformat klapt uit (*Onderbouwing*). Op de telefoon staat het blok vóór de oefeningen.
- **Leerniveau per blok:** gestippeld als voorstel (uit de periodisering), vastgezet door de trainer. De fase staat ingeklapt in het venster van een onderdeel.
- **Status wordt berekend:**
  - *Gegeven* = training is gegeven;
  - *Uitgewerkt* = elke plek gevuld en elke vorm met tekening of organisatie;
  - anders *Gepland*.

  Een lege training is nooit *Uitgewerkt*.
- **Evaluatie** (in de bestaande terugblik, geen tweede systeem):
  - open: *Probleem ontstaan?*, *Gewenst gedrag zichtbaar?*, *Weerstand*, *Wat doen we de volgende keer anders?*;
  - de rest onder **Verdiepende analyse**; alles optioneel;
  - de aanpassing staat bij de volgende training met hetzelfde probleem als **voorstel**, nooit automatisch doorgevoerd.
- **Periodisering laden** (Lijn), uit Excel opgeslagen als CSV:
  - ClubComm toont eerst per regel welke **echte activiteit van het gekozen team** een concept krijgt;
  - geen training op die dag → overgeslagen; al een voorbereiding → overgeslagen (nooit overschreven); dubbel → één keer; lege regel → niets; onbekende waarden → gemeld (de tekst blijft staan);
  - pas na **Toevoegen** schrijft de app, met de rechten van de trainer (scope `eigen`); geen oefenvormen of tekeningen.
  - **Terugdraaien** verwijdert alleen concepten die niet zijn aangepast en niet gegeven (stempel bij het laden).
  - Een leeg sjabloon met de echte data staat in `docs/methodiek/persoonlijk/periodisering-sjabloon-o13.csv` en kan ook in de app worden gedownload.
- **Contrathema (optioneel, besloten 28-10):** een hoofdthema voor de primair te coachen partij en een relevant tegenovergesteld voetbalprobleem voor de andere partij.
  - Hoort bij de **week** (CSV-kolom `contrathema`) en verschijnt bij de trainingen als **voorstel**; de trainer kan het per training kiezen of op *Geen* zetten.
  - Niet iedere oefenvorm krijgt een contrathema; **geen verplicht veld en geen eigen evaluatie**.
- **Excel en CSV:** Excel blijft het inhoudelijke document (uitgewerkt met ChatGPT); CSV met puntkomma's is alleen het invoerformaat. De definitieve periodisering en oefeningen worden pas geladen als ze klaar zijn.
- **Observatiepunten bij de wedstrijd:**
  - max. 3, gekoppeld aan het weekprobleem;
  - *Gezien / Deels / Niet gezien / Niet beoordeeld*;
  - in de week erna als **bespreekpunt** zichtbaar (Plannen, rechts); geen automatische conclusie.
- **Vorm:** *Uitgebreid (optioneel)*, ingeklapt: leeromgeving, *als de vorm vastloopt*, ideaal aantal / minimum / minimumvariant. Bij DCG weerstand *geen / gestuurd / beperkt / volledig*.
- **Swift en andere clubs:** niets verandert. Alles hangt aan het DCG-profiel (de module verschijnt alleen als het profiel voetbalproblemen en leerniveaus heeft).

## Besluit 132 — Training op de laptop: Plannen, vorm in Rinus-stijl, printen, kopiëren en de Lijn
> **◐ Deels herzien door Besluit 135** (volgorde op de laptop Lijn · Plannen · Week · Vormen; geen weeklijst en maandoverzicht in Plannen; evalueren in Week).

*Besloten 28 oktober 2026 ("bouw maar in de volgorde"), na een schermopname van KNVB Rinus en voorbeelden (`docs/onderzoek/training-laptop/`). Aanleiding: op de laptop stond alles onder elkaar (thema, vijf leerdoel-chips, spelers, opbouw, maandminuten, terugblik, knoppen); trainingen maak je op de laptop en controleer je op de telefoon.*
- **Training heeft vier knoppen: Week · Plannen · Vormen · Lijn.** Op de telefoon opent Training op *Week*, op de laptop (vanaf 900 px) op *Plannen*.
- **Week (telefoon, controleren):**
  - de dag, aanwezigheid in een venster;
  - de training als lijst (code, tekening, naam, minuten). Tik op een vorm = de vorm groot;
  - *Aanpassen* en *Printen*;
  - na afloop de terugblik.
- **Plannen (laptop):**
  - midden: de training in blokken **Start · A · B · Partij**, met per blok het leerdoel (*A · 1v1 aanvallend ▾*, zelf te kiezen, anders van de eerste vorm);
  - **de kop is één regel** (dag · thema ✎ · tijd · spelers · sjabloon): de vijf leerdoel-chips zijn weg, en het aantal spelers komt uit de aanwezigheid (zelf overschrijven kan);
  - knoppen: *Kopiëren naar…*, *Printen*, *⋯* (eerdere training overnemen, leegmaken);
  - rechts: deze week, **na de training** (de terugblik verschijnt pas na afloop) en de maand in minuten per hoofdleerdoel;
  - **Mijn vormen** ernaast: zoeken, *past bij x*, *A = …*; **slepen** naar een plek, of **+** (komt op de eerste passende lege plek: het blok met hetzelfde leerdoel, anders de eerste lege plek).
- **Vorm in Rinus-stijl (venster, op de laptop breed):**
  - links de tekening op groen met een legenda (pijlen), rechts de kaart: soort, meta-regel (afmeting, spelers, minuten, weerstand, richting);
  - knoppen **Zet in een training…**, Dupliceren, Printen, Bewerken;
  - **Doel** (hoofdleerdoel + een zin), Organisatie en spelregels en Coachpunten (één punt per regel), **Makkelijker / Moeilijker** (varianten krijgen een richting);
  - **materiaal geteld uit de tekening** (ballen, hoedjes, schijfjes, doelen, kaatsborden, hesjes = spelers die niet rood, trainer of keeper zijn);
  - *Ook voor dit leerdoel*.
- **Zet in een training…:** kies een dag (komende 4 weken, of trainingen op datum). Een lege training krijgt eerst het sjabloon van de club; de vorm komt op de eerste passende plek.
- **Printen:**
  - een A4 per training: kop, materiaal (het meeste dat tegelijk nodig is), per onderdeel de tekening met organisatie, coachpunten en materiaal;
  - en een A4 per vorm.
- **Kopiëren naar…:** de hele training naar een andere dag (een gevulde training vraagt eerst *Vervangen?*), of naar een losse datum. Gegeven, terugblik en echte minuten gaan niet mee.
- **Lijn:** de opleidingslijn per week (8 weken): minuten per hoofdleerdoel, vet = uitgevoerd, grijs = alleen gepland, rood = het leerdoel kwam 4 weken niet aan bod. Daaronder per week de trainingen met A en B.
- **Niet overgenomen van Rinus** (zie Afgewezen ideeën): shirtjes met cijfers en de sterren voor *Voetbal echt*.
- Ook gerepareerd: de eindtijd van een training werd verkeerd gelezen (*75 van 60 min* stond er daardoor nooit).

## Besluit 131 — Oefenvormen classificeren, opbouw in blokken, gepland en uitgevoerd
*◐ Deels herzien door Besluit 132: de leerdoel-chips in de kop van een training zijn weg (leerdoel per blok), en een vorm opent in Rinus-stijl. En door Besluit 141: de echte minuten staan niet meer vooraf ingevuld (leeg = nog niet gecontroleerd).*
*Besloten 27 oktober 2026, na een voorstel van ChatGPT, onze reactie en een methodologische beoordeling door de initiatiefnemer ("ja, ook het profiel, bouw het maar"). Uitwerking en voorbeelden: `docs/onderzoek/vormtypes/` (versie 2). Werkt binnen de bestaande trainingsmodule: geen nieuwe tekentool, geen nieuwe tabel, geen rechtenwijziging (scope `eigen`).*
- **Vormtype: 8 hoofdtypes** (catalogus `public/app/vormtypes.js`, vaste id's, gelijk voor alle clubs):
  - Droog / techniek, Passeer- en duelvorm, Rondo, Positiespel, Partijvorm, Afwerkvorm (zelfstandig), Patroon / tactisch, Keeper;
  - de zestien categorieën staan onder *Meer precies*;
  - **functioneel / linietactisch** is een aparte aanvullende aanduiding;
  - schakelvorm is geen type maar een kenmerk.
- **Weerstand:** ClubComm berekent de verhouding uit de aantallen (aanval, verdediging, neutraal, keepers). Het perspectief volgt uit de **kant van het hoofdleerdoel**:
  - bij een verdedigend leerdoel: *vanuit verdedigers: 2 tegen 4 · ondertal*;
  - neutralen spelen mee met de partij in balbezit;
  - *passief*, *met afleiding* en *wisselend* kies je zelf (dan geen over- of ondertal);
  - perspectief onbekend → alleen de aantallen.
- **Spelcontext:** speelrichting (geen, één, twee), met doelen, en **omschakeling: geen · aanval → verdediging · verdediging → aanval · beide**.
- **Leerdoelen per profiel:** de eerste tik is het hoofdleerdoel (★), daarna = ook. Ze worden opgeslagen per profiel (`koppelingen.dcg`), zodat DCG en Swift niet mengen. Oude vormen (soort, leerdoelen) blijven geldig.
- **Fase hoort bij de uitvoering:**
  - een vorm kan een *aanbevolen fase* hebben (optioneel);
  - in de training staat de fase als **voorstel** (gestippeld): de aanbevolen fase van de vorm, anders die van het sjabloon (A1/B1 oefenleer, A2/B2 en partij toepassing);
  - de trainer zet hem vast als hij wil (doorgetrokken).
- **Opbouw in blokken met sjabloon DCG 75** (pilot, uit het profiel, alle tijden aanpasbaar): start 8 · A1 6 · S 3 · A2 10 · B1 6 · S 3 · B2 10 · partij 22 · ombouw, wissels en afsluiting 7.
  - Lege plekken vul je met *Kies een vorm*.
  - Een onderdeel kan een **variant** (context vorm) kiezen.
  - Bovenaan staat *A = …, B = …* (het hoofdleerdoel van het blok).
- **Spacing** blijft vrij in te vullen en telt voor geen leerdoel, tot de definitie er is (zie Nog te bespreken).
- **Gepland ≠ uitgevoerd:** na *Training is gegeven* vul je per vorm de echte minuten in (staat op gepland; 0 = niet gedaan).
  - Alleen het **hoofdleerdoel** krijgt minuten. Start, spacing en ombouw tellen niet mee.
  - Secundaire leerdoelen tellen als *ook geraakt, x keer*.
  - In Training staat ingeklapt: *maand: minuten per hoofdleerdoel* (een leerdoel met 0 minuten is rood).
- **Vorm als venster:** tikken op een vorm opent eerst een kijkkaart (tekening, labels, leerdoel, organisatie, coachpunten, varianten), met *Bewerken* en *Dupliceren*. De classificatie staat in *Bewerken*; alles mag leeg blijven.
- **Mijn vormen:** zoeken (ook op synoniemen, bijv. "ssg"), filterchips (type, weerstand, leerdoel, past bij X spelers, ≤ 10 min, met keepers; *Meer:* fase, speelrichting, omschakeling) die je kunt combineren, en *Wis*.
- **Concept en publiceren:** eigen vormen mogen onvolledig zijn. Voor publiceren in de vormenbank (later) gelden 5 eisen: naam, tekening of organisatie, vormtype, aantallen, hoofdleerdoel (`CC.vormMist`).
- **DCG-profiel versie 2** (script `2026-10-27_dcg_profiel_v2.sql`):
  - kant per leerlijn;
  - 8 lege plekken voor spelprincipes (2 per teamfunctie; trainers zien ze niet);
  - leerdoelen als observeerbaar gedrag (structuur, nog leeg);
  - sjabloon DCG 75;
  - 6e leerlijn blijft *controleren*, met de kandidaten *beschermen/vrijmaken* en *schieten/afronden*.
- **Laptop vanaf 900 px** (was 1100): menu links, venster in het midden; grote vensters zijn 760 px breed. Twee kolommen blijven vanaf 1100 px.

## Besluit 130 — Trainer: een eigen tabblad Training; aanwezigheid in een venster
*◐ Deels herzien door Besluit 132: Training heeft Week · Plannen · Vormen · Lijn; op de laptop maak je de training in Plannen.*
*Besloten 27 oktober 2026: de initiatiefnemer koos uit twee voorbeelden "oplossing 2" ("ik wil echt dat training een aparte plek krijgt"). Schermafbeeldingen: `docs/onderzoek/trainingsmodule-2/tab-training.png` en `tab-aanwezigheid.png`. Geldt als de module **Trainingen** aan staat; zonder de module blijft het zoals in Besluit 122.*
- **Tabbalk trainer:** Home · **Training** · Wedstrijd · Spelers · Berichten (Training komt op de plek van Planning).
- **Training → Week:**
  - de week (weekstrook) met bovenaan de gekozen training: standaard die van vandaag, anders de eerstvolgende;
  - **één knop *Aanwezigheid · 10 van 12 verwacht ▾*** (na opslaan: *10 van 12 aanwezig · aanpassen*). Tik erop, dan opent een **venster** met de namen; *Opslaan* sluit het venster. Zo staat de training zelf bovenaan en is aanwezigheid één tik;
  - daaronder meteen de training (thema, opbouw, terugblik) of de knop *Training voorbereiden of vastleggen*; die opent op dezelfde plek, niet op een aparte pagina;
  - bij een wedstrijd: *Naar de wedstrijd*; afmelden voor de trainer (*Ik kan niet*) en *Planning aanpassen* blijven hier.
- **Training → Vormen:** Mijn vormen (was Planning → Vormen).
- **Spelers:** onderaan *Aanwezigheid: overzicht* (ingeklapt), dat stond eerst onder Planning.
- **AVV Swift (pakket Trainers begeleiden):** tabbladen Home · **Training** · Berichten. Daar is geen planning, dus **trainingen op datum**: *Nieuwe training* → datum kiezen → dezelfde trainingspagina. Een lijst toont je trainingen, nieuwste eerst. De module zet de clubbeheerder aan (Regels → Modules); voor Swift heeft de initiatiefnemer erom gevraagd.
- **Laptop:** het tabblad Training gebruikt de brede indeling (opbouw links, terugblik rechts).
- Gegevens en rechten blijven gelijk (scope `eigen`); een training op datum heeft `los: true` en een `datum` in plaats van een activiteit.

## Besluit 129 — Observeren: tijdens de wedstrijd alleen kijken, tikken en kort typen; aandachtspunten na afloop
*Besloten 27 oktober 2026, na een voorbeeld (`docs/onderzoek/begeleiding/`). Aanleiding: het wedstrijdbezoek van 24-10 bleef bijna leeg, omdat het observatiescherm ruim 6 schermen lang was (13 punten met elk drie knoppen en een tekstveld, turven onderaan). Werkt Besluit 99 (observatie zonder schaal) verder uit.*
- **Bovenaan (wedstrijd):**
  - de klok met helft en minuut (*Start 1e helft → Rust → Start 2e helft → Einde*);
  - vier grote turfknoppen (Vraag, Directief, Correctie, Compliment) die tellen bij het lopende deel.
  - Bij een training blijft de leertijd-klok bovenaan staan.
- **Wat zie je?** Een korte notitie, met één tik een onderwerp (wedstrijddoel, leersituatie, coachgedrag, pedagogisch). De minuut en de helft komen er vanzelf bij. De notities staan in een lijst, nieuwste eerst, en kunnen weg.
- **Na afloop:** de aandachtspunten (✓ ~ –) staan ingeklapt per onderwerp. Elk onderwerp toont hoeveel punten zijn afgevinkt en hoeveel notities erbij horen; de notities staan erin klaar. Turven per helft ingeklapt onderaan.
- Gegevens: notities in `obs.momenten` (zoals bij het evaluatieformulier, nu met onderwerp `k`), klok in `obs.wklok`. Het A4 en het delen met de trainer blijven gelijk. Het scherm is nu ± 2 schermen lang (was 6,5).

## Besluit 128 — Trainingsmodule in ClubComm (proef): eigen oefenvormen en trainingen met spacing
> **◐ Deels herzien door Besluit 134** (de begeleider ziet de trainingen van de trainer, na akkoord op de rechten; trainer deelt vormen in een clubbank).
*◐ Deels herzien door Besluit 130: de training en Vormen staan in het eigen tabblad Training. ◐ Deels herzien door Besluit 131: de soort is een vormtype (8 hoofdtypes) en een vorm opent eerst als venster.*
*Besloten 27 oktober 2026, na een voorbeeld (`docs/onderzoek/trainingsmodule-2/tr-*.png`) met de training van de initiatiefnemer van die dag. Eerste bouwstap van Besluit 121 (fase 1). Module **Trainingen (proef)**, aan voor DCG.*
- **Planning → training:** blok *Training* met *Training voorbereiden of vastleggen*. Een training heeft:
  - thema, leerdoelen (uit het opleidingsprofiel van de club), aantal spelers en keepers;
  - een **opbouw**: vormen en **spacing**-blokken in volgorde (spacing = loslaten, bijv. hooghouden 2 min, of een andere vorm als spacing). Een gekleurde balk toont de verdeling van de minuten; tik op een onderdeel voor minuten, notitie, volgorde of weghalen;
  - *Eerdere training*: de opbouw van een vorige training overnemen en aanpassen (geen aparte sjablonen);
  - *Training is gegeven* en **Wat doe je de volgende keer anders?**
- **Planning → Vormen:** mijn oefenvormen met tekening (de tekentool zit nu in de app zelf), soort (droog, spacing, positiespel, partijvorm), spelers en keepers van–tot, minuten, leerdoelen, organisatie, coachpunten, *wat ik de volgende keer anders doe*, **varianten** (bijv. A en B, elk met eigen tekening) en **bij andere aantallen** (per groepsgrootte hoe je de vorm opzet).
- **Vorm kiezen** gaat op het aantal spelers en keepers van de training: eerst wat past (of waar je dat aantal voor beschreef), de rest ingeklapt.
- **Rechten:** scope `eigen` (alleen de maker leest en schrijft); geen rechtenwijziging. Rechtentest uitgebreid tot 37 controles (migratie 031): de teamleider en de HO zien de vormen en trainingen van de trainer niet.
- **Laptop:** twee kolommen (training: opbouw links, terugblik rechts; vorm: tekening en varianten links, gegevens rechts).
- **Eerste inhoud:** de training van 27 okt (*Passeren (dreigen)*, 11 spelers, 9 onderdelen met spacing) met vijf vormen, als voorbeeld om zelf aan te passen; tekeningen zijn een eerste versie.
- **Later** (zie Later / ideeën): een leerlijn die een training voorstelt, de module voor AVV Swift (trainers begeleiden), delen met de teamstaf.

## Besluit 127 — Tekentool: gebogen pijl als vaste soort
*Besloten 27 oktober 2026 (voorstel na Besluit 126, akkoord van de initiatiefnemer).*
- In het menu *Pijlen* staan nu ook **Loopactie met boog** en **Pass met boog**. Bij het trekken groeit de boog mee (een derde van de lengte opzij, links van de looprichting). Daarna aanpassen met de bolletjes zoals in Besluit 126.

## Besluit 126 — Tekentool clean (ontwerp A) en pijlen met boog en aanpasbare lengte
> **◐ Deels herzien door Besluit 156:** op de telefoon ligt het menu *Spelers* vast onderaan (niet meer onder de rail over het veld).
> **◐ Deels herzien door Besluit 152:** *de knop onthoudt de laatst gekozen variant* geldt bij het openen niet meer voor *Spelers*; sluiten met × zet het gereedschap uit (Esc en klikken op het veld werken zoals hieronder).
*Besloten 27 oktober 2026, na analyse en drie ontwerpen (`docs/onderzoek/tekentool/`); de initiatiefnemer koos het advies: ontwerp A met de contextbalk uit B.*
- **Smalle rail links** met één knop per soort: *Kies · Spelers · Bal · Hoedjes · Schijfjes · Doelen · Pijlen · Markeren*.
  - Een knop opent een klein menu met de varianten (kleuren, soorten pijlen).
  - De knop onthoudt de laatst gekozen variant: één tik op *Hoedjes* = verder met dezelfde kleur.
  - Esc of klikken op het veld sluit het menu.
- **De nummerbalk zit in het menu Spelers** (eigen team, tegenstander, zonder nummer, rondje ⇄ driehoek). Een gekozen speler blijft gekozen als je het menu opent, zodat je zijn nummer kunt wijzigen.
- **Bovenbalk:** *Veld ▾*, *Opstelling ▾* en ⚙ (magneet, inzoomen bij opslaan, alles wissen). Het veld krijgt zo de meeste ruimte. Sneltoetsen werken zoals voorheen.
- **Pijlen en lijnen aanpassen:** kies een pijl of lijn.
  - Sleep een wit bolletje aan een uiteinde om hem langer, korter of schuin te maken (met magneet).
  - Sleep het blauwe bolletje in het midden om de pijl een **boog** te geven; terug naar het midden of *Recht maken* = weer recht.
  - Een dribbel volgt de boog.
  - Bewaard als controlepunt (`cx`, `cy`); oude tekeningen blijven werken.
  - Pijlen zijn makkelijker aan te klikken (brede, onzichtbare rand).
- Telefoon: de rail ligt bovenaan als rij, het menu eronder.

## Besluit 125 — Tekentool: rondje of driehoek per team zelf kiezen; nummerbalk in- en uitklappen
> **◐ Deels herzien door Besluit 126 (in- en uitklappen = het menu Spelers openen en sluiten)** (zie Register).
> **◐ Deels herzien door Besluit 156:** de vorm (rondje of driehoek) kies je in het paneel *Spelers* bij het gekozen team; dat geldt voor alle zes teamkleuren.
*Besloten 27 oktober 2026 (verzoek van de initiatiefnemer).*
- **Vorm per team:** in de nummerbalk tik je op het symbool (● of ▲) voor *Eigen team* of *Tegenstander*; dat team wisselt tussen rondje en driehoek. Dat geldt voor de spelers op het veld, de knoppen links en de tegel. De keuze wordt bewaard bij de tekening (`vormen`); trainer en keeper blijven driehoek.
- **Nummerbalk in- en uitklappen:** de kop *Rugnummers* klapt de balk in tot één regel en weer uit. Het apparaat onthoudt de keuze.

## Besluit 124 — Tekentool: nummerbalk voor rugnummers en een rood schijfje
> **◐ Deels herzien door Besluit 126 (de nummerbalk staat in het menu Spelers)** (zie Register).
> **◐ Deels herzien door Besluit 156:** nummerknoppen voor **elk** team (één team tegelijk in het paneel), niet alleen *Eigen team* en *Tegenstander*.
> **◐ Deels herzien door Besluit 148:** *nog een keer tikken = weg* geldt niet meer (een bestaand nummer tikken kiest de speler; verwijderen alleen met *Verwijderen*); een gekozen speler krijgt het nummer **zonder ruil** (dubbel mag bewust), alleen als hij op het veld is gekozen; nieuwe spelers krijgen het eerste vrije nummer.
*Besloten 27 oktober 2026, na een voorbeeld (`docs/onderzoek/trainingsmodule-2/t-nummerbalk.png`). Aanleiding: voor de juiste rugnummers moest je eerst 1 t/m 10 neerzetten en de rest weer verwijderen, voor beide teams; een speler zonder nummer kon niet.*
- **Nummerbalk boven het veld:** per team (*Eigen team* rood, *Tegenstander* geel) de knoppen 1–11 en *+ Zonder nummer*.
  - Tik een nummer: die speler staat meteen op zijn plek in de 1-4-3-3 (eigen team verdedigt onder of links, de tegenstander gedraaid). Nog een keer tikken = weg. Gekleurde knop = staat op het veld.
  - *+ Zonder nummer* zet bij elke tik een speler zonder cijfer neer, met het aantal erbij.
  - Is er een speler gekozen, dan krijgt die het getikte nummer (heeft een teamgenoot het al, dan ruilen ze) of *Zonder nummer*. De knop *Rugnummer +1* is daarmee weg voor spelers.
  - Telefoon: de knoppen lopen over twee regels; tikvlak 44 px.
- **Rood schijfje** (flap) erbij. Het rode hoedje bestond al.
- **Fout hersteld:** op `/tekenen` stond de knoppenbalk onder het veld altijd open; nu alleen als je iets kiest.
- De ART-app zelf is niet aangepast.

## Besluit 123 — Opleidingsprofiel als gegevens: het DCG-fundament staat erin, de rest blijft open
*◐ Deels herzien door Besluit 131: DCG-profiel versie 2 (kant per leerlijn, plekken voor 8 spelprincipes, sjabloon DCG 75).*
*Besloten 27 oktober 2026. Bron: het fundament van de DCG-methodiek dat de initiatiefnemer aanleverde (eerder uitgewerkt in ChatGPT). Werkt Besluit 121 uit. Opbouw: `supabase/profielen/README.md`.*
- **Een profiel is gegevens, geen code.** Onderdelen: visie · doelgroep · teamfuncties · spelprincipes · leerlijnen · leerdoelen per leeftijd · methodiek · trainingsopbouw · periodisering · themalessen · evaluatie · termen. Elk onderdeel heeft een status (*gecontroleerd · controleren · eigen · deels · overgenomen · leeg*). Elk item heeft een vaste id die nooit verandert. Een nieuw onderdeel toevoegen vraagt geen databasewijziging.
- **DCG** (eigen profiel, concept, versie 1) staat in de database van DCG (soort `profiel`, scope `hjo`: HO/clubbeheerder en coördinator). Alleen wat de initiatiefnemer aanleverde staat erin:
  - visie *Samen op reis – De route naar jouw beste ik* met het Teamkompas (7 waarden);
  - doelgroep (O13 Talententeam, 2015, overgang 8v8 → 11v11, 3 × 75 min);
  - vier teamfuncties;
  - vijf leerlijnen, de zesde *nog te controleren*;
  - methodiek oriëntatie · oefenleer · toepassing;
  - principes van de periodisering (*deels*: weekprogramma, herhalingsfrequentie en verdeling staan open);
  - themalessen van 15 minuten;
  - vier eigen termen.
  
  **Leeg** (nog uit te werken, niets zelf ingevuld): spelprincipes, leerdoelen per leeftijd, trainingssjablonen, evaluatie.
- **KNVB-standaard** (AVV Swift, nieuwe clubs): bestand `supabase/profielen/knvb-2026.1.json`, alles *controleren* of *leeg* tot de vergelijking met de officiële KNVB-documenten.
- **De app leest profielen alleen** (`S.profielen`) en schrijft ze nooit terug of weg (met test). Trainers zien het profiel pas met de trainingsmodule (scope `trainersclub`, Besluit 121 fase 2).
- **Een scherm Opleidingsprofiel** voor de HO komt na een voorbeeld.

## Besluit 122 — Tabbladen gelijk bij elke rol, één keer signaleren, lange schermen ingeklapt, laptop met menu links
*◐ Deels herzien door Besluit 130: met de module Trainingen heeft de trainer Training in plaats van Planning. ◐ Deels herzien door Besluit 131: laptop vanaf 900 px.*
*Besloten 27 oktober 2026, op verzoek "per direct" na de app-analyse (`docs/onderzoek/app-analyse-2026-10-27.md`).*
- **Home altijd links, Berichten altijd rechts**, bij elke rol.
- **Trainer:** Home · **Planning** (was Aanwezigheid: de week, aanwezigheid opnemen; hier komt straks ook de trainingsvoorbereiding en de vormenbank, Besluit 121) · **Wedstrijd** (was Speeltijd: wisselschema, scorebord, speeltijd dit seizoen) · Spelers · Berichten. Zelfde woorden als bij de teamleider en de coördinator.
- **Teamleider:** Home · Wedstrijd · Team · Berichten.
- **Ouder:** Home · Planning · Vervoer · Taken · Berichten. **Alleen Berichten heeft een rood getal**; vervoer en open taken staan al onder *Actie nodig* op Home (één keer signaleren, Principe 10). Home = deze week, Planning = meerdere weken: dat blijft.
- **Clubbeheerder:** Home · Seizoen · Regels · Rollen · **Berichten**. *Modules* staat nu als eerste onderwerp in Regels.
- **Lange schermen ingeklapt:** Regels (clubbeheerder) en Inzicht (HO, coördinator) tonen elk kopje als onderwerp dat je openklapt; bij Inzicht staat het eerste onderwerp open. Wat je openklapt, blijft open na opslaan. Een fout veld in een dicht onderwerp klapt vanzelf open. De rondleiding klapt het onderwerp van een stap vanzelf open.
- **Laptop (vanaf 1100 px):** het menu staat als kolom links, de inhoud breder in het midden (vensters stonden al in het midden, Besluit 113). Voor schermen die de breedte nodig hebben (trainingen ontwerpen, inrichten) is er een brede indeling. In de rondleiding blijft de telefoon met het uitlegpaneel.
- **Meerdere rollen:** blijft zoals het is (wisselen in de kop); meerdere rollen zijn er nu vooral om te testen.

## Besluit 121 — Richting trainingsmodule: methodiek per club, vormenbank in fases, ClubComm stelt voor en de trainer kiest
*Besloten 27 oktober 2026 (de initiatiefnemer liet de keuze aan ons: "doe wat je denkt dat goed is"). Uitwerking en voorbeeldschermen: `docs/trainingsmodule-2.md`, `docs/trainingsmodule-profielen.md`, `docs/trainingsmodule-markt.md` (marktanalyse KNVB Rinus, 360Player, coachbetter, The Coaching Manual, planet.training, YouCoach) en `docs/onderzoek/trainingsmodule-2/`.*
- **Eén trainingsmodule, meerdere opleidingsprofielen.** Standaard: KNVB (AVV Swift). Een club kan een eigen versie of een helemaal eigen opleidingslijn maken (DCG). Geen methodiek vast in de code: de KNVB-standaard is een gegevensbestand met een versie; elke club krijgt een eigen kopie in de eigen clubgegevens (de clubscheiding blijft zonder uitzondering). Per onderdeel een status: *gecontroleerd · nog te controleren · eigen · leeg*; trainers zien alleen *gecontroleerd* en *eigen*.
- **Vorm ≠ uitvoering.** Een vorm in de bank heeft versies die niet meer wijzigen; een uitvoering op een training is een momentopname met een verwijzing naar de bron. Leerdoelen staan niet in de vorm, maar in een aparte koppeling per profiel (meerdere mogelijk). Delen = een nieuwe versie met een andere scope.
- **Volgorde:** fase 0 (na 31 okt) laden per soort → fase 1 vormen met tekening en fases, makkelijker/basis/moeilijker, Mijn vormen en Team, training voorbereiden (tijdlijn, materiaal, **training van vorige week kopiëren**), KNVB-profiel als bestand → fase 2 clubbrede bank met goedkeuren door de HO (nieuwe scope `trainersclub`: migratie + controles in de rechtentest), signaal bij de opkomst, assistent zonder AI, media als link, eigen profiel in de database → fase 3 HO-overzicht met periodisering, korte uitleg bij het leerdoel van een trainer, werkpunt van een kind ↔ leerdoel (alleen de trainer van het team).
- **Opkomst:** ClubComm weet wie zich afmeldde en **stelt** een aangepaste organisatie voor; de trainer kiest (*Voorstel bekijken · Laat zo*). Nooit vanzelf wijzigen.
- **HO-overzicht:** per leerdoel *gepland · uitgevoerd · geëvalueerd*, altijd met de zin dat dit **aanbod** is, geen bewijs van wat spelers beheersen. Per trainer ondersteuning via de trainerkaart, geen ranglijst.
- **De databank werkt altijd zonder AI.** AI is later hooguit een hulp bovenop de filters.
- **Elk scherm eerst een voorbeeld; elke wijziging aan database of rechten eerst apart akkoord** (Besluit 119: controles vóór het online gaat).

## Besluit 120 — Inrichten: de clubbeheerder op de laptop met een startlijst, de ClubComm-adviseur met een overzicht van alle clubs
*Besloten 27 oktober 2026, na een voorbeeld (laptop; `docs/onderzoek/inrichten/`). Aanleiding: de app is groot geworden en elke club heeft eigen wensen; inrichten moet goed te beheren zijn. Werkt Besluit 96 uit en herziet Besluit 111 voor de schermen van de clubbeheerder.*
- **Allebei, elk met een eigen taak.** De **ClubComm-adviseur** (van ons) maakt een club aan (naam, pakket, e-mailadres van de clubbeheerder), begeleidt de inrichting en ziet hoe het met elke club gaat. De **clubbeheerder** (van de club) richt de eigen club in en houdt die bij.
- **Start van een nieuwe club:** (1) de adviseur maakt de club aan → (2) de clubbeheerder krijgt een uitnodiging en opent ClubComm op de laptop → (3) het eerste gesprek doen ze samen; daarna gaat de clubbeheerder zelf verder met de **startlijst**: club en pakket · seizoen en vakanties · bouwen en teams · rooster · staf · rollen · spelers en ouders · regels · opleidingsprofiel · proefweek met één team · iedereen uitnodigen. Stoppen en later verder kan; alles wordt bewaard.
- **Eén app, geen aparte beheer-app.** De schermen van de clubbeheerder heten **Inrichten** (niet "dashboard", Besluit 8). Op de laptop (vanaf 1100 px) staan ze breed: links de onderwerpen, in het midden het werk, rechts de stand (*Klaar voor gebruik?*: teams met rooster, teams met trainer, spelers met ouder). Op de telefoon blijft alles werken.
- **Mijn clubs (adviseur):** één overzicht met per club pakket, stand van de inrichting, clubbeheerder, gebruik (4 weken) en wat aandacht vraagt. **Alleen aantallen, geen namen van spelers of ouders.** In een club meekijken kan alleen als de clubbeheerder het toestaat, voor een afgesproken periode (verwerkersovereenkomst).
- **Klaar voor gebruik? blijft na de start** (aanvulling 27-10): ook na de inrichting ziet de clubbeheerder dit blok als vaste controle per seizoen, alleen met wat aandacht vraagt (bijv. "4 teams zonder rooster voor het nieuwe seizoen"). Is alles in orde, dan één regel "Alles staat klaar".
- **Naam:** ClubComm-**adviseur** (niet "manager": afgewezen in Besluit 96).
- **Volgorde:** (1) na 31 okt: Regels en Rollen overzichtelijk (stond al bij "layout naar een 9") = begin van Inrichten → (2) laptopindeling met startlijst → (3) december: account voor de adviseur met *Mijn clubs* (rechtenwijziging: één account bij meerdere clubs; controles in de rechtentest vóór het online gaat, Besluit 119). Elk scherm eerst een voorbeeld.

## Besluit 119 — Rechtentest per rol, elke nacht
*Besloten 24 oktober 2026, na de beoordeling (betrouwbaarheid 6,5). Aanleiding: drie fouten deze week (chauffeur, coördinator, timekeeper) die de demo en de app-tests niet lieten zien, omdat die de echte rechtenregels niet kennen.*
- **`priv.rechtentest()`** (migratie 030) maakt in de database een testclub met HJO, coördinator, trainer, teamleider, ouders en een timekeeper, probeert per rol 32 acties (lezen en schrijven) en vergelijkt dat met wat hoort. Alles wordt aan het eind teruggedraaid: er blijft niets achter.
- **Elke nacht om 03:23 (Nederlandse tijd)** draait hij vanzelf. De uitkomst staat in het logboek (`automaat_log`, club *rechtentest*). Vindt hij een afwijking, dan geeft de bewaking (`rpc/gezondheid`, UptimeRobot) de volgende ochtend alarm, met welke controle fout ging.
- **Bij elke wijziging aan rechten of een nieuwe soort gegevens:** een controle erbij in de test, en de test draaien vóór het online gaat.
- Eerste run 24-10: 32 controles, alles goed.

## Besluit 118 — Tikvlakken minimaal 44 pt
*Besloten 24 oktober 2026, na de beoordeling (toegankelijkheid 6,5) en een voorbeeld. Norm uit `docs/app-controle.md`.*
- **Keuzeknoppen** (bijv. *Teams / Spelers / Staf*, *Fase 1 / Heel seizoen*) en **filterknoppen** (*Alle / Oranje-rood*): 44 pt hoog, letters iets groter.
- **Balkjes** bij Inzicht, de **kop van een trainerkaartje** en korte invulvelden (datums): 44 pt.
- **Rolwissel** en **profielknop** zien er hetzelfde uit, maar hebben een groter onzichtbaar tikvlak (rolwissel van 21 naar 45 pt).
- Bewust zo gelaten: losse tekstlinks in een zin (bijv. *Dank je!*, een adres).

## Besluit 117 — Vangnet: wat de timekeeper niet mag opslaan, gaat als voorstel naar de trainer
> **◐ Deels herzien door Besluit 181:** mag de timekeeper de uitslag niet opslaan, dan gaat het uitslagbericht niet meteen, maar pas als de trainer het voorstel overneemt (zie Register).
*Besloten 24 oktober 2026, na een voorbeeld. Wens van de trainer: de timekeeper hoeft na de wedstrijd niets meer te regelen, en de trainer is ook met andere dingen bezig.*
- **Wanneer:** alleen als de database iets weigert (na Besluit 116 een uitzondering, bijv. een ouder die invalt zonder de taak in de app, of te laat opslaat), en alleen voor **wedstrijdgegevens**: uitslag, doelpunten en het wisselschema (wissels, posities).
- **De timekeeper** ziet bij de score: *"Doorgestuurd naar [trainer]. … Je hoeft niets meer te doen. Bedankt!"* Het uitslagbericht aan de ouders gaat zoals altijd meteen.
- **De trainer** ziet onder *Actie nodig*: *"Uitslag van za 31 okt: 6-2 · bijgehouden door … · 6 doelpunten · 5 wissels"* met **Overnemen**. Tik op de regel: venster met stand, doelpunten en wissels, *Overnemen* of *Niet overnemen*. Na overnemen rekent de app aanwezigheid en speeltijd uit (een eerder vastgelegd schema wordt eerst teruggedraaid, zodat niets dubbel telt).
- Aanwezigheid gaat niet mee in het voorstel (andere ouders mogen elkaars aanwezigheid niet zien); de app rekent die zelf uit.
- Andere dingen die niet lukken: een korte melding *"Niet alles is opgeslagen … Laat het de trainer weten."*
- Techniek: rij `wedVoorstel` per wedstrijd (scope team), `CC.wedVoorstel` in `trainer.js`, aanroep in `live.js` bij een geweigerde rij.

## Besluit 116 — De timekeeper slaat de wedstrijd echt op; minuten ziet alleen de trainer
*Besloten 24 oktober 2026, na de eerste wedstrijd van het O12 talententeam (6-2 tegen DCG O13-3). De moeder die timekeeper was, hield tijden, posities, wissels en doelpunten bij; dat werkte goed en blijft zo.*
- **Gevonden fout:** de database liet een ouder aan een wedstrijd alleen *vervanger* en *begeleider* wijzigen. Doelpunten, uitslag, klok en wissels van de timekeeper werden geweigerd; alleen het uitslagbericht aan de ouders kwam aan. De trainer zag daardoor niets terug.
- **Opgelost (migratie 029):** wie bij een wedstrijd de taak **Timekeeper** of **Trainer-coach** heeft, mag van een dag ervoor tot een dag erna opslaan wat hij bijhoudt: het wisselschema (klok, wissels, posities), de aanwezigheid, de speeltijd, de doelpunten en de uitslag. Andere velden van de wedstrijd (tijd, tegenstander, adres) blijven voor de staf.
- **Minuten en speeltijd ziet alleen de trainer:** niet de teamleider, de timekeeper of de ouders. De timekeeper ziet het veld, de klok en de wissels; de teamleider ziet op de wedstrijddag het wisselschema zonder minuten. Op de spelerskaart en spelerpagina staat het speeltijdpercentage alleen voor de trainer.
- **24-10 hersteld (script):** uitslag 6-2 met de makers uit het bericht bij de wedstrijd gezet. De tegenstander speelde met onze spelers, dus iedereen heeft even lang gespeeld: alle 16 spelers 60 minuten (eenmalig, geen aparte knop, want dit is niet standaard).

## Besluit 115 — "Vervanger nodig" gaat naar de coördinator; coördinator in de rondleiding
*Besloten 23 oktober 2026, na een voorbeeld. Gevonden bij het maken van de demostap: de app volgde Besluit 95 hier nog niet.*
- **Trainer kan niet (vervanger zoeken):** het bericht "Vervanger nodig" (met pushmelding) gaat naar de **teamleider en de coördinator van dat team**. Alleen als het team geen coördinator heeft, gaat het naar de **HO** (terugval, Besluit 95). Eerder ging het altijd naar teamleider en HO, en kreeg de coördinator niets.
- De teksten zeggen wie er gevraagd is ("teamleider en coördinator zijn gevraagd").
- Bij DCG verandert niets (geen coördinator: de HO krijgt het).
- **Rondleiding (hoofdstuk De club):** nieuwe stap "Trainer kan niet? De coördinator regelt het". Mark meldt zich echt af voor een training; Esther (coördinator) ziet het bovenaan haar Home met *Ik neem over* en *Afgelasten*, en het spoor "Wat er net gebeurde". Daarmee laat de rondleiding nu ook de coördinator zien (Besluit 95).

## Besluit 114 — De demo is één verhaal: een week bij de democlub
*Besloten 23 oktober 2026, na een voorbeeld. Wens van de initiatiefnemer: het verhaal van A tot Z kunnen vertellen, beginnend bij de ouder, en laten zien hoe alles in elkaar grijpt.*
- **Startscherm:** "Een week bij VV De Voorbeeldclub". Samen met het bestuur vink je aan wat ze willen zien: **Ouder, Trainer, Teamleider, Wedstrijddag, De club**. De **proloog** en het **slot** horen er altijd bij. "Opnieuw beginnen" zet de democlub terug en laat opnieuw kiezen.
- **Proloog in de ik-vorm, vanuit de HO:** "Als hoofd opleiding zag ik het elke week bij ouders …".
- **Twee kinderen lopen door het verhaal:** **Jesse** meldt netjes af (ziek), **Sem** vergeet het weleens (kaarten, "bel de ouders").
- **De handelingen zijn zichtbaar en gebeuren echt:** bij "Jesse is ziek" opent het afmeldvenster, *Ziek* licht op en **Volgende** tikt op *Afmelden*. Daarna zie je het overspringen: de chauffeur (Linda) krijgt een bericht, de trainer ziet "Jesse · Ziek", met rechts een spoor **"Wat er net gebeurde"**. Wordt een hoofdstuk overgeslagen, dan gebeurt de afmelding stil, zodat het verhaal verderop klopt.
- **Volgorde:** Proloog → Ouder (Jesse is ziek; de chauffeur hoort het vanzelf) → Trainer (het springt over; aanwezigheid; de regels doen de rest; ClubComm signaleert, de trainer beslist) → Teamleider (wie doet wat; berichten die aankomen) → Wedstrijddag (schema, score en speeltijd; de uitslag gaat vanzelf naar huis) → De club (in één oogopslag; inzicht; de club bepaalt de regels, ook modules) → Slot (veilig, samen ingericht).
- Vervallen stappen: "Het hele team bereiken" (aanmelden met QR) en "Modules aan of uit" (nu één zin in "De club bepaalt de regels").
- **Gevonden fout (meegenomen):** een chauffeur die alleen ouder is, zag het bericht "X rijdt niet mee" niet in de app (de ouderrol verbergt persoonlijke berichten van andere ouders, Besluit 79). Die berichten zijn nu gemarkeerd als rit-bericht en staan altijd bij de ouder. Zie `pilotlog.md`.

## Besluit 113 — Drie lagen: tabblad → venster → pagina (spelerskaart)
*◐ Deels herzien door Besluit 131: het venster staat in het midden vanaf 900 px (was 1100).*
*Besloten 23 oktober 2026, na een voorbeeld op telefoonformaat. Vraag van de trainer: zoveel mogelijk op één scherm, zoals in mijnrijlesplanner.*
- **Vaste regel voor elk scherm:** **tabblad** = wat je dagelijks ziet (lijsten, overzicht) · **venster** (van onder) = snel kijken of één ding doen, past op één scherm, daarna sta je weer op dezelfde plek · **pagina** (terug linksboven) = alles over één ding, lang of om te lezen. **Nooit een venster op een venster**; uit een venster ga je hooguit door naar de pagina ("Alles over … →").
- **Spelerskaart:** tik op een speler in een lijst (trainer: Spelers en Aanwezigheid; teamleider: Team) → venster met team, speeltijd, de cijfers (aanwezig, te laat, kaarten), de volgende activiteit, de ouders (bellen, appen, mailen) en de acties *Contact vastleggen* en *Ontwikkelgesprek*. Onderaan **Alles over [naam]** naar de spelerpagina. Een teamleider die geen spelerszaken volgt, ziet geen cijfers en acties (zoals op de pagina). Signalen openen nog steeds de pagina (daar hoort de hele geschiedenis bij).
- **Vegen om te sluiten:** elk venster heeft bovenaan een greep en gaat dicht als je het naar beneden veegt (vanaf de kop, of overal als de inhoud bovenaan staat). Het kruisje blijft.
- **Aangekomen bij X van N (23-10, tweede ronde):** onder je eigen bericht één regel; tik → venster met groepen: eerst **Nog niet aangekomen** (met bellen, appen, mailen), dan *Gelezen in de app*, *Pushmelding*, *E-mail*. De afzender telt niet meer mee (ook niet als hij zelf ouder in het team is).
- **Trainerkaart (HO, 23-10):** tik op een trainer in Rapport trainers of in *Alle trainers* → venster met team, KNVB en VOG, afgemeld/te laat/momenten, leerdoel en volgende moment, contact, *Wedstrijd bekijken*, *Training bekijken*, *Contact vastleggen*, *Volgen*; onderaan **Dossier van [naam]**. Het tabblad Trainers (kaartjes per traject) blijft zoals het is.
- **Laptop (23-10, na een voorbeeld):** vanaf 1100 px breed staat het venster in het midden (ronde hoeken, schaduw), zonder greep; sluiten met het kruisje, Esc of ernaast klikken. Op de telefoon blijft het van onder.

## Besluit 112 — Anoniem tellen welke schermen gebruikt worden
*Besloten 23 oktober 2026. Uit de app-controle (Besluit 111); doel: functie eerst, na de pilot weten wat echt gebruikt wordt.*
- De app telt per dag, per **rol** en per **scherm** hoe vaak het geopend is. **Geen namen**, dus niet terug te leiden naar een ouder of kind. Opnieuw tekenen van hetzelfde scherm telt niet.
- **Clubbeheerder → Home → Gebruik van de app (laatste 4 weken):** per rol de schermen, meest gebruikte bovenaan, met aantal keer en op hoeveel dagen. Alleen clubbeheerder en HJO zien dit.
- **Bewaartermijn een jaar** (elke zondagnacht opgeruimd). In de privacyverklaring: *"We tellen anoniem welke schermen gebruikt worden (per rol, zonder naam), om de app te verbeteren. Die telling bewaren we een jaar."*
- Techniek: tabel `schermgebruik`, functies `tel_scherm` en `schermgebruik_overzicht` (migratie 028).

## Besluit 111 — App-controle (normen uit het starterspakket van de trainer)
> **◐ Deels herzien door Besluit 120 (laptop met kolommen voor de schermen van de clubbeheerder); 122 (laptop: menu als kolom links)** (zie Register).
*Besloten 23 oktober 2026. ClubComm nagelopen met `docs/app-controle.md` (technieken, normen en ontwerpregels uit mijnrijlesplanner).*
- **Dubbel tikken telt één keer:** dezelfde knop binnen 0,35 seconde, of hetzelfde formulier binnen 1,5 seconde, doet maar één keer iets (geen dubbel bericht, geen twee blokken verder in het wisselschema). Snel op verschillende knoppen tikken blijft werken.
- **Beperk beweging:** staat die instelling op de telefoon aan, dan schuiven vensters en overgangen niet meer.
- **Kleur statusbalk = kleur kopbalk (wit):** geen blauwe strook meer boven de witte kopbalk (Android, Safari).
- **Inlogpagina:** ruimte voor de notch en de thuisbalk.
- **Grotere tekst (23-10, na een voorbeeld):** leestekst 16 px, grijze regels 14 px, onderregel in de kop 13 px.
- Meten welke schermen gebruikt worden: zie Besluit 112. Bewust niet nu: zwevende tabbalk, krimpende titel, laptop met twee kolommen.

## Besluit 110 — Verzamelen voor wedstrijden is clubbeleid, per leeftijd
*Besloten 23 oktober 2026. Herziet Besluit 108.*
- Hoe lang voor de aftrap een team er is, is **clubbeleid**, niet de keuze van een trainer: ouders weten bij elk team waar ze aan toe zijn.
- **Regels → Verzamelen voor wedstrijden**, in twee groepen: **O7 t/m O12** (standaard thuis 30, uit 60 minuten) en **vanaf O13** (thuis en uit **60 minuten**). Telt de speelvorm van het team (Besluit 106): het O12 talententeam van DCG speelt O13 en verzamelt dus altijd een uur van tevoren.
- **Trainer en teamleider** passen de tijd per wedstrijd aan (bijv. een verre uitwedstrijd), niet meer voor het hele team. De instelling per team uit Besluit 108 vervalt.
- **Wie stelt het in:** de clubbeheerder (Regels). Het hoort bij de organisatie (coördinator, Besluit 95), maar clubregels kan nu alleen de clubbeheerder opslaan; zie Nog te bespreken.

## Besluit 109 — Posities in procenten
> **◐ Deels herzien door Besluit 116: alleen de trainer ziet de procenten en minuten** (zie Register).
*Besloten 18 oktober 2026. Vult Besluit 106 aan.*
- Per speler zie je per positie welk **percentage van zijn gespeelde minuten** hij daar stond (*Rechtsback 60% (120') · Spits 40% (80')*), bij Speeltijd → *Posities dit seizoen*.
- Bij het kiezen van een speler voor een plek staan zijn twee meest gespeelde posities erbij (*rechtsback 60%, spits 40%*).

## Besluit 108 — Verzameltijd per team
> **◐ Deels herzien door Besluit 110 (geen instelling per team meer: clubregel per leeftijd)** (zie Register).

*Besloten 18 oktober 2026. Vult Besluit 92 aan.*
- Hoeveel minuten voor de aftrap het team verzamelt, stelt de clubbeheerder per team in (teampagina → *Teamtype en regels*): **thuis** en **uit**. Standaard thuis 30 en uit 60 minuten.
- **DCG, O12 talententeam:** thuis en uit **60** minuten (23-10; eerst thuis 45). De thuiswedstrijden van 7 en 28 november staan op 11:30 en 13:30.
- Geldt als voorstel bij elke nieuwe wedstrijd of oefenwedstrijd (trainer en teamleider); een tijd bij één wedstrijd pas je bij die wedstrijd aan.

## Besluit 107 — Elk bericht komt aan, en je ziet hoe; de teamleider zet oefenwedstrijden in
*Besloten 18 oktober 2026. Aanleiding: de trainer wist niet of zijn gesprek met de teamleider per pushmelding of e-mail aankwam, en bij Inzicht leek het alsof ouders niets lazen (ze lezen de e-mail en openen de app niet). In de gegevens bleek dat twee antwoorden in een gesprek bij niemand aankwamen: geen pushmelding en (volgens Besluit 57) geen e-mail. Herziet Besluit 57, vult 92 aan.*
- **De belofte: elk bericht komt aan, via een pushmelding of een e-mail, nooit via niets.** Lukt de pushmelding niet (uitgezet, of de telefoon is niet bereikbaar), dan gaat er een e-mail, **ook bij een antwoord in een gesprek**. Urgent blijft: altijd allebei. *Alleen in de app* (vinkje e-mail uit bij nieuws) blijft mogelijk.
- **Je ziet hoe het aankwam**, als een klein regeltje (zoals de vinkjes bij WhatsApp):
  - in een gesprek, onder je eigen laatste bericht: *"✓✓ Gelezen door Dorothee"*, of *"🔔 Pushmelding bij Dorothee"*, of *"✉ Gemaild naar Dorothee"*;
  - bij je eigen nieuwsbericht: *"Aangekomen bij 16 van 16 · 11 per e-mail · 5 met een pushmelding · 4 openden de app"*, met per persoon hoe.
- **Inzicht:** *Gelezen berichten per team* wordt **Berichten aangekomen per team** (pushmelding, e-mail of gelezen). Een ouder die de e-mail leest, telt niet meer als "niet gelezen".
- Geen keuze per bericht (*altijd ook mailen*): door de belofte is dat niet nodig. Niet bijhouden of een e-mail geopend is: dat klopt vaak niet (zie Afgewezen ideeën).
- **Oefenwedstrijd door de teamleider:** bij **Wedstrijd** staat **Oefenwedstrijd toevoegen**, met hetzelfde formulier als de trainer (thuis of uit, verzamelen, verzamelpunt, adres). De ouders krijgen een bericht, de trainer en de HJO een melding ter informatie.
- Techniek: de server (Edge Function *melding*) legt per bericht en per antwoord vast wie een pushmelding en wie een e-mail kreeg (rij *bezorgd*; alleen de server mag die schrijven, migratie 027).

## Besluit 106 — Eigen wisselschema voor selectieteams; speelvorm per team
> **◐ Deels herzien door Besluit 116: de timekeeper houdt het schema bij en slaat het op; minuten alleen voor de trainer** (zie Register).
*Besloten 17 oktober 2026. Aanleiding: het O12 talententeam van DCG speelt in de O13-competitie (11 tegen 11) en de trainer kiest zelf wie speelt (training, inzet, coachbaarheid, aanwezigheid). Vult Besluit 33, 39 en 60 aan.*
- **Speelvorm per team:** de clubbeheerder kiest op de teampagina *Speelt wedstrijden als* (bijv. O13, 11 tegen 11, 2 × 30 minuten). Dat bepaalt speelduur, aantal in het veld en de vaste taken: vanaf O13 een **vlagger** bij elke wedstrijd en bij thuiswedstrijden een **scheidsrechter** (geen spelbegeleider). Leeg = zoals de teamnaam.
- **Zelf maken of eerlijk voorstel:** bij Speeltijd kiest de trainer *Eerlijk voorstel* (zoals nu) of *Zelf maken*. Alleen waar de club afwijken toestaat (standaard: selectieteams). Breedteteams houden de eerlijke verdeling.
- **Zelf maken:** de trainer kiest de basiself op een veld in **1-4-3-3** (1 keeper, 2 rechtsback, 3 en 4 centrale verdedigers, 5 linksback, 6 controlerende, 8 rechter en 10 aanvallende middenvelder, 7 rechtsbuiten, 9 spits, 11 linksbuiten). Bij elke speler staat ter hulp hoe vaak hij deze week trainde en zijn minuten dit seizoen. **Inzet en coachbaarheid beoordeelt de trainer zelf; daar komen geen cijfers voor** (geen vergelijken, zie Afgewezen ideeën).
- **Wissels:** vooraf plannen (met een minuut) én tijdens de wedstrijd met één tik; de invaller neemt de plek over. Tijdens de wedstrijd tikt de trainer *Aftrap*, *Rust* en *Start 2e helft*, zodat de app de minuut zelf invult. Welke manier de trainer vooral gebruikt, laten we bewust open (zie Nog te bespreken).
- **Bijhouden:** minuten per speler per wedstrijd en over het seizoen (bij Speeltijd in minuten), en **minuten per positie** (*Posities dit seizoen*). Vastleggen gaat zoals in Besluit 85 (Einde wedstrijd, of vanzelf 2 uur na afloop).
- De keuze *Zelf maken* is van de staf van het team (de trainer kan hem zelf aan- en uitzetten); de speelvorm is van de clubbeheerder.

## Besluit 105 — Aanwezigheid: pas een kleur en signaal vanaf 6 keer gemeten
*Besloten 17 oktober 2026. Aanleiding: bij DCG telden in fase 1 maar 8 momenten (meten sinds 25-09); één keer afwezig gaf al oranje. Vult Besluit 15 en 86 aan.*
- **De teller blijft per fase** en begint bij een nieuwe fase opnieuw. **Heel seizoen** telt alle momenten van alle fases bij elkaar op (geen gemiddelde van de fases).
- **Minder dan 6 keer gemeten** in de gekozen periode (fase of seizoen): het percentage staat er wel, maar **grijs**, zonder groen/oranje/rood. Er komen dan ook **geen signalen** over aanwezigheid (speler in de rode zone, team onder de norm), en bij de trainer staat het kind niet bij *Vraagt aandacht*. Eén zin legt het uit: *"Nog maar 3 keer gemeten deze fase. Een kleur en signalen komen vanaf 6 keer."*
- **Wat wel meteen blijft werken:** kaarten (afmeldgedrag, per seizoen), langdurig afwezig, te laat komen en de patronen (vaste dag, reeks ziek/blessure).
- Het aantal (6) is een clubinstelling (`minMetingen`), standaard 6.

## Besluit 104 — Rol wisselen met één tik in de kop, met per rol wat er wacht
*Besloten 17 oktober 2026. Uit `docs/onderzoek/verbeterplan-gebruik-2026-10.md` (P1). Herziet de rolwisselaar uit Besluit 8.*
- **Wie meer dan één rol heeft**, ziet bovenaan onder de naam de huidige rol als knop (bijvoorbeeld *Trainer ▾ · clubnaam*). Eén tik opent een klein menu met al je rollen; één tik op een rol en je bent er.
- **Per rol staat erbij wat er wacht** (*1 wacht*, *3 wachten*: de regels bij *Actie nodig* of *Te doen* van die rol), en bij de huidige rol *nu*. Zo zie je zonder te wisselen of een andere rol iets van je vraagt.
- **Het profiel** heeft geen eigen rolwisselaar meer; daar staat alleen waar je wisselt. Het menu sluit bij een tik ernaast of met Escape.

## Besluit 103 — Automatisch bewaren in formulieren; Rollen opgeschoond
> **Aangevuld door Besluit 170**: de mensen staan per rol ingeklapt, met zoeken en een regel voor teams zonder trainer of teamleider.
*Besloten 17 oktober 2026. Uit `docs/onderzoek/verbeterplan-gebruik-2026-10.md` (P0 en P1). Vult Besluit 81 en 102 aan.*
- **Automatisch bewaren:** in lange formulieren wordt elk veld bewaard zodra je het verlaat. Het gaat om het begeleidingsmoment (voorbereiding, planningsgesprek, reflectiegesprek, eigen terugblik), de vragenlijst en reflectie van de trainer, de kennismaking en de notities over een trainer. In de hoek van het veld staat **"Bewaard ✓"**, en pas als de database het echt heeft; anders *"Bewaren…"* of *"Nog niet bewaard: geen verbinding?"*. Er verschuift niets op het scherm. De knop heet **Klaar**: die rondt het blok af (bijvoorbeeld de vragenlijst op "ingevuld"). Een venster sluiten of een andere knop tikken kost geen tekst meer. Bij een half ingevulde vragenlijst staat bij de trainer *"Je bent begonnen; je antwoorden zijn bewaard"*.
- **Open blokken blijven open:** wat je op een scherm hebt opengeklapt, blijft open als de app het scherm opnieuw tekent (bijvoorbeeld na een tik op *Bouw erbij*).
- **Rollen (clubbeheerder):** bovenaan **Persoon toevoegen** en **Mensen en hun rollen** (open). De rest staat als ingeklapte blokken eronder: clubnamen, rollen in gebruik, indeling in bouwen, profielen en taken per rol. De vinkjes in *Taken per rol* zijn groter (26 px).

## Besluit 102 — Snelle winsten uit het verbeterplan: dringend bovenaan, Observeren op de dag zelf, unieke knopnamen
*Besloten 17 oktober 2026. Uit `docs/onderzoek/verbeterplan-gebruik-2026-10.md` (snelle winsten 1–3). Vult Besluit 30, 34 en 97 aan.*
- **Dringend bovenaan:** op de Home van de HO staat een training zonder trainer (*"Trainer kan niet … nog geen vervanger"*) of een training die jij overneemt als eerste bij *Te doen*, niet meer onder Organisatie. In elk blok *Actie nodig* en bij *Te doen* staat een **rode regel altijd bovenaan**; verder blijft de volgorde gelijk.
- **Vandaag:** heeft de HO of TC vandaag een begeleidingsmoment in zijn werkgebied, dan staat bovenaan Home de knop **"Observeren: [trainer] · [tijd] · [veld]"** (één tik naar het A4), met eronder of de voorbereiding klaar is en *Moment openen*. Het moment staat dan niet nog eens bij *Deze week* (één keer, principe 10).
- **Unieke knopnamen:** elke interne knopnaam komt één keer voor; een bewuste vervanging wordt gemarkeerd. De tests falen bij een dubbele naam (oorzaak van de fout bij *Training plannen* op 10-10).

## Besluit 101 — Voorgesprek als voormeting: eigen vragen voor training en wedstrijd
*Besloten 10 oktober 2026. Herziet de vragenlijst vooraf uit Besluit 99 en 100.*
- **Het voorgesprek is een voormeting**, geen reflectie: de trainer informeert de begeleider hoe hij denkt (kennis van wat hij doet, zelfreflectie), zodat de begeleider weet waar hij op moet letten. Vragen over "wat neem je mee naar de volgende keer" horen in de nazorg (reflectie), niet vooraf.
- **Een training vraagt andere vragen dan een wedstrijd** (visie op leren): bij een training gaat het om de opbouw (leersituatie creëren: komt het voetbalprobleem vaak terug, herhaling, weerstand), de organisatie (veel voetballen, weinig wachten) en het bijsturen (leersituatie beïnvloeden). Bij een wedstrijd om wedstrijddoel en coachgedrag.
- **Training uitgebreid (8):** wat zag je in de laatste wedstrijd(en) · welk voetbalprobleem train je en waarom nu · wat moeten spelers beter herkennen en doen (5 W's) · hoe heb je de training opgebouwd · hoe zorg je dat spelers veel voetballen en weinig wachten · wanneer en hoe grijp je in, wat als het te makkelijk of te moeilijk is · wat wil je zelf oefenen · waar moet ik op letten en wanneer hoor je het. **Training kort (4):** wat moeten spelers vandaag leren · hoe heb je de training opgebouwd · waar wil je zelf beter in worden · waar moet ik op letten.
- **Wedstrijd uitgebreid (9)** blijft het voorgesprek van de HO-A, zonder de vervolgstap ("wat neem je mee"). **Wedstrijd kort (4)** zoals in Besluit 100.
- **Elke vraag hoort bij een onderdeel van het A4** (trainingsdoel, organisatie, leersituatie creëren, leersituatie beïnvloeden, coachgedrag, persoonlijk leerdoel). De begeleider ziet dat label bij elk antwoord, zodat een vaag antwoord meteen laat zien waar hij moet kijken. De trainer ziet alleen de vragen.

## Besluit 100 — Technisch coördinator, werkgebied per HO en TC, pakket "Alleen Trainers begeleiden"
> **◐ Deels herzien door Besluit 146** (tabbladen: HO = Home · Trainers · Teams · Berichten, TC = Home · Trainers · Berichten; Home met de week van de trainers).
> **◐ Aangevuld door Besluit 154** (het werkgebied geldt ook in de database voor kennismaking, reflectie, dossier en begeleidingsmomenten, niet alleen voor de notities).
> **◐ Deels herzien door Besluit 143** (overnemen uit het evaluatieformulier: de reflectie wordt begeleiderstekst in het moment, de trainer neemt hem zelf over).
*Besloten 10 oktober 2026, voor de test bij een tweede club (HO + TC, twee trainers, geen ouders). Vult Besluit 97, 98 en 99 aan.*
> **◐ Deels herzien door Besluit 101** (de vragenlijst vooraf: eigen vragen voor training en wedstrijd, als voormeting).
- **Werkgebied bij de rol.** De clubbeheerder kiest bij elke HO en technisch coördinator (TC) welke **bouwen** bij hem horen, of de hele club (standaard). Zo kan een club **twee HO's** hebben (bijvoorbeeld onder- en middenbouw, en bovenbouw). Wat je ziet en je signalen volgen je werkgebied; de focus-chips tonen alleen bouwen binnen je werkgebied. De bouwen zelf blijven per club instelbaar (Besluit 97).
- **Rol technisch coördinator (TC).** Hetzelfde begeleidingswerk als de HO (tabblad Trainers, traject, begeleidingsmomenten, A4, printen), alleen voor trainers in zijn werkgebied. De HO blijft eindverantwoordelijk (Besluit 98). Een bevestigde "trainer niet gekomen" gaat naar de TC van die bouw, anders naar de HO van die bouw.
- **Notities over een trainer** zijn gedeeld tussen de HO's en TC's **van dezelfde bouw**, zodat ze samen kunnen zien of een trainer door kan. Begeleiders van een andere bouw zien ze niet; de trainer nooit; de clubbeheerder (alleen app-beheer) ook niet. Dit wordt ook in de database afgedwongen (de bouw staat bij de notitie).
- **Pakket "Alleen Trainers begeleiden"** (club-instelling, Regels): voor clubs die alleen de begeleiding van trainers willen, zonder ouders, teamleiders en coördinatoren. HO en TC zien alleen Trainers en Berichten; de trainer ziet zijn begeleiding, Mijn ontwikkeling en Berichten. Alles over spelers, aanwezigheid, afmelden en ouders is uit. Dit is ook een los te verkopen pakket.
- **Vragenlijst vooraf per niveau van de trainer.** Niet elke trainer kan de uitgebreide vragenlijst aan. Bij het traject kies je het niveau: **kort** (4 eenvoudige vragen, standaard, voor starters en trainers zonder opleiding) of **uitgebreid** (de 9 vragen van het voorgesprek, voor ervaren trainers of trainers in opleiding). Per moment kun je het nog wisselen.
- **Evaluatieformulier overnemen.** Een evaluatie die op `/evaluatie` is ingevuld (op hetzelfde toestel) kan in een begeleidingsmoment worden overgenomen: voorgesprek, momenten en turven, gesprek, ontwikkelpunt en reflectie.
- **Gebouwd 10-10:** rol TC (clubbeheerder → Rollen → persoon → rol *Technisch coördinator*, werkgebied als bouw of potlood-knop bij de rol); werkgebied ook bij de HO; focus-chips, rapport, Te doen en de push "trainer niet gekomen" volgen het werkgebied. Notities gedeeld per bouw (migratie 025, ook in de database afgedwongen en getest). Regels → **Pakket**. Traject → *Vragenlijst vooraf: kort of uitgebreid*; per moment te wisselen. Begeleidingsmoment → Praktijk → *Overnemen uit het evaluatieformulier*. Tweede club ingericht (script `supabase/scripts/2026-10-10_tweede_club_trainers_begeleiden.sql`): HO + clubbeheerder, TC, één trainer met traject en het eerste moment (voorgesprek al ingevuld).
- **Nazorg duidelijker (aanvulling 10-10):** (a) **reflectieverslag van de trainer**: de drie vragen staan er al vóór het delen (wat heb ik geleerd over mijn coachgedrag, welk effect had mijn handelen op de spelers, in welke situatie pas ik mijn ontwikkelpunt toe), met *Bekijk wat de trainer ziet* (voorblok, observatie met ✓ / ~ / – en korte observaties, vier vakken, reflectie). (b) **Mijn eigen terugblik als begeleider** (hoe ging mijn begeleiding, bijvoorbeeld voor de HO-opleiding): apart bewaard en alleen zichtbaar voor de begeleiders van die bouw, nooit voor de trainer (scope `hoprive`). Bij overnemen uit /evaluatie komen de gespreksaantekeningen hierin.
- **Kleur bij stappen (aanvulling 10-10):** **groen vinkje = klaar** (de beloning bij afvinken; ook bij de vijf fasen van een begeleidingsmoment en een afgerond moment in het dossier), **blauw = bezig** (bijv. "Training 1 van 2"; was oranje), **grijs = open**. Oranje blijft voor iets dat echt blijft liggen (huisstijl: kleur alleen met betekenis). Een lichtgroene cirkel voor open stappen is bewust niet gekozen: dan wordt het verschil met "klaar" kleiner.
- **Trainers → Traject schoon (aanvulling 10-10):** bovenaan de knop **Traject toevoegen** (kies een trainer zonder traject). Per trainer één kaart: naam en team, het leerdoel, en de momenten van het plan als afvinklijst (eerst wedstrijden, daaronder trainingen; groen = klaar, blauw = gepland, grijs = open; tik = naar het moment). Geen ontwikkelpunt en geen uitlegtekst meer in de lijst.
- **Plannen vanaf de kaart (aanvulling 10-10):** in Trainers → Traject is een open moment (grijs *"Training · plannen"*) aan te tikken: je kiest een training (of wedstrijd) van het team uit de komende 6 weken, of een andere datum. Het moment wordt gekoppeld aan die activiteit en de trainer krijgt **meteen de vragenlijst** (kort of uitgebreid uit het traject): één bericht en een regel bij *Actie nodig*. Bij de HO staat het bij *Deze week* met "voorbereiding nog invullen" tot fase 1 klaar is. **Eén herinnering** aan de trainer de dag ervoor vanaf 17:00 als de vragenlijst nog open is (bericht in Berichten, met push of e-mail volgens zijn instelling; vanaf de server, ook als niemand de app opent). De TC mag de activiteiten van teams lezen (datum, tijd, veld; migratie 026). Trainingen van de tweede club ingericht uit het trainingsschema (JO15-1 ZA: ma, di, do 17:00–18:15, veld 2).
- **Rollen bij de clubbeheerder (aanvulling 10-10):** Rollen toont de TC bij *Rollen in gebruik* en heeft een lijst **Mensen en hun rollen** met *Persoon toevoegen* (ook als TC of HO, zonder team), zodat dit ook werkt in het pakket zonder tabblad Teams. Bij Teams → Staf een filter *TC*.
- **Een nieuwe club inrichten** gaat voorlopig via de initiatiefnemer en Claude (een script in de database). Een eigen account voor de **ClubComm-adviseur** (nieuwe club aanmaken, meerdere clubs) komt in december, zoals gepland (Openstaand).

## Besluit 99 — Trainers begeleiden via een traject, met de KNVB-begeleidingscyclus; tabblad Trainers
> **◐ Deels herzien door Besluit 143** (kennismaking, vragenlijst vooraf en reflectie schrijft alleen de trainer; een clubbeheerder zonder begeleidersrol heeft geen toegang tot het begeleidingsdossier).
> **◐ Deels herzien door Besluit 134** (moment verplaatsen of *niet doorgegaan*; de begeleider ziet straks de trainingen).
*Besloten 10 oktober 2026. Analyse: `docs/onderzoek/ho-begeleiding-trainers.md` (hand-outs KNVB HO-A bijeenkomst 2 en 3, vragenlijst voorgesprek). Herziet de standaard "2 + 2 per trainer" uit Besluit 95 en 97.*
> **◐ Deels herzien door Besluit 101** (de vragenlijst vooraf: eigen vragen voor training en wedstrijd, als voormeting).
> **◐ Deels herzien door Besluit 100** (vragenlijst kort of uitgebreid per niveau van de trainer; notities gedeeld met de TC van dezelfde bouw).
- **Volgen ≠ begeleiden.** Alle trainers staan in het rapport (afmeldingen, team, VOG). **Begeleiden gaat via een traject**: alleen voor trainers die willen, na een kennismaking, met een **plan per trainer** (bijvoorbeeld 1 wedstrijd + 1 training, of 2 + 2). Signalen over begeleiding alleen voor trainers in een traject, afgezet tegen hun eigen plan. Werkdruk = de som van de trajecten.
- **Begeleidingsmoment = de KNVB-cyclus in vijf fasen:** voorbereiding (HO) → planningsgesprek (de trainer vult de vragenlijst vooraf zelf in; samen leerdoel, focus HO, feedbackmoment) → praktijk (observatie) → reflectiegesprek (6 stappen, feed-forward, één ontwikkelpunt) → nazorg (reflectie trainer, verslag HO, volgend moment).
- **Observatie:** wedstrijd in drie delen (1e helft laatste 20 min · rust · 2e helft eerste 20 min); **training per voetbalvorm** (oefening).
- **Niet voetbalinhoudelijk = coördinatie:** VOG en registratie van het KNVB-diploma liggen bij de coördinator; de HO ziet ze.
- **Tabbladen HO:** *Home · Trainers · Teams · Inzicht · Berichten*. Planning is organisatie (coördinator); zonder coördinator staat Planning als knop in Teams. Tabblad Trainers: *Traject · Alle trainers · Scholing (later)*.
- **De trainer** ziet in zijn profiel *Mijn ontwikkeling* (traject, eigen vragenlijsten, verslagen, reflectie; niet de notities van de HO) en krijgt alleen een melding als hij iets moet doen.
- **Thema's en periodisering van de club:** nog niet. De club (de HO) werkt eerst haar visie en periodisering uit; daarna komt het in de app (Later / ideeën).
- **Kennismaking trainer (vragenlijst voor alle trainers, aanvulling 10-10):** "We willen je graag beter leren kennen." Geboortejaar (jonge trainers, VOG vanaf 18) · ervaring (sinds wanneer, leeftijden, breedte/selectie) · KNVB-diploma's (de coördinator controleert) · tijd en beschikbaarheid ("wisselend door studie, werk of gezin?", vrij veld, niet verplicht; **geen vragen naar kinderen of school**: vraag naar het gevolg, niet de reden) · **ambitie** (plezier · ontwikkelen · opleiding · doorgroeien) · waar wil je beter in worden, wat heb je van de club nodig. Eén uitnodiging bij de start, elk seizoen "klopt dit nog?", geen herinneringen. HO/TC en de trainer zien alles; de coördinator alleen tijd en diploma's; de teamleider niets. **Ambitie bepaalt het aanbod:** "plezier" krijgt geen traject en geen signalen. De **clubbeheerder kan de vragen aanpassen.**
- **Observatie zonder schaal (aanvulling 10-10):** geen 1–5. De KNVB-onderdelen zijn **aandachtspunten**: doelstelling past (beleid, team, leerdoel) · veilige leersituatie · beïnvloedt de leersituatie · pedagogisch passend · **organisatie en leertijd** (training). Tijdens de observatie koppel je een moment met één tik aan een aandachtspunt; in het gesprek staat per punt *wat je zag*. Groei tonen we als feiten ("vragen: okt 3×, mrt 9×") plus de woordenschaal op het leerdoel (nog niet · soms · meestal · bewust en vaak).
- **Leertijd-klok bij een training (optioneel, aanvulling 10-10):** knoppen *Spelen · Uitleg · Wisselen*; na afloop per voetbalvorm en totaal: effectieve leertijd %, uitleg %, wisselen %, langste uitleg, snelste overgang. Gebaseerd op de gouden trainingsprincipes (visie op leren voetballen, KNVB).
- **Observatie = één A4 (10-10, na feedback van een docent HO-A):** snel kijken, turven, korte notities; geen lange vragenlijst, geen cijfers. **Voorblok:** trainer · team · datum · thema · trainings- of wedstrijddoel · **persoonlijk leerdoel trainer** (je begeleidt de trainer, niet de training). **Tijdblok** (training): effectieve voetbaltijd · langste uitleg · gemiddelde overgang (in de app de leertijd-klok). **Vijf onderdelen** met **✓ zichtbaar · ~ deels zichtbaar · – niet zichtbaar** (leeg = niet op gelet) en een korte observatie: *training:* trainingsdoel · organisatie · leersituatie creëren · leersituatie beïnvloeden · pedagogisch handelen; *wedstrijd:* wedstrijddoel · leersituatie in de wedstrijd · coachgedrag · pedagogisch handelen, plus een turfvak Vraag/Directief/Correctie/Compliment per deel. **Vier vakken onderaan:** sterk zichtbaar · belangrijkste ontwikkelpunt (verplicht) · effect op spelers · afspraak volgende keer; die vormen het reflectiegesprek, het ontwikkelpunt gaat in het dossier. Logica: wat wil hij leren → hoe organiseert hij → komt het probleem terug → hoe beïnvloedt hij → effect → volgende stap.
- **Alles ook op papier (10-10):** sommige clubs willen niet dat trainers of de HO op hun telefoon kijken. Elk formulier voor het begeleiden (kennismaking, dossier, straks het begeleidingsmoment en de observatie) is **leeg en ingevuld te printen** of als PDF op te slaan.
- **Gebouwd 10-10 (deel 1):** tabblad **Trainers** voor de HO (*Traject · Alle trainers*, met focus per bouw en zoekveld; Planning als knop in Teams voor teams zonder coördinator; de coördinator houdt Planning). Werkdruk bovenaan (*in traject · momenten · gedaan*). **Dossier**: volgen (★), printen, kop (team, bouw, KNVB-diploma, VOG), **traject** (plan wedstrijden/trainingen, standaard selectie 2+2 en breedte 1+1, leerdoel, ontwikkelpunt, stand, aanpassen of afronden), **kennismaking** (ingevuld of uitnodigen), afmeldingen en contact (ingeklapt), **notities alleen voor de HO**. **Kennismaking**: de HO nodigt uit (één persoonlijk bericht per trainer, geen herinneringen); de trainer ziet op Home één regel (met "Later": 30 dagen weg) en vult de vragenlijst in; lege vragenlijst printen; de clubbeheerder past de vragen aan (Regels → Kennismaking trainer). **VOG en diploma**: Teams → Staf → naam → *VOG en diploma* (coördinator, of de HO als terugval); een VOG die binnen 2 maanden verloopt staat bij Te doen van de coördinator. **Database** (migratie 024): de kennismaking ziet alleen de trainer zelf en HO/clubbeheerder; het traject leest de trainer, schrijft de HO; notities alleen de HO.
- **Gebouwd 10-10 (deel 2):** het **begeleidingsmoment** (`begeleiding.js`). In het dossier: *Nieuw begeleidingsmoment* (kies een training of wedstrijd van het team, of een andere datum). Eén pagina met de **vijf fasen** als uitklapblokken met status (✓ klaar · ◐ bezig): voorbereiding (thema, doel, leerdoel, eigen doel HO) · planningsgesprek (*Vragenlijst sturen*: de trainer vult 9 vragen vooraf in op zijn Home; daarna leerdoel, focus HO, feedbackmoment) · praktijk · reflectiegesprek (de **vier vakken**, ontwikkelpunt verplicht; gaat ook naar het traject) · nazorg (*Delen met de trainer*: hij ziet voorblok en vier vakken, niet de notities, en vult 3 reflectievragen in; *Afronden*; *Volgend moment plannen*). **Observeren** staat bovenaan (vaste plek, ook op het veld): de punten van het A4 met ✓ / ~ / – en een korte observatie, bij een training de **leertijd-klok** (Spelen · Uitleg · Wisselen · Stop → effectieve voetbaltijd, langste uitleg, gemiddelde overgang), bij een wedstrijd **turven** per deel (Vraag · Directief · Correctie · Compliment). **Printen:** *A4 leeg*, *A4 ingevuld* en *Vragenlijst*, ook voor de trainer bij zijn verslag. Opslag: `begeleidMomenten` (scope `trainerdossier`) en `begeleidZelf` (scope `trainerzelf`); geen migratie nodig. Demo: Dennis Peters heeft een afgerond trainingsmoment en een geplande wedstrijd.
- **Gebouwd 10-10 (deel 3):** **Mijn ontwikkeling** in het profiel van de trainer (alleen als er iets is: traject, kennismaking of een moment). Toont plan en stand, leerdoel, ontwikkelpunt, de begeleidingsmomenten (gedeeld verslag met reflectie, vragenlijst vooraf, of alleen de datum als de HO het nog voorbereidt), de eigen kennismaking (aanpassen kan) en *Printen*. Niet de notities van de HO. Geen extra tabblad en geen extra melding: wat de trainer moet doen staat al op zijn Home. Op de Home van de HO staan geplande begeleidingsmomenten bovenaan *Deze week*. Hulpteksten noemen "de trainer" in plaats van "hij".
- **Bouwvolgorde:** (1) tabblad Trainers, traject, dossier, werkdruk · (2) begeleidingsmoment met de vijf fasen (het evaluatieformulier verhuist; `/evaluatie` blijft los) · (3) Mijn ontwikkeling · (4) later: periodisering, scholing, rol technisch coördinator.

## Besluit 98 — Verantwoordelijkheid: iedere rol doet zijn eigen werk, de laag erboven is het vangnet
*Besloten 10 oktober 2026. Vult Besluit 95 en 97 aan.*
- **Geen controle, maar opschaling.** Niemand controleert een ander. Iedere rol doet zijn eigen werk; de laag erboven ziet iets pas als het blijft liggen of ertoe doet (principe 4 en 10).

| Rol | Soort | Doet zelf | Schaalt op naar … als |
|---|---|---|---|
| Ouder | – | afmelden, meehelpen | – |
| Teamleider | helpend | ouders, wedstrijden, taken | coördinator: aanmelding 48 uur blijft liggen |
| Trainer | uitvoerend | spelers, aanwezigheid, ontwikkeling | coördinator: speler verbetert niet na het bellen (gesprek met ouders) |
| Coördinator | regelend | organisatie van zijn bouw | HO: zaak blijft 14 dagen liggen; trainer niet gekomen (bevestigd) |
| HO / TC | begeleidend | trainers beter maken | bestuur: clubbesluit |
| Clubbeheerder | technisch | de app laten werken | ClubComm-adviseur |

- **Eindverantwoordelijk:** de **HO** voor de voetballijn (trainers, opleiding, teamindeling); de **coördinator** voor de organisatie van zijn bouw; **het bestuur** voor de hele jeugd (clubbesluit en privacy).
- **Zonder coördinator** neemt de HO de organisatie over (terugval); dan lijkt hij verantwoordelijk voor alles, maar dat komt door de terugval.
- **De organisatielijn heeft in de app geen bovenste rol:** een organisatiezaak die vastzit gaat naar de HO. Bewust zo gelaten (principe 10); een meekijkende rol "bestuur (jeugdzaken)" staat bij Later / ideeën.

## Besluit 97 — Bouwen, werkgebied en focus, signalen die ertoe doen, trainersdossier
> **◐ Deels herzien door Besluit 99 (traject per trainer in plaats van 2 + 2; tabblad Trainers; VOG en diploma bij de coördinator)** (zie Register).
> **◐ Deels herzien door Besluit 100** (werkgebied bij de rol gebouwd; rol technisch coördinator; twee HO's mogelijk).
*Besloten 10 oktober 2026. Analyse: `docs/onderzoek/ho-werkgebied-en-signalen.md`. Vult Besluit 12, 21, 25, 53, 93 en 95 aan.*
- **Bouwen als vaste indeling van de club**, los van coördinatoren. Standaard (KNVB): Mini's O6–O7 · Onderbouw O8–O12 · Middenbouw O13–O15 · Bovenbouw O16–O19. De **clubbeheerder past de indeling aan** (Rollen → Indeling in bouwen). Alle rollen gebruiken dezelfde indeling; overzichten hebben drie lagen: club → bouw → team of trainer.
- **Werkgebied** (stelt de clubbeheerder in bij de rol: bijvoorbeeld TC bovenbouw) bepaalt je signalen. **Focus** (kies je zelf met chips bovenaan, de app onthoudt het op je telefoon) bepaalt alleen wat je ziet. Signalen buiten je focus staan als één regel: *"2 signalen buiten je focus"*. Zo kan de HO focussen zonder iets te missen.
- **Signalen alleen als het ertoe doet:** een afwijking over een periode, nooit een losse gebeurtenis (team twee fases onder de norm, begeleiding loopt achter, nieuwe trainer na 4 weken zonder kennismaking, open ontwikkelpunt). Gebundeld vanaf 3, verdwijnt als het is opgelost, geen pushmelding voor HO/TC.
- **Uitzondering pushmelding:** een **bevestigde** "trainer niet gekomen" geeft één pushmelding aan wie die trainer begeleidt: de TC van die bouw, anders de HO.
- **Trainersdossier** per trainer: kop (team, bouw, sinds, **KNVB-diploma, VOG**), begeleiding dit seizoen (leerdoel, ontwikkelpunt, stand: 2 observaties training en 2 wedstrijd, voortgangsgesprek in februari), tijdlijn (observaties met het **evaluatieformulier**, gesprekken, contact, afmeldingen). Zichtbaar voor HO en TC van die bouw, en **de trainer ziet zijn eigen dossier** (voor zijn ontwikkeling), behalve persoonlijke notities van de HO. Bewaartermijn na vertrek nog vast te stellen.
- **Volglijst:** de HO of TC zet trainers op "volgen" (bijvoorbeeld nieuwe trainers); die staan bovenaan zijn rapport.
- **Werkdruk zichtbaar:** "22 trainers in je werkgebied · 88 observaties · 14 gedaan".
- **Gebouwd 10-10 (stap 1 en 2):** clubbeheerder → Rollen → *Indeling in bouwen* (naam, van, tot en met; overlap wordt geweigerd; terug naar de KNVB-standaard). HO: chips *Alles · Mini's · Onderbouw · …* op Home en in het rapport (alleen bouwen met teams; onthouden op de telefoon); Te doen en Deze week volgen de focus, signalen buiten de focus staan als één regel; rapport Trainers per bouw met teams, trainers en gemiddelde aanwezigheid in de kop.
- **Gebouwd 10-10 (stap 3), trainer niet gekomen:** is er de ochtend na een training (12 uur na afloop, zodat de trainer 's avonds nog kan invullen; tot 14 dagen terug) geen aanwezigheid, geen afmelding van de trainer, geen vervanger en is ze niet afgelast, dan staat bij **Te doen** van de coördinator (terugval: HO) *"O9-1 di 14 okt: geen aanwezigheid opgenomen · Trainer niet gekomen?"* (vanaf 3 gebundeld). Twee knoppen: **Trainer was er niet** (telt mee, met toelichting; één pushmelding aan de HO, niet aan jezelf) of **Wel geweest, aanwezigheid vergeten** (verdwijnt, telt niet). Over jezelf als trainer krijg je de vraag niet. De taak in de takenlijst heet nu "Bevestigen dat de trainer niet kwam" (standaard: coördinator).
- **Bouwvolgorde (vervangt die van Besluit 95):** (1) bouwen als clubindeling · (2) focus voor de HO, rapport Trainers per bouw · (3) trainer niet gekomen (app signaleert, coördinator of HO bevestigt, push) · (4) trainersdossier en module Trainers begeleiden met het evaluatieformulier, volglijst, werkdruk · (5) rol technisch coördinator met werkgebied · (6) de nieuwe signalen, stap voor stap.

## Besluit 96 — Eén aanspreekpunt: de clubbeheerder (van de club) en de ClubComm-adviseur (van ons)
> **◐ Deels herzien door Besluit 120 (Inrichten met startlijst voor de clubbeheerder, Mijn clubs voor de adviseur)** (zie Register).
*Besloten 10 oktober 2026. Vult Besluit 12 en 95 aan.*
- **Clubbeheerder:** **één persoon per club** die aan de knoppen van ClubComm draait (rollen, taken, modules, regels, seizoen). Dat kan de voorzitter zijn, een coördinator of de verenigingsmanager; vaak een dubbele rol. Hij is het **enige aanspreekpunt** van de club voor ClubComm, zodat er altijd één communicatielijn is.
- **ClubComm-adviseur** (van ons, de aanbieder; naar het voorbeeld van de verenigingsadviseur van de KNVB): biedt ClubComm aan, richt de app samen met de clubbeheerder in, leert het hem aan en is zijn vaste contact. Loopt de clubbeheerder ergens tegenaan of wil de club iets aanpassen, dan belt hij de ClubComm-adviseur en gaan ze samen in gesprek.
- **Piramide van rollen** (voor het spoorboekje): ClubComm-adviseur ↔ clubbeheerder → HO → technisch coördinator → coördinatoren → trainers en teamleiders → ouders → spelers.
- Niet gekozen: "clubmanager" (botst met bestaande functies bij clubs en lijkt te veel op onze eigen naam) en "ClubComm-manager" of "ClubComm-coach" (botst met de taak trainer-coach).

## Besluit 95 — Twee lijnen: voetbal (HO) en organisatie (coördinator)
> **◐ Deels herzien door Besluit 96 (clubbeheerder en ClubComm-adviseur), 97 (bouwen, focus, dossier; nieuwe bouwvolgorde), 99 (traject per trainer in plaats van 2 + 2 voor iedereen)** (zie Register).
*Besloten 10 oktober 2026. Uitwerking en bronnen: `docs/onderzoek/taken-per-rol.md`. Vult Besluit 12, 21, 25 en 34 aan.*
- **Voetballijn:** de HO (= HJO, naam per club) maakt de trainers beter. Hij is een **mentor die in rapporten kijkt**: hij blijft geïnformeerd, zoekt zelf op en krijgt geen stroom meldingen over organisatie. De **trainer valt onder de HO**.
- **Technisch coördinator** (optioneel, per bouw): ondersteunt de HO en kan ook observaties en gesprekken met trainers doen. Komt in een latere stap.
- **Organisatielijn:** de **coördinator** coördineert: rooster, staf, aanmeldingen, afgelasten, clubberichten, communicatieplan, vervangers. Het beste is **één coördinator per bouw** (onder-, midden-, bovenbouw). De **teamleider valt onder de coördinator** en is de eerste lijn naar de ouders.
- **De teamleider beoordeelt de trainer niet**: hij registreert niet of de trainer kwam en voert geen gesprek met hem. Merkt een ouder dat de trainer er niet is, dan geeft de teamleider dat alleen door.
- **Eigenaar en terugval per taak:** geen coördinator, dan doet de HO het (ook clubberichten). Geen HO, dan wijst de clubbeheerder iemand aan. De club kan alles aanpassen.
- **Clubbeheerder** zorgt dat de app werkt; de **ClubComm-adviseur** (Besluit 96) richt de app met hem in en leert het hem aan (stappenplan in het voorstel).
- **Gesprekken met trainers** (HO of technisch coördinator): standaard per seizoen **2 observaties bij een training en 2 bij een wedstrijd**, elk met een nagesprek, plus een **voortgangsgesprek rond februari** (gaan club en trainer door?). De club kan het aantal aanpassen. **Teamindeling:** HO samen met de trainer.
- **Trainer niet gekomen:** de app signaleert ("geen aanwezigheid opgenomen"), de coördinator of de HO bevestigt, het gesprek voert de HO.
- **Bouwvolgorde:** (1) nieuwe standaard per taak · (2) Home van de HO en rapport Trainers per lichting en team, in- en uitklapbaar · (3) signaal "geen aanwezigheid opgenomen" · (4) module Trainers begeleiden · (5) technisch coördinator, aanwijzen bij een ontbrekende HO, oefenstof en bijeenkomsten.
- **Stap 2 (10 oktober), Home van de HO:** alleen voor de rol HO (de coördinator houdt zijn eigen Home). Bovenaan teams · trainers · aanwezig. **Te doen:** trainers die aandacht vragen (vanaf 3 gebundeld in één regel), clubbesluit, spelerzaken die bij de coördinator blijven liggen (één regel). **Deze week:** één regel per dag ("Morgen · 16 wedstrijden (7 thuis)"), tik → thuiswedstrijden open, uitwedstrijden en trainingen ingeklapt, met de trainer erbij. **Rapporten:** *Trainers* (per lichting in- en uitklapbaar; open waar iets speelt; filter "Vraagt aandacht"; per trainer afgemeld, te laat, niet gekomen, afgelast en de aanwezigheid van het team) en *Teams* (Inzicht). **Organisatie:** alleen voor teams zonder coördinator, als eigen blok onderaan. Geen blok "Ter informatie" meer voor de HO (principe 10). De rondleiding van de demo is bijgewerkt.
- **Stap 1 (10 oktober), nieuwe standaard:** naar de coördinator: planning aanpassen (naast de trainer), clubberichten en afgelasten, teams zonder staf, signalen afdoen en langdurig afwezig (naast de trainer), toelichting bij afmelden. Naar de HO: trainers volgen en gesprekken. De teamleider-profielen bevatten "trainer niet gekomen" niet meer. Zonder coördinator doet de HO dit alles via de terugval, zoals nu bij DCG.

## Besluit 94 — Training afgelasten met eigen toelichting
> **◐ Deels herzien door Besluit 95 (de HJO-knop Afgelasten ligt nu bij de coördinator)** (zie Register).
Aanleiding: de trainer wilde een training afzeggen met een eigen uitleg (blessures, ziekte, rust voor het voetbalkamp); dat kon alleen met een tweede, los bericht.
- Bij **Planning aanpassen → Training afgelasten** staat een veld **"Toelichting voor de ouders (mag leeg)"**. Die tekst komt onder de vaste zin (*"Training van … gaat niet door."*) in **hetzelfde bericht**: ouders krijgen één urgente melding.
- Het onderwerp is nu *"Training [datum] gaat niet door"* (was "Wijziging in de planning"), zodat de pushmelding meteen zegt wat er is.
- De HJO-knop **Afgelasten** blijft voor de hele club (velden afgekeurd, onweer); een teamkeuze doet de trainer of teamleider.

## Besluit 93 — Evaluatieformulier praktijkbegeleiding coach (testcase, mijnclubcomm.nl/evaluatie)
> **◐ Deels herzien door Besluit 95 (wordt later de module Trainers begeleiden in de app), 97 (in het trainersdossier)** (zie Register).
Testcase: de initiatiefnemer begeleidt als HO (KNVB-opleiding) een coach van een andere club. Losse pagina, geen onderdeel van de app en geen login.
- **Opbouw volgens de bijeenkomst:** gegevens · afspraak uit het voorgesprek (leerdoel, focus HO, feedbackmoment) · **observatie** in drie delen (1e helft laatste 20 min, rust/kleedkamer, 2e helft eerste 20 min): snel notities tikken, tijd erbij, met labels (bewust stil, te snel gecoacht, effect op spelers, voetbalprobleem) · **evaluatiegesprek** in 6 stappen, met je eigen notities bij de juiste stap · **één concreet ontwikkelpunt** (verplicht voor de PDF) · **reflectie trainer** (4 vragen, mag later; lege vragen krijgen schrijflijnen in de PDF).
- **Observatie objectief (8-10):** per moment minuut · soort (**Vraag, Directief, Correctie, Compliment**) · wat de coach zegt of doet (zo letterlijk mogelijk) · wat de spelers daarna doen. Geen oordelende labels meer ("bewust stil", "te snel gecoacht"): dat oordeel hoort in het gesprek. Telling per deel staat bij stap 2 en 5, "wat de spelers deden" bij stap 3; in de PDF als tabel. Kloktijd en "alleen op dit toestel" niet meer zichtbaar.
- **Vragen herzien (8-10):** voorgesprek nu ook met *voetbalprobleem* en *gewenst spelersgedrag (2 à 3 signalen)*. Gesprek: 1 Eerste gevoel · 2 Leerdoel (het leerdoel staat erboven, met de telling; "wat veranderde er na de rust?") · 3 Effect op spelers · 4 Voetbalinhoud (probleem en signalen erboven) · 5 Feedback HO ("…en waar zag ik iets anders?") · 6 Volgende stap → één ontwikkelpunt. Extra vraag: *"Wat had je meer of anders van mij nodig?"* (feedback op de begeleiding, alleen in de PDF als ingevuld). Reflectie trainer van 4 naar 3 vragen (laatste: in welke situatie pas ik mijn ontwikkelpunt toe). "Docenten" uit de tekst.
- **Observatieformulier op papier (8-10):** knop *Observatieformulier (papier)* bij Observatie drukt een leeg A4-formulier af (of als PDF om te delen met medecursisten): per deel een tabel (minuut · soort omcirkelen V D C Co · coach zegt of doet · spelers doen daarna), een turfvak per helft en een turftabel voor het gewenste spelersgedrag (wel/niet per helft). Staan leerdoel en signalen al in het voorgesprek, dan worden die meegeprint. Geen ontwikkelpunt nodig.
- **Geen zelfbeoordeling** van de coach (geen tijd in de bijeenkomst). Wel een optionele HO-schaal op het leerdoel: nog niet · soms · meestal · bewust en vaak. Geen algemeen rapportcijfer.
- **PDF / printen:** één nette A4 (2 pagina's).
- **Rode draad:** bij een nieuwe evaluatie staat het vorige ontwikkelpunt bovenaan als "vorige afspraak"; eerdere evaluaties terug te vinden.
- **Privacy:** alles blijft alleen op het toestel (geen server, geen namen in de code), pagina niet vindbaar in zoekmachines. De PDF is het bewaarexemplaar.
- Werkt het, dan kan het later een module in ClubComm worden (trainers begeleiden, bijv. door een TC of HJO).

## Besluit 92 — Oefenwedstrijd: thuis of uit, verzamelen, verzamelpunt en adres
> **◐ Deels herzien door Besluit 107 (ook de teamleider zet een oefenwedstrijd in), 108 (standaard verzameltijd per team)** (zie Register).

- Bij **Planning aanpassen → Oefenwedstrijd toevoegen** kies je **thuis of uit**, een **verzameltijd** (leeg = half uur voor de aftrap thuis, een uur uit), een **verzamelpunt** en bij uit het **adres** van de tegenstander (met adres aanvullen). Bij uit geen veld.
- De ouder ziet het in de weekplanning op het kaartje (*"Oefenwedstrijd · uit bij SCPB"*, verzamelen bij …, adres met routeknop), in het bericht, en een uit-oefenwedstrijd staat ook bij **Vervoer**.
- **Oefenwedstrijd aanpassen** op de pagina van de wedstrijd (trainer of teamleider), met bericht aan de ouders.
- Berichten over de planning zijn alleen nog **urgent** bij afgelasten of verplaatsen, of als het om vandaag of morgen gaat (een oefenwedstrijd over een week is niet urgent).
- Typt iemand bij het verzamelpunt zelf "bij …", dan zet de app er niet nog een keer "bij" voor.

## Besluit 91 — Aanwezigheid: alleen dagen die nog iets vragen, met adres
- De dagenbalk in **Aanwezigheid → Opnemen** toont alleen vandaag en later, en eerdere dagen **zolang de aanwezigheid nog in te vullen is** (standaard tot 48 uur na de start). Dagen die niet meer kunnen, verdwijnen; terugkijken kan bij Overzicht en op de spelerpagina.
- Bij een activiteit of uitwedstrijd staat onder de titel het **adres met routeknop**, ook op de Home van de trainer (Besluit 90).

## Besluit 90 — Adres en verzamelpunt zichtbaar waar de ouder kijkt
Aanleiding: een ouder vroeg waar ze moesten verzamelen voor de strandtraining; het adres stond wel in de app, maar alleen op de detailpagina.
- **Op het kaartje** (Home en Planning) van een activiteit of uitwedstrijd staat het adres met een speldje; tikken opent de route.
- **In de berichten** (aankondiging, herinnering, aanpassing) staat het verzamelen en het adres ("Adres: …", telefoons maken dat vaak zelf aantikbaar); in de app staat onder zo'n bericht ook de routeknop.
- **Nieuw veld "Verzamelpunt"** (mag leeg), bij een activiteit en bij een wedstrijd (teamleider): *"Verzamelen 09:45 bij de trap naast paviljoen Zuid"*.
- **Activiteit aanpassen:** een geplande activiteit kan de trainer of teamleider nu aanpassen (verzamelen, verzamelpunt, plaats, adres, toelichting), met een bericht aan de ouders (aan te vinken).

## Besluit 89 — Demo met rondleiding voor besturen, alleen op uitnodiging
> **◐ Deels herzien door Besluit 95 (de rondleiding moet de coördinator en de HO nog laten zien)** (zie Register).
> **◐ Deels herzien door Besluit 114: de rondleiding is één verhaal met hoofdstukken die het bestuur kiest** (zie Register).
*28-09. SCPB en AS80 vroegen om een demo; de initiatiefnemer laat besturen (vooral voorzitters) zien wat elke rol doet.*
- **Adres:** `mijnclubcomm.nl/demo`. **Alleen op uitnodiging:** inloggen zoals in de echte app (e-mail + code); alleen adressen op de toegangslijst (tabel `demo_toegang`, migratie 023) krijgen een code. Anderen zien "Alleen op uitnodiging". Toevoegen of weghalen: zie `supabase/scripts/2026-09-28_demo_toegang_beheerder.sql`.
- **De oude open demo (`?demo`) is dicht** op de echte website; alleen op de eigen computer werkt hij nog (automatische tests, schermafbeeldingen voor de handleidingen).
- **Alleen verzonnen gegevens:** democlub "VV De Voorbeeldclub", verzonnen tegenstanders en sportparken. De demo draait in de browser en schrijft nooit naar de database.
- **Rondleiding voor de laptop:** links de app op telefoonbreedte, rechts een vast uitlegpaneel (± 40%) met "Je kijkt nu als" (kleur per rol), stap x van n, titel en uitleg in grote letters, Vorige/Volgende en alle stappen per hoofdstuk (klik = springen). Een **gele rand** omlijnt het besproken onderdeel; niets wordt afgedekt of donker gemaakt. Pijltjes of een presentatieklikker: vorige/volgende; Esc: vrij rondkijken, knop "Rondleiding" opent hem weer. Op een smal scherm staat de uitleg onderin.
- **Volgorde: één week rond een wedstrijd** (15 stappen): start → ouder (home, afmelden in 3 tikken, vervoer) → trainer (home, aanwezigheid, wedstrijddag) → teamleider (taken, team bereiken) → wat vanzelf gaat (berichten) → club/HJO (te doen, inzicht) → beheer (regels, modules) → afsluiting (privacy, samen inrichten). De coördinator komt niet apart aan bod.
- **Elke stap zet zelf de juiste stand klaar** (rol, scherm, venster), ook na vrij rondklikken of terugspringen. Een automatische test loopt alle stappen af en controleert dat de gele rand het onderdeel vindt (Besluit 88).
- **Aanvulling 10-10: snel wisselen.** Bovenaan het profiel (alleen in de demo) staat *Demo · snel wisselen*: één tik op bijvoorbeeld *Peter · HJO* of *Esther · Coördinator* en je kijkt direct als die persoon in die rol, zonder inlogscherm of code.
- De code van de app is, zoals bij elke website, openbaar te downloaden; de toegangslijst houdt de demo uit het zicht, niet de code geheim. Vóór de link wordt rondgestuurd: merkaanvraag (BOIP) en gesprek Octrooicentrum (Openstaand).

## Besluit 88 — Vangnet: automatische tests en bewaking
*Voorstel 27-09, akkoord gebruiker. Doel: in oktober veilig blijven aanpassen vóór de wedstrijden van fase 2.*
- **Automatische tests in het project** (map `tests/`), bij elke wijziging vanzelf op GitHub (GitHub Actions, "Tests"). Rood = niet samenvoegen met `main` (en dus niet online zetten).
  - **Automaat:** de regels van de server (Besluit 77) laden en draaien zonder fouten, op de demo én op een kleine club zoals DCG.
  - **Doorklikken per rol:** elk account, elke rol, elk tabblad en elke keuzeknop; geen foutmeldingen en geen "undefined" of "NaN" op het scherm. In de demo én in een nagebootste echte club (teamnaam ≠ teamcode, weinig spelers, geen telefoonnummers, eerst leeg).
  - **Belangrijke handelingen:** rooster instellen (Besluit 87), afmelden door een ouder en dat het wordt opgeslagen.
  - Lokaal draaien: `npm test`.
- **Bewaking:** een gratis dienst (UptimeRobot) kijkt elke 5 minuten of mijnclubcomm.nl werkt én of de automaat het laatste half uur heeft gedraaid (databasefunctie `gezondheid`, migratie 022; tijdens de nachtrust altijd goed). Zo niet, dan krijgt de beheerder een mail.

## Besluit 87 — Trainingsrooster: per dag eigen tijd en veld, ingangsdatum, veilig bijwerken
- **Per dag:** in "Rooster wijzigen" (Planning → Weekrooster en veldindeling, of de teampagina) staat per dag een eigen van, tot en veld. Vink je een dag aan, dan neemt die de tijd en het veld van de vorige dag over.
- **Vanaf:** een ingangsdatum (standaard morgen; bij een eerste rooster vandaag). Trainingen daarvoor blijven zoals ze zijn.
- **Veilig bijwerken (was: alles weggooien en opnieuw maken):** trainingen uit het rooster krijgen alleen de nieuwe tijd/veld, met behoud van afmeldingen en afgelast. Afgelaste, verplaatste en zelf toegevoegde trainingen (Planning aanpassen) blijven met rust; een verplaatste training komt ook niet terug op de oude dag. Valt een dag weg terwijl er al afmeldingen op staan, dan vraagt de app eerst.
- **Bericht aan de ouders** (aan te vinken, standaard aan): *"Nieuw trainingsrooster vanaf …"* met het nieuwe rooster, alleen als het team al een rooster had.
- Geldt ook voor "Rooster voor meerdere teams" en de Excel-import.

## Besluit 86 — Trainersportaal: elk scherm één taak; alle teamleiders zichtbaar
> **◐ Deels herzien door Besluit 105 (Vraagt aandacht pas vanaf 6 keer gemeten)** (zie Register).

- **Spelers = wie is dit kind:** op naam, zonder cijfers. Per kind: keeper, of het de volgende keer niet komt, en de stand van het ontwikkelgesprek.
- **Aanwezigheid → Overzicht = de cijfers (de enige plek):** teamcijfer met de norm van het teamtype (selectie 90%, breedte 80%, zoals vastgelegd), dan **"Vraagt aandacht"** (onder de norm, kaarten of langdurig afwezig); de rest van het team ingeklapt. Ook zo op de teampagina van de HJO.
- **Spelerpagina:** "Geschiedenis" wordt **"Uitzonderingen"**: alleen afgemeld, te laat, niet afgemeld en langdurig ("aanwezig" is de norm). Erboven één zin: *"13 van de 17 keer er · 2× ziek, 1× familie"*. Kaarten staan als label bij de activiteit; de aparte kaartenlijst en de grafiek met redenen zijn weg.
- **"Deze fase" wordt "Fase 1 · 19 aug – 30 okt"** (uit de clubinstellingen). Percentages beginnen per fase opnieuw; kaarten tellen per seizoen.
- **Staf op de teampagina (HJO):** alle trainers en alle teamleiders van een team staan in een lijst, met "Weghalen" en "+ Teamleider erbij". Voorheen zag je maar één teamleider (bij DCG: Inge ontbrak, terwijl ze wel teamleider is).

## Besluit 85 — Wedstrijddag: alles wordt vastgelegd, niemand valt tussen wal en schip
Uit de generale repetitie van 26-09 (zie `pilotlog.md`):
- **Eén eindknop.** "Einde wedstrijd: uitslag opslaan" legt meteen ook vast: de **speeltijd** uit het wisselschema (wie toch niet kwam, telt niet mee) en de **aanwezigheid** (wie niet afmeldde = aanwezig; de trainer kan het aanpassen bij Aanwezigheid). De aparte knop "Wedstrijd klaar: bevestigen" is weg.
- **De server doet het ook:** 2 uur na afloop legt de automaat aanwezigheid en speeltijd vast, ook als er geen doelpunten zijn bijgehouden (de uitslag blijft dan open staan, want 0-0 of niet bijgehouden weet de app niet).
- **Afmelding na het wisselschema:** op de wedstrijddag (en de dag ervoor) staat bij de trainer in "Actie nodig": *"Wisselschema klopt niet meer: Emre komt niet"*. De timekeeper ziet een oranje regel: *"Let op: Emre komt niet meer. Vraag de trainer het schema aan te passen."*
- **Vervoer:** wordt een kind afgemeld dat met iemand anders meerijdt, dan krijgt die chauffeur een persoonlijk bericht (*"Emre rijdt za 3 okt niet mee"*). Zegt de chauffeur de rit af, dan krijgt de ouder van het kind een bericht.

## Besluit 84 — Eerst de pilot bij DCG afmaken, daarna een tweede club (SCPB)
- SCPB heeft gevraagd de app te mogen uitproberen. We maken **eerst de pilot bij DCG volledig af**, inclusief de wedstrijden van fase 2, zodat we niet steeds tussen clubs hoeven te schakelen. Planning: zie Openstaand in `docs/productie-en-groei.md`; SCPB naar verwachting **januari 2027**.
- **De eerste clubs richt de initiatiefnemer persoonlijk in** (uitleggen, pitchen, samen inrichten). Een stappenplan waarmee clubs het zelf doen, komt pas bij veel clubs.
- Straks nodig: een rol **boven de clubs** (ClubComm-beheerder: clubs aanmaken, wisselen, helpen inrichten) en één account bij meerdere clubs. In de pilotfase mag die rol meekijken in een club om te helpen; dat komt in de verwerkersovereenkomst met de club.
- Tot die tijd bouwen we alles wat per club verschilt als **instelling** (niet vast in de app), zodat meerdere clubs later een kleine stap is.
- Bescherming: merknaam vastleggen en advies van een octrooigemachtigde vóórdat een andere club uitgebreid meekijkt (software is in Europa zelden te patenteren; openbaar maken vóór een aanvraag maakt die onmogelijk).

## Besluit 83 — Zien wie pushmeldingen aan heeft; de teamleider spreekt ouders aan
- Het systeem voor berichten blijft zoals het is: nieuws per mail (vangnet voor wie geen pushmeldingen heeft), gesprekken via push. Om zeker te zijn dat ouders berichten lezen, **hameren we op pushmeldingen**.
- **Teamleider, tabblad Team:** blok "Pushmeldingen": *"12 van 16 gezinnen krijgen meldingen"*, met ingeklapt wie nog niet (kind + ouders). Een gezin telt als bereikt als één ouder meldingen heeft. De teamleider spreekt ze aan (bijv. langs het veld). Informatie, geen taak: niet in "Actie nodig".
- **Geen teamleider?** Dan ziet de trainer het blok bij Spelers (zoals bij aanmeldingen, Besluit 47).
- **HJO/beheerder, Inzicht:** per team een balkje "gezinnen met meldingen".
- **Privacy:** alleen aan/uit, geen toestel of keuzes; alleen voor de staf van het team (databasefunctie `push_status`, migratie 021).
- "Aan" = ooit aangezet op een telefoon; na een nieuwe telefoon klopt het pas weer als de server een keer een melding probeerde. Een aanwijzing, geen garantie.

## Besluit 82 — Berichten verdwijnen vanzelf als ze niet meer belangrijk zijn
Net als de actielijst: is de dag of taak voorbij, dan gaat het bericht **vanzelf naar het Archief** (niet echt gewist, zodat je het met de zoekbalk nog vindt; aan het eind van het seizoen wordt het archief gewist).
- **Vakantie: geen training** → zodra de vakantie begint. **We trainen weer** → na die eerste training. **Vrije dag** en **noodbericht** → de dag erna. **Start seizoen / wedstrijden beginnen** → na de eerste training of wedstrijd. **Ontwikkelgesprekken** → als de gespreksperiode voorbij is. **Einde seizoen** → na die dag.
- Herinnering, wijziging, afgelasting, uitslag: de dag na de activiteit (Besluit 80). Gewoon clubnieuws: na 14 dagen; vastgezet nieuws blijft staan.
- **Welkomstbericht** (bij goedkeuren van een aanmelding of een nieuwe rol) → 3 dagen nadat je het las, zolang niemand erop reageerde. Daarvoor onthoudt de app nu **wanneer** iemand een bericht las (migratie 020).
- Gesprekken met een open vraag blijven staan tot ze beantwoord of afgerond zijn (Besluit 79).
- In de laatste 3 dagen staat onder het bericht in kleine grijze letters: *"Dit bericht verdwijnt over 3 dagen naar het archief"* (of "morgen").
- Geldt voor nieuwe berichten; wat al verstuurd is, gaat zoals eerst na 14 dagen naar het archief.
- **De rode teller** telt alleen berichten die je ook echt in de lijst ziet: nieuws dat al vanzelf in het archief staat, telt niet meer mee als ongelezen.

## Besluit 81 — Lijsten tonen eerst wat nu speelt
Vaste regel voor alle portalen: een lijst die in het seizoen groeit, toont eerst wat nu speelt; de rest staat ingeklapt ("Toon alles") of per maand.
- **Trainer, Home:** wat vandaag of morgen moet (wisselschema, uitslag) staat bovenaan "Actie nodig". Meer dan één training zonder aanwezigheid → **één regel** "Aanwezigheid nog invullen (3 trainingen)" die een lijstje opent.
- **HJO/beheerder, Planning → Uitzonderingen door trainers:** de laatste 14 dagen open, oudere wijzigingen per maand ingeklapt.
- **Speler (trainer) en Aanwezigheid en kaarten (ouder):** gesprekken/contact, kaarten en afmeldgeschiedenis tonen de laatste 3 met "Toon alles (n)". Boven de afmeldgeschiedenis één regel samenvatting, bijv. "11× afgemeld, meestal: ziek." (informatie, geen taak).
- **Ontwikkelgesprekken (trainer):** eerst de komende gesprekken; dagen die al geweest zijn staan ingeklapt onder "Geweest (n gesprekken)".
- Later (op Openstaand): Inzicht, Regels en Rollen opdelen in ingeklapte blokken; "Afgedaan" bij signalen van de trainer alleen de laatste 30 dagen; tabblad Team van de teamleider.

## Besluit 80 — Berichtencentrum overzichtelijk houden
- **Nieuws over een activiteit vervalt vanzelf:** een herinnering, planningswijziging, afgelasting of uitslag gaat de dag na die activiteit naar het Archief (niet pas na 14 dagen). Vastgezette berichten niet.
- **Archief per maand:** kopjes per maand, de nieuwste open, oudere ingeklapt.
- **Zoekbalk in het archief:** zoekt in onderwerp, tekst, antwoorden en namen, meteen tijdens het typen.
- Later (ideeën): berichten tonen bij de activiteit en bij de speler; vast blok "Belangrijk dit seizoen"; filters voor de staf. ~~Weekbericht~~ (afgewezen 10-10, zie Afgewezen ideeën).

## Besluit 79 — Berichten: gesprek afronden, automatisch archiveren, ouderportaal zonder staf-berichten
- **Gesprek afronden:** de knop "Archiveren" heet bij een gesprek **"✓ Gesprek afronden"** (bovenaan in het gesprek). Ieder rondt voor zichzelf af. De ander ziet in het gesprek: *"Sofian heeft het gesprek afgerond."* Stuurt iemand daarna nog iets, dan komt het gesprek bij iedereen terug. Een afgerond gesprek kun je zelf weer openen via het Archief.
- **"Wacht op antwoord"** alleen als jouw laatste bericht een vraag is (met een vraagteken). Eindig je met een conclusie, dan staat er niets.
- **Automatisch archiveren:** een gesprek gaat na **7 dagen** zonder nieuw bericht vanzelf naar het Archief, behalve als het op jou wacht, je het nog niet las of je laatste bericht een vraag is. Nieuws blijft na 14 dagen naar het Archief gaan.
- **Ouderportaal zonder staf-berichten:** wie ouder én staf is, ziet in de **ouderrol** alleen berichten over het eigen kind: van trainer, teamleider of club, de eigen vragen aan de staf, en nieuws van team en club. Wat je als trainer of beheerder stuurt of ontvangt (welkomstberichten, vragen van andere ouders, meldingen ter informatie) staat alleen in je stafrol. Nieuwe berichten onthouden in welke rol ze zijn verstuurd.

## Besluit 78 — Gelezen via e-mail: niet meten; wel een oproep om meldingen aan te zetten
- **Onderaan elke e-mail** van ClubComm staat: *"Sneller op de hoogte? Zet meldingen aan in ClubComm."* Met pushmeldingen tikt de ouder op de melding en staat het bericht vanzelf op gelezen.
- **Niet gedaan:** meten of een e-mail is geopend (onbetrouwbaar door de privacybescherming van de iPhone, en volgen zonder dat de ouder het merkt past niet bij ClubComm) en een "gelezen"-knop in de e-mail (ouders tikken daar niet op).
- Een bericht dat per e-mail is gelezen, blijft in de app dus "niet gelezen" staan.

## Besluit 77 — Automatisch werk vanaf de server
- **Elk kwartier** start de database (pg_cron `clubcomm-automaat`) de serverfunctie **automaat**. Die doet wat eerst pas gebeurde als iemand van de staf de app opende: vaste clubberichten, herinneringen bij activiteiten, uitslag opslaan en versturen (2 uur na afloop), ontwikkelgesprekken indelen, herinneren en afronden, herinnering kiestijd, gesprekken rond afgelaste trainingen.
- **Dezelfde regels als de app:** de server haalt bij elke run de app-bestanden van mijnclubcomm.nl en voert ze uit in een afgeschermde omgeving zonder scherm, met een klok in Nederlandse tijd. Wie de app aanpast, past dus ook de server aan (één plek voor de regels).
- **Nachtrust 21:00–07:30:** dan doet de server niets; wat aan de beurt is, gaat om 07:30.
- **Veilig:** alleen de database mag de functie starten (geheim in een tabel die alleen de server leest). De server schrijft alleen berichten (nieuwe), activiteiten, gesprekstijden, verslagen en de lijst verstuurde berichten; nooit bestaande berichten.
- **Namens wie:** clubberichten als "systeem"; teamzaken namens de trainer van het team (of anders de teamleider), zoals in de app.
- **Geen dubbel werk:** de app doet het automatische werk niet meer zelf zolang de server in de laatste 2 uur heeft gedraaid; valt de server uit, dan neemt de app het weer over.
- **Logboek** (14 dagen) in de tabel `automaat_log`. Proefrun mogelijk (`{ "proef": true }`): alleen uitrekenen, niets opslaan.
- Kosten: € 0 extra (valt binnen het Supabase-abonnement).

## Besluit 76 — Minder handelingen: wat de app zelf doet, en wat bewust een mens blijft doen
*Uit de analyse van handelingen van vrijwilligers (26-09).*
- **Uitslag:** aan het eind van de wedstrijddag slaat de app de uitslag zelf op en stuurt hem naar de ouders (volgens de clubinstelling), als er doelpunten zijn bijgehouden. Zonder doelpunten blijft "Uitslag nog opslaan" op Home (0-0 of niet bijgehouden). Wie scoorde, volgt de clubinstelling.
- **Ontwikkelgesprekken:** na de kiesdatum deelt de app zelf de rest in (ouders krijgen bericht en kunnen ruilen); 2 dagen vóór elk gesprek een herinnering aan wie de opdracht nog niet invulde; na afloop telt een gesprek met een ingevuld doel of wapen vanzelf als gehad (de trainer kan het terugzetten). De knoppen blijven als reserve.
- **Wisselschema:** de trainer maakt het (bij voorkeur de avond ervoor; herinnering op Home). **De timekeeper (ouder) ziet het pas op de wedstrijddag.**
- **Speelduur bij een nieuwe (oefen)wedstrijd** volgens de KNVB-leeftijd + 15 minuten (was 1 uur).
- **Bewust niet automatisch:** taken toewijzen (niet elke ouder kan elke taak), vervoer indelen (we weten niet wie met de auto of fiets komt), teams doorschuiven naar een nieuw seizoen (teams worden opnieuw ingedeeld). Tenue: niet nodig in de onderbouw. Sportlink-koppeling bij aanmelden: later.
- ~~Alles gebeurt nu zodra iemand van de staf de app opent; vanaf de server staat op Openstaand.~~ Sinds 26-09 doet de server dit elk kwartier vanzelf (Besluit 77).

## Besluit 75 — Vaste clubberichten volledig automatisch; zo min mogelijk handelingen voor vrijwilligers
- **Vaste berichten die voor de hele club gelijk zijn** (vakantie, vrije dag, start en einde seizoen, wedstrijden beginnen, ontwikkelgesprekken) gaan **automatisch**: bij niemand een taak, ook niet bij de HJO of de trainers. De beheerder stelt de teksten één keer per seizoen in; "klaarzetten" blijft een keuze, niet de standaard. Bij DCG nu alle zeven automatisch.
- **Berichten over het eigen team** (planning gewijzigd, activiteit, ontwikkelgesprekken, opgave) gaan mee met de handeling van de trainer of teamleider; geen losse taak.
- **Vuistregel voor alles:** wat de app zelf kan doen, doet de app, zonder extra tik. Een mens beslist alleen waar een oordeel nodig is.
- Later: uitzondering per team bij een vakantie ("wij trainen toch").

## Besluit 74 — Communicatieplan DCG: vakantie 7 dagen; klaargezette berichten ook op de trainer-Home
- **Vakantie-herinnering: 7 dagen vooraf** (was bij DCG 3 dagen), zoals de standaard van Besluit 36.
- **Klaargezette berichten** ("x berichten klaar om te versturen") staan ook op de **Home van de trainer** als die ook clubberichten mag sturen (bij DCG: de initiatiefnemer is trainer én beheerder). Anders blijft een vakantiebericht ongemerkt liggen.
- **Tekst ontwikkelgesprekken bijgewerkt** (niet meer "de trainers beoordelen de spelers"): "Van [datum] tot [tot] houden de trainers een kort ontwikkelgesprek met ouder en kind (15 minuten, rond de training). Je krijgt een bericht om een tijd te kiezen, en daarna een korte opdracht voor je kind…". Clubs met de oude standaardtekst krijgen de nieuwe automatisch.
- **Werkafspraak:** Claude zoekt zelf naar verouderde teksten, gaten en fouten, legt ze voor en bouwt na akkoord.

## Besluit 73 — Home trainer: wedstrijddag; vakanties zichtbaar in de planning
- **"Maak het wisselschema voor vandaag/morgen"** bij Actie nodig: een (oefen)wedstrijd vandaag of morgen zonder wisselschema (module speeltijd aan), tot de wedstrijd voorbij is. Tik → Speeltijd met die wedstrijd.
- **"Uitslag nog opslaan"**: een gespeelde wedstrijd (tot 3 dagen terug) waarvan de uitslag niet is opgeslagen. Het scorebord blijft dan beschikbaar, ook als er niet gescoord is. Anders krijgen ouders geen uitslag en kloppen doelpunten en speeltijd niet.
- **Geen "planning loopt af"-signaal:** de jaarplanning (trainingsrooster minus vakanties) staat voor het hele seizoen klaar. Wijzigt de beheerder het rooster, dan maakt de app de trainingen nu tot het einde van het seizoen aan (was 8 weken; dan liep de planning ongemerkt af).
- **Vakanties en vrije dagen staan in de planning van de ouder** ("Herfstvakantie · 11 t/m 18 okt · geen training"), zodat een lege week uitgelegd is. De herinnering blijft zoals in Besluit 36 (7 dagen vooraf).
- Hoe ver vooruit we berichten sturen, blijft zoals besloten in Besluit 36 (Communicatieplan).

## Besluit 72 — Ontwikkelgegevens bewaren zolang het kind lid is
- De voorbereiding, het verslag, de notitie en de kijk van de trainer blijven bewaard **zolang het kind lid is**, ook over seizoenen en teams heen (Besluit 71).
- **Wordt het kind uitgeschreven** (Profiel → Kind uitschrijven), dan worden deze gegevens **meteen verwijderd**: in de app én door de database zelf (migratie 018), ook de delen die de ouder niet kan zien. Een gekozen gesprekstijd komt weer vrij.
- De wekelijkse back-up bewaart ze daarna nog hooguit 8 weken (Besluit over back-up, migratie 008); daarna zijn ze echt weg. Dit komt in de privacyverklaring.

## Besluit 71 — Ontwikkeling over de seizoenen heen, keepers, afgelaste training, HJO-signaal
- **De ontwikkeling gaat mee, ook naar een nieuw seizoen en een nieuw team.** Het gaat om de groei van het kind: waar kom je vandaan, waar sta je nu. Gesprekken worden per seizoen bewaard (moment "2026-m1", "2026-m2", volgend seizoen "2027-m1"). Het kind en de ouder zien bij "Wapen en doelen" alle eerdere gesprekken; de trainer ziet ze op de spelerspagina ("Alle gesprekken"). Bij het eerste gesprek van een nieuw seizoen kijkt de gesprekspagina terug naar het laatste gesprek (ook als dat bij een ander team was), en het kind vult "Hoe ging het met je doelen?" in.
- **Verhuist een speler naar een ander team**, dan gaan de voorbereiding, het verslag, de notitie en de kijk van de trainer automatisch mee (database, migratie 017): de nieuwe trainer ziet ze, de oude niet meer.
- **Positie: keeper.** Op de spelerspagina (trainer) kies je **Veldspeler / Keeper**. Keepers (vanaf O12) hebben hun eigen lijst: *Keepen* (vangen en duiken, positie kiezen, 1-tegen-1, hoge ballen) · *Met de bal* (uittrappen en uitgooien, meevoetballen) · *Snel en fit* (reactiesnelheid, wendbaarheid) · *Wie ben jij* (inzet, doorzetten, coachen van je verdediging, omgaan met fouten). In het **wisselschema** gaan dan alleen de vaste keepers op doel (om de beurt); zonder vaste keeper blijft het rouleren. Bij DCG: Xaverio en Rayan.
- **Afgelaste of verplaatste training:** de gesprekken eromheen gaan niet door. Ouders met een gesprek krijgen bericht ("kies een nieuwe tijd"), de tijden verdwijnen. Gebeurt bij het afgelasten door de staf, of anders zodra de trainer de app opent. Zijn er geen vrije tijden meer, dan ziet de trainer op Home "zet nieuwe tijden klaar".
- **HJO:** bij Inzicht per team "x/y gesprekken gevoerd" (vanaf O12; niet meer "beoordeeld", want bij het startgesprek hoeft de trainer niets in te vullen). Na de periode (tot 6 weken) op Home een signaal bij teams waar niet alle gesprekken zijn gevoerd.
- Bewaartermijn: zie Besluit 72. Later: eigen account voor kinderen vanaf O13.

## Besluit 70 — Gesprekken plannen rond de training; de trainer is leidend
*Herziet Besluit 65 (plannen na de training).*
- **De app plant nooit zelf.** In de periode staat op Home "Plan de startgesprekken" (een signaal); de trainer kiest zelf welke trainingen en wanneer. Hij kan eerst één of twee weken klaarzetten en later meer tijden bijzetten (bijvoorbeeld als een week druk is).
- **Per training twee keuzes:** gesprekken **vóór** de training (klaar 45 minuten voor de start, want dan zet de trainer de training uit) en/of **na** de training (15 minuten na afloop, na het opruimen). Standaard **2 vóór en 2 na, 15 minuten per gesprek**. Bij DCG (training 17:15–18:30): 16:00 en 16:15, en 18:45 en 19:00. Aantallen, minuten, klaarzetten en opruimen zijn aan te passen (onthouden op de telefoon van de trainer).
- **Alle gekozen tijden worden klaargezet**, niet alleen zoveel als nodig: ouders hebben keuze (bij DCG: 6 trainingen × 4 = 24 tijden voor 16 kinderen). Tijden die er al staan, komen er niet dubbel bij.
- **Kiesdatum:** standaard 5 dagen vanaf vandaag (niet later dan 3 dagen voor de laatste gekozen training, niet eerder dan over 2 dagen). Tot dan kiezen ouders elke vrije tijd; daarna "Verdeel de rest".
- **"Vrije tijden weghalen"** na de kiesdatum (of als iedereen een tijd heeft), met bevestiging.
- Het bericht "Kies een tijd" gaat alleen naar ouders van kinderen die nog geen tijd hebben (niet opnieuw naar wie al koos).

## Besluit 69 — Ontwikkelgesprekken vanaf O12
- Ontwikkelgesprekken (met de opdracht voor het kind) houden we **vanaf O12**. Onderbouw: baas worden over de bal; middenbouw: hoe te spelen; bovenbouw: hoe te winnen. O12 zit in de overgang naar "hoe te spelen": kinderen worden zich bewuster van wat ze kunnen.
- Geen instelling per club (houden we simpel). Bij een jonger team meldt de app dit bij het plannen; de trainer beslist zelf of hij toch gesprekken houdt.

## Besluit 68 — Ontwikkelgesprek: het kind stuurt, de trainer vraagt door; minder werk voor vrijwilligers
*Herziet Besluit 67 (kijk van de trainer en de vergelijkingstabel).*
- **Waarom:** trainers zijn vrijwilligers. Een volledige kijk per kind (16 kinderen × 15 vaardigheden = 240 keuzes) houdt niemand vol, en een tabel "jij zegt / ik zeg" maakt van het gesprek weer een beoordeling. Eerst eigenaarschap geven en inzicht geven.
- **Kind vult thuis in (vooraf)**, samen met een ouder: drie woorden per vaardigheid + wapen, zoals in Besluit 67. Niet samen in het gesprek invullen: dat kost 4–5 van de 12 minuten. Niet ingevuld? Dan stelt de trainer de vragen in het gesprek (de pagina geeft ze).
- **Startgesprek: de trainer hoeft vooraf niets in te vullen.** "Jouw kijk" staat onderaan, ingeklapt, "mag, hoeft niet".
- **Voorjaarsgesprek: de trainer geeft zijn kijk**, kort: per kind **een wapen (1–2) en een werkpunt**. De lijst per vaardigheid kan (ingeklapt, "uitgebreid"), maar hoeft niet. Home en het gespreksoverzicht tonen "Jouw kijk vóór de voorjaarsgesprekken: nog x kinderen". Alleen voor de staf (zoals Besluit 67).
- **In het gesprek: sturen door te vragen, niet door te oordelen.** Geen vergelijkingstabel meer. De pagina toont wat het kind zegt (wapen, sterk, beter worden; "gaat goed" ingeklapt) met vragen om door te vragen: *"Wanneer zie je dat in de wedstrijd? Vertel eens een moment."* en *"Wanneer lukt het wel, en wanneer niet?"*. Ziet de trainer iets anders (zijn wapen is voor het kind geen sterk punt, of zijn werkpunt vindt het kind sterk), dan staat er een blok **"Vraag door (alleen voor jou)"** met een passende vraag.
- Samen afgesproken (wapen, werkpunt, twee doelen, wat neem je mee, afspraken) en de zichtbaarheid voor de ouder blijven zoals in Besluit 67.

## Besluit 67 — Ontwikkelgesprek: het kind is eigenaar, woorden in plaats van cijfers, de kijk van de trainer blijft bij de staf
> **◐ Deels herzien door Besluit 68 (kijk van de trainer kort, geen vergelijkingstabel)** (zie Register).
*Herziet Besluit 66 (schaal, zichtbaarheid) en Besluit 23 (ouders zien de beoordeling). Onderzoek: KNVB (ontwikkelgesprekken, formulier O11–O13), Ajax-TIPS, Butler 1988 (cijfers versus opmerkingen), Horn & Weiss (zelfinschatting 10–12 jaar), sterkte-gericht coachen, zelfdeterminatietheorie.*
- **Waarom:** vanaf O11 leert een kind bewust; zelf kiezen geeft eigenaarschap. Een cijfer voelt als een rapport, remt de motivatie en nodigt uit tot vergelijken met teamgenoten (extra gevoelig in een selectieteam). De KNVB gebruikt voor O11–O13 geen cijfers, maar eigen woorden.
- **Drie woorden in plaats van 1–10:** kind: *Sterk · Gaat goed · Beter worden*; trainer: *Sterk · Goed · Werkpunt*. Plus een **wapen ⭐** (1, hooguit 2): waar het kind écht goed in is, met de vraag *"Wanneer zie je dat in een wedstrijd?"*. Geldt voor alle leeftijden (de smileys vervallen). Oude cijfers worden automatisch omgezet (8–10 sterk, 6–7 goed, lager werkpunt).
- **Vaardigheden vanaf O11 in vier blokken (in kindertaal):** *Met de bal* (aannemen, passen, dribbelen en passeren, schieten) · *Slim spelen* (vrijlopen, omschakelen, goede keuzes, verdedigen) · *Snel en fit* (snelheid, wendbaarheid, uithoudingsvermogen) · *Wie ben jij* (inzet, doorzetten, samenwerken en coachen, omgaan met fouten). Met een korte uitleg bij lastige woorden. De trainer kan er zelf aan toevoegen.
- **Drie stukken, drie plekken, eigen rechten:**
  | Wat | Wie vult in | Wie ziet het | Opslag |
  |---|---|---|---|
  | **Opdracht voor het kind** (trots, per vaardigheid, wapen, droom, leuk, wat wil je leren; in het voorjaar: hoe ging het met je doelen?) | het kind, thuis; de ouder helpt lezen maar kiest niet | kind/ouder en staf | voorbereiding (scope speler) |
  | **Kijk van de trainer** (per vaardigheid + wapen, eigen gesprekpunten) | de trainer, **vooraf en apart** | **alleen de staf** (ook in de database afgeschermd, migratie 016) | beoordeling (scope beoord) |
  | **Samen afgesproken** (wapen, werkpunt, 2 doelen, "wat neem je mee?", afspraken) | de trainer typt tijdens het gesprek, in de woorden van het kind | ouder en kind, zodra de trainer **"Gesprek gehad"** aantikt | verslag (scope spelerlees) |
  | Notitie trainer | de trainer | alleen de staf | notitie |
- **Niet laten beïnvloeden:** op de gesprekspagina blijven de antwoorden van het kind verborgen tot de eigen kijk van de trainer klaar is (alle vaardigheden + wapen). "Toch nu tonen" kan. Daarna naast elkaar; **"bespreken"** bij twee stappen verschil (sterk ↔ werkpunt) of een ander wapen.
- **Gesprek van 15 minuten** (12 praten + 3 wisselen), standaard bij het plannen. Knop **"Start gesprek"** met klok en leidraad: 0–1 welkom · 1–4 kind aan het woord · 4–7 wapen en werkpunt · 7–10 twee doelen · 10–12 ouder en afronden · 12–15 wisselen (klok wordt oranje). De pagina volgt dezelfde volgorde.
- **Doelen:** doel 1 = **wapen scherper maken**, doel 2 = **werkpunt**; per doel "Wat ga je doen? (wat, hoe vaak, tot wanneer)" en "Wie helpt je, en hoe?". Een derde doel alleen als het echt nodig is.
- **Communicatie:** het bericht "Kies een tijd" vertelt meteen over de opdracht voor het kind (10 minuten). Na het kiezen staat "Bereid het gesprek voor" op Home van de ouder. De trainer ziet "x van y kinderen voorbereid" met een knop **Herinner** (de trainer beslist) en "Jouw kijk vooraf: nog x kinderen" (op Home zodra er gesprekken gepland zijn). Na "Gesprek gehad" ziet de ouder op Home **"Afspraken uit het gesprek"**; wapen en doelen staan daarna ook op de pagina van het kind.
- **O8–O10:** volgens de KNVB nog geen individuele gesprekken; de app meldt dat bij het plannen, de trainer beslist.
- Vervalt: ouders zien de scores van de trainer een dag na het gesprek; "Nu al delen met de ouders"; de schaal 1–10 en de smileys.

## Besluit 66 — Gesprekspagina voor het ontwikkelgesprek
> **◐ Deels herzien door Besluit 67/68 (woorden in plaats van cijfers, geen vergelijkingstabel, ouders zien de kijk van de trainer niet)** (zie Register).
- **Voorbereiding thuis (ouder + kind, ± 5 minuten):** na het kiezen van een tijd staat op Home "Bereid het gesprek voor". Zelfbeoordeling per vaardigheid op **1–10** met een schuifje (onderbouw: drie smileys), **droom**, wat is **leuk**, wat is **lastig**. Wordt meteen bewaard.
- **Gesprekspagina (trainer, tijdens het gesprek):** open via het gespreksoverzicht (tik op een naam), de spelerpagina ("Gesprekspagina") of Home ("Vandaag: 6 gesprekken"). Scores van kind en trainer **naast elkaar**; een verschil van 3 of meer krijgt "bespreken". Droom (+ aanvulling trainer), **maximaal 3 doelen** (wat ga je doen · hoe helpt de trainer · hoe helpen ouders), afspraken, **notitie trainer (alleen staf)**, knop "Gesprek gehad". Alles wordt tijdens het typen bewaard.
- **Terugkijken:** bij het voorjaarsgesprek staan de droom en doelen van het startgesprek erboven, per doel **bereikt / deels / nog niet**, en de groei per vaardigheid (kind en trainer, start → voorjaar).
- **Ouders zien** een dag na het gesprek (zoals de beoordeling): hun eigen scores, de scores van de trainer, droom, doelen en afspraken. **Niet** de notitie van de trainer (in de database afgeschermd).
- **Schaal 1–10** vanaf O11 (was 1–5), zodat kind en trainer naast elkaar staan; onderbouw blijft smileys.
- **Vaardigheden:** "Inzet" erbij (O11+); de trainer kan zelf vaardigheden toevoegen of weghalen (Beoordelen → "Vaardigheden aanpassen"), bijvoorbeeld "Koppen" of "Coachbaarheid". Die komen ook in de voorbereiding.
- Opslag: voorbereiding (ouder en staf schrijven), verslag (alleen staf schrijft, ouders lezen), notitie (alleen staf), extra vaardigheden per team (staf schrijft, ouders lezen).

## Besluit 65 — Ontwikkelgesprekken: Start en Voorjaar, plannen na de training
> **◐ Deels herzien door Besluit 70 (plannen rond de training, de trainer kiest)** (zie Register).
*Herziet Besluit 23 (momenten en het plannen van gesprekken).*
- **Twee momenten:** **Start** (binnen 8 weken na de start van het seizoen en vóór de herfstvakantie; bij DCG 20 sep – 10 okt) en **Voorjaar** (maart, vóór de indeling voor volgend seizoen). Niet vier: met 17 kinderen × 10 minuten kost elke ronde bijna 3 uur. Tussendoor praten kan altijd via "Contact vastleggen". De clubbeheerder kan de data aanpassen.
- **Waar:** vaste plek bij Spelers → Beoordelen → Ontwikkelgesprekken. Alleen in de periode staat "Plan de startgesprekken" op Home; daarna verdwijnt het.
- **Plannen na de training:** de trainer tikt 1–3 trainingen aan; de app rekent uit hoeveel tijden nodig zijn en zet na elke training de gesprekken klaar (bijv. 6 × 10 minuten vanaf het einde van de training). "Andere tijd" (aparte avond) kan ook, ingeklapt.
- **Ouders:** bericht + pushmelding + "Kies een tijd" op Home, met een **uiterste datum**. **Herinnering** 2 dagen ervoor aan wie nog niet koos. Daarna **"Verdeel de rest"**: de trainer bevestigt, de ouders krijgen "We hebben … voor jullie gereserveerd". **Ruilen tot 24 uur vooraf**; de trainer krijgt een melding als een tijd vrijkomt.
- **Agenda:** knop **"Zet in je agenda"** (ouder: het eigen gesprek) en **"In mijn agenda"** (trainer: één afspraak per avond met de namen en tijden). Met een herinnering 2 uur vooraf. Het automatische agenda-abonnement volgt later.
- Nog niet: herinnering de dag ervoor vanaf de server (komt met de automatische berichten vanaf de server).

## Besluit 64 — Trainer en teamleider tellen als meehelpen
- Ouders die **trainer of teamleider** van het team zijn, zien bij Taken niet meer "Je hebt dit seizoen nog niet meegeholpen", maar: *"Jij bent trainer van O12 talententeam. Daarmee doe je al heel veel voor het team, dus hier hoef je niets extra's te doen. Wil je toch eens rijden of een taak oppakken? Dat kan altijd. Dank je wel!"* (plus wat ze eventueel toch deden).
- In het overzicht **"Wie helpt er mee?"** (teamleider) en de teamcijfers (HJO/coördinator) telt hun gezin als meehelpend, met "Trainer/Teamleider van het team". Ze staan nooit bij "Nog niet geholpen".

## Besluit 63 — Veiligheid, leesbaarheid en onderhoud (uit de app-analyse van 26-09)
1. **Club leegmaken / Voorbeelddata laden** alleen bij een nieuwe club (hooguit 3 gekoppelde accounts). Daarna verdwijnen de knoppen, en de database weigert het ook (migratie 014). Terug naar leeg kan alleen via de ontwikkelaar, met back-up vooraf.
2. **Contrast en grootte:** app-blauw #0869c2, groen #137333, oranje #a84d08 (alle ≥ 4,5 contrast, ook witte tekst op knoppen); het logo-blauw #0d88f9 blijft voor het logo en de kleur van de statusbalk. Tekst minimaal 12 px. Tekstknoppen krijgen een groter tikvlak; kleine knoppen minimaal 40 px hoog.
3. **Zelf verversen bij een nieuwe versie:** bij elke publicatie maakt Vercel `versie.json` (commit). Komt iemand terug in de app en staat er een nieuwere versie, dan slaat de app eerst alles op en herlaadt dan, nooit tijdens typen of met een venster open. Afsluiten van de app is niet meer nodig.
4. **Foutregistratie:** fouten bij gebruikers komen automatisch in Supabase (tabel `fout`, 60 dagen bewaard; alleen technische gegevens, geen berichtinhoud). Beheerder → Home → **Foutmeldingen** (laatste 30 dagen, gegroepeerd). Migratie 015.
5. **Gevonden bij het testen:** de app vulde bij het tekenen van sommige schermen standaardinstellingen van de club aan. Bij een trainer of teamleider (die de club niet mag wijzigen) kon dat de melding "Niet alles is opgeslagen" geven en het verversen één keer overslaan. Nu slaat alleen de HJO/beheerder clubinstellingen op; bij anderen stil overgeslagen.

## Besluit 62 — Scorebord en uitslag
- **Waar:** bij de wedstrijd zelf, bovenaan het wisselschema (Speeltijd), alleen op de wedstrijddag. De timekeeper (ouder met die taak) en de trainer houden het bij; geen apart kopje.
- **Scorebord met een Thuis- en een Uit-kant** (zoals een echt scorebord), elk met een knop **+ Doelpunt**. Een doelpunt van ons → **"Wie scoorde?"**: eerst wie nu in het veld staat (blauw), dan de rest; ook "Weet ik niet" en "Eigen doelpunt tegenstander". Tegendoelpunt: één tik.
- Onder het bord de doelpunten met tussenstand (⚽ 1-0 Adam · ⚽ 1-1 tegen); vergissing? Tik op het kruisje.
- **Einde wedstrijd: uitslag opslaan** → de uitslag staat bij de wedstrijd. Met een vinkje (per wedstrijd aan of uit) gaat er een **nieuwsbericht naar de ouders**: "Uitslag: … 2-1. Doelpunten: Adam 2×." (in de app en als pushmelding, niet per e-mail).
- **Standaard (Regels → Speeltijd):** O7–O10 **uit** (de KNVB publiceert daar sinds 2026/'27 geen uitslagen en standen; intern bijhouden mag wel), O11 en ouder **aan**; doelpuntenmakers noemen: aan. Ouders van O7–O10 zien de uitslag ook niet bij de wedstrijd, tenzij de club het aanzet.
- **Doelpunten per speler:** alleen voor de staf, in de kop van de spelerpagina ("3 doelpunten"). **Geen topscorerslijst** (eerlijke speeltijd en teamgevoel gaan voor).

## Besluit 61 — Spelerpagina: actie eerst, info in de kop
> **◐ Deels herzien door Besluit 86 (Uitzonderingen in plaats van Geschiedenis)** (zie Register).
- **In de kop bij de naam:** team · speeltijd dit seizoen (%) · beoordeeld of nog niet. Scheelt ruimte op de pagina.
- **Volgorde:** Ouder(s) met bellen/appen/mailen · Deze fase/Heel seizoen met aanwezig, te laat, kaarten · Beoordeling (laatste + knop Beoordelen) · Gesprekken + Contact vastleggen · Geschiedenis (laatste 5, "Toon meer") · Kaarten · Redenen van afwezigheid.
- **"Langdurig afwezig" weg bij de staf:** dat meldt de ouder zelf. De staf ziet het wel als melding op de pagina.

## Besluit 60 — Speelduur per leeftijd volgens de KNVB
| Leeftijd | Spelvorm | Speelduur | Wisselen (advies, 4 blokken) |
|---|---|---|---|
| O7 (mini's) | 4 tegen 4 | toernooivorm, samen max. 40 min | om de 10 min |
| O8–O9 | 6 tegen 6 | 2 × 20 min, time-out halverwege elke helft | om de 10 min |
| O10 | 6 tegen 6 | 2 × 25 min, time-out halverwege elke helft | om de 12,5 min |
| O11–O12 | 8 tegen 8 | 2 × 30 min, time-out halverwege elke helft | om de 15 min |
| O13 | 11 tegen 11 | 2 × 30 min | om de 15 min |
| O14–O15 | 11 tegen 11 | 2 × 35 min | om de 17,5 min |
| O16–O17 | 11 tegen 11 | 2 × 40 min | om de 20 min |
| O18–O19 | 11 tegen 11 | 2 × 45 min | om de 22,5 min |
- Eerder stond alles van O8 t/m O10 op 50 minuten en alles vanaf O13 op 70 minuten; dat klopte niet.
- De time-out (O8 t/m O12, max. 2 minuten) is een natuurlijk wisselmoment; de app zegt dat in het wisselschema.
- Wisselen instellen (Regels → Speeltijd) nu **per leeftijdsgroep** in plaats van per spelvorm (O8–O9 en O10 spelen allebei 6 tegen 6 maar niet even lang).
- Nog geen wedstrijd: het Speeltijd-scherm legt uit wat er komt en noemt de KNVB-speelduur van het team.
- Bron: KNVB-richtlijnen pupillen en junioren (gecontroleerd 25-09-2026 via meerdere bronnen; knvb.nl zelf was niet bereikbaar vanuit de bouwomgeving).

## Besluit 59 — Gesprekken als tekstballonnen: zie wie wat zei
- **Alles als tekstballon**, ook het eerste bericht; het onderwerp en met wie staan bovenaan. Jij rechts (blauw), de ander links (wit) met een rondje met initialen.
- **Vinkjes** onder je eigen berichten: ✓ = verstuurd, ✓✓ blauw = gelezen. Ook in de lijst vóór "Jij: …".
- **Dagscheiding:** "Vandaag", "Gisteren", "vrijdag 25 sep".
- **Berichten achter elkaar** van dezelfde persoon: naam één keer bovenaan, rondje alleen bij het laatste.
- **Status in de lijst:** "Wacht op jou" (oranje, staf: de ander heeft het laatste woord) of "Wacht op antwoord" (grijs: jij hebt het laatste woord in een lopend gesprek of stelde een vraag). Geen label = afgerond of een mededeling.

## Besluit 58 — Reageren met alinea's
- In een gesprek maakt **Enter een nieuwe regel** (alinea's mogelijk, zoals in een e-mail). **Versturen** gaat alleen met de blauwe knop.
- Het reactievak groeit mee met de tekst (tot ongeveer 8 regels, daarna scrollen). Regeleinden worden in het gesprek getoond.
- Een reactie met alleen spaties of lege regels wordt niet verstuurd.
- **In een gesprek geen knoppenbalk onderin** (zoals WhatsApp; terug via het pijltje linksboven), zodat het reactievak nooit achter de knoppen valt. Het reactievak hoort bij de pagina: groeit het, dan schuiven de berichten erboven mee omhoog (geen overlap). Een gesprek opent onderaan, bij het nieuwste bericht.

## Besluit 57 — Berichtenpagina: gesprekken, opruimen en één e-mail per onderwerp
> **◐ Deels herzien door Besluit 79 (gesprek afronden, automatisch archiveren), 80/82 (berichten verdwijnen vanzelf), 107 (antwoorden per e-mail als de pushmelding niet lukt)** (zie Register).
**Twee tabbladen voor iedereen** (ouder, trainer, teamleider, HJO): **Persoonlijk** en **Nieuws** (vervangt Inbox/Verstuurd).
- **Persoonlijk** = gesprekken (zoals WhatsApp), wie ook begon. Gesorteerd op laatste activiteit; in de lijst de laatste regel ("Jij: …" of "Dorothee: …").
  - **Wacht op jou** (alleen staf): de andere kant heeft het laatste woord. Heeft een collega al geantwoord: "beantwoord door …" (niet dubbel antwoorden).
  - Onder je eigen laatste bericht: **Gelezen door …** of "Nog niet gelezen".
  - Een nieuw antwoord maakt het gesprek weer ongelezen voor de anderen.
- **Nieuws** = groepsberichten en meldingen, alleen lezen. Ook je eigen berichten, met "Jij · gelezen door x van y". Knop **Stel een vraag hierover** → persoonlijk gesprek met de afzender.
- **Indeling:** Vastgezet (max. 2) · Wacht op jou · Nieuw · Deze week · Eerder (ingeklapt) · Ter informatie (ingeklapt, staf; telt niet mee als nieuw) · Archief. Per groep 10, dan **Toon meer** (geen pagina's met nummers: werkt slecht op een telefoon). **Alles gelezen** bij meer dan 3 ongelezen.
- **Urgent** is rood tot je het gelezen hebt; daarna grijs.

**Opruimen**
- **Archief:** nieuws na **14 dagen** vanzelf; gesprekken alleen als jij ze archiveert (alleen voor jou). Een nieuw antwoord haalt een gesprek terug. Terugzetten kan altijd.
- **Intrekken:** alleen de afzender, binnen **24 uur**. Ontvangers zien "Ingetrokken door …". Een al verstuurde pushmelding of e-mail kan niet terug.
- **Verwijderen** door ontvangers kan niet (archiveren is veiliger en blijft terug te vinden). Echt wissen gebeurt met de bewaartermijn aan het eind van het seizoen.

**E-mail = vangnet, één per onderwerp** (herziet de e-mailtabel van Besluit 36)
- Alleen naar wie **geen pushmelding** krijgt. **Noodberichten** altijd ook per e-mail.
- **Antwoorden in een gesprek nooit per e-mail** (wel een pushmelding): wie een vraag stelde, weet dat er antwoord komt en ziet het in de app. Zo geen stroom mails bij heen-en-weer.
- De knop in de e-mail opent de app op het bericht.

**Home:** "x gesprekken wachten op jou" bij Actie nodig (trainer, teamleider) en Te doen (HJO).

**Techniek:** antwoorden, gelezen en archief gaan altijd via de databasefunctie `bericht_bij` (migratie 013), ook voor de afzender; zo kan een antwoord van een ander nooit worden overschreven. Een antwoord telt alleen als het van jezelf is.
**Bewust nog niet:** zoeken (pas bij meer teams), gesprek dempen, berichten aanpassen.

## Besluit 56 — Meldingen blijven komen na uitloggen
- Uitloggen stopt de pushmeldingen **niet**: zo missen ouders nooit een afgelasting of bericht, ook niet als ze (per ongeluk of op een ander toestel) zijn uitgelogd.
- Stoppen met meldingen kan via **Profiel → Meldingen → Uitzetten op deze telefoon**, of in de instellingen van de telefoon.
- Bij elk inloggen meldt de app een telefoon waar meldingen aan stonden opnieuw aan bij de server (zo blijft de server kloppen).
- Let op bij een telefoon die iemand anders krijgt: eerst meldingen uitzetten, dan uitloggen.

## Besluit 55 — Meldingen: meteen vragen bij de eerste keer
- Automatisch aanzetten zonder toestemming kan niet: Apple en Google verplichten dat de gebruiker zelf "Sta toe" tikt (ook bij gewone apps). Op de iPhone mag die vraag pas na een tik op een knop.
- Daarom vragen we het **meteen na het eerste inloggen**, één keer per telefoon: scherm **"Mis niets van het team"** met één grote knop **Meldingen aanzetten** en "Later". Dan is de kans op "ja" het grootst.
- **Alle soorten staan standaard aan**; uitzetten per soort kan in Profiel → Meldingen (dus: uitzetten in plaats van aanzetten).
- Opent iemand ClubComm in Safari (niet vanaf het beginscherm), dan toont het scherm eerst de drie stappen om de app op het beginscherm te zetten.
- "Later" → de regel "Zet pushmeldingen aan" blijft op Home (met "Niet nu": 30 dagen weg).

## Besluit 54 — Profiel opgeschoond
- **Instellingen** zijn alleen nog echte instellingen: Meldingen · Privacyverklaring · Feedback · App op je beginscherm.
- **"Mijn afmeldingen als trainer"** weg uit het profiel (dat was informatie, geen instelling). De trainer ziet zijn telling op het moment van afmelden ("Ik kan zelf niet"); de HJO bij Inzicht.
- **"Nog een kind aanmelden"** (was "Kind toevoegen") alleen als de club meer dan één team heeft, met uitleg: uitnodiging van het andere team, zelfde e-mailadres.
- **App op je beginscherm:** Android: één knop als Chrome het aanbiedt. iPhone: kan niet met een knop (Apple staat het niet toe), dus drie stappen met plaatjes (Delen → Zet op beginscherm → Voeg toe).
- **Eén knop Uitloggen**; die logt je op al je apparaten uit.
- **Demo-knoppen** (ander demo-account, demo opnieuw) alleen in de demo.
- **Account laten verwijderen** (onder Uitschrijven): in de echte versie een verzoek aan de clubbeheerder (persoonlijk bericht + e-mail), die het binnen een week afhandelt. Later automatisch vanaf de server.

## Besluit 53 — Pushmeldingen (stap 1)
> **◐ Deels herzien door Besluit 57 (e-mail als vangnet), 77 (herinneringen vanaf de server), 97 (push bij bevestigd trainer niet gekomen)** (zie Register).
**Vuistregel: een pushmelding alleen als je iets moet weten of doen. Ter informatie en statistieken nooit.** Te veel meldingen = mensen zetten ze uit, en dan mis je ook de belangrijke.

| Soort | Voorbeelden | Push | E-mail | Waarom |
|---|---|---|---|---|
| **Noodbericht / wijziging** | afgelast, tijd of veld gewijzigd, code rood, vervanger nodig | ✅ altijd, ook 's nachts | ✅ | Tijdkritisch: je staat anders voor niets op het veld. |
| **Persoonlijk** | bericht of antwoord aan jou, kaart, taak/vervoer, aanmelding goedgekeurd | ✅ | ✅ | Gaat over jou of je kind; iemand wacht op je. |
| **Aankondiging** | nieuwe activiteit, nieuws van team of club | ✅ | ✅ (afzender kan uitzetten) | Nieuw, vaak met opgave of datum. |
| **Herinnering** | vakantie, start seizoen, opgave | ✅ | ❌ als je push hebt | Je wist het al; een tik is genoeg (Besluit 36). |
| **Staf** | nieuwe aanmelding (teamleider + trainer), afmelding **op de dag zelf** (trainer) | ✅ | ❌ | Eerdere afmeldingen staan op Home; op de dag zelf moet de trainer het nú weten. |
| **Ter informatie** | planning aangepast (staf), statistieken, zones | ❌ | ❌ | Informatie is geen taak (Besluit 30). |

- **Nachtrust 21:00–07:30:** alleen noodberichten komen direct; de rest komt om 07:30 (dubbele samengevoegd).
- **Zelf kiezen:** Profiel → Meldingen: per soort aan/uit (noodberichten altijd aan), per telefoon. Uitzetten kan altijd.
- **Wie geen push heeft** (app niet op het beginscherm, of uitgezet) krijgt alles per e-mail zoals nu.
- **iPhone:** alleen als ClubComm op het beginscherm staat (iOS 16.4+). De app legt dat uit. Op Home staat één keer "Zet pushmeldingen aan" (met "Niet nu": 30 dagen weg).
- **Tik op een melding** → de app opent op dat bericht.
- **Techniek:** de serverfunctie `melding` verstuurt e-mail én push; het sleutelpaar voor push is op de server gemaakt en blijft daar (geen sleutel in de chat of in de app). Migratie 012.
- **Getest 25-09 22:03** op een echte iPhone (beginscherm): melding kwam direct binnen, tik opende het bericht.
- **Stap 2 (later):** automatische herinneringen vanaf de server (pg_cron), zodat ze op tijd komen, ook als niemand de app opent.

## Besluit 52 — Inloggen alleen met de code, geen knop in de mail
- De inlogmail bevat **alleen een code van 6 cijfers**, groot in beeld. Geen knop of link meer (vervangt de "magische link" uit Besluit 1).
- Reden: de knop opent de browser (op de iPhone Safari), niet de app op het beginscherm. Je bent dan in de browser ingelogd en in de app niet. Juist de ouders die de app op hun beginscherm zetten, liepen hierop vast.
- Eén manier van inloggen, overal hetzelfde (telefoon, beginscherm, computer). De iPhone stelt de code uit de mail vaak al boven het toetsenbord voor.
- Het onderwerp van de mail bevat de code ("Je inlogcode voor ClubComm: 123456"), zodat je hem al in de meldingen ziet.
- Mailtekst: `supabase/templates/inlogcode.html`; de beheerder plakt hem in Supabase bij **Magic Link** en **Confirm signup**.

## Besluit 51 — Geen dubbele aanmelding voor hetzelfde kind
- Meldt dezelfde ouder (zelfde e-mailadres) **hetzelfde kind** (zelfde voornaam) nog eens aan voor hetzelfde team, dan komt er **geen tweede aanvraag**. Staat de eerste nog open, dan wordt die bijgewerkt (bijv. telefoonnummer). Is hij al goedgekeurd, dan gebeurt er niets.
- Een **ander kind** met hetzelfde e-mailadres (broer, zus, tweeling) kan wel: dat is een aparte aanvraag.
- Geregeld in de database (migratie 011), dus het werkt ook als iemand de uitnodigingslink twee keer opent of op twee toestellen.

## Besluit 50 — Actie nodig altijd zichtbaar, materiaalbericht bij Verstuurd, geen filters bij spelers
- **Actie nodig** staat altijd op Home (trainer, teamleider, ouder). Is het leeg: "Niets te doen 👍 Hier verschijnen je acties, bijvoorbeeld …". Zo weet je waar straks iets komt.
- **Materiaal doorgeven:** het bericht aan de HJO is nu *van de trainer*. Het staat dus bij de trainer onder **Verstuurd**, niet in de eigen inbox. Is de trainer zelf ook HJO, dan krijgt hij het niet nog eens.
- **Spelerslijst (trainer en teamleider): geen filters meer**, alleen **sorteren** (op naam, aanwezigheid laagste/hoogste eerst, meeste kaarten). Bij ± 17 spelers staat alles al in de rij: aanwezigheid, afgemeld/langdurig, kaarten, zone en beoordeeld. "Aanwezigheid: laagste eerst" zet oranje/rood bovenaan. (Vervangt de filters uit eerdere besluiten.)

## Besluit 49 — HJO: vierde knop Ouders onder Teams
- Onder **Teams** staan nu vier knoppen: **Teams · Spelers · Staf · Ouders**.
- **Ouders:** alle ouders met hun kind(eren) en team, met bellen, appen en mailen in één tik. Zoeken op naam van ouder of kind.
- Filter **Zonder telefoonnummer (aantal)**: zo zie je in één oogopslag wie nog geen nummer heeft. In de lijst staat dan "geen nummer".
- Tik op een ouder → **Gegevens wijzigen** om naam of telefoonnummer aan te vullen (alleen HJO/clubbeheerder, Besluit 45). Het e-mailadres blijft van de ouder zelf.

## Besluit 48 — Verversen elke 30 seconden
- De app haalt de gegevens **elke 30 seconden** opnieuw op zolang hij open en zichtbaar is (was 2 minuten), en meteen bij terugkomen in de app.
- Niet verversen als iemand aan het typen is of een venster open heeft; eerst wordt eigen werk opgeslagen.
- Het scherm wordt **alleen opnieuw getekend als er echt iets veranderd is**, en blijft op dezelfde plek staan (geen verspringen).
- Kosten: bij DCG is alles samen ± 30 kB per keer; ruim binnen Supabase Pro. Staat de app op de achtergrond of dicht, dan gebeurt er niets (geen batterij).
- **Later (bij meer clubs of wedstrijddag):** "live" meldingen via Supabase Realtime (de server stuurt een seintje bij een wijziging, dus binnen 1 seconde) en alleen gewijzigde regels ophalen. Staat op Openstaand.

## Besluit 47 — Aanmeldingen: teamleider eerst, trainer kan altijd
*Besloten 25 september 2026.*

- Heeft een team een teamleider, dan staat "aanmeldingen goedkeuren" op Home van de teamleider (eerste lijn). Zonder teamleider bij de trainer.
- De trainer ziet openstaande aanmeldingen altijd onder **Spelers** ("… aanmeldingen om goed te keuren") en kan zelf goedkeuren.
- Blijft een aanmelding langer dan een dag liggen, dan komt hij ook op Home van de trainer; na 48 uur bij de HJO/coördinator (bestond al).

## Besluit 46 — Telefoonnummer al bij het aanmelden
*Besloten 25 september 2026. Vult Besluit 40 aan.*

- Het aanmeldformulier heeft een veld **"Jouw telefoonnummer (mag leeg)"**, met de uitleg dat alleen trainer en teamleider het zien.
- Bij goedkeuren komt het nummer meteen bij de ouder te staan; het welkomstbericht vraagt er dan niet meer om. Leeg gelaten: de ouder kan het later bij Profiel invullen.
- Database: migratie 010 (`aanmelden` met `p_tel`).

## Besluit 45 — Gegevens van een ander wijzigen: alleen HJO/clubbeheerder
*Besloten 25 september 2026.*

- Iedereen vult zijn eigen telefoonnummer in (Profiel). Als uitzondering (op verzoek, of bij een staflid) kan de **HJO of clubbeheerder** naam en telefoonnummer van een ander wijzigen: Teams → Staf → naam → **Gegevens wijzigen**.
- Het **e-mailadres** kan daar niet: daarmee logt iemand in; alleen de persoon zelf wijzigt het.
- De **teamleider** wijzigt geen gegevens van anderen; geen nummers overnemen uit de WhatsApp-groep (die zijn aan de groep gegeven, niet aan de clubapp).

## Besluit 44 — Meer trainers en teamleiders per team; rollen pas opslaan na bevestigen
*Besloten 25 september 2026.*

- Een team kan **meerdere trainers en teamleiders** hebben. Allemaal krijgen ze de berichten en meldingen voor de staf (vraag van een ouder, planningswijziging, afgelast, vervanger nodig, groepsberichten). De eerste blijft het aanspreekpunt van het team; een nieuwe vervangt niemand.
- **Rol toevoegen of weghalen** (HJO → Teams → Staf → naam): eerst een bevestiging ("Sanne wordt teamleider van O12 talententeam. Dit team heeft al een teamleider: … Klopt dit?"), pas bij **Ja, opslaan** wordt het bewaard. Weghalen idem. Wordt het aanspreekpunt weggehaald, dan neemt een andere trainer of teamleider van het team het over.

## Besluit 43 — Adres aanvullen tijdens het typen
*Besloten 25 september 2026.*

- Bij het adres van een activiteit en van een uitwedstrijd stelt de app tijdens het typen adressen voor (vanaf 3 tekens).
- Bron: **PDOK Locatieserver** van de Nederlandse overheid: gratis, geen account of sleutel, geen tracking. Vindt adressen, straten, pleinen, postcodes en plaatsen in Nederland; geen plekken op naam.
- Daarnaast eigen suggesties: het sportpark van de club en adressen die al eerder bij activiteiten of wedstrijden zijn gebruikt.
- Niet gekozen: Google Maps (betaalaccount nodig en wat je typt gaat naar Google).
- Zonder internet of als PDOK even niet werkt, typ je gewoon zelf; de Routeknop gebruikt wat er staat.

## Besluit 42 — Stafleden zonder kind: de club voegt ze toe
> **◐ Deels herzien door Besluit 140 (bij pakket Trainers begeleiden: welkomsttekst met de bedoeling; uitnodiging later opnieuw delen)** (zie Register).
*Besloten 25 september 2026.*

- Een trainer of teamleider zonder kind in het team meldt zich niet aan zoals een ouder. De **HJO of clubbeheerder** voegt hem toe: **Teams → Staf → Staflid toevoegen** (naam, e-mailadres, eventueel telefoon, rol en team of groep).
- Hij krijgt een **welkomstbericht per e-mail** met hoe je inlogt, en logt in op mijnclubcomm.nl met dat e-mailadres en de code. De app koppelt hem meteen aan zijn rol, zonder goedkeuren. Daarna kan de HJO ook zelf de inloglink delen.
- Staat het e-mailadres al in de club (bijv. als ouder), dan komt de rol erbij (rolwisselaar).
- Een tweede trainer (assistent) vervangt de hoofdtrainer van het team niet.

## Besluit 41 — Vastgezette berichten ook voor nieuwe ouders; welkomstbericht bij goedkeuren
*Besloten 25 september 2026.*

- Een bericht gaat naar wie op dat moment in de app staat. **Vastgezette nieuwsberichten** (speldje) zijn daarnaast te lezen voor ouders die later instromen, zolang het bericht vastgezet is: voor het eigen team, of de hele club bij een clubbericht. Persoonlijke berichten nooit.
- Voor nieuwkomers telt zo'n bericht niet als ongelezen (geen blijvend rood bolletje); ze krijgen er ook geen e-mail van achteraf.
- De database regelt dit (migratie 009): alleen lezen, alleen soort nieuws, alleen zolang vastgezet.
- **Welkomstbericht bij goedkeuren** gaat in de app én per e-mail (de ouder weet dan dat hij kan inloggen). Inhoud: gekoppeld aan [kind], zo log je in (code van 6 cijfers), beginscherm, telefoonnummer invullen, afmelden.

## Besluit 40 — Telefoonnummer vult de ouder zelf in
> **◐ Deels herzien door Besluit 46 (telefoonnummer bij het aanmelden)** (zie Register).
*Besloten 25 september 2026.*

- Bij goedkeuren van een aanmelding (of speler handmatig toevoegen) krijgt de ouder **geen** telefoonnummer meer (eerder een voorbeeldnummer, waardoor de belknop naar een verkeerd nummer ging).
- De ouder vult zijn nummer zelf in: **Profiel → Telefoonnummer toevoegen**. Alleen trainer, teamleider en jeugdleiding zien het (zoals alle contactgegevens); andere ouders niet.
- Bellen en WhatsApp staan altijd bij de ouder (contactkaart, spelerslijst, bel-signaal, staf). Zonder nummer zijn ze grijs; een tik legt uit dat de ouder het nummer zelf invult bij Profiel. SMS niet (weinig gebruikt). WhatsApp-links werken ook met +31/0031-nummers.
- Aandachtspunt: de app mailt de staf niet bij een nieuwe aanmelding; die staat op Home van trainer (zonder teamleider) of teamleider.

## Besluit 39 — Wisselschema: de club kiest om de hoeveel minuten, de trainer past zelf aan
> **◐ Deels herzien door Besluit 60 (speelduur per leeftijd), 106 (selectie: zelf maken in plaats van een voorstel)** (zie Register).
*Besloten 25 september 2026. Vult Besluit 33 (eerlijke speeltijd) aan.*

- **Om de hoeveel minuten wisselen bepaalt de club**, per speelvorm (Regels → Speeltijd). ClubComm geeft het advies: **per blok wisselen** (4 tegen 4: 10 min, 6 tegen 6: 12,5 min, 8 tegen 8: 15 min, 11 tegen 11: 17,5 min). Elke waarde vanaf 3 minuten mag, ook bijv. 5 of 7.
- **De trainer mag per wedstrijd afwijken**, vóór hij het schema maakt. Het laatste blok is de rest; een heel korte rest (minder dan een half blok) gaat bij het laatste blok (7 min bij 50 minuten: 7+7+7+7+7+7+8).
- **Speelduur per speelvorm:** 4 tegen 4 40 min, 6 tegen 6 50 min, 8 tegen 8 60 min, 11 tegen 11 70 min.
- **Zelf aanpassen:** de app maakt een eerlijk voorstel; daarna tikt de trainer per blok wie erin staat (een tabel met spelers en wisselmomenten). De app toont de **minuten per speler** en waarschuwt als er in een blok niet genoeg of te veel spelers in het veld staan. De keeper is te kiezen (ruilt zijn plek in het schema met de vorige keeper). Blokken die al gespeeld zijn, liggen vast.
- **Ook bij oefenwedstrijden** (trainer: Planning aanpassen → Oefenwedstrijd toevoegen); die tellen mee voor de eerlijke speeltijd.
- **Timekeeper** ziet alleen wie erin en eruit gaat en bij welke minuut de volgende wissel is; geen seizoenscijfers en geen aanpasscherm.
- Eerlijke verdeling rekent in minuten (niet in blokken), zodat een korter laatste blok eerlijk meetelt. "Een blok minder" (selectie) = één wisselmoment minder dan gelijk verdeeld.

## Besluit 38 — Start pilot: het O12 talententeam
*Besloten 25 september 2026.*

- **Club leeggemaakt:** alle voorbeelddata en testaccounts zijn weg. Een vaste kopie van daarvoor staat in de database (`backup.rij_voor_pilot`, `backup.lid_voor_pilot`). De clubinstellingen (seizoen, fasen, vakanties, regels, taken per rol, communicatieplan) zijn gebleven.
- **Eén team:** *O12 talententeam* (code `O12-1`, selectie). Trainingen di en do op veld 1, vr op veld 2, 17:15–18:30, van 25 september tot het einde van het seizoen, zonder vakanties en Goede Vrijdag.
- **Rollen van de initiatiefnemer:** trainer van het O12 talententeam, coördinator O10–O12, HJO en clubbeheerder. De rol ouder komt erbij zodra zijn kind in het team staat.
- **Teamleiders:** profiel Basis (was al de clubinstelling). Ze krijgen hun rol via Rollen zodra ze een account hebben.
- **Speler toevoegen door de beheerder** bij een ouder die al in de club staat (bijv. een staflid) geeft die persoon nu ook de rol ouder.
- **Lege club moet kloppen:** een team zonder gegevens is geen "team in de rode zone", een nieuw team zonder cijfer van vorig seizoen toont alleen het huidige percentage, en een club die halverwege het seizoen begint krijgt geen bericht "het seizoen begint".

## Besluit 37 — Klaar voor de ouders: privacy, installeren, feedback en back-up
> **◐ Deels herzien door Besluit 63 (foutregistratie gebouwd)** (zie Register).
*Besloten 25 september 2026.*

- **Privacyverklaring** in de app (profiel en bij het aanmelden), in gewone taal: wie verantwoordelijk is (de club), welke gegevens, waarvoor, wie wat ziet, waar (EU), hoe lang, cookies, rechten. Het contactadres stelt de club in bij Regels → Privacy.
- **Aanmelden alleen met akkoord** op de privacyverklaring; het moment van akkoord wordt vastgelegd bij de aanmelding.
- **Installeerbaar:** app-icoon, manifest en service worker (altijd eerst het netwerk, zodat iedereen de nieuwste versie heeft; gegevens worden niet op de telefoon bewaard). Op Android een knop "ClubComm installeren", op iPhone de uitleg via Delen → Zet op beginscherm.
- **Feedbackknop** (Profiel → Feedback of een probleem melden): komt als persoonlijk bericht en e-mail bij de clubbeheerder, met rol, scherm en telefoon erbij.
- **Back-up:** elke zondag een volledige kopie in een afgeschermd deel van de database (8 weken bewaard) en een knop "Back-up downloaden" voor de beheerder.
- **Eerlijk profiel:** knoppen die in de echte app niets deden zijn aangepast: "Tweede ouder uitnodigen" deelt nu de teamuitnodiging, "Meldingen" legt uit wanneer er een e-mail komt, "Taal" alleen in de demo.
- **Bewust later:** foutmeldingen automatisch vastleggen en een Content-Security-Policy (zie `docs/productie-en-groei.md`, Openstaand).

## Besluit 36 — Communicatieplan: aankondigen, herinneren, noodberichten en wanneer een e-mail
> **◐ Deels herzien door Besluit 57 (e-mail), 74 (vakantie 7 dagen), 75 (vaste berichten automatisch), 77 (vanaf de server)** (zie Register).
*Besloten 25 september 2026. Herziet Besluit 26 (vaste berichten).*

**Drie soorten berichten**
| Soort | Weten ouders het al? | Voorbeeld | Hoe |
|---|---|---|---|
| **Aankondiging** | nee, het is nieuw | bowlen, extra training, toernooi | door een mens, meteen bij het aanmaken |
| **Herinnering** | ja (jaarplanning of app) | vakantie, Goede Vrijdag, start seizoen | automatisch, volgens het schema |
| **Noodbericht** | nee, en het is nu | code rood, velden afgekeurd | één tik met een klaargezette tekst, altijd urgent |

**Standaard herinneringsschema** (per onderwerp aan te passen: meerdere momenten, automatisch of klaarzetten, app en e-mail of alleen app):
- Start seizoen: 14 en 2 dagen voor de eerste training · Einde seizoen: 14 dagen.
- Vakantie: 7 dagen voor de eerste vakantiedag · Na de vakantie "we trainen weer": 2 dagen voor de eerste training.
- Vrije dag / club dicht (korter dan 3 dagen, bijv. Goede Vrijdag): 7 dagen.
- De wedstrijden beginnen (per fase): 7 dagen voor de eerste wedstrijd. ("Nieuwe fase" vervalt: dat zegt ouders niets.)
- Beoordelingen en ontwikkelgesprekken: 7 dagen.
- Gewone trainingen en wedstrijden: geen herinnering (routine).

**Vuistregels:** hooguit 3 berichten per onderwerp; een herinnering alleen aan wie hem nodig heeft; vallen meerdere herinneringen tegelijk, dan één gebundeld bericht ("Goed om te weten"); per moment gaat alleen de laatste termijn uit als er een is gemist.

**Eigen berichten:** krijgt de club vaak dezelfde vraag van ouders, dan maakt de HJO/beheerder er een vast bericht van (datum, termijnen, tekst).

**Activiteiten:** bij het aanmaken kies je de herinneringen (standaard 7 en 2 dagen). **Opgave nodig** (bijv. bowlen): ouders geven ja of nee door vóór een uiterste datum; herinneringen tellen tot die datum en gaan alleen naar wie nog niet reageerde; de trainer ziet "x komen · y niet · z nog geen antwoord". Activiteiten met opgave tellen niet mee voor aanwezigheid en kaarten (vrijwillig).

**Noodberichten:** code rood (alles afgelast), code oranje (mogelijk afgelast, bericht uiterlijk om ...), velden afgekeurd, club onverwacht dicht. Bij HJO → Planning → *Noodbericht of afgelasten*.

**Waar:** alles staat in het **Communicatieplan** (HJO → Planning, en clubbeheerder → Seizoen), met een tijdlijn per maand (ingeklapt). Automatische berichten komen **niet** op Home of in het berichtencentrum van de HJO; alleen berichten op "klaarzetten" geven één regel "x berichten klaar om te versturen".

**Wanneer ook een e-mail** (naast het bericht in de app):
| E-mail | Geen e-mail |
|---|---|
| urgent (noodbericht, afgelast, planningswijziging) | meldingen ter informatie aan staf |
| persoonlijk (bericht, vraag, **antwoord**, kaart, vriendelijke herinnering) | herinneringen die op "alleen in de app" staan |
| aankondigingen en herinneringen van activiteiten (opgave) | ingeplande berichten (nog niet) |
| vaste herinneringen (standaard, zolang er geen pushmeldingen zijn) | oude berichten en voorbeelddata |
| nieuws van team of club (de afzender kan "ook per e-mail" uitzetten) | |
Zodra er pushmeldingen zijn, gaan vaste herinneringen standaard alleen nog als pushmelding.

**Nog te doen (versie 2):** automatisch versturen vanaf de server (nu gebeurt het zodra de beheerder/HJO of de staf van het team de app opent); ingeplande berichten ook per e-mail. ~~Weekbericht als optie~~ (afgewezen 10-10).

## Besluit 35 — Pilot RKSV DCG: activiteiten, taken per leeftijd en e-mailmeldingen
> **◐ Deels herzien door Besluit 38 (start pilot), 53/57 (pushmeldingen, e-mail als vangnet)** (zie Register).
*Besloten 24 september 2026.*

**Pilot:** één team, **O12-1 (talententeam, selectie)** van RKSV DCG, 17 spelers. Geen HJO of coördinator: de initiatiefnemer is trainer én beheerder, met twee teamleiders. Trainingen di en do 17:15–18:30 op veld 1, vr op veld 2. Wedstrijden vanaf fase 2 (za 31 okt, na de herfstvakantie). Nu al starten met de trainingen zodat iedereen went. Spelers en ouders melden zich zelf aan via de uitnodiging; de teamleiders keuren goed (de koppeling e-mail ↔ kind ontstaat zo bij de bron).

**Activiteit** (naast training, wedstrijd en oefenwedstrijd): voor zaalvoetbal, pleintjesvoetbal, toernooi of teamuitje. Met naam, datum en tijd, verzamelen, waar (met routeknop), toelichting. Afmelden zoals bij een training (zelfde termijn); telt bij de trainingen voor de aanwezigheid; geen wedstrijdtaken. De trainer zet het erin via *Planning aanpassen*; ouders krijgen een bericht.

**Vaste taken per leeftijd:** t/m O12 trainer-coach, timekeeper en spelbegeleider (thuis). Vanaf O13 trainer-coach, **vlagger** (elke wedstrijd) en **scheidsrechter** (thuis). Vlagger en scheidsrechter zijn ook los toe te voegen.

**E-mailmeldingen:** bij een nieuw bericht krijgen de ontvangers een e-mail (via Brevo): persoonlijke berichten, herinneringen en kaarten, nieuws en nieuwe activiteiten, afgelastingen en wijzigingen (urgent). Niet: meldingen ter informatie aan staf, ingeplande berichten (nog niet), oude berichten en voorbeelddata. Elk bericht hooguit één e-mail. Pushmeldingen op de telefoon volgen later.

## Besluit 34 — Informatie is geen taak; profielen per rol
> **◐ Deels herzien door Besluit 95 (teamleider-profiel zonder trainer registreren)** (zie Register).
> **◐ Aangevuld door Besluit 149** (vrijwilligersprincipe: ontwerpregels en toetsvragen voor elk scherm).
*Besloten 24 september 2026.*

**Vuistregel (geldt voor elk nieuw idee):** informatie gaat van de bron (meestal de ouder) rechtstreeks de app in. We maken er nooit een taak van voor iemand anders, tenzij er echt iets besloten of gedaan moet worden. Afmelden is communicatie van de ouder, geen taak voor de teamleider ("afmelden namens de ouder" bouwen we dus niet).

**Profielen per rol** (zoals abonnementen: elk profiel is het vorige plus iets erbij). De clubbeheerder kiest bij **Rollen** een profiel en kan daarna losse taken aan- of uitzetten.
| Rol | Basis | Plus | Coördinerend / Compleet |
|---|---|---|---|
| Teamleider | wedstrijden en taken, wie helpt mee, uitnodigen en aanmelden, berichten, contact met ouders | + spelers opvolgen (aanwezigheid, kaarten, signalen), bellen bij rood, langdurig afwezig | + planning aanpassen, persoonlijke gesprekken, notities, trainer registreren |
| Trainer | aanwezigheid, spelers opvolgen, bellen bij rood, materiaal | + beoordelen en ontwikkelgesprekken | + planning aanpassen |
Standaard: teamleider **Basis**, trainer **Compleet**.

**Contactkaart:** tik op een speler → de ouders met bellen, WhatsApp en mail, of het kind bij de volgende activiteit komt, en alleen de knoppen die bij het profiel horen.

**Aanwezigheid apart:** naast het totaal altijd *trainingen %* en *wedstrijden %*. Geen weging: het belang van een wedstrijd zit al in de langere afmeldtermijn en de rode kaart bij niet afmelden. De zones blijven op het totaal.

**HJO pas als het op zijn bordje komt:** op de Home van de HJO (en coördinator) geen losse spelers meer (rode zone, onder 50%, patronen, langdurig). Die volgt de trainer; daarna de coördinator. De HJO ziet een speler pas bij zijn eigen stap (gesprek als er geen coördinator is, clubbesluit) of als een stap blijft liggen. Alles blijft zichtbaar bij Inzicht en per team.

**Ter informatie zonder "Gezien"-knoppen:** een regel verdwijnt vanzelf als het is opgelost; wegklikken is geen werk meer.

## Besluit 33 — Teamleider: alles over de wedstrijd op één plek, en eerlijke speeltijd
> **◐ Deels herzien door Besluit 39/60 (wisselen en speelduur), 106 (selectieteam mag het schema zelf maken), 95 (trainer registreren niet bij de teamleider), 97 (trainer niet gekomen: standaard bevestigt de coördinator)** (zie Register).
*Besloten 24 september 2026. Herziet de teamleider-app (Besluit 9), de wedstrijdbegeleider (Besluit 7) en de speeltijd.*

**Teamleider**
- **Vier knoppen:** Home · Wedstrijd · Berichten · Team. Het tabblad Regelen is opgegaan in Wedstrijd; "Wie helpt er mee?" staat bij Team.
- **Wedstrijd** toont per wedstrijd, in de volgorde van de dag: gegevens (verzamelen, adres, **Route**, delen) → wie komen → taken → op de dag zelf (aanwezigheid, wisselschema) → uitslag. Met een knop **Afgelast** (reden kiezen; ouders krijgen direct bericht, trainer en HJO ter informatie).
- **Tenue** is weggehaald (bijna altijd hetzelfde).
- **Routeknop** overal waar een adres staat (ook bij de ouder): opent de route in kaarten. Later vullen adressen zich via voetbal.nl.
- De teamleider **volgt spelers standaard niet op**: geen percentages, kaarten of signalen, alleen spelers, ouders (appen) en wie er komt. De club kan het aanzetten via Taken per rol ("Spelers opvolgen en signalen afdoen").
- **Registreren of de trainer kwam** staat standaard uit (voor alle rollen); de club kan het aanzetten.

**Vaste taken bij elke wedstrijd** (instelbaar door de club)
- **Trainer-coach** (standaard de trainer): vult op de wedstrijddag de aanwezigheid in.
- **Timekeeper:** doet de wissels met het wisselschema.
- **Spelbegeleider:** alleen bij thuiswedstrijden.
- Fotograaf, bardienst en wastas voegt de teamleider toe als de club erom vraagt.
- De teamleider kan elke taak **verwijderen** (kruisje); wie de taak had, krijgt bericht. Een verwijderde vaste taak komt bij die wedstrijd niet vanzelf terug. Een taak die er al staat, kan niet nog een keer worden toegevoegd.
- De losse "wedstrijdbegeleider" is vervallen: een ouder met de taak trainer-coach of timekeeper ziet het op Home en krijgt alleen voor die wedstrijd tijdelijk toegang (de timekeeper alleen het wisselschema, geen seizoenscijfers van andere kinderen).

**Eerlijke speeltijd**
- Het wisselschema kijkt naar het **percentage van de mogelijke speeltijd in de wedstrijden waarbij het kind er was**. Gemiste wedstrijden (ziek, blessure, andere reden) tellen niet mee: geen achterstand en geen inhaalvoorrang.
- Binnen één wedstrijd eerst gelijk verdelen; wie het laagste seizoenspercentage heeft, krijgt het extra blok.
- **Breedte:** iedereen evenveel, geen koppeling aan trainen (afwezigheid gaat via kaarten en gesprek, niet via de speeltijd van het kind).
- **Selectie:** de trainer mag iemand **een blok minder** geven; de app laat de trainingen van die week zien en legt het vast bij de wedstrijd. Instelbaar per soort team (Regels → Speeltijd).

## Besluit 32 — Kaarten: afmelden zoals op het veld, te laat komen apart
> **◐ Deels herzien door Besluit 95 (wie belt en praat: trainer, coördinator, HO)** (zie Register).
*Besloten 24 september 2026. Herziet de kaarten uit Besluit 5 en de telling per fase uit Besluit 15.*

**Uitgangspunt:** signaleren, communiceren en vastleggen, zonder dat het als straf voelt. Wie echt niet anders kan, wordt begrepen; wie misbruik maakt, valt op. Altijd beslist een mens (trainer of HJO). Het gaat over het afmelden door de ouder, niet over het kind.

**Afmeldgedrag (kaarten)**
- **Vriendelijke herinneringen:** de eerste keren per seizoen geen kaart. **Breedte 2, selectie 1** (instelbaar door de club). Bij de laatste herinnering staat erbij dat hierna een kaart volgt.
- **Te laat afgemeld = geel.** Twee keer geel = **rood**.
- **Niet afgemeld en niet gekomen = direct rood.**
- **Ziek geworden op de dag zelf** (reden "Ziek") telt niet als te laat afgemeld. Misbruik valt op via de bestaande patronen.
- Geen punten meer, geen oranje kaart.

**Rood = signaal voor de trainer (📞)**
- De trainer (of HJO) belt of appt de ouder en legt vast: **gebeld/geappt met afspraak**, of **"Begrijpelijk, geaccepteerd"** (goede reden). Een geaccepteerde kaart blijft zichtbaar, maar telt niet voor de volgende stap.
- **Geheugen over het hele seizoen** (niet meer terug naar nul per fase): opnieuw rood na het contact → persoonlijk gesprek HJO; opnieuw na het gesprek → clubbesluit (mensen, met het bestuur).

**Te laat komen (geen kaart, wel een signaal ⚠️)**
- Twee signalen: **kort en vaak** (breedte 3× binnen 4 weken, selectie 2×) en **structureel** (breedte 8× per seizoen, selectie 5×). Instelbaar door de club.
- De trainer praat erover en kan kiezen: **"Begrijpelijk"** (bijv. werk of vervoer van de ouders). Het signaal komt terug als het vaker gebeurt.

**Wie ziet wat**
- **Ouder:** gele en rode kaarten met uitleg ("Wat betekenen de kaarten?"), hoeveel herinneringen er nog zijn, en de volgende stap.
- **Trainer, teamleider en HJO:** in lijsten geen kaartjes maar alleen **📞** (actie nodig) of **⚠️** (let op). Details bij de speler.
- **Seizoensoverzicht** per speler (aanwezigheid, te laat, kaarten, geaccepteerd, gesprekken) voor de teamindeling, altijd met redenen.

**Nog te doen / afspraken**
- Privacy: details na de teamindeling van het volgende seizoen verwijderen; alleen percentages bewaren (bewaartermijn vastleggen in de echte versie).
- De HJO ziet bij afgedane signalen ook hoe vaak trainers kaarten accepteren (gelijke behandeling tussen trainers).
- Het vaste startbericht van het seizoen legt afmelden, herinneringen en kaarten kort uit.

## Besluit 31 — Vervoer: iedereen brengt zijn eigen kind
> **◐ Deels herzien door Besluit 85 (bericht aan chauffeur), 92 (oefenwedstrijd uit bij Vervoer)** (zie Register).
*Besloten 24 september 2026. Herziet het onderdeel Vervoer van de ouder-app.*

- **Uitgangspunt:** elke ouder is verantwoordelijk voor het vervoer van het eigen kind. De app gaat ervan uit dat het geregeld is; niemand hoeft iets te doen.
- **Lukt het een keer niet?** De ouder tikt bij de uitwedstrijd op **"Ik zoek vervoer voor …"**. De andere ouders van het team zien dat bij Vervoer en, vanaf 7 dagen van tevoren, op Home ("Daan zoekt vervoer").
- Een andere ouder reageert met **"Kan met mij mee"**. Vervoer aanbieden zonder vraag bestaat niet (niet nodig).
- **Daarna lossen de ouders het onderling op:** waar ophalen, hoe laat, terug. De app regelt dat bewust niet; menselijk contact blijft belangrijk.
- **De teamleider heeft geen taak in vervoer** en ziet het niet op Home of bij Regelen.
- Afmelden voor de wedstrijd haalt de vraag automatisch weg. Rijden telt mee bij "Wie helpt er mee?" (Besluit 28).

## Besluit 30 — Volgorde en rust op elk scherm
> **◐ Aangevuld door Besluit 149** (vrijwilligersprincipe: ontwerpregels en toetsvragen voor elk scherm).
*Besloten 24 september 2026.*

Uitgangspunt: **informeren, en clean**. Dat vertalen we naar zes vuistregels voor elk scherm en elke rol:

1. **Volgorde:** eerst wat jij nu moet doen, dan wat er speelt, dan de rest.
2. **Wat bij elkaar hoort, staat in één blok met één kop.** Geen losse blokjes die over hetzelfde gaan.
3. **Elke actie heeft één vaste plek.** Niets dubbel; op Home alleen als er iets te doen is.
4. **Kleur alleen voor aandacht** (oranje, rood). Gewone regels hebben geen gekleurde streep.
5. **Uitleg één keer en klein**, niet bij elk item.
6. **Tabbladen en filters staan altijd bovenaan**, bij elke rol op dezelfde plek.

Toegepast (24 sep 2026):
- **Ouder, Home:** eerst "Actie nodig" (alleen als er iets is), dan **Programma · week 39** (de eerstvolgende activiteiten in één blok), dan de aanwezigheid. Vastgezette clubuitleg staat niet meer op Home maar bij Berichten; urgente berichten wel (aanpassing van Besluit 19).
- **Weeknummers:** een voetbalweek loopt van maandag tot en met zondag. Planning: "Deze week · week 39", "Volgende week · week 40", "Week 41 · 5–11 okt". Het nummer volgt automatisch uit de datum.
- **Ouder, Planning:** "Verder vooruit kijken" is de laatste regel van het laatste weekblok; "Over Jesse" (aanwezigheid, ontwikkelgesprek) en "Langer afwezig" (periode, langer geblesseerd) zijn elk één blok. Het label "Komt" staat er alleen als het afwijkt (bijv. "Afgemeld").
- **Ouder, Berichten:** tabbladen Persoonlijk/Nieuws bovenaan; vastgezette berichten onder het tabblad waar ze bij horen.
- **Ouder, Taken:** korte koppen ("za 26 sep · uit"), geen oranje streep bij open taken, uitleg over de automatische oproep één keer onderaan.
- **Trainer, Spelers:** Materiaal onderaan onder "Team" (op Home alleen zolang er iets te doen is).
- **HJO, Home:** de knoppen "Bericht aan club" en "Afgelasten" weg (staan bij Berichten en Planning); "Te doen" direct onder de cijfers; bij "Ter informatie" de uitleg over "Gezien" één keer.
- Nog open: horen de tabbladen Wedstrijd en Regelen van de teamleider samen?

## Besluit 29 — Waardering voor trainers en teamleiders
> **◐ Deels herzien door Besluit 54 (telling trainer niet in het profiel)** (zie Register).
*Besloten 23 september 2026.*

- **Aanwezig zijn belonen in plaats van afmelden makkelijk maken.** Waardering werkt beter dan controle, zeker bij vrijwilligers.
- **Op Home van trainer en teamleider staat altijd één vriendelijke regel**, die per dag wisselt, bijvoorbeeld:
  - trainer: "Je gaf dit seizoen al 11 trainingen. Fantastisch!" · "Je team was deze fase 91% aanwezig" · "Je nam al 15× de aanwezigheid op" · "Alle 12 spelers beoordeeld";
  - teamleider: "Je regelde al 5 wedstrijden: taken, begeleiding, alles" · "Dankzij jou zijn er al 10 taken ingevuld" · "Je hielp 3 nieuwe gezinnen op weg".
- **Mijlpalen** bij 10, 25, 50, 100 (en 200) trainingen of wedstrijden: een felicitatie op Home ("10 trainingen gegeven dit seizoen! De club is je dankbaar"), weg te tikken met "Dank je!".
- **Coördinator en HJO** (Inzicht → Mijlpalen): wie een mijlpaal haalde, met een knop **Bedank** (persoonlijk bericht, tekst al klaar).
- **Alleen positief, nooit vergelijken:** geen ranglijst, geen "trainer van de maand". De telling van afmeldingen blijft in het profiel en bij de HJO (Besluit 21), niet in deze regel.
- ClubComm telt alleen wat er al gebeurt; geen extra werk. Dit is iets anders dan de module Beloningen (punten voor ouders, later).

## Besluit 28 — Wie helpt er mee? (taken en rijden)
> **◐ Deels herzien door Besluit 33 (Wie helpt er mee staat bij Team), 64 (staf telt als meehelpen)** (zie Register).
*Besloten 23 september 2026.*

- **Meehelpen = taken én rijden.** Rijden bij uitwedstrijden telt mee; het is vaak de grootste hulp.
- **Nooit een ranglijst voor ouders.** Vergelijken ontmoedigt vrijwilligers.
- **Ouder** (tabblad Taken): alleen de eigen bijdrage, positief ("Dit seizoen: 2× gereden, 2× spelbegeleider. Dank je wel!"), plus één regel voor het hele team ("Samen hebben de ouders van O10-1 al 16× geholpen"). Ouders zien nooit wie niet helpt.
- **Teamleider** (Regelen → Wie helpt er mee?): per gezin (de ouders van een kind samen) wat ze deden, hoe vaak "kan niet", en wie nog niet heeft geholpen, met de tip om die ouders persoonlijk te vragen. Alleen de teamleider ziet dit; hij verdeelt de taken.
- **Coördinator en HJO** (Inzicht → Meehelpen per team): per team, niet per ouder: hoeveel gezinnen helpen, hoe vaak er geholpen is en welk deel van de taken is ingevuld. **Signaal "scheef"** als 3 gezinnen 70% of meer van het werk doen (bij 5 of meer keer helpen): risico op overbelasting.
- Later mogelijk: verplichte vrijwilligerstaken per gezin en de module Beloningen (zie Later / ideeën).

## Besluit 27 — Wanneer verdwijnt een actie?
> **◐ Deels herzien door Besluit 34 (geen Gezien-knoppen)** (zie Register).
*Besloten 23 september 2026.*

- **Een actie verdwijnt pas als hij gedaan is, of als hij niet meer kan of hoeft.** Echte acties kun je niet wegklikken (anders valt iets tussen wal en schip). Alleen regels ter informatie hebben "Gezien" (Besluit 26).
- **Vervoer** ("… zoekt vervoer", Besluit 31) verdwijnt als het kind een plek heeft, is afgemeld, de wedstrijd is afgelast of voorbij is (anderhalf uur na de aftrap). Op Home staat het pas **7 dagen van tevoren**; verder vooruit alleen op het tabblad Vervoer.
- **Taken** staan op Home voor de komende **7 dagen**; verder vooruit op het tabblad Taken. Een taak verdwijnt als iemand hem oppakt of de datum voorbij is.
- **"Kan niet"** bij een open taak: de taak verdwijnt alleen bij jou en blijft open voor de andere ouders en de teamleider ("Toch wel?" zet hem terug).
- De 7 dagen stelt de clubbeheerder in bij Regels (naast "automatische oproepen").

## Besluit 26 — Home van HJO en coördinator: te doen en ter informatie
> **◐ Deels herzien door Besluit 34 (geen losse spelers, geen Gezien-knoppen), 36 (vaste berichten), 75 (automatisch), 95 (HO-Home alleen trainers)** (zie Register).
*Herzien in Besluit 36 (Communicatieplan).*
*Besloten 23 september 2026. Vult Besluit 11 aan.*

- **Home heeft twee delen:**
  - **Te doen:** alleen wat volgens de takenlijst (Besluit 25) bij jou ligt, bijvoorbeeld vervanger regelen, bericht klaar, persoonlijk gesprek, teams zonder staf, aanmeldingen die blijven liggen, trainers opvolgen, en zaken die blijven liggen.
  - **Ter informatie:** om op de hoogte te zijn; je hoeft er niets mee. Elke regel heeft een knop **Gezien**: de regel verdwijnt tot er iets verandert. "Toon ook wat je al gezien hebt" haalt ze terug.
- **Spelerzaken lopen eerst via de coördinator.** Trainer en teamleider pakken het als eerste op; de coördinator kijkt of dat gebeurt. Heeft een team geen coördinator, dan doet de HJO dat.
- **De HJO ziet spelerzaken van teams met een coördinator pas:**
  - als ze **blijven liggen**: rood of opschaling, langer dan 14 dagen open zonder vastgelegd contact (dan bij *Te doen*, met de naam van de coördinator);
  - of als het **ernstig** is: aanwezigheid onder 50% (bij *Ter informatie*).
  - Beide getallen stelt de clubbeheerder in (Regels).
- Rode spelers staan **per team** ("O11-1 (4), O12-3 (4)"), zodat je ziet of het één team is of de hele club. In de lijst staat per speler of het is opgepakt of hoeveel dagen het open staat.
- **Afgedane signalen** ("geen actie nodig" door trainer of teamleider): per signaal **Akkoord**, of **Toch oppakken**: terug naar de trainer met een vraag, of zelf oppakken. Het signaal staat dan weer open.
- **Teams → Staf** (was "Mensen"): iedereen met een rol, met bellen, WhatsApp en mail met één tik, filters per rol en "zonder team". Tik op een naam om rollen te koppelen.
- **Vaste berichten bij de jaarplanning** (Planning → Vaste berichten): vóór elke vakantie, bij een nieuwe fase, bij de beoordelingsmomenten, bij de start en het einde van het seizoen. De datums komen uit de jaarplanning. Standaard zet ClubComm het bericht **klaar** bij *Te doen*; de HJO kijkt het na en verstuurt het met één tik, of slaat het over. Per bericht kan ook "automatisch". Het gaat om zo'n 8–10 berichten per seizoen (geen ochtendbericht of weekoverzicht).

## Besluit 25 — Taken per rol (de club bepaalt)
> **◐ Deels herzien door Besluit 95 (nieuwe standaard, eigenaar en terugval), 97 (werkgebied per bouw)** (zie Register).
*Besloten 23 september 2026. Vervangt Besluit 24 (wie ziet wat) en vult Besluit 12 aan.*

- **Rollen zijn vaste bouwstenen met een bereik:** trainer en teamleider (één team), **coördinator** (een groep teams, bijv. O10–O12), HJO (hele club), clubbeheerder (inrichten). Ouders zien altijd alleen hun eigen kind.
- **Taken hangen niet vast aan een rol.** Bij de ene club voert de HJO de gesprekken, bij de andere doet de coördinator dat en denkt de HJO vooral over beleid. **Het bestuur van de club bepaalt welke rol welke taak heeft**; de clubbeheerder vinkt dat aan in *Rollen → Taken per rol* en kan het **altijd aanpassen**.
- Werkwijze bij een nieuwe club (verkoop): samen de lijst doorlopen. "Wat mag de trainer? Wat de teamleider? Wat de coördinator? Wat de HJO?" en aanvinken.
- De takenlijst (per taak één vinkje per rol):
  - *Planning en team:* planning aanpassen · bericht aan de hele club en afgelasten · teams zonder staf oplossen · aanmeldingen die langer dan 48 uur blijven liggen
  - *Spelers opvolgen:* signalen afdoen · langdurig afwezig melden · bellen/appen bij de drempel (stap 3) · persoonlijk gesprek met ouders (stap 4) · clubbesluit voorbereiden met het bestuur (stap 5)
  - *Ontwikkeling:* beoordelen · ontwikkelgesprekken plannen en voeren
  - *Trainers:* registreren dat de trainer niet kwam · trainers begeleiden en opvolgen
  - *Materiaal:* materiaal controleren
  - *Wat zie je:* toelichting bij afmelden · beoordelingen · gespreksnotities
  - *Altijd (niet uit te zetten):* aanwezigheid, afmeldingen, kaarten en signalen van de eigen teams zien
- **Signalen en teksten volgen de taakverdeling.** Een voorgesteld gesprek komt bij wie die taak heeft; in de uitleg aan ouders staat wie contact opneemt ("de trainer of coördinator").
- **Er valt nooit iets tussen wal en schip:** heeft een team geen coördinator (of gebruikt de club geen coördinatoren), dan gaan de taken van de coördinator vanzelf naar de HJO. Heeft een taak geen enkele rol, dan waarschuwt het scherm.
- **Pilot:** de pilotclub levert haar eigen basis aan; dat wordt de beginstand. Tot die tijd staat er een voorstel in (terug te zetten met "Terug naar het voorstel").
- In versie 2 dwingt de server de rechten af (Supabase RLS).

## Besluit 24 — Wie ziet wat (per rol)
> **✖ Vervangen door Besluit 25 (Wat zie je in de takenlijst)** (zie Register).
*Opgenomen in Besluit 25 ("Wat zie je" in de takenlijst).*

*Besloten 23 september 2026.*

- **Iedereen ziet wat hij nodig heeft voor zijn taak, niet meer.** In de onderbouw is de teamleider meestal een ouder van een teamgenoot. Ziekte en blessures zijn gezondheidsgegevens (AVG: alleen wie het nodig heeft).
- Standaard:

| Wat | Teamleider | Trainer | HJO |
|---|---|---|---|
| Aanwezig, afgemeld, te laat + soort reden | ✅ | ✅ | ✅ |
| Kaarten en signalen, langdurig afwezig melden | ✅ | ✅ | ✅ |
| Toelichting die de ouder bij het afmelden typt | ❌ | ✅ | ✅ |
| Beoordelingen | ❌ | ✅ (vast) | ✅ |
| Gespreksnotities en afspraken | ❌ | ✅ | ✅ |
| Contact vastleggen | ❌ | ✅ (vast) | ✅ |

- **De clubbeheerder kan dit per club aanpassen** (Rollen → Wie ziet wat). Wat de trainer voor zijn taak nodig heeft (beoordelen, bellen) staat vast aan. De HJO ziet alles; ouders zien altijd alleen hun eigen kind.
- Ook meldingen volgen dit: wie de toelichting niet mag zien, krijgt de melding zonder toelichting.
- In versie 2 dwingt de server dit af (Supabase RLS), niet alleen het scherm.

## Besluit 23 — Beoordelingsmomenten en ontwikkelgesprekken
> **◐ Deels herzien door Besluit 65 (Start en Voorjaar), 67/68 (woorden in plaats van cijfers, het kind stuurt), 70 (plannen rond de training)** (zie Register).
*Besloten 23 september 2026.*

- **Twee momenten per seizoen:** ~~*Winter* en *Einde seizoen*~~ → *Start* (oktober) en *Voorjaar* (maart), zie Besluit 65. Elk moment heeft een periode van 3 weken waarin de trainer beoordeelt. De trainer mag eerder beginnen.
- **De trainer beoordeelt** per vaardigheid of per speler, op de schaal van de KNVB-leeftijdscategorie (smileys in de onderbouw). Per speler schrijft hij twee korte gesprekpunten op: *wat gaat goed* en *waar werken we aan*.
- Bij het tweede moment ziet de trainer de score van de winter ernaast (▲ beter, ▼ lager, = gelijk), zodat de groei zichtbaar is.
- **Ontwikkelgesprek:** de trainer voert het gesprek. **Ouder en kind zijn er altijd samen bij.** De trainer zet tijden klaar (datum, begintijd, minuten per gesprek, plek) en de ouders krijgen een bericht. Ouders kiezen zelf een tijd; de trainer kan ook zelf een speler aan een tijd koppelen.
- Het gesprek staat in de planning van de ouder en komt **automatisch in de eigen agenda** (agenda-abonnement, Besluit 18), bij de ouder en bij de trainer.
- **De ouder ziet de beoordeling een dag na het gesprek.** Zo hoort het kind het eerst in het gesprek en niet via een scherm. Is er geen gesprek, dan kan de trainer de beoordeling handmatig delen.
- **Toon:** een beoordeling is een momentopname, voor de speler zelf. Er worden geen cijfers vergeleken met andere kinderen, er is geen gemiddelde en geen ranglijst. Ouders zien alleen hun eigen kind.
- **Herinnering:** tijdens de periode ziet de trainer op Home "Beoordelingen winter: x van y" en "Plan de ontwikkelgesprekken". De HJO ziet per team hoeveel spelers al beoordeeld zijn (Inzicht).
- De datums volgen uit de jaarplanning; de clubbeheerder kan ze aanpassen (in de demo nog vast).

## Besluit 22 — Signalen afdoen
> **◐ Deels herzien door Besluit 34 (geen Gezien-knoppen bij ter informatie), 95 (afgedane signalen controleert de coördinator)** (zie Register).

- **Signalen ter informatie** (patroon, oranje/rode zone, reeks ziek/blessure, langdurig afwezig, team in zone) kan de trainer, teamleider of HJO afdoen met **"Gezien, geen actie nodig"**, met een optionele notitie.
  - Het signaal verdwijnt, maar **komt terug als het erger wordt**: meer afwezigheid of een zwaardere zone (oranje → rood).
  - De **HJO ziet** wat er is afgedaan, door wie en met welke notitie ("Aandacht nodig" → afgedane signalen), zodat niets stilletjes verdwijnt.
- **Signalen voor de opschaling** (bel of app, gesprek HJO, clubbesluit; Besluit 15) kun je **niet** afdoen; ze verdwijnen alleen door de actie zelf.
  - Snelknop **"Gebeld ✓"** naast de bel- en WhatsApp-knop legt het contact met één tik vast; de notitie kan later worden aangevuld.
- Langdurig afwezig verdwijnt ook vanzelf als de periode voorbij is.

---

## Besluit 21 — Afwezigheid van trainers signaleren
> **◐ Deels herzien door Besluit 54 (telling niet meer in het profiel), 95 (niet gekomen: niet door de teamleider; de app signaleert, coördinator of HO bevestigt), 97 (pushmelding aan HO/TC bij bevestigd niet gekomen)** (zie Register).

Net als bij spelers: ClubComm registreert en signaleert, de HJO beslist.

| Gebeurtenis | Wie registreert | Punten |
|---|---|---|
| Op tijd afgemeld via "Ik kan zelf niet" (standaard ≥ 24 uur van tevoren) | app | 0 (telt wel mee in het aantal) |
| Te laat afgemeld (< 24 uur) | app | 1 |
| Niet gekomen zonder bericht | **teamleider** (of HJO), bij "Trainingen afgelopen week" in Team | 2 (het zwaarst) |

- **Signaal alleen naar de HJO** ("Aandacht nodig"): bij **3 punten per fase** of **5 afmeldingen per seizoen**. Clubbeheerder stelt de grenzen en de "op tijd"-termijn in.
- De HJO ziet de geschiedenis (met reden, vervanger gevonden of afgelast) en **legt contact vast** (gesprek, gebeld, geappt + afspraak). Daarna verdwijnt het signaal, tenzij er opnieuw iets gebeurt.
- Toon: trainers zijn vrijwilligers. Het gesprek begint met een vraag ("Lukt het nog? Kunnen we helpen, bijv. met een assistent?").
- **De trainer ziet zijn eigen telling** in zijn profiel (geen verrassingen). Ouders en andere trainers zien niets.
- De teamleider ziet per training van de afgelopen week of de aanwezigheid is opgenomen; "geen aanwezigheid" is vaak het eerste teken dat de trainer er niet was.

---

## Besluit 20 — Periode afmelden en "trainer kan niet"
> **◐ Deels herzien door Besluit 95 (vervanger zoeken: coördinator, de teamleider helpt met ouders) en Besluit 115 (het bericht "Vervanger nodig" gaat naar teamleider en coördinator; de HO alleen zonder coördinator)** (zie Register).

### Een periode afmelden (ouder)
- In Planning (en vanuit het afmeldscherm): **"Afwezig voor een periode"** met van, tot en met, reden (standaard Vakantie) en opmerking.
- Alle trainingen en wedstrijden in die periode worden in één keer afgemeld; intrekken kan per activiteit. Trainer en teamleider krijgen één melding.
- Telt als gewone afmelding (voor kortere afwezigheid). Voor langdurige blessure of ziekte blijft **Langdurig afwezig** (Besluit 10).

### Trainer kan zelf niet
- Bij zijn training tikt de trainer **"Ik kan zelf niet"** en kiest: **vervanger zoeken** of **training afgelasten**.
- Vervanger zoeken: **teamleider en HJO** krijgen direct een melding met **"Ik neem over"** of **"Afgelasten"**; ouders kunnen zich melden via Taken ("Vervangende trainer").
- Wie overneemt, krijgt de training op Home en kan de aanwezigheid opnemen (een ouder tijdelijk, alleen voor die training).
- Afgelasten: ouders krijgen een urgente pushmelding; teamleider en HJO een melding.
- De trainer kan altijd nog "Ik kan toch" kiezen.
- Principe 7 ("er is altijd een vervanger") geldt zo ook voor de trainer zelf.

### Bewust niet
- **Ochtendbericht voor de trainer** en **weekoverzicht voor ouders**: te veel berichten, en de inhoud kan tot het laatste moment veranderen (zeker bij breedteteams waar spelers niet afmelden of te laat komen). De actuele stand staat in de app.

---

- **Aanvulling (23 september 2026): "ik kan niet" is bewust niet zichtbaar op Home.** Een opvallende knop nodigt uit tot makkelijk afmelden. De trainer vindt het ingeklapt onder de training (Aanwezigheid → kies de training → "Kun je zelf echt niet?"), met de uitleg dat het wordt vastgelegd en, binnen een dag voor de training, als te laat telt. Een reden is verplicht. Op Home staat alleen de status als de trainer al is afgemeld (vervanger gevonden of niet).
- **Bellen bij de drempel (stap 3):** de rij heeft drie knoppen met tekst: **Bel [ouder]**, **WhatsApp**, en **Contact vastleggen** (gebeld of geappt + afspraak). Pas na het vastleggen verdwijnt de stap.
## Besluit 19 — Clubberichten, urgent en vastzetten
> **◐ Deels herzien door Besluit 30 (vastgezet niet op Home), 95 (clubberichten: coördinator)** (zie Register).

- **Clubberichten herkenbaar:** berichten van de HJO of clubbeheerder krijgen het club-icoon en het label **"Club"**. Ze vallen op zonder dat ze urgent zijn.
- **Urgent alleen voor tijdgevoelige zaken** (vandaag of morgen, bijv. afgelasting): rood label, bovenaan, pushmelding met geluid en op Home tot het gelezen is. Afgelasten is altijd urgent. Niet alle HJO-berichten worden urgent (anders verliest "urgent" zijn waarde).
- **Vastzetten:** HJO, teamleider én trainer kunnen een bericht **1 of 2 weken** vastzetten (bij versturen of later, bij het eigen bericht). Het staat dan met een speldje bovenaan Berichten, ook als het gelezen is, en zakt daarna vanzelf weg. De afzender kan het eerder losmaken.
- Een vastgezet bericht staat bovenaan bij **Berichten** (sinds Besluit 30 niet meer op Home; urgente berichten wel).
- **Maximaal 2 vastgezette berichten per bereik** (per team, en voor de hele club); bij een derde wordt het oudste losgemaakt.

---

## Besluit 18 — Agenda-abonnement

- Ouders (en trainers en teamleiders voor hun team) kunnen **alle trainingen en wedstrijden in hun eigen agenda** zetten: Google Agenda, iPhone/Mac en Outlook.
- Werkt met de **open standaard iCalendar** (een abonnementslink). Geen abonnement of add-on nodig; het is een klein onderdeel van de server in versie 2.
- **Eén keer abonneren**, daarna loopt het het hele seizoen. Wijzigingen (verplaatst, afgelast) komen vanzelf in de agenda.
- De agenda ververst zelf (meestal binnen een uur, bij Google soms langer). Spoed blijft daarom via **pushmelding**.
- **Alleen lezen:** afmelden gaat altijd via ClubComm; in elke afspraak staat de link "Kan je kind niet? Meld af in ClubComm".
- Keuze: trainingen en/of wedstrijden. Bij meerdere kinderen staan alle teams erin.
- **Privacy:** persoonlijke, geheime link per persoon; in de agenda staat alleen bijv. "Training O10-1", geen gegevens van andere kinderen. Link te vernieuwen in het profiel (oude werkt dan niet meer).
- Te vinden in het profiel en (tot er geabonneerd is) bovenaan de Planning van de ouder.

---

## Besluit 17 — Module Materiaal
> **◐ Deels herzien door Besluit 50 (bericht van de trainer); herziening open bij Nog te bespreken** (zie Register).

- **Checklist per team bij de start van het seizoen**, in te vullen door de trainer (± 1 minuut).
- Per item: **In orde** of **Niet ontvangen**, met een knop "Alles in orde" om snel te beginnen, plus een opmerking.
- De app rekent mee: ballen en hesjes = **1 per speler** van het team; ballen maat 3 (mini's) of maat 4 (O8–O12).
- Standaardlijst: ballen, 40 hoedjes, hesjes (2 kleuren), minidoeltjes (t/m O10), ballentas, ballenpomp, EHBO-tas, keepershandschoenen (vanaf O8), trainingspak trainer. De **clubbeheerder** past de lijst aan.
- **Niet ontvangen** → automatisch een **mail naar de secretaris** (adres instelbaar; die persoon heeft geen account nodig) en een melding bij de HJO ("Aandacht nodig").
- De HJO (of secretaris) vinkt **"Geleverd"** aan; de trainer krijgt dan bericht.
- Het is geen voorraadsysteem: geen uitleenregistratie en geen kleding bestellen.
- **Wordt herzien (nog open, zie "Nog te bespreken"):** het doel is *verantwoordelijkheid*: de trainer tekent bij de start van het seizoen voor wat hij ontvangt en levert het aan het einde weer in. Alleen bij de start van het seizoen, niet per fase.

---

## Besluit 15 — Fases en opschaling
> **◐ Deels herzien door Besluit 32 (kaarten per seizoen), 25/95 (stap 3 trainer of coördinator, stap 4 coördinator, stap 5 HO), 105 (zones pas vanaf 6 keer gemeten)** (zie Register).

Gebaseerd op een jaarplanning onderbouw 2026/27 (de pilotclub is RKSV DCG).

### Fases
- Het seizoen volgt de **4 competitiefases**: fase 1 vanaf wo 19 aug 2026, fase 2 vanaf za 31 okt, fase 3 vanaf wo 20 jan 2027, fase 4 vanaf vr 2 apr (laatste training 4 jun, laatste wedstrijd 5 jun 2027).
- De aanwezigheidszones tellen **per fase**; bij een nieuwe fase begint de teller opnieuw.
- De clubbeheerder stelt de startdatum per fase in (vervangt de "blokken" uit Besluit 5).
- *Sinds Besluit 32 tellen kaarten en opschaling over het **hele seizoen**; de fases gelden nog voor de aanwezigheidszones.*
- Jaarplanning 2026/27 in de app: seizoen 19 aug – 5 jun; geen training in herfst-, kerst-, voorjaars- en meivakantie; Goede Vrijdag (26 mrt 2027) club dicht; onderbouw traint woensdag en vrijdag.

### Opschaling
| Stap | Wie | Wanneer | Wat |
|---|---|---|---|
| 1. Herinneren | app | eerste keer per fase | vriendelijke herinnering, geen kaart |
| 2. Waarschuwen | app | daarna | gele of rode kaart met uitleg (Besluit 32) |
| 3. Bellen of appen | **trainer of HJO** | bij een rode kaart | kort persoonlijk contact, vastleggen (gebeld/geappt, afspraak) of "begrijpelijk, geaccepteerd" |
| 4. Persoonlijk gesprek | **HJO** | opnieuw na het contact | gesprek met ouders, afspraak vastleggen |
| 5. Clubbesluit | **HJO + bestuur** | opnieuw na het gesprek | tweede gele kaart; club kan afscheid nemen (huidig clubbeleid) |

- De app **stelt de volgende stap voor**, maar neemt nooit zelf een besluit.
- Bij het signaal "bel of app de ouders" staan een bel- en een WhatsApp-knop.
- De stappen staan vooraf uitgelegd in de app (bij de kaarten), zodat ouders weten wat er gebeurt.
- Langdurig afwezig (gemeld): geen opschaling. Ernstige zaken (veiligheid, gedrag, thuissituatie): direct HJO + vertrouwenscontactpersoon, nooit via kaarten.

### Speeltijd (uit de jaarplanning)
- Geen vaste keeper: **elke week een andere speler de hele wedstrijd op doel**; het wisselschema kiest de speler die het minst keeper is geweest.

---

## Besluit 14 — Uitschrijven en account verwijderen
> **◐ Deels herzien door Besluit 72 (ontwikkelgegevens meteen gewist)** (zie Register).

Een ouder regelt dit **zelf** in het profiel, zonder tussenkomst van de club.

- **Kind uitschrijven** (stopt, andere club, verhuisd): kind verdwijnt uit het team en uit ClubComm. Trainer, teamleider en HJO krijgen een melding.
- **Account verwijderen:** naam, e-mail, telefoon en koppelingen worden gewist; daarna kan de ouder niet meer inloggen.
  - Kinderen zonder andere ouder in ClubComm worden daarbij ook uitgeschreven; heeft een kind nog een andere ouder, dan blijft het gekoppeld aan die ouder.
  - Is de ouder ook trainer of teamleider, dan krijgt de HJO een melding om een vervanger te zoeken.
- Altijd met een **bevestigingsstap** ("Weet je het zeker?") en uitleg wat er gebeurt.
- Aanwezigheid blijft alleen als **anonieme telling** in de teamcijfers bewaard (geen naam).
- Het **lidmaatschap** zegt de ouder apart op bij de ledenadministratie, **vóór 31 mei** per mail; de contributie loopt tot het einde van het seizoen (jaarplanning). De app zegt dat erbij.
- Nog uitwerken in versie 2: bewaartermijn van gegevens van oud-leden (AVG).

---

## Wie doet wat (overzicht)
*Bijgewerkt na Besluit 95. De volledige standaard per taak, met eigenaar en terugval, staat in `docs/onderzoek/taken-per-rol.md` (§4). De club kan alles aanpassen.*

| Taak | Eigenaar | Terugval |
|---|---|---|
| Afmelden (met reden), langdurig afwezig melden | Ouder | — |
| Aanwezigheid opnemen (training) | Trainer | vervangende trainer |
| Aanwezigheid en wissels (wedstrijd) | Trainer-coach | timekeeper (alleen wissels) |
| Ouders uitnodigen, aanmeldingen goedkeuren | Teamleider | trainer → coördinator (na 48 uur) → HO |
| Taken bij wedstrijden | Teamleider (met automatische oproepen) | trainer |
| Planning van het eigen team aanpassen | Trainer | coördinator → HO |
| Weekrooster en veldindeling, staf koppelen | Coördinator | HO |
| Clubberichten, noodbericht en afgelasten | Coördinator | HO |
| Spelers opvolgen, bellen bij de drempel | Trainer | coördinator → HO |
| Gesprek met ouders (stap 4) | Coördinator | HO |
| Clubbesluit (stap 5) | HO met het bestuur | clubbeheerder wijst aan |
| Trainers volgen, gesprekken en observaties | HO (of technisch coördinator) | clubbeheerder wijst aan |
| Beoordelen, ontwikkelgesprekken met ouder en kind | Trainer | — |
| Clubinstellingen, rollen, taken, modules, seizoen | Clubbeheerder (Besluit 96) | ClubComm-adviseur helpt |

---

## Handleidingen

PowerPoints per rol (bestuur, trainer, teamleider, ouders) en een kennismaking voor clubs staan in `docs/presentaties/` (maken met `maak.js`). **Worden bijgewerkt na de HO-stappen van Besluit 95**, samen met nieuwe voor de HO en de coördinator (verkoopmap, zie Openstaand).

**Sinds Besluit 151 (4-11):** nieuwe handleidingen en presentaties komen uit de functiekaarten (map docs/handleiding, nieuw). De PowerPoints hierboven zijn verouderd (laatst inhoudelijk 9-10) en blijven staan tot hun opvolger gepubliceerd is.

---

## Later / ideeën
- **Clubbibliotheek uitbreiden** (Besluit 161, 5-11): voorlopig geen bouwprioriteit. Als het terugkomt: de HJO selecteert oefenvormen, publiceren alleen met toestemming van de trainer of een deelafspraak, nooit automatisch.
- **Veldmaat als label bij een vorm** (voorstel 28-10, Besluit 132, nog geen antwoord): bijv. *¼ veld*, afgeleid uit het veld dat je in de tekentool kiest.
- **Favoriete zoekopdrachten en materiaal als filter** (voorstel ChatGPT 27-10, Besluit 131): pas bij een gedeelde vormenbank van de club; met minder dan 50 eigen vormen is het overkill.
- **Spelprincipes ook bij de wedstrijdobservatie** (idee 27-10, Besluit 131): als de 8 spelprincipes vaststaan, dezelfde lijst als onderwerp bij een observatie (Besluit 129). Dan zie je wat je in de training aanbood naast wat je in de wedstrijd terugzag.

- **Leerlijn die een training voorstelt, die je altijd aanpast** (vraag 27-10, Besluit 128): als de methodiek per week is uitgeschreven, zet ClubComm bij elke training het thema en de leerdoelen van de lijn klaar als **concept**, met passende vormen uit Mijn vormen. De trainer past aan op de opkomst en op wat er in de wedstrijd gebeurde ("ClubComm signaleert, mensen beslissen"). Advies: dit, niet alles zelf intikken en niet een vaste lijn.
- ~~**HO ziet de training bij een begeleidingsmoment**~~ → Besluit 134 (breder: de begeleider ziet het hele seizoen de trainingen; rechtenvoorstel wacht op akkoord).
- **Startopstelling bewaren in de tekentool** (idee 27-10, Besluit 124): je eigen beginpositie (bijv. 1-4-3-3 met tegenstander) met één tik bij elke nieuwe tekening. Nog niet besloten.
- **Reismiddel bij de routeknop** (idee 27-10, Besluit 121): in het profiel één keer kiezen *auto · OV · fiets*; de routeknop opent de kaarten-app meteen zo. Geen adres bewaren. Eerst een voorbeeld.
- **Huiswerk en filmpjes** (idee 24 sep 2026): de trainer deelt oefeningen voor thuis (een filmpje of een link) per team of per speler, gekoppeld aan de vaardigheden uit de beoordeling ("werken aan: aannemen"). Kind of ouder kan aangeven "gedaan". Eerst met links naar YouTube/Vimeo (geen eigen opslag). Filmpjes waarin kinderen te zien zijn alleen met toestemming van de ouders (AVG).
- **Fondsenwerving en teamkas** (idee 24 sep 2026, zoals bij Spond): acties voor het team of de club (bijv. een toernooi, nieuwe trainingspakken), bijdragen via een betaallink (bijv. Tikkie of Mollie), met een teller "zoveel opgehaald". Alleen via de penningmeester of het bestuur; eerst uitzoeken wat de club wil en mag. Mogelijk ook een verdienmodel voor ClubComm.
- **Beloningen** (punten, contributie terugverdienen) als optionele module die de HJO per club of team aanzet.
- **Planning uit voetbal.nl** koppelen.
- **Import uit Sportlink** (zie Besluit 2).
- **Uit de vergelijking met Teamy** (`docs/onderzoek/concurrent-teamy.md`): eerlijk clubrooster voor vrijwilligerstaken, meelezer (bijv. opa/oma die brengt), rollen en tags voor vrijwilligers.
- **Uit de vergelijking met VeldPlanner** (`docs/onderzoek/concurrent-veldplanner.md`): veldkaart bij een training (plattegrond met het veld van het team), veldindeling importeren uit Sportlink Club i.p.v. dubbel invoeren, infoscherm in de kantine, uitslag delen als nette post voor WhatsApp.
- *(Uitgewerkt in Besluit 95 en het stappenplan in `docs/onderzoek/taken-per-rol.md` §6.)* **Club inrichten bij de start (onboarding):** bij de verkoop samen met een bestuurslid de taakverdeling instellen: welke taak ligt bij welke rol (HJO, coördinator, clubbeheerder, secretaris…). De tabel "Wie doet wat" wordt dan per club instelbaar.
- *(Komt in de verkoopmap, zie Openstaand.)* **Handleiding bij de verkoop:** per rol en voor de clubbeheerder (opnieuw te maken).
- **Rol "bestuur (jeugdzaken)"** (idee 10 okt 2026, Besluit 98): alleen meekijken (rapporten, clubbesluit), geen dagelijkse signalen; de bovenste laag van de organisatielijn. Pas als een club erom vraagt.
- **Periodisering en thema's van de club** (idee 10 okt 2026, Besluit 99): per bouw en teamtype (selectie traint vaak 3×, breedte 2× per week) een jaarplan met periodes en voetbalinhoudelijke thema's, zichtbaar voor de trainer en te kiezen bij een begeleidingsmoment. Pas als de club haar visie en periodisering heeft uitgewerkt.
- **Scholing en bijeenkomsten voor trainers** (kerntaak 3 HO, Besluit 99).
- **Online hulp met AI:** een assistent die de app volledig kent en stap voor stap uitlegt, bijvoorbeeld "hoe zet ik de taken van X uit?" of "hoe zet ik deze module uit?". Scheelt telefoontjes.
- **Evaluatieformulier aan het einde van het seizoen** (ouders, trainers, teamleiders), zodat we per seizoen een rapport kunnen maken van wat beter kan.
- *(Deels in Besluit 95: rollen, wie doet mee aan de pilot.)* **Checklist rollen en taken bij de club:** per rol aankruisen "hebben wij", "wie doet het" en "in de pilot ja/nee" (o.a. vertrouwenscontactpersoon, ledenadministratie, wedstrijdsecretaris, VOG-controle, technisch jeugdcoördinator, kantine, vrijwilligers). Voor nu blijven de rollen: ouder, trainer, teamleider, coördinator, HJO, clubbeheerder.
- **Meer taken voor de takenlijst (Besluit 25)**, later stap voor stap uitbouwen. Alleen toevoegen wat de app ook echt ondersteunt:
  - *Nu vast bij trainer/teamleider, later instelbaar:* aanwezigheid opnemen · aanmeldingen van het eigen team goedkeuren · berichten aan het team sturen · wedstrijdinfo invullen (verzameltijd, tenue, adres)
  - *Seizoensstart en -einde:* teamindeling (Besluit 95: HO samen met de trainer) en doorstroom naar volgend seizoen · trainers en teamleiders werven · teamgegevens bijwerken · ouderavond/kennismaking
  - *Wedstrijden:* wedstrijdformulier en uitslag doorgeven · oefenwedstrijd of toernooi regelen · vervoer en taken bewaken
  - *Veiligheid en welzijn:* VOG-controle van trainers en teamleiders (signaal "trainer zonder VOG"; niet in de pilot) · doorverwijzen naar de vertrouwenscontactpersoon · blessure of ongeval vastleggen
  - *Trainers ondersteunen (besloten in Besluit 95, wordt de module Trainers begeleiden):* nieuwe trainers inwerken · trainingen bezoeken en feedback geven · trainersoverleg · trainingsstof of jaarplan delen
  - *Communicatie:* clubbrede agenda bijhouden (toernooien, clubdagen, stops)

---

## Nog te bespreken
- **Bewaartermijn trainersdossiers (Besluit 154):** bijvoorbeeld seizoen + 1 jaar archiveren, verwijderen als iemand geen trainer meer is. **Rol HJO met werkgebied:** houdt die voor de clubgegevens de rechten van de hele club (`priv.cc_admin()`)?
- **Documentatie (Besluit 151):** blijven de PowerPoints naast de PDF's bestaan (advies: ja voor bestuur en presentatie, alleen PDF voor trainers)? En wie mag een uitgave versturen: alleen de initiatiefnemer, of ook een HJO van een club?
- **KNVB-profiel vullen** (Besluit 135): leerlijnen, leerdoelen per leeftijd en sjablonen van de KNVB, gecontroleerd. Nodig voor A/B en minuten per leerdoel bij Swift en nieuwe clubs. Wie levert de inhoud, en welke bron is leidend?
- **Rechtenwijziging meekijken en clubbank** (Besluit 134): akkoord op het rechtenvoorstel.
- **Wat is spacing inhoudelijk?** (Besluit 131) Loslaten (het geleerde laten rusten), herstel, contrast of spelend leren? Pas daarna krijgt spacing een eigen soort of regels.
- **De 8 spelprincipes voor O13 en de leerdoelen als observeerbaar gedrag** (Besluit 131): de plekken staan klaar in het DCG-profiel; de inhoud stelt de initiatiefnemer vast.
- ~~**6e leerlijn**~~ ✅ vastgesteld als *Afwerken – benutten* (kerndocument 26-09, profiel v3).
- **Vaardigheden per gereedschap** (Besluit 138): startlijst van 37 in het DCG-profiel nakijken (schrappen of aanvullen).
- **Menu op de laptop als bovenbalk** (Besluit 138, herziet 122 deels): voorbeeld maken in de ClubComm-chat; raakt alle rollen en clubs.
- **Delen en overdragen van trainingen en periodisering** (Besluit 138): rechtenwijziging, samen met het rechtenvoorstel van Besluit 134.

- **Clubregels ook door de coördinator (Besluit 110):** verzamelen voor wedstrijden hoort bij de organisatie, maar alleen de clubbeheerder kan clubregels opslaan (rechten in de database). Bij DCG is dat geen probleem; bij een club met een aparte coördinator een deel van de regels voor de coördinator openzetten.

- **Beloning voor inzet en het teamkompas (DCG, 18-10, bijgewerkt 19-10):** gekozen vertrekpunt: **amuletten** (iedereen een voetbalamulet = zijn wapen; kompas-amuletten verdienen per fase; Captain DCG als teamkracht). Uitwerking (wat, hoe, wanneer, prompt voor stickers) in `docs/onderzoek/amuletten-concept-2026-10.md`. **19-10: blijft buiten ClubComm** — de eigen aanpak van deze trainer (kaarten van dik materiaal), geen functie voor alle clubs. Alleen opnieuw bekijken als de trainer er later zelf om vraagt. Let op: geen ranglijst of top 3 (Besluit 28, 29, 62), woorden in plaats van scores (Besluit 67).

- **Scheidsrechter betalen (DCG, O12 talententeam, 17-10):** vlaggen en fluiten worden een taak voor de ouders (Besluit 106). Nog overleggen of het team een scheidsrechter betaalt voor alle wedstrijden en de kosten deelt; dan vervalt de taak scheidsrechter bij thuiswedstrijden.
- **Eigen wisselschema: vooraf plannen of tijdens de wedstrijd?** (Besluit 106) Beide kan nu; na een paar wedstrijden bekijken wat de trainer gebruikt en het scherm daarop vereenvoudigen. Ook nog open: posities ruilen tussen twee veldspelers zonder wissel, en een andere speelwijze dan 1-4-3-3.

- **Materiaal: uitgeven en inleveren** (herziening van Besluit 17). Richting:
  - Trainer **tekent digitaal** bij de start van het seizoen voor het ontvangen materiaal (aantallen per item) en **levert het in** aan het einde; bij een trainerswissel volgt een overdracht.
  - Standaard alleen de **basis**: ballen, hoedjes, ballenzak, trainingspak. De rest kan erbij.
  - Verschilt per club, dus **instelbaar door de clubbeheerder**: welke spullen, hoeveel (clubbeleid, bijv. aantal ballen per team), per teamgroep (nu onderbouw, later bovenbouw).
  - **Wie is verantwoordelijk, verschilt per soort en per club:** trainingsmateriaal hoort bij de trainer; tenues kunnen in bruikleen zijn (bijv. selectieteams) en vallen dan vaak onder de teamleider; bij andere clubs kopen spelers hun eigen tenue. De clubbeheerder moet per soort materiaal kunnen kiezen wie tekent.
  - Nog uitzoeken: wie geeft uit en neemt terug (secretaris of materiaalbeheerder), trainingspak terug of niet, wie tekent bij een team zonder trainer, en of de trainer zelf extra spullen mag toevoegen.
- **Consequenties, nog open:** speler O13+ bij het gesprek betrekken; compliment bij verbetering; een dalingssignaal bij O13+. (De kaarten zelf zijn besloten in Besluit 32.)
- **Jaarplanning importeren:** de jaarplanning (trainingen, wedstrijden, oefenwedstrijden "zelf organiseren", teamuitje, zaalvoetbal, vrije dagen) kan het startpunt zijn voor de planning in ClubComm.
- **Analyse clubproblemen** (`docs/onderzoek/analyse-clubproblemen.md`): voorstellen voor wat ontbreekt (bereikbaarheid per ouder, VCP/gedragscode, "mijn kind twijfelt"). Nog niet besloten. *Afmelden namens de ouder is afgewezen (Besluit 34).* Adoptie door ouders ziet de gebruiker niet als risico (mail + push, uitleg, coulante start).

- ~~**Presentatie** voor het bestuur van RKSV DCG~~ *gedaan: `docs/presentaties/ClubComm-bestuur.pptx`; de rollenbeschrijving staat in Besluit 95.*
- ~~**Weekbericht voor ouders**~~ *besloten 10-10: afgewezen (principe 10), zie Afgewezen ideeën.*
- ~~**Huisstijl:**~~ *besloten 7-11 in Besluit 180 en `docs/DESIGN.md`.* één set icoontjes in één stijl (Lucide, in het prototype); kleur alleen met betekenis (groen = goed, oranje = aandacht, rood = probleem); verder rustig met het logo-blauw `#0D88F9` als hoofdkleur. **Besloten:** de app is altijd licht (witte achtergrond), ook als de telefoon op donkere modus staat.

---

## Afgewezen ideeën (niet opnieuw voorstellen)
Bewust niet gedaan, met de reden. Komt een van deze toch terug, zeg dan dat het is afgewezen en waarom; de initiatiefnemer beslist opnieuw.

| Idee | Waarom niet | Besluit |
|---|---|---|
| Navy (donkerblauwe) navigatie in de huisstijl | Te hard en zakelijk; het logo komt minder tot zijn recht (onderzoek 7-11) | 180 |
| Navigatie in ClubComm-blauw | Het blauwe logo valt weg tegen blauw (1,6:1), clubembleem en pion ook; blauw wordt versiering | 180 |
| Een nieuw of aangepast ClubComm-logo | Het bestaande logo is sterk herkenbaar en blijft ongewijzigd | 180 |
| Lettertype via Google Fonts | Stuurt het IP-adres van de gebruiker naar Google; zelf hosten | 180 |
| *Zoals vorige training*: de opstelling van de vorige training met één tik overnemen | Bij de O13 is er geen vaste basis (zieke kinderen, afwezigheid); de opstelling is elke training anders (initiatiefnemer 06-11) | 179 |
| Een automatische samenvatting van de vorige evaluatie in *Mee uit vorige*, of standaard de hele evaluatie tonen | Een samenvatting legt woorden in de mond van de trainer; alleen een letterlijke *Afspraak:*-zin en bestaande gegevens, de rest via de link | 144 |
| Het weekvoorstel vanzelf invullen in de training | De trainer beslist; het voorstel staat apart met *Weekvoorstel overnemen* | 144 |
| Versiebeheer of een wijzigingsgeschiedenis van trainingen | Eén momentopname van de oorspronkelijke planning is genoeg (Principe 10) | 144 |
| Accenten van de gekozen vormen als trainingsaccent tonen | Een accent hoort bij een trainingsplek en is een keuze van de trainer, geen optelsom van vormen | 144 |
| Adres, kaart of reistijd bij uitwedstrijden in de week van de begeleider | De begeleider kiest op thuis of uit; meestal een thuiswedstrijd. Reistijd is eerder afgewezen (Besluit 43) | 146 |
| Uitloop achteraf registreren (redenen, een automatische uitloopsamenvatting, extra evaluatievelden voor minuten) | De trainer wil een realistische planning vooraf, geen extra administratie achteraf; de echte minuten (Besluit 141) blijven bestaan | 142 |
| Tijdsrapportages of dashboards over werkelijke minuten | Geen functies bouwen alleen omdat de gegevens er zijn | 142 |
| Ombouwminuten per overgang berekenen, of een vaste norm (bijv. 10 min organisatie) voor elke club of leeftijd | Fictieve zekerheid; één handmatig organisatiebudget per training is genoeg | 142 |
| De duur van een vorm in de Vormenbank automatisch aanpassen na een training | Eén training zegt niets over de vorm; de trainer beslist | 142 |
| Aparte lijst *Aanbevolen voor A1* in de kolom *Mijn vormen* op de laptop (voorstel PR #92) | Eén venster voor elke club en elk scherm (Besluit 139); een tweede plek om hetzelfde te kiezen maakt het onrustig. Slepen en *+* blijven | 139 |
| Een vorm verbergen omdat hij niet bij het aantal spelers of de vaardigheid past (knop *past bij*) | ClubComm adviseert, de trainer beslist: wat minder past staat lager met de reden, niet weg | 139 |
| Shirtjes met cijfers in de tekening (zoals Rinus) | De initiatiefnemer kiest de rondjes en driehoeken; die zijn kleiner en duidelijker | 132 |
| Sterren "Voetbal echt" bij een vorm (zoals Rinus) | Een oordeel zonder vaste maat; het leerdoel, de weerstand en de fase zeggen al hoe wedstrijdecht een vorm is | 132 |
| Zestien oefenvormtypes als één keuzelijst op het scherm | Ze overlappen: ze mengen vorm, inhoud en weerstand (een 4 tegen 4 is partijvorm, SSG én wedstrijdvorm). Te veel keuze voor een vrijwilliger; ze staan nu onder *Meer precies* | 131 |
| Weerstand (over- en ondertal) zelf laten kiezen | Volgt uit de aantallen en het hoofdleerdoel; zelf kiezen kost een extra stap en kan niet kloppen | 131 |
| Methodische fase vast aan een vorm | Dezelfde vorm is in de ene training oefenleer en in de andere toepassing; de fase hoort bij de uitvoering (een vorm mag wel een aanbevolen fase hebben) | 131 |
| Bijhouden of een e-mail geopend is (open-tracking) | Klopt vaak niet: iPhones melden elke e-mail als geopend, andere blokkeren het; dan krijg je cijfers waar je niet op kunt vertrouwen. We laten zien hoe het aankwam, niet of het geopend is | 107 |
| Eigen naam aanpassen in het Profiel (of naam in de kennismaking) | Niet nodig (10-10): de club zet de naam goed bij het inrichten; bij een fout past de clubbeheerder hem aan (Besluit 45) | 45, 100 |
| Afmelden namens de ouder (door teamleider) | Informatie gaat van de bron de app in; geen taak voor een ander | 34 |
| Ochtendbericht voor de trainer, weekoverzicht of weekbericht voor ouders | Te veel berichten; de stand verandert tot het laatste moment; de week staat al op Home en in de Planning, wijzigingen krijgen meteen een bericht | 20, bevestigd 10-10 (principe 10) |
| Knop "Ik kan niet" opvallend op de Home van de trainer | Nodigt uit tot makkelijk afmelden | 20 |
| Ranglijsten: ouders die helpen, topscorers, trainer van de maand | Vergelijken ontmoedigt; eerlijke speeltijd en teamgevoel gaan voor | 28, 29, 62 |
| Clubbrede lijst van rode spelers | Spelers volgt de trainer; de HO kijkt per team | 11, 26, 34 |
| Losse spelers op de Home van HJO/HO | Die volgt de trainer, dan de coördinator | 34 |
| "Gezien"-knoppen bij ter informatie | Wegklikken is werk; een regel verdwijnt vanzelf | 34 |
| Weging van wedstrijden in de aanwezigheid | Het belang zit al in de termijn en de rode kaart | 34 |
| Cijfers 1–10 of smileys in het ontwikkelgesprek | Voelt als een rapport; KNVB gebruikt woorden | 67 |
| Vergelijkingstabel "jij zegt / ik zeg" | Maakt van het gesprek weer een beoordeling | 68 |
| Vier gespreksmomenten per seizoen | Te veel tijd voor vrijwilligers; twee is genoeg | 65 |
| Instelling per club voor de leeftijd van ontwikkelgesprekken | Simpel houden; de trainer beslist | 69 |
| Maandkalender | Onleesbaar op de telefoon | 4 |
| Automatisch posten in WhatsApp-groepen | Kan niet voor groepen; privacy | 9 |
| Inloggen met een magische link | Opent de browser in plaats van de app | 52 |
| Meten of een e-mail is geopend, gelezen-knop in de mail | Onbetrouwbaar en volgen zonder dat de ouder het merkt | 78 |
| Vervoer aanbieden zonder vraag, ophalen regelen in de app | Niet nodig; ouders lossen het samen op | 31 |
| Teamleider heeft een taak in vervoer | Iedereen brengt zijn eigen kind | 31 |
| Automatisch taken toewijzen, vervoer indelen, teams doorschuiven | Niet elke ouder kan elke taak; teams worden opnieuw ingedeeld | 76 |
| Tenue bij de wedstrijd | Bijna altijd hetzelfde | 33 |
| Signaal "planning loopt af" | De planning staat het hele seizoen klaar | 73 |
| SMS-knop | Weinig gebruikt | 40 |
| Animaties op het tactiekbord | Veel werk, weinig winst voor een training op het veld; twee of drie fases als losse tekeningen zeggen hetzelfde | 121 |
| Video's uploaden bij oefenvormen | Opslag kost geld en beelden met kinderen vallen onder de AVG; een link (YouTube, KNVB Rinus) volstaat | 121 |
| Trainingen die vanzelf klaarstaan of zich vanzelf aanpassen aan de opkomst | ClubComm signaleert, mensen beslissen; de trainer kiest het voorstel | 121 |
| Leerplatform met cursussen en certificaten voor trainers | De KNVB (Rinus, opleidingen) doet dat al; ClubComm verwijst met links bij het leerdoel | 121 |
| Vertrektijd berekenen vanaf het thuisadres, met drukte | Thuisadressen van gezinnen bewaren is gevoelig (AVG), drukte kan alleen met een betaalde dienst (zie Google Maps, Besluit 43), bij uitwedstrijden verzamelt het team vaak bij de club; de routeknop opent de kaarten-app al met de actuele drukte | 121 |
| Google Maps voor adressen | Betaalaccount en wat je typt gaat naar Google | 43 |
| Berichten verwijderen door ontvangers | Archiveren is veiliger | 57 |
| Zelfbeoordeling van de coach en een rapportcijfer in de evaluatie | Geen tijd in de bijeenkomst; geen cijfer | 93 |
| Schaal 1–5 op de KNVB-stellingen bij de observatie van een trainer | Voelt als beoordelen; we willen ontwikkelen en bewust maken met wat je zag | 99 |
| Privévragen aan trainers (kinderen, school) | Vraag naar het gevolg (beschikbaarheid), niet de reden (AVG, niet pushend) | 99 |
| Teamleider registreert of de trainer kwam, of praat met hem | Niet bevoegd, geen expertise, schaadt de band | 95 |
| De HO krijgt meldingen over organisatie (vakantie, clubberichten) | De HO is mentor: hij zoekt zelf op | 95 |

