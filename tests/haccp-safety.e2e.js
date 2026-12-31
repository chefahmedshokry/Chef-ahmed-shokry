'use strict';
// Data-safety behaviour of the local HACCP logbook in a real browser: tabs, import, corrupt storage,
// review, corrective actions, limits, deletion, print and CSV. No server, no database.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const url = 'file://' + path.resolve(__dirname, '..', 'haccp-records.html');
const KEY = 'chefAhmed.haccpRecords.v2';
let failures = 0, passes = 0;
const check = (name, ok) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };
const OTHER = 'Other / أخرى / أخرى';

(async () => {
  const browser = await chromium.launch();
  try {
    const context = await browser.newContext({ acceptDownloads: true });
    const errors = [];
    let answers = [], accept = true;
    const open = async () => {
      const p = await context.newPage();
      p.on('pageerror', e => errors.push(e.message));
      p.on('dialog', d => (d.type() === 'prompt' ? (answers.length ? d.accept(answers.shift()) : d.dismiss()) : accept ? d.accept() : d.dismiss()));
      await p.goto(url);
      return p;
    };
    const stored = p => p.evaluate(k => (JSON.parse(localStorage.getItem(k)) || { rows: [] }).rows, KEY);
    const status = p => p.textContent('#hStatus');
    const add = async (p, extra = {}, type = OTHER) => {
      await p.selectOption('#hType', type);
      const values = { hTime: '00:05', hOutlet: 'Main', hStation: 'Hot', hArea: 'Store', hBy: 'Operator', ...extra };
      for (const [id, v] of Object.entries(values)) {
        const tag = await p.$eval('#' + id, e => e.tagName);
        if (tag === 'SELECT') await p.selectOption('#' + id, v); else await p.fill('#' + id, v);
      }
      await p.click('#haccpForm button[type=submit]');
    };
    const act = async (p, label, ...replies) => { answers = replies; await p.locator('#hRows button', { hasText: label }).first().click(); };

    // defaults (H4)
    const a = await open();
    for (const id of ['hResult', 'hUnit', 'hShift', 'hDisposition']) check('nothing pre-selected: ' + id, await a.inputValue('#' + id) === '');

    // two tabs (C3)
    const b = await open();
    await a.check('#hLocal'); await b.check('#hLocal');
    await add(a, { hNotes: 'from tab A' });
    await add(b, { hNotes: 'from tab B' });
    check('two tabs keep both records', (await stored(a)).map(r => r.notes).sort().join() === 'from tab A,from tab B');
    await add(a, { hNotes: 'from tab A' });
    check('identical record refused', (await status(a)).includes('identical') && (await stored(a)).length === 2);

    // review (H5) and stale tab
    await act(a, 'Local review', 'Operator');
    check('recorder cannot review own record', (await status(a)).includes('cannot review') && (await stored(a)).every(r => r.state === 'pending'));
    await act(a, 'Local review', 'Chef Manager');
    check('another person can acknowledge', (await stored(a)).filter(r => r.state === 'reviewed').length === 1);
    await add(b, { hNotes: 'third' });
    check('a stale tab does not undo the review', (await stored(b)).filter(r => r.state === 'reviewed').length === 1 && (await stored(b)).length === 3);

    // import adds, never replaces (C4, H6)
    const before = await stored(a);
    const load = async (p, body) => {
      await p.evaluate(() => { document.getElementById('hStatus').textContent = ''; });
      await p.setInputFiles('#hFile', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(body) });
      await p.waitForFunction(() => document.getElementById('hFile').value === '' && document.getElementById('hStatus').textContent !== '');
    };
    const pack = rows => JSON.stringify({ app: 'chef-ahmed-haccp-records', version: 2, rows });
    await load(a, pack([]));
    check('an empty backup removes nothing', (await stored(a)).length === before.length);
    await load(a, pack([{ ...before[0], notes: 'tampered', state: 'void' }, { id: 'N1', recordId: 'N1', state: 'void', voidReason: 'wrong entry', date: '2026-12-01', supervisor: 'Boss', reading: 0 }]));
    let rows = await stored(a);
    check('import adds only new records', rows.length === before.length + 1);
    check('existing record is not overwritten by a backup', rows.find(r => r.id === before[0].id).notes === before[0].notes);
    const n1 = rows.find(r => r.id === 'N1');
    check('voided stays voided, names are marked unverified, numeric zero kept', n1.state === 'void' && n1.voidReason === 'wrong entry' && n1.supervisor === 'Unverified: Boss' && n1.reading === '0');
    await load(a, pack([{ id: 'L', recordId: 'L', item: 'x'.repeat(201) }]));
    check('over-long field rejects the backup instead of truncating', (await status(a)).includes('rejected') && (await stored(a)).length === rows.length);

    // limits and results (H3)
    const receiving = 'Receiving & supplier approval / استلام واعتماد الموردين';
    const rec = { hSupplier: 'S', hItem: 'Fish', hLot: 'L1', hDelivery: 'D1', hReading: '25', hLimit: '≤5', hMethod: 'probe', hResult: 'Compliant / مطابق' };
    let count = rows.length;
    await add(a, rec, receiving);
    check('receiving 25 against ≤5 cannot be Compliant', (await status(a)).includes('outside') && (await stored(a)).length === count);
    await add(a, { hItem: 'Soup', hReading: '3', hUnit: '°C', hLimit: '≤5', hResult: 'Observation / ملاحظة', hEquipment: 'B', hInstrument: 'P', hParameter: 'c', hMethod: 'm', hCheckTime: '00:05', hStart: 'abc', hEnd: '3' }, 'Cooling / blast chilling / التبريد ومبرد الصدمات');
    check('cooling start=abc refused', (await status(a)).includes('numeric start') && (await stored(a)).length === count);
    await add(a, { hDate: '2999-01-01' });
    check('future date refused', (await status(a)).includes('future') && (await stored(a)).length === count);
    await add(a, { hPrepared: '2026-01-02T10:00', hDiscard: '2026-01-01T10:00' });
    check('discard before preparation refused', (await stored(a)).length === count);

    // corrective action life cycle (H12, M11)
    await a.evaluate(() => document.getElementById('haccpForm').reset());
    await a.waitForFunction(() => document.getElementById('hDate').value !== '');
    await add(a, { hResult: 'Deviation / انحراف', hDisposition: 'Not applicable / لا ينطبق', hNotes: 'no product involved', hAction: 'isolated', hRoot: 'seal', hAuthority: 'QA', hActionOwner: 'Owner Person', hActionDue: '2030-01-01T10:00', hFollow: '2030-01-02T10:00', hEvidence: 'E1' });
    rows = await stored(a);
    const dev = () => stored(a).then(r => r.find(x => x.notes === 'no product involved' && !x.supersededBy));
    check('deviation without a product is accepted with an explanation', (await dev()) && (await dev()).capaStatus === 'open');
    const capa = 'Advance corrective action';
    await act(a, capa, 'Chef', 'door seal failed');
    check('CAPA open -> in progress', (await dev()).capaStatus === 'in_progress');
    await act(a, capa, 'Operator', 'looks fine now');
    check('recorder cannot verify', (await dev()).capaStatus === 'in_progress');
    await act(a, capa, 'Verifier', 'three readings in range');
    check('CAPA verified', (await dev()).capaStatus === 'verified');
    await act(a, capa, 'Verifier', 'closing myself');
    check('verifier cannot close', (await dev()).capaStatus === 'verified');
    await act(a, capa, 'Manager', 'reviewed and closed');
    check('CAPA closed with full history', (await dev()).capaStatus === 'closed' && (await dev()).capaLog.split('\n').length === 3);

    // correction supersedes the original and does not copy reviewer identity (H10, H12, M10)
    await act(a, 'Create linked correction');
    check('correction form starts without reviewer names', await a.inputValue('#hVerified') === '' && await a.inputValue('#hSupervisor') === '' && await a.inputValue('#hAuthority') === '');
    await a.evaluate(() => document.getElementById('haccpForm').reset());
    await add(a, { hNotes: 'after clearing the form' });
    check('clearing the form cancels the correction link', (await stored(a)).find(r => r.notes === 'after clearing the form').amendmentOf === '');

    // print holds every record and audit field, whatever the filter (H9)
    await a.fill('#hSearch', 'zzzz-no-match');
    await a.evaluate(() => window.dispatchEvent(new Event('beforeprint')));
    const printed = await a.textContent('#hPrintAll');
    check('print includes all records, void reason and CAPA log despite a filter', (await stored(a)).every(r => printed.includes(r.recordId)) && printed.includes('voidReason: wrong entry') && printed.includes('capaLog: in_progress'));
    await a.fill('#hSearch', '');

    // CSV (M9)
    await add(a, { hNotes: '=1+1', hQty: '-18' });
    const [dl] = await Promise.all([a.waitForEvent('download'), a.click('#hCsv')]);
    const csv = fs.readFileSync(await dl.path(), 'utf8');
    check('formula is neutralised and a negative number is unchanged', csv.includes("\"'=1+1\"") && csv.includes('"-18"'));

    // delete keeps protected records (H11), and another tab does not resurrect the deleted ones
    const protectedIds = (await stored(a)).filter(r => r.state !== 'pending' || r.capaLog).map(r => r.id).sort();
    await a.click('#hDeleteAll');
    await add(b, { hNotes: 'after delete' });
    const left = await stored(b);
    check('reviewed, voided and CAPA records survive delete', protectedIds.every(id => left.some(r => r.id === id)));
    check('deleted records stay deleted in the other tab', left.length === protectedIds.length + 1);
    // review findings: imported evidence is kept, and imported deviations are not deletable
    await load(b, pack([{ id: 'I1', recordId: 'I1', state: 'reviewed', verified: 'Chef Manager', reviewedAt: '2026-12-01 10:00', result: 'Deviation / انحراف', capaStatus: 'open', date: '2026-12-01' }]));
    check('the earlier reviewer and time are kept as imported evidence', (await stored(b)).find(r => r.id === 'I1').importedReview === 'Chef Manager | 2026-12-01 10:00');
    await b.click('#hDeleteAll');
    check('an imported reviewed deviation survives delete', (await stored(b)).some(r => r.id === 'I1'));
    check('no script errors', errors.length === 0 || (console.log(errors), false));
    await context.close();

    // unreadable storage is preserved (H7)
    for (const bad of ['{not json', '{"version":9,"rows":[1]}']) {
      const c = await browser.newContext();
      const p = await c.newPage();
      await p.goto(url);
      await p.evaluate(([k, v]) => localStorage.setItem(k, v), [KEY, bad]);
      await p.reload();
      await p.check('#hLocal');
      const kept = await p.evaluate(k => Object.keys(localStorage).filter(x => x.startsWith(k + '.unreadable.')).map(x => localStorage.getItem(x)), KEY);
      check('unreadable storage is kept before anything is written: ' + bad, kept.includes(bad));
      await c.close();
    }

    // Arabic link label (L14) and a split export that can be imported again (L12)
    {
      const c = await browser.newContext({ acceptDownloads: true });
      const p = await c.newPage();
      p.on('dialog', d => d.accept());
      await p.goto(url + '?lang=ar');
      const big = n => JSON.stringify({ app: 'chef-ahmed-haccp-records', version: 2, rows: Array.from({ length: 1600 }, (_, i) => ({ id: n + i, recordId: n + i, amendmentOf: i ? '' : 'X', notes: 'x'.repeat(1200), action: 'y'.repeat(1200) })) });
      const load = async body => {
        await p.evaluate(() => { document.getElementById('hStatus').textContent = ''; });
        await p.setInputFiles('#hFile', { name: 'b.json', mimeType: 'application/json', buffer: Buffer.from(body) });
        await p.waitForFunction(() => document.getElementById('hFile').value === '' && document.getElementById('hStatus').textContent !== '', null, { timeout: 60000 });
      };
      await load(big('a'));
      await load(big('b'));
      check('the correction link is labelled in Arabic', (await p.textContent('#hRows')).includes('يصحح: X'));
      const files = [];
      p.on('download', d => files.push(d));
      await p.click('#hJson');
      for (let i = 0; i < 100 && files.length < 2; i++) await p.waitForTimeout(100);
      await p.waitForTimeout(500);
      const parts = await Promise.all(files.map(async d => fs.readFileSync(await d.path(), 'utf8')));
      check('a large export is split into importable parts holding every record', parts.length >= 2 && parts.every(t => Buffer.byteLength(t) <= 5 * 1024 * 1024) && parts.reduce((n, t) => n + JSON.parse(t).rows.length, 0) === 3200);
      await c.close();
    }

    // leaving with unsaved records asks first (H8)
    const c = await browser.newContext();
    const p = await c.newPage();
    await p.goto(url);
    const risky = () => p.evaluate(() => { const e = new Event('beforeunload', { cancelable: true }); window.dispatchEvent(e); return e.defaultPrevented; });
    check('no warning with nothing entered', !(await risky()));
    await p.selectOption('#hType', OTHER);
    for (const [id, v] of [['#hOutlet', 'M'], ['#hStation', 'H'], ['#hArea', 'A'], ['#hBy', 'O']]) await p.fill(id, v);
    await p.click('#haccpForm button[type=submit]');
    check('warning when an unsaved record would be lost', await risky());
    await p.check('#hLocal');
    check('no warning once saved', !(await risky()));
    await c.close();

    // M17: the device logbook opens without a connection
    // service workers need http, so the files are served locally for this part
    const files = require('fs'), root = path.resolve(__dirname, '..');
    const server = require('http').createServer((req, res) => {
      const file = path.join(root, path.normalize(decodeURIComponent(req.url.split('?')[0])));
      if (!file.startsWith(root + path.sep) || !files.existsSync(file) || !files.statSync(file).isFile()) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'content-type': { '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml' }[path.extname(file)] || 'text/html; charset=utf-8' });
      res.end(files.readFileSync(file));
    });
    await new Promise(r => server.listen(0, '127.0.0.1', r));
    const off = await browser.newContext(), q = await off.newPage();
    await q.goto(`http://127.0.0.1:${server.address().port}/haccp-records.html`);
    await q.evaluate(() => navigator.serviceWorker.ready);
    await off.setOffline(true);
    await q.reload();
    check('the device logbook reopens offline, styled', await q.locator('#haccpForm').count() === 1 && await q.evaluate(() => [...document.styleSheets].some(x => x.href && x.href.endsWith('library.css') && x.cssRules.length > 0)));
    await off.close(); server.close();
  } finally {
    await browser.close();
  }
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
