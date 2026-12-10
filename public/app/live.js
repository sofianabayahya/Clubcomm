// ClubComm — live-versie: inloggen met een e-mailcode, gegevens uit de database, automatisch opslaan.
// Alleen actief als config.js is ingevuld en supabase.js geladen is. De demo (Besluit 89) draait op /demo, achter een
// toegangslijst (demo.js); ?demo werkt alleen nog op de eigen computer (tests, schermafbeeldingen), niet online.
(function () {
  const CC = window.CC; const cfg = window.CC_CONFIG; const h = CC.h, icon = CC.icon, esc = CC.esc, D = CC.date;
  const lokaal = /^(localhost|127\.0\.0\.1|0\.0\.0\.0)$/.test(location.hostname);
  CC.demoPad = /^\/demo\/?$/.test(location.pathname);
  const demo = CC.demoPad || (lokaal && /[?&]demo\b/.test(location.search));
  if (!cfg || !cfg.url || !window.supabase || demo) { CC.live = false; return; }
  CC.live = true;

  const sb = window.supabase.createClient(cfg.url, cfg.key, { auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true } });
  CC.sb = sb;
  // Besluit 112: anoniem schermgebruik (per rol en scherm, geen naam). Lukt het niet, dan gewoon niets.
  CC.telScherm = (rol, scherm) => { if (!L.pid) return; sb.rpc('tel_scherm', { p_rol: rol, p_scherm: scherm }).then(() => {}, () => {}); };
  CC.haalGebruik = async (dagen) => { const { data, error } = await sb.rpc('schermgebruik_overzicht', { p_dagen: dagen }); if (error) throw error; return data || []; };
  CC.clubId = () => club;
  let club = cfg.club; // na inloggen: de club uit de koppeling
  const L = { stap: 'laden', email: '', fout: '', snap: new Map(), geweigerd: new Map(), bezig: false, opnieuw: false, timer: null, geladen: 0, pid: null, uitleg: '' };
  const WACHT = 'clubcomm-aanmelding-v1';
  const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* */ } }, del(k) { try { localStorage.removeItem(k); } catch (e) { /* */ } } };

  // ---------- Laden ----------
  const alleRijen = async () => {
    const uit = []; const stuk = 1000;
    for (let van = 0; ; van += stuk) {
      const { data, error } = await sb.from('rij').select('soort,id,scope,team_id,speler_id,persoon_id,act_id,data').eq('club_id', club).order('soort').order('id').range(van, van + stuk - 1);
      if (error) throw error;
      uit.push(...data); if (data.length < stuk) break;
    }
    return uit;
  };
  const snapshot = (S) => { L.snap = new Map(); CC.naarRijen(S, club).forEach((r, k) => L.snap.set(k, JSON.stringify(r))); };
  const laden = async () => {
    const rijen = await alleRijen();
    const S = CC.uitRijen(rijen, D.vandaag());
    CC.zetS(S); if (CC.trBorgOrigineel) CC.trBorgOrigineel(S); snapshot(S); L.geladen = Date.now();
    // Besluit 159: eigen trainingen en vormen die nog met een oude scope in de database staan (bijv. 'eigen' van vóór meekijken),
    // één keer opnieuw opslaan met de scope die de app nu bepaalt. Alleen eigen rijen; nooit die van een ander.
    const ik = L.pid || (CC.me && CC.me() ? CC.me().id : null); let om = 0;
    rijen.forEach((r) => { if (!ik || r.persoon_id !== ik || !['vormen', 'trainingsplannen'].includes(r.soort)) return;
      const k = `${r.soort}|${r.id}`; const s = L.snap.get(k); if (!s) return; const o = JSON.parse(s);
      if (o.scope !== r.scope) { o.scope = r.scope; L.snap.set(k, JSON.stringify(o)); om++; } });
    if (om) CC.save();
    // Besluit 77: draait de server het automatische werk (laatste run < 2 uur geleden)? Dan doet de app het niet zelf.
    // Besluit 83: wie krijgt pushmeldingen (alleen aan/uit, alleen voor de staf van het team)
    try { const { data: pa, error: pe } = await sb.rpc('push_status'); CC.pushAan = pe ? null : new Set(pa || []); } catch (e) { CC.pushAan = null; }
    try { const { data: t } = await sb.rpc('automaat_laatst', { p_club: club }); CC.opServer = !!t && Date.now() - new Date(t).getTime() < 2 * 3600e3; } catch (e) { CC.opServer = false; }
    await CC.agendaLaden();
    return S;
  };

  // Besluit NNN: wedstrijdagenda (Sportlink). De app ziet alleen de stand per team, nooit de link zelf.
  CC.agendaKan = true;
  CC.agendaLaden = async () => { try { const { data, error } = await sb.rpc('agenda_stand'); CC.agendaStand = new Map(error ? [] : (data || []).map((r) => [r.team_id, r])); } catch (e) { CC.agendaStand = new Map(); } };
  CC.agendaZetten = async (team, url) => { const { error } = await sb.rpc('agenda_link_zetten', { p_team: team, p_url: url }); if (error) throw new Error(error.message); await CC.agendaLaden(); };
  CC.agendaOntkoppelen = async (team) => { const { error } = await sb.rpc('agenda_link_weg', { p_team: team }); if (error) throw new Error(error.message); await CC.agendaLaden(); };

  // ---------- Opslaan: alleen wat veranderd is ----------
  CC.save = () => { clearTimeout(L.timer); L.timer = setTimeout(() => { L.timer = null; sync(); }, 400); };
  const RECHTEN = /row-level security|mag alleen|Alleen |niet|42501|P0001/i;
  const sync = async () => {
    if (!L.pid) return;
    if (L.bezig) { L.opnieuw = true; return; }
    L.bezig = true; let geweigerd = 0, offline = false; const afgewezen = [];
    try {
      // Besluit 144: eerste aanpassing van een geladen concept? Dan eerst de oorspronkelijke planning erbij
      if (CC.trBorgOrigineel) CC.trBorgOrigineel(CC.S());
      const nu = CC.naarRijen(CC.S(), club); const nieuw = []; const berichten = [];
      nu.forEach((r, k) => {
        const j = JSON.stringify(r); if (L.snap.get(k) === j || L.geweigerd.get(k) === j) return;
        // Clubinstellingen: alleen HJO/beheerder mag die opslaan. Vult de app bij iemand anders standaardwaarden aan
        // (bijv. bij het tekenen van een scherm), dan niet proberen en geen melding "niet opgeslagen" (Besluit 63).
        if (r.soort === 'club' && !(CC.me() && CC.me().rollen.some((x) => ['hjo', 'beheerder'].includes(x.rol)))) { L.geweigerd.set(k, j); return; }
        // Bestaande berichten: gelezen, antwoorden en archief veilig samenvoegen via de database (Besluit 57), zodat een
        // antwoord van een ander nooit wordt overschreven. Alleen de afzender mag daarnaast de rest wijzigen (vastzetten, intrekken).
        if (r.soort === 'msgs' && L.snap.has(k)) {
          const oud = JSON.parse(L.snap.get(k)).data; const zonder = (d) => JSON.stringify({ ...d, gelezen: 0, gelezenOp: 0, antw: 0, archief: 0 });
          if (r.data.van !== L.pid || zonder(oud) === zonder(r.data)) { berichten.push({ k, j, r, oud }); return; }
        }
        nieuw.push({ k, j, r });
      });
      const weg = [...L.snap.keys()].filter((k) => !nu.has(k));
      // Upsert in stukken; lukt een stuk niet, dan per rij (zodat één geweigerde rij de rest niet tegenhoudt)
      for (let i = 0; i < nieuw.length; i += 400) {
        const stuk = nieuw.slice(i, i + 400);
        const { error } = await sb.from('rij').upsert(stuk.map((x) => x.r), { onConflict: 'club_id,soort,id' });
        if (!error) { stuk.forEach((x) => L.snap.set(x.k, x.j)); continue; }
        if (!RECHTEN.test(error.message + ' ' + error.code)) { offline = true; break; }
        for (const x of stuk) {
          const { error: e2 } = await sb.from('rij').upsert(x.r, { onConflict: 'club_id,soort,id' });
          if (!e2) L.snap.set(x.k, x.j);
          else if (RECHTEN.test(e2.message + ' ' + e2.code)) { L.geweigerd.set(x.k, x.j); geweigerd++; afgewezen.push(x.r); console.warn('Niet opgeslagen', x.k, e2.message); }
          else { offline = true; break; }
        }
      }
      for (const b of berichten) {
        const gelezen = (b.r.data.gelezen || []).includes(L.pid) && !(b.oud.gelezen || []).includes(L.pid);
        const oudAntw = new Set((b.oud.antw || []).map((a) => JSON.stringify(a)));
        const antw = (b.r.data.antw || []).filter((a) => !oudAntw.has(JSON.stringify(a)) && a.van === L.pid);
        const inArch = (d) => (d.archief || []).includes(L.pid); const archief = inArch(b.r.data) === inArch(b.oud) ? null : inArch(b.r.data);
        if (!gelezen && !antw.length && archief === null) { if (b.r.data.van !== L.pid) L.geweigerd.set(b.k, b.j); else L.snap.set(b.k, b.j); continue; }
        const { error } = await sb.rpc('bericht_bij', { p_id: b.r.id, p_gelezen: gelezen, p_antw: antw, p_archief: archief });
        // Besluit 186: geweigerd is geen verbindingsfout; niet elke 15 seconden opnieuw proberen en geen "Geen verbinding"
        if (!error) L.snap.set(b.k, b.j); else if (RECHTEN.test(error.message + ' ' + error.code)) { L.geweigerd.set(b.k, b.j); console.warn('Bericht niet bijgewerkt', b.k, error.message); } else offline = true;
      }
      const perSoort = {}; weg.forEach((k) => { const [s, ...id] = k.split('|'); (perSoort[s] || (perSoort[s] = [])).push(id.join('|')); });
      for (const [soort, ids] of Object.entries(perSoort)) {
        const { error } = await sb.from('rij').delete().eq('club_id', club).eq('soort', soort).in('id', ids);
        if (!error) ids.forEach((id) => L.snap.delete(`${soort}|${id}`)); else offline = true;
      }
    } catch (e) { console.warn(e); offline = true; }
    L.bezig = false;
    // Besluit 117: wedstrijdgegevens (uitslag, doelpunten, wisselschema) die je niet mocht opslaan, gaan als voorstel naar de trainer
    const doorgestuurd = afgewezen.length && CC.wedVoorstel ? CC.wedVoorstel(CC.S(), afgewezen, L.pid) : 0;
    if (doorgestuurd) { geweigerd -= doorgestuurd; CC.save(); CC.render(); CC.toast('Doorgestuurd naar de trainer. Je hoeft niets meer te doen.'); L.opnieuw = true; }
    if (geweigerd > 0) CC.toast('Niet alles is opgeslagen: daarvoor heb je geen rechten. Laat het de trainer weten.', 'fout');
    if (offline) { CC.toast('Geen verbinding. We proberen het zo opnieuw.', 'fout'); clearTimeout(L.timer); L.timer = setTimeout(() => { L.timer = null; sync(); }, 15000); }
    if (L.opnieuw) { L.opnieuw = false; sync(); }
  };
  // Is alles opgeslagen? (dan mogen we veilig verversen)
  const allesOpgeslagen = () => {
    if (L.bezig) return false; const nu = CC.naarRijen(CC.S(), club); let ok = true;
    const admin = CC.me() && CC.me().rollen.some((x) => ['hjo', 'beheerder'].includes(x.rol));
    nu.forEach((r, k) => { if (!ok || (r.soort === 'club' && !admin)) return; const j = JSON.stringify(r); if (L.snap.get(k) !== j && L.geweigerd.get(k) !== j) ok = false; });
    return ok && [...L.snap.keys()].every((k) => nu.has(k));
  };
  CC.allesOpgeslagen = () => allesOpgeslagen();
  // Besluit 181: is deze ene rij opgeslagen? (voor het scorebord: 'ok', 'bezig', 'geweigerd' of 'wacht')
  CC.rijStatus = (soort, id) => { const k = `${soort}|${id}`; const r = CC.naarRijen(CC.S(), club).get(k); if (!r) return null; const j = JSON.stringify(r);
    if (L.snap.get(k) === j) return 'ok'; if (L.geweigerd.get(k) === j) return 'geweigerd'; return L.bezig || L.timer ? 'bezig' : 'wacht'; };
  // Voor onderzoek: welke regels verschillen van wat er opgeslagen is?
  CC.opslagVerschil = () => { const nu = CC.naarRijen(CC.S(), club); const uit = [];
    nu.forEach((r, k) => { const j = JSON.stringify(r); if (L.snap.get(k) !== j && L.geweigerd.get(k) !== j) uit.push(['anders', k, L.snap.get(k), j]); });
    [...L.snap.keys()].forEach((k) => { if (!nu.has(k)) uit.push(['weg', k]); }); return { bezig: L.bezig, uit }; };
  // Verversen (Besluit 48): bij terugkomen in de app en elke 30 seconden zolang de app open en zichtbaar is,
  // maar niet als iemand aan het typen is of een venster open heeft. Alleen opnieuw tekenen als er echt iets veranderd is.
  const ververs = async (dwing) => {
    if (!L.pid || document.hidden) return;
    if (!dwing && Date.now() - L.geladen < 20000) return;
    const actief = document.activeElement; const typt = actief && /INPUT|TEXTAREA|SELECT/.test(actief.tagName);
    // Niet verversen tijdens typen, met een venster open of tijdens het tekenen (de tekentool is een eigen scherm)
    const sheet = document.getElementById('sheet'); const tekent = document.getElementById('drawOverlay'); if (!dwing && (typt || (sheet && !sheet.hidden) || (tekent && !tekent.hidden))) return;
    if (!allesOpgeslagen()) { CC.save(); return; }
    const voor = L.snap; const bezVoor = JSON.stringify(CC.S().bezorgd || {}); // Besluit 107: ook als alleen "hoe kwam het aan" veranderde
    try {
      await laden();
      const anders = voor.size !== L.snap.size || [...L.snap].some(([k, v]) => voor.get(k) !== v) || bezVoor !== JSON.stringify(CC.S().bezorgd || {});
      if (anders || dwing) { const y = window.scrollY; CC.render(); window.scrollTo(0, y); }
    } catch (e) { console.warn(e); }
  };
  document.addEventListener('visibilitychange', () => ververs(false));
  // App naar de achtergrond of dicht (iPhone sluit snel): wat nog niet is opgeslagen, meteen versturen in plaats van na 0,4 s
  const nuOpslaan = () => { if (!L.pid || !L.timer) return; clearTimeout(L.timer); L.timer = null; sync(); };
  document.addEventListener('visibilitychange', () => { if (document.hidden) nuOpslaan(); });
  window.addEventListener('pagehide', nuOpslaan);
  setInterval(() => ververs(false), 30000);
  CC.ververs = () => ververs(true);

  // ---------- Inloggen ----------
  const scherm = (inhoud) => `<div class="login"><img src="assets/clubcomm-icon.png" class="login-logo" alt="ClubComm">${inhoud}</div>`;
  const foutRegel = () => (L.fout ? `<div class="info rood">${icon('circle-alert')}<span>${esc(L.fout)}</span></div>` : '');
  CC.loginScherm = () => {
    const hash = (location.hash || '').replace('#', '');
    if (L.stap === 'laden') return scherm(`<p class="zacht">Even laden…</p>`);
    if (L.stap === 'wacht') return scherm(`<h1>Bijna klaar!</h1><p class="zacht">${esc(L.uitleg)}</p><p class="zacht klein">Je krijgt een bericht zodra de teamleider je aanmelding heeft goedgekeurd.</p>
      <button class="knop" data-act="liveOpnieuw">Opnieuw proberen</button><button class="linkknop" data-act="liveUit">Uitloggen</button>`);
    if (L.stap === 'onbekend') return scherm(`<h1>Nog niet gekoppeld</h1><p class="zacht">Je bent ingelogd als <b>${esc(L.email)}</b>, maar dit e-mailadres is nog niet bekend bij ${esc(L.clubNaam || 'de club')}.</p>
      <div class="info">${icon('info')}<span>Heb je een uitnodiging van de teamleider (QR-code of link)? Open die, dan kun je je aanmelden. Gebruik je bij de club een ander e-mailadres? Log dan uit en log in met dat adres.</span></div>
      <button class="knop" data-act="liveOpnieuw">Opnieuw proberen</button><button class="linkknop" data-act="liveUit">Uitloggen</button>`);
    if (hash.startsWith('uitnodiging-') && L.stap === 'mail') return uitnodiging(hash.slice(12));
    // Inloggen alleen met de code (Besluit 52): een knop in de mail opent de browser, niet de app op het beginscherm.
    if (L.stap === 'code') return scherm(`<h1>Check je mail</h1><p class="zacht">We hebben een mail gestuurd naar <b>${esc(L.email)}</b>. Typ de code van 6 cijfers uit de mail hieronder over.</p>${foutRegel()}${(() => { const w = store.get(WACHT); return w ? `<div class="info oranje">${icon('info')}<span>Je aanmelding${w.voor ? ` voor <b>${esc(w.voor)}</b>` : ''} is <b>nog niet verstuurd</b>. Dat gebeurt pas als je de code hebt ingevuld.</span></div>` : ''; })()}
      <form data-submit="liveCode" class="codeform"><label for="lc">Code uit de mail</label><input id="lc" name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="10" required placeholder="123456" autofocus><button class="knop">Inloggen</button></form>
      <p class="zacht klein">Geen mail binnen 2 minuten? Kijk bij <b>Ongewenste e-mail</b> (vooral bij Hotmail, Live en Outlook) en markeer de mail als "geen ongewenste e-mail". Vraag je een nieuwe code, dan werkt alleen de nieuwste. <button class="linkknop" data-act="liveNogmaals">Stuur opnieuw</button> · <button class="linkknop" data-act="liveTerug">Ander e-mailadres</button></p>`);
    return scherm(`<h1>ClubComm</h1><p class="zacht">Altijd in contact met je club</p>${foutRegel()}
      <form data-submit="liveMail" class="codeform"><label for="lm">Je e-mailadres</label><input id="lm" name="email" type="email" autocomplete="email" required placeholder="naam@voorbeeld.nl" value="${esc(L.email)}"><button class="knop">Stuur mij een inlogcode</button></form>
      <p class="zacht klein">Geen wachtwoord nodig. Je blijft ingelogd op dit apparaat.</p>`);
  };
  const uitnodiging = (teamId) => {
    if (!L.uitnod || L.uitnod.team !== teamId) { L.uitnod = { team: teamId, info: null }; sb.rpc('uitnodiging_info', { p_club: club, p_team: teamId }).then(({ data }) => { L.uitnod.info = data || {}; CC.render(); }); return scherm('<p class="zacht">Even laden…</p>'); }
    const i = L.uitnod.info || {}; CC.privacyClub = { naam: i.club };
    if (!i.team) return scherm(`<h1>Uitnodiging</h1><p class="zacht">Deze uitnodiging bestaat niet (meer). Vraag de teamleider om een nieuwe.</p><button class="knop" data-act="liveSluitUitnodiging">Naar inloggen</button>`);
    return scherm(`<h1>Aanmelden bij ${esc(i.team)}</h1><p class="zacht">${esc(i.club || '')} gebruikt ClubComm voor afmelden, planning en berichten.</p>${foutRegel()}
      <form data-submit="liveAanmelden" data-team="${esc(teamId)}" class="codeform">
        <label for="a-mail">Jouw e-mailadres</label><input id="a-mail" name="email" type="email" required autocomplete="email">
        <label for="a-ouder">Jouw naam</label><input id="a-ouder" name="ouder" required placeholder="Voor- en achternaam" autocomplete="name">
        <label for="a-kind">Voornaam van je kind</label><input id="a-kind" name="voor" required>
        <label for="a-kind2">Achternaam van je kind</label><input id="a-kind2" name="achter" required>
        <label for="a-tel">Jouw telefoonnummer (mag leeg)</label><input id="a-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="06 12345678"><p class="zacht klein">Alleen de trainer en teamleider zien dit, om je te bellen of te appen. Andere ouders niet.</p>
        <label class="vink"><input type="checkbox" name="ok" required><span>Ik heb de <a href="#" data-act="privacy">privacyverklaring</a> gelezen en geef toestemming dat de club de gegevens van mijn kind in ClubComm gebruikt.</span></label>
        <button class="knop" type="submit">Aanmelden</button></form>`);
  };
  const stuurCode = async (email) => {
    L.fout = ''; L.email = email;
    const { error } = await sb.auth.signInWithOtp({ email, options: { shouldCreateUser: true, emailRedirectTo: location.origin + location.pathname } });
    if (error) { L.fout = /rate|seconds|limit/i.test(error.message) ? 'Er is net al een inlogmail verstuurd. Gebruik de knop in die mail, of probeer het over een paar minuten opnieuw.' : `Versturen lukte niet: ${error.message}`; }
    else L.stap = 'code';
    CC.render();
  };
  CC.on('liveMail', (f) => stuurCode(f.email.value.trim().toLowerCase()));
  CC.on('liveNogmaals', () => stuurCode(L.email));
  CC.on('liveTerug', () => { L.stap = 'mail'; L.fout = ''; CC.render(); });
  CC.on('liveCode', async (f) => {
    const { error } = await sb.auth.verifyOtp({ email: L.email, token: f.code.value.trim(), type: 'email' });
    if (error) { L.fout = 'Deze code klopt niet of is verlopen. Vraag een nieuwe aan.'; CC.render(); return; }
    await naInloggen();
  });
  CC.on('liveAanmelden', (f) => {
    const tel = f.tel.value.replace(/[^0-9+]/g, ''); if (tel && !/^(\+\d{10,14}|0\d{9})$/.test(tel)) return CC.toast('Vul een geldig telefoonnummer in (bijv. 0612345678), of laat het leeg', 'fout');
    store.set(WACHT, { team: f.dataset.team, ouder: f.ouder.value.trim(), voor: f.voor.value.trim(), achter: f.achter.value.trim(), tel });
    history.replaceState(null, '', location.pathname);
    stuurCode(f.email.value.trim().toLowerCase());
  });
  CC.on('liveSluitUitnodiging', () => { history.replaceState(null, '', location.pathname); L.stap = 'mail'; CC.render(); });
  CC.on('liveOpnieuw', () => naInloggen());
  CC.on('liveUit', () => CC.logout());
  const oudLogout = CC.logout;
  CC.logout = async () => { await sb.auth.signOut().catch(() => {}); L.pid = null; L.stap = 'mail'; L.email = ''; oudLogout(); };

  // Na inloggen: koppelen aan de persoon in de club, eventuele aanmelding versturen, gegevens laden
  const naInloggen = async () => {
    if (L.inloggen) return L.inloggen; // niet twee keer tegelijk (code én inlogmelding)
    L.inloggen = inloggen().finally(() => { L.inloggen = null; });
    return L.inloggen;
  };
  const inloggen = async () => {
    L.stap = 'laden'; CC.render();
    const { data: sessie } = await sb.auth.getSession(); const user = sessie && sessie.session && sessie.session.user;
    if (!user) { L.stap = 'mail'; CC.render(); return; }
    L.email = user.email;
    const { data: kop, error } = await sb.rpc('koppel_mij');
    if (error) { L.stap = 'mail'; L.fout = `Er ging iets mis: ${error.message}`; CC.render(); return; }
    const wacht = store.get(WACHT);
    if (wacht) {
      const { error: e2 } = await sb.rpc('aanmelden', { p_club: club, p_team: wacht.team, p_ouder: wacht.ouder, p_voor: wacht.voor, p_achter: wacht.achter, p_akkoord: true, p_tel: wacht.tel || null });
      store.del(WACHT);
      if (!e2 && !(kop && kop.length)) { L.stap = 'wacht'; L.uitleg = `Je aanmelding voor ${wacht.voor} is verstuurd naar de teamleider.`; CC.render(); return; }
      if (!e2) CC.toast(`Aanmelding voor ${wacht.voor} verstuurd naar de teamleider`);
    }
    if (!kop || !kop.length) { L.stap = 'onbekend'; CC.render(); return; }
    L.pid = kop[0].persoon_id; club = kop[0].club_id || club;
    try { await laden(); } catch (e) { L.stap = 'mail'; L.fout = `Laden lukte niet: ${e.message}`; L.pid = null; CC.render(); return; }
    if (!CC.me()) { CC.zetSessie(L.pid); }
    CC.zetSessie(L.pid);
    if (!CC.me()) { L.stap = 'mail'; L.fout = 'Je account is gekoppeld, maar je gegevens konden niet worden geladen. Ververs de pagina.'; L.pid = null; CC.render(); return; }
    L.stap = 'klaar'; CC.render();
    // Getikt op een pushmelding: meteen het bericht openen (Besluit 53)
    const b = new URLSearchParams(location.search).get('bericht');
    if (b) { history.replaceState(null, '', location.pathname); if (CC.S().msgs.some((m) => m.id === b)) CC.open('bericht', { id: b }); }
    if (CC.pushVernieuw) CC.pushVernieuw();
    if (!b && CC.pushWelkom) CC.pushWelkom();
  };

  // ---------- Beheer: club vullen met voorbeelddata om te testen, of leegmaken ----------
  const vullen = async () => {
    const S = CC.generate(); const ik = CC.me(); const peter = S.people.find((p) => p.id === S.demo.peter);
    // De voorbeeld-HJO wordt jij; voorbeeldadressen kunnen geen mail ontvangen (.invalid)
    let json = JSON.stringify(S).split(`"${peter.id}"`).join(`"${ik.id}"`);
    // Voorbeeldadres van het sportpark vervangen door dat van de eigen club
    const club0 = CC.S().club; if (club0.sportpark) json = json.split('Sportpark De Voorbeeld, Voorbeeldlaan 1, Voorbeeldstad').join(club0.sportpark);
    const T = JSON.parse(json); T.people.forEach((p) => { if (p.id !== ik.id) p.email = p.email.replace(/@.*$/, '@demo.invalid'); });
    T.club = CC.S().club;
    const rijen = [...CC.naarRijen(T, club).values()].filter((r) => r.soort !== 'club');
    for (let i = 0; i < rijen.length; i += 800) {
      const { error } = await sb.rpc('club_vullen', { p_rijen: rijen.slice(i, i + 800) });
      if (error) { CC.toast(`Vullen mislukt: ${error.message}`, 'fout'); return; }
      CC.toast(`Bezig… ${Math.min(i + 800, rijen.length)} van ${rijen.length}`);
    }
    await laden(); CC.render(); CC.toast('Klaar: de club is gevuld met voorbeelddata');
  };
  CC.on('liveVullen', () => CC.sheet('Voorbeelddata laden', `<p>Dit vult de club met 16 voorbeeldteams, spelers, ouders en een seizoen aan afmeldingen, zodat je alles kunt uitproberen. <b>Jij</b> wordt de HJO in de voorbeelddata.</p><p class="zacht klein">De voorbeeldmensen hebben nep-e-mailadressen; niemand krijgt mail. Later maak je de club weer leeg voor de echte gegevens.</p><button class="knop vol" data-act="liveVullenOk">Voorbeelddata laden</button>`));
  CC.on('liveVullenOk', () => { CC.closeSheet(); vullen(); });
  CC.on('liveLeeg', () => CC.sheet('Club leegmaken', `<p><b>Alle</b> teams, spelers, ouders, afmeldingen en berichten worden verwijderd. De instellingen van de club en jouw account blijven.</p><p class="zacht klein">Dit kan niet ongedaan worden gemaakt.</p><form data-submit="liveLeegOk" class="codeform"><label for="ll">Typ LEEGMAKEN om te bevestigen</label><input id="ll" name="b" required autocomplete="off"><button class="knop vol rood">Club leegmaken</button></form>`));
  CC.on('liveLeegOk', async (f) => {
    if (f.b.value.trim() !== 'LEEGMAKEN') return CC.toast('Typ LEEGMAKEN in hoofdletters', 'fout');
    CC.closeSheet(); const { data, error } = await sb.rpc('club_leegmaken');
    if (error) return CC.toast(`Mislukt: ${error.message}`, 'fout');
    await laden(); CC.render(); CC.toast(`${data} rijen verwijderd`);
  });
  // Back-up (Besluit 37): de server maakt elke zondag een back-up (8 weken bewaard); de beheerder kan zelf een kopie downloaden
  CC.on('liveBackup', () => {
    const rijen = [...CC.naarRijen(CC.S(), club).values()];
    const blob = new Blob([JSON.stringify({ club, gemaakt: new Date().toISOString(), rijen }, null, 1)], { type: 'application/json' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `clubcomm-${club}-${D.vandaag()}.json`; document.body.appendChild(a); a.click(); a.remove();
    CC.toast(`Back-up gedownload (${rijen.length} rijen). Bewaar hem veilig: er staan persoonsgegevens in.`);
  });
  const origBeheerHome = CC.rollen.beheerder.schermen.home;
  CC.rollen.beheerder.schermen.home = (S) => origBeheerHome(S) + `${h.sectie('Gegevens')}<div class="lijst">
    ${h.rij({ ic: 'file-down', titel: 'Back-up downloaden', sub: 'Automatisch: elke zondag op de server (8 weken). Download af en toe zelf een kopie.', act: 'liveBackup' })}
    ${h.rij({ ic: 'circle-alert', titel: 'Foutmeldingen', sub: 'Wat er bij gebruikers misging (automatisch vastgelegd)', act: 'foutenOpen' })}</div>
    ${S.people.length <= 3 ? `${h.sectie('Testen')}<div class="lijst">
    ${h.rij({ ic: 'upload', titel: 'Voorbeelddata laden', sub: S.teams.length ? `${S.teams.length} teams in de club` : 'De club is nog leeg', act: 'liveVullen' })}
    ${h.rij({ ic: 'trash-2', titel: 'Club leegmaken', sub: 'Voor de start met echte gegevens', act: 'liveLeeg', kleur: 'rood' })}</div>` : ''}`;
  // Testen (voorbeelddata, leegmaken) alleen bij een nieuwe, (bijna) lege club; zodra er echte mensen zijn, weg (Besluit 63)

  // ---------- Starten ----------
  const origStart = CC.start;
  CC.start = () => {
    CC.zetS(CC.uitRijen([], D.vandaag())); // lege club tot de gegevens geladen zijn
    CC.zetSessie(null);
    L.stap = 'laden'; origStart();
    sb.auth.onAuthStateChange((ev) => { if (ev === 'SIGNED_IN' && !L.pid) naInloggen(); if (ev === 'SIGNED_OUT') { L.pid = null; } });
    naInloggen();
  };
})();
