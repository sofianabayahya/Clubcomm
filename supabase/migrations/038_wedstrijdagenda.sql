-- ClubComm — Besluit NNN: wedstrijden bijhouden uit de Sportlink-agenda (iCal) van een team.
-- Een clubbeheerder of HJO plakt één keer per seizoen de agenda-link van een team (voetbal.nl / Sportlink-app).
-- De link bevat een geheime code. Daarom staat hij in een aparte tabel zonder leesregels: alleen de server (de Edge Function
-- "automaat", met de service-sleutel) leest hem. Niemand in de app krijgt hem ooit terug, ook de beheerder niet.
-- Zetten en weghalen gaat via twee functies die eerst controleren of je beheerder van díe club bent (clubscheiding).
-- De staf van het team ziet alleen de stand (sinds wanneer, laatst opgehaald, lukt het), nooit de link.
-- Welke gegevens: alleen het wedstrijdprogramma (datum, tijd, tegenstander, adres sportpark); geen namen van kinderen of ouders.
-- Hoe lang: de link blijft tot de beheerder hem weghaalt of vervangt (nieuw seizoen). De uitkomst is één korte regel per team.
-- Test: supabase/tests/lokaal/agenda-link.sql (npm run test:veilig). NIET toegepast in productie zonder akkoord (maat L).

create table if not exists public.agenda_link (
  club_id        text not null,
  team_id        text not null,
  url            text not null,
  ingesteld_op   timestamptz not null default now(),
  ingesteld_door text,
  laatst_poging  timestamptz,
  laatst_ok      timestamptz,
  fouten         integer not null default 0,
  uitkomst       text,
  primary key (club_id, team_id)
);
alter table public.agenda_link enable row level security;
-- Geen leesregels (policies): alleen de server, die de rijbeveiliging omzeilt
revoke all on public.agenda_link from public, anon, authenticated;
grant select, update on public.agenda_link to service_role;

-- Link zetten of vervangen (alleen HJO/clubbeheerder van de eigen club, alleen een bestaand team, alleen een Sportlink-adres)
create or replace function public.agenda_link_zetten(p_team text, p_url text) returns void
language plpgsql security definer set search_path = public as $$
declare c text := priv.cc_club(); u text := btrim(coalesce(p_url, ''));
begin
  if c is null or not priv.cc_admin() then raise exception 'Alleen de HJO of clubbeheerder mag de wedstrijdagenda instellen'; end if;
  if not exists (select 1 from public.rij where club_id = c and soort = 'teams' and id = p_team) then raise exception 'Dit team bestaat niet in jouw club'; end if;
  u := regexp_replace(u, '^webcal://', 'https://', 'i');
  -- Alleen het adres van Sportlink: de server haalt deze link op, dus geen willekeurige adressen
  if u !~* '^https://data\.sportlink\.com/[^[:space:]]+$' or length(u) > 500 then
    raise exception 'Dit is geen agenda-link van Sportlink. Hij begint met https://data.sportlink.com/';
  end if;
  insert into public.agenda_link (club_id, team_id, url, ingesteld_door) values (c, p_team, u, priv.cc_ik())
  on conflict (club_id, team_id) do update set url = excluded.url, ingesteld_op = now(), ingesteld_door = excluded.ingesteld_door,
    laatst_poging = null, laatst_ok = null, fouten = 0, uitkomst = null;
end $$;

-- Link weghalen (ontkoppelen)
create or replace function public.agenda_link_weg(p_team text) returns void
language plpgsql security definer set search_path = public as $$
declare c text := priv.cc_club();
begin
  if c is null or not priv.cc_admin() then raise exception 'Alleen de HJO of clubbeheerder mag de wedstrijdagenda ontkoppelen'; end if;
  delete from public.agenda_link where club_id = c and team_id = p_team;
end $$;

-- Stand voor de staf van het team (en HJO/clubbeheerder): nooit de link zelf
create or replace function public.agenda_stand() returns table (team_id text, ingesteld_op timestamptz, laatst_poging timestamptz, laatst_ok timestamptz, fouten integer, uitkomst text)
language sql stable security definer set search_path = public as $$
  select a.team_id, a.ingesteld_op, a.laatst_poging, a.laatst_ok, a.fouten, a.uitkomst from public.agenda_link a
  where a.club_id = priv.cc_club() and a.team_id = any(priv.cc_staf_teams()) $$;

revoke execute on function public.agenda_link_zetten(text, text) from public, anon;
revoke execute on function public.agenda_link_weg(text) from public, anon;
revoke execute on function public.agenda_stand() from public, anon;
grant execute on function public.agenda_link_zetten(text, text) to authenticated;
grant execute on function public.agenda_link_weg(text) to authenticated;
grant execute on function public.agenda_stand() to authenticated;
