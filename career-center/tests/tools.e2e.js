/* Browser tests for every Career Center page: navigation, language, layout, privacy,
   saving, backups, downloads and printing. Serves the repository locally with the headers from vercel.json.
   Usage: node career-center/tests/tools.e2e.js */
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff': 'font/woff', '.png': 'image/png', '.jpg': 'image/jpeg' };
const RULES = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'))).headers;
// Same rule matching as Vercel: each rule applies to the paths its source pattern matches.
const headersFor = p => Object.fromEntries(RULES.filter(r => new RegExp('^' + r.source + '$').test(p)).flatMap(r => r.headers).map(h => [h.key, h.value]));
const PAGES = ['index', 'professional-profile', 'portfolio', 'cover-letter', 'interview-prep', 'job-tracker', 'job-opportunities'];
const NAV = ['index.html', 'professional-profile.html', 'portfolio.html', 'cover-letter.html', 'interview-prep.html', 'job-tracker.html', 'job-opportunities.html', '../index.html'];
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==', 'base64');

let passes = 0, failures = 0, group = '';
function ok(cond, name) { if (cond) passes++; else { failures++; console.log('FAIL', group, name); } }

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  let file = path.join(ROOT, p);
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!file.startsWith(ROOT + path.sep) || !fs.existsSync(file)) { res.writeHead(404, headersFor(p)); return res.end(); }
  res.writeHead(200, Object.assign({ 'Content-Type': MIME[path.extname(file)] || 'text/plain' }, headersFor(p)));
  fs.createReadStream(file).pipe(res);
});

let browser, base, origin;
async function open(name, opts) {
  opts = opts || {};
  const ctx = opts.context || await browser.newContext({ viewport: { width: opts.width || 1280, height: 800 }, acceptDownloads: true });
  const page = await ctx.newPage();
  page.errors = []; page.foreign = []; page.missing = []; page.dialogs = [];
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') page.errors.push(m.text()); });
  page.on('pageerror', e => page.errors.push(e.message));
  page.on('request', r => { if (!/^(data|blob):/.test(r.url()) && !r.url().startsWith(origin)) page.foreign.push(r.url()); });
  page.on('response', r => { if (r.status() >= 400) page.missing.push(r.url()); });
  page.answer = 'Test Chef';
  page.on('dialog', d => { page.dialogs.push(d.message()); d.accept(d.type() === 'prompt' ? page.answer : undefined); });
  await page.goto(base + name + '.html' + (opts.query || ''));
  return page;
}
async function download(page, selector) {
  const [d] = await Promise.all([page.waitForEvent('download', { timeout: 5000 }), page.click(selector)]);
  return fs.readFileSync(await d.path(), 'utf8');
}
const upload = (page, selector, data) => page.setInputFiles(selector, { name: 'backup.json', mimeType: 'application/json', buffer: Buffer.from(typeof data === 'string' ? data : JSON.stringify(data)) });
const status = async page => { await page.waitForTimeout(80); return page.textContent('#status'); };
const toggle = page => page.click(await_id(page));
function await_id(page) { return page.url().includes('/index.html') ? '#uiLang' : '#language'; }
const stored = (page, key) => page.evaluate(k => localStorage.getItem(k), key);
async function printed(page) {
  await page.emulateMedia({ media: 'print' });
  const info = await page.evaluate(() => {
    const seen = n => n.getClientRects().length && getComputedStyle(n).visibility !== 'hidden';
    const clipped = [...document.querySelectorAll('textarea, .letter-print')].filter(seen).filter(n => n.scrollHeight > n.clientHeight + 4).length;
    return { text: document.body.innerText, clipped };
  });
  await page.emulateMedia({ media: null });
  return info;
}

async function common() {
  for (const name of PAGES) for (const lang of ['en', 'ar']) for (const width of [320, 390, 768, 1280]) {
    group = `[${name} ${lang} ${width}]`;
    const page = await open(name, { width, query: '?lang=' + lang });
    const info = await page.evaluate(() => {
      const links = [...document.querySelectorAll('.top nav a')];
      return {
        dir: document.documentElement.dir, lang: document.documentElement.lang,
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        nav: links.map(a => a.getAttribute('href').split('?')[0]),
        current: [...document.querySelectorAll('.top nav a[aria-current=page]')].map(a => a.getAttribute('href').split('?')[0]),
        small: links.filter(a => a.getBoundingClientRect().height < 40).length,
        labels: links.map(a => a.innerText),
        // Visible English left in an Arabic page. Brand names, portals and formats are expected.
        english: [...document.querySelectorAll('main :is(h1,h2,h3,p,button,summary,.eyebrow,label > span,option)')]
          .filter(n => n.getClientRects().length && !n.closest('[lang=en], #cv, .card h3'))
          .map(n => n.innerText.trim()).filter(s => /[A-Za-z]{3}/.test(s) && !/[؀-ۿ]/.test(s))
      };
    });
    ok(info.lang === lang && info.dir === (lang === 'ar' ? 'rtl' : 'ltr'), `opens in the requested language and direction (got ${info.lang} ${info.dir})`);
    ok(info.overflow <= 0, 'no horizontal overflow: ' + info.overflow);
    ok(JSON.stringify(info.nav) === JSON.stringify(NAV), 'same navigation on every page');
    ok(info.current.length === 1 && info.current[0] === name + '.html', 'current page is marked');
    ok(info.small === 0, 'navigation links are tall enough to tap: ' + info.small);
    ok(info.labels.every(s => (lang === 'ar') === /[؀-ۿ]/.test(s)), 'navigation shows one language: ' + info.labels[0]);
    if (lang === 'ar') ok(!info.english.length, 'untranslated text: ' + info.english.slice(0, 5).join(' | '));
    if (width === 1280) {
      for (const href of info.nav) ok(fs.existsSync(path.join(ROOT, 'career-center', href)), 'link target exists: ' + href);
      await toggle(page);
      const other = lang === 'ar' ? 'en' : 'ar';
      ok(await page.getAttribute('html', 'lang') === other && await page.getAttribute('html', 'dir') === (other === 'ar' ? 'rtl' : 'ltr'), 'language button switches language and direction');
      ok(await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) <= 0, 'no overflow after switching');
      await Promise.all([page.waitForEvent('load'), page.click('.top nav a[href^="job-tracker.html"]')]);
      ok(await page.getAttribute('html', 'lang') === other, 'language is kept on the next page');
      ok(await page.evaluate(() => localStorage.length) === 0, 'choosing a language stores nothing');
    }
    ok(!page.errors.length, 'console errors: ' + page.errors.slice(0, 2));
    ok(!page.foreign.length, 'no requests to other servers: ' + page.foreign[0]);
    ok(!page.missing.length, 'no missing files: ' + page.missing[0]);
    await page.context().close();
  }
  group = '[main library]';
  for (const lang of ['ar', 'en']) {
    const from = await open('cover-letter', { query: '?lang=' + lang });
    await Promise.all([from.waitForEvent('load'), from.click('.top nav a[href^="../index.html"]')]);
    ok(new URL(from.url()).pathname === '/index.html' && await from.getAttribute('html', 'lang') === lang, 'main library opens in the same language: ' + lang);
    await from.context().close();
  }
  group = '[site language]';
  const page = await open('job-tracker');
  await page.evaluate(() => localStorage.setItem('cas-lang', 'ar'));
  await page.reload();
  ok(await page.getAttribute('html', 'lang') === 'ar', 'follows the language chosen on the main site');
  await page.click('#language');
  ok(await stored(page, 'cas-lang') === 'en', 'updates the site choice when one already exists');
  await page.context().close();
}

const PROFILE = { name: 'Test Chef', headline: 'Sous Chef', email: 'chef@example.com', phone: '+20 100 000 0000', location: 'Cairo', summary: 'Summary line.', experience: 'Sous Chef | Grand Hotel | Dubai | 2022–present | Led 20 cooks', cuisines: 'Egyptian, French', certifications: 'HACCP | Body | 2020', languages: 'Arabic — Native' };

async function profile() {
  group = '[professional-profile]';
  let page = await open('professional-profile');
  for (const [k, v] of Object.entries(PROFILE)) await page.fill(`[name=${k}]`, v);
  ok(await stored(page, 'chefCareerCenter.professionalProfile.v1') === null, 'nothing saved without consent');
  await page.check('#save');
  await page.reload();
  ok(await page.inputValue('[name=name]') === 'Test Chef' && await page.isChecked('#save'), 'saved profile returns after reload');
  const json = JSON.parse(await download(page, '#export'));
  ok(json.app === 'chef-career-profile' && json.profile.experience === PROFILE.experience, 'backup holds the profile');
  ok((await download(page, '#download')).includes('Professional headline\nSous Chef'), 'TXT download (English)');
  await page.click('#language');
  const ar = await download(page, '#download');
  ok(ar.includes('المسمى أو العنوان المهني\nSous Chef') && !ar.includes('Professional headline'), 'TXT download uses Arabic headings');
  await page.click('#language');
  await page.click('#clear');
  ok(await page.inputValue('[name=name]') === '' && await stored(page, 'chefCareerCenter.professionalProfile.v1') === null, 'clear removes form and saved copy');
  await upload(page, '#file', json);
  await page.waitForTimeout(100);
  ok(await page.inputValue('[name=summary]') === 'Summary line.', 'backup import restores');
  await upload(page, '#file', '{"app":"other"}');
  ok(/Invalid/.test(await status(page)) && await page.inputValue('[name=name]') === 'Test Chef', 'foreign file rejected');
  await upload(page, '#file', { app: 'chef-career-profile', version: 1, profile: { name: 'Second' } });
  await page.waitForTimeout(100);
  ok(await page.inputValue('[name=name]') === 'Second' && await page.inputValue('[name=summary]') === '', 'import replaces the profile without keeping old fields');
  ok(!page.errors.length, 'console errors: ' + page.errors[0]);

  group = '[integration]';
  await page.check('#save');
  await upload(page, '#file', { app: 'chef-career-profile', version: 1, profile: PROFILE });
  await page.waitForTimeout(100);
  const context = page.context();
  const cv = await open('index', { context });
  await cv.click('#importProfile');
  await cv.waitForTimeout(100);
  const preview = await cv.textContent('#cv');
  ['Test Chef', 'chef@example.com', 'Grand Hotel', 'HACCP', 'Egyptian', 'Summary line.'].forEach(s => ok(preview.includes(s), 'profile reaches the CV: ' + s));
  await cv.click('#importProfile');
  await cv.waitForTimeout(100);
  ok((await cv.textContent('#cv')).split('Grand Hotel').length === 2, 'second CV import adds no duplicates');
  const letter = await open('cover-letter', { context });
  await letter.fill('#name', 'Kept Name');
  await letter.click('#importProfile');
  ok(await letter.inputValue('#name') === 'Kept Name', 'cover letter import keeps existing entries');
  ok(await letter.inputValue('#role') === 'Sous Chef' && await letter.inputValue('#location') === 'Cairo', 'profile reaches the cover letter');
  ok((await letter.inputValue('#experience')).includes('Grand Hotel') && !(await letter.inputValue('#experience')).includes('|'), 'experience is readable text, without separators: ' + await letter.inputValue('#experience'));
  ok((await letter.inputValue('#strengths')).includes('Egyptian'), 'skills reach the cover letter');
  await context.close();
}

async function coverLetter() {
  group = '[cover-letter]';
  const page = await open('cover-letter');
  await page.click('#generate');
  ok(/Please enter/.test(await status(page)), 'asks for the required fields');
  await page.fill('#name', 'Test Chef'); await page.fill('#role', 'Sous Chef'); await page.fill('#employer', 'Grand Hotel');
  await page.click('#generate');
  let text = await page.inputValue('#letter');
  ok(text.includes('Dear Hiring Manager,') && !/\n\n\n/.test(text), 'no empty gaps without a manager name');
  await page.fill('#manager', 'Ms Jane Smith');
  await page.click('#generate');
  text = await page.inputValue('#letter');
  ok(text.includes('Dear Ms Jane Smith,') && !text.includes('،') && !text.includes('Dear Hiring Manager'), 'manager is greeted once, with English punctuation');
  ok(await stored(page, 'chefCareerCenter.coverLetter.v1') === null, 'nothing saved without consent');
  await page.check('#save'); await page.reload();
  ok(await page.inputValue('#manager') === 'Ms Jane Smith', 'saved fields return');
  await page.click('#generate');
  ok((await download(page, '#download')).includes('Grand Hotel'), 'TXT download');
  await page.fill('#letter', Array.from({ length: 70 }, (_, i) => 'Printed line ' + (i + 1)).join('\n'));
  const p = await printed(page);
  ok(!p.clipped && p.text.includes('Printed line 70'), 'long letter prints in full');
  ok(!p.text.includes('Your letter'), 'screen heading is not printed on the letter');
  await page.emulateMedia({ media: 'print' });
  const pdf = (await page.pdf({ format: 'A4' })).toString('latin1');
  ok((pdf.match(/\/Type\s*\/Page[^s]/g) || []).length >= 2, 'long letter continues onto a second PDF page');
  await page.emulateMedia({ media: null });
  await page.click('#language');
  await page.fill('#manager', 'أحمد علي'); await page.click('#generate');
  ok((await page.inputValue('#letter')).includes('السيد/ة أحمد علي'), 'Arabic letter greets the manager');
  await page.click('#clear');
  ok(await page.inputValue('#name') === '' && await page.inputValue('#letter') === '' && await stored(page, 'chefCareerCenter.coverLetter.v1') === null, 'clear');
  ok(!page.errors.length, 'console errors: ' + page.errors[0]);
  await page.context().close();
}

async function portfolio() {
  group = '[portfolio]';
  const page = await open('portfolio');
  const add = async title => {
    await page.fill('#itemTitle', title);
    await page.setInputFiles('#photo', { name: 'a.png', mimeType: 'image/png', buffer: PNG });
    await page.click('#itemForm button[type=submit]');
    await page.waitForFunction(t => [...document.querySelectorAll('.item h3')].some(h => h.textContent === t), title);
    await page.waitForTimeout(60);
  };
  await page.check('#save');
  await add('First dish'); await add('Second dish'); await add('<b>Third</b>');
  const titles = () => page.$$eval('.item h3', n => n.map(x => x.textContent).join('|'));
  const before = await titles();
  await page.reload(); await page.waitForSelector('.item');
  ok(await titles() === before && await page.isChecked('#save'), 'saved items return in the same order: ' + await titles());
  const json = JSON.parse(await download(page, '#export'));
  ok(json.items.length === 3 && json.items[0].photo.startsWith('data:image/png;base64,'), 'backup holds items and photos');
  const share = await download(page, '#sharePortfolio');
  ok(share.includes('Test Chef') && share.includes('&lt;b&gt;Third&lt;/b&gt;') && !share.includes('<b>Third'), 'shareable file is escaped');
  await page.click('#language');
  ok((await download(page, '#sharePortfolio')).includes('<html lang="ar" dir="rtl">'), 'Arabic shareable file opens right to left');
  await page.click('#language');
  const bad = JSON.parse(JSON.stringify(json));
  bad.items[0].photo = 'data:image/png;base64,AAAA" onerror="alert(1)';
  await upload(page, '#file', bad);
  ok(/invalid/i.test(await status(page)), 'backup with code hidden in a photo is rejected');
  await upload(page, '#file', { app: 'chef-portfolio', version: 1, items: [json.items[2], json.items[0]] });
  await page.waitForTimeout(200);
  await page.reload(); await page.waitForSelector('.item');
  ok(await titles() === '<b>Third</b>|First dish' || await titles() === [json.items[2].title, json.items[0].title].join('|'), 'imported order is kept: ' + await titles());
  const p = await printed(page);
  ok(p.text.includes('First dish') && !/Add a portfolio item|Private by design/.test(p.text), 'print shows the portfolio only');
  await page.click('.item-actions button'); await page.waitForTimeout(150);
  ok(await page.locator('.item').count() === 1, 'delete');
  await page.click('#clear'); await page.waitForTimeout(150);
  await page.reload(); await page.waitForTimeout(300);
  ok(await page.locator('.item').count() === 0, 'clear removes saved items');
  ok(!page.errors.length, 'console errors: ' + page.errors[0]);
  ok(!page.foreign.length, 'no requests to other servers');
  await page.context().close();
}

async function tracker() {
  group = '[job-tracker]';
  const narrow = await open('job-tracker', { width: 320 });
  const word = 'W'.repeat(90);
  for (const id of ['#company', '#position', '#location', '#contact', '#notes']) await narrow.fill(id, word);
  await narrow.click('#submit');
  ok(await narrow.evaluate(() => document.documentElement.scrollWidth - window.innerWidth) <= 0, 'long names do not widen a phone screen');
  await narrow.context().close();
  const page = await open('job-tracker');
  const add = async (company, position) => { await page.fill('#company', company); await page.fill('#position', position); await page.click('#submit'); };
  await add('=HYPERLINK("http://x")', 'Sous Chef');
  await add('Grand Hotel', 'Head Chef');
  ok(await stored(page, 'chefCareerCenter.jobTracker.v1') === null, 'nothing saved without consent');
  await page.check('#save'); await page.reload();
  ok(await page.locator('.record').count() === 2, 'saved records return');
  const csv = await download(page, '#csv');
  ok(csv.includes('"\'=HYPERLINK(""http://x"")"') && csv.includes('"Grand Hotel"'), 'CSV cannot run spreadsheet formulas');
  const json = JSON.parse(await download(page, '#export'));
  ok(json.jobs.length === 2, 'JSON backup');
  await page.locator('[data-edit]').first().click();
  const company = await page.inputValue('#company');
  await page.fill('#position', 'Updated position');
  await page.click('#submit');
  ok(await page.locator('.record').count() === 2 && (await page.textContent('#records')).includes('Updated position'), 'editing updates the record instead of copying it');
  await page.locator('[data-edit]').first().click();
  ok(company && await page.inputValue('#company'), 'edit form is filled');
  await page.click('#language');
  ok(await page.textContent('#formTitle') === 'تعديل طلب التوظيف' && await page.textContent('#submit') === 'تحديث الطلب', 'edit labels stay while switching language');
  await page.click('#cancel'); await page.click('#language');
  await page.locator('[data-delete]').first().click();
  ok(await page.locator('.record').count() === 1, 'delete');
  page.dialogs.length = 0;
  await upload(page, '#file', json);
  await page.waitForTimeout(100);
  ok(page.dialogs.length === 1 && await page.locator('.record').count() === 2, 'import asks before replacing records');
  await upload(page, '#file', { jobs: [{ id: 'z', company: 'Odd', position: 'Chef', followDate: 5, appliedDate: {}, stage: 'nope' }, { id: 'y', company: 'Other', position: 'Chef' }] });
  await page.waitForTimeout(100);
  await page.reload(); await page.waitForTimeout(100);
  ok(await page.locator('.record').count() === 2 && !page.errors.length, 'a damaged backup cannot break the page: ' + page.errors[0]);
  await upload(page, '#file', 'not json');
  ok(/Invalid/.test(await status(page)), 'broken file rejected');
  await page.click('#clear');
  ok(await page.locator('.record').count() === 0 && await stored(page, 'chefCareerCenter.jobTracker.v1') === null, 'clear');
  await page.context().close();
  const context = await browser.newContext({ timezoneId: 'Africa/Cairo' });
  const night = await context.newPage();
  await night.clock.setFixedTime(new Date('2026-12-15T00:30:00+02:00'));
  await night.goto(base + 'job-tracker.html');
  await night.fill('#company', 'A'); await night.fill('#position', 'B'); await night.fill('#followDate', '2026-12-14'); await night.click('#submit');
  ok(await night.locator('.record.overdue').count() === 1, 'yesterday is overdue just after midnight in Cairo');
  await context.close();
}

async function interview() {
  group = '[interview-prep]';
  const page = await open('interview-prep');
  ok(await page.locator('.question').count() === 20, 'twenty questions');
  await page.selectOption('#position', 'commis'); await page.selectOption('#topic', 'safety');
  ok(await page.locator('.question').count() === Number(await page.textContent('#count')), 'filters and count agree');
  await page.selectOption('#position', 'all'); await page.selectOption('#topic', 'all');
  const answer = Array.from({ length: 30 }, (_, i) => 'Evidence line ' + (i + 1)).join('\n');
  await page.locator('.question textarea').first().fill(answer);
  await page.locator('.question select').first().selectOption('ready');
  ok(await page.textContent('#progress') === '1/20', 'progress');
  ok(await stored(page, 'chefCareerCenter.interviewPrep.v1') === null, 'nothing saved without consent');
  await page.check('#save'); await page.reload();
  ok(await page.locator('.question textarea').first().inputValue() === answer, 'saved answer returns');
  ok(JSON.parse(await download(page, '#export')).answers.q01.rating === 'ready', 'export');
  const p = await printed(page);
  ok(!p.clipped && p.text.includes('Evidence line 30'), 'long answers print in full');
  await page.emulateMedia({ media: null });
  ok(await page.locator('.question textarea').first().isVisible(), 'screen layout returns after printing');
  await page.click('#clear');
  ok(await page.textContent('#progress') === '0/20' && await stored(page, 'chefCareerCenter.interviewPrep.v1') === null, 'clear');
  ok(!page.errors.length, 'console errors: ' + page.errors[0]);
  await page.context().close();
}

async function opportunities() {
  group = '[job-opportunities]';
  const page = await open('job-opportunities');
  const shown = () => page.locator('.card:not([hidden])').count();
  ok(await shown() === 14, 'fourteen sources');
  await page.selectOption('#role', 'alllevels');
  ok(await shown() === 14, '"All levels" lists sources: ' + await shown());
  await page.selectOption('#role', 'all'); await page.selectOption('#country', 'egypt');
  ok(await shown() === 11, 'Egypt filter: ' + await shown());
  await page.fill('#search', 'wuzzuf');
  ok(await shown() === 1, 'search');
  ok((await page.textContent('#boardCards')).includes('Search Egypt jobs'), 'each platform keeps its own link text');
  const links = await page.$$eval('.card a', a => a.map(x => [x.href, x.target, x.rel]));
  ok(links.every(l => l[0].startsWith('https://') && l[1] === '_blank' && /noopener/.test(l[2]) && /noreferrer/.test(l[2])), 'external links are isolated');
  await page.context().close();
}

async function headers() {
  group = '[security headers]';
  const get = async p => (await fetch(origin + p)).headers;
  const strict = (await get('/career-center/index.html')).get('content-security-policy');
  ok(!/unsafe-inline|unsafe-eval/.test(strict) && /script-src 'self'(;|$)/.test(strict) && /connect-src 'none'/.test(strict) && /form-action 'none'/.test(strict), 'Career Center policy blocks inline code and all connections');
  for (const name of [...PAGES.map(p => '/career-center/' + p + '.html'), '/career-center/', '/career-center', '/career-center/js/app.js', '/career-center/nav.css']) {
    const h = await get(name);
    ok(h.get('content-security-policy') === strict, 'strict policy on ' + name);
    ok(h.get('x-content-type-options') === 'nosniff' && h.get('x-frame-options') === 'SAMEORIGIN' && h.get('referrer-policy') && h.get('permissions-policy'), 'other protections kept on ' + name);
  }
  const general = (await get('/index.html')).get('content-security-policy');
  ok(/script-src 'self' 'unsafe-inline'/.test(general), 'main site policy unchanged');
  for (const name of ['/', '/index.html', '/search.html', '/sauces-emulsions.html', '/404.html', '/career-centre.html', '/careers/x']) ok((await get(name)).get('content-security-policy') === general, 'main site policy on ' + name);
}

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  origin = 'http://127.0.0.1:' + server.address().port;
  base = origin + '/career-center/';
  browser = await chromium.launch();
  for (const part of [headers, common, profile, coverLetter, portfolio, tracker, interview, opportunities]) {
    try { await part(); }
    catch (e) { ok(false, part.name + ' stopped: ' + e.message.split('\n')[0]); }
  }
  await browser.close(); server.close();
  console.log('passes', passes, 'failures', failures);
  process.exit(failures ? 1 : 0);
})();
