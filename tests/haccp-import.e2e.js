'use strict';
// Behaviour of JSON backup import on the local HACCP logbook. Uses the browser only; no server, no database.
const { chromium } = require('playwright');
const path = require('path');
const url = 'file://' + path.resolve(__dirname, '..', 'haccp-records.html');

let failures = 0, passes = 0;
const check = (name, ok) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };
const backup = (rows, extra = {}) => JSON.stringify({ app: 'chef-ahmed-haccp-records', version: 2, rows, ...extra });
const row = (n, extra = {}) => ({ id: 'R' + n, recordId: 'R' + n, type: 'Supplier evaluation', date: '2026-12-01', station: 'S', ...extra });

(async () => {
  const browser = await chromium.launch();
  try {
    for (const lang of ['en', 'ar']) {
      const page = await browser.newPage();
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      let accept = true;
      page.on('dialog', d => (accept ? d.accept() : d.dismiss()));
      await page.goto(url + '?lang=' + lang);
      const invalid = lang === 'ar' ? 'نسخة غير صالحة' : 'Invalid backup';
      const status = () => page.textContent('#hStatus');
      const rows = () => page.locator('#hRows tr:has(td:nth-child(2))').count();
      const load = async body => {
        await page.evaluate(() => { document.getElementById('hStatus').textContent = ''; });
        await page.setInputFiles('#hFile', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(body) });
        await page.waitForFunction(() => document.getElementById('hStatus').textContent !== '', null, { timeout: 5000 });
      };
      const t = name => `[${lang}] ${name}`;

      await load(backup([row(1, { state: 'reviewed', reviewedAt: '2026-12-01T00:00:00Z', verified: 'Somebody', item: '<img src=x onerror="window.pwned=1">' })]));
      check(t('valid backup is imported'), await rows() === 1);
      const text = await page.textContent('#hRows');
      check(t('imported record is flagged as unverified'), text.includes('Imported — verification required'));
      check(t('earlier local review is not trusted'), !text.includes('Reviewed locally'));
      const expected = lang === 'ar' ? ['بانتظار المراجعة: 1', 'تمت المراجعة محليًا: 0'] : ['Pending: 1', 'Reviewed locally: 0'];
      const summary = await page.textContent('#hSummary');
      check(t('imported record is stored as pending, not reviewed'), expected.every(part => summary.includes(part)));
      check(t('no review, amend or void buttons on imported record'), await page.locator('#hRows button').count() === 0);
      check(t('markup in a backup is shown as text'), text.includes('<img src=x') && await page.locator('#hRows img').count() === 0 && await page.evaluate(() => !window.pwned));

      const rejected = {
        'not JSON': '{',
        'another application': backup([row(2)], { app: 'other' }),
        'unknown version': backup([row(2)], { version: 3 }),
        'rows is not a list': backup({}),
        'row is not an object': backup([['x']]),
        'duplicate id': backup([row(2), row(2, { recordId: 'R3' })]),
        'duplicate record id': backup([row(2), row(3, { recordId: 'R2' })]),
        'more than 10000 rows': backup(Array.from({ length: 10001 }, (_, i) => ({ id: 'n' + i, recordId: 'n' + i }))),
      };
      for (const [name, body] of Object.entries(rejected)) {
        await load(body);
        check(t('rejected: ' + name), (await status()).includes(invalid) && await rows() === 1);
      }
      await load(' '.repeat(5 * 1024 * 1024 + 1));
      check(t('rejected: file over 5 MB'), (await status()).includes(lang === 'ar' ? '5 ميجابايت' : '5 MB') && await rows() === 1);

      accept = false;
      await page.setInputFiles('#hFile', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(backup([row(4), row(5)])) });
      await page.waitForFunction(() => document.getElementById('hFile').value === '');
      check(t('cancelling the confirmation keeps current records'), await rows() === 1);
      check(t('no script errors'), errors.length === 0);
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
