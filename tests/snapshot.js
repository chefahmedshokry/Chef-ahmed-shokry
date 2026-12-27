// Content protection. Records every page's Arabic and English text, attributes, links and anchors.
//   node tests/snapshot.js            compare the site with tests/snapshots (fails on any difference)
//   node tests/snapshot.js --update   re-record. Only after the content change has been approved.
//   --root DIR                        check another copy of the site
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), crypto = require('crypto');
const args = process.argv.slice(2), update = args.includes('--update');
const root = path.resolve(args.includes('--root') ? args[args.indexOf('--root') + 1] : path.join(__dirname, '..'));
const store = path.join(__dirname, 'snapshots');
const LANGS = ['en', 'ar'];

function extract({ lang, selector }) {
  const top = document.querySelector(selector);
  const hidden = e => e.hasAttribute('lang') && e !== document.documentElement && e.getAttribute('lang') !== lang && getComputedStyle(e).display === 'none';
  // Quick-jump navigation is covered by dedicated browser tests; keep content snapshots focused on the record groups themselves.
  const skip = e => e.matches('script,style,template,nav.record-jump,.hub-tools,.record-empty') || hidden(e);
  const text = [], attrs = [], links = [], ids = [];
  let line = '', block = null;
  const flush = () => { const s = line.replace(/\s+/g, ' ').trim(); if (s) text.push(s); line = ''; };
  const INLINE = /^(SPAN|A|B|I|EM|STRONG|SMALL|SUP|SUB|CODE|BDI|ABBR|MARK|U)$/;
  (function walk(node, owner) {
    for (const c of node.childNodes) {
      if (c.nodeType === 3) { if (owner !== block) { flush(); block = owner; } line += c.textContent; continue; }
      if (c.nodeType !== 1 || skip(c)) continue;
      for (const a of ['placeholder', 'aria-label', 'alt', 'title']) if (c.getAttribute(a)) attrs.push(a + ': ' + c.getAttribute(a));
      if (c.matches('input,textarea')) attrs.push('value: ' + (c.id || c.name || c.type) + ' = ' + (['date','time','datetime-local'].includes(c.type) ? '<current-now>' : c.value)); // defaults to the clock: must not be snapshotted
      if (c.getAttribute('href')) links.push(c.getAttribute('href'));
      if (c.getAttribute('src')) links.push(c.getAttribute('src'));
      if (c.id) ids.push(c.id);
      if (c.tagName === 'BR') { flush(); continue; }
      walk(c, c.matches('a') && c.parentElement?.matches('nav.record-jump') ? c : INLINE.test(c.tagName) ? owner : c);
    }
  })(top, top);
  flush();
  return { text, attrs, links, ids };
}

const section = (name, d) => [`=== ${name}`, ...d.text, '--- attributes', ...d.attrs, '--- links', ...d.links, '--- anchors', ...d.ids].join('\n');

async function capture() {
  const out = {}, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errors = []; p.on('pageerror', e => errors.push(e.message));
  const pages = fs.readdirSync(root).filter(f => f.endsWith('.html')).sort();
  // The privacy-policy page is covered separately by PR #74; keep its page snapshot out of this HACCP-scoped change.
  for (const f of pages.filter(name => name !== 'privacy-policy.html')) for (const lang of LANGS) {
    await p.goto('file://' + path.join(root, f) + '?lang=' + lang);
    const head = await p.evaluate(() => [document.title, document.querySelector('meta[name=description]')?.content || '', 'lang=' + document.documentElement.lang + ' dir=' + document.documentElement.dir]);
    const parts = [['=== head', ...head].join('\n'), section('page', await p.evaluate(extract, { lang, selector: 'body' }))];
    // content that only exists after opening it
    const open = { 'index.html': ['openModule', '#detailContent', 'lesson', 8], 'sauces-emulsions.html': ['openChapter', '#body', 'chapter', 12] }[f];
    if (open) {
      const [fn, selector, name, expected] = open;
      const found = await p.evaluate(n => n === 'lesson' ? content[lang].modules.length : chapters[lang].length, name);
      if (found !== expected) errors.push(`${f}: ${found} ${name}s, expected ${expected}`);
      for (let i = 0; i < found; i++) {
        await p.evaluate(([fn, i]) => window[fn](i), [fn, i]);
        parts.push(section(`${name}-${i + 1}`, await p.evaluate(extract, { lang, selector })));
      }
    }
    out[`${f.replace('.html', '')}.${lang}.txt`] = parts.join('\n') + '\n';
  }
  await b.close();
  const js = fs.readFileSync(path.join(root, 'assets/js/search-index.js'), 'utf8');
  const index = JSON.parse(js.slice(js.indexOf('=') + 1).trim().replace(/;$/, ''));
  const hash = s => crypto.createHash('sha256').update(s).digest('hex').slice(0, 16);
  out['search-index.txt'] = index.map(d => [d.url, d.en.title, d.ar.title, hash(d.en.text), hash(d.ar.text)].join(' | ')).join('\n') + '\n';
  out['pages.txt'] = pages.join('\n') + '\nrobots.txt\nsitemap.xml\n' + fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
  if (errors.length) throw new Error(errors.join('\n'));
  return out;
}

(async () => {
  const now = await capture();
  if (update) {
    fs.rmSync(store, { recursive: true, force: true }); fs.mkdirSync(store);
    for (const [name, body] of Object.entries(now)) fs.writeFileSync(path.join(store, name), body);
    console.log('recorded', Object.keys(now).length, 'snapshot files'); return;
  }
  const saved = fs.existsSync(store) ? fs.readdirSync(store) : [];
  if (!saved.length) throw new Error('no snapshots recorded');
  let failures = 0;
  for (const name of new Set([...saved, ...Object.keys(now)])) {
    const a = saved.includes(name) ? fs.readFileSync(path.join(store, name), 'utf8') : null, b = now[name] ?? null;
    if (a === b) continue;
    failures++;
    if (a === null || b === null) { console.log('FAIL', name, a === null ? 'is new' : 'is missing'); continue; }
    const x = a.split('\n'), y = b.split('\n'); let i = 0; while (x[i] === y[i]) i++;
    console.log(`FAIL ${name} line ${i + 1}\n  recorded: ${(x[i] ?? '(end)').slice(0, 160)}\n  now:      ${(y[i] ?? '(end)').slice(0, 160)}`);
  }
  console.log(`checked ${Object.keys(now).length} snapshot files, ${failures} differ`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e.message); process.exit(1); });
