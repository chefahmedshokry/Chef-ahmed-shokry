'use strict';
// Evidence reference and effectiveness verification: up to 300 characters are kept whole,
// longer input is rejected with a message. Browser only; no server, no database.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const url = 'file://' + path.resolve(__dirname, '..', 'haccp-records.html');

let failures = 0, passes = 0;
const check = (name, ok) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };
const KEY = 'chefAhmed.haccpRecords.v2';
const text = n => ('شهادة-' + 'x'.repeat(n)).slice(0, n - 1) + 'Z'; // mixed script, marked last character
const fields = { evidence: ['#hEvidence', 'Evidence reference', 'مرجع الدليل'], effectiveness: ['#hEffectiveness', 'Effectiveness verification', 'التحقق من الفاعلية'] };

(async () => {
  const browser = await chromium.launch();
  try {
    for (const lang of ['en', 'ar']) {
      for (const [field, [selector, en, ar]] of Object.entries(fields)) {
        const context = await browser.newContext({ acceptDownloads: true });
        const page = await context.newPage();
        const errors = [];
        page.on('pageerror', e => errors.push(e.message));
        page.on('dialog', d => d.accept());
        await page.goto(url + '?lang=' + lang);
        await page.check('#hLocal');
        const t = name => `[${lang}] ${field}: ${name}`;
        const stored = () => page.evaluate(k => JSON.parse(localStorage.getItem(k)).rows, KEY);
        const status = () => page.textContent('#hStatus');
        const fill = async value => {
          await page.evaluate(() => { document.getElementById('hStatus').textContent = ''; });
          await page.selectOption('#hType', 'Other / أخرى / أخرى'); // only the common fields are required
          for (const [id, v] of [['#hTime', '00:05'], ['#hOutlet', 'Main kitchen'], ['#hStation', 'Hot'], ['#hArea', 'Store'], ['#hBy', 'Operator']]) await page.fill(id, v);
          await page.fill(selector, value);
          await page.click('#haccpForm button[type=submit]');
        };

        check(t('the browser does not cut input silently'), await page.getAttribute(selector, 'maxlength') === null);
        let saved = 0;
        for (const n of [200, 201, 300]) {
          await fill(text(n));
          const rows = await stored();
          check(t(`${n} characters are saved whole`), rows.length === ++saved && rows[saved - 1][field] === text(n));
        }
        for (const n of [301, 1000]) {
          await fill(text(n));
          const message = await status();
          check(t(`${n} characters are rejected`), (await stored()).length === saved);
          check(t(`${n} characters: message names field, length and limit`), message.includes(lang === 'ar' ? ar : en) && message.includes(String(n)) && message.includes('300'));
          check(t(`${n} characters: typed text stays in the form`), await page.inputValue(selector) === text(n));
        }
        await page.reload();
        check(t('values are unchanged after reload'), JSON.stringify((await stored()).map(r => r[field].length)) === '[200,201,300]'
          && (await page.textContent('#hRows')).includes(text(300)));

        const [download] = await Promise.all([page.waitForEvent('download'), page.click('#hJson')]);
        const exported = fs.readFileSync(await download.path(), 'utf8');
        const load = async body => {
          await page.evaluate(() => { document.getElementById('hStatus').textContent = ''; });
          await page.setInputFiles('#hFile', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(body) });
          await page.waitForFunction(() => document.getElementById('hStatus').textContent !== '', null, { timeout: 5000 });
        };
        await load(exported);
        check(t('export then import keeps 200, 201 and 300 characters'), JSON.stringify((await stored()).map(r => r[field]).sort()) === JSON.stringify([200, 201, 300].map(text).sort()));
        const before = JSON.stringify(await stored());
        const oversized = JSON.parse(exported);
        oversized.rows[1][field] = text(301);
        await load(JSON.stringify(oversized));
        check(t('a backup with 301 characters is rejected whole'), JSON.stringify(await stored()) === before);
        check(t('import message names field and limit'), (await status()).includes(lang === 'ar' ? ar : en) && (await status()).includes('300'));

        // A value already on the device is never shortened, even if it is over the limit.
        await page.evaluate(([k, f, v]) => { const d = JSON.parse(localStorage.getItem(k)); d.rows[0][f] = v; localStorage.setItem(k, JSON.stringify(d)); }, [KEY, field, text(350)]);
        await page.reload();
        await page.check('#hLocal');
        check(t('stored over-limit value is preserved'), (await stored()).some(r => r[field] === text(350)));
        check(t('no script errors'), errors.length === 0);
        await context.close();
      }
    }
  } finally {
    await browser.close();
  }
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
