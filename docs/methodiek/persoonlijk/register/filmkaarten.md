# Filmkaarten (wedstrijdcasussen) — concept

*Gemaakt met `register/filmkaarten.py` uit `methodiekregister.json`. Spoor 1, niet bewerken met de hand.*

**Regel: Geen code zonder seconde en signaal.** Een vaardigheid telt pas als "zeker" als het signaal uit het register (veld "signaal" van de kaart) op beeld te zien is, op een benoemde seconde. Bedoeling, kijkgedrag en praten zijn op uitzendbeeld meestal niet te zien; die tellen niet mee voor "zeker".

- **zeker**: het signaal is op de benoemde seconde zichtbaar
- **waarschijnlijk**: de situatie past, maar een deel van het signaal is niet goed te zien (afstand, camerahoek)
- **niet vast te stellen**: de code kan kloppen, maar het beeld laat het niet zien; niet registreren

## FK-001 Opbouwen vanuit achteruit (concept)

- **Wedstrijd:** Tsjechië – Spanje, UEFA Nations League, wedstrijdklok 08:11–08:44
- **In balbezit:** Spanje (wit), speelt van links naar rechts; tegenstander Tsjechië (rood)
- **Bron:** Schermopname van de uitzending (36 s), aangeleverd door de initiatiefnemer op 16-12-2026. Niet in de repository. Voor een les: naar de bron linken, niet verspreiden.
- **Einde:** Vanaf 0:33.3 staat het beeld stil (pauzeteken). Er volgt geen doelpoging in het fragment.
- **Lezingen:** Beoordeeld door Claude (beeld voor beeld, 4 beelden per seconde, verre kant vergroot) en door ChatGPT; verschillen opnieuw gecontroleerd op beeld.

### Fasen

| Tijd | P | Probleem | Wat er gebeurt |
|---|---|---|---|
| 0:00–0:12 | P2 | Vooruitgang creëren | Opbouw: indribbelen, vrijkomen achter de eerste druk, lokken en verplaatsen |
| 0:12–0:20 | P1 / P2 | Bal behouden onder druk, vooruitgang creëren | Verre kant onder druk, daarna opnieuw verplaatsen |
| 0:20–0:28 | P3 | Voordeel uitspelen | Vrije ruimte, versnellen, 2 tegen 1 |
| 0:28–0:33 | P4 | Een scoringskans creëren | Duel, teruggelegde bal; geen afwerking |

### Momenten

| Tijd | Klok | Team | Code | Vaardigheid | Waarneming | Zekerheid | Gezien door |
|---|---|---|---|---|---|---|---|
| 0:02.5–0:08 | 8:13–8:19 | aanval | A06 | Indribbelen om te lokken | De centrale verdediger dribbelt van de zestien tot over de boog; niemand stapt uit. | zeker | beide |
| 0:03–0:08 | 8:14–8:19 | verdediging | V08 | Passlijn tussen de linies afsluiten | Een rode middenvelder houdt de Spaanse controlerende middenvelder in de schaduw; de directe lijn blijft dicht. | waarschijnlijk | claude |
| 0:03–0:12 | 8:14–8:23 | verdediging | V01 | Passlijn dichtzetten | De lijnen naar de middenvelders zijn dicht, daarom kiest de centrale verdediger voor indribbelen. | zeker | beide |
| 0:08–0:19 | 8:19–8:30 | verdediging | V10 | Kantelen met de bal | Tsjechië schuift mee met de bal naar de verre kant. | waarschijnlijk | chatgpt |
| 0:08.5–0:09 | 8:19 | aanval | A07 | Achter de eerste druk positioneren | Een middenvelder staat naast/achter de eerste rode linie en krijgt de schuine pass. | zeker | beide |
| 0:08.5–0:09 | 8:19 | aanval | A01 | Passlijn openzetten | Dezelfde ontvanger: hij is op dit moment bereikbaar (niet in 0:00–0:07). | waarschijnlijk | beide |
| 0:09–0:10 | 8:20–8:21 | verdediging | V05 | Samen doordekken | Twee rode spelers sluiten de ontvanger samen in; hij speelt terug. | waarschijnlijk | beide |
| 0:09–0:10 | 8:20–8:21 | verdediging | V04 | Drukmoment herkennen | Druk direct na de aanname. | waarschijnlijk | beide |
| 0:10.5–0:11.3 | 8:21–8:22 | aanval | A02 | Een tegenstander lokken | Een rode speler stapt uit op de centrale verdediger. | zeker | chatgpt |
| 0:11.3–0:12 | 8:22–8:23 | aanval | A19 | Spel verplaatsen naar de vrije kant | De centrale verdediger verplaatst het spel naar de verre kant. | zeker | beide |
| 0:19.5–0:20.5 | 8:30–8:31 | aanval | A19 | Spel verplaatsen naar de vrije kant | Lange bal naar de lege rechterkant, waar nummer 12 instart. | zeker | beide |
| 0:20.5–0:27.5 | 8:31–8:38 | aanval | A16 | Versnellen na het uitspelen van druk | Nummer 12 neemt de bal mee en versnelt ongeveer 40 meter door de vrije ruimte. | zeker | beide |
| 0:20.5–0:28 | 8:31–8:39 | aanval | A05 | Breedte bieden | Nummer 11 blijft hoog en breed aan de zijlijn en houdt de linksback vast. | zeker | beide |
| 0:21–0:27 | 8:32–8:38 | verdediging | V12 | Aanval ophouden | De linksback wijkt terug tegenover de opkomende balbezitter terwijl ploeggenoten herstellen. | zeker | beide |
| 0:21–0:28 | 8:32–8:39 | verdediging | V15 | Samen vooruit of achteruit | De rode linie zakt samen terug. | waarschijnlijk | chatgpt |
| 0:21–0:30 | 8:32–8:41 | verdediging | V25 | Weer compact staan | Tsjechië sluit weer aan rond de eigen zestien. | waarschijnlijk | beide |
| 0:27.5–0:28.3 | 8:38–8:39 | aanval | A21 | Een verdediger lokken in 2 tegen 1 | Nummer 12 dribbelt op de linksback af; die kiest hem; nummer 12 speelt nummer 11 aan. | zeker | beide |
| 0:28–0:32 | 8:39–8:43 | verdediging | V17 | Voorzet voorkomen | Poging om de bal uit de gevaarlijke zone te houden; nummer 12 wordt ingesloten. | waarschijnlijk | beide |
| 0:28.5–0:30 | 8:39–8:41 | aanval | A29 | Het duel kiezen | Nummer 11 gaat zelf het duel aan en dribbelt de zestien in. | zeker | claude |
| 0:28.5–0:30 | 8:39–8:41 | verdediging | V18 | De binnenkant afsluiten | De binnenkant wordt niet afgesloten (tegenvoorbeeld). | waarschijnlijk | claude |
| 0:30.3–0:31.2 | 8:41–8:42 | aanval | A25 | Vrij voor de teruggetrokken voorzet | Nummer 11 legt terug; nummer 12 komt achter de eerste golf vrij. Hij wordt direct ingesloten; geen doelpoging. | zeker | beide (eerst door Claude onderschat) |

### Niet vast te stellen (niet registreren)

| Code | Tijd | Reden |
|---|---|---|
| A03 | 0:00–0:07 | Geen driehoek in beeld; de middenvelder staat juist in de schaduw. |
| A10 | 0:20–0:27 | Geen loopactie achter de laatste lijn te zien; Tsjechië zakt door de dribbel. |
| A11, A12, A04/A08 | 0:13–0:19 | Verre kant, spelers te klein; een derde-mancombinatie is niet vast te stellen. |
| A27 | 0:27–0:32 | Gaat over een bedoeling; die is op beeld niet te zien. |
| A17 | hele fragment | Posities worden verlaten, maar niet te zien of taken worden overgenomen. |
| Kijkgedrag en praten | hele fragment | Niet zichtbaar op uitzendbeeld; veel handelingsaccenten gaan juist hierover. |

### Bruikbaar voor een themales

- **Afspelen of zelf gaan?** (clip 0:20–0:33; A16, A05, A21, A29, A25): *Waarom speelt nummer 12 af, en waarom gaat nummer 11 even later zelf?*
- **De lijn is dicht: wat nu?** (clip 0:02–0:12; A06, A07, A02, A19, V01, V08): *Waarom speelt de centrale verdediger niet direct naar de middenvelder?*
