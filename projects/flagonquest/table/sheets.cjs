// The Character Sheet page of each saved character, as text, the way a player would print it.
//   node sheets.cjs <site copy> <out folder> <browser.json> [browser.json...]
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , SITE, OUT, ...SAVES] = process.argv, T = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
http.createServer((q, s) => fs.readFile(path.join(SITE, q.url.split('?')[0]), (e, d) => { s.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(q.url.split('?')[0])] || 'text/plain' }); s.end(d); })).listen(8130, async () => {
  const b = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
  for (const f of SAVES) {
    const c = await b.newContext({ storageState: f }), p = await c.newPage(); await c.route(u => u.hostname !== 'localhost', r => r.abort());
    await p.goto('http://localhost:8130/index.html?tab=sheet'); await p.waitForSelector('text=Friendly Flagon'); await p.waitForTimeout(400);
    const { name, text } = await p.evaluate(() => {
      const d = JSON.parse(localStorage['flagonquest-char-' + localStorage['flagonquest-active-character'].replace(/"/g, '')]);
      document.querySelectorAll('button, select, header, input').forEach(e => e.remove());
      return { name: d.charName, text: document.querySelector('.app-root').innerText };
    });
    fs.writeFileSync(path.join(OUT, name.replace(/^Sir /, '').split(' ')[0] + '.md'), text.replace(/^[❤️🤍⠿ ]+$/gmu, '').replace(/\n\s*\n+/g, '\n').replace(/^Expended\n/gm, '')
      .replace(/^Battle Maneuver\n((?:.*\n)*?Make a weapon attack\.\n)((?:.+ — .+\n?)+)/gm, (m, a, b) => `Battle Maneuver (${[...b.matchAll(/^(.+?)(?: ×\d+)? — /gm)].map(x => x[1]).join(', ')})\n${a}${b}`)
      .replace(/^([◆♠♣♥])\n(.+)\n(\d+)\n(\d+)$/gmu, '$1 $2: $3 points, Total $4').replace(/^(.+)\n(= .+)\n(\d+)$/gm, '$1: $3   ($2)').replace(/^(Agility|Body|Cunning|Mind|Essence)\n(\d+)$/gm, '$1: $2').replace(/^FlagonQuest\n.*\nRulebook\nGlossary\n/, '').replace(/FlagonQuest is a project[\s\S]*/, '').trim() + '\n');
    console.log(name);
  }
  process.exit();
});
