# Voorstel Spoor 1 — Beeld bij vaardigheden en themalessen in ClubComm

*Van Spoor 1 aan Spoor 3, 16-12-2026. Spoor 1 publiceert niet. Spoor 3 beoordeelt dit voorstel, geeft het een besluitnummer en bouwt pas na akkoord.*

**Maat: L.** De reden is de autorisatie: wie mag welke beelden zien. Er gaat geen video in de database en er worden geen persoonsgegevens opgeslagen.

## Aanleiding
- De initiatiefnemer ontleedt wedstrijdbeelden van **profwedstrijden** (eerste voorbeeld: Tsjechië – Spanje, Nations League) en koppelt ze aan inzichtelijke vaardigheden.
- Met die beelden wil hij themalessen geven: stilzetten op het beslismoment, een kijkvraag stellen, verder spelen.
- In Spoor 1 werkt daar een prototype van: `handboek/lesspeler.html` (getest in Chromium, op 1366 en 390 px).

## Verhouding tot Besluit 121 (afgewezen: video's uploaden bij oefenvormen)
Besluit 121 wees uploaden af om twee redenen:
- opslag kost geld;
- beelden met kinderen vallen onder de AVG.

Dit voorstel **blijft binnen dat besluit**:
- **ClubComm slaat geen video op.** Het bewaart alleen een **link** ("een link volstaat").
- **De video staat op opslag van de gebruiker zelf.** De initiatiefnemer koopt die opslag bij voor zijn eigen website. Een YouTube-link mag ook.
- **Alleen beelden van profwedstrijden of openbare wedstrijden.** Beelden van eigen jeugdspelers blijven **buiten** dit voorstel. Die vragen een apart besluit, met toestemming van ouders en afspraken over bewaren.

## (a) Inhoud voor dit profiel (DCG, Spoor 1)
Komt uit het methodiekregister, per clubprofiel en niet in de code (Besluit 123):
- **Filmkaarten:** per fragment de momenten, codes, zekerheid en wie het zag. Eerste voorbeeld: FK-001.
- **Themalessen:** een clip, stopmomenten met een kijkvraag, een slotvraag en de kaarten die erbij horen.
- **Leesregels** en de regel *"Geen code zonder seconde en signaal"*.
- **Families en rollen** van de vaardigheden. Dit bepaalt bij welke beslissing een beeld hoort.

## (b) Algemene functie voor alle clubs (Spoor 3)
1. **Beeld koppelen:** bij een vaardigheid uit het eigen opleidingsprofiel een of meer links naar een videofragment, met een begin- en eindtijd.
2. **Lesspeler:** de clip afspelen, automatisch stoppen bij de stopmomenten met een vraag, verder spelen, beeld voor beeld vooruit en terug, vertraagd herhalen.
3. **Twee weergaven:**
   - *Spelers*: alleen de vragen;
   - *Trainer*: met de momenten, codes en zekerheid.
4. **Lessen maken zonder programmeur.** De trainer zet zelf:
   - een stopmoment op de huidige seconde;
   - de vraag erbij;
   - een vaardigheid gekoppeld.

   Dit is de kern van de wens: *zelf een fragment toevoegen, stilzetten, ontleden en presenteren*.

## Te beslissen door de initiatiefnemer en Spoor 3
1. **Wie ziet het: besloten door de initiatiefnemer op 16-12: alleen hij zelf** (de beheerder van het profiel).
   - Geen trainers en geen spelers.
   - Lessen geeft hij zelf, vanaf zijn eigen scherm.
   - Daarmee blijft de autorisatie klein: één rol, geen delen.
   - Delen met trainers of spelers kan later, maar alleen met een nieuw besluit.
2. **Rechten op uitzendbeelden.**
   - Het advies: **niet openbaar**. Alleen ingelogd, of via een niet-openbare link, en korte fragmenten.
   - Dit is geen juridisch advies. Bij twijfel: linken naar de bron in plaats van zelf opslaan.
3. **Videoformaat:** mp4 (H.264), voorbereid op starten zonder eerst alles te downloaden ("faststart"). Een iPhone-schermopname (.mov) moet eerst worden omgezet.
   - *Voorbeeld:* de clip van 36 s werd van 244 MB naar 9 MB.
4. **Plek in de app:** bij de vaardigheid (encyclopedie) én als eigen tabblad *Themalessen* bij Training. Dit gaat eerst als voorbeeld op 390 px naar de initiatiefnemer.

## Wat er al is (Spoor 1)
- `register/filmkaarten.py`: FK-001, versie 2, met 3 lessen en 7 stopmomenten.
- `handboek/lesspeler.py` maakt `lesspeler.html`: een losse pagina zonder server.
  - De video kies je op je eigen apparaat of via een link.
  - Getest: stopt op 0:10.5, 0:14.5 en 0:16.5, zonder fouten.
