-- ClubComm — Besluit NNN: de agenda-link (Sportlink) van een team. Mag alleen de HJO/clubbeheerder van de eigen club hem zetten
-- of weghalen? Leest niemand in de app hem ooit terug? Ziet de staf alleen de stand, en een ouder of een andere club niets?
-- Alleen lokaal (rechtentest-lokaal.sh); alles in één transactie die wordt teruggedraaid. Verzonnen namen en codes.
begin;
create temp table uitkomst (wie text, test text, verwacht text, uitkomst text, fout text);
grant all on uitkomst to authenticated, anon;
insert into auth.users (id, email, aud, role) values
  ('00000000-0000-0000-0000-0000000000f1', 'al-beheer@t.nl', 'authenticated', 'authenticated'),
  ('00000000-0000-0000-0000-0000000000f2', 'al-trainer@t.nl', 'authenticated', 'authenticated'),
  ('00000000-0000-0000-0000-0000000000f3', 'al-ouder@t.nl', 'authenticated', 'authenticated'),
  ('00000000-0000-0000-0000-0000000000f4', 'al-beheer-b@t.nl', 'authenticated', 'authenticated'),
  ('00000000-0000-0000-0000-0000000000f5', 'al-trainer-t2@t.nl', 'authenticated', 'authenticated');
insert into public.lid (auth_uid, club_id, persoon_id) values
  ('00000000-0000-0000-0000-0000000000f1', 'ala', 'BH'), ('00000000-0000-0000-0000-0000000000f2', 'ala', 'TR'),
  ('00000000-0000-0000-0000-0000000000f3', 'ala', 'OU'), ('00000000-0000-0000-0000-0000000000f4', 'alb', 'BHB'),
  ('00000000-0000-0000-0000-0000000000f5', 'ala', 'TR2');
insert into public.rij (club_id, soort, id, scope, team_id, speler_id, persoon_id, act_id, data) values
  ('ala','club','club','club',null,null,null,null,'{"naam":"Testclub A"}'),
  ('ala','teams','T1','club','T1',null,null,null,'{"id":"T1","cat":"O13"}'),
  ('ala','teams','T2','club','T2',null,null,null,'{"id":"T2","cat":"O11"}'),
  ('ala','people','BH','persoon',null,null,'BH',null,'{"id":"BH","naam":"Bert","rollen":[{"rol":"beheerder"}]}'),
  ('ala','people','TR','persoon',null,null,'TR',null,'{"id":"TR","naam":"Tom","rollen":[{"rol":"trainer","teamId":"T1"}]}'),
  ('ala','people','TR2','persoon',null,null,'TR2',null,'{"id":"TR2","naam":"Tim","rollen":[{"rol":"trainer","teamId":"T2"}]}'),
  ('ala','people','OU','persoon',null,null,'OU',null,'{"id":"OU","naam":"Olga","rollen":[{"rol":"ouder"}]}'),
  ('ala','players','K1','kind','T1','K1',null,null,'{"id":"K1","teamId":"T1","ouders":["OU"]}'),
  ('alb','club','club','club',null,null,null,null,'{"naam":"Testclub B"}'),
  ('alb','teams','T1','club','T1',null,null,null,'{"id":"T1","cat":"O13"}'),
  ('alb','people','BHB','persoon',null,null,'BHB',null,'{"id":"BHB","naam":"Bas","rollen":[{"rol":"beheerder"}]}');

create temp table poging (nr serial, wie text, uid text, test text, verwacht text, sql text);
grant all on poging to authenticated, anon;
insert into poging (wie, uid, test, verwacht, sql) values
  ('Beheerder A', 'f1', 'link zetten voor eigen team', 'mag', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com/ical-team?token=geheim-a')$q$),
  ('Beheerder A', 'f1', 'webcal-link wordt https', 'mag', $q$select public.agenda_link_zetten('T2', 'webcal://data.sportlink.com/ical-team?token=geheim-a2')$q$),
  ('Beheerder A', 'f1', 'ander adres dan Sportlink', 'weigert', $q$select public.agenda_link_zetten('T1', 'https://voorbeeld.test/agenda.ics')$q$),
  ('Beheerder A', 'f1', 'adres dat alleen zo begint', 'weigert', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com.voorbeeld.test/x')$q$),
  ('Beheerder A', 'f1', 'team dat niet bestaat', 'weigert', $q$select public.agenda_link_zetten('T9', 'https://data.sportlink.com/ical-team?token=x')$q$),
  ('Beheerder A', 'f1', 'de link teruglezen (tabel)', 'weigert', $q$select url from public.agenda_link$q$),
  ('Beheerder A', 'f1', 'stand zien', 'mag', $q$select * from public.agenda_stand()$q$),
  ('Trainer T1', 'f2', 'link zetten', 'weigert', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com/ical-team?token=trainer')$q$),
  ('Trainer T1', 'f2', 'link weghalen', 'weigert', $q$select public.agenda_link_weg('T1')$q$),
  ('Trainer T1', 'f2', 'de link teruglezen (tabel)', 'weigert', $q$select url from public.agenda_link$q$),
  ('Trainer T1', 'f2', 'stand van het eigen team zien', 'mag', $q$select * from public.agenda_stand() where team_id = 'T1'$q$),
  ('Trainer T1', 'f2', 'stand van een ander team zien', 'weigert', $q$select * from public.agenda_stand() where team_id = 'T2'$q$),
  ('Ouder', 'f3', 'link zetten', 'weigert', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com/ical-team?token=ouder')$q$),
  ('Ouder', 'f3', 'stand zien', 'weigert', $q$select * from public.agenda_stand()$q$),
  ('Ouder', 'f3', 'link wijzigen in de tabel', 'weigert', $q$update public.agenda_link set url = 'https://data.sportlink.com/x'$q$),
  ('Beheerder club B', 'f4', 'link zetten voor T1 (bestaat ook in club B)', 'mag', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com/ical-team?token=geheim-b')$q$),
  ('Beheerder club B', 'f4', 'stand van club A zien', 'weigert', $q$select * from public.agenda_stand() where team_id = 'T2'$q$),
  ('Beheerder club B', 'f4', 'link van club A weghalen (T2 bestaat niet in B)', 'mag', $q$select public.agenda_link_weg('T2')$q$),
  ('Beheerder club B', 'f4', 'link teruglezen of wissen (tabel)', 'weigert', $q$delete from public.agenda_link$q$),
  ('Niet ingelogd', '', 'stand zien', 'weigert', $q$select * from public.agenda_stand()$q$),
  ('Niet ingelogd', '', 'link zetten', 'weigert', $q$select public.agenda_link_zetten('T1', 'https://data.sportlink.com/ical-team?token=anon')$q$);

do $$
declare t record; n int;
begin
  for t in select * from poging order by nr loop
    begin
      if t.uid = '' then
        perform set_config('request.jwt.claims', json_build_object('role', 'anon')::text, true);
        execute 'set local role anon';
      else
        perform set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000' || t.uid, 'role', 'authenticated')::text, true);
        execute 'set local role authenticated';
      end if;
      execute t.sql; get diagnostics n = row_count;
      execute 'reset role';
      insert into uitkomst values (t.wie, t.test, t.verwacht, case when n > 0 then 'mag' else 'weigert' end, '');
    exception when others then
      execute 'reset role';
      insert into uitkomst values (t.wie, t.test, t.verwacht, 'weigert', sqlerrm);
    end;
  end loop;
end $$;
-- Eindstand (als database-eigenaar): de links van club A staan er nog, onveranderd door club B; webcal is https geworden
insert into uitkomst select 'Eindstand', 'link T1 van club A onveranderd', 'mag',
  case when (select url from public.agenda_link where club_id = 'ala' and team_id = 'T1') = 'https://data.sportlink.com/ical-team?token=geheim-a' then 'mag' else 'weigert' end, '';
insert into uitkomst select 'Eindstand', 'link T2 van club A staat er nog (als https)', 'mag',
  case when (select url from public.agenda_link where club_id = 'ala' and team_id = 'T2') = 'https://data.sportlink.com/ical-team?token=geheim-a2' then 'mag' else 'weigert' end, '';
insert into uitkomst select 'Eindstand', 'club B heeft een eigen link', 'mag',
  case when exists (select 1 from public.agenda_link where club_id = 'alb' and team_id = 'T1') then 'mag' else 'weigert' end, '';
insert into uitkomst select 'Eindstand', 'de stand heeft geen kolom met de link', 'mag',
  case when not exists (select 1 from pg_proc p where p.proname = 'agenda_stand' and 'url' = any(coalesce(p.proargnames, '{}'))) then 'mag' else 'weigert' end, '';

select wie, test || case when fout <> '' and uitkomst <> verwacht then ' — ' || fout else '' end, verwacht, uitkomst, uitkomst = verwacht from uitkomst;
rollback;
