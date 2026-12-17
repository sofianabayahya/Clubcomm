# Voorstel Spoor 1 — bewegende magneten (mp4) uit een *-magneten.json. Gebruik: python3 magneet_video.py <json> <uitmap>
import sys, json, math, subprocess, pathlib
JS, UIT = sys.argv[1], pathlib.Path(sys.argv[2]); UIT.mkdir(parents=True, exist_ok=True)
sys.argv = [sys.argv[0], JS]
import magneten as M
D = M.D; B = D['borden']; n = len(B)
HOLD, MOVE, FPS = 6.0, 2.6, 25

def staat(b):
    return {**D['basis']['eigen'], **b['eigen']}, {**D['basis']['tegen'], **b['tegen']}

def eindstaat(b):  # laatste bord: loop/dribbel-pijlen uitvoeren
    eig, teg = staat(b); eig, teg = dict(eig), dict(teg)
    for soort, a, z in b['pijlen']:
        if soort == 'pass': continue
        for d in (eig, teg):
            k = min(d, key=lambda k: math.dist(d[k], a))
            if math.dist(d[k], a) < 4: d[k] = z
    return eig, teg

def balpad(b, eind):
    pts = [staat(b)[0][b['bal']]]
    for soort, a, z in b['pijlen']:
        if soort in ('pass', 'dribbel') and math.dist(a, pts[-1]) < 6: pts += [a, z]
    pts.append(eind)
    return pts

def langs(pts, f):
    seg = [math.dist(pts[i], pts[i+1]) for i in range(len(pts) - 1)]; tot = sum(seg) or 1; d = f * tot
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            u = 0 if s == 0 else min(1, d / s); return [pts[i][j] + (pts[i+1][j] - pts[i][j]) * u for j in (0, 1)]
        d -= s

ease = lambda u: u * u * (3 - 2 * u)
mix = lambda a, z, u: [a[0] + (z[0] - a[0]) * u, a[1] + (z[1] - a[1]) * u]
frames = []  # (html, duur)
for i, b in enumerate(B):
    frames.append((M.dia(i, b, n), HOLD))
    e0, t0 = staat(b)
    if i + 1 < n: e1, t1 = staat(B[i+1]); bal_eind = e1[B[i+1]['bal']]
    else: e1, t1 = eindstaat(b); bal_eind = None
    pad = balpad(b, bal_eind or e1[b['bal']])
    if bal_eind is None:  # bal volgt de dribbel van de balhouder
        pad = balpad(b, e1[b['bal']])
    k = int(MOVE * FPS)
    for f in range(1, k + 1):
        u = ease(f / k)
        bb = dict(b, eigen={x: mix(e0[x], e1[x], u) for x in e0}, tegen={x: mix(t0[x], t1[x], u) for x in t0}, pijlen=[], schaduw=[], ruimte=[], ringen=[], balpos=langs(pad, f / k))
        frames.append((M.dia(i, bb, n), 1 / FPS))
frames.append((frames[-1][0], 2.5))
for p in UIT.glob('f*.png'): p.unlink()
(UIT / 'frames.json').write_text(json.dumps([h for h, _ in frames]))
(UIT / 'r.js').write_text('''const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const dir = process.argv[2]; const F = JSON.parse(fs.readFileSync(path.join(dir, 'frames.json')));
 const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 });
 fs.writeFileSync(path.join(dir, 'shell.html'), '<!doctype html><html><head><meta charset="utf-8"><style>' + fs.readFileSync(path.join(dir, 'css.txt'), 'utf8') + '</style></head><body id="b"></body></html>');
 await p.goto('file://' + path.join(dir, 'shell.html'));
 await p.evaluate(() => document.fonts.ready);
 for (let i = 0; i < F.length; i++) { await p.evaluate(h => { document.getElementById('b').innerHTML = h; }, F[i]);
  if (i === 0) { await p.evaluate(async () => { await Promise.all([...document.fonts].map(f => f.load().catch(() => 0))); await document.fonts.ready; }); }
  await p.locator('.dia').screenshot({ path: path.join(dir, 'f' + String(i).padStart(5, '0') + '.png') }); }
 await b.close(); })();''')
(UIT / 'css.txt').write_text(M.CSS.replace("url('fonts/", "url('" + (M.HIER / 'fonts').resolve().as_uri() + "/") + 'html,body{background:#23262b}.dia{margin:0}')
subprocess.run(['node', str(UIT / 'r.js'), str(UIT), str(M.HIER.resolve())], check=True)
(UIT / 'lijst.txt').write_text(''.join(f"file 'f{i:05d}.png'\nduration {d}\n" for i, (_, d) in enumerate(frames)) + f"file 'f{len(frames)-1:05d}.png'\n")
uit = UIT / f'Magneten_{D["titel"].replace(" ", "_")}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(UIT / 'lijst.txt'), '-vf', 'fps=25,scale=1920:1080:flags=lanczos,format=yuv420p',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', str(uit)], check=True)
print('klaar:', uit, len(frames), 'beelden')
