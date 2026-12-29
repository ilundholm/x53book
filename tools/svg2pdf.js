// node tools/svg2pdf.js <output folder> : a PDF copy of every picture in assets/img, for the printed book. Skips the ones that are up to date.
const fs = require('fs'), path = require('path');
const puppeteer = require('../../courses/253/praxis-5003-kit/tools/node_modules/puppeteer-core');
const IMG = path.join(__dirname, '..', 'assets', 'img'), OUT = path.resolve(process.argv[2]);
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const todo = fs.readdirSync(IMG).filter(f => f.endsWith('.svg')).filter(f => {
    const o = path.join(OUT, f.replace(/svg$/, 'pdf'));
    return !fs.existsSync(o) || fs.statSync(o).mtimeMs < fs.statSync(path.join(IMG, f)).mtimeMs;
  });
  const b = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
  const bad = [];
  await Promise.all([0, 1, 2, 3].map(async k => {
    const p = await b.newPage();
    for (let i = k; i < todo.length; i += 4) {
      const f = todo[i], s = fs.readFileSync(path.join(IMG, f), 'utf8').replace(/<\?xml[^>]*\?>/, '');
      const vb = (s.match(/viewBox="([^"]+)"/) || [, ''])[1].split(/[\s,]+/).map(Number);
      if (vb.length !== 4 || !vb[2] || !vb[3]) { bad.push(f); continue; }
      const k2 = vb[2] < 100 ? 240 / vb[2] : 1, W = vb[2] * k2, H = vb[3] * k2;      // a tiny coordinate system still needs a real page
      await p.setContent(`<style>html,body{margin:0}svg{display:block;width:${W}px;height:${H}px}</style>${s}`);
      await p.pdf({ path: path.join(OUT, f.replace(/svg$/, 'pdf')), width: W + 'px', height: H + 1 + 'px', printBackground: true, pageRanges: '1' });
    }
  }));
  await b.close();
  console.log(`${todo.length - bad.length} pictures made` + (bad.length ? `; no size given in: ${bad.join(', ')}` : ''));
})();
