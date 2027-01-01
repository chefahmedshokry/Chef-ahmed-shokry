'use strict';
// haccp-central.html in a real browser against a real, disposable PostgreSQL with all migrations.
// SIMULATED: the transport (supabase-js, PostgREST, Supabase Auth). A stand-in library turns the page's
// calls into SQL run as the "authenticated" role, so database rules and RLS are real, the network is not.
// Starts its own database through tools/test_haccp_central.sh.
if (!process.env.HACCP_PG) {
  const r = require('child_process').spawnSync('bash', [require('path').resolve(__dirname, '..', 'tools', 'test_haccp_central.sh')], { stdio: 'inherit' });
  process.exit(r.status === null ? 1 : r.status);
}
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
let failures = 0, passes = 0;
const check = (name, ok) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };

const lit = v => (v === null || v === undefined) ? 'null' : "'" + (typeof v === 'object' ? JSON.stringify(v) : String(v)).replace(/'/g, "''") + "'";
const ident = v => { if (!/^[a-z0-9_]+$/i.test(v)) throw new Error('identifier'); return v; };
function sql(text) { return execFileSync('psql', ['-d', 'central', '-U', 'postgres', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=verbose', '-qtAX'], { input: text, encoding: 'utf8', stdio: ['pipe', 'pipe', 'pipe'] }).trim(); }
const asUser = (uid, body) => sql(`set standard_conforming_strings = on;\nselect set_config('request.jwt.claims', ${lit({ sub: uid, role: 'authenticated', aal: 'aal2' })}, false) \\g /dev/null\nset role authenticated;\n${body};`);
function run(uid, call) {
  try {
    if (call.rpc) {
      const args = Object.entries(call.args).map(([k, v]) => `${ident(k)} => ${lit(v)}`).join(', ');
      if (call.rpc === 'trace_lot') return { data: JSON.parse(asUser(uid, `select coalesce(json_agg(x), '[]') from public.trace_lot(${args}) x`)), error: null };   // rows, as PostgREST returns them
      return { data: asUser(uid, `select public.${ident(call.rpc)}(${args})`), error: null };
    }
    const cols = call.cols === '*' ? '*' : call.cols.split(',').map(ident).join(',');
    let q = `select ${cols} from public.${ident(call.table)}`;
    if (call.eq.length) q += ' where ' + call.eq.map(([k, v]) => `${ident(k)} = ${lit(v)}`).join(' and ');
    if (call.order) q += ` order by ${ident(call.order[0])} ${call.order[1] ? 'asc' : 'desc'}`;
    if (call.limit) q += ` limit ${Number(call.limit)}`;
    if (call.offset) q += ` offset ${Number(call.offset)}`;
    return { data: JSON.parse(asUser(uid, `select coalesce(json_agg(x), '[]') from (${q}) x`)), error: null };
  } catch (e) {
    const m = String(e.stderr || e.message).match(/ERROR:\s+([0-9A-Z]{5}):\s*(.*)/);
    return { data: null, error: { code: m ? m[1] : 'XX000', message: m ? m[2] : String(e.stderr || e.message) } };
  }
}
const FAKE = `globalThis.supabase = { createClient() {
  const uid = () => localStorage.getItem('testUser');
  const net = async call => {
    if (!navigator.onLine) return { data: null, error: { code: '', message: 'TypeError: Failed to fetch' } };
    const r = await window.__db(uid(), call);
    if (call.rpc && localStorage.getItem('testLoseResponse')) { localStorage.removeItem('testLoseResponse'); return { data: null, error: { code: '', message: 'TypeError: Failed to fetch' } }; }
    return r;
  };
  return {
    auth: { getSession: async () => { const slow = Number(localStorage.getItem('testSlowSession') || 0); if (slow) await new Promise(r => setTimeout(r, slow));
      return { data: { session: uid() && !localStorage.getItem('testExpired') ? { user: { id: uid() } } : null } }; } },
    rpc: (rpc, args) => net({ rpc, args }),
    from: table => { const call = { table, cols: '*', eq: [] };
      const q = { select: c => (call.cols = c, q), eq: (k, v) => (call.eq.push([k, v]), q), order: (k, o) => (call.order = [k, !o || o.ascending !== false], q),
        limit: n => (call.limit = n, q), range: (a, b) => (call.offset = a, call.limit = b - a + 1, q), then: (a, b) => net(call).then(a, b) }; return q; } };
} };`;

const U = { O: '00000000-0000-0000-0000-0000000000a0', E: '00000000-0000-0000-0000-0000000000a4', S: '00000000-0000-0000-0000-0000000000a3', F: '00000000-0000-0000-0000-0000000000a2' };
const P = '10000000-0000-0000-0000-000000000001', OUT = '20000000-0000-0000-0000-000000000001';

(async () => {
  sql(`insert into auth.users (id, raw_user_meta_data) select v::uuid, jsonb_build_object('full_name', 'User ' || k) from (values ${Object.entries(U).map(([k, v]) => `('${k}','${v}')`).join(',')}) x(k, v);
    insert into public.admin_roles values ('${U.O}', 'owner');
    insert into public.properties (id, name, country_code) values ('${P}', 'Hotel', 'EG');
    insert into public.outlets (id, property_id, name) values ('${OUT}', '${P}', 'Main kitchen');
    select set_config('request.jwt.claims', '{"sub":"${U.O}","role":"authenticated","aal":"aal2"}', false) \\g /dev/null
    update public.profiles set active = true where true;
    insert into public.memberships (user_id, property_id, role) values ('${U.E}', '${P}', 'employee'), ('${U.S}', '${P}', 'supervisor'), ('${U.F}', '${P}', 'food_safety_manager');`);

  const server = http.createServer((req, res) => {
    const name = decodeURIComponent(req.url.split('?')[0]).slice(1);
    const type = name.endsWith('.js') ? 'text/javascript' : 'text/html; charset=utf-8';
    if (name.startsWith('auth/vendor/supabase-')) { res.writeHead(200, { 'content-type': type }); return res.end(FAKE); }
    const file = path.join(root, path.normalize(name));
    if (!file.startsWith(root + path.sep) || !fs.existsSync(file)) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'content-type': type }); res.end(fs.readFileSync(file));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/haccp-central.html`;
  const browser = await chromium.launch();
  const errors = [];
  let answers = [];
  const device = async uid => {
    const context = await browser.newContext();
    await context.exposeFunction('__db', run);
    await context.addInitScript(u => { if (!localStorage.getItem('testUser')) localStorage.setItem('testUser', u); }, uid);
    const page = await context.newPage();
    page.on('pageerror', e => errors.push(e.message));
    page.on('dialog', d => (d.type() === 'prompt' ? (answers.length ? d.accept(answers.shift()) : d.dismiss()) : d.accept()));
    await page.goto(base);
    await page.waitForSelector('#app:not([hidden])');
    return { context, page };
  };
  const count = where => Number(sql(`select count(*) from public.haccp_records where ${where}`));
  const enter = async (page, notes, extra = {}) => {
    await page.selectOption('#type', 'other');
    await page.fill('#f_station', 'Hot');
    await page.selectOption('#f_result', 'Observation');
    await page.fill('#f_notes', notes);
    for (const [k, v] of Object.entries(extra)) await ((await page.$eval('#f_' + k, e => e.tagName)) === 'SELECT' ? page.selectOption('#f_' + k, v) : page.fill('#f_' + k, v));
    await page.click('#form button[type=submit]');
  };
  const until = async (fn, ms = 10000) => { const end = Date.now() + ms; while (Date.now() < end) { if (await fn()) return true; await new Promise(r => setTimeout(r, 100)); } return false; };
  try {
    const e = await device(U.E);
    await e.page.evaluate(() => navigator.serviceWorker.ready);
    await enter(e.page, 'online entry');
    check('an entry is stored in the central database', await until(() => count("data->>'notes' = 'online entry'") === 1));
    check('nothing is left in the outbox', await until(async () => await e.page.textContent('#outbox') === ''));

    await e.context.setOffline(true);
    await enter(e.page, 'offline entry');
    check('offline entry is queued, not reported as saved', await until(async () => (await e.page.textContent('#outbox')).includes('Waiting for a connection')) && count("data->>'notes' = 'offline entry'") === 0);
    await e.page.reload();
    await e.page.waitForSelector('#app:not([hidden])');
    check('page reopens offline and the queued entry survived the reload', await until(async () => (await e.page.textContent('#outbox')).includes('offline entry')));
    await e.context.setOffline(false);
    await e.page.click('#send');
    check('queued entry is sent when the connection returns', await until(() => count("data->>'notes' = 'offline entry'") === 1));

    await e.page.evaluate(() => localStorage.setItem('testLoseResponse', '1'));
    await enter(e.page, 'lost response');
    await until(async () => (await e.page.textContent('#outbox')).includes('lost response'));
    await e.page.click('#send');
    check('a lost server reply does not create a second record', await until(async () => await e.page.textContent('#outbox') === '') && count("data->>'notes' = 'lost response'") === 1);

    await until(async () => await e.page.textContent('#outbox') === '' && await e.page.inputValue('#f_notes') === '');
    await e.page.selectOption('#type', 'cooking_core_temperature');
    await e.page.fill('#f_station', 'Hot'); await e.page.selectOption('#f_result', 'Compliant'); await e.page.fill('#f_reading', '20'); await e.page.selectOption('#f_unit', 'C'); await e.page.fill('#f_notes', 'cold chicken');
    await e.page.click('#form button[type=submit]');
    check('a refused entry is kept with the server reason', await until(async () => (await e.page.textContent('#outbox')).includes('no approved limit')) && count("data->>'notes' = 'cold chicken'") === 0);

    // review finding: "edit and resend" keeps the entry and never touches another record
    await e.page.click('#reload');
    await e.page.locator('#records article', { hasText: 'online entry' }).locator('button', { hasText: 'Correct' }).click();
    await e.page.locator('#outbox button', { hasText: 'Edit and resend' }).click();
    await e.page.reload();
    await e.page.waitForSelector('#app:not([hidden])');
    check('the refused entry survives "edit and resend" followed by a reload', await until(async () => (await e.page.textContent('#outbox')).includes('cold chicken')));
    await e.page.locator('#records article', { hasText: 'online entry' }).locator('button', { hasText: 'Correct' }).click();
    await e.page.locator('#outbox button', { hasText: 'Edit and resend' }).click();
    await e.page.selectOption('#f_result', 'Observation');
    await e.page.click('#form button[type=submit]');
    check('the edited entry becomes a new record and the record being corrected is untouched', await until(() => count("data->>'notes' = 'cold chicken'") === 1) && count("data->>'notes' = 'online entry' and current_version = 1") === 1);
    check('the outbox is empty after the resend', await until(async () => await e.page.textContent('#outbox') === ''));

    // review finding: an expired session must not stop queueing or turn entries into refusals
    await e.page.evaluate(() => localStorage.setItem('testExpired', '1'));
    await e.page.reload();
    await e.page.waitForSelector('#app:not([hidden])');
    await enter(e.page, 'expired session entry');
    check('with an expired session the entry is queued as waiting', await until(async () => (await e.page.textContent('#outbox')).includes('Not attributed')) && count("data->>'notes' = 'expired session entry'") === 0);
    check('a signed-out screen does not show the queued content', !(await e.page.textContent('#outbox')).includes('expired session entry') && (await e.page.textContent('#signin')).includes('Not signed in'));
    await e.page.evaluate(() => localStorage.removeItem('testExpired'));
    await e.page.reload();
    await e.page.waitForSelector('#app:not([hidden])');
    const claim = page => page.locator('#outbox button', { hasText: 'I typed this' });
    await claim(e.page).waitFor();
    await e.page.click('#send');
    await new Promise(r => setTimeout(r, 500));
    check('an entry typed while signed out is never sent on its own', count("data->>'notes' = 'expired session entry'") === 0);
    await claim(e.page).click();
    check('it is sent once claimed, and marked as captured signed out', await until(() => count("data->>'notes' = 'expired session entry' and data->>'captured' = 'signed-out'") === 1));

    // a slow session check must not lose the entry, and a second tap must not duplicate it
    await e.page.evaluate(() => localStorage.setItem('testSlowSession', '8000'));
    await enter(e.page, 'slow session entry');
    await e.page.evaluate(() => { const f = document.getElementById('form'); f.requestSubmit(); f.requestSubmit(); });
    const stored = () => e.page.evaluate(() => new Promise(done => { const o = indexedDB.open('chefAhmed.haccpCentral', 1);
      o.onsuccess = () => { const r = o.result.transaction('outbox').objectStore('outbox').getAll(); r.onsuccess = () => done(r.result); }; }));
    check('the entry is on disk before the session check returns', await until(async () => (await stored()).some(x => x.args.p_data.notes === 'slow session entry'), 1000));
    check('extra taps add no second entry', (await stored()).length === 1);
    await e.page.reload();
    await e.page.evaluate(() => localStorage.removeItem('testSlowSession'));
    await e.page.reload();
    await e.page.waitForSelector('#app:not([hidden])');
    check('a reload during Save keeps the entry', await until(async () => (await e.page.textContent('#outbox')).includes('slow session entry')));
    await claim(e.page).click();
    check('and it can then be sent once', await until(() => count("data->>'notes' = 'slow session entry'") === 1));

    // shared device: another person signs in while this person's tab is still open
    await e.context.setOffline(true);
    await enter(e.page, 'queued by first user');
    await until(async () => (await e.page.textContent('#outbox')).includes('queued by first user'));
    await e.page.evaluate(u => localStorage.setItem('testUser', u), U.S);
    await enter(e.page, 'typed in a stale tab');
    await until(async () => (await stored()).some(x => x.args.p_data.notes === 'typed in a stale tab'));
    await new Promise(r => setTimeout(r, 2000));   // the stale tab reloads itself once it sees the other account
    await e.context.setOffline(false);
    await e.page.goto(base);
    await e.page.waitForSelector('#app:not([hidden])');
    const box = () => e.page.textContent('#outbox');
    check('the second user sees the unattributed entry but not the first user\'s queue', await until(async () => (await box()).includes('typed in a stale tab')) && !(await box()).includes('queued by first user'));
    check('nothing was sent under the wrong name', count("data->>'notes' in ('typed in a stale tab', 'queued by first user')") === 0);
    await e.page.locator('#outbox button', { hasText: 'Discard' }).click();
    await e.page.evaluate(u => localStorage.setItem('testUser', u), U.E);
    await e.page.reload();
    check('the first user\'s entry is sent under their own account', await until(() => count(`data->>'notes' = 'queued by first user' and created_by = '${U.E}'`) === 1));
    await e.page.waitForSelector('#app:not([hidden])');

    // another account signs in while a batch is being sent: the rest must not go out under its name
    await e.context.setOffline(true);
    await enter(e.page, 'first of two'); await until(async () => (await e.page.textContent('#outbox')).includes('first of two'));
    await enter(e.page, 'second of two'); await until(async () => (await e.page.textContent('#outbox')).includes('second of two'));
    await e.page.evaluate(u => { const real = window.__db; window.__db = async (uid, call) => { const r = await real(uid, call);
      if (call.rpc === 'create_record') { window.__db = real; localStorage.setItem('testUser', u); } return r; }; }, U.S);
    await e.context.setOffline(false);
    await until(() => count("data->>'notes' in ('first of two', 'second of two')") >= 1);
    await new Promise(r => setTimeout(r, 2000));
    check('no queued entry is recorded under the account that signed in mid-send', count(`data->>'notes' in ('first of two', 'second of two') and created_by <> '${U.E}'`) === 0);
    await e.page.evaluate(u => localStorage.setItem('testUser', u), U.E);
    await e.page.goto(base); await e.page.waitForSelector('#app:not([hidden])');
    check('both are recorded under their author once that account is back', await until(() => count(`data->>'notes' in ('first of two', 'second of two') and created_by = '${U.E}'`) === 2));
    await until(async () => await e.page.textContent('#outbox') === '');

    // approval against a stale screen
    const s = await device(U.S);
    const card = (page, text) => page.locator('#records article', { hasText: text });
    await card(s.page, 'online entry').waitFor();
    await e.page.click('#reload');
    await card(e.page, 'online entry').locator('button', { hasText: 'Correct' }).click();
    await e.page.fill('#f_notes', 'online entry corrected');
    answers = ['typing mistake'];
    await e.page.click('#form button[type=submit]');
    check('correction creates version 2', await until(() => count("data->>'notes' = 'online entry corrected' and current_version = 2") === 1));
    await card(s.page, 'online entry').locator('button', { hasText: 'Approve' }).click();
    check('approval from a stale screen is refused', await until(async () => (await s.page.textContent('#status')).includes('record changed')) && count("status = 'approved'") === 0);
    check('the stale screen now shows the new version', await until(async () => (await s.page.textContent('#records')).includes('online entry corrected')));
    await card(s.page, 'online entry corrected').locator('button', { hasText: 'Approve' }).click();
    check('the seen version is approved', await until(() => count("status = 'approved' and current_version = 2") === 1));

    // deviation, corrective action and void through the page
    await e.page.evaluate(() => document.getElementById('cancel').click());
    await enter(e.page, 'deviation entry', { result: 'Deviation', action: 'isolated', disposition: 'Held' });
    await until(() => count('is_deviation') === 1);
    const f = await device(U.F);
    await card(f.page, 'deviation entry').waitFor();
    answers = ['repair the unit', U.E, new Date(Date.now() + 3 * 864e5).toISOString().slice(0, 10)];
    await card(f.page, 'deviation entry').locator('button', { hasText: 'Open corrective action' }).click();
    check('corrective action opened', await until(() => sql('select count(*) from public.corrective_actions') === '1'));
    answers = ['door seal failed'];
    await card(f.page, 'deviation entry').locator('button', { hasText: 'in_progress' }).click();
    check('corrective action in progress with root cause', await until(() => sql("select count(*) from public.corrective_actions where status = 'in_progress' and root_cause = 'door seal failed'") === '1'));
    answers = ['entered twice by mistake'];
    await card(f.page, 'lost response').locator('button', { hasText: 'Void' }).click();
    check('void keeps the record with its reason', await until(() => count("status = 'voided' and voided_reason = 'entered twice by mistake'") === 1));

    await f.page.click('#reload');
    await card(f.page, 'online entry corrected').locator('button', { hasText: 'History' }).click();
    check('history shows both versions, the reason and the review', await until(async () => {
      const t = await card(f.page, 'online entry corrected').locator('.history').textContent().catch(() => '');
      return t.includes('typing mistake') && t.includes('v1') && t.includes('approved v2') && t.includes('supervisor'); }));
    await f.page.selectOption('#type', 'reheating');
    await f.page.fill('#limitMin', '1'); await f.page.fill('#limitSource', 'browser test fixture only');
    await f.page.click('#limitForm button[type=submit]');
    check('a manager approves a limit from the page', await until(() => sql("select count(*) from public.critical_limits where record_type = 'reheating' and active") === '1'));
    await f.page.selectOption('#type', 'traceability');
    await f.page.fill('#f_station', 'Store'); await f.page.selectOption('#f_result', 'Observation'); await f.page.fill('#f_item', 'fish'); await f.page.fill('#f_lot', 'B-9');
    await f.page.click('#form button[type=submit]');
    await until(() => count("data->>'lot' = 'B-9'") === 1);
    await f.page.fill('#traceLot', 'b-9'); await f.page.click('#traceGo');
    check('a lot is traced from the page', await until(async () => (await f.page.textContent('#traceResult')).includes('fish')));
    check('database history verifies after all browser actions', sql('select count(*) from public.verify_integrity()') === '0');
    check('no script errors', errors.length === 0 || (console.log(errors), false));
  } finally {
    await browser.close(); server.close();
  }
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
