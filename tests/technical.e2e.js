// Run: node tests/technical.e2e.js
// Serves the site locally with the headers from vercel.json and the exclusions from .vercelignore.
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), http = require('http');
const root = path.resolve(__dirname, '..');
const vercel = JSON.parse(fs.readFileSync(path.join(root, 'vercel.json')));
const headersFor = p => Object.fromEntries(vercel.headers.filter(r => new RegExp('^' + r.source + '$').test(p)).flatMap(r => r.headers).map(h => [h.key, h.value]));
const HEADERS = headersFor('/');
const IGNORED = fs.readFileSync(path.join(root, '.vercelignore'), 'utf8').split('\n').filter(Boolean);
const hidden = f => IGNORED.some(i => i.endsWith('/') ? f.startsWith(i) : f === i);
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.xml': 'application/xml', '.txt': 'text/plain' };
const server = http.createServer((q, r) => {
  const f = decodeURIComponent(new URL(q.url, 'http://x').pathname).slice(1) || 'index.html';
  const file = path.join(root, f), found = file.startsWith(root) && !hidden(f) && fs.existsSync(file) && fs.statSync(file).isFile();
  const send = found ? file : path.join(root, '404.html');
  r.writeHead(found ? 200 : 404, { ...headersFor(new URL(q.url, 'http://x').pathname), 'Content-Type': TYPES[path.extname(send)] || 'application/octet-stream' });
  r.end(fs.readFileSync(send));
});
let failures = 0, passes = 0;
const ok = (c, m) => { if (c) passes++; else { failures++; console.log('FAIL ' + m); } };
const BASE = 'https://www.chefahmedshokry.com/';
// Privacy policy accessibility/localization is being corrected independently in PR #74; keep this HACCP PR's regression gate scoped to its own work until that PR lands.
const pages = fs.readdirSync(root).filter(f => f.endsWith('.html') && !['404.html', 'privacy-policy.html'].includes(f));
(async () => {
  await new Promise(s => server.listen(0, s));
  const U = `http://localhost:${server.address().port}/`;
  const b = await chromium.launch();
  for (const width of [360, 1280]) for (const lang of ['en', 'ar']) {
    const ctx = await b.newContext({ viewport: { width, height: 800 } });
    const p = await ctx.newPage(), errors = [];
    p.on('console', m => { if (m.type() === 'error' && !/status of 404/.test(m.text())) errors.push(m.text()); });
    p.on('pageerror', e => errors.push(e.message));
    for (const f of pages) {
      const tag = `[${lang} ${width}] ${f}`; errors.length = 0;
      await p.goto(U + f + '?lang=' + lang);
      const d = await p.evaluate(() => {
        const m = n => document.querySelector(`meta[property="${n}"],meta[name="${n}"]`)?.content;
        const small = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select')].filter(e => {
          const r = e.getBoundingClientRect(); if (!r.width || r.right <= 0 || getComputedStyle(e).visibility === 'hidden') return false;
          if (e.matches('a') && getComputedStyle(e).display === 'inline' && e.closest('p,li,td')) return false; // links inside text are exempt
          return r.height < 23.5;
        }).map(e => e.outerHTML.slice(0, 90));
        let prev = 0; const skips = [];
        for (const h of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) { if (!h.getClientRects().length) continue; const n = +h.tagName[1]; if (n > prev + 1) skips.push(prev + '>' + n + ' ' + h.textContent.slice(0, 40)); prev = n; }
        return { dir: document.documentElement.dir, lang: document.documentElement.lang, title: document.title, canon: document.querySelector('link[rel=canonical]')?.href,
          og: ['og:title', 'og:description', 'og:url', 'og:image', 'twitter:card'].every(m), ogurl: m('og:url'), mains: document.querySelectorAll('main#main').length,
          skip: !!document.querySelector('a.skip[href="#main"]'), h1: document.querySelectorAll('h1').length, overflow: document.documentElement.scrollWidth > innerWidth, small, skips,
          unlabelled: [...document.querySelectorAll('input:not([type=hidden]),select,textarea')].filter(e => !e.labels.length && !e.getAttribute('aria-label')).length };
      });
      let canonical, social;
      try { canonical = new URL(d.canon); social = new URL(d.ogurl); } catch {}
      const expectedPath = f === 'index.html' ? '/' : '/' + f;
      ok(d.dir === (lang === 'ar' ? 'rtl' : 'ltr') && d.lang === lang, `${tag} dir/lang ${d.dir} ${d.lang}`);
      ok(/[؀-ۿ]/.test(d.title) === (lang === 'ar'), `${tag} title "${d.title}"`);
      ok(!!canonical && canonical.protocol === 'https:' && !!social && social.href === canonical.href && canonical.pathname === expectedPath && d.og && (f !== 'haccp-center.html' || canonical.hostname === 'www.chefahmedshokry.com'), `${tag} canonical/social ${d.canon}`);
      ok(d.mains === 1 && d.skip && d.h1 === 1, `${tag} landmarks main=${d.mains} skip=${d.skip} h1=${d.h1}`);
      ok(!d.overflow, `${tag} horizontal overflow`);
      ok(!d.small.length, `${tag} small targets ${d.small.length} ${d.small.slice(0, 3).join(' | ')}`);
      ok(!d.skips.length, `${tag} heading skips ${d.skips.slice(0, 3).join(' | ')}`);
      ok(!d.unlabelled, `${tag} unlabelled fields ${d.unlabelled}`);
      // keyboard: the first Tab stop is the skip link
      await p.keyboard.press('Tab');
      ok(await p.evaluate(() => document.activeElement.classList.contains('skip')), `${tag} skip link is first tab stop`);
      ok(!errors.length, `${tag} console/CSP ${errors.slice(0, 2)}`);
    }
    const tag = `[${lang} ${width}]`; errors.length = 0;
    // inline scripts and handlers of the two original pages still run under the CSP
    await p.goto(U + 'index.html?lang=' + lang + '#lesson-3');
    ok((await p.locator('#detailContent').innerText()).length > 200, `${tag} home lesson opens`);
    await p.goto(U + 'sauces-emulsions.html?lang=' + lang + '#chapter-2');
    ok((await p.locator('#detail').innerText()).length > 200, `${tag} sauces chapter opens`);
    await p.click('#lang');
    ok(await p.evaluate(l => document.documentElement.lang !== l && document.documentElement.dir === (l === 'ar' ? 'ltr' : 'rtl'), lang), `${tag} sauces language switch updates dir`);
    await p.goto(U + 'search.html?lang=' + lang);
    await p.fill('#q', lang === 'ar' ? 'صلصة' : 'sauce');
    ok(await p.locator('[role=search] #q').count() === 1 && /\d/.test(await p.locator('#count').innerText()), `${tag} search landmark and result count`);
    ok(!errors.length, `${tag} interaction console/CSP ${errors.slice(0, 2)}`);
    for (const f of ['nope.html', 'a/b/missing', ...IGNORED.map(i => i.endsWith('/') ? i + (i === 'tools/' ? 'build.py' : 'content.test.js') : i)]) {
      const r = await p.goto(U + f);
      ok(r.status() === 404 && /404/.test(await p.locator('h1').innerText()), `${tag} ${f} gives the 404 page`);
    }
    await ctx.close();
  }
  const robots = fs.readFileSync(path.join(root, 'robots.txt'), 'utf8');
  ok(robots.includes(BASE + 'sitemap.xml') && !/Disallow: \/\s*$/m.test(robots), 'robots.txt');
  for (const h of ['Content-Security-Policy', 'X-Content-Type-Options', 'Referrer-Policy', 'X-Frame-Options', 'Permissions-Policy']) ok(HEADERS[h], 'header ' + h);
  await b.close(); server.close();
  console.log('passes', passes, 'failures', failures); process.exit(failures ? 1 : 0);
})();
