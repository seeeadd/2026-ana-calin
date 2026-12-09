// Renders the caption and card layer (cards.json, round 2) to transparent PNGs, one per change, plus an ffmpeg concat list; then encodes out/cap.mov (alpha).
// Run from the repo root: node tools/film/videos/bfy-call/caprender.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), cp = require('child_process');
const H = __dirname, O = path.join(H, 'out'), D = path.join(O, 'cap'); fs.rmSync(D, { recursive: true, force: true }); fs.mkdirSync(D, { recursive: true });
const map = JSON.parse(fs.readFileSync(path.join(O, 'map.json'))), raw = JSON.parse(fs.readFileSync(path.join(O, 'caps_raw.json')));
const outT = r => { let acc = 0; for (const [a, b] of map.keep) { if (r < a) return acc / map.speed; if (r <= b) return (acc + r - a) / map.speed; acc += b - a } return acc / map.speed };
const caps = raw.map(ws => ({ w: ws.map(w => ({ x: w.x, t: outT(w.t), h: w.h, pk: w.pk })), t0: outT(ws[0].t), end: outT(ws[ws.length - 1].e) }));
caps.forEach((c, i) => { const nx = caps[i + 1]; c.t1 = nx ? (nx.t0 - c.end > 1.6 ? c.end + .6 : nx.t0 - .02) : c.end + .8 });
fs.writeFileSync(path.join(O, 'caps.json'), JSON.stringify(caps, null, 1));
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 720, height: 1280 } });
  await p.goto('file://' + path.join(H, 'cap.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(c => setCaps(c), caps);
  const cards = JSON.parse(fs.readFileSync(path.join(H, 'cards.json'))).cards; await p.evaluate(c => setCards(c), cards);
  const FPS = 30, N = Math.round(map.dur * FPS); let last = null, n = 0, list = [], run = 0, file = null;
  for (let f = 0; f < N; f++) {
    const key = await p.evaluate(t => show(t), f / FPS);
    if (key !== last) {
      if (file) list.push(`file '${file}'\nduration ${(run / FPS).toFixed(5)}`);
      file = path.join(D, String(n++).padStart(5, '0') + '.png'); await p.screenshot({ path: file, omitBackground: true }); last = key; run = 0;
    }
    run++;
  }
  list.push(`file '${file}'\nduration ${(run / FPS).toFixed(5)}`, `file '${file}'`);
  fs.writeFileSync(path.join(O, 'cap.txt'), list.join('\n'));
  await b.close(); console.log('frames', N, 'states', n);
  cp.execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(O, 'cap.txt'), '-vf', 'fps=30,format=rgba', '-c:v', 'qtrle', path.join(O, 'cap.mov')], { stdio: 'inherit' });
})();
