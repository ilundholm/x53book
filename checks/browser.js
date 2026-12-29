// node checks/browser.js <web folder> [--shots | --open] page-id [page-id ...]     (--open: screenshots with every hint, answer and solution open)
// Opens each page in Chrome on a laptop and on a phone. Fails on: script errors, missing files, sideways scrolling, cut-off interactives,
// blank pictures, math that didn't render, an interactive whose selfTest() finds a problem, a multiple-choice question that says nothing back,
// or a fill-in that rejects its own answer.
const http = require('http'), fs = require('fs'), path = require('path');
const puppeteer = require('../../courses/253/praxis-5003-kit/tools/node_modules/puppeteer-core');
const args = process.argv.slice(2), OPEN = args.includes('--open'), SHOTS = OPEN || args.includes('--shots'), [WEB, ...PAGES] = args.filter(a => !a.startsWith('--'));
const ROOT = path.resolve(WEB), OUT = path.join(ROOT, '..', '..', 'shots'), SRC = path.join(__dirname, '..', 'source');
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.woff2': 'font/woff2' };
const wait = ms => new Promise(r => setTimeout(r, ms));
const unsettled = () => {                   // runs in the page: '' once the math is drawn and the drag-and-drop blocks fit in their boxes
  const raw = document.body.innerText.match(/.{0,30}\\\(.{0,30}/);
  if (raw) return 'math code is showing: ' + raw[0];
  for (const s of document.querySelectorAll('.parsons_section')) {
    const low = Math.max(0, ...[...s.querySelectorAll('.block')].map(b => b.getBoundingClientRect().bottom)), box = s.closest('.ptx-runestone-container');
    for (const area of s.querySelectorAll('.source, .answer, [id*="-source"], [id*="-answer"]')) {
      const b = [...area.querySelectorAll('.block')].map(x => x.getBoundingClientRect()).filter(r => r.height).sort((p, q) => p.top - q.top);
      for (let i = 1; i < b.length; i++) if (b[i].top < b[i - 1].bottom - 2) return 'blocks overlap by ' + Math.round(b[i - 1].bottom - b[i].top) + 'px in an ordering question: ' + s.innerText.slice(0, 50).replace(/\s+/g, ' ');
    }
    if (box && low > box.getBoundingClientRect().bottom + 2) return 'the blocks of an ordering question spill out of the box: ' + s.innerText.slice(0, 50).replace(/\s+/g, ' ');
  }
  return '';
};
const typeset = async p => { let why = ''; for (const t = Date.now(); Date.now() - t < 20000; await wait(400)) if (!(why = await p.evaluate(unsettled))) return ''; return why + ' (20 seconds after loading)'; };
const srv = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPE[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});

// label -> the answers written in the source, for every fill-in that gets graded
const FILL = {};
for (const d of fs.readdirSync(SRC).filter(x => /^ch\d\d$/.test(x)))
  for (const f of fs.readdirSync(path.join(SRC, d)))
    for (const m of fs.readFileSync(path.join(SRC, d, f), 'utf8').matchAll(/<exercise [^>]*label="([^"]+)"[\s\S]*?<\/exercise>/g))
      if (m[0].includes('<evaluation')) FILL[m[1]] = [...m[0].matchAll(/<fillin[^>]*\sanswer="([^"]*)"/g)].map(x => x[1]);

function layout() {                       // runs in the page
  const bad = [];
  if (document.documentElement.scrollWidth > innerWidth + 1) bad.push('page scrolls sideways by ' + (document.documentElement.scrollWidth - innerWidth));
  for (const f of document.querySelectorAll('.ptx-content iframe')) {
    const d = f.contentDocument, b = f.getBoundingClientRect(), c = f.parentElement.parentElement.getBoundingClientRect(), k = d && d.querySelector('.card');
    if (!k) { bad.push(f.id + ' did not load a .card'); continue; }
    if (b.right > c.right + 2 || d.documentElement.scrollWidth > d.documentElement.clientWidth + 1) bad.push(f.id + ' is cut off on the right');
    if (b.height + 1 < k.getBoundingClientRect().height) bad.push(f.id + ' is cut off at the bottom');
    if (b.height > 900) bad.push(f.id + ' is ' + Math.round(b.height) + 'px tall; keep it under 900');
    for (const t of d.querySelectorAll('button, select, input[type=range]')) {
      const r = t.getBoundingClientRect();
      if (r.width && r.height < 30) { bad.push(f.id + ' has a control under 30px tall: ' + (t.textContent || t.id).slice(0, 20)); break; }
    }
  }
  for (const i of document.querySelectorAll('.ptx-content img')) {
    const c = document.createElement('canvas'); c.width = c.height = 80;
    const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 80, 80);
    try { g.drawImage(i, 0, 0, 80, 80); } catch (e) { bad.push('broken picture ' + i.getAttribute('src')); continue; }
    const q = g.getImageData(0, 0, 80, 80).data; let n = 0;
    for (let k = 0; k < q.length; k += 4) if (q[k] + q[k + 1] + q[k + 2] < 735) n++;
    if (n < 40) bad.push('blank picture ' + i.getAttribute('src'));
  }
  for (const t of document.querySelectorAll('.ptx-content table')) {                   // tables that run off a phone
    let b = t.parentElement; while (b && !/auto|scroll|hidden/.test(getComputedStyle(b).overflowX) && b.parentElement && !b.matches('article, section')) b = b.parentElement;
    const r = t.getBoundingClientRect(), c = b.getBoundingClientRect();
    if (r.width && r.right > c.right + 3) bad.push('table cut off by ' + Math.round(r.right - c.right) + 'px: ' + t.innerText.replace(/\s+/g, ' ').slice(0, 50));
  }
  for (const x of document.querySelectorAll('.ptx-content mjx-container')) {          // math wider than the space it has (also inside closed solutions)
    let host = x.parentElement;
    const shut = []; for (let e = x.parentElement; e; e = e.parentElement) if (e.tagName === 'DETAILS' && !e.open) { e.open = true; shut.push(e); }
    while (host && getComputedStyle(host).display === 'inline') host = host.parentElement;
    const inner = x.querySelector('mjx-math, svg') || x, r = inner.getBoundingClientRect(), h = host.getBoundingClientRect();
    if (r.width && r.right > h.right + 6) bad.push('math too wide by ' + Math.round(r.right - h.right) + 'px: ' + ((x.querySelector('mjx-assistive-mml') || x).textContent || '').replace(/\s+/g, ' ').slice(0, 60));
    shut.forEach(e => { e.open = false; });
  }
  const m = document.querySelector('mjx-merror, [data-mjx-error]');
  if (m) bad.push('math error: ' + m.textContent.slice(0, 80));
  return bad;
}

function answers(fill) {                  // runs in the page: press every choice, type every right answer
  return (async () => {
    const nap = ms => new Promise(r => setTimeout(r, ms)), bad = [], done = new Set();
    const box = e => e.closest('.ptx-runestone-container, .exercise-like, article');
    const btn = b => [...b.querySelectorAll('button')].find(x => /check/i.test(x.textContent));
    for (const r of document.querySelectorAll('.ptx-content input[type=radio], .ptx-content input[type=checkbox]')) {
      const b = box(r);
      if (!b || done.has(b) || !btn(b)) continue;
      done.add(b);
      const opts = [...b.querySelectorAll('input[type=radio], input[type=checkbox]')];
      for (const o of opts) {
        if (o.type === 'checkbox') opts.forEach(x => { if (x.checked) x.click(); });
        o.click(); btn(b).click(); await nap(25);
        const fb = [...b.querySelectorAll('.alert, [id*=eedback]')].map(x => x.innerText).join(' ').trim();
        if (fb.length < 12) { bad.push('no reply to a choice in: ' + b.innerText.slice(0, 60).replace(/\s+/g, ' ')); break; }
      }
    }
    for (const [label, want] of Object.entries(fill)) {
      const at = document.getElementById(label);
      if (!at) continue;
      const b = box(at) || at, inputs = [...b.querySelectorAll('input')].filter(i => !/radio|checkbox|button/.test(i.type));
      if (inputs.length !== want.length) { bad.push(`${label}: ${inputs.length} boxes on the page, ${want.length} answers in the source`); continue; }
      inputs.forEach((i, k) => { i.value = want[k]; ['input', 'change'].forEach(e => i.dispatchEvent(new Event(e, { bubbles: true }))); });
      btn(b).click(); await nap(60);
      if (!inputs.every(i => /correct/.test(i.className + ' ' + i.parentElement.className) && !/incorrect|wrong/.test(i.className + ' ' + i.parentElement.className)) && !b.querySelector('.alert-success, .alert-info'))
        bad.push(`${label}: did not accept its own answer (${want.join(', ')}); classes: ${inputs.map(i => i.className).join(' / ')}`);
    }
    return bad;
  })();
}

async function main() {
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${srv.address().port}/`;
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', protocolTimeout: 60000 });
  let fails = 0;
  const fail = m => { fails++; console.log('FAIL ' + m); };
  if (SHOTS) fs.mkdirSync(OUT, { recursive: true });
  for (const id of PAGES) {
    const n0 = fails;
    let widgets = [];
    for (const [w, h, name] of [[1200, 900, 'laptop'], [390, 800, 'phone']]) {
      const p = await browser.newPage(), errs = [];
      try {
        await p.setViewport({ width: w, height: h });
        p.on('pageerror', e => errs.push(e.message));
        p.on('response', r => { if (r.status() >= 400 && !/favicon/.test(r.url())) errs.push(r.status() + ' ' + r.url().replace(base, '')); });
        await p.goto(`${base}${id}.html`, { waitUntil: 'networkidle2', timeout: 60000 });
        await wait(2500);
        if (!await p.evaluate(() => MathJax.startup.document.savePromise.toString().length < 30)) fail(`${id} ${name}: assets/book.js did not load, so questions will wait for the screen-reader text`);
        const slow = await typeset(p); if (slow) fail(`${id} ${name}: ${slow}`);
        for (const m of await p.evaluate(layout)) fail(`${id} ${name}: ${m}`);
        if (SHOTS) {
          if (OPEN) { await p.evaluate(() => document.querySelectorAll('.ptx-content details').forEach(d => { d.open = true; })); await wait(500); }
          const H = Math.min(OPEN ? 32000 : 16300, await p.evaluate(() => Math.max(document.body.scrollHeight, document.documentElement.scrollHeight)));
          await p.setViewport({ width: w, height: H });
          await wait(700);
          const step = name === 'laptop' ? 2400 : 4800;
          for (let y = 0, k = 1; y < H; y += step, k++)
            await p.screenshot({ path: path.join(OUT, `${id}-${OPEN ? 'open-' : ''}${name}-${k}.png`), clip: { x: name === 'laptop' ? 345 : 0, y, width: name === 'laptop' ? 640 : w, height: Math.min(step, H - y) } });
        }
        if (name === 'laptop') {
          widgets = await p.$$eval('.ptx-content iframe', f => f.map(x => x.getAttribute('src')));
          for (const m of await p.evaluate(answers, FILL)) fail(`${id}: ${m}`);
          const late = await typeset(p); if (late) fail(`${id} after answering: ${late}`);
        }
      } catch (e) { fail(`${id} ${name}: ${e.message}`); }
      for (const m of new Set(errs)) fail(`${id} ${name}: ${m}`);
      await p.close();
    }
    for (const src of new Set(widgets)) {
      const p = await browser.newPage(), errs = [];
      p.on('pageerror', e => errs.push(e.message));
      try {
        await p.setViewport({ width: 420, height: 800 });
        await p.goto(base + src, { waitUntil: 'networkidle2' });
        const r = await p.evaluate(async () => { try { return await window.selfTest(); } catch (e) { return ['selfTest threw ' + e.message]; } });
        if (!Array.isArray(r)) fail(`${src}: selfTest() must return an array of problems (empty when all is well)`);
        else for (const m of r.slice(0, 5)) fail(`${src}: ${typeof m === 'string' ? m : JSON.stringify(m)}`);
      } catch (e) { fail(`${src}: ${e.message}`); }
      for (const m of new Set(errs)) fail(`${src}: ${m}`);
      await p.close();
    }
    console.log(`${id}: ${fails === n0 ? 'pass' : (fails - n0) + ' problem(s)'} (${widgets.length} interactives)`);
  }
  await browser.close();
  srv.close();
  process.exitCode = fails ? 1 : 0;
}
main();
