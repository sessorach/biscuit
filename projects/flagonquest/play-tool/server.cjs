// Biscuit's window onto the FlagonQuest site: one real browser page per player, printed as text.
//   node server.cjs <site copy> <games folder> <name> [name...]
// play.sh sends it actions. The site copy comes from copy_site.sh.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , SITE, GAMES, ...NAMES] = process.argv, PORT = 8130, CALLS = +process.env.CALLS || 60, SCREEN = 3800;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.css': 'text/css' };
const TABS = { builder: 'build', techniques: 'techniques', items: 'items', sheet: 'sheet', notes: 'notes' };
const players = {}, huddle = path.join(GAMES, 'HUDDLE.md');
const add = (f, s) => fs.appendFileSync(f, s), read = f => fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '';
const norm = s => (s || '').toLowerCase().replace(/[’']/g, "'"), DATA = {};
for (const f of ['techniques', 'items', 'backgrounds', 'glossary', 'features']) DATA[f] = JSON.parse(read(path.join(SITE, 'data', f + '.json')) || '[]');
// The full wording of one Technique, item, background or glossary word, straight from the site's data.
function card(q) {
  const hide = /^(id|patch|supplement|levels|level_max|builder_notes_old|value_per_level|prereq_check|choice_effects|feature_budget|relevant_skills|grants_technique|starting_gear|total_materials|description|name|term)$/;
  const all = ['techniques', 'items', 'backgrounds', 'glossary'].flatMap(f => DATA[f].map(x => [x, x.name || x.term]));
  const hits = all.filter(([, n]) => norm(n) === norm(q)), found = hits.length ? hits : all.filter(([, n]) => norm(n).includes(norm(q)));
  if (!found.length) return `Nothing's called "${q}".`;
  if (found.length > 3) return `Which one? ${found.map(x => x[1]).join(', ')}`;
  return found.map(([x, n]) => `${n}: ` + Object.entries(x).filter(([k, v]) => !(hide.test(k) && !(k === 'description' && x.term)) && v !== null && typeof v !== 'object' && typeof v !== 'boolean').map(([k, v]) => `${k.replace(/_/g, ' ')}: ${v}`).join(' | ')
    + DATA.features.filter(f => f.technique_id === x.id).map(f => `\n  - ${f.feature_name} (${f.tier}, ${f.point_cost} point${f.point_cost === 1 ? '' : 's'}${f.max_copies ? `, up to ${f.max_copies}` : ''}${f.prereq ? `, needs ${f.prereq}` : ''}): ${f.effects}`).join('')).join('\n\n');
}
const clock = () => new Date().toISOString().slice(11, 16);

// In the page: the text as a person sees it, a line per row, with a number on everything you can press.
// A number belongs to its element for as long as that element's on the page, so chained presses are safe.
function screen() {
  const W = window.BQ ||= { ids: new WeakMap(), els: {}, n: 0 }, lines = [];
  let cur = '', y = 0, stuck = 0; // stuck: inside something that follows the scrolling, like the contents list
  const end = () => { const t = cur.replace(/\s+/g, ' ').trim(); if (t) lines.push([t, y]); cur = ''; };
  const put = (s, e) => { if (!cur.trim()) y = stuck ? -1 : e.getBoundingClientRect().top + scrollY; cur += s; };
  const id = e => { if (!W.ids.has(e)) { W.ids.set(e, ++W.n); W.els[W.n] = e; } return W.ids.get(e); };
  const walk = (e, inRow) => {
    if (e.nodeType === 3) return put(e.textContent, e.parentElement);
    if (e.nodeType !== 1 || /^(SCRIPT|STYLE|svg|OPTION)$/i.test(e.tagName)) return;
    const c = getComputedStyle(e);
    if (c.display === 'none' || c.visibility === 'hidden') return;
    if (e.matches('input, select, textarea')) {
      if (e.type === 'file') return;
      const v = e.type === 'checkbox' ? (e.checked ? 'ticked' : 'not ticked') : e.tagName === 'SELECT' ? `${e.selectedOptions[0]?.label} (pick from: ${[...e.options].map(o => o.label).join(' / ').slice(0, 260)})` : `"${e.value}"`;
      return put(` [${id(e)}: ${e.type === 'checkbox' ? 'tickbox' : e.tagName === 'SELECT' ? 'dropdown' : 'box'} ${e.placeholder || e.getAttribute('aria-label') || e.title || ''} ${v}] `, e);
    }
    const block = !/^inline/.test(c.display) && c.display !== 'contents' && !inRow;
    if (block) end();
    const mine = e.matches('button, a[href], [role=button]') || (c.cursor === 'pointer' && getComputedStyle(e.parentElement).cursor !== 'pointer' && !e.querySelector('button, input'));
    if (mine) put(` [${id(e)}${e.disabled ? ' greyed out' : ''}] `, e);
    const before = cur, sticks = /sticky|fixed/.test(c.position); stuck += sticks;
    const row = c.display.includes('flex') && c.flexDirection.startsWith('row');
    for (const k of e.childNodes) { walk(k, row); if (row) cur += ' '; }
    if (mine && cur === before) put(e.getAttribute('aria-label') || e.title || '', e);
    if (block) end();
    stuck -= sticks;
  };
  walk(document.body); end();
  return { lines, top: scrollY };
}

async function open(p, url) {
  await p.page.goto(url, { waitUntil: 'networkidle' });
  await p.page.waitForFunction(() => document.body.innerText.length > 400, null, { timeout: 30000 }).catch(() => {});
  await p.page.waitForTimeout(400); p.at = 0; p.last = null; await p.page.evaluate(screen); // hands out the numbers
}

const show = (p, lines) => { // a screenful from where they'd scrolled to
  let out = [], n = p.at, size = 0;
  while (n < lines.length && size < SCREEN) { size += lines[n].length + 1; out.push(lines[n++].slice(0, 1500)); }
  p.next = n;
  return out.join('\n') + (n < lines.length ? `\n... (${Math.round(100 * n / lines.length)}% down the page. "more" scrolls on)` : '\n(end of the page)');
};

async function act(p, line) {
  const [verb, ...r] = line.trim().split(/\s+/), arg = r.join(' '), log = path.join(p.dir, 'remarks.md');
  const where = p.page.url().replace(/.*\/(\w*)(\.html)?.*/, '$1');
  switch (verb.toLowerCase()) {
    case 'look': p.at = 0; p.show = true; return;
    case 'more': p.at = p.next || 0; p.show = true; return;
    case 'find': { // like ctrl+F, goes to the next match each time
      const ls = (await p.page.evaluate(screen)).lines.map(l => l[0]), q = arg.toLowerCase(), from = p.q === q ? p.hit + 1 : 0;
      let i = ls.findIndex((l, k) => k >= from && l.toLowerCase().includes(q));
      if (i < 0) i = ls.findIndex(l => l.toLowerCase().includes(q));
      if (i < 0) return `"${arg}" isn't on this page.`;
      p.q = q; p.hit = i; p.at = Math.max(0, i - 1); p.show = true;
      return `${ls.slice(Math.max(0, i - 1), i + 3).join('\n').slice(0, 700)}\n(match ${ls.slice(0, i + 1).filter(l => l.toLowerCase().includes(q)).length} of ${ls.filter(l => l.toLowerCase().includes(q)).length})`;
    }
    case 'go': {
      const t = arg.toLowerCase();
      if (TABS[t]) await open(p, `${p.site}/index.html?tab=${TABS[t]}`);
      else if (t === 'rulebook' || t === 'glossary') await open(p, `${p.site}/${t}.html`);
      else return `There's nowhere called "${arg}". Try: builder, techniques, items, sheet, notes, rulebook, glossary.`;
      p.show = true; return;
    }
    case 'press': case 'type': case 'pick': {
      const m = r[0]?.match(/^\[?(\d+)\]?$/); if (!m) return `${verb} needs a number from the screen.`;
      const el = (await p.page.evaluateHandle(n => { const e = window.BQ?.els[n]; return e?.isConnected ? e : null; }, +m[1])).asElement();
      if (!el) return `There's no [${m[1]}] on the screen now.`;
      if (await el.evaluate(e => e.disabled)) return `[${m[1]}] is greyed out.`;
      const rest = r.slice(1).join(' '), url = p.page.url(), y = await p.page.evaluate(() => scrollY);
      if (verb === 'press') for (let i = 0, k = +(rest.match(/^x(\d+)$/)?.[1] || 1); i < k; i++) { if (await el.evaluate(e => e.isConnected && !e.disabled && (e.click(), true))) await p.page.waitForTimeout(60); }
      else if (verb === 'type') await el.evaluate((e, v) => { const s = Object.getOwnPropertyDescriptor(Object.getPrototypeOf(e), 'value').set; s.call(e, v); e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); }, rest);
      else {
        const ok = await el.evaluate((e, v) => { v = v.toLowerCase(); const o = [...e.options || []], f = o.find(x => x.label.toLowerCase() === v) || o.find(x => x.label.toLowerCase().includes(v)); return f ? f.value : null; }, rest);
        if (ok === null) return `[${m[1]}] has no "${rest}" in its list.`;
        await el.evaluate((e, v) => { Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set.call(e, v); e.dispatchEvent(new Event('change', { bubbles: true })); }, ok);
      }
      await p.page.waitForTimeout(500);
      if (p.page.url().split('#')[0] !== url.split('#')[0]) { await p.page.waitForLoadState('networkidle'); await p.page.waitForTimeout(700); p.last = null; p.at = 0; p.show = true; return; }
      const s = await p.page.evaluate(screen);
      if (Math.abs(s.top - y) > 60) { p.at = Math.max(0, s.lines.findIndex(l => l[1] >= s.top - 5)); p.show = true; } // it scrolled them somewhere
      return;
    }
    case 'card': return card(arg);
    case 'say': add(log, `- ${clock()}, call ${p.calls}, ${where}: ${arg}\n`); return '(said)';
    case 'huddle': add(huddle, `**${p.name}** (${clock()}): ${arg}\n\n`); return '(posted)';
    case 'wait': { const n = read(huddle).length, t = Date.now(); while (read(huddle).length === n && Date.now() - t < 60000) await new Promise(f => setTimeout(f, 1000)); return '(waited)'; }
    case 'remember': add(path.join(p.dir, 'notebook.md'), `- ${arg}\n`); return '(noted)';
    case 'journal': add(path.join(p.dir, 'journal.md'), arg + '\n\n'); return '(written)';
    case 'draw': fs.writeFileSync(path.join(p.dir, `drawing-${p.calls}.md`), line.trim().slice(5) + '\n'); return '(hung up)';
    default: return `I don't know "${verb}". Try: look, more, find, card, press, type, pick, go, say, huddle, wait, remember, journal, draw.`;
  }
}

async function call(name, actions) {
  const p = players[name]; if (!p) return `There's nobody called ${name}.`;
  if (p.calls >= CALLS) return `That was your last call (${CALLS}). Write your report now.`;
  p.calls++; p.show = false; const out = [];
  for (const a of actions) {
    let o; try { o = await act(p, a); } catch (e) { o = 'That didn\'t work: ' + e.message.split('\n')[0]; }
    if (o) out.push(`> ${a.slice(0, 60)}\n${o}`);
    if (p.dialogs.length) out.push(...p.dialogs.splice(0));
  }
  const lines = (await p.page.evaluate(screen)).lines.map(l => l[0]);
  const was = new Set(p.last || []), changed = lines.flatMap((l, i) => was.has(l) ? [] : l.length < 9 && i ? [`${lines[i - 1]}: ${l}`] : [l]);
  // Pressing something on a long page: print what changed, not the whole page again.
  if (p.show || !p.last || changed.join('').length > SCREEN) out.push(show(p, lines));
  else if (changed.length) out.push('What changed on the screen:\n' + changed.join('\n'));
  else if (actions.some(a => /^(press|type|pick)/.test(a))) out.push('Nothing on the screen changed.');
  p.last = lines;
  const h = read(huddle), news = h.slice(p.heard); p.heard = h.length;
  if (news.split('\n').some(l => l.startsWith('**') && !l.startsWith(`**${name}**`))) out.push('--- The huddle ---\n' + news.trim().slice(-2500));
  const text = `Call ${p.calls} of ${CALLS}\n` + out.join('\n\n');
  fs.writeFileSync(path.join(p.dir, 'state.json'), JSON.stringify({ calls: p.calls, heard: p.heard, url: p.page.url() }));
  await p.ctx.storageState({ path: path.join(p.dir, 'browser.json') });
  add(path.join(p.dir, 'log.txt'), `\n===== ${actions.join(' || ')}\n${text}\n`);
  return text;
}

(async () => {
  http.createServer((q, s) => {
    if (q.method === 'POST') { let b = ''; q.on('data', d => b += d).on('end', async () => { const { name, actions } = JSON.parse(b); s.end(await call(name, actions).catch(e => 'The tool broke: ' + e.message) + '\n'); }); return; }
    const f = path.join(SITE, decodeURIComponent(q.url.split('?')[0])); // each player gets their own address, so their own storage
    fs.readFile(f, (e, d) => { s.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(f)] || 'text/plain' }); s.end(d); });
  }).listen(PORT);
  const b = await chromium.launch({ handleSIGTERM: false }); // it would close the browser and leave this running
  process.on('SIGTERM', () => b.close().finally(() => process.exit()));
  for (const name of NAMES) {
    const dir = path.join(GAMES, name.toLowerCase()); fs.mkdirSync(dir, { recursive: true });
    const saved = path.join(dir, 'browser.json'), st = JSON.parse(read(path.join(dir, 'state.json')) || '{}');
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, storageState: fs.existsSync(saved) ? saved : undefined });
    await ctx.route(u => u.hostname !== 'localhost', r => r.abort());
    const p = players[name] = { name, dir, ctx, page: await ctx.newPage(), calls: st.calls || 0, heard: st.heard || 0, at: 0, dialogs: [], site: `http://localhost:${PORT}` };
    p.page.on('dialog', async d => { p.dialogs.push(`(The browser asked: "${d.message()}" and you said OK.)`); await d.accept(); });
    await open(p, st.url || `${p.site}/index.html`);
  }
  console.log('ready');
})();
