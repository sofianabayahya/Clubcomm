-- ClubComm — Besluit NNN: gesprekstijden alleen voor wie ze aangaan, en verwijderen alleen door de staf.
-- Gevonden 03-12-2026 (voorjaarsgesprekken DCG): gesprekstijden (soort ontwGesprek) hadden scope 'team'. Daardoor kon elke ouder
-- van het team via de database alle tijden lezen (welk kind welke tijd), de tijd van een ander kind vrijmaken of overnemen,
-- tijden verschuiven, maken en verwijderen. En een ouder kon rijen van het team verwijderen, ook wedstrijden en taken.
-- In de app kon dat niet; met technische kennis wel. Lokale test: supabase/tests/lokaal/gesprekstijden.sql.
-- Wat:
--   1. Nieuwe scope 'gesprekslot' (priv.cc_mag): staf alles; een ouder ziet alleen vrije tijden en die van zijn eigen kind,
--      en kiest of geeft alleen een tijd voor zijn eigen kind. Bestaande tijden krijgen deze scope; de app slaat ze zo op.
--   2. priv.cc_bewaak: een ouder maakt geen nieuwe tijden en wijzigt alleen spelerId (niet datum, tijd, plek of team).
--   3. Regel rij_weg_staf: wedstrijden/activiteiten, taken en gesprekstijden verwijdert alleen de staf (HJO/beheerder telt als staf).
--      Ouders verwijderen in de app alleen vervoer (eigen aanbod, plek als chauffeur); dat blijft zoals het was.
-- Pas toepassen na akkoord van de gebruiker (maat L), en tegelijk met de app (opslag.js: scope 'gesprekslot').

-- Scope 'gesprekslot' toevoegen aan de vaste lijst (zelfde lijst als 032, plus gesprekslot)
alter table public.rij drop constraint if exists rij_scope_check;
alter table public.rij add constraint rij_scope_check check (scope in ('club','persoon','contact','team','gesprekslot','teamstaf','kind','speler','spelerlees','spelerstaf','act','speeltijd','eigen','hjo','bericht','aanm','beoord','notitie','trainerzelf','trainerdossier','hoprive','trainerplan','clubbank'));

create or replace function priv.cc_mag(p_scope text, p_team text, p_speler text, p_persoon text, p_act text, p_data jsonb, p_schrijven boolean,
  ik text, staf text[], kids text[], kidteams text[], admin boolean, coord boolean, tijdelijk text[], stafouders text[])
returns boolean language plpgsql stable security definer set search_path = public as $$
begin
  if ik is null then return false; end if;
  case p_scope
    when 'club' then return not p_schrijven or admin or (p_team is not null and coord and p_team = any(staf));
    when 'persoon' then return not p_schrijven or p_persoon = ik or admin or cardinality(staf) > 0;
    when 'contact' then return p_persoon = ik or admin or coord or p_persoon = any(stafouders) or (not p_schrijven and priv.cc_is_staf(p_persoon))
                               or (p_schrijven and cardinality(staf) > 0);
    -- Besluit 100: HO/TC lezen de activiteiten (datum, tijd, veld) om een begeleidingsmoment te plannen; niets over spelers
    when 'team' then return p_team = any(staf) or p_team = any(kidteams)
                            or (not p_schrijven and p_act is not null and p_speler is null and p_persoon is null and p_data ? 'soort' and p_data ? 'datum' and priv.cc_begeleider());
    when 'teamstaf' then return p_team = any(staf);
    when 'kind' then return p_team = any(staf) or p_speler = any(kids) or (not p_schrijven and p_team = any(kidteams));
    when 'speler' then return p_team = any(staf) or p_speler = any(kids);
    when 'spelerlees' then return p_team = any(staf) or (not p_schrijven and p_speler = any(kids));
    when 'spelerstaf' then return p_team = any(staf);
    when 'beoord' then
      if p_schrijven then return p_team = any(staf) and priv.cc_taak('beoordelen', p_team); end if;
      -- Besluit 67: de kijk van de trainer is alleen voor de staf; ouders lezen het verslag (scope spelerlees)
      return p_team = any(staf) and priv.cc_taak('beoordelingZien', p_team);
    when 'notitie' then return p_team = any(staf) and priv.cc_taak('notities', p_team);
    when 'act' then return p_team = any(staf) or (p_team = any(tijdelijk) and p_act is not null and priv.cc_act_toegang(p_act)) or (not p_schrijven and p_speler = any(kids));
    when 'speeltijd' then return p_team = any(staf) or p_team = any(tijdelijk);
    when 'eigen' then return p_persoon = ik;
    -- Besluit 134: trainingen (en de vormen die erin staan) van de trainer. Schrijven: alleen de trainer zelf.
    -- Lezen: ook een begeleider (HO/TC), als de club dat aanzet en de trainer dit seizoen een traject heeft (gehad).
    -- Besluit NNN: gesprekstijden. Staf: alles. Ouders van het team: alleen vrije tijden en de tijd van hun eigen kind (lezen),
    -- en alleen een tijd kiezen of vrijgeven voor hun eigen kind (schrijven; bij wijzigen geldt dit voor de oude én de nieuwe rij).
    -- Nieuwe tijden maken, verschuiven en verwijderen: alleen staf (priv.cc_bewaak en de regel rij_weg_staf).
    -- Voor ouders moeten kolommen en data hetzelfde zeggen: een oude, scheve rij blijft voor hen dicht.
    when 'gesprekslot' then return p_team = any(staf) or (p_team = any(kidteams) and (p_speler is null or p_speler = any(kids))
      and p_data->>'teamId' is not distinct from p_team and nullif(p_data->>'spelerId', '') is not distinct from p_speler);
    when 'trainerplan' then return p_persoon = ik or (not p_schrijven and priv.cc_begeleider() and priv.cc_kijktmee() and priv.cc_traject_seizoen(p_persoon));
    -- Besluit 134: clubbank. Lezen: trainers, HO en TC van de club. Schrijven: alleen wie de vorm deelt, en alleen als trainer, HO of TC.
    when 'clubbank' then return exists (select 1 from priv.cc_rollen() r where r->>'rol' in ('trainer','hjo','tc')) and (not p_schrijven or p_persoon = ik);
    when 'hjo' then return admin or coord;
    when 'bericht' then
      if p_schrijven then return p_data->>'van' in (ik, 'systeem') or (p_data->'ontvangers') ? ik; end if;
      return p_data->>'van' = ik or (p_data->'ontvangers') ? ik or (admin and p_data->>'soort' in ('nieuws','melding'))
        -- Vastgezet nieuws (Besluit 41): ook zichtbaar voor ouders die later instromen, zolang het vastgezet is
        or (p_data->>'soort' = 'nieuws' and coalesce(p_data->>'vastTot', '') > to_char(now() at time zone 'utc', 'YYYY-MM-DD"T"HH24:MI:SS')
            and (p_data->>'bereik' = 'Hele club' or string_to_array(p_data->>'bereik', ', ') && kidteams));
    when 'aanm' then return p_team = any(staf) or (not p_schrijven and lower(p_data->>'email') = lower(auth.email()));
    -- Besluit 99/100: trainersdossier. Kennismaking: de trainer zelf, HO/TC en clubbeheerder. Dossier: de trainer leest, HO/TC/clubbeheerder schrijft.
    -- Notities over een trainer: alleen HO en TC van dezelfde bouw (de bouwen staan in de notitie; zonder bouwen alleen wie de hele club heeft).
    when 'trainerzelf' then return p_persoon = ik or admin or priv.cc_begeleider();
    when 'trainerdossier' then return (not p_schrijven and p_persoon = ik) or admin or priv.cc_begeleider();
    when 'hoprive' then return exists (select 1 from priv.cc_rollen() r where r->>'rol' in ('hjo','tc')
      and (jsonb_array_length(coalesce(r->'bouwen','[]'::jsonb)) = 0
           or exists (select 1 from jsonb_array_elements_text(coalesce(p_data->'bouwen','[]'::jsonb)) b where r->'bouwen' ? b)));
    else return false;
  end case;
end $$;

create or replace function priv.cc_bewaak() returns trigger
language plpgsql security definer set search_path = public as $$
declare vrij text[]; ik text := priv.cc_ik(); staf boolean;
begin
  new.bijgewerkt := now(); new.door := auth.uid();
  if auth.uid() is null then return new; end if;
  if tg_op = 'UPDATE' and (new.scope <> old.scope or new.club_id <> old.club_id) and not priv.cc_admin() then
    raise exception 'Scope wijzigen mag niet';
  end if;
  -- Soort en id liggen vast: anders wordt een taak of activiteit via een andere soort toch verwijderbaar, of een tijd een nieuwe tijd
  if tg_op = 'UPDATE' and (new.soort <> old.soort or new.id <> old.id)
     and (old.soort in ('acts', 'taken', 'ontwGesprek') or new.soort in ('acts', 'taken', 'ontwGesprek')) then
    raise exception 'Soort en id wijzigen mag niet' using errcode = '23514';
  end if;
  -- Een gesprekstijd: kolommen, data en scope zeggen hetzelfde (zoals opslag.js ze opslaat); geldt ook voor de staf
  if new.soort = 'ontwGesprek' or new.scope = 'gesprekslot' then
    if new.soort <> 'ontwGesprek' or new.scope <> 'gesprekslot' or new.team_id is null or new.persoon_id is not null or new.act_id is not null
       or new.data->>'id' is distinct from new.id or new.data->>'teamId' is distinct from new.team_id
       or nullif(new.data->>'spelerId', '') is distinct from new.speler_id then
      raise exception 'Gesprekstijd is niet consistent' using errcode = '23514';
    end if;
    -- Een nieuw gekoppeld kind speelt in het team van de tijd (een bestaande koppeling blijft opslaanbaar na een teamwissel)
    if new.speler_id is not null
       and not exists (select 1 from public.rij r where r.club_id = new.club_id and r.soort = 'ontwGesprek' and r.id = new.id
                         and r.speler_id = new.speler_id and r.team_id = new.team_id)
       and not exists (select 1 from public.rij r where r.club_id = new.club_id and r.soort = 'players' and r.id = new.speler_id and r.team_id = new.team_id) then
      raise exception 'Dit kind hoort niet bij het team van deze gesprekstijd' using errcode = '23514';
    end if;
  end if;
  if new.soort = 'people' then
    if not priv.cc_admin() and
       coalesce((select jsonb_agg(r order by r::text) from jsonb_array_elements(coalesce(new.data->'rollen','[]')) r where r->>'rol' <> 'ouder'), '[]')
       <> coalesce((select jsonb_agg(r order by r::text) from jsonb_array_elements(coalesce(case when tg_op = 'UPDATE' then old.data->'rollen' end,'[]')) r where r->>'rol' <> 'ouder'), '[]') then
      raise exception 'Alleen de HJO of clubbeheerder mag rollen toewijzen';
    end if;
  elsif new.soort = 'contact' and new.persoon_id is distinct from ik and not priv.cc_admin() then
    if tg_op = 'UPDATE' and lower(coalesce(new.data->>'email','')) <> lower(coalesce(old.data->>'email','')) then raise exception 'Alleen de persoon zelf of de HJO mag het e-mailadres wijzigen'; end if;
    if tg_op = 'INSERT' and priv.cc_is_staf(new.persoon_id) then raise exception 'Contactgegevens van stafleden legt de HJO vast'; end if;
  -- De app slaat op met upsert (insert ... on conflict do update): bestaat de wedstrijd al, dan beslist de controle bij UPDATE
  -- hieronder (alleen de vrije velden). Zonder deze uitzondering werd de timekeeper altijd geweigerd (gevonden 07-11).
  elsif new.soort = 'acts' and tg_op = 'INSERT' and not (new.team_id = any(priv.cc_staf_teams()))
        and not exists (select 1 from public.rij r where r.club_id = new.club_id and r.soort = 'acts' and r.id = new.id) then
    raise exception 'Alleen staf kan activiteiten toevoegen';
  -- Besluit NNN: gesprekstijden maakt en verschuift alleen de staf; een ouder kiest of geeft alleen een tijd (spelerId)
  elsif new.soort = 'ontwGesprek' and not (new.team_id = any(priv.cc_staf_teams())) then
    if tg_op = 'INSERT' and not exists (select 1 from public.rij r where r.club_id = new.club_id and r.soort = 'ontwGesprek' and r.id = new.id) then
      raise exception 'Alleen staf maakt gesprekstijden';
    end if;
    if tg_op = 'UPDATE' then
      if new.team_id is distinct from old.team_id then raise exception 'Alleen staf mag het team van een gesprekstijd wijzigen'; end if;
      vrij := array['spelerId'];
    end if;
  -- Besluit 186: gelezen, antwoord en archief gaan via public.bericht_bij (die alleen je eigen id toevoegt of weghaalt).
  -- Die functie zet cc.bericht_bij op het id van dit bericht, alleen voor deze transactie; dan geen extra controle hier.
  elsif new.soort = 'msgs' and tg_op = 'UPDATE' and old.data->>'van' is distinct from ik and not priv.cc_admin()
        and coalesce(current_setting('cc.bericht_bij', true), '') is distinct from new.id then
    vrij := array['gelezen','antw'];
  elsif new.soort = 'acts' and tg_op = 'UPDATE' then
    staf := new.team_id = any(priv.cc_staf_teams());
    if not staf then
      if new.team_id is distinct from old.team_id or new.act_id is distinct from old.act_id then raise exception 'Alleen staf mag het team van een activiteit wijzigen'; end if;
      vrij := array['vervangerId','begeleiderId'];
      if priv.cc_wedtaak(new.id) then vrij := vrij || array['goals','uitslag','uitslagKlaar','uitslagVerstuurd','uitslagAuto']; end if;
    end if;
  end if;
  if vrij is not null and (new.data - vrij) <> (old.data - vrij) then
    raise exception 'Je mag alleen % wijzigen', array_to_string(vrij, ', ');
  end if;
  return new;
end $$;

-- 3. Verwijderen van wedstrijden/activiteiten, taken en gesprekstijden: alleen staf van het team
--    (HJO en beheerder zijn via priv.cc_staf_teams al staf van elk team van de club)
drop policy if exists rij_weg_staf on public.rij;
create policy rij_weg_staf on public.rij as restrictive for delete to authenticated
  using (soort not in ('acts', 'taken', 'ontwGesprek') or team_id = any((select priv.cc_staf_teams())::text[]));

-- 1. Bestaande gesprekstijden krijgen de nieuwe scope (de server; de bewaker slaat zichzelf over zonder ingelogde gebruiker)
update public.rij set scope = 'gesprekslot' where soort = 'ontwGesprek' and scope = 'team';
