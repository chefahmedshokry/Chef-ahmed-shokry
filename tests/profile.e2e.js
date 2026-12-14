/* Browser checks for profile.html. Usage: node tests/profile.e2e.js [--shots DIR] */
'use strict';
const path = require('path'), fs = require('fs');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');
const shots = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
let passes = 0, failures = 0;
const ok = (c, n) => { if (c) passes++; else { failures++; console.log('FAIL', n); } };
const url = (f, q) => 'file://' + path.join(ROOT, f) + (q || '');

(async () => {
  // Contact details wait for the owner's approval. Nothing that looks like one may be in these files.
  for (const f of ['profile.html', 'tools/build_profile.py']) {
    const s = fs.readFileSync(path.join(ROOT, f), 'utf8');
    ok(!/[\w.+-]+@[\w-]+\.(com|net|org)\b|\+\s?(971|20)[\s\d]{8,}|wa\.me\/\d|linkedin\.com\/in\/|facebook\.com\/\w/i.test(s), f + ' holds no contact details');
  }
  const b = await chromium.launch();
  for (const lang of ['en', 'ar']) for (const width of [320, 390, 768, 1280]) {
    const tag = `[${lang} ${width}]`;
    const p = await b.newPage({ viewport: { width, height: 844 } });
    const errors = []; p.on('pageerror', e => errors.push(e.message)); p.on('console', m => m.type() === 'error' && errors.push(m.text()));
    await p.goto(url('profile.html', '?lang=' + lang));
    ok(await p.getAttribute('html', 'dir') === (lang === 'ar' ? 'rtl' : 'ltr'), tag + ' direction');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), tag + ' no horizontal overflow');
    ok(await p.locator('.portrait img').evaluate(i => i.complete && i.naturalWidth === 800), tag + ' portrait loads');
    ok((await p.getAttribute('.portrait img', 'alt')).includes(lang === 'ar' ? 'أحمد' : 'Ahmed'), tag + ' portrait description in the page language');
    ok(await p.locator('.timeline > li').count() === 6, tag + ' six jobs');
    ok(await p.locator('h1').count() === 1, tag + ' one main heading');
    ok(await p.locator('[lang=' + (lang === 'ar' ? 'en' : 'ar') + ']:visible').count() === 0, tag + ' other language hidden');
    const broken = await p.$$eval('a[href^="#"]', a => a.map(x => x.getAttribute('href').slice(1)).filter(id => !document.getElementById(id)));
    ok(!broken.length, tag + ' section links ' + broken);
    await p.click('#langBtn');
    ok(await p.getAttribute('html', 'dir') === (lang === 'ar' ? 'ltr' : 'rtl'), tag + ' language switch');
    await p.click('#langBtn');
    ok(!errors.length, tag + ' no errors ' + errors.join());
    if (shots && (width === 390 || width === 1280)) {
      await p.screenshot({ path: path.join(shots, `${lang}-${width}-top.png`) });
      await p.screenshot({ path: path.join(shots, `${lang}-${width}-full.png`), fullPage: true });
    }
    await p.close();
  }
  // Homepage entry points, carrying the chosen language across.
  for (const width of [320, 390, 1280]) {
    const p = await b.newPage({ viewport: { width, height: 844 } });
    await p.goto(url('index.html', '?lang=en'));
    await p.click('#langBtn');
    ok(await p.textContent('#navProfile') === 'الملف المهني', width + ' Arabic menu item');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), width + ' homepage no overflow');
    await p.click('#navProfile');
    await p.waitForURL(/profile\.html/);
    ok(await p.getAttribute('html', 'lang') === 'ar', width + ' language carried to profile');
    await p.goto(url('index.html'));
    await p.click('#discover');
    await p.waitForURL(/profile\.html/);
    ok(true, 'discover button');
    await p.close();
  }
  await b.close();
  console.log('passes', passes, 'failures', failures);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
