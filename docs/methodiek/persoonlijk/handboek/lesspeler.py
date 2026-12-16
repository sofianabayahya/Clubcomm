# Voorstel Spoor 1 — lesspeler (prototype) voor themalessen met stopmomenten, gemaakt uit het methodiekregister.
# De video staat NIET in het bestand: kies een bestand op je eigen apparaat of geef een link (mp4/webm, bijv. op eigen opslag).
# Gebruik: python3 lesspeler.py  -> lesspeler.html
import json, re
from bouw import REG, V, HIER

def sec(t):
    m = re.match(r'(\d+):(\d+(?:\.\d+)?)', t.strip())
    return int(m.group(1)) * 60 + float(m.group(2))

def naam(c):
    return V[c]['naam'] if c in V else {'H1': 'Aannemen en meenemen (hoofdvaardigheid)'}.get(c, '')

lessen = []
for f in REG['filmkaarten']:
    mom = [dict(van=sec(m[0]), tot=sec(m[1]), team=m[3], code=m[4], naam=naam(m[4]), tekst=m[5], zeker=m[6], door=m[7]) for m in f['momenten']]
    for l in f['lessen']:
        a, b = [sec(x) for x in l['clip'].split('–')]
        stops = []
        for s in l.get('stops', []):
            t, vraag = s.split(' ', 1)
            stops.append(dict(t=sec(t), vraag=vraag))
        lessen.append(dict(film=f['id'], wedstrijd=f'{f["wedstrijd"]} ({f["wedstrijdklok"]})', titel=l['titel'], van=a, tot=b, vraag=l['vraag'],
                           codes=[dict(code=c, naam=naam(c)) for c in l['codes']], stops=stops,
                           trainer=sorted([m for m in mom if m['tot'] > a and m['van'] < b], key=lambda m: m['van'])))
data = dict(lessen=lessen, kijkpunten=REG['themalessen'][0]['kijkpunten'], regel=REG['filmregel']['regel'])

HTML = r'''<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lesspeler — Leerlijn Sofian</title>
<style>
@font-face{font-family:K;src:url('fonts/BarlowCondensed-800-normal.woff2') format('woff2');font-weight:800}
@font-face{font-family:T;src:url('fonts/Barlow-400-normal.woff2') format('woff2');font-weight:400}
@font-face{font-family:T;src:url('fonts/Barlow-600-normal.woff2') format('woff2');font-weight:600 700}
:root{--o:#ff6600;--bg:#1d1f23;--p:#2a2d33;--p2:#353941;--t:#f2f2f2;--z:#b9bec5}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--t);font:16px/1.45 T,system-ui,sans-serif}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding:12px 16px;border-bottom:3px solid var(--o)}
h1,h2,h3{font-family:K,sans-serif;text-transform:uppercase;margin:0;line-height:1}h1{font-size:28px}h2{font-size:26px}h3{font-size:18px;color:var(--z)}
.rol{display:flex;border:2px solid var(--o);border-radius:22px;overflow:hidden}.rol button{background:none;border:0;color:var(--t);min-height:44px;padding:0 16px;font:600 15px T}
.rol button[aria-pressed=true]{background:var(--o)}
main{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(300px,1fr);gap:16px;padding:16px}
@media(max-width:900px){main{grid-template-columns:1fr}main>section.vak{position:sticky;top:0;z-index:2}}
.vak{background:var(--p);border-radius:8px;padding:14px}
video{width:100%;background:#000;border-radius:6px;display:block;aspect-ratio:16/9}
.bron{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}.bron input[type=url]{flex:1;min-width:200px;min-height:44px;border-radius:6px;border:1px solid #555;background:#111;color:var(--t);padding:0 10px;font:16px T}
button.k,label.k{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 14px;border-radius:6px;border:0;background:var(--p2);color:var(--t);font:600 15px T;cursor:pointer}
button.k.hoofd{background:var(--o)}button.k:disabled{opacity:.4}
.bediening{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}.tijd{font:800 20px K;color:var(--o);margin-left:auto}
.lessen{display:grid;gap:8px;margin-top:10px}.lessen button{text-align:left;min-height:56px;padding:10px 12px;border-radius:6px;border:2px solid transparent;background:var(--p2);color:var(--t);font:600 16px T;cursor:pointer}
.lessen button[aria-current=true]{border-color:var(--o)}.lessen small{display:block;color:var(--z);font-weight:400;font-size:14px}
.vraag{font-size:20px;font-weight:600;margin:10px 0}.stap{color:var(--o);font:800 16px K;letter-spacing:.06em}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.chips span{background:var(--p2);padding:6px 10px;border-radius:14px;font-size:14px}.chips b{color:var(--o)}
.trainer{border-top:1px solid #444;margin-top:12px;padding-top:10px}.trainer li{margin-bottom:8px}.trainer .z{font-size:13px;color:var(--z)}
.melding{color:var(--z);font-size:14px}[hidden]{display:none!important}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head><body>
<header><div><h1>Lesspeler</h1><span class="melding">Leerlijn Sofian · prototype · concept</span></div>
<div class="rol" role="group" aria-label="Weergave"><button id="rSpeler" aria-pressed="true">Spelers</button><button id="rTrainer" aria-pressed="false">Trainer</button></div></header>
<main>
<section class="vak">
<video id="v" playsinline preload="auto"></video>
<div class="bron"><label class="k" for="bestand">Kies video op dit apparaat</label><input id="bestand" type="file" accept="video/*" hidden>
<input id="link" type="url" placeholder="of plak een link naar de video (mp4)" aria-label="Link naar de video"><button class="k" id="laad">Laden</button></div>
<p class="melding" id="bronmelding">Nog geen video gekozen. De video blijft op je eigen apparaat of komt van je eigen opslag; er wordt niets geüpload.</p>
<div class="bediening">
<button class="k" id="terug" aria-label="Eén beeld terug">◀︎ beeld</button><button class="k" id="vooruit" aria-label="Eén beeld vooruit">beeld ▶︎</button>
<button class="k" id="traag">Herhaal vertraagd</button><button class="k" id="speel">Afspelen</button><span class="tijd" id="tijd">0:00.0</span></div>
</section>
<aside class="vak">
<h2 id="lestitel">Kies een les</h2><div class="melding" id="wedstrijd"></div>
<div class="lessen" id="lessen"></div>
<div id="paneel" hidden>
<p class="stap" id="stap"></p><p class="vraag" id="vraag"></p>
<div class="bediening"><button class="k hoofd" id="verder">Speel verder</button><button class="k" id="opnieuw">Les opnieuw</button></div>
<div id="slot" hidden><h3>Welke kaarten horen hierbij?</h3><div class="chips" id="codes"></div></div>
<div class="trainer" id="trainer" hidden><h3>Trainer · wat er te zien is</h3><ul id="tlijst"></ul><p class="melding" id="regel"></p></div>
<div class="trainer" id="kijk"><h3>Kijk naar</h3><div class="chips" id="kijkpunten"></div></div>
</div>
</aside></main>
<script>
const D = __DATA__;
const v = document.getElementById('v'), $ = id => document.getElementById(id);
let les = null, stopIdx = 0, trainer = false, wacht = null;
const fmt = t => Math.floor(t/60) + ':' + (t%60).toFixed(1).padStart(4,'0');
function zetBron(url, naam){ v.src = url; v.load(); $('bronmelding').textContent = 'Video: ' + naam; }
$('bestand').onchange = e => { const f = e.target.files[0]; if (f) zetBron(URL.createObjectURL(f), f.name); };
$('laad').onclick = () => { const u = $('link').value.trim(); if (u) zetBron(u, u); };
function rol(t){ trainer = t; $('rSpeler').setAttribute('aria-pressed', !t); $('rTrainer').setAttribute('aria-pressed', t); toonTrainer(); }
$('rSpeler').onclick = () => rol(false); $('rTrainer').onclick = () => rol(true);
D.kijkpunten.forEach(([a,b]) => { const s = document.createElement('span'); s.innerHTML = '<b>' + a + '</b> ' + b; $('kijkpunten').append(s); });
$('regel').textContent = 'Regel: ' + D.regel;
D.lessen.forEach((l, i) => { const b = document.createElement('button'); b.innerHTML = l.titel + '<small>clip ' + fmt(l.van) + '–' + fmt(l.tot) + ' · ' + l.stops.length + ' stopmomenten</small>'; b.onclick = () => start(i); $('lessen').append(b); });
function start(i){
  les = D.lessen[i]; stopIdx = 0;
  [...$('lessen').children].forEach((b, j) => b.setAttribute('aria-current', j === i));
  $('lestitel').textContent = les.titel; $('wedstrijd').textContent = les.wedstrijd;
  $('paneel').hidden = false; $('slot').hidden = true;
  $('codes').innerHTML = les.codes.map(c => '<span><b>' + c.code + '</b> ' + c.naam + '</span>').join('');
  toonTrainer();
  if (!v.src){ $('stap').textContent = 'Eerst een video kiezen'; $('vraag').textContent = 'Kies hierboven de video van ' + les.wedstrijd + '.'; return; }
  $('stap').textContent = 'Kijk eerst zonder uitleg'; $('vraag').textContent = 'Wat valt je op?';
  v.currentTime = les.van; v.playbackRate = 1; v.play();
}
function toonTrainer(){
  $('trainer').hidden = !trainer || !les;
  if (!les) return;
  $('tlijst').innerHTML = les.trainer.map(m => '<li><b>' + fmt(m.van) + ' ' + m.code + '</b> ' + (m.naam ? m.naam + ' — ' : '') + m.tekst + '<div class="z">' + m.team + ' · ' + m.zeker + ' · gezien door ' + m.door + '</div></li>').join('');
}
function bewaak(){
  if (les && !v.paused){
    const t = v.currentTime;
    if (stopIdx < les.stops.length && t >= les.stops[stopIdx].t){ v.pause(); v.currentTime = les.stops[stopIdx].t;
      $('stap').textContent = 'Stop ' + (stopIdx+1) + ' van ' + les.stops.length + ' · ' + fmt(les.stops[stopIdx].t);
      $('vraag').textContent = les.stops[stopIdx].vraag; stopIdx++; }
    else if (stopIdx >= les.stops.length && t >= les.tot){ v.pause(); $('stap').textContent = 'Einde van de clip';
      $('vraag').textContent = les.vraag; $('slot').hidden = false; }
  }
  $('tijd').textContent = fmt(v.currentTime || 0);
  requestAnimationFrame(bewaak);
}
requestAnimationFrame(bewaak);
$('verder').onclick = () => { if (les && v.src){ v.playbackRate = 1; v.play(); } };
$('opnieuw').onclick = () => { if (les) start(D.lessen.indexOf(les)); };
$('speel').onclick = () => v.paused ? v.play() : v.pause();
const stap = d => { v.pause(); v.currentTime = Math.max(0, v.currentTime + d); };
$('terug').onclick = () => stap(-1/25); $('vooruit').onclick = () => stap(1/25);
$('traag').onclick = () => { const t = v.currentTime; v.currentTime = Math.max(les ? les.van : 0, t - 3); v.playbackRate = 0.5; v.play();
  setTimeout(() => { v.pause(); v.playbackRate = 1; v.currentTime = t; }, 6000); };
document.addEventListener('keydown', e => { if (e.target.tagName === 'INPUT') return;
  if (e.key === ' '){ e.preventDefault(); $('verder').click(); } if (e.key === ',') stap(-1/25); if (e.key === '.') stap(1/25); });
</script></body></html>'''
(HIER / 'lesspeler.html').write_text(HTML.replace('__DATA__', json.dumps(data, ensure_ascii=False)))
print('lesspeler.html:', len(lessen), 'lessen,', sum(len(l['stops']) for l in lessen), 'stopmomenten')
