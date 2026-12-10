// ClubComm — Besluit NNN: wedstrijden bijhouden uit de Sportlink-agenda (iCal) van een team.
// De server (Edge Function "automaat") haalt op woensdag, donderdag en zaterdag de agenda op en roept CC.agendaVerwerk aan,
// met dezelfde regels als de app (Besluit 77). Wat ClubComm vanzelf doet (feiten van de bond, Besluit 184):
// - nieuwe wedstrijd: erbij (verzamelen volgens de clubregel); binnen 7 dagen een bericht aan de ouders;
// - andere tijd of dag: bijwerken via CC.wedOpslaan (verzamelen schuift mee; andere dag = afmeldingen en taken vervallen
//   en altijd een bericht; zelfde dag binnen 7 dagen een bericht);
// - afgelast in Sportlink: afgelast met bericht.
// Wat ClubComm níet zelf doet ("ClubComm signaleert, mensen beslissen"): een wedstrijd die verdwijnt, wordt een vraag bij
// Actie nodig (verplaatst, datum volgt · afgelast · gaat door). Een zelf afgelaste wedstrijd gaat nooit vanzelf weer door.
// In de app: Teams → team → Wedstrijdagenda (link zetten, alleen HJO/clubbeheerder; de link komt nooit terug in de app).
(function () {
  const CC = window.CC; if (!CC) return; const M = CC.m, D = CC.date, h = CC.h, esc = CC.esc, icon = CC.icon;
  const BRON = 'Bijgewerkt vanuit het wedstrijdprogramma op voetbal.nl.';

  // ---------- iCal lezen (RFC 5545, alleen wat we nodig hebben) ----------
  const twee = (n) => String(n).padStart(2, '0');
  // Laatste zondag van een maand (UTC), voor de zomertijd in Nederland (zonder Date-tijdzones: werkt ook in de servermotor)
  const laatsteZondag = (j, m) => { const dag = new Date(Date.UTC(j, m + 1, 0)).getUTCDate(); const wd = new Date(Date.UTC(j, m, dag)).getUTCDay(); return dag - wd; };
  const nlUitUtc = (j, mo, d, u, mi) => { const ms = Date.UTC(j, mo - 1, d, u, mi);
    const zomer = ms >= Date.UTC(j, 2, laatsteZondag(j, 2), 1) && ms < Date.UTC(j, 9, laatsteZondag(j, 9), 1);
    const x = new Date(ms + (zomer ? 2 : 1) * 3600e3);
    return { datum: `${x.getUTCFullYear()}-${twee(x.getUTCMonth() + 1)}-${twee(x.getUTCDate())}`, tijd: `${twee(x.getUTCHours())}:${twee(x.getUTCMinutes())}` }; };
  const tijdstip = (naam, waarde) => { const m = String(waarde).match(/^(\d{4})(\d{2})(\d{2})(?:T(\d{2})(\d{2})\d{0,2}(Z?))?$/); if (!m) return null;
    if (!m[4]) return { datum: `${m[1]}-${m[2]}-${m[3]}`, tijd: '' };
    if (m[6] === 'Z') return nlUitUtc(+m[1], +m[2], +m[3], +m[4], +m[5]);
    // Met TZID (Europe/Amsterdam) of zonder zone: het is de tijd zoals hij er staat (Nederlandse tijd)
    return { datum: `${m[1]}-${m[2]}-${m[3]}`, tijd: `${m[4]}:${m[5]}` }; };
  const ontsnap = (x) => String(x || '').replace(/\\n/gi, '\n').replace(/\\([,;\\])/g, '$1').trim();
  const schoon = (x) => String(x || '').replace(/\((zon|zat|zo|za)\)/ig, '').replace(/\s+/g, ' ').trim();
  CC.agendaNorm = (x) => schoon(x).toLowerCase().replace(/[^a-z0-9]/g, '');
  // Geeft { ok, lijst: [{ uid, datum, tijd, thuisTeam, uitTeam, locatie, afgelast }], fout }
  CC.icsLezen = (tekst) => {
    const t = String(tekst || '').replace(/\r\n?/g, '\n').replace(/\n[ \t]/g, '');
    if (!/BEGIN:VCALENDAR/i.test(t)) return { ok: false, fout: 'geen agenda (iCal) ontvangen', lijst: [] };
    const lijst = [];
    t.split(/BEGIN:VEVENT/i).slice(1).forEach((blok) => { const v = {};
      blok.split(/END:VEVENT/i)[0].split('\n').forEach((r) => { const i = r.indexOf(':'); if (i < 1) return; const naam = r.slice(0, i).split(';')[0].toUpperCase(); if (!(naam in v)) v[naam] = r.slice(i + 1); });
      const start = tijdstip('DTSTART', (v.DTSTART || '').trim()); const sum = schoon(ontsnap(v.SUMMARY));
      if (!start || !sum) return;
      // "Thuisteam - Uitteam" (Sportlink zet het thuisteam voorop, zoals op voetbal.nl)
      const delen = sum.split(/\s+[-–—]\s+|\s+vs\.?\s+/i);
      const afgelast = /CANCELLED/i.test(v.STATUS || '') || /afgelast/i.test(sum) || /afgelast/i.test(ontsnap(v.DESCRIPTION));
      lijst.push({ uid: (v.UID || '').trim(), datum: start.datum, tijd: start.tijd, thuisTeam: schoon(delen[0].replace(/^(wedstrijd|competitie|beker|oefen\w*)\s*:\s*/i, '')), uitTeam: schoon(delen.slice(1).join(' - ')), locatie: ontsnap(v.LOCATION).replace(/\s*\n\s*/g, ', '), afgelast }); });
    // Eigen team = de naam die het vaakst voorkomt (zoals bij plakken)
    const tel = {}; lijst.forEach((e) => [e.thuisTeam, e.uitTeam].forEach((n) => { if (n) tel[n] = (tel[n] || 0) + 1; }));
    const eigen = Object.keys(tel).sort((a, b) => tel[b] - tel[a])[0] || '';
    lijst.forEach((e) => { e.thuis = e.thuisTeam === eigen; e.tegen = e.thuis ? e.uitTeam : e.thuisTeam; });
    return { ok: true, eigen, lijst: lijst.filter((e) => e.tegen) };
  };

  // ---------- Verwerken (server en test) ----------
  const nieuwsAanOuders = (S, a, onderwerp, tekst) => { const me = CC.me(); const t = M.team(S, a.teamId) || {};
    S.msgs.push({ id: `b${Date.now()}`, van: me.id, soort: 'nieuws', verloopt: a.datum, bereik: a.teamId, onderwerp, tekst: `${tekst}\n\n${BRON}`, tijd: new Date().toISOString(), ontvangers: M.oudersVan(S, a.teamId), gelezen: [], antw: [], urgent: true, gepland: null, actId: a.id });
    if (t.trainerId && t.trainerId !== me.id) S.msgs.push({ id: `b${Date.now()}t`, van: 'systeem', soort: 'melding', bereik: 'Ter informatie', onderwerp: `${CC.tn(a.teamId)}: ${onderwerp.toLowerCase()}`, tekst: `${tekst} ${BRON} Je hoeft niets te doen.`, tijd: new Date().toISOString(), ontvangers: [t.trainerId], gelezen: [], antw: [], urgent: false, gepland: null }); };
  const wieTegen = (a) => `${a.thuis === false ? 'uit bij' : 'thuis tegen'} ${a.tegen || 'de tegenstander'}`;
  // Elk nieuw bericht een eigen id (in één ronde kunnen er meer in dezelfde milliseconde ontstaan) en de bron erbij
  const naloop = (S, voor) => { const ids = new Set(S.msgs.slice(0, voor).map((m) => m.id));
    S.msgs.slice(voor).forEach((m, i) => { while (ids.has(m.id)) m.id = `${m.id}${i}`; ids.add(m.id);
      if (m.soort === 'nieuws' && !String(m.tekst).includes(BRON)) m.tekst = `${m.tekst}\n\n${BRON}`; }); };

  // tekst = de iCal-tekst van het team. Geeft { ok, nieuw, gewijzigd, afgelast, weg, verplaatst: [actId], samenvatting }
  CC.agendaVerwerk = (S, teamId, tekst) => {
    const r = CC.icsLezen(tekst); if (!r.ok) return { ok: false, samenvatting: r.fout };
    const t = M.team(S, teamId); if (!t) return { ok: false, samenvatting: 'team bestaat niet meer' };
    const vandaag = D.vandaag(); const n = (x) => CC.agendaNorm(x);
    const ev = r.lijst.filter((e) => e.datum >= vandaag && e.tijd);
    const games = S.acts.filter((a) => a.teamId === teamId && M.isWed(a) && !a.uitslag && (a.datum >= vandaag || a.verplaatst));
    const paren = []; const vrijE = new Set(ev); const vrijA = new Set(games);
    const koppel = (vind) => { [...vrijE].forEach((e) => { const kand = [...vrijA].filter((a) => vind(a, e)); if (kand.length !== 1) return;
      const a = kand[0]; if ([...vrijE].filter((x) => vind(a, x)).length !== 1) return; paren.push([a, e]); vrijE.delete(e); vrijA.delete(a); }); };
    koppel((a, e) => a.datum === e.datum && n(a.tegen) === n(e.tegen));            // 1. zelfde dag en tegenstander
    koppel((a, e) => !!e.uid && a.sportlink === e.uid);                            // 2. zelfde kenmerk uit Sportlink
    koppel((a, e) => a.datum === e.datum);                                         // 3. zelfde dag (tegenstander anders geschreven)
    koppel((a, e) => n(a.tegen) === n(e.tegen) && (a.thuis !== false) === e.thuis  // 4. zelfde tegenstander, thuis/uit: andere dag
      && !S.acts.some((x) => x !== a && x.teamId === teamId && M.isWed(x) && x.datum === e.datum));
    const uit = { ok: true, nieuw: 0, gewijzigd: 0, afgelast: 0, weg: 0, verplaatst: [] };
    paren.forEach(([a, e]) => { if (e.uid) a.sportlink = e.uid; delete a.sportlinkWeg;
      if (a.afgelast && !a.verplaatst) return; // zelf afgelast: nooit vanzelf weer door
      const voor = S.msgs.length;
      if (e.afgelast) { a.afgelast = true; uit.afgelast++;
        nieuwsAanOuders(S, a, 'Wedstrijd afgelast', `De wedstrijd van ${D.lang(a.datum)} (${wieTegen(a)}) gaat niet door. Hij staat als afgelast in het programma.`); naloop(S, voor); return; }
      const nieuw = {}; if (e.datum !== a.datum || a.verplaatst) nieuw.datum = e.datum; if (e.tijd !== a.tijd) nieuw.tijd = e.tijd;
      if (e.thuis !== (a.thuis !== false)) nieuw.thuis = e.thuis; if (n(e.tegen) !== n(a.tegen)) nieuw.tegen = e.tegen;
      if (!e.thuis && e.locatie && e.locatie !== (a.adres || '') && (a.adres || '') === '') nieuw.adres = e.locatie; // leeg uitadres aanvullen, een eigen adres blijft
      if (!Object.keys(nieuw).length) return;
      const andereDag = !!nieuw.datum;
      const res = CC.wedOpslaan(S, a, nieuw, { bericht: CC.wedBinnen(e.datum) || CC.wedBinnen(a.datum) });
      if (andereDag || res.andereDag) uit.verplaatst.push(a.id);
      uit.gewijzigd++; naloop(S, voor); });
    vrijE.forEach((e) => { if (e.afgelast) return; const voor = S.msgs.length;
      const a = CC.nieuweWed(S, t, { id: `w${e.datum.replace(/-/g, '')}${n(e.tegen).slice(0, 6)}${teamId.replace(/[^A-Za-z0-9]/g, '')}`, datum: e.datum, tijd: e.tijd, tegen: e.tegen, thuis: e.thuis });
      if (S.acts.some((x) => x.id === a.id)) a.id = `${a.id}${S.acts.length}`;
      if (!e.thuis && e.locatie) a.adres = e.locatie; if (e.uid) a.sportlink = e.uid; a.bron = 'sportlink';
      S.acts.push(a); uit.nieuw++;
      if (CC.wedBinnen(a.datum)) { nieuwsAanOuders(S, a, `Nieuwe wedstrijd ${D.kort(a.datum)}`, `Er is een wedstrijd bijgekomen: ${D.lang(a.datum)}, ${wieTegen(a)}.\nVerzamelen ${a.verzamel || '–'}, aftrap ${a.tijd}.\nKan je kind niet? Meld het af in ClubComm.`); naloop(S, voor); } });
    // Verdwenen: alleen wedstrijden die uit Sportlink kwamen; zelf toegevoegde (oefenwedstrijden) blijven buiten beeld
    vrijA.forEach((a) => { if (a.afgelast || !a.sportlink || a.sportlinkWeg || a.sportlinkNegeer || a.datum < vandaag) return; a.sportlinkWeg = vandaag; uit.weg++; });
    S.acts.sort((x, y) => (x.datum + x.tijd).localeCompare(y.datum + y.tijd));
    uit.samenvatting = [uit.nieuw ? `${uit.nieuw} nieuw` : '', uit.gewijzigd ? `${uit.gewijzigd} gewijzigd` : '', uit.afgelast ? `${uit.afgelast} afgelast` : '', uit.weg ? `${uit.weg} verdwenen` : ''].filter(Boolean).join(', ') || 'niets veranderd';
    return uit;
  };

  // ---------- Actie nodig: een wedstrijd die niet meer in het programma staat ----------
  CC.agendaRegels = (S, teamIds) => S.acts.filter((a) => teamIds.includes(a.teamId) && M.isWed(a) && a.sportlinkWeg && !a.afgelast && a.datum >= D.vandaag())
    .map((a) => h.rij({ ic: 'calendar-x', titel: `Staat niet meer in het programma: ${esc(D.kort(a.datum))}`, sub: `${esc(CC.tn(a.teamId))} · ${esc(wieTegen(a))} · wat is er gebeurd?`, act: 'agendaWeg', attrs: `data-id="${esc(a.id)}"`, kleur: 'oranje' }))
    .concat(teamIds.filter((tid) => { const st = CC.agendaStand && CC.agendaStand.get(tid); return st && st.fouten >= 2; })
      .map((tid) => h.rij({ ic: 'triangle-alert', titel: `Wedstrijdagenda ${esc(CC.tn(tid))} werkt niet meer`, sub: 'Ophalen lukt al twee keer niet. De clubbeheerder plakt een nieuwe link bij Teams.', kleur: 'oranje' })));
  CC.on('agendaWeg', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.id); if (!a) return;
    CC.sheet('Niet meer in het programma', `<p>De wedstrijd van <b>${esc(D.lang(a.datum))}</b> (${esc(wieTegen(a))}) staat niet meer in het programma op voetbal.nl. Er is geen reden bij gezet.</p>
      <p class="zacht klein">ClubComm heeft nog niets veranderd. Kies wat er aan de hand is; bij de eerste twee krijgen de ouders een bericht.</p>
      <div class="knoppen kolom"><button class="knop vol" data-act="wedDatumVolgtOk" data-id="${esc(a.id)}">${icon('clock')}Verplaatst, datum volgt</button>
      <button class="knop licht vol rood-tekst" data-act="wedstrijdAfgelast" data-id="${esc(a.id)}">${icon('ban')}Afgelast</button>
      <button class="knop licht vol" data-act="agendaGaatDoor" data-id="${esc(a.id)}">${icon('check')}Gaat gewoon door</button></div>`); });
  CC.on('agendaGaatDoor', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.id); if (!a) return; delete a.sportlinkWeg; a.sportlinkNegeer = true;
    CC.save(); CC.closeSheet(); CC.render(); CC.toast('Genoteerd: de wedstrijd gaat door'); });

  // ---------- Teams → team → Wedstrijdagenda (alleen HJO/clubbeheerder; de link komt nooit terug) ----------
  const tijdKort = (iso) => { if (!iso) return ''; const d = new Date(iso); return `${D.kort(D.iso(d))} ${twee(d.getHours())}:${twee(d.getMinutes())}`; };
  CC.agendaBlok = (S, t) => { const r = (CC.rol() || {}).rol; if (r !== 'beheerder' && r !== 'hjo') return '';
    const st = CC.agendaStand ? CC.agendaStand.get(t.id) : null;
    const sectie = h.sectie('Wedstrijdagenda');
    if (!CC.agendaKan) return `${sectie}<p class="zacht klein">Werkt in de echte versie: ClubComm haalt dan elke woensdag, donderdag en zaterdag het programma op van voetbal.nl.</p>`;
    const invoer = `<form data-submit="agendaZet" data-team="${esc(t.id)}" class="codeform"><label for="ag-l">Agenda-link van ${esc(t.naam)}</label>
      <input id="ag-l" name="l" type="url" inputmode="url" autocomplete="off" required placeholder="https://data.sportlink.com/ical-team?token=…">
      <p class="zacht klein">Op voetbal.nl of in de Sportlink-app: het team → agenda → link kopiëren. Na het koppelen laat ClubComm de link niet meer zien.</p>
      <button class="knop vol">${icon('calendar-plus')}Koppelen</button></form>`;
    if (!st) return `${sectie}<p class="zacht klein">Koppel de agenda van voetbal.nl. ClubComm kijkt dan elke woensdag, donderdag en zaterdag of er iets veranderd is en zet nieuwe wedstrijden en wijzigingen er zelf in.</p>${invoer}`;
    const kapot = st.fouten >= 2;
    return `${sectie}${kapot ? `<div class="info oranje">${icon('triangle-alert')}<span><b>Ophalen lukt niet</b> (${st.fouten}× achter elkaar). Misschien is de link verlopen. Plak een nieuwe link.</span></div>` : ''}
      <p>${icon('circle-check')} Gekoppeld sinds ${esc(tijdKort(st.ingesteld_op))}</p>
      <p class="zacht klein">${st.laatst_ok ? `Laatst opgehaald ${esc(tijdKort(st.laatst_ok))}${st.uitkomst ? ` · ${esc(st.uitkomst)}` : ''}` : 'Nog niet opgehaald: dat gebeurt binnen een kwartier (overdag).'}<br>Daarna elke woensdag, donderdag en zaterdag vanaf 07:30.</p>
      ${kapot ? invoer : `<details class="uitklap"><summary>Andere link (nieuw seizoen of ander team)</summary>${invoer}</details>`}
      <button class="linkknop rood-tekst" data-act="agendaWegLink" data-team="${esc(t.id)}">${icon('x')}Ontkoppelen</button>`; };
  CC.on('agendaZet', async (f) => { const t = f.dataset.team; const url = f.l.value.trim();
    if (!/^(https|webcal):\/\/data\.sportlink\.com\//i.test(url)) return CC.toast('Dit is geen agenda-link van Sportlink. Hij begint met https://data.sportlink.com/', 'fout');
    try { await CC.agendaZetten(t, url); CC.toast('Gekoppeld. Binnen een kwartier staat het programma erin.'); } catch (e) { CC.toast(e.message || 'Koppelen lukte niet', 'fout'); }
    if (CC.teamOpen) CC.teamOpen(t); });
  CC.on('agendaWegLink', async (el) => { const t = el.dataset.team; if (!confirm('Agenda ontkoppelen? Wedstrijden die er al staan, blijven staan.')) return;
    try { await CC.agendaOntkoppelen(t); CC.toast('Ontkoppeld'); } catch (e) { CC.toast(e.message || 'Ontkoppelen lukte niet', 'fout'); }
    if (CC.teamOpen) CC.teamOpen(t); });
})();
