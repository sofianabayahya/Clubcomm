-- DCG O13 talententeam (O12-1, in de competitie DCG Rksv O13-8): twee wedstrijden uit het programma van voetbal.nl,
-- door de gebruiker geplakt op 10-12-2026. Beide thuis (DCG staat voorop), Sportpark Ookmeer.
-- Verzamelen 60 minuten voor de aftrap (clubregel vanaf O13, Besluit 110). Einde = aftrap + 2 x 30 + 15.
-- Uitgevoerd 10-12-2026 ~21:57 (NL) na akkoord van de gebruiker: 2 rijen toegevoegd.
-- Nieuwe rijen; bestaat de rij al, dan verandert er niets (on conflict do nothing). De afgelaste wedstrijd van 28-11 blijft staan.
insert into rij (club_id, soort, id, scope, team_id, act_id, data)
select 'dcg', 'acts', w.id, 'team', 'O12-1', w.id, jsonb_build_object(
  'id', w.id, 'teamId', 'O12-1', 'soort', 'wedstrijd', 'datum', w.datum, 'tijd', w.tijd, 'eind', w.eind, 'thuis', true,
  'tegen', w.tegen, 'veld', '', 'adres', 'Sportpark Ookmeer, Herman Bonpad 7, 1067 SN Amsterdam', 'verzamel', w.verzamel,
  'tenue', 'Thuistenue', 'begeleiderId', 'p1790340767432', 'uitslag', null, 'afgelast', false)
from (values
  ('w-o12-20261212', '2026-12-12', '14:00', '15:15', 'VVA/Spartaan O13-3',     '13:00'),
  ('w-o12-20261219', '2026-12-19', '12:00', '13:15', 'Buitenveldert sc. O13-2', '11:00')
) as w(id, datum, tijd, eind, tegen, verzamel)
on conflict (club_id, soort, id) do nothing
returning id, data->>'datum' as datum, data->>'tijd' as tijd, data->>'tegen' as tegen;
