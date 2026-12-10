// ClubComm tests — Besluit NNN: wedstrijden bijhouden uit de Sportlink-agenda (iCal). Met een nagemaakte agenda
// (zelfde opbouw als een iCal-export, verzonnen ploegen en adressen). Draaien: npm test (of node --test tests/agenda.test.mjs)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { maakMotor, draaiClub, BESTANDEN, agendaAanDeBeurt } from '../supabase/functions/automaat/motor.mjs';

const require = createRequire(import.meta.url);
const { kleineClub } = require('./kleine-club.js');
const bron = Object.fromEntries(BESTANDEN.map((b) => [b, readFileSync(new URL(`../public/app/${b}`, import.meta.url), 'utf8')]));
const NU = () => Date.UTC(2026, 11, 16, 6, 45); // woensdag 16 december 2026, 07:45 in Nederland

const ics = (...events) => ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Sportlink//NL', ...events.flatMap((e) => ['BEGIN:VEVENT', ...e, 'END:VEVENT']), 'END:VCALENDAR'].join('\r\n');
const AGENDA = ics(
  ['UID:uid-a', 'DTSTART:20261219T100000Z', 'SUMMARY:Rksv Proef O13-8 - Buitenveld Test O13-2', 'LOCATION:Sportpark Proef'],
  ['UID:uid-b2', 'DTSTART;TZID=Europe/Amsterdam:20270123T100000', 'SUMMARY:AGT O13-1 - Rksv Proef O13-8', 'LOCATION:Sportpark Oost\\, Laan 1\\, 1000 AA Ergens'],
  ['UID:uid-n1', 'DTSTART:20261222T180000Z', 'SUMMARY:Rksv Proef O13-8 - VVT/Spart Test O13-3', 'LOCATION:Sportpark Proef, Veld', ' 3'],
  ['UID:uid-n2', 'DTSTART:20270213T090000Z', 'SUMMARY:Sporting Test O13-4 - Rksv Proef O13-8', 'LOCATION:Sportpark Noord\\, Weg 2\\, 2000 BB Elders'],
  ['UID:uid-f', 'DTSTART:20270109T090000Z', 'STATUS:CANCELLED', 'SUMMARY:Rksv Proef O13-8 - Atletico Test O13-5'],
  ['UID:uid-e', 'DTSTART:20270206T090000Z', 'SUMMARY:Zwanen Test O13-1 - Rksv Proef O13-8'],
  ['UID:uid-oud', 'DTSTART:20261205T080000Z', 'SUMMARY:SCPT O13-5 - Rksv Proef O13-8'],
);

const opzet = () => {
  const CC = maakMotor(bron, NU); const S = kleineClub(CC); CC.zetS(S);
  const w = (id, datum, tijd, thuis, tegen, extra = {}) => ({ id, teamId: 'O12-1', soort: 'wedstrijd', datum, tijd, eind: '', verzamel: CC.plusMin(tijd, -60), thuis, tegen, veld: '', adres: '', afgelast: false, uitslag: null, ...extra });
  S.acts = [
    w('wA', '2026-12-19', '12:00', true, 'Buitenveld Test O13-2', { sportlink: 'uid-a' }),
    w('wB', '2027-01-16', '10:00', false, 'AGT O13-1', { sportlink: 'uid-b' }),
    w('wC', '2027-01-30', '10:00', true, 'SCPT O13-5', { sportlink: 'uid-c' }),
    w('wD', '2026-12-20', '10:00', true, 'Rksv Proef O13-3'), // zelf toegevoegde oefenwedstrijd
    w('wE', '2027-02-06', '10:00', false, 'Zwanen Test O13-1', { sportlink: 'uid-e', afgelast: true }),
    w('wF', '2027-01-09', '10:00', true, 'Atletico Test O13-5', { sportlink: 'uid-f' }),
  ];
  S.afm = [{ id: 'f1', spelerId: 's2', actId: 'wB', reden: 'Familie', opm: '', tijd: '2026-12-01T10:00:00.000Z', door: 'p-o1' }];
  S.vervoer = { wB: { aanbod: [{ personId: 'p-o1', plekken: 3 }], plek: {}, vraag: {} } };
  return { CC, S };
};
const act = (S, id) => S.acts.find((a) => a.id === id);
const geenFouten = (u) => assert.deepEqual(u.verslag.filter((v) => v.startsWith('fout')), []);

test('iCal lezen: tijden in Nederlandse tijd, eigen team, thuis/uit, adres', () => {
  const { CC } = opzet(); const r = CC.icsLezen(AGENDA);
  assert.equal(r.ok, true); assert.equal(r.eigen, 'Rksv Proef O13-8');
  const e = (uid) => r.lijst.find((x) => x.uid === uid);
  assert.deepEqual([e('uid-a').datum, e('uid-a').tijd, e('uid-a').thuis, e('uid-a').tegen], ['2026-12-19', '11:00', true, 'Buitenveld Test O13-2']); // winter: UTC+1
  assert.deepEqual([e('uid-b2').tijd, e('uid-b2').thuis, e('uid-b2').locatie], ['10:00', false, 'Sportpark Oost, Laan 1, 1000 AA Ergens']); // TZID: zoals hij er staat
  assert.equal(e('uid-n1').tijd, '19:00'); assert.equal(e('uid-n1').locatie, 'Sportpark Proef, Veld3'); // gevouwen regel
  assert.equal(e('uid-f').afgelast, true);
  assert.equal(CC.icsLezen('<html>niet gevonden</html>').ok, false);
  // zomertijd: UTC+2
  assert.equal(CC.icsLezen(ics(['DTSTART:20270410T080000Z', 'SUMMARY:A - B'], ['DTSTART:20270417T080000Z', 'SUMMARY:A - C'])).lijst[0].tijd, '10:00');
});

test('agenda verwerken: nieuw, andere tijd, andere dag, afgelast en verdwenen', () => {
  const { CC, S } = opzet(); CC.me = () => S.people.find((p) => p.id === 'p-tl1');
  const voor = S.msgs.length; const u = CC.agendaVerwerk(S, 'O12-1', AGENDA);
  assert.equal(u.ok, true);
  // Andere tijd, zelfde dag, binnen 7 dagen: bijgewerkt, verzamelen schuift mee, bericht aan de ouders
  assert.deepEqual([act(S, 'wA').tijd, act(S, 'wA').verzamel, act(S, 'wA').wijziging.tijdWas], ['11:00', '10:00', '12:00']);
  // Andere dag (zelfde tegenstander, uit; het kenmerk uit Sportlink is veranderd): verplaatst, afmelding vervalt (bewaard), vervoer weg
  assert.equal(act(S, 'wB').datum, '2027-01-23'); assert.equal(act(S, 'wB').sportlink, 'uid-b2'); assert.deepEqual(u.verplaatst, ['wB']);
  assert.equal(S.afm[0].actId, null); assert.equal(S.afm[0].vervallen.actId, 'wB'); assert.equal(S.vervoer.wB, undefined);
  // Verdwenen uit Sportlink: niets veranderd, alleen een vraag; een zelf toegevoegde oefenwedstrijd blijft buiten beeld
  assert.equal(act(S, 'wC').sportlinkWeg, '2026-12-16'); assert.equal(act(S, 'wC').afgelast, false); assert.equal(act(S, 'wD').sportlinkWeg, undefined);
  // Afgelast in Sportlink: afgelast. Zelf afgelast en in Sportlink niet: blijft afgelast
  assert.equal(act(S, 'wF').afgelast, true); assert.equal(act(S, 'wE').afgelast, true);
  // Nieuw: erbij, met verzamelen volgens de clubregel; uitadres uit de agenda; het verleden blijft buiten beeld
  const n1 = S.acts.find((a) => a.datum === '2026-12-22'); const n2 = S.acts.find((a) => a.datum === '2027-02-13');
  assert.ok(n1 && n2); assert.equal(n1.thuis, true); assert.equal(n1.tijd, '19:00'); assert.ok(n1.verzamel);
  assert.equal(n2.thuis, false); assert.equal(n2.adres, 'Sportpark Noord, Weg 2, 2000 BB Elders'); assert.equal(n2.sportlink, 'uid-n2');
  assert.equal(S.acts.some((a) => a.datum === '2026-12-05'), false);
  assert.deepEqual([u.nieuw, u.gewijzigd, u.afgelast, u.weg], [2, 2, 1, 1]);
  // Berichten aan de ouders: andere tijd (binnen 7 dagen), andere dag (altijd), afgelast, nieuw binnen 7 dagen; elk een eigen id
  const nieuws = S.msgs.slice(voor).filter((m) => m.soort === 'nieuws');
  assert.deepEqual(nieuws.map((m) => m.onderwerp).sort(), ['Nieuwe wedstrijd di 22 dec', 'Wedstrijd afgelast', 'Wedstrijd verplaatst naar za 23 jan', 'Wedstrijd za 19 dec: andere tijd'].sort());
  assert.ok(nieuws.every((m) => m.tekst.includes('voetbal.nl') && m.ontvangers.includes('p-o1') && m.van === 'p-tl1'));
  const ids = S.msgs.map((m) => m.id); assert.equal(new Set(ids).size, ids.length);
  // Een tweede keer dezelfde agenda: niets meer te doen
  const n = S.msgs.length; const u2 = CC.agendaVerwerk(S, 'O12-1', AGENDA);
  assert.equal(u2.samenvatting, 'niets veranderd'); assert.equal(S.msgs.length, n);
});

test('servermotor: opslaan van de agenda, met de vervallen afmelding en zonder het vervoer', () => {
  const { CC, S } = opzet(); const rijen = [...CC.naarRijen(S, 'dcg').values()];
  const u = draaiClub(maakMotor(bron, NU), rijen, 'dcg', { 'O12-1': { tekst: AGENDA } }); geenFouten(u);
  assert.equal(u.agenda['O12-1'].ok, true);
  assert.ok(u.opslaan.some((r) => r.soort === 'acts' && r.id === 'wB' && r.data.datum === '2027-01-23'));
  assert.ok(u.opslaan.some((r) => r.soort === 'afm' && r.id === 'f1' && r.data.vervallen && r.act_id === null), 'afmelding vervalt ook in de database');
  assert.deepEqual(u.wegRijen.map((r) => r.soort).sort(), ['vervoer', 'vervoerAanbod']);
  // Alleen afmeldingen van de verplaatste wedstrijd; andere soorten die de server niet mag schrijven blijven buiten beeld
  assert.ok(u.opslaan.every((r) => ['msgs', 'acts', 'afm', 'taken', 'begeleidMomenten', 'ontwGesprek', 'ontwVerslag', 'autoVerstuurd', 'pres', 'speeltijdMin', 'speeltijdMogelijk', 'speeltijdKeeper', 'speeltijdSchema'].includes(r.soort)));
  // Een agenda die niet op te halen was: niets veranderd, wel een uitkomst
  const u2 = draaiClub(maakMotor(bron, NU), rijen, 'dcg', { 'O12-1': { fout: 'Sportlink antwoordde 404' } });
  assert.deepEqual(u2.agenda['O12-1'], { ok: false, samenvatting: 'Sportlink antwoordde 404' }); assert.equal(u2.opslaan.filter((r) => r.soort === 'acts').length, 0);
});

test('agenda aan de beurt: woensdag, donderdag en zaterdag vanaf 07:30, één keer per dag', () => {
  const nl = (d, u, m) => Date.UTC(2026, 11, d, u - 1, m); // december: Nederland = UTC+1
  const gisteren = new Date(nl(15, 8, 0)).toISOString();
  assert.equal(agendaAanDeBeurt(nl(16, 7, 29), gisteren), false); // wo, nog nachtrust
  assert.equal(agendaAanDeBeurt(nl(16, 7, 30), gisteren), true);  // wo 07:30
  assert.equal(agendaAanDeBeurt(nl(16, 12, 0), new Date(nl(16, 7, 30)).toISOString()), false); // vandaag al gedaan
  assert.equal(agendaAanDeBeurt(nl(17, 7, 45), new Date(nl(16, 7, 30)).toISOString()), true);  // do
  assert.equal(agendaAanDeBeurt(nl(18, 9, 0), new Date(nl(17, 7, 30)).toISOString()), false);  // vr
  assert.equal(agendaAanDeBeurt(nl(19, 7, 45), new Date(nl(17, 7, 30)).toISOString()), true);  // za
  assert.equal(agendaAanDeBeurt(nl(15, 10, 0), null), true); // net gekoppeld: meteen
});
