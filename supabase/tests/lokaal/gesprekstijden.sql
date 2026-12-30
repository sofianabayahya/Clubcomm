-- ClubComm — Besluit NNN: gesprekstijden (ontwGesprek) en verwijderen door ouders.
-- Een ouder ziet alleen de vrije tijden en de tijd van zijn eigen kind, kiest of geeft alleen een tijd voor zijn eigen kind,
-- en maakt of verwijdert geen tijden. De staf mag alles. Gevonden 03-12: met scope 'team' kon elke ouder van het team alle
-- tijden lezen (welk kind welke tijd) en wijzigen, en via de database rijen van het team verwijderen.
-- Alleen lokaal (rechtentest-lokaal.sh); alles in één transactie die wordt teruggedraaid, en elke poging apart.
-- Verwacht: 'mag' (rij geraakt), 'niets' (0 rijen) of precies die SQLSTATE met die melding.
begin;
create temp table uitkomst (wie text, test text, verwacht text, uitkomst text, fout text, ok boolean);
insert into auth.users (id, email, aud, role) values
  ('00000000-0000-0000-0000-0000000000c1','gt-tr@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c2','gt-ouder1@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c3','gt-beheer@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c4','gt2-tr@t.nl','authenticated','authenticated'),
  ('00000000-0000-0000-0000-0000000000c5','gt2-ouder@t.nl','authenticated','authenticated');
insert into public.lid (auth_uid, club_id, persoon_id) values
  ('00000000-0000-0000-0000-0000000000c1','gt','TR'),('00000000-0000-0000-0000-0000000000c2','gt','P1'),('00000000-0000-0000-0000-0000000000c3','gt','B1'),
  ('00000000-0000-0000-0000-0000000000c4','gt2','TR2'),('00000000-0000-0000-0000-0000000000c5','gt2','P9');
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
  ('gt','vervoerAanbod','W1|P1','team','T1',null,'P1','W1','{"personId":"P1","plekken":3}'),
  ('gt','vervoerPlek','W1|K2','team','T1','K2',null,'W1','{"chauffeur":"P1","ouderMee":false}'),
  -- P1 heeft ook K3 in team T2; in team T3 heeft P1 geen kind; team TX bestaat niet als rij (dus niemand is er staf)
  ('gt','teams','T2','club','T2',null,null,null,'{"id":"T2"}'),('gt','teams','T3','club','T3',null,null,null,'{"id":"T3"}'),
  ('gt','players','K3','kind','T2','K3',null,null,'{"id":"K3","teamId":"T2","ouders":["P1"]}'),
  ('gt','people','B1','persoon',null,null,'B1',null,'{"id":"B1","rollen":[{"rol":"beheerder"}]}'),
  -- Tweede club
  ('gt2','club','club','club',null,null,null,null,'{"naam":"Andere club"}'),('gt2','teams','U1','club','U1',null,null,null,'{"id":"U1"}'),
  ('gt2','people','TR2','persoon',null,null,'TR2',null,'{"id":"TR2","rollen":[{"rol":"trainer","teamId":"U1"}]}'),
  ('gt2','people','P9','persoon',null,null,'P9',null,'{"id":"P9","rollen":[{"rol":"ouder"}]}'),
  ('gt2','players','K9','kind','U1','K9',null,null,'{"id":"K9","teamId":"U1","ouders":["P9"]}');
-- G4: tijd van K1. G5: oude koppeling van een kind dat nu in T2 speelt. G6: scheve oude rij (kolom leeg, data noemt K2).
insert into public.rij (club_id,soort,id,scope,team_id,speler_id,persoon_id,act_id,data)
  select 'gt','ontwGesprek',x.id,(select scope from s),x.team,x.sp,null,null,jsonb_build_object('id',x.id,'teamId',x.team,'datum','2026-12-15','tijd',x.t,'spelerId',x.dsp)
  from (values ('G1','T1','16:00',null,null),('G2','T1','16:15','K2','K2'),('G3','T1','16:30',null,null),('G4','T1','16:45','K1','K1'),
    ('G5','T1','17:00','K3','K3'),('G6','T1','17:15',null,'K2'),('G7','T3','17:30',null,null),('GX','TX','17:45',null,null)) as x(id,team,t,sp,dsp);

-- melding: stuk van de foutmelding dat erbij hoort, zodat een andere fout met dezelfde code niet meetelt
create temp table poging (wie text, uid text, test text, verwacht text, sql text, melding text default '');
insert into poging (wie, uid, test, verwacht, sql) values
  ('Ouder P1','c2','ziet vrije tijden','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Ouder P1','c2','ziet de tijd van een ander kind','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Ouder P1','c2','ziet de eigen tijd','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G4'$q$),
  ('Ouder P1','c2','ziet een scheve oude rij niet','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G6'$q$),
  ('Ouder P1','c2','ziet geen tijden van een ander team','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G7'$q$),
  ('Ouder P1','c2','kiest een vrije tijd voor eigen kind (upsert)','mag',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select club_id,soort,id,scope,team_id,'K1', data || '{"spelerId":"K1"}' from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'
      on conflict (club_id,soort,id) do update set speler_id=excluded.speler_id, data=excluded.data$q$),
  ('Ouder P1','c2','geeft de eigen tijd weer vrij','mag',
   $q$update public.rij set speler_id=null, data = data || '{"spelerId":null}' where club_id='gt' and soort='ontwGesprek' and id='G4'$q$),
  ('Ouder P1','c2','maakt de tijd van een ander kind vrij','niets',
   $q$update public.rij set speler_id=null, data = data || '{"spelerId":null}' where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Ouder P1','c2','neemt een bezette tijd over (upsert)','42501',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select 'gt','ontwGesprek','G2',(select scope from s),'T1','K1','{"id":"G2","teamId":"T1","spelerId":"K1"}'
      on conflict (club_id,soort,id) do update set speler_id=excluded.speler_id, data=excluded.data$q$),
  ('Ouder P1','c2','zet een ander kind op een vrije tijd','42501',
   $q$update public.rij set speler_id='K2', data = data || '{"spelerId":"K2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','zet eigen kind uit een ander team op de tijd','23514',
   $q$update public.rij set speler_id='K3', data = data || '{"spelerId":"K3"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','kolom eigen kind, data ander kind','23514',
   $q$update public.rij set speler_id='K1', data = data || '{"spelerId":"K2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','alleen data krijgt een kind','23514',
   $q$update public.rij set data = data || '{"spelerId":"K1"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','verschuift datum of tijd van een vrije tijd','P0001',
   $q$update public.rij set data = data || '{"tijd":"20:00"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','verplaatst een tijd naar het andere team','P0001',
   $q$update public.rij set team_id='T2', data = data || '{"teamId":"T2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','maakt zelf een nieuwe tijd','P0001',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select 'gt','ontwGesprek','G9',(select scope from s),'T1','K1','{"id":"G9","teamId":"T1","spelerId":"K1"}'$q$),
  ('Ouder P1','c2','geeft een tijd een nieuw id','23514',
   $q$update public.rij set id='G9', data = data || '{"id":"G9"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','maakt van een tijd een andere soort','23514',
   $q$update public.rij set soort='opgave' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','maakt van een taak een andere soort (om te verwijderen)','23514',
   $q$update public.rij set soort='opgave' where club_id='gt' and soort='taken' and id='TK1'$q$),
  ('Ouder P1','c2','verwijdert een vrije tijd','niets', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Ouder P1','c2','verwijdert de tijd van het eigen kind','niets', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G4'$q$),
  ('Ouder P1','c2','verwijdert een wedstrijd van het team','niets', $q$delete from public.rij where club_id='gt' and soort='acts' and id='W1'$q$),
  ('Ouder P1','c2','verwijdert een taak van een andere ouder','niets', $q$delete from public.rij where club_id='gt' and soort='taken' and id='TK1'$q$),
  ('Ouder P1','c2','trekt het eigen rit-aanbod in (vervoer, blijft mogen)','mag', $q$delete from public.rij where club_id='gt' and soort='vervoerAanbod' and id='W1|P1'$q$),
  ('Ouder P1','c2','haalt als chauffeur een plek weg (vervoer, blijft mogen)','mag', $q$delete from public.rij where club_id='gt' and soort='vervoerPlek' and id='W1|K2'$q$),
  ('Trainer','c1','ziet alle tijden','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Trainer','c1','maakt een tijd','mag',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,data) select 'gt','ontwGesprek','G8',(select scope from s),'T1','{"id":"G8","teamId":"T1","spelerId":null}'$q$),
  ('Trainer','c1','koppelt een kind aan een tijd','mag',
   $q$update public.rij set speler_id='K1', data = data || '{"spelerId":"K1"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','verwijdert een vrije tijd','mag', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Trainer','c1','slaat een oude koppeling na teamwissel weer op (upsert)','mag',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,speler_id,data) select club_id,soort,id,scope,team_id,speler_id, data || '{"herinnerd":"2026-12-10"}' from public.rij where club_id='gt' and soort='ontwGesprek' and id='G5'
      on conflict (club_id,soort,id) do update set data=excluded.data$q$),
  ('Trainer','c1','koppelt een kind uit een ander team','23514',
   $q$update public.rij set speler_id='K3', data = data || '{"spelerId":"K3"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','kolom en data noemen een ander kind','23514',
   $q$update public.rij set speler_id='K1', data = data || '{"spelerId":"K2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','team in data wijkt af','23514',
   $q$update public.rij set data = data || '{"teamId":"T2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','id in data wijkt af','23514',
   $q$update public.rij set data = data || '{"id":"G2"}' where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Trainer','c1','maakt een tijd met de oude scope team','23514',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,data) select 'gt','ontwGesprek','G8','team','T1','{"id":"G8","teamId":"T1","spelerId":null}'$q$),
  ('Trainer','c1','ziet geen tijden van een team zonder stafrol','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G7'$q$),
  -- Beheerder zonder rol als trainer of teamleider: telt via cc_staf_teams als staf van de teams die bestaan, niet daarbuiten
  ('Beheerder','c3','ziet een tijd (bestaand contract: staf van elk team)','mag', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Beheerder','c3','verwijdert een vrije tijd (bestaand contract)','mag', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G3'$q$),
  ('Beheerder','c3','ziet geen tijd van een onbekend team','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='GX'$q$),
  ('Beheerder','c3','verwijdert geen tijd van een onbekend team','niets', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='GX'$q$),
  ('Beheerder','c3','maakt geen tijd voor een onbekend team','P0001',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,data) select 'gt','ontwGesprek','G8',(select scope from s),'TX','{"id":"G8","teamId":"TX","spelerId":null}'$q$),
  ('Beheerder','c3','zet de scope van een tijd ruimer','23514',
   $q$update public.rij set scope='club' where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  -- Andere club
  ('Ouder andere club','c5','ziet geen vrije tijd','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Ouder andere club','c5','kiest geen tijd','niets',
   $q$update public.rij set speler_id='K9', data = data || '{"spelerId":"K9"}' where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Trainer andere club','c4','ziet geen tijd','niets', $q$select 1 from public.rij where club_id='gt' and soort='ontwGesprek' and id='G2'$q$),
  ('Trainer andere club','c4','verwijdert geen tijd','niets', $q$delete from public.rij where club_id='gt' and soort='ontwGesprek' and id='G1'$q$),
  ('Trainer andere club','c4','maakt geen tijd in deze club','P0001',
   $q$insert into public.rij (club_id,soort,id,scope,team_id,data) select 'gt','ontwGesprek','G8',(select scope from s),'T1','{"id":"G8","teamId":"T1","spelerId":null}'$q$);

update poging set melding = case
  when verwacht = '42501' then 'row-level security'
  when test like '%nieuwe tijd' or test like 'maakt geen tijd%' then 'Alleen staf maakt gesprekstijden'
  when test like 'verschuift%' then 'Je mag alleen spelerId wijzigen'
  when test like 'verplaatst%' then 'Alleen staf mag het team van een gesprekstijd wijzigen'
  when test like '%nieuw id' or test like '%andere soort%' then 'Soort en id wijzigen mag niet'
  when test like '%uit een ander team%' then 'hoort niet bij het team'
  when verwacht = '23514' then 'niet consistent'
  else '' end;

grant select on s to authenticated;
do $$
declare t record; n int; res text; fout text;
begin
  for t in select * from poging loop
    n := 0; fout := '';
    -- Elke poging in een eigen blok dat altijd wordt teruggedraaid, zodat de volgorde niet uitmaakt
    begin
      perform set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000' || t.uid, 'role', 'authenticated')::text, true);
      execute 'set local role authenticated';
      execute t.sql; get diagnostics n = row_count;
      raise exception using errcode = 'CC000', message = 'terugdraaien';
    exception when others then
      if sqlstate = 'CC000' then res := case when n > 0 then 'mag' else 'niets' end;
      else res := sqlstate; fout := sqlerrm; end if;
    end;
    insert into uitkomst values (t.wie, t.test, t.verwacht, res, fout,
      res = t.verwacht and (t.melding = '' or position(t.melding in fout) > 0));
  end loop;
end $$;

select wie, test || case when not ok and fout <> '' then ' — ' || fout else '' end, verwacht, uitkomst, ok from uitkomst;
rollback;
