// Browser tests for the owner editor and dashboard. Run: node tests/auth-ui.e2e.js
// SAFE BY CONSTRUCTION: the real auth/*.html + auth/*.js are served from a local static server; only the
// supabase-js library (esm.sh) is replaced by a scripted stub. Every other external request is aborted, the stub throws on
// insert/update/delete, and the run fails if anything tries to write or reach the network.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
let passes = 0, failures = 0;
const ok = (c, m) => { if (c) passes++; else { failures++; console.log('FAIL ' + m); } };

const STUB = `
export function createClient() {
  const S = window.__SCENARIO || {};
  const log = e => { try { window.__log && window.__log(e); } catch {} };
  log('createClient');
  let listener = null, userFailures = S.getUserFailures || 0;
  window.__emitAuth = ev => listener && listener(ev, null);
  const mk = e => !e ? null : (e.type === 'TypeError' ? new TypeError(e.message) : Object.assign(new Error(e.message || e.name), e));
  const session = () => S.session === false ? null : { access_token: 'FAKE_SECRET_TOKEN_DO_NOT_LEAK', expires_at: Math.floor(Date.now() / 1000) + 3000 };
  const builder = name => {
    const q = { head: false,
      select(c, o) { q.head = !!(o && o.head); return q; }, order() { return q; }, limit() { return q; }, eq() { return q; },
      async maybeSingle() { return S.roleError ? { data: null, error: mk(S.roleError) } : { data: S.role === undefined ? { role: 'owner' } : S.role, error: null }; },
      insert() { log('WRITE:insert:' + name); throw new Error('writes are forbidden in tests'); },
      update() { log('WRITE:update:' + name); throw new Error('writes are forbidden in tests'); },
      delete() { log('WRITE:delete:' + name); throw new Error('writes are forbidden in tests'); },
      then(res, rej) {
        log('select:' + name + (q.head ? ':count' : ''));
        const r = q.head ? ((S.counts || {})[name] || { count: 0, error: null }) : ((S.tables || {})[name] || { data: [], error: null });
        return Promise.resolve(r.error ? { ...r, error: mk(r.error) } : r).then(res, rej);
      } };
    return q;
  };
  return {
    auth: {
      async initialize() { log('initialize'); return { error: null }; },
      async getSession() { log('getSession'); return { data: { session: session() }, error: mk(S.sessionError) }; },
      async getUser() {
        log('getUser');
        if (userFailures > 0) { userFailures--; return { data: { user: null }, error: mk(S.getUserFailure) }; }
        return S.userError ? { data: { user: null }, error: mk(S.userError) } : { data: { user: { id: 'owner-id', email: 'owner@example.test' } }, error: null };
      },
      async signOut(o) { log('signOut:' + JSON.stringify(o)); return { error: null }; },
      onAuthStateChange(cb) { listener = cb; return { data: { subscription: { unsubscribe() {} } } }; },
      mfa: {
        async getAuthenticatorAssuranceLevel() { log('aal'); return { data: { currentLevel: S.aal || 'aal2', nextLevel: 'aal2' }, error: null }; },
        async listFactors() { log('listFactors'); return { data: { totp: [{ id: 'factor-1', status: 'verified' }] }, error: null }; },
        async challenge() { log('challenge'); return { data: { id: 'challenge-1' }, error: null }; },
        async verify() { log('verify'); return { error: { message: 'Invalid TOTP code entered' } }; },
        async enroll() { log('WRITE:enroll'); throw new Error('enrolment is forbidden in tests'); }
      }
    },
    from(name) { log('from:' + name); return builder(name); }
  };
}`;

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
const server = http.createServer((req, res) => {
  const file = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!file.startsWith(ROOT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); return res.end('not found'); }
  res.writeHead(200, { 'content-type': MIME[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});

const article = (id, status, en, ar) => ({ id, slug: 'a-' + id, status, translations: { en: { title: en, body: 'b' }, ar: { title: ar, body: 'ب' } } });
const category = (id, en, ar) => ({ id, slug: 'c-' + id, is_published: false, translations: { en: { name: en }, ar: { name: ar } } });
const PERM = { code: '42501', message: 'permission denied for table knowledge_articles' };
const NET = { type: 'TypeError', message: 'Failed to fetch' };

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const BASE = `http://127.0.0.1:${server.address().port}/auth/`;
  const browser = await chromium.launch();

  async function scenario(name, S, run, { file = 'content-management.html', width = 1280 } = {}) {
    const ctx = await browser.newContext({ viewport: { width, height: 900 } });
    const page = await ctx.newPage(), log = [], external = [], errors = [], esm = [];
    await page.exposeFunction('__log', e => log.push(e));
    await page.addInitScript(s => { window.__SCENARIO = s; }, S);
    page.on('pageerror', e => errors.push(e.message));
    await page.route('**/*', route => {
      const url = route.request().url();
      if (url.startsWith('http://127.0.0.1')) return route.continue();
      if (url.startsWith('https://esm.sh/')) { esm.push(url); } if (url.startsWith('https://esm.sh/')) return route.fulfill({ status: 200, contentType: 'text/javascript', body: STUB });
      external.push(url); return route.abort();
    });
    try {
      await page.goto(BASE + file);
      await run(page, log, name);
    } catch (e) { ok(false, `${name}: threw ${String(e.message).split('\n')[0]}`); }
    ok(esm.length >= 1 && esm.every(u => u === 'https://esm.sh/@supabase/supabase-js@2.117.3'), `${name}: every supabase-js load (incl. redirects) uses the exact pinned URL (saw ${esm.join(', ') || 'none'})`);
    ok(!log.some(e => e.startsWith('WRITE:')), `${name}: no database write was attempted`);
    ok(external.length === 0, `${name}: no external network request (saw ${external.join(', ') || 'none'})`);
    ok(errors.length === 0, `${name}: no uncaught page errors (${errors.join('; ')})`);
    await ctx.close();
  }
  const settled = (page, state) => page.waitForSelector(`#records-list[data-load="${state}"]`, { timeout: 8000 });
  const text = (page, sel) => page.locator(sel).innerText();

  // 1. Missing session ---------------------------------------------------------------------------------------------
  await scenario('missing session', { session: false }, async (page, log, n) => {
    await settled(page, 'blocked');
    ok((await text(page, '#record-count')) === '—', `${n}: counter shows — and not 0`);
    const list = await text(page, '#records-list');
    ok(/NOT an empty list/.test(list) && !/No records found|Query succeeded/.test(list), `${n}: list says the data was not loaded`);
    ok(/No saved sign-in session was found/.test(await text(page, '#session-status')), `${n}: status explains the missing session`);
    ok((await page.locator('#session-status a').getAttribute('href')) === './login.html', `${n}: sign-in link offered`);
    ok(/not on https:\/\/chef-ahmed-shokry\.vercel\.app/.test(await text(page, '#session-status')), `${n}: origin difference is explained`);
    await page.click('#categories-tab'); await settled(page, 'blocked');
    ok((await text(page, '#record-count')) === '—' && !/No records found/.test(await text(page, '#records-list')), `${n}: switching tabs still does not show an empty list`);
    ok(await page.locator('#new-item').isDisabled() && await page.locator('#save').isDisabled(), `${n}: editing is disabled`);
    ok(!log.some(e => e.startsWith('from:') || e.startsWith('select:')), `${n}: no database query was sent without a session`);
    ok(await page.locator('#diagnostics').evaluate(d => d.open), `${n}: diagnostics open automatically`);
    const diag = await text(page, '#diag-body');
    ok(/Session: absent/.test(diag) && /NOT the production origin/.test(diag), `${n}: diagnostics show session absent + origin`);
    ok(log.filter(e => e === 'createClient').length === 1, `${n}: exactly one client instance`);
  });
  await scenario('missing session at 375px', { session: false }, async (page, _l, n) => {
    await settled(page, 'blocked');
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${n}: no horizontal overflow`);
  }, { width: 375 });

  // 2. Expired / revoked session ------------------------------------------------------------------------------------
  await scenario('revoked session', { userError: { name: 'AuthApiError', status: 403, code: 'session_not_found', message: 'Session from session_id claim in JWT does not exist' } }, async (page, log, n) => {
    await settled(page, 'blocked');
    ok(/rejected the saved session/.test(await text(page, '#session-status')), `${n}: status says the session was rejected`);
    ok((await text(page, '#record-count')) === '—', `${n}: counter shows —`);
    ok(!log.some(e => e.startsWith('select:')), `${n}: no content query after rejection`);
  });

  // 3. AAL1 ---------------------------------------------------------------------------------------------------------
  await scenario('AAL1 session', { aal: 'aal1' }, async (page, log, n) => {
    await page.waitForURL(/verify-mfa\.html/, { timeout: 8000 });
    ok(true, `${n}: redirected to MFA verification`);
    ok(!log.includes('from:admin_roles') && !log.some(e => e.startsWith('select:')), `${n}: role and content were not queried at AAL1`);
  });

  // 4. AAL2 owner, genuinely empty tables ----------------------------------------------------------------------------
  await scenario('AAL2 owner, empty tables', {}, async (page, log, n) => {
    await settled(page, 'ok');
    ok((await text(page, '#record-count')) === '0', `${n}: counter is 0 because the query succeeded`);
    ok(/Query succeeded: 0 articles/.test(await text(page, '#records-list')), `${n}: empty state states that the query succeeded`);
    ok(!(await page.locator('#message').evaluate(m => m.classList.contains('error'))), `${n}: no error banner`);
    ok(await page.locator('#retry').isHidden(), `${n}: retry hidden`);
    ok(await page.locator('#new-item').isEnabled(), `${n}: New article enabled`);
    await page.waitForFunction(() => !document.querySelector('#diag-body').textContent.startsWith('Not collected'), null, { timeout: 8000 });
    ok(/articles: query OK, 0 row\(s\) visible/.test(await page.locator('#diag-body').textContent()), `${n}: diagnostics record the successful empty read (panel stays collapsed when healthy)`);
    ok(!(await page.locator('#diagnostics').evaluate(d => d.open)), `${n}: diagnostics collapsed when everything is healthy`);
    await page.click('#categories-tab');
    ok(/Query succeeded: 0 categories/.test(await text(page, '#records-list')), `${n}: categories empty state`);
    const body = await text(page, 'body');
    ok(!/FAKE_SECRET_TOKEN|owner@example\.test|owner-id|sb_publishable/.test(body + await page.locator('#diag-body').textContent()), `${n}: no token, e-mail, user id or key on the page`);
    ok(log[0] === 'createClient' && log.indexOf('initialize') >= 0 && log.indexOf('initialize') < log.indexOf('getSession'), `${n}: session restoration awaited before the guard reads it`);
    ok(log.indexOf('getSession') < log.indexOf('select:knowledge_articles'), `${n}: content is queried only after the guard`);
    await page.click('#signout');
    await page.waitForURL(/login\.html/, { timeout: 8000 });
    ok(log.includes('signOut:{"scope":"local"}'), `${n}: Sign out ends only this browser's session (local scope)`);
  });

  // 5. AAL2 owner with rows -----------------------------------------------------------------------------------------
  await scenario('AAL2 owner, rows', { tables: { knowledge_articles: { data: [article(1, 'draft', 'Knife skills', 'مهارات السكين'), article(2, 'published', 'Stocks', 'المرق')], error: null }, knowledge_categories: { data: [category(9, 'Basics', 'أساسيات')], error: null } } }, async (page, _l, n) => {
    await settled(page, 'ok');
    ok((await text(page, '#record-count')) === '2' && await page.locator('#records-list button.record').count() === 2, `${n}: two articles listed`);
    ok(await page.locator('#category option').count() === 2, `${n}: category selector populated`);
    await page.locator('#records-list button.record').first().click();
    ok(/Knife skills|Stocks/.test(await text(page, '#editor-title')), `${n}: record opens in the editor`);
    ok(/ar/.test('ar') && /[؀-ۿ]/.test(await page.locator('#title-ar').inputValue() + await page.locator('#records-list').innerText()), `${n}: Arabic content is shown`);
  });

  // 6. One table fails (RLS/grant) while the other succeeds ---------------------------------------------------------
  await scenario('articles query error', { tables: { knowledge_articles: { data: null, error: PERM }, knowledge_categories: { data: [category(9, 'Basics', 'أساسيات')], error: null } } }, async (page, _l, n) => {
    await settled(page, 'error');
    const list = await text(page, '#records-list');
    ok((await text(page, '#record-count')) === '—', `${n}: counter shows — and not 0`);
    ok(/\[42501\]/.test(list) && /permission denied/.test(list) && /NOT an empty list|ليست قائمة فارغة/.test(list), `${n}: list shows the database error code and message`);
    ok(!/No records found|Query succeeded/.test(list), `${n}: failure is not presented as empty`);
    ok(/row-level-security|grant/i.test(list), `${n}: hint explains the likely cause`);
    ok(await page.locator('#message').evaluate(m => m.classList.contains('error') && /Database read failed/.test(m.textContent)), `${n}: error banner shown`);
    ok(await page.locator('#new-item').isDisabled(), `${n}: editing disabled while data failed to load`);
    ok(await page.locator('#retry').isVisible(), `${n}: retry offered`);
    ok(/QUERY FAILED \[42501\]/.test(await text(page, '#diag-body')) && await page.locator('#diagnostics').evaluate(d => d.open), `${n}: diagnostics show the failed query`);
    await page.click('#categories-tab');
    ok(await page.locator('#records-list').getAttribute('data-load') === 'ok' && (await text(page, '#record-count')) === '1', `${n}: the healthy table still renders`);
  });
  await scenario('articles query error at 375px', { tables: { knowledge_articles: { data: null, error: PERM } } }, async (page, _l, n) => {
    await settled(page, 'error');
    ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${n}: no horizontal overflow`);
  }, { width: 375 });

  // 7. Network failure on both reads --------------------------------------------------------------------------------
  await scenario('network failure on reads', { tables: { knowledge_articles: { data: null, error: NET }, knowledge_categories: { data: null, error: NET } } }, async (page, _l, n) => {
    await settled(page, 'error');
    ok(/could not be reached/.test(await text(page, '#records-list')), `${n}: articles error explains the connection problem`);
    await page.click('#categories-tab'); await settled(page, 'error');
    ok((await text(page, '#record-count')) === '—' && /\[NETWORK\]/.test(await text(page, '#records-list')), `${n}: categories error also visible`);
  });

  // 8. Session ends while the editor is open --------------------------------------------------------------------------
  await scenario('signed out while open', {}, async (page, _l, n) => {
    await settled(page, 'ok');
    await page.evaluate(() => window.__emitAuth('SIGNED_OUT'));
    await settled(page, 'blocked');
    ok(await page.locator('#new-item').isDisabled() && await page.locator('#save').isDisabled(), `${n}: editing locked when the session ends`);
    ok(/Access blocked/.test(await text(page, '#message')), `${n}: user is told access is blocked`);
  });

  // 9. Temporary auth outage, then retry without signing in again -------------------------------------------------------
  await scenario('auth outage then retry', { getUserFailures: 1, getUserFailure: { name: 'AuthRetryableFetchError', status: 0, message: 'Failed to fetch' } }, async (page, _l, n) => {
    await settled(page, 'blocked');
    const status = await text(page, '#session-status');
    ok(/NOT rejected/.test(status) && await page.locator('#session-status a').count() === 0, `${n}: outage is not reported as a lost session and no sign-in is demanded`);
    ok(await page.locator('#retry').isVisible(), `${n}: retry offered`);
    await page.click('#retry'); await settled(page, 'ok');
    ok(/Query succeeded/.test(await text(page, '#records-list')), `${n}: retry restores the editor without a new login`);
  });

  // 10. Owner role lookup failure is not "not owner" ----------------------------------------------------------------------
  await scenario('role lookup failure', { role: null, roleError: { code: '42501', message: 'permission denied for table admin_roles' } }, async (page, _l, n) => {
    await settled(page, 'blocked');
    ok(/owner-role check failed \[42501\]/.test(await text(page, '#session-status')), `${n}: role lookup failure is reported with its code`);
  });
  await scenario('not owner', { role: { role: 'staff' } }, async (page, _l, n) => {
    await settled(page, 'blocked');
    ok(/not authorised as the site owner/.test(await text(page, '#session-status')), `${n}: non-owner is refused`);
  });

  // 11. Dashboard -------------------------------------------------------------------------------------------------------
  // Bilingual status uses separate language/direction attributes
  await scenario('bilingual status markup', { session: false }, async (page, _l, n) => {
    await settled(page, 'blocked');
    const parts = await page.locator('#session-status').evaluate(el => [...el.querySelectorAll('span')].map(x => [x.lang, x.dir]));
    ok(JSON.stringify(parts) === JSON.stringify([['en', 'ltr'], ['ar', 'rtl']]), `${n}: English part is lang=en dir=ltr and Arabic part is lang=ar dir=rtl (${JSON.stringify(parts)})`);
    ok(/[\u0600-\u06FF]/.test(await page.locator('#session-status [lang=ar]').textContent()) && !/[\u0600-\u06FF]/.test(await page.locator('#session-status [lang=en]').textContent()), `${n}: no script mixing inside a part`);
  });

  // MFA pages use the shared session handling
  const mfaClick = async (page, sel) => { await page.fill('#code', '123456').catch(() => {}); await page.click(sel); };
  await scenario('verify-mfa without session', { session: false }, async (page, log, n) => {
    await page.fill('#code', '123456'); await page.click('#verify');
    await page.waitForSelector('#status.error:not(.hidden)', { timeout: 8000 });
    ok(/No saved sign-in session was found/.test(await text(page, '#status')) && (await page.locator('#status a').getAttribute('href')) === './login.html', `${n}: classified message plus sign-in link`);
    ok(!log.includes('challenge') && !log.includes('verify'), `${n}: no MFA challenge without a session`);
  }, { file: 'verify-mfa.html' });
  await scenario('verify-mfa auth outage', { userError: { name: 'AuthRetryableFetchError', status: 0, message: 'Failed to fetch' } }, async (page, _l, n) => {
    await page.fill('#code', '123456'); await page.click('#verify');
    await page.waitForSelector('#status.error:not(.hidden)', { timeout: 8000 });
    ok(/NOT rejected/.test(await text(page, '#status')), `${n}: an outage is not reported as an expired session`);
  }, { file: 'verify-mfa.html' });
  await scenario('verify-mfa wrong code', { aal: 'aal1' }, async (page, log, n) => {
    await page.fill('#code', '000000'); await page.click('#verify');
    await page.waitForSelector('#status.error:not(.hidden)', { timeout: 8000 });
    ok(/Invalid TOTP code/.test(await text(page, '#status')) && log.includes('challenge') && log.includes('verify'), `${n}: wrong code keeps its own error message (stubbed verify)`);
  }, { file: 'verify-mfa.html' });
  await scenario('setup-mfa without session', { session: false }, async (page, log, n) => {
    await page.click('#start');
    await page.waitForSelector('#status.error:not(.hidden)', { timeout: 8000 });
    ok(/No saved sign-in session was found/.test(await text(page, '#status')), `${n}: classified message`);
    ok(!log.includes('WRITE:enroll') && !log.includes('from:admin_roles'), `${n}: no enrolment and no role query without a session`);
  }, { file: 'setup-mfa.html' });
  await scenario('setup-mfa role lookup error', { aal: 'aal1', role: null, roleError: { code: '42501', message: 'permission denied for table admin_roles' } }, async (page, log, n) => {
    await page.click('#start');
    await page.waitForSelector('#status.error:not(.hidden)', { timeout: 8000 });
    ok(/Owner role check failed \[42501\]/.test(await text(page, '#status')) && !log.includes('WRITE:enroll'), `${n}: the role query error is shown with its code and nothing is enrolled`);
  }, { file: 'setup-mfa.html' });

  await scenario('dashboard counts ok (0)', { counts: { knowledge_articles: { count: 0, error: null }, knowledge_categories: { count: 4, error: null } } }, async (page, _l, n) => {
    await page.waitForFunction(() => document.querySelector('#category-count').textContent === '4', null, { timeout: 8000 });
    ok((await text(page, '#article-count')) === '0' && /Connected/.test(await text(page, '#article-state')), `${n}: a real zero is shown as 0 + Connected`);
  }, { file: 'dashboard.html' });
  await scenario('dashboard count errors', { counts: { knowledge_articles: { count: null, error: PERM }, knowledge_categories: { count: null, error: null } } }, async (page, _l, n) => {
    await page.waitForFunction(() => document.querySelector('#article-state').textContent.includes('Unavailable'), null, { timeout: 8000 });
    ok((await text(page, '#article-count')) === '—' && /\[42501\]/.test(await text(page, '#article-state')), `${n}: failed count is — with a visible error code`);
    ok((await text(page, '#category-count')) === '—' && /NO_COUNT/.test(await text(page, '#category-state')), `${n}: a missing count is never rendered as 0`);
  }, { file: 'dashboard.html' });
  await scenario('dashboard without session', { session: false }, async (page, log, n) => {
    await page.waitForFunction(() => document.querySelector('#security-state').textContent === 'BLOCKED', null, { timeout: 8000 });
    ok(/No saved sign-in session was found/.test(await text(page, '#session-status')) && await page.locator('#session-status a').count() === 1, `${n}: clear message and sign-in link`);
    ok(!log.some(e => e.startsWith('select:')), `${n}: no data query sent`);
  }, { file: 'dashboard.html' });

  await browser.close(); server.close();
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
