-- ClubComm — Besluit 186: ouders (en iedereen die een bericht ontvangt) kunnen weer lezen, antwoorden en archiveren.
-- Gevonden 03-12-2026: de bewaker (priv.cc_bewaak) liet bij een bericht van een ander alleen 'gelezen' en 'antw' wijzigen.
-- public.bericht_bij (Besluit 57 en 82) schrijft daarbij ook 'gelezenOp' en 'archief'. Daardoor weigerde de database elke
-- poging van een ontvanger die geen beheerder is: gelezen, antwoord en archief kwamen nooit aan, en de app meldde steeds
-- "Geen verbinding" (elke 15 seconden opnieuw). In productie: 0 antwoorden en 0 keer gearchiveerd door ouders.
-- Oplossing: bericht_bij zet (alleen voor dit bericht, alleen deze transactie) cc.bericht_bij; de bewaker slaat dan de
-- controle over. bericht_bij zelf voegt alleen je eigen id toe of haalt het weg, en alleen bij berichten aan of van jou.
-- Een rechtstreekse wijziging (upsert) blijft beperkt tot 'gelezen' en 'antw', zoals voorheen.
-- Test: supabase/tests/lokaal/bericht-bij.sql. Toegepast in productie op 04-12-2026 na akkoord van de gebruiker (maat L).

create or replace function priv.cc_bewaak() returns trigger
language plpgsql security definer set search_path = public as $$
declare vrij text[]; ik text := priv.cc_ik(); staf boolean;
begin
  new.bijgewerkt := now(); new.door := auth.uid();
  if auth.uid() is null then return new; end if;
  if tg_op = 'UPDATE' and (new.scope <> old.scope or new.club_id <> old.club_id) and not priv.cc_admin() then
    raise exception 'Scope wijzigen mag niet';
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

create or replace function public.bericht_bij(p_id text, p_gelezen boolean, p_antw jsonb, p_archief boolean default null)
returns void language plpgsql security definer set search_path = public as $$
declare ik text := priv.cc_ik(); c text := priv.cc_club(); nieuw jsonb;
begin
  -- Besluit 186: laat de bewaker weten dat deze wijziging via deze functie loopt (alleen dit bericht, alleen deze transactie)
  perform set_config('cc.bericht_bij', p_id, true);
  select coalesce(jsonb_agg(a), '[]'::jsonb) into nieuw from jsonb_array_elements(coalesce(p_antw, '[]'::jsonb)) a
    where a->>'van' = ik and not exists (select 1 from public.rij r where r.club_id = c and r.soort = 'msgs' and r.id = p_id and coalesce(r.data->'antw', '[]') @> jsonb_build_array(a));
  update public.rij set data = data
      || jsonb_build_object('antw', coalesce(data->'antw', '[]') || nieuw)
      || jsonb_build_object('gelezen', case
           when jsonb_array_length(nieuw) > 0 then jsonb_build_array(ik)
           when p_gelezen and not coalesce(data->'gelezen', '[]') ? ik then coalesce(data->'gelezen', '[]') || to_jsonb(ik)
           else coalesce(data->'gelezen', '[]') end)
      || jsonb_build_object('gelezenOp', case
           when (p_gelezen or jsonb_array_length(nieuw) > 0) and not coalesce(data->'gelezenOp', '{}') ? ik
             then coalesce(data->'gelezenOp', '{}') || jsonb_build_object(ik, to_char(now() at time zone 'utc', 'YYYY-MM-DD"T"HH24:MI:SS"Z"'))
           else coalesce(data->'gelezenOp', '{}') end)
      || jsonb_build_object('archief', case
           when jsonb_array_length(nieuw) > 0 then '[]'::jsonb
           when p_archief is true and not coalesce(data->'archief', '[]') ? ik then coalesce(data->'archief', '[]') || to_jsonb(ik)
           when p_archief is false then coalesce(data->'archief', '[]') - ik
           else coalesce(data->'archief', '[]') end)
  where club_id = c and soort = 'msgs' and id = p_id and (data->>'van' = ik or (data->'ontvangers') ? ik);
  -- Meteen weer uit: de uitzondering geldt alleen voor deze ene wijziging
  perform set_config('cc.bericht_bij', '', true);
end $$;

revoke execute on function public.bericht_bij(text, boolean, jsonb, boolean) from public, anon;
grant execute on function public.bericht_bij(text, boolean, jsonb, boolean) to authenticated;
