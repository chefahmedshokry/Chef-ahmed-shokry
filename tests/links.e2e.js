// Run: node tests/links.e2e.js
// Every internal link, anchor, search result and sitemap address must lead to content, in both languages.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const root = path.resolve(__dirname, '..'), at = f => 'file://' + path.join(root, f);
let passes = 0, failures = 0;
const ok = (c, m) => { if (c) passes++; else { failures++; console.log('FAIL ' + m); } };
const DEEP = { 'index.html': ['lesson', 8, '#detailContent', 'h3'], 'sauces-emulsions.html': ['chapter', 12, '#body', 'h2'] };
(async () => {
  const pages = fs.readdirSync(root).filter(f => f.endsWith('.html') && f !== '404.html').sort();
  const sitemap = [...fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8').matchAll(new RegExp('<loc>(.*?)</loc>', 'g'))].map(m => { const u = new URL(m[1]); return u.pathname.split('/').filter(Boolean).join('/') || 'index.html'; });
  for (const f of sitemap) ok(fs.existsSync(path.join(root, f)), 'sitemap address ' + f);
  const b = await chromium.launch();
  for (const lang of ['en', 'ar']) {
    const p = await b.newPage(); const errors = []; p.on('pageerror', e => errors.push(e.message));
    const ids = {}, links = new Map(), titles = {};
    for (const f of pages) {
      await p.goto(at(f) + '?lang=' + lang);
      ids[f] = new Set(await p.$$eval('[id]', els => els.map(e => e.id)));
      const collect = async () => { for (const h of await p.$$eval('a[href]', els => els.map(e => e.getAttribute('href')))) if (!/^(https?:|mailto:|tel:)/.test(h)) links.set(f + ' -> ' + h, [f, h]); };
      await collect();
      if (DEEP[f]) {
        const [name, n, box, heading] = DEEP[f];
        for (let i = 1; i <= n; i++) {
          await p.goto('about:blank'); await p.goto(at(f) + `?lang=${lang}#${name}-${i}`);
          const shown = await p.evaluate(([box, heading]) => { const e = document.querySelector(box); return { title: e.querySelector(heading)?.textContent, length: e.innerText.length, visible: !!e.getClientRects().length }; }, [box, heading]);
          ok(shown.visible && shown.length > 200 && shown.title && !Object.values(titles).includes(shown.title), `[${lang}] ${f}#${name}-${i} opens its own ${name}`);
          titles[name + i] = shown.title; await collect();
        }
      }
    }
    const resolve = (from, href) => {
      const [before, hash] = href.split('#'), file = before.split('?')[0] || from;
      if (!fs.existsSync(path.join(root, file))) return 'missing file ' + file;
      if (!hash) return '';
      const deep = hash.match(/^(lesson|chapter)-(\d+)$/);
      if (deep && DEEP[file] && DEEP[file][0] === deep[1]) return +deep[2] >= 1 && +deep[2] <= DEEP[file][1] ? '' : 'no such ' + deep[1];
      return ids[file]?.has(hash) ? '' : 'missing anchor #' + hash;
    };
    for (const [key, [from, href]] of links) { const why = resolve(from, href); ok(!why, `[${lang}] ${key}: ${why}`); }
    const js = fs.readFileSync(path.join(root, 'assets/js/search-index.js'), 'utf8');
    for (const d of JSON.parse(js.slice(js.indexOf('=') + 1).trim().replace(/;$/, ''))) { const why = resolve('search.html', d.url); ok(!why, `[${lang}] search result ${d.url}: ${why}`); }
    ok(!errors.length, `[${lang}] script errors ${errors.slice(0, 2)}`);
    console.log(lang, 'distinct internal links checked:', links.size);
    await p.close();
  }
  await b.close(); console.log('passes', passes, 'failures', failures); process.exit(failures ? 1 : 0);
})();
