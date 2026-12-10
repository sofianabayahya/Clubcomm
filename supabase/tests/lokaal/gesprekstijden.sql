-- ClubComm — Besluit NNN: gesprekstijden (ontwGesprek) en verwijderen door ouders.
-- Een ouder ziet alleen de vrije tijden en de tijd van zijn eigen kind, kiest of geeft alleen een tijd voor zijn eigen kind,
-- en maakt of verwijdert geen tijden. De staf mag alles. Gevonden 03-12: met scope 'team' kon elke ouder van het team alle
-- tijden lezen (welk kind welke tijd) en wijzigen, en via de database rijen van het team verwijderen.
-- Alleen lokaal (rechtentest-lokaal.sh); alles in één transactie die wordt teruggedraaid.
begin;
create temp table uitkomst (wie text, test text, verwacht text, uitkomst text, fout text);
insert into auth.users (id, email, aud, role) values
  ('00000000-0000-0000-0000-0000000000c1','gt-tr@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c2','gt-ouder1@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c3','gt-ouder2@t.nl','authenticated','authenticated');
insert into public.lid (auth_uid, club_id, persoon_id) values
  ('00000000-0000-0000-0000-0000000000c1','gt','TR'),('00000000-0000-0000-0000-0000000000c2','gt','P1'),('00000000-0000-0000-0000-0000000000c3','gt','P2');
-- De scope van de tijden zoals de app ze opslaat: 'gesprekslot' met migratie 037, anders 'team' (zo blijft de test ook zonder 037 bruikbaar)
create temp table s as select case when exists (select 1 from pg_proc where proname = 'cc_mag' and prosrc like '%gesprekslot%') then 'gesprekslot' else 'team' end as scope;
insert into public.rij (club_id,soort,id,scope,team_id,speler_id,persoon_id,act_id,data) values
  ('gt','club','club','club',null,null,null,null,'{"naam":"Testclub"}'),('gt','teams','T1','club','T1',null,null,null,'{"id":"T1"}'),
  ('gt','people','TR','persoon',null,null,'TR',null,'{"id":"TR","rollen":[{"rol":"trainer","teamId":"T1"}]}'),
  ('gt','people','P1','persoon',null,null,'P1',null,'{"id":"P1","rollen":[{"rol":"ouder"}]}'),
  ('gt','people','P2','persoon',null,null,'P2',null,'{"id":"P2","rollen":[{"rol":"ouder"}]}'),
  ('gt','players','K1','kind','T1','K1',null,null,'{"id":"K1","teamId":"T1","ouders":["P1"]}'),
  ('gt','players','K2','kind','T1','K2',null,null,'{"id":"K2","teamId":"T1","ouders":["P2"]}'),
  ('gt','acts','W1','team','T1',null,null,'W1','{"id":"W1","teamId":"T1","soort":"wedstrijd","datum":"2026-12-12","tijd":"10:00"}'),
  ('gt','taken','TK1','team','T1',null,null,'W1','{"id":"TK1","actId":"W1","soort":"Vlagger","personId":"P2"}'),
  ('gt','vervoerAanbod','W1|P1','team','T1',null,'P1','W1','{"personId":"P1","plekken":3}');
insert into public.rij (club_id,soort,id,scope,team_id,speler_id,persoon_id,act_id,data)
  select 'gt','ontwGesprek',x.id,(select scope from s),'T1',x.sp,null,null,jsonb_build_object('id',x.id,'teamId','T1','datum','2026-12-15','tijd',x.t,'spelerId',x.sp)
  from (values ('G1','16:00',null),('G2','16:15','K2'),('G3','16:30',null)) as x(id,t,sp);

create temp table poging (wie text, uid text, test text, verwacht text, sql text);
insert into poging values
  ('Ouder P1','c2','ziet vrije tijden','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Ouder P1','c2','ziet de tijd van een ander kind','weigert', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Ouder P1','c2','kiest een vrije tijd voor eigen kind (upsert)','mag',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select club_id,soort,id,scope,team_id,'K1', data || '{"spelerId":"K1"}' from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'
      on conflict (club_id,soort,id) do update set speler_id=excluded.speler_id, data=excluded.data$q$),
  ('Ouder P1','c2','geeft de eigen tijd weer vrij','mag',
   $q$update public.rij set speler_id=null, data = data || '{"spelerId":null}' where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Ouder P1','c2','maakt de tijd van een ander kind vrij','weigert',
   $q$update public.rij set speler_id=null, data = data || '{"spelerId":null}' where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Ouder P1','c2','zet een ander kind op een vrije tijd','weigert',
   $q$update public.rij set speler_id='K2', data = data || '{"spelerId":"K2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','verschuift datum of tijd van een vrije tijd','weigert',
   $q$update public.rij set data = data || '{"tijd":"20:00"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','maakt zelf een nieuwe tijd','weigert',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select 'gt','ontwGesprek','G9',(select scope from s),'T1','K1','{"id":"G9","teamId":"T1","spelerId":"K1"}'$q$),
  ('Ouder P1','c2','verwijdert een vrije tijd','weigert', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','verwijdert een wedstrijd van het team','weigert', $q$delete from public.rij where club_id='gt' and soort='acts' and id='W1'$q$),
  ('Ouder P1','c2','verwijdert een taak van een andere ouder','weigert', $q$delete from public.rij where club_id='gt' and soort='taken' and id='TK1'$q$),
  ('Ouder P1','c2','trekt het eigen rit-aanbod in (vervoer, blijft mogen)','mag', $q$delete from public.rij where club_id='gt' and soort='vervoerAanbod' and id='W1|P1'$q$),
  ('Trainer','c1','ziet alle tijden','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Trainer','c1','maakt een tijd','mag',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,data) select 'gt','ontwGesprek','G8',(select scope from s),'T1','{"id":"G8","teamId":"T1","spelerId":null}'$q$),
  ('Trainer','c1','koppelt een kind aan een tijd','mag',
   $q$update public.rij set speler_id='K1', data = data || '{"spelerId":"K1"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','verwijdert een vrije tijd','mag', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$);

grant select on s to authenticated;
do $$
declare t record; n int;
begin
  for t in select * from poging loop
    begin
      perform set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000' || t.uid, 'role', 'authenticated')::text, true);
      execute 'set local role authenticated';
      execute t.sql; get diagnostics n = row_count;
      execute 'reset role';
      insert into uitkomst values (t.wie, t.test, t.verwacht, case when n > 0 then 'mag' else 'weigert' end, '');
    exception when others then
      execute 'reset role';
      insert into uitkomst values (t.wie, t.test, t.verwacht, 'weigert', sqlerrm);
    end;
  end loop;
end $$;

select wie, test || case when fout <> '' and uitkomst <> verwacht then ' — ' || fout else '' end, verwacht, uitkomst, uitkomst = verwacht from uitkomst;
rollback;
