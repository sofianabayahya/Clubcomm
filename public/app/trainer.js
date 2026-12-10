// ClubComm prototype — Trainer (Besluit 7): Home · Aanwezigheid · Berichten · Spelers · Speeltijd
(function () {
  const CC = window.CC; const D = CC.date, M = CC.m, h = CC.h, icon = CC.icon, esc = CC.esc;

  // ---------- Aanwezigheid opnemen (herbruikbaar: trainer, teamleider, wedstrijdbegeleider) ----------
  // Invullen kan vanaf de dag zelf tot een instelbaar aantal uur na de start (clubinstelling, standaard 48)
  const opnemenUur = () => CC.S().club.inst.opnemenUur || 48;
  CC.opnemenTot = (a) => new Date(D.start(a).getTime() + opnemenUur() * 3600e3);
  const kanOpnemen = (a) => !a.afgelast && a.datum <= D.vandaag() && new Date() < CC.opnemenTot(a);
  const volgende = { a: 'l', l: 'x', x: 'a' };
  CC.opnemenHtml = (S, a) => {
    const ui = CC.ui;
    const sp = M.spelers(S, a.teamId);
    const opgeslagen = S.pres[a.id];
    // Concept van de lijst. Bij elke weergave bijwerken: nieuwe spelers (net goedgekeurd) komen erbij en een afmelding
    // die intussen binnenkwam telt mee. Alleen wat de trainer zelf heeft aangetikt, blijft staan.
    const standaard = (pl) => { const st = M.status(S, pl, a); return opgeslagen && opgeslagen.s[pl.id] ? opgeslagen.s[pl.id] : ['afgemeld', 'langdurig', 'open'].includes(st.code) ? 'x' : 'a'; };
    if (!ui.draft || ui.draft.actId !== a.id) ui.draft = { actId: a.id, s: {}, getikt: {} };
    const ids = new Set(sp.map((pl) => pl.id));
    Object.keys(ui.draft.s).forEach((id) => { if (!ids.has(id)) delete ui.draft.s[id]; });
    sp.forEach((pl) => { if (!ui.draft.getikt[pl.id]) ui.draft.s[pl.id] = standaard(pl); });
    const d = ui.draft.s;
    const n = Object.values(d).filter((v) => v !== 'x').length;
    if (!kanOpnemen(a)) {
      const reden = a.afgelast ? 'Deze activiteit is afgelast.' : a.datum > D.vandaag() ? 'Aanwezigheid opnemen kan vanaf de dag zelf.' : `Invullen en corrigeren kon tot ${opnemenUur()} uur na de start.`;
      return `<div class="info">${icon('info')}<span>${reden}</span></div><div class="lijst compact">${sp.map((pl) => h.rij({ ic: h.avatar(pl.voornaam), titel: esc(M.naam(S, pl)), rechts: h.chip(M.status(S, pl, a)) })).join('')}</div>`;
    }
    return `${opgeslagen && opgeslagen.auto ? `<div class="info">${icon('info')}<span>Na de wedstrijd automatisch ingevuld: wie niet afmeldde, staat op aanwezig. Klopt iets niet? Tik op de naam en sla op.</span></div>` : ''}<p class="zacht klein">Iedereen staat op aanwezig. Tik op een naam: aanwezig → te laat → afwezig.</p>
      <div class="opnemen">${sp.map((pl) => {
        const st = M.status(S, pl, a); const v = d[pl.id];
        const sub = st.code === 'afgemeld' ? `Afgemeld: ${esc(st.afm.reden)}` : st.code === 'langdurig' ? 'Langdurig afwezig' : '';
        return `<button class="speler ${v}" data-act="tikSpeler" data-id="${pl.id}" aria-label="${esc(pl.voornaam)}: ${v === 'a' ? 'aanwezig' : v === 'l' ? 'te laat' : 'afwezig'}">
          <span class="sp-ic">${icon(v === 'a' ? 'check' : v === 'l' ? 'clock' : 'x')}</span><span class="rij-tekst"><b>${esc(M.naam(S, pl))}</b>${sub ? `<small>${sub}</small>` : ''}</span><span class="sp-status">${v === 'a' ? 'Aanwezig' : v === 'l' ? 'Te laat' : 'Afwezig'}</span></button>`;
      }).join('')}</div>
      <div class="plakvoet"><span><b>${n}</b> van ${sp.length} aanwezig</span><button class="knop" data-act="opslaanAanwezigheid" data-id="${a.id}">${opgeslagen ? 'Wijziging opslaan' : 'Opslaan'}</button></div>`;
  };
  CC.on('tikSpeler', (el) => { const d = CC.ui.draft.s; d[el.dataset.id] = volgende[d[el.dataset.id]]; (CC.ui.draft.getikt || (CC.ui.draft.getikt = {}))[el.dataset.id] = true; CC.render(); });
  CC.on('opslaanAanwezigheid', (el) => {
    const S = CC.S(); const a = M.act(S, el.dataset.id); const me = CC.me(); const t = M.team(S, a.teamId);
    const voor = {}; M.spelers(S, a.teamId).forEach((pl) => { voor[pl.id] = M.kaarten(S, pl).ev.length; });
    S.pres[a.id] = { s: { ...CC.ui.draft.s }, door: me.id, tijd: new Date().toISOString() };
    let herinnering = 0, kaarten = 0;
    M.spelers(S, a.teamId).forEach((pl) => {
      const k = M.kaarten(S, pl); const nieuw = k.ev.filter((e) => e.act.id === a.id);
      if (k.ev.length <= voor[pl.id]) return;
      nieuw.forEach((e) => {
        const tl = M.persoon(S, t.teamleiderId || t.trainerId);
        const wanneer = `de ${M.isWed(a) ? 'wedstrijd' : a.soort === 'activiteit' ? 'activiteit' : 'training'} van ${D.lang(a.datum)}`;
        const tekst = e.kaart === 'herinnering'
          ? S.club.inst.waarschuwing.replace(/\[kind\]/g, pl.voornaam).replace('[team]', t.naam).replace('[deadline]', `${M.inst(S, t.id).deadlineTraining} uur`).replace('[teamleider]', tl ? tl.naam : 'de trainer') + (e.laatsteHerinnering ? '\n\nLet op: dit was de laatste vriendelijke herinnering van dit seizoen. Hierna volgt een kaart.' : '')
          : e.kaart === 'geel' ? `${pl.voornaam}: te laat afgemeld voor ${wanneer}. Dit is geregistreerd als gele kaart. Twee gele kaarten zijn samen een rode kaart. Een kaart is een registratie, geen straf; tik op de statusregel in de app voor uitleg.`
          : `${pl.voornaam}: ${e.tweedeGeel ? 'opnieuw te laat afgemeld' : 'niet afgemeld en niet gekomen'} bij ${wanneer}. Dit is ${e.tweedeGeel ? 'de tweede gele kaart, samen een rode kaart' : 'een rode kaart'}. De trainer of ${esc(S.club.labels.hjo)} neemt contact met je op: kunnen we ergens mee helpen?`;
        S.msgs.push({ id: 'b' + Date.now() + pl.id, van: 'systeem', soort: 'persoonlijk', bereik: `ouders van ${pl.voornaam}`, onderwerp: e.kaart === 'herinnering' ? 'Vriendelijke herinnering' : e.kaart === 'geel' ? 'Gele kaart' : 'Rode kaart', tekst, tijd: new Date().toISOString(), ontvangers: pl.ouders, gelezen: [], antw: [], urgent: false, gepland: null });
        if (e.kaart === 'herinnering') herinnering++; else kaarten++;
      });
    });
    CC.save(); CC.ui.draft = null; CC.render();
    CC.toast(`Opgeslagen${herinnering ? ` · ${herinnering} vriendelijke herinnering${herinnering > 1 ? 'en' : ''} verstuurd` : ''}${kaarten ? ` · ${kaarten} kaart${kaarten > 1 ? 'en' : ''}` : ''}`);
  });
  CC.views.opnemen = (S, p) => { const a = M.act(S, p.id); return { titel: 'Aanwezigheid', html: `<div class="kaart-kop los">${h.datumBlok(a)}<div><b>${h.actTitel(S, a)}</b><small>${D.lang(a.datum)} · ${a.tijd}</small></div></div>${CC.opnemenHtml(S, a)}` }; };

  // ---------- Speeltijd (gedeeld met teamleider, module) ----------
  // opties.alleenSchema: voor de timekeeper (ouder) alleen het wisselschema van deze wedstrijd, zonder seizoenscijfers
  // Gespeelde wedstrijden (tot 3 dagen terug) waarvan de uitslag nog niet is opgeslagen (Besluit 73)
  const zonderUitslag = (S, teamId) => S.acts.filter((a) => a.teamId === teamId && M.isWed(a) && !a.afgelast && !a.uitslagKlaar && a.datum >= D.addDays(D.vandaag(), -3)
    && new Date(`${a.datum}T${a.eind || a.tijd || '23:59'}`) < new Date()).sort((x, y) => x.datum.localeCompare(y.datum));
  CC.zonderUitslag = zonderUitslag;
  CC.speeltijdHtml = (S, teamId, opties = {}) => {
    const vandaagW = S.acts.filter((a) => a.teamId === teamId && M.isWed(a) && !a.afgelast && a.datum === D.vandaag());
    const recent = opties.alleenSchema ? [] : zonderUitslag(S, teamId);
    const wedstrijden = [...new Set([...recent, ...vandaagW, ...M.komend(S, teamId, 10)])].filter((a) => M.isWed(a) && !a.afgelast && (!opties.act || a.id === opties.act));
    const kies = h.segVal('stWed', wedstrijden[0] && wedstrijden[0].id);
    const a = wedstrijden.find((x) => x.id === kies) || wedstrijden[0];
    const t = M.team(S, teamId); const c = CC.categorie(M.wedCat(S, teamId));
    // Percentage van de mogelijke speeltijd in bijgewoonde wedstrijden (Besluit 33)
    const seizoen = M.spelers(S, teamId).map((pl) => ({ pl, x: M.speeltijdStand(S, pl) })).sort((a, b) => (a.x.pct ?? -1) - (b.x.pct ?? -1));
    const zelf = M.zelfSchema(S, teamId);
    const gemistTekst = (g) => Object.entries(g).map(([r, n]) => `${n}× ${r.toLowerCase()}`).join(', ');
    const tabel = `${h.sectie('Speeltijd dit seizoen')}<div class="balkjes">${seizoen.map(({ pl, x }) => `<div class="balkje"><span>${esc(pl.voornaam)}</span><i style="--w:${x.pct ?? 0}%"></i><b>${zelf ? `${Math.round(x.min)}'` : x.pct == null ? '–' : x.pct + '%'}</b></div>`).join('')}</div>
      <p class="zacht klein">Percentage van de mogelijke speeltijd in de wedstrijden waarbij het kind er was. Gemiste wedstrijden tellen niet mee${seizoen.some(({ x }) => Object.keys(x.gemist).length) ? `: ${seizoen.filter(({ x }) => Object.keys(x.gemist).length).map(({ pl, x }) => `${esc(pl.voornaam)} (${gemistTekst(x.gemist)})`).join(', ')}` : ''}.</p>`;
    // Besluit 106: bij een eigen schema ook de posities dit seizoen
    const seizoenVol = !CC.zietMinuten() ? '' : zelf ? tabel + CC.posTabel(S, teamId) : tabel; // Besluit 116: alleen de trainer
    // Besluit 182: het tabblad Wedstrijd heeft Vandaag · Gespeeld · Seizoen; Vandaag zonder seizoen, Seizoen alleen het seizoen
    if (opties.deel === 'seizoen') return seizoenVol || h.leeg('Nog geen speeltijd dit seizoen', 'timer');
    const seizoenBlok = opties.deel === 'wed' ? '' : seizoenVol;
    // Nog geen wedstrijd: uitleggen wat hier komt, met de KNVB-speelduur van dit team (Besluit 60)
    if (!a) { const c0 = CC.categorie(M.wedCat(S, teamId));
      return `${h.leeg('Nog geen wedstrijd gepland', 'timer')}<p class="zacht klein midden">Zodra er een (oefen)wedstrijd in de planning staat, maak je hier het wisselschema. ${esc(c0.leeftijd)}: ${esc(c0.vorm)}, ${esc(c0.speelduur)}${c0.timeout ? ', met een time-out halverwege elke helft' : ''} (KNVB).</p>` + (opties.alleenSchema ? '' : seizoenBlok); }
    const sch = S.speeltijd.schema[a.id];
    const naam = (id) => (M.speler(S, id) || {}).voornaam;
    let body;
    // Besluit 106: de trainer maakt het schema zelf (opstelling, posities en wissels); zie opstelling.js
    if (M.zelfSchema(S, teamId) && (!sch || sch.zelf)) body = CC.zelfHtml(S, a, c, opties);
    else if (!sch) {
      const n = M.spelers(S, teamId).filter((pl) => M.status(S, pl, a).code === 'verwacht').length;
      // Selectie (instelbaar): de trainer mag iemand een blok minder geven; de app laat de trainingen van deze week zien
      let minderBlok = '';
      if (!opties.alleenSchema && M.speeltijdAfwijken(S, teamId)) {
        const gekozen = (h.segVal(`minder_${a.id}`, '') || '').split(',').filter(Boolean);
        const week = S.acts.filter((x) => x.teamId === teamId && x.soort === 'training' && !x.afgelast && x.datum < D.vandaag() && x.datum >= D.addDays(D.vandaag(), -7) && S.pres[x.id]);
        const rij = (pl) => { const w = week.map((x) => M.status(S, pl, x)); const er = w.filter((st) => ['aanwezig', 'telaat'].includes(st.code)).length; const niet = w.filter((st) => st.code === 'nietafgemeld').length; const aan = gekozen.includes(pl.id);
          return h.rij({ ic: h.avatar(pl.voornaam), titel: esc(pl.voornaam), sub: `${er} van ${week.length} trainingen deze week${niet ? ` · ${niet}× niet afgemeld` : ''}`, rechts: `<button class="knop klein ${aan ? '' : 'licht'}" data-act="minderBlok" data-a="${a.id}" data-s="${pl.id}">${aan ? 'Blok minder ✓' : 'Blok minder'}</button>` }); };
        minderBlok = `<details class="uitklap" ${gekozen.length ? 'open' : ''}><summary>${icon('sliders-horizontal')}Iemand een blok minder geven${gekozen.length ? ` (${gekozen.length})` : ''}</summary><p class="zacht klein">Alleen als jij dat beslist, bijvoorbeeld na weinig trainen. Het wordt vastgelegd bij deze wedstrijd.</p><div class="lijst compact">${M.spelers(S, teamId).filter((pl) => M.status(S, pl, a).code === 'verwacht').map(rij).join('')}</div></details>`;
      }
      // Wisselen om de … minuten: clubinstelling, de trainer mag per wedstrijd afwijken (Besluit 39)
      const om = Number(h.segVal(`om_${a.id}`, '')) || M.wisselMin(S, teamId); const len = M.blokLengtes(c.duur, om);
      const omKeuze = opties.alleenSchema ? '' : `<label for="st-om">Wisselen om de … minuten</label><input id="st-om" type="number" inputmode="decimal" min="3" max="${c.duur}" step="0.5" value="${om}" data-change="stOm" data-a="${a.id}">
        <p class="zacht klein">${len.length} ${len.length === 1 ? 'blok' : 'wisselblokken'}: ${len.map(M.minTekst).join(' + ')} minuten. Advies: per blok wisselen, om de ${M.minTekst(c.blokMin)} minuten${M.wisselMin(S, teamId) !== c.blokMin ? ` (jullie club: ${M.minTekst(M.wisselMin(S, teamId))})` : ''}.</p>`;
      body = `${opties.alleenSchema ? '' : CC.wisselwijzeKeuze(S, teamId)}<div class="kaartje"><p><b>${n} spelers</b> komen · ${c.vorm} · ${c.speelduur}.</p>${c.timeout ? `<p class="zacht klein">KNVB: halverwege elke helft een time-out (max. 2 minuten), een goed moment om te wisselen.</p>` : ''}${omKeuze}<p class="zacht klein">De app verdeelt de speeltijd eerlijk: wie in de gespeelde wedstrijden het laagste percentage speeltijd had, krijgt voorrang. Gemiste wedstrijden tellen niet mee. De keeper staat de hele wedstrijd op doel en wisselt per week (clubbeleid).</p>${minderBlok}<button class="knop vol" data-act="maakSchema" data-id="${a.id}">${icon('sparkles')}Maak wisselschema</button></div>`;
    } else if (!sch.bevestigd) {
      const cur = sch.huidig;
      const inNu = sch.blokken[cur] || []; const vorig = cur > 0 ? sch.blokken[cur - 1] : [];
      const erin = inNu.filter((x) => !vorig.includes(x)), eruit = vorig.filter((x) => !inNu.includes(x));
      const bank = M.spelers(S, teamId).filter((pl) => M.status(S, pl, a).code === 'verwacht' && !inNu.includes(pl.id));
      const len = M.schemaLengtes(sch); const vanaf = (i) => Math.round(len.slice(0, i).reduce((s, x) => s + x, 0) * 10) / 10;
      // Zelf aanpassen (Besluit 39): tik per blok wie erin staat; de app laat de minuten en het aantal in het veld zien
      const ids = sch.spelers || [...new Set(sch.blokken.flat())]; const kp = sch.keepers[0]; const mins = M.schemaMinuten(sch);
      const doel = Math.min(sch.opVeld || c.opVeld, ids.length);
      const rijen = [kp, ...ids.filter((x) => x !== kp).sort((x, y) => String(naam(x)).localeCompare(String(naam(y))))].filter(Boolean);
      // Veranderd sinds het schema is gemaakt? (afmelding of een nieuw kind) Dan waarschuwen, niet stilletjes laten staan
      const nuKomen = M.spelers(S, teamId).filter((pl) => ['verwacht', 'aanwezig', 'telaat'].includes(M.status(S, pl, a).code)).map((pl) => pl.id);
      const weg = ids.filter((x) => !nuKomen.includes(x)), bij = nuKomen.filter((x) => !ids.includes(x));
      const veranderd = !sch.gestart && (weg.length || bij.length) ? `<div class="info oranje">${icon('triangle-alert')}<span>Sinds je het schema maakte ${[weg.length ? `${weg.map(naam).map(esc).join(', ')} ${weg.length === 1 ? 'komt' : 'komen'} niet meer` : '', bij.length ? `${bij.map(naam).map(esc).join(', ')} ${bij.length === 1 ? 'komt' : 'komen'} erbij` : ''].filter(Boolean).join(' en ')}. ${opties.alleenSchema ? 'Vraag de trainer het schema opnieuw te maken.' : ''}</span></div>${opties.alleenSchema ? '' : `<button class="knop vol" data-act="nieuwSchema" data-id="${a.id}">${icon('refresh-cw')}Maak het schema opnieuw</button>`}` : '';
      const aanpassen = opties.alleenSchema ? '' : `<details class="uitklap" ${sch.gestart ? '' : 'open'}><summary>${icon('sliders-horizontal')}Schema aanpassen</summary>
        <p class="zacht klein">Tik op een vakje om een speler in of uit dat blok te zetten. Rechts de minuten in deze wedstrijd. Het voorstel van de app is eerlijk verdeeld; jij beslist.</p>
        <div class="tabelvak"><table class="tabel wisselgrid"><thead><tr><th></th>${len.map((_, i) => `<th>${M.minTekst(vanaf(i))}'</th>`).join('')}<th>Min.</th></tr></thead><tbody>
        ${rijen.map((id) => `<tr><td>${esc(naam(id))}</td>${sch.blokken.map((b, i) => id === sch.keepers[i] ? '<td><span class="cel k" title="Keeper">K</span></td>' : `<td><button class="cel ${b.includes(id) ? 'aan' : ''}" data-act="stCel" data-a="${a.id}" data-s="${id}" data-b="${i}" ${i < cur ? 'disabled' : ''} aria-label="${esc(naam(id))} blok ${i + 1}: ${b.includes(id) ? 'in het veld' : 'wissel'}">${b.includes(id) ? '✓' : ''}</button></td>`).join('')}<td><b>${M.minTekst(mins[id] || 0)}</b></td></tr>`).join('')}
        <tr class="som"><td>In het veld</td>${sch.blokken.map((b) => `<td class="${b.length !== doel ? 'rood-tekst' : 'zacht'}">${b.length}/${doel}</td>`).join('')}<td></td></tr></tbody></table></div>
        ${sch.blokken.some((b) => b.length !== doel) ? `<p class="klein rood-tekst">Let op: niet in elk blok staan ${doel} spelers in het veld.</p>` : ''}
        <label for="st-kp">Keeper (de hele wedstrijd)</label><select id="st-kp" class="kies" data-change="stKeeper" data-a="${a.id}">${ids.map((x) => `<option value="${x}" ${x === kp ? 'selected' : ''}>${esc(naam(x))}</option>`).join('')}</select></details>`;
      body = `${veranderd}<div class="blokken">${sch.blokken.map((_, i) => `<span class="${i === cur ? 'aan' : i < cur ? 'klaar' : ''}">${i + 1}</span>`).join('')}</div>
        <div class="kaartje"><h4>Blok ${cur + 1} van ${sch.blokken.length} · minuut ${M.minTekst(vanaf(cur))}–${M.minTekst(vanaf(cur + 1))}</h4>
        ${cur > 0 ? `<div class="wissel"><div><small>Erin</small>${erin.map((x) => `<span class="chip groen">${esc(naam(x))}</span>`).join('') || '–'}</div><div><small>Eruit</small>${eruit.map((x) => `<span class="chip grijs">${esc(naam(x))}</span>`).join('') || '–'}</div></div>` : ''}
        ${(sch.minder || []).length ? `<p class="klein zacht">Blok minder (besluit trainer): ${sch.minder.map(naam).map(esc).join(', ')}</p>` : ''}<p><b>Keeper:</b> ${esc(naam(sch.keepers[cur]))}</p><p><b>In het veld:</b> ${inNu.filter((x) => x !== sch.keepers[cur]).map(naam).map(esc).join(', ')}</p><p class="zacht"><b>Wissel:</b> ${bank.map((p) => esc(p.voornaam)).join(', ') || 'niemand'}</p></div>
        ${cur < sch.blokken.length - 1 ? `<p class="klein zacht">Volgende wissel: minuut ${M.minTekst(vanaf(cur + 1))}</p>` : ''}${aanpassen}
        ${cur < sch.blokken.length - 1 ? `<button class="knop groot vol" data-act="volgendBlok" data-id="${a.id}">${icon('skip-forward')}Volgend blok</button>` : (a.uitslagKlaar ? `<button class="knop groot vol" data-act="bevestigSchema" data-id="${a.id}">${icon('circle-check')}Speeltijd vastleggen</button>` : `<button class="knop groot vol" data-act="uitslagKlaar" data-a="${a.id}">${icon('flag')}Einde wedstrijd: uitslag opslaan</button>`)}
        <button class="linkknop" data-act="nieuwSchema" data-id="${a.id}">Schema opnieuw maken</button>`;
    } else body = `<div class="info groen">${icon('circle-check')}<span>Speeltijd van deze wedstrijd is verwerkt in de seizoenstotalen.</span></div>`;
    return `${wedstrijden.length > 1 ? `<label class="klein-kop" for="stw">Wedstrijd</label><select id="stw" class="kies" data-change="kiesStWed">${wedstrijden.map((w) => `<option value="${w.id}" ${w.id === a.id ? 'selected' : ''}>${D.kort(w.datum)} · ${h.actTitel(S, w)}</option>`).join('')}</select>` : ''}
      ${CC.scorebord(S, a, t)}${body}${opties.alleenSchema ? '' : seizoenBlok}`;
  };
  // ---------- Scorebord (Besluit 62): thuis en uit, wie scoorde, uitslag naar de ouders ----------
  // Alleen op de wedstrijddag (of als er al gescoord is). De timekeeper en de trainer houden het bij.
  CC.scorebord = (S, a, t) => {
    const vs = (S.wedVoorstel || {})[a.id]; const doorMij = vs && vs.act && CC.me() && vs.door === CC.me().id && !M.stafVan(S, a.teamId).includes(vs.door);
    if (doorMij) a = Object.assign({}, a, vs.act); // Besluit 117: wat je doorstuurde blijft voor jou zichtbaar
    if (a.datum !== D.vandaag() && !(a.goals || []).length && !zonderUitslag(S, a.teamId).includes(a)) return '';
    const ons = `${S.club.naam}${t ? ' ' + t.naam : ''}`; const thuisNaam = a.thuis ? ons : (a.tegen || 'Tegenstander'); const uitNaam = a.thuis ? (a.tegen || 'Tegenstander') : ons;
    const st = M.stand(a); const g = a.goals || [];
    const kant = (k, naam, n) => `<div class="sb-kant"><small>${k === 'thuis' ? 'Thuis' : 'Uit'}</small><b>${esc(naam)}</b><span class="sb-stand">${n}</span>${a.uitslagKlaar ? '' : `<button class="knop klein vol" data-act="goal" data-a="${a.id}" data-kant="${k}">${icon('plus')}Doelpunt</button>`}</div>`;
    const lijst = g.length ? `<div class="sb-goals">${g.map((x, i) => { const tussen = g.slice(0, i + 1); const w = tussen.filter((y) => y.wij).length, z = tussen.length - w; const tussenstand = a.thuis ? `${w}-${z}` : `${z}-${w}`;
      return `<span class="chip ${x.wij ? 'groen' : 'grijs'}">⚽ ${tussenstand} ${x.wij ? esc(x.spelerId ? (M.speler(S, x.spelerId) || {}).voornaam || '' : x.eigen ? 'eigen doelpunt tegenstander' : 'wij') : 'tegen'}${a.uitslagKlaar ? '' : `<button class="chip-x" data-act="goalWeg" data-a="${a.id}" data-g="${x.id}" aria-label="Doelpunt weghalen">${icon('x')}</button>`}</span>`; }).join('')}</div>` : '';
    const einde = a.uitslagKlaar ? `<p class="klein zacht">${icon('circle-check')} Uitslag opgeslagen${a.uitslagVerstuurd ? ' en naar de ouders gestuurd' : ''}. <button class="linkknop" data-act="uitslagHeropen" data-a="${a.id}">Aanpassen</button></p>`
      : `<button class="knop licht vol" data-act="uitslagKlaar" data-a="${a.id}">${icon('flag')}Einde wedstrijd: uitslag opslaan</button>`;
    const door = doorMij ? `<div class="info groen">${icon('circle-check')}<span><b>Doorgestuurd naar ${esc(CC.trainerNaam(S, a.teamId))}.</b> De uitslag, de doelpunten en de wissels staan klaar voor de trainer. Je hoeft niets meer te doen. Bedankt!</span></div>` : '';
    // Besluit 181: zichtbaar of het echt is opgeslagen; het scherm blijft aan zolang je bijhoudt (wedvangnet.js)
    const rs = !doorMij && !a.uitslagKlaar && CC.rijStatus && (g.length || a.uitslag) ? CC.rijStatus('acts', a.id) : null;
    const status = rs === 'ok' ? `<p class="sb-opslag goed">${icon('circle-check')}Opgeslagen</p>` : rs ? `<p class="sb-opslag">${icon('smartphone')}Nog niet opgeslagen · staat veilig op deze telefoon</p>` : '';
    const live = a.datum === D.vandaag() && !a.uitslagKlaar && !doorMij ? ' data-live-scorebord' : '';
    return `<div class="kaartje scorebord"${live}><div class="sb-rij">${kant('thuis', thuisNaam, st.thuis)}<span class="sb-streep">–</span>${kant('uit', uitNaam, st.uit)}</div>${lijst}${status}${doorMij ? '' : einde}${door}</div>`;
  };
  CC.on('goal', (el) => {
    const S = CC.S(); const a = M.act(S, el.dataset.a); const wij = (el.dataset.kant === 'thuis') === !!a.thuis;
    if (!wij) { (a.goals || (a.goals = [])).push({ id: 'g' + Date.now(), wij: false }); CC.save(); CC.render(); CC.toast('Tegendoelpunt genoteerd'); return; }
    // Wie scoorde? Eerst wie nu in het veld staat, dan de rest die er is
    const sch = S.speeltijd.schema[a.id]; const inVeld = sch && !sch.bevestigd ? (sch.blokken[sch.huidig] || []) : [];
    const er = M.spelers(S, a.teamId).filter((pl) => ['verwacht', 'aanwezig', 'telaat'].includes(M.status(S, pl, a).code));
    const volg = [...er.filter((pl) => inVeld.includes(pl.id)), ...er.filter((pl) => !inVeld.includes(pl.id))];
    CC.sheet('Wie scoorde?', `<div class="scoorders">${volg.map((pl) => `<button class="knop ${inVeld.includes(pl.id) ? '' : 'licht'}" data-act="goalOk" data-a="${a.id}" data-s="${pl.id}">${esc(pl.voornaam)}</button>`).join('')}</div>
      <div class="knoppen kolom"><button class="knop licht" data-act="goalOk" data-a="${a.id}" data-s="">Weet ik niet</button><button class="knop licht" data-act="goalOk" data-a="${a.id}" data-s="eigen">Eigen doelpunt tegenstander</button></div>
      ${inVeld.length ? '<p class="zacht klein">Blauw = staat nu in het veld.</p>' : ''}`);
  });
  CC.on('goalOk', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.a); const s = el.dataset.s;
    (a.goals || (a.goals = [])).push({ id: 'g' + Date.now(), wij: true, spelerId: s && s !== 'eigen' ? s : null, eigen: s === 'eigen' });
    CC.save(); CC.closeSheet(); CC.render(); CC.toast(s && s !== 'eigen' ? `Doelpunt ${(M.speler(S, s) || {}).voornaam}!` : 'Doelpunt genoteerd'); });
  CC.on('goalWeg', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.a); a.goals = (a.goals || []).filter((x) => x.id !== el.dataset.g); CC.save(); CC.render(); CC.toast('Doelpunt weggehaald'); });
  // Einde wedstrijd: uitslag opslaan, en (instelbaar, per wedstrijd aan of uit) een bericht naar de ouders
  CC.on('uitslagKlaar', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.a); const st = M.stand(a); const u = M.uitslagInst(S, a.teamId);
    CC.sheet('Uitslag opslaan', `<form data-submit="uitslagOk" data-a="${a.id}" class="codeform"><p class="groot-cijfer">${st.thuis} – ${st.uit}</p>
      <label class="vink"><input type="checkbox" name="stuur" ${u.naarOuders ? 'checked' : ''}><span><b>Stuur de uitslag naar de ouders</b><br><small class="zacht">${u.naarOuders ? 'Standaard aan voor dit team.' : 'Standaard uit: de KNVB publiceert bij O7–O10 geen uitslagen.'}</small></span></label>
      <label class="vink"><input type="checkbox" name="makers" ${u.makers ? 'checked' : ''}><span>Noem wie er scoorden</span></label>
      <p class="zacht klein">De aanwezigheid en de speeltijd uit het wisselschema legt de app meteen vast (wie toch niet kwam, telt niet mee). Aanpassen kan bij Aanwezigheid.</p>
      <button class="knop vol">${icon('circle-check')}Opslaan</button></form>`); });
  // Besluit 85: na de wedstrijd legt de app zelf vast (één keer): de aanwezigheid (wie niet afmeldde was er; de trainer kan
  // het nog aanpassen) en de speeltijd uit het wisselschema, zonder wie toch niet kwam. Zo telt elke wedstrijd mee.
  const komtNog = (S, a, id) => { const pl = M.speler(S, id); return !!pl && ['verwacht', 'aanwezig', 'telaat'].includes(M.status(S, pl, a).code); };
  // Besluit 85: wie staat in het wisselschema maar komt toch niet (afgemeld na het maken)? Alleen zolang de wedstrijd nog niet begon.
  CC.schemaWeg = (S, a) => { const sch = S.speeltijd.schema[a.id]; if (!sch || sch.gestart || sch.bevestigd) return [];
    return (sch.spelers || [...new Set(sch.blokken.flat())]).filter((id) => !komtNog(S, a, id)).map((id) => M.speler(S, id)).filter(Boolean); };
  const wedstrijdVastleggen = (S, a, door) => {
    if (!S.pres[a.id]) { const s = {}; M.spelers(S, a.teamId).forEach((pl) => { s[pl.id] = ['afgemeld', 'langdurig', 'open'].includes(M.status(S, pl, a).code) ? 'x' : 'a'; });
      S.pres[a.id] = { s, door, tijd: new Date().toISOString(), auto: true }; }
    const sch = S.speeltijd.schema[a.id]; if (!sch || sch.bevestigd) return;
    if (sch.zelf) M.zelfAfleiden(sch);
    const kb = S.speeltijd.keeper || (S.speeltijd.keeper = {}); if (sch.keepers[0] && komtNog(S, a, sch.keepers[0])) kb[sch.keepers[0]] = (kb[sch.keepers[0]] || 0) + 1;
    const len = M.schemaLengtes(sch); sch.blokken.forEach((b, i) => b.forEach((id) => { if (komtNog(S, a, id)) S.speeltijd.min[id] = (S.speeltijd.min[id] || 0) + len[i]; }));
    const mog = S.speeltijd.mogelijk || (S.speeltijd.mogelijk = {}); (sch.spelers || [...new Set(sch.blokken.flat())]).filter((id) => komtNog(S, a, id)).forEach((id) => { mog[id] = (mog[id] || 0) + (sch.wedMin || len.reduce((x, y) => x + y, 0)); });
    sch.bevestigd = true; };
  CC.wedstrijdVastleggen = wedstrijdVastleggen;
  // Besluit 181: wie de uitslag direct mag opslaan (staf, timekeeper of trainer-coach van deze wedstrijd)
  const magUitslag = (S, a, pid) => M.stafVan(S, a.teamId).includes(pid) || (S.taken || []).some((t) => t.actId === a.id && t.personId === pid && ['Timekeeper', 'Trainer-coach'].includes(t.soort));
  CC.magUitslag = magUitslag;
  const uitslagOpslaan = (S, a, stuur, metMakers, van) => { const t = M.team(S, a.teamId); const st = M.stand(a);
    a.uitslag = `${st.thuis}-${st.uit}`; a.uitslagKlaar = true; wedstrijdVastleggen(S, a, van);
    // Besluit 181: mag je het niet opslaan, dan gaat het bericht pas als de trainer de uitslag overneemt (nooit een verkeerde uitslag naar de ouders)
    if (stuur && !magUitslag(S, a, van)) { a.uitslagStuur = { makers: !!metMakers }; return; }
    if (stuur) {
      const ons = `${S.club.naam} ${t.naam}`; const thuisNaam = a.thuis ? ons : (a.tegen || 'Tegenstander'); const uitNaam = a.thuis ? (a.tegen || 'Tegenstander') : ons;
      const tel = {}; (a.goals || []).filter((x) => x.wij && x.spelerId).forEach((x) => { tel[x.spelerId] = (tel[x.spelerId] || 0) + 1; });
      const makers = metMakers && Object.keys(tel).length ? `\n\nDoelpunten: ${Object.entries(tel).map(([id, n]) => `${(M.speler(S, id) || {}).voornaam}${n > 1 ? ` ${n}×` : ''}`).join(', ')}.` : '';
      const ontv = [...new Set([...M.oudersVan(S, a.teamId), ...M.stafVan(S, a.teamId)])].filter((x) => x !== van);
      S.msgs.push({ id: 'b' + Date.now() + a.id, van, soort: 'nieuws', verloopt: D.addDays(a.datum, 1), bereik: a.teamId, onderwerp: `Uitslag: ${thuisNaam} – ${uitNaam} ${st.thuis}-${st.uit}`, tekst: `${thuisNaam} – ${uitNaam}: ${st.thuis}-${st.uit}.${makers}`, tijd: new Date().toISOString(), ontvangers: ontv, gelezen: [], antw: [], urgent: false, gepland: null, mail: false });
      a.uitslagVerstuurd = new Date().toISOString();
    }
  };
  CC.on('uitslagOk', (f) => { const S = CC.S(); const a = M.act(S, f.dataset.a); uitslagOpslaan(S, a, f.stuur.checked, f.makers.checked, CC.me().id);
    CC.save(); CC.closeSheet(); CC.render(); CC.toast(!f.stuur.checked ? 'Uitslag opgeslagen' : a.uitslagStuur ? 'Uitslag opgeslagen. Het bericht aan de ouders stuurt de trainer.' : 'Uitslag opgeslagen en naar de ouders gestuurd'); });
  // Besluit 76/77: 2 uur na afloop van de wedstrijd slaat de app de uitslag zelf op (en stuurt hem, volgens de clubinstelling),
  // als er doelpunten zijn bijgehouden. Zonder doelpunten blijft "Uitslag nog opslaan" op Home staan (0-0 of niet bijgehouden?).
  CC.uitslagAuto = (S) => { const me = CC.me(); if (!me) return false; let n = 0;
    S.acts.filter((a) => M.isWed(a) && !a.afgelast && !a.uitslagKlaar && (a.goals || []).length && new Date(`${a.datum}T${a.eind || a.tijd}`).getTime() + 2 * 3600e3 < Date.now() && M.stafVan(S, a.teamId).includes(me.id))
      .forEach((a) => { const u = M.uitslagInst(S, a.teamId); uitslagOpslaan(S, a, u.naarOuders, u.makers, me.id); a.uitslagAuto = true; n++; });
    // Besluit 85: zonder doelpunten blijft de uitslag open, maar aanwezigheid en speeltijd worden wel vastgelegd
    S.acts.filter((a) => M.isWed(a) && !a.afgelast && new Date(`${a.datum}T${a.eind || a.tijd}`).getTime() + 2 * 3600e3 < Date.now() && a.datum >= D.addDays(D.vandaag(), -3) && M.stafVan(S, a.teamId).includes(me.id)
      && (!S.pres[a.id] || (S.speeltijd.schema[a.id] && !S.speeltijd.schema[a.id].bevestigd))).forEach((a) => { wedstrijdVastleggen(S, a, me.id); n++; });
    return n > 0; };
  // ---------- Besluit 117: voorstel van de timekeeper (vangnet als opslaan niet mocht) ----------
  const VS_VELDEN = ['goals', 'uitslag', 'uitslagKlaar', 'uitslagVerstuurd', 'uitslagAuto', 'uitslagStuur'];
  CC.trainerNaam = (S, tid) => { const t = M.team(S, tid); const p = t && M.persoon(S, t.trainerId); return p ? `${p.naam.split(' ')[0]} (trainer)` : 'de trainer'; };
  // Geweigerde rijen (uit live.js) → voorstel per wedstrijd. Alleen wedstrijdgegevens; aantal verwerkte rijen terug.
  CC.wedVoorstel = (S, rijen, pid) => { let n = 0; S.wedVoorstel = S.wedVoorstel || {};
    rijen.forEach((r) => { if (!['acts', 'speeltijdSchema'].includes(r.soort)) return; const a = M.act(S, r.id); if (!a || !M.isWed(a)) return;
      const v = S.wedVoorstel[a.id] || (S.wedVoorstel[a.id] = { actId: a.id }); v.door = pid; v.tijd = new Date().toISOString();
      if (r.soort === 'acts') v.act = Object.fromEntries(VS_VELDEN.filter((k) => k in r.data).map((k) => [k, r.data[k]])); else v.schema = r.data;
      n++; });
    return n; };
  const vsStand = (a, v) => M.stand(Object.assign({}, a, v.act || {}));
  CC.voorstelRijen = (S, tid) => (CC.zietMinuten() ? Object.values(S.wedVoorstel || {}) : []).map((v) => ({ v, a: M.act(S, v.actId) })).filter(({ a }) => a && a.teamId === tid).map(({ v, a }) => {
    const st = vsStand(a, v); const wie = M.persoon(S, v.door); const goals = ((v.act || {}).goals || []).length; const wis = ((v.schema || {}).wissels || []).length;
    return h.rij({ ic: 'flag', titel: v.act ? `Uitslag van ${D.relatief(a.datum).toLowerCase()}: ${st.thuis}-${st.uit}` : `Wisselschema van ${D.relatief(a.datum).toLowerCase()}`, sub: [`Bijgehouden door ${esc(wie ? wie.naam.split(' ')[0] : 'een ouder')}`, goals ? `${goals} doelpunten` : '', wis ? `${wis} wissels` : ''].filter(Boolean).join(' · '),
      kleur: 'blauw', rechts: `<button class="knop klein" data-act="voorstelOver" data-id="${a.id}" data-stop="1">Overnemen</button>`, act: 'voorstelZien', attrs: `data-id="${a.id}"` }); });
  CC.on('voorstelZien', (el) => { const S = CC.S(); const v = (S.wedVoorstel || {})[el.dataset.id]; const a = M.act(S, el.dataset.id); if (!v || !a) return;
    const st = vsStand(a, v); const wie = M.persoon(S, v.door); const g = (v.act || {}).goals || [];
    const chips = g.map((x, i) => { const tus = g.slice(0, i + 1); const w = tus.filter((y) => y.wij).length, z = tus.length - w; const ts = a.thuis ? `${w}-${z}` : `${z}-${w}`;
      return `<span class="chip ${x.wij ? 'groen' : 'grijs'}">⚽ ${ts} ${x.wij ? esc(x.spelerId ? (M.speler(S, x.spelerId) || {}).voornaam || '' : x.eigen ? 'eigen doelpunt tegenstander' : 'wij') : 'tegen'}</span>`; }).join('');
    const wis = ((v.schema || {}).wissels || []).slice().sort((x, y) => x.min - y.min);
    CC.sheet(v.act ? 'Uitslag overnemen' : 'Wisselschema overnemen', `<p class="zacht klein kaart-sub">${h.actTitel(S, a)} · ${D.kort(a.datum)} · bijgehouden door ${esc(wie ? wie.naam : 'een ouder')}</p>
      ${v.act ? `<p class="groot-cijfer">${st.thuis} – ${st.uit}</p>${chips ? `<div class="sb-goals">${chips}</div>` : ''}` : ''}
      ${wis.length ? `${h.sectie('Wissels')}<div class="lijst compact">${wis.map((w) => h.rij({ ic: 'arrow-left-right', titel: `${esc((M.speler(S, w.in) || {}).voornaam || '')} erin, ${esc((M.speler(S, w.uit) || {}).voornaam || '')} eruit`, rechts: `<b>${w.min}'</b>` })).join('')}</div>` : ''}
      <p class="zacht klein">Aanwezigheid en speeltijd rekent de app hieruit, zoals altijd.</p>
      <button class="knop vol" data-act="voorstelOver" data-id="${a.id}">${icon('circle-check')}Overnemen</button><button class="linkknop" data-act="voorstelWeg" data-id="${a.id}">Niet overnemen</button>`); });
  // Speeltijd van een al vastgelegd schema terugdraaien (zodat overnemen niet dubbel telt)
  const speeltijdTerug = CC.speeltijdTerug = (S, a, sch) => { if (!sch || !sch.bevestigd) return; if (sch.zelf) M.zelfAfleiden(sch);
    const kb = S.speeltijd.keeper || {}; if (sch.keepers && sch.keepers[0] && komtNog(S, a, sch.keepers[0]) && kb[sch.keepers[0]]) kb[sch.keepers[0]] -= 1;
    const len = M.schemaLengtes(sch); sch.blokken.forEach((b, i) => b.forEach((id) => { if (komtNog(S, a, id)) S.speeltijd.min[id] = Math.max(0, (S.speeltijd.min[id] || 0) - len[i]); }));
    const mog = S.speeltijd.mogelijk || {}; (sch.spelers || [...new Set(sch.blokken.flat())]).filter((id) => komtNog(S, a, id)).forEach((id) => { mog[id] = Math.max(0, (mog[id] || 0) - (sch.wedMin || len.reduce((x, y) => x + y, 0))); }); };
  CC.on('voorstelOver', (el) => { const S = CC.S(); const v = (S.wedVoorstel || {})[el.dataset.id]; const a = M.act(S, el.dataset.id); if (!v || !a) return;
    if (v.act) Object.assign(a, v.act);
    // Besluit 181: het uitslagbericht dat de timekeeper wilde sturen, gaat nu (met de uitslag die de trainer overneemt)
    if (a.uitslagStuur) { const m = a.uitslagStuur.makers; delete a.uitslagStuur; if (!a.uitslagVerstuurd) uitslagOpslaan(S, a, true, m, CC.me().id); }
    if (v.schema) { speeltijdTerug(S, a, S.speeltijd.schema[a.id]); S.speeltijd.schema[a.id] = Object.assign({}, v.schema, { bevestigd: false }); }
    const voorbij = new Date(`${a.datum}T${a.eind || a.tijd}`).getTime() < Date.now();
    if (a.uitslagKlaar || voorbij) wedstrijdVastleggen(S, a, CC.me().id);
    delete S.wedVoorstel[a.id]; CC.save(); CC.closeSheet(); CC.render(); CC.toast('Overgenomen'); });
  CC.on('voorstelWeg', (el) => { const S = CC.S(); delete (S.wedVoorstel || {})[el.dataset.id]; CC.save(); CC.closeSheet(); CC.render(); CC.toast('Niet overgenomen'); });
  CC.on('uitslagHeropen', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.a); a.uitslagKlaar = false; CC.save(); CC.render(); });
  CC.on('kiesStWed', (el) => { CC.ui.seg.stWed = el.value; CC.render(); });
  CC.on('minderBlok', (el) => { const k = `minder_${el.dataset.a}`; const l = (CC.ui.seg[k] || '').split(',').filter(Boolean); const i = l.indexOf(el.dataset.s); if (i >= 0) l.splice(i, 1); else l.push(el.dataset.s); CC.ui.seg[k] = l.join(','); CC.render(); });
  CC.on('maakSchema', (el) => { const S = CC.S(); const a = M.act(S, el.dataset.id); const minder = M.speeltijdAfwijken(S, a.teamId) ? (CC.ui.seg[`minder_${a.id}`] || '').split(',').filter(Boolean) : []; S.speeltijd.schema[a.id] = M.maakSchema(S, a, minder, Number(CC.ui.seg[`om_${a.id}`]) || null); CC.save(); CC.render(); });
  CC.on('stOm', (el) => { const v = Number(String(el.value).replace(',', '.')); if (!(v >= 3)) return CC.toast('Kies minstens 3 minuten', 'fout'); CC.ui.seg[`om_${el.dataset.a}`] = String(v); CC.render(); });
  CC.on('stCel', (el) => { const S = CC.S(); const sch = S.speeltijd.schema[el.dataset.a]; const b = sch.blokken[Number(el.dataset.b)]; const i = b.indexOf(el.dataset.s); if (i >= 0) b.splice(i, 1); else b.push(el.dataset.s); sch.aangepast = true; CC.save(); CC.render(); });
  // Andere keeper: de twee spelers ruilen hun plek in het hele schema
  CC.on('stKeeper', (el) => { const S = CC.S(); const sch = S.speeltijd.schema[el.dataset.a]; const oud = sch.keepers[0]; const nw = el.value; if (!nw || nw === oud) return; const ruil = (x) => (x === oud ? nw : x === nw ? oud : x); sch.blokken = sch.blokken.map((b) => b.map(ruil)); sch.keepers = sch.keepers.map(() => nw); sch.aangepast = true; CC.save(); CC.render(); });
  CC.on('nieuwSchema', (el) => { const S = CC.S(); delete S.speeltijd.schema[el.dataset.id]; CC.save(); CC.render(); });
  CC.on('volgendBlok', (el) => { const S = CC.S(); const sch = S.speeltijd.schema[el.dataset.id]; sch.huidig++; sch.gestart = true; CC.save(); CC.render(); });
  CC.on('bevestigSchema', (el) => { const S = CC.S(); wedstrijdVastleggen(S, M.act(S, el.dataset.id), CC.me().id); CC.save(); CC.render(); CC.toast('Speeltijd bijgewerkt'); });

  // Beoordelen: zie beoordeling.js (Besluit 23)

  // Spelers filteren en sorteren (trainer en teamleider)
  // Spelers sorteren (trainer en teamleider). Filters zijn weg (Besluit 50): bij ± 17 spelers staat alles al in de rij
  // (aanwezigheid, afgemeld/langdurig, kaarten, zone, beoordeeld); sorteren zet wie aandacht nodig heeft bovenaan.
  CC.spelerFilter = (S, tid, eenvoudig) => {
    const per = M.periode(S, 'blok'); const so = h.segVal('spSort', 'naam');
    const volg = M.komend(S, tid, 8).find((a) => !a.afgelast);
    const rijen = M.spelers(S, tid).map((pl) => { const st = M.stats(S, pl, per); const k = M.kaarten(S, pl); return { pl, st, k, z: M.zone(S, st, tid), vs: volg ? M.status(S, pl, volg) : null, b: CC.beoordLaatste ? CC.beoordLaatste(S, pl.id) : null }; });
    const sorteer = { naam: (a, b) => M.naam(S, a.pl).localeCompare(M.naam(S, b.pl)), laag: (a, b) => (a.st.pct ?? 101) - (b.st.pct ?? 101), hoog: (a, b) => (b.st.pct ?? -1) - (a.st.pct ?? -1), kaarten: (a, b) => (b.k.geel + 2 * b.k.rood) - (a.k.geel + 2 * a.k.rood) }[so] || ((a, b) => M.naam(S, a.pl).localeCompare(M.naam(S, b.pl)));
    const lijst = rijen.sort(sorteer);
    const opties = eenvoudig ? [] : [['naam', 'Op naam'], ['laag', 'Aanwezigheid: laagste eerst'], ['hoog', 'Aanwezigheid: hoogste eerst'], ['kaarten', 'Meeste kaarten eerst']];
    const bar = opties.length ? `<label class="sorteer">${icon('sliders-horizontal')}<select data-change="spSort" aria-label="Sorteren">${opties.map(([k, l]) => `<option value="${k}" ${k === so ? 'selected' : ''}>${l}</option>`).join('')}</select><small class="zacht">${rijen.length} spelers</small></label>` : '';
    return { bar, lijst, volg };
  };
  CC.on('spSort', (el) => { CC.ui.seg.spSort = el.value; CC.render(); });
  CC.on('kiesBeoSp', (el) => { CC.ui.seg.beoSp = el.value; CC.render(); });

  // ---------- Trainer ----------
  // Opschalingsstap als rij; bij "bellen" direct bel- en WhatsApp-knop naar de ouder
  CC.stapRij = (S, s) => {
    const pl = M.speler(S, s.spelerId); const o = pl && M.persoon(S, pl.ouders[0]);
    // Bellen: 1) bel of app de ouder, 2) leg vast wat je afsprak (dan verdwijnt de stap)
    const knoppen = s.soort === 'bellen' && o && CC.mag('bellen', null, pl.teamId) ? `<div class="stap-knoppen">${o.tel ? `<a class="knop klein licht" href="tel:${esc(o.tel)}">${icon('phone')}Bel ${esc(o.naam.split(' ')[0])}</a><a class="knop klein licht" href="https://wa.me/${CC.waNummer(o.tel)}" target="_blank" rel="noopener">${icon('message-circle')}WhatsApp</a>` : `<button class="knop klein licht" data-act="geenTel" data-naam="${esc(o.naam)}">${icon('phone')}Nog geen nummer</button>`}<button class="knop klein" data-act="gesprekVastleggen" data-id="${s.spelerId}">${icon('check')}Contact vastleggen</button></div>` : '';
    const rij = h.rij({ ic: s.soort === 'bellen' ? 'phone' : 'users', titel: esc(s.tekst), sub: esc(s.sub), kleur: 'rood', act: 'open', attrs: `data-view="speler" data-id="${s.spelerId}"` });
    return knoppen ? `<div class="signaal">${rij}<div class="signaal-voet">${knoppen}</div></div>` : rij;
  };
  CC.signaalRijAfdoen = (S, s) => {
    const rij = signaalRij(S, s);
    if (!s.afdoenbaar || !CC.mag('afdoen')) return rij;
    const knop = `<button class="knop klein licht" data-act="signaalAfdoen" data-sleutel="${esc(s.sleutel)}">${icon('check')}${s.soort === 'telaat' ? 'Begrijpelijk' : 'Gezien'}</button>`;
    return `<div class="signaal">${rij}<div class="signaal-voet">${knop}<small class="zacht">${s.soort === 'telaat' ? 'geaccepteerd; komt terug als het vaker gebeurt' : 'geen actie nodig'}</small></div></div>`;
  };
  CC.on('snelGebeld', (el) => { const S = CC.S(); S.gesprekken.push({ id: 'g' + Date.now(), spelerId: el.dataset.id, soort: 'gebeld', datum: D.vandaag(), door: CC.me().id, notitie: 'Gebeld (notitie kan nog worden aangevuld)', afspraak: '' }); CC.save(); CC.render(); CC.toast('Vastgelegd als gebeld. Aanvullen kan bij de speler.'); });
  const signaalRij = (S, s) => h.rij({ ic: ['bellen'].includes(s.soort) ? 'phone' : ['gesprekHjo', 'clubbesluit'].includes(s.soort) ? 'users' : s.soort === 'gesprek' ? 'message-circle' : s.soort === 'lang' ? 'hospital' : s.soort === 'patroon' ? 'repeat' : s.soort === 'telaat' ? 'clock' : 'triangle-alert', titel: esc(s.tekst), sub: esc(s.sub || ''), kleur: s.niveau === 'info' ? '' : s.niveau, act: s.spelerId ? 'open' : '', attrs: s.spelerId ? `data-view="speler" data-id="${s.spelerId}"` : '' });
  CC.signaalRij = signaalRij;
  // Home toont alleen voorgestelde gesprekken los; overige signalen in één regel (weinig scrollen)
  CC.signaalRegels = (S, tid, zonderLang) => {
    const sig = M.signalen(S, [tid], false).filter((s) => !(zonderLang && s.soort === 'lang'));
    const stappen = ['bellen', 'gesprekHjo', 'clubbesluit'];
    const magStap = (s) => stappen.includes(s.soort) && CC.mag({ bellen: 'bellen', gesprekHjo: 'gesprek', clubbesluit: 'clubbesluit' }[s.soort], null, tid);
    const gesprek = sig.filter(magStap); const rest = sig.filter((s) => !magStap(s));
    const namen = [...new Set(rest.map((s) => s.tekst.split(':')[0].split(' ')[0]))];
    return [...gesprek.map((s) => CC.stapRij(S, s)), rest.length ? h.rij({ ic: 'triangle-alert', titel: `${namen.length} ${namen.length === 1 ? 'speler vraagt' : 'spelers vragen'} aandacht`, sub: namen.join(', '), kleur: 'oranje', act: 'open', attrs: `data-view="teamSignalen" data-team="${tid}"` }) : ''].filter(Boolean);
  };
  // Besluit 81: trainingen waarvan de aanwezigheid nog open staat (zolang invullen nog kan), oudste eerst
  const openAanwezig = (S, tid) => S.acts.filter((a) => a.teamId === tid && !M.isWed(a) && a.datum < D.vandaag() && !a.afgelast && !a.vervangerId && !S.pres[a.id] && kanOpnemen(a));
  const aanwezigRij = (a) => { const tot = CC.opnemenTot(a);
    return h.rij({ ic: 'clipboard-check', titel: 'Aanwezigheid nog niet ingevuld', sub: `${a.soort === 'activiteit' ? esc(a.naam || 'Activiteit') : 'Training'} ${D.kort(a.datum)} ${a.tijd} · kan nog tot ${D.kort(D.iso(tot))} ${String(tot.getHours()).padStart(2, '0')}:${String(tot.getMinutes()).padStart(2, '0')}`, kleur: 'oranje', act: 'open', attrs: `data-view="opnemen" data-id="${a.id}"` }); };
  CC.views.aanwezigOpen = (S, p) => { const open = openAanwezig(S, p.team);
    return { titel: 'Aanwezigheid invullen', html: `<p class="zacht klein">Vul in wie er was. Een training verdwijnt uit dit lijstje zodra je hem opslaat, of als invullen niet meer kan.</p><div class="lijst">${open.map(aanwezigRij).join('') || h.leeg('Alles is ingevuld')}</div>` }; };
  CC.views.teamSignalen = (S, p) => {
    const sig = M.signalen(S, [p.team], false);
    const af = M.afgedaanRecent(S, [p.team]);
    return { titel: 'Signalen', html: `<p class="zacht klein">ClubComm signaleert; jij en de ${M.team(S, p.team).teamleiderId ? 'teamleider' : 'trainer'} beslissen. Is er niets aan de hand? Tik op <b>Gezien</b>. Het signaal komt terug als het erger wordt.</p>
      <div class="lijst">${sig.map((s) => (s.afdoenbaar ? CC.signaalRijAfdoen(S, s) : CC.stapRij(S, s))).join('') || h.leeg('Geen signalen')}</div>
      ${af.length ? `<details class="uitklap"><summary>${icon('check')}Afgedaan (${af.length})</summary><div class="lijst compact">${af.map((x) => h.rij({ ic: 'check', titel: esc(x.tekst), sub: `${esc((M.persoon(S, x.door) || { naam: '' }).naam)} · ${D.tijdstip(x.tijd)}${x.notitie ? ' · ' + esc(x.notitie) : ''}` })).join('')}</div></details>` : ''}` };
  };
  CC.on('signaalAfdoen', (el) => {
    const S = CC.S(); const sleutel = el.dataset.sleutel;
    CC.sheet('Gezien, geen actie nodig', `<form data-submit="signaalAfdoenOk" data-sleutel="${esc(sleutel)}" class="codeform"><label for="sa-n">Korte notitie (mag leeg)</label><input id="sa-n" name="n" placeholder="Bijv. zwemles op vrijdag, besproken met ouder">
      <button class="knop vol">${icon('check')}Afdoen</button><p class="zacht klein">Het signaal verdwijnt. Wordt het erger (nieuwe afwezigheid of van oranje naar rood), dan komt het terug. De ${esc(S.club.labels.hjo)} ziet dat het is afgedaan.</p></form>`);
  });
  CC.on('signaalAfdoenOk', (f) => {
    const S = CC.S(); const alle = [...new Set(S.teams.map((t) => t.id))];
    const s = M.signalen(S, alle, true).find((x) => x.sleutel === f.dataset.sleutel) || M.signalen(S, alle, false).find((x) => x.sleutel === f.dataset.sleutel);
    if (s) (S.signaalAfgedaan || (S.signaalAfgedaan = [])).push({ sleutel: s.sleutel, teamId: s.teamId, spelerId: s.spelerId, soort: s.soort, niveau: s.niveau, ernst: s.ernst || 0, tekst: s.tekst, notitie: f.n.value, door: CC.me().id, tijd: new Date().toISOString() });
    CC.save(); CC.closeSheet(); CC.render(); CC.toast('Afgedaan');
  });

  CC.on('naarWedstrijd', (el) => { CC.ui.seg.stWed = el.dataset.id; CC.go('speeltijd'); });
  CC.rollen.trainer = {
    context(S) { const t = M.team(S, CC.teamId()); return { titel: t.naam, sub: `Trainer · ${S.club.naam}` }; },
    breed: (S, tab) => tab === 'aanwezigheid' && !!(CC.trainingAan && CC.trainingAan(S)), // Besluit 130: Training op de laptop breed
    tabs(S) { const me = CC.me(); // 27-10: logische volgorde, Home links en Berichten rechts; Planning = de week (aanwezigheid, straks de trainingsvoorbereiding), Wedstrijd = wisselschema en speeltijd
      return [['home', 'Home', 'house'], (CC.trainingAan && CC.trainingAan(S) ? ['aanwezigheid', 'Training', 'list-checks'] : ['aanwezigheid', 'Planning', 'calendar-days']), S.club.modules.speeltijd && ['speeltijd', 'Wedstrijd', 'trophy'], ['spelers', 'Spelers', 'users'], ['berichten', 'Berichten', 'message-circle', M.ongelezen(S, me.id)]]; },
    schermen: {
      home(S) {
        const tid = CC.teamId(); const t = M.team(S, tid); const me = CC.me();
        const volgendeT = M.komend(S, tid, 8).find((a) => !a.afgelast);
        const sp = volgendeT ? M.spelers(S, tid).map((pl) => ({ pl, st: M.status(S, pl, volgendeT) })) : [];
        const af = sp.filter((x) => ['afgemeld', 'langdurig'].includes(x.st.code));
        const vandaag = S.acts.find((a) => a.teamId === tid && a.datum === D.vandaag() && !a.afgelast);
        const acties = [];
        const n = M.ongelezen(S, me.id); if (n) acties.push(h.rij({ ic: 'message-circle', titel: `${n} ${n === 1 ? 'nieuw bericht' : 'nieuwe berichten'}`, act: 'tab', attrs: 'data-tab="berichten"', kleur: 'blauw' })); { const w = CC.wachtRij && CC.wachtRij(); if (w) acties.push(w); } if (CC.trainerActiesExtra) acties.push(...CC.trainerActiesExtra(S));
        if (CC.agendaRegels) acties.unshift(...CC.agendaRegels(S, [tid])); // Besluit NNN: wedstrijd verdwenen uit het programma (ook bij de teamleider)
        // Aanmeldingen: zonder teamleider keurt de trainer goed; met teamleider pas als het langer dan een dag blijft liggen (Besluit 47)
        { const open = S.aanm.filter((x) => x.teamId === tid && x.status === 'open'); const lang = open.filter((x) => Date.now() - new Date(x.tijd) > 24 * 3600e3);
          if (!t.teamleiderId && open.length) acties.push(h.rij({ ic: 'user-check', titel: `${open.length} aanmelding${open.length > 1 ? 'en' : ''} goedkeuren`, sub: 'Dit team heeft geen teamleider, dus jij keurt goed', act: 'open', attrs: 'data-view="aanmeldingen"', kleur: 'oranje' }));
          else if (lang.length) acties.push(h.rij({ ic: 'user-check', titel: `${lang.length} aanmelding${lang.length > 1 ? 'en wachten' : ' wacht'} al een dag`, sub: 'De teamleider heeft nog niet goedgekeurd. Jij kunt het ook doen.', act: 'open', attrs: 'data-view="aanmeldingen"', kleur: 'oranje' })); }
        // Besluit 81: wat vandaag of morgen moet (wedstrijddag) staat bovenaan
        if (S.club.modules.speeltijd) S.acts.filter((a) => a.teamId === tid && M.isWed(a) && !a.afgelast && (a.datum === D.vandaag() || a.datum === D.addDays(D.vandaag(), 1)) && !S.speeltijd.schema[a.id] && new Date(`${a.datum}T${a.eind || a.tijd}`) > new Date())
          .forEach((a) => acties.push(h.rij({ ic: 'timer', titel: `Maak het wisselschema voor ${a.datum === D.vandaag() ? 'vandaag' : 'morgen'}`, sub: `${h.actTitel(S, a)} · ${a.tijd}`, act: 'naarWedstrijd', attrs: `data-id="${a.id}"`, kleur: 'oranje' })));
        // Besluit 85: afmelding na het maken van het wisselschema
        S.acts.filter((a) => a.teamId === tid && M.isWed(a) && !a.afgelast && (a.datum === D.vandaag() || a.datum === D.addDays(D.vandaag(), 1))).forEach((a) => { const weg = CC.schemaWeg(S, a);
          if (weg.length) acties.push(h.rij({ ic: 'triangle-alert', titel: 'Wisselschema klopt niet meer', sub: `${weg.map((pl) => esc(pl.voornaam)).join(', ')} ${weg.length === 1 ? 'komt' : 'komen'} niet · ${h.actTitel(S, a)} ${a.datum === D.vandaag() ? 'vandaag' : 'morgen'}`, act: 'naarWedstrijd', attrs: `data-id="${a.id}"`, kleur: 'oranje' })); });
        CC.voorstelRijen(S, tid).forEach((r) => acties.push(r));
        zonderUitslag(S, tid).filter((a) => !(S.wedVoorstel || {})[a.id]).forEach((a) => acties.push(h.rij({ ic: 'flag', titel: 'Uitslag nog opslaan', sub: `${h.actTitel(S, a)} · ${D.kort(a.datum)} · dan krijgen de ouders de uitslag en kloppen de doelpunten`, act: 'naarWedstrijd', attrs: `data-id="${a.id}"`, kleur: 'oranje' })));
        acties.push(...CC.signaalRegels(S, tid, true));
        // Herinnering: training van een eerdere dag waarvan de aanwezigheid nog niet is ingevuld, zolang het nog kan.
        // Besluit 81: meer dan één? Dan één regel met het aantal, die een lijstje opent.
        { const open = openAanwezig(S, tid);
          if (open.length === 1) acties.push(aanwezigRij(open[0]));
          else if (open.length > 1) acties.push(h.rij({ ic: 'clipboard-check', titel: `Aanwezigheid nog invullen (${open.length} trainingen)`, sub: open.map((a) => D.kort(a.datum)).join(', '), kleur: 'oranje', act: 'open', attrs: `data-view="aanwezigOpen" data-team="${tid}"` })); }
        const mat = CC.materiaalRij && CC.mag('materiaal') && CC.materiaalRij(S, tid); if (mat) acties.push(mat);
        if (CC.beoordRijTrainer) acties.push(...CC.beoordRijTrainer(S, tid));
        // Besluit 74: wie ook clubberichten mag sturen (bijv. trainer én beheerder), ziet klaargezette berichten ook hier
        if (CC.autoBerichtRijen) acties.push(...CC.autoBerichtRijen(S));
        // Geen activiteit gepland: wel de acties tonen (bijv. aanmeldingen)
        if (!volgendeT) return h.leeg('Geen activiteiten gepland') + h.actieBlok(acties, 'nieuwe berichten, aanmeldingen of aanwezigheid die nog open staat');
        return `<article class="kaartje hoofd">
            <small>${D.relatief(volgendeT.datum)}${volgendeT.soort !== 'training' ? '' : ''}</small><h2>${h.actTitel(S, volgendeT)}</h2><p class="zacht">${h.actSub(S, volgendeT)}</p>${!volgendeT.afgelast && volgendeT.adres && (volgendeT.soort === 'activiteit' || (M.isWed(volgendeT) && !volgendeT.thuis)) ? `<div class="knoppen">${h.adresRegel(volgendeT.adres)}</div>` : ''}
            <div class="verwacht"><b>${sp.length - af.length}</b><span>van ${sp.length} verwacht</span></div>
            ${af.length ? `<div class="lijst compact">${af.map((x) => h.rij({ ic: h.reden(x.st.afm ? x.st.afm.reden : 'Blessure'), titel: esc(M.naam(S, x.pl)), sub: x.st.code === 'langdurig' ? `Langdurig afwezig (${esc(x.st.lang.reden.toLowerCase())})` : `${esc(x.st.afm.reden)}${x.st.afm.opm ? ' · ' + esc(x.st.afm.opm) : ''}` })).join('')}</div>` : '<p class="zacht">Iedereen komt.</p>'}
            ${vandaag ? (S.pres[vandaag.id] ? `<button class="knop licht vol" data-act="open" data-view="opnemen" data-id="${vandaag.id}">${icon('circle-check')}Aanwezigheid opgeslagen · aanpassen</button>` : `<button class="knop groot vol" data-act="open" data-view="opnemen" data-id="${vandaag.id}">${icon('clipboard-check')}Aanwezigheid opnemen</button>`) : ''}
            ${CC.kanNietBlok ? CC.kanNietBlok(S, volgendeT, true) : ''}
          </article>
          ${h.actieBlok(acties, 'nieuwe berichten, aanmeldingen, aanwezigheid die nog open staat of spelers die vaak afwezig zijn')}`;
      },
      aanwezigheid(S) {
        if (CC.trainingAan && CC.trainingAan(S)) return CC.trainingTab(S); // Besluit 130: tabblad Training
        const tid = CC.teamId(); const modus = h.segVal('aanwModus', 'opnemen');
        // Besluit 128: met de module Trainingen ook het segment Vormenbank (eigen oefenvormen; naam Besluit 141)
        const segs = [['opnemen', 'Opnemen'], ['overzicht', 'Overzicht'], ...(CC.trainingAan && CC.trainingAan(S) ? [['vormen', 'Vormen']] : [])];
        if (modus === 'overzicht') return h.seg('aanwModus', segs, 'opnemen') + CC.overzichtHtml(S, tid);
        if (modus === 'vormen' && segs.length > 2) return h.seg('aanwModus', segs, 'opnemen') + CC.vormenLijst(S);
        const ma = (() => { const d = D.parse(D.vandaag()); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return D.iso(d); })();
        // Besluit 91: alleen dagen die nog iets vragen: vandaag en later, en eerdere dagen zolang je de aanwezigheid nog kunt invullen
        const acts = CC.weekActs(S, tid);
        const standaard = (acts.find((a) => a.datum === D.vandaag()) || acts.filter((a) => a.datum <= D.vandaag()).pop() || acts[0]);
        const kies = h.segVal('aanwAct', standaard && standaard.id);
        const a = acts.find((x) => x.id === kies) || standaard;
        return `${h.seg('aanwModus', segs, 'opnemen')}
          <div class="weekstrook" role="tablist">${acts.map((x) => { const d = D.parse(x.datum); return `<button role="tab" aria-selected="${x.id === a.id}" class="${x.id === a.id ? 'aan' : ''} ${x.afgelast ? 'afg' : ''} ${x.datum === D.vandaag() ? 'vandaag' : ''} ${S.pres[x.id] ? 'gedaan' : ''}" data-act="seg" data-key="aanwAct" data-val="${x.id}"><small>${D.DAG_KORT[d.getDay()]}</small><b>${d.getDate()}</b><small>${x.soort === 'training' ? 'T' : 'W'}</small></button>`; }).join('')}</div>
          ${a ? `<div class="kaart-kop los">${h.datumBlok(a)}<div><b>${h.actTitel(S, a)}</b><small>${h.actSub(S, a)}</small></div></div>${!a.afgelast && a.adres && (a.soort === 'activiteit' || (M.isWed(a) && !a.thuis)) ? `<div class="knoppen">${h.adresRegel(a.adres)}</div>` : ''}${CC.opnemenHtml(S, a)}${CC.trainingBlok ? CC.trainingBlok(S, a) : ''}${CC.kanNietBlok && D.start(a) > new Date() ? CC.kanNietBlok(S, a) : ''}` : ''}
          ${CC.mag('planning') ? `<button class="knop licht vol" data-act="planningAanpassen">${icon('calendar-plus')}Planning aanpassen of iets toevoegen (activiteit, oefenwedstrijd)</button>` : ''}`;
      },
      berichten: (S) => CC.berichtenScherm(S, { nieuw: true }),
      spelers(S) {
        const tid = CC.teamId(); const per = M.periode(S, 'blok');
        return `<div class="knoppen">${CC.mag('ontwgesprek') && S.club.modules.beoordeling && CC.actiefMoment ? `<button class="knop" data-act="open" data-view="gesprekken" data-m="${CC.actiefMoment(S).id}">${icon('users')}Ontwikkelgesprekken</button>` : ''}<button class="knop licht" data-act="uitnodigSheet">${icon('user-plus')}Ouders uitnodigen</button></div>
          ${(() => { const open = S.aanm.filter((x) => x.teamId === tid && x.status === 'open').length; return open ? `<div class="lijst">${h.rij({ ic: 'user-check', titel: `${open} aanmelding${open > 1 ? 'en' : ''} om goed te keuren`, sub: M.team(S, tid).teamleiderId ? 'Meestal doet de teamleider dit; jij kunt het ook' : 'Jij keurt goed (dit team heeft geen teamleider)', act: 'open', attrs: 'data-view="aanmeldingen"' })}</div>` : ''; })()}
          ${(() => { const F = CC.spelerFilter(S, tid, true); return `${F.bar}<div class="lijst">${F.lijst.map(({ pl, vs, b }) => h.rij({ ic: h.avatar(pl.voornaam), titel: esc(M.naam(S, pl)), sub: [pl.positie === 'keeper' ? 'keeper' : '', vs && vs.code !== 'verwacht' ? h.chip(vs) : '', b ? `beoordeeld (${esc(b.m.naam.toLowerCase())})` : 'nog niet beoordeeld'].filter(Boolean).join(' · '), act: 'spelerKaart', attrs: `data-id="${pl.id}"` })).join('') || h.leeg('Nog geen spelers')}</div>`; })()}
          ${!(M.team(S, tid) || {}).teamleiderId && CC.pushBlok ? CC.pushBlok(S, tid) : ''}
          ${CC.materiaalStatus && S.club.modules.materiaal ? `${h.sectie('Team')}<div class="lijst">${CC.materiaalStatus(S, tid)}</div>` : ''}
          ${CC.trainingAan && CC.trainingAan(S) ? `<details class="uitklap"><summary>Aanwezigheid: overzicht</summary>${CC.overzichtHtml(S, tid)}</details>` : ''}`;
      },
      speeltijd: (S) => CC.speeltijdHtml(S, CC.teamId()),
    },
  };
  CC.on('planningAanpassen', () => CC.wijzigingSheet());
  CC.on('uitnodigSheet', () => CC.sheet('Ouders uitnodigen', `<p class="zacht">Deel de uitnodiging van ${esc(CC.tn(CC.teamId()))}. Ouders vullen zelf hun e-mail en de naam van hun kind in; daarna keur je goed.</p>${CC.uitnodigBlok(CC.teamId())}`));

  // Overzicht per speler (trainer + teamleider)
  // Besluit 86: de enige plek voor de cijfers. Eerst wie aandacht vraagt (onder de norm, kaarten of langdurig afwezig),
  // de rest van het team ingeklapt.
  // Besluit 91: alleen dagen die nog iets vragen: vandaag en later, en eerdere dagen zolang je de aanwezigheid nog kunt invullen
  CC.weekActs = (S, tid) => { const ma = (() => { const d = D.parse(D.vandaag()); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return D.iso(d); })();
    return M.acts(S, tid, D.addDays(ma, -7), D.addDays(ma, 13)).filter((a) => a.datum >= D.vandaag() || kanOpnemen(a)); };
  CC.overzichtHtml = (S, tid) => {
    const per = M.periode(S, h.segVal('ovPer', 'blok')); const t = M.team(S, tid);
    const rijen = M.spelers(S, tid).map((pl) => { const st = M.stats(S, pl, per); return { pl, st, k: M.kaarten(S, pl), z: M.zone(S, st, tid) }; }).sort((a, b) => (a.st.pct ?? 101) - (b.st.pct ?? 101));
    const ts = M.teamStats(S, tid, per); const norm = ((S.club.inst.zones || {})[t.type] || {}).groen;
    const aandacht = rijen.filter((x) => ['oranje', 'rood'].includes(x.z) || x.k.geel || x.k.rood || x.st.lang); const rest = rijen.filter((x) => !aandacht.includes(x));
    const rij = ({ pl, st, k, z }) => h.rij({ ic: h.stip(z), titel: esc(M.naam(S, pl)), sub: `${st.pct == null ? '–' : st.pct + '%'} aanwezig (${h.split(st).toLowerCase()})${st.telaat ? ` · ${st.telaat}× te laat` : ''}${st.lang ? ' · langdurig' : ''}`, rechts: h.let(S, pl, k), act: 'spelerKaart', attrs: `data-id="${pl.id}"` });
    return `${h.seg('ovPer', [['blok', h.faseLabel(S)], ['seizoen', 'Heel seizoen']], 'blok')}
      <p class="zacht klein">Team: <b>${ts.pct ?? '–'}%</b> aanwezig · ${esc(t.type)}${norm ? ` · norm ${norm}%` : ''}</p>
      ${h.weinig(S, ts, h.segVal('ovPer', 'blok') === 'seizoen')}
      ${aandacht.length ? `${h.sectie(`Vraagt aandacht (${aandacht.length})`)}<div class="lijst">${aandacht.map(rij).join('')}</div>` : ts.pct == null ? '<p class="zacht klein">Nog geen aanwezigheid bijgehouden in deze periode.</p>' : `<p class="klein">${icon('circle-check')} Niemand zit onder de norm of heeft een kaart.</p>`}
      ${rest.length ? `<details class="uitklap"><summary>Rest van het team (${rest.length})${rest.some((x) => x.st.pct != null) && !M.teWeinig(S, ts) ? ' · op of boven de norm' : ''}</summary><div class="lijst">${rest.map(rij).join('')}</div></details>` : ''}`;
  };;
})();
