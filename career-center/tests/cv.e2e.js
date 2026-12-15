/* Browser tests for the CV builder. Serves the repository on a local port and uses Chromium through Playwright.
   Usage: node career-center/tests/cv.e2e.js [--shots DIR] */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const shots = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json' };
// The same security headers the site is served with.
const RULES = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'))).headers;
// Same rule matching as Vercel: each rule applies to the paths its source pattern matches.
const headersFor = p => Object.fromEntries(RULES.filter(r => new RegExp('^' + r.source + '$').test(p)).flatMap(r => r.headers).map(h => [h.key, h.value]));

let passes = 0, failures = 0;
function ok(cond, name) { if (cond) passes++; else { failures++; console.log('FAIL', name); } }

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  const file = path.join(ROOT, p);
  if (!file.startsWith(ROOT) || !fs.existsSync(file)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, Object.assign({ 'Content-Type': MIME[path.extname(file)] || 'text/plain' }, headersFor(p)));
  fs.createReadStream(file).pipe(res);
});

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = 'http://127.0.0.1:' + server.address().port + '/career-center/';
  const browser = await chromium.launch({ env: Object.assign({}, process.env, { LC_ALL: 'C.UTF-8' }) });  // keeps Arabic file names

  async function open(lang, width, context) {
    const ctx = context || await browser.newContext({ viewport: { width, height: 800 }, acceptDownloads: true });
    const page = await ctx.newPage();
    page.errors = []; page.requests = [];
    page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') page.errors.push(m.text()); });
    page.on('pageerror', e => page.errors.push(e.message));
    page.on('request', r => page.requests.push(r.method() + ' ' + r.url()));
    page.on('dialog', d => d.accept());
    await page.goto(base + '?lang=' + lang);
    return page;
  }
  const stored = page => page.evaluate(() => JSON.stringify(localStorage));
  const overflow = page => page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  // Opens the step that holds an element, the way a user would, then returns it.
  async function reveal(page, selector) {
    const target = page.locator(selector).last();
    const step = await target.evaluate(n => n.closest('.step') && n.closest('.step').dataset.step);
    if (step) await page.click('[data-go="' + step + '"]');
    await target.evaluate(n => { for (let d = n.closest('details'); d; d = d.parentElement.closest('details')) d.open = true; });
    return target;
  }
  const fill = async (page, name, value) => (await reveal(page, '[data-name="' + name + '"]')).fill(value);
  const press = async (page, selector) => (await reveal(page, selector)).click();

  for (const lang of ['en', 'ar']) for (const width of [320, 390, 1280]) {
    const tag = `[${lang} ${width}]`;
    const page = await open(lang, width);
    const dir = lang === 'ar' ? 'rtl' : 'ltr';
    ok(await page.getAttribute('html', 'dir') === dir, tag + ' page direction');
    ok(await page.getAttribute('#cv', 'dir') === dir, tag + ' CV direction starts as the interface language');
    ok(await overflow(page) <= 0, tag + ' no overflow when empty');
    ok(await stored(page) === '{}', tag + ' nothing stored on open');
    ok(!(await page.isChecked('#save')), tag + ' saving is off by default');
    const unlabelled = await page.$$eval('input:not([type=file]),select,textarea', n => n.filter(x => !x.labels.length).map(x => x.outerHTML));
    ok(unlabelled.length === 0, tag + ' every control has a label ' + unlabelled.join());

    await fill(page, 'personal.name', lang === 'ar' ? 'طاهٍ تجريبي' : 'Test Chef');
    await fill(page, 'personal.title', 'Sous Chef');
    await fill(page, 'personal.email', 'test.chef@example.com');
    await fill(page, 'personal.phone', '+20 100 000 0000');
    await fill(page, 'summary', lang === 'ar' ? 'نبذة تجريبية للاختبار.' : 'Example summary for testing.');
    await press(page, '#add-experience');
    await fill(page, 'experience.title', 'Chef de Partie');
    await fill(page, 'experience.employer', 'Example Hotel');
    await (await reveal(page, '[data-name="experience.type"]')).selectOption('hotel');
    await page.selectOption('[data-name="experience.startMonth"]', '5');
    await fill(page, 'experience.startYear', '2022');
    await (await reveal(page, '[data-name="experience.current"]')).check();
    ok(await page.locator('[data-name="experience.endYear"]').isDisabled(), tag + ' end date disabled for current job');
    await fill(page, 'experience.achievements', 'Ran the sauce section\n' + 'VeryLongUnbrokenWord'.repeat(8));
    const chip = await reveal(page, '#s-skills .chip >> nth=0');
    await chip.click(); await chip.click();
    ok((await page.inputValue('[data-name="skills.cuisines"]')).split(/[,،]/).length === 1, tag + ' suggestion added only once');
    await press(page, '#add-languages');
    await fill(page, 'languages.name', lang === 'ar' ? 'العربية' : 'English');
    await page.selectOption('[data-name="languages.level"]', 'fluent');

    const cv = await page.textContent('#cv');
    for (const part of ['test.chef@example.com', 'Chef de Partie', 'Example Hotel', '2022', 'Ran the sauce section'])
      ok(cv.includes(part), tag + ' preview shows ' + part);
    ok(await overflow(page) <= 0, tag + ' no overflow when filled');
    if (lang === 'ar') ok(await page.$$eval('#cv h3, #cv li, #cv .role', n => n.every(x => getComputedStyle(x).textAlign === 'right')), tag + ' English lines stay right-aligned in the Arabic CV');
    if (width < 960) {
      ok(!(await page.isVisible('#cv')), tag + ' phone: preview hidden while editing');
      await page.click('#showPreview');
      ok(await page.isVisible('#cv') && !(await page.isVisible('#form')), tag + ' phone: preview tab');
      ok(await overflow(page) <= 0, tag + ' no overflow in preview');
    } else ok(await page.isVisible('#cv') && await page.isVisible('#form'), tag + ' form and preview side by side');
    for (const tpl of ['executive', 'modern', 'classic', 'minimal', 'twocolumn']) {
      await page.selectOption('#template', tpl);
      ok((await page.getAttribute('#cv', 'class')).includes('tpl-' + tpl), tag + ' template ' + tpl);
      ok(await overflow(page) <= 0, tag + ' no overflow ' + tpl);
    }
    ok(await page.$$eval('#cv table, #cv img, #cv svg', n => n.length) === 0, tag + ' ATS: no tables or images');
    if (shots && width !== 320) {
      await page.selectOption('#template', 'modern');
      await page.screenshot({ path: path.join(shots, `${lang}-${width}.png`), fullPage: true });
    }

    await page.emulateMedia({ media: 'print' });
    for (const hidden of ['.top', '.privacy', '.controls', '#form', '.progress', '#print'])
      ok(!(await page.isVisible(hidden)), tag + ' print hides ' + hidden);
    ok(await page.isVisible('#cv'), tag + ' print shows the CV even from the editing tab');
    await page.emulateMedia({ media: null });
    if (width === 1280) {
      for (const tpl of ['executive', 'modern', 'classic', 'minimal', 'twocolumn']) {
        await page.selectOption('#template', tpl);
        const pdf = await page.pdf({ preferCSSPageSize: true });
        ok((pdf.toString('latin1').match(/\/Type\s*\/Page\b/g) || []).length === 1, tag + ' one-page PDF ' + tpl);
        if (shots) fs.writeFileSync(path.join(shots, `quick-${lang}-${tpl}.pdf`), pdf);
      }
    }
    ok(await stored(page) === '{}', tag + ' still nothing stored after typing');
    ok(page.errors.length === 0, tag + ' no console errors ' + page.errors.join(' / '));
    ok(page.requests.every(r => r.startsWith('GET ' + base.replace('career-center/', '')) || r.startsWith('GET data:')), tag + ' only local GET requests ' + page.requests.join(' '));
    ok(!page.requests.some(r => /example\.com|Example|Chef%20de/.test(r)), tag + ' no CV data in any request');
    await page.context().close();
  }

  // Privacy, saving, backup, languages, hostile input.
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, acceptDownloads: true });
    let page = await open('en', 1280, ctx);
    ok(await page.locator('#copyOther').isDisabled(), 'copy disabled while the other language is empty');
    const hostile = '<img src=x onerror="window.pwned=1">';
    await fill(page, 'personal.name', hostile);
    ok((await page.textContent('#cv h1')) === hostile && await page.$$eval('#cv img', n => n.length) === 0, 'HTML is shown as text');
    ok(await page.evaluate(() => window.pwned === undefined), 'no script ran');
    ok(await page.evaluate(() => fetch('https://example.com/').then(() => false, () => true)), 'page policy blocks network requests');
    page.errors.length = 0;

    const guarded = await page.evaluate(() => { const e = new Event('beforeunload', { cancelable: true }); window.dispatchEvent(e); return e.defaultPrevented; });
    ok(guarded, 'warns before leaving with unsaved work');

    await fill(page, 'personal.name', 'Saved Chef');
    await page.check('#save');
    ok((await stored(page)).includes('Saved Chef'), 'saved after opting in');
    await fill(page, 'personal.title', 'Head Chef');
    ok((await stored(page)).includes('Head Chef'), 'later changes are saved');
    await page.reload();
    ok(await page.inputValue('[data-name="personal.name"]') === 'Saved Chef' && await page.isChecked('#save'), 'restored after reload');
    await page.uncheck('#save');
    ok(await stored(page) === '{}', 'unticking removes the saved copy');

    await page.selectOption('#cvLang', 'ar');
    ok(await page.inputValue('[data-name="personal.name"]') === '', 'Arabic version is separate');
    ok(await page.getAttribute('#cv', 'dir') === 'rtl' && await page.getAttribute('html', 'dir') === 'ltr', 'CV language is independent of the interface');
    await page.click('#copyOther');
    ok(await page.inputValue('[data-name="personal.name"]') === 'Saved Chef', 'details copied between languages');
    await fill(page, 'personal.name', 'الاسم بالعربية');
    await page.click('#uiLang');
    ok(await page.getAttribute('html', 'dir') === 'rtl' && await page.inputValue('[data-name="personal.name"]') === 'الاسم بالعربية', 'interface switch keeps the data');

    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#export')]);
    const backup = fs.readFileSync(await dl.path(), 'utf8');
    ok(/-backup\.json$/.test(dl.suggestedFilename()) && backup.includes('الاسم بالعربية') && backup.includes('Saved Chef'), 'backup holds both languages');
    const [txt] = await Promise.all([page.waitForEvent('download'), page.click('#text')]);
    ok(fs.readFileSync(await txt.path(), 'utf8').includes('الاسم بالعربية'), 'text download');

    await page.click('#erase');
    ok(await page.inputValue('[data-name="personal.name"]') === '' && await stored(page) === '{}', 'delete all');
    await page.setInputFiles('#file', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(backup) });
    await page.waitForFunction(() => document.querySelector('[data-name="personal.name"]').value !== '');
    ok(await page.inputValue('[data-name="personal.name"]') === 'الاسم بالعربية', 'backup restores');
    await page.setInputFiles('#file', { name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('{"not":"ours"}') });
    await page.waitForFunction(() => document.getElementById('status').getAttribute('data-key') === 'importBad');
    ok(await page.inputValue('[data-name="personal.name"]') === 'الاسم بالعربية', 'a wrong file changes nothing');

    await page.evaluate(() => { window.print = () => { window.printedTitle = document.title; dispatchEvent(new Event('afterprint')); }; });
    await page.click('#print');
    ok(/CV-ar$/.test(await page.evaluate(() => window.printedTitle)), 'print button, with a useful file name');
    ok(page.errors.length === 0, 'no console errors in the data flow ' + page.errors.join(' / '));
    await ctx.close();
  }

  // A long career flows onto more pages without losing entries.
  {
    const M = require('../js/model.js');
    const long = M.emptyState();
    long.versions.en.personal.name = 'Long Career';
    for (let i = 1; i <= 12; i++) long.versions.en.experience.push(Object.assign(M.emptyItem('experience'),
      { title: 'Position ' + i, employer: 'Employer ' + i, startYear: String(2000 + i), endYear: String(2001 + i), achievements: 'Duty one\nDuty two\nDuty three\nDuty four' }));
    const page = await open('en', 1280);
    await page.setInputFiles('#file', { name: 'long.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(long)) });
    await page.waitForFunction(() => document.querySelectorAll('#cv .entry').length === 12);
    const pdf = await page.pdf({ preferCSSPageSize: true });
    ok((pdf.toString('latin1').match(/\/Type\s*\/Page\b/g) || []).length >= 2, 'long CV prints on several pages');
    if (shots) fs.writeFileSync(path.join(shots, 'long.pdf'), pdf);
    await page.context().close();
  }

  // Storage blocked by the browser: the builder must still work.
  {
    const ctx = await browser.newContext();
    await ctx.addInitScript(() => Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } }));
    const page = await open('en', 1280, ctx);
    await fill(page, 'personal.name', 'No Storage');
    await page.click('#save');
    ok(!(await page.isChecked('#save')) && (await page.textContent('#status')).includes('did not allow'), 'says when saving is impossible');
    ok((await page.textContent('#cv h1')) === 'No Storage' && page.errors.length === 0, 'works without storage');
    await ctx.close();
  }

  await require('./templates.js').run({ browser, base, ok, shots, fill, press, reveal });

  await browser.close();
  server.close();
  console.log('passes', passes, 'failures', failures);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
