-- ClubComm — Besluit 186: ontvangers kunnen een bericht lezen, beantwoorden en archiveren (via public.bericht_bij),
-- maar niet de tekst, ontvangers of andermans gelezen/archief wijzigen. Gevonden 03-12: vóór migratie 036 weigerde de
-- database alle vier de handelingen van een ouder. Alleen lokaal (rechtentest-lokaal.sh); alles wordt teruggedraaid.
begin;
create temp table uitkomst (wie text, test text, verwacht text, uitkomst text, fout text);
insert into auth.users (id, email, aud, role) values
  ('00000000-0000-0000-0000-0000000000f1','bb-tr@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000f2','bb-ouder1@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000f3','bb-ouder2@t.nl','authenticated','authenticated');
insert into public.lid (auth_uid, club_id, persoon_id) values
  ('00000000-0000-0000-0000-0000000000f1','bb','TR'),('00000000-0000-0000-0000-0000000000f2','bb','P1'),('00000000-0000-0000-0000-0000000000f3','bb','P2');
insert into public.rij (club_id,soort,id,scope,team_id,speler_id,persoon_id,act_id,data) values
  ('bb','club','club','club',null,null,null,null,'{"naam":"Testclub"}'),('bb','teams','T1','club','T1',null,null,null,'{"id":"T1"}'),
  ('bb','people','TR','persoon',null,null,'TR',null,'{"id":"TR","rollen":[{"rol":"trainer","teamId":"T1"}]}'),
  ('bb','people','P1','persoon',null,null,'P1',null,'{"id":"P1","rollen":[{"rol":"ouder"}]}'),
  ('bb','people','P2','persoon',null,null,'P2',null,'{"id":"P2","rollen":[{"rol":"ouder"}]}'),
  ('bb','msgs','M1','bericht',null,null,null,null,'{"id":"M1","van":"TR","onderwerp":"Kies een tijd","ontvangers":["P1","P2"],"gelezen":[],"antw":[]}'),
  ('bb','msgs','M2','bericht',null,null,null,null,'{"id":"M2","van":"TR","onderwerp":"Alleen P2","ontvangers":["P2"],"gelezen":[],"antw":[]}');

create temp table poging (wie text, uid text, test text, verwacht text, sql text);
insert into poging values
  ('Ouder P1','f2','bericht lezen (bericht_bij)','mag', $q$select public.bericht_bij('M1', true, '[]'::jsonb, null)$q$),
  ('Ouder P1','f2','bericht archiveren (bericht_bij)','mag', $q$select public.bericht_bij('M1', false, '[]'::jsonb, true)$q$),
  ('Ouder P1','f2','antwoorden (bericht_bij)','mag', $q$select public.bericht_bij('M1', false, '[{"van":"P1","tekst":"Dank je","tijd":"2026-12-03T21:00:00Z"}]'::jsonb, null)$q$),
  ('Ouder P2','f3','bericht archiveren (bericht_bij)','mag', $q$select public.bericht_bij('M1', false, '[]'::jsonb, true)$q$),
  ('Ouder P2','f3','bericht terughalen uit archief (bericht_bij)','mag', $q$select public.bericht_bij('M1', false, '[]'::jsonb, false)$q$),
  ('Ouder P1','f2','tekst van het bericht wijzigen (upsert)','weigert',
   $q$insert into public.rij (club_id,soort,id,scope,data) select club_id,soort,id,scope, data || '{"onderwerp":"Anders"}' from public.rij where club_id='bb' and soort='msgs' and id='M1'
      on conflict (club_id,soort,id) do update set data=excluded.data$q$),
  ('Ouder P1','f2','archief van een ander wijzigen (upsert)','weigert',
   $q$update public.rij set data = data || '{"archief":["P2"]}' where club_id='bb' and soort='msgs' and id='M1'$q$),
  ('Ouder P1','f2','ontvanger toevoegen (upsert)','weigert',
   $q$update public.rij set data = jsonb_set(data,'{ontvangers}','["P1","P2","X"]') where club_id='bb' and soort='msgs' and id='M1'$q$),
  ('Ouder P1','f2','bericht aan een ander lezen of archiveren','weigert', $q$select public.bericht_bij('M2', true, '[]'::jsonb, true)$q$);

do $$
declare t record; n int; d jsonb;
begin
  for t in select * from poging loop
    begin
      perform set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000' || t.uid, 'role', 'authenticated')::text, true);
      execute 'set local role authenticated';
      if t.sql like 'select public.bericht_bij%' then
        -- bericht_bij geeft niets terug: kijk of het bericht echt veranderde
        execute 'reset role'; select data into d from public.rij where club_id='bb' and soort='msgs' and id = substring(t.sql from '''(M[0-9])''');
        execute 'set local role authenticated'; execute t.sql; execute 'reset role';
        insert into uitkomst values (t.wie, t.test, t.verwacht, case when (select data from public.rij where club_id='bb' and soort='msgs' and id = substring(t.sql from '''(M[0-9])''')) <> d then 'mag' else 'weigert' end, '');
      else
        execute t.sql; get diagnostics n = row_count; execute 'reset role';
        insert into uitkomst values (t.wie, t.test, t.verwacht, case when n > 0 then 'mag' else 'weigert' end, '');
      end if;
    exception when others then
      execute 'reset role';
      insert into uitkomst values (t.wie, t.test, t.verwacht, 'weigert', sqlerrm);
    end;
  end loop;
end $$;

select wie, test || case when fout <> '' and uitkomst <> verwacht then ' — ' || fout else '' end, verwacht, uitkomst, uitkomst = verwacht from uitkomst;
rollback;
