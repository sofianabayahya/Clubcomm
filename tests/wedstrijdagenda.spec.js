// Besluit NNN: wedstrijdagenda (Sportlink). De clubbeheerder koppelt de link één keer; de app laat hem daarna nooit meer zien.
// Een wedstrijd die uit het programma verdwijnt, wordt een vraag bij Actie nodig. Verzonnen namen, nep-database.
const { test, expect } = require('@playwright/test');
const { volgFouten, controleer, nepDatabase, inloggen } = require('./hulp');
const TAG = { tag: ['@wedstrijd'] };
const LINK = 'https://data.sportlink.com/ical-team?token=proefcode-geheim-123';

const alsRol = (page, rol) => page.evaluate((rol) => CC.wisselRol(CC.me().rollen.findIndex((r) => r.rol === rol)), rol);

test('beheerder koppelt de agenda; de link komt daarna nergens meer terug', TAG, async ({ page }) => {
  const fouten = volgFouten(page); page.on('dialog', (d) => d.accept());
  await page.setViewportSize({ width: 390, height: 844 });
  await nepDatabase(page); await inloggen(page, 'admin@test.nl'); await alsRol(page, 'beheerder');
  await page.evaluate(() => CC.teamOpen('O12-1'));
  const blok = page.locator('#sheet');
  await expect(blok).toContainText('Wedstrijdagenda');
  await expect(blok).toContainText('elke woensdag, donderdag en zaterdag');
  await page.locator('#ag-l').scrollIntoViewIfNeeded();
  await page.screenshot({ path: 'test-results/wedstrijdagenda-koppelen.png' });
  // Geen Sportlink-adres: geweigerd, niets bewaard
  await page.locator('#ag-l').fill('https://voorbeeld.test/agenda.ics'); await page.locator('#sheet form[data-submit="agendaZet"] button').click();
  await expect(page.locator('#toast')).toContainText('geen agenda-link van Sportlink');
  expect(await page.evaluate(() => JSON.parse(sessionStorage.getItem('fake-sb-db')).agenda)).toBeUndefined();
  // Goed adres: gekoppeld, alleen de stand zichtbaar (na de bescherming tegen dubbel tikken, 1,5 s)
  await page.waitForTimeout(1600);
  await page.locator('#ag-l').fill(LINK); await page.locator('#sheet form[data-submit="agendaZet"] button').click();
  await expect(page.locator('#toast')).toContainText('Gekoppeld');
  await expect(blok).toContainText('Gekoppeld sinds');
  await expect(blok).toContainText('Nog niet opgehaald');
  expect(await page.content()).not.toContain('proefcode-geheim');
  expect(await page.evaluate(() => JSON.stringify([...CC.agendaStand.values()]))).not.toContain('proefcode-geheim');
  await page.waitForTimeout(3200); await page.locator('[data-act="agendaWegLink"]').scrollIntoViewIfNeeded(); await page.screenshot({ path: 'test-results/wedstrijdagenda-gekoppeld.png' });
  // Ophalen lukt al een paar keer niet: melding in het teamvenster
  await page.evaluate(async () => { const db = JSON.parse(sessionStorage.getItem('fake-sb-db')); db.agenda['O12-1'].fouten = 2; sessionStorage.setItem('fake-sb-db', JSON.stringify(db)); });
  await page.reload(); await expect(page.locator('nav.nav')).toBeVisible(); await alsRol(page, 'beheerder');
  await page.evaluate(() => CC.teamOpen('O12-1'));
  await expect(blok).toContainText('Ophalen lukt niet');
  // Ontkoppelen
  await page.locator('[data-act="agendaWegLink"]').click();
  await expect(page.locator('#toast')).toContainText('Ontkoppeld');
  await expect(blok).toContainText('Koppel de agenda van voetbal.nl');
  await controleer(page, fouten, 'wedstrijdagenda koppelen');
});

test('trainer en teamleider zien het blok niet; wel de vraag als een wedstrijd uit het programma verdwijnt', TAG, async ({ page }) => {
  const fouten = volgFouten(page);
  await page.setViewportSize({ width: 390, height: 844 });
  await nepDatabase(page); await inloggen(page, 'admin@test.nl'); await alsRol(page, 'trainer');
  expect(await page.evaluate(() => CC.agendaBlok(CC.S(), CC.m.team(CC.S(), 'O12-1')))).toBe('');
  await page.evaluate(() => { const S = CC.S(); const D = CC.date;
    S.acts.push({ id: 'w-weg', teamId: 'O12-1', soort: 'wedstrijd', datum: D.addDays(D.vandaag(), 9), tijd: '10:00', eind: '11:15', verzamel: '09:00', thuis: true, tegen: 'Testclub O13-2', veld: '', adres: '', afgelast: false, uitslag: null, sportlink: 'uid-proef', sportlinkWeg: D.vandaag() });
    CC.save(); CC.go('home'); });
  const rij = page.locator('[data-act="agendaWeg"]');
  await expect(rij).toContainText('Staat niet meer in het programma');
  await page.screenshot({ path: 'test-results/wedstrijdagenda-verdwenen.png' });
  await rij.click();
  await expect(page.locator('#sheet')).toContainText('Verplaatst, datum volgt');
  await expect(page.locator('#sheet')).toContainText('Gaat gewoon door');
  await page.waitForTimeout(400); await page.screenshot({ path: 'test-results/wedstrijdagenda-vraag.png' });
  await page.locator('[data-act="agendaGaatDoor"]').click();
  await expect(page.locator('#toast')).toContainText('gaat door');
  await expect(rij).toHaveCount(0);
  expect(await page.evaluate(() => { const a = CC.m.act(CC.S(), 'w-weg'); return [a.sportlinkWeg, a.sportlinkNegeer, a.afgelast]; })).toEqual([undefined, true, false]);
  await controleer(page, fouten, 'verdwenen wedstrijd');
});

test('ook de teamleider ziet de vraag, en een agenda die niet meer werkt', TAG, async ({ page }) => {
  const fouten = volgFouten(page);
  await nepDatabase(page);
  await page.evaluate(() => { const db = JSON.parse(sessionStorage.getItem('fake-sb-db')); db.agenda = { 'O12-1': { team_id: 'O12-1', url: 'https://data.sportlink.com/x', ingesteld_op: new Date().toISOString(), laatst_poging: new Date().toISOString(), laatst_ok: null, fouten: 2, uitkomst: 'Sportlink antwoordde 404' } }; sessionStorage.setItem('fake-sb-db', JSON.stringify(db)); });
  await inloggen(page, 'karim@test.nl'); await alsRol(page, 'teamleider');
  await page.evaluate(() => { const S = CC.S(); const D = CC.date;
    S.acts.push({ id: 'w-weg2', teamId: 'O12-1', soort: 'wedstrijd', datum: D.addDays(D.vandaag(), 9), tijd: '10:00', eind: '11:15', verzamel: '09:00', thuis: true, tegen: 'Testclub O13-2', veld: '', adres: '', afgelast: false, uitslag: null, sportlink: 'uid-proef', sportlinkWeg: D.vandaag() });
    CC.go('home'); });
  await expect(page.locator('[data-act="agendaWeg"]')).toHaveCount(1);
  await expect(page.locator('#app')).toContainText('werkt niet meer');
  await controleer(page, fouten, 'teamleider');
});
