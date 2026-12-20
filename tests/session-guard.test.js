// Unit tests for auth/session-guard.js. Run: node --test tests/session-guard.test.js
// Pure logic with fake clients: no network, no Supabase, no browser, no writes.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

// auth/*.js are browser ES modules (no package.json "type"), so load the import-free guard through a data: URL.
const src = fs.readFileSync(path.join(__dirname, '..', 'auth', 'session-guard.js'), 'utf8');
const load = () => import('data:text/javascript;base64,' + Buffer.from(src).toString('base64'));

const SECRET = 'eyJ.SECRET_ACCESS_TOKEN_VALUE.sig';
const authErr = (name, status, code, message) => Object.assign(new Error(message || name), { name, status, code });

// Builds a fake supabase client and records every call so tests can assert ordering and "no network was used".
function fake({ session = { access_token: SECRET, expires_at: Math.floor(Date.now() / 1000) + 3600 }, sessionError = null,
  user = { id: 'owner-id', email: 'o@example.test' }, userError = null,
  aal = { currentLevel: 'aal2', nextLevel: 'aal2' }, aalError = null,
  role = { role: 'owner' }, roleError = null, noInitialize = false, tables = {} } = {}) {
  const calls = [];
  const client = {
    calls,
    auth: {
      async getSession() { calls.push('getSession'); return { data: { session }, error: sessionError }; },
      async getUser() { calls.push('getUser'); return { data: { user: userError ? null : user }, error: userError }; },
      mfa: { async getAuthenticatorAssuranceLevel() { calls.push('aal'); return { data: aal, error: aalError }; } }
    },
    from(table) {
      calls.push('from:' + table);
      const t = tables[table];
      const q = {
        select() { return q; }, order() { return q; }, limit() { return q; },
        eq(col, val) { calls.push(`eq:${col}=${val}`); return q; },
        async maybeSingle() { return { data: role, error: roleError }; },
        then(res, rej) { return Promise.resolve(t ?? { data: [], error: null }).then(res, rej); }
      };
      return q;
    }
  };
  if (!noInitialize) client.auth.initialize = async () => { calls.push('initialize'); return { error: null }; };
  return client;
}
const guardCode = async (promise) => { try { await promise; } catch (e) { return e; } assert.fail('expected rejection'); };

test('guard waits for client initialisation before reading the session (restoration timing)', async () => {
  const { requireOwnerAal2 } = await load();
  const c = fake();
  await requireOwnerAal2(c);
  assert.equal(c.calls[0], 'initialize');
  assert.ok(c.calls.indexOf('initialize') < c.calls.indexOf('getSession'));
});

test('missing session: NO_SESSION, and no authenticated request is attempted', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  const c = fake({ session: null });
  const err = await guardCode(requireOwnerAal2(c));
  assert.equal(err.code, GUARD.NO_SESSION);
  assert.deepEqual(c.calls.filter(x => x !== 'initialize'), ['getSession']);
});

test('expired session whose refresh failed (server rejects it): SESSION_REJECTED, not "empty"', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  for (const e of [authErr('AuthApiError', 403, 'session_not_found'), authErr('AuthApiError', 401, 'bad_jwt'), authErr('AuthApiError', 400, 'refresh_token_not_found')]) {
    const c = fake({ userError: e });
    const err = await guardCode(requireOwnerAal2(c));
    assert.equal(err.code, GUARD.SESSION_REJECTED, e.code);
    assert.ok(!c.calls.includes('aal') && !c.calls.some(x => x.startsWith('from:')));
  }
});

test('session cleared concurrently (sign-out in another tab) maps to NO_SESSION', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  const err = await guardCode(requireOwnerAal2(fake({ sessionError: authErr('AuthRefreshDiscardedError', 0, undefined, 'discarded') })));
  assert.equal(err.code, GUARD.NO_SESSION);
});

test('network failure is AUTH_UNREACHABLE and is never reported as a lost session', async () => {
  const { requireOwnerAal2, describeGuardFailure, GUARD } = await load();
  for (const e of [authErr('AuthRetryableFetchError', 0, undefined, 'Failed to fetch'), new TypeError('Failed to fetch'), authErr('AuthApiError', 503, undefined, 'upstream')]) {
    const err = await guardCode(requireOwnerAal2(fake({ userError: e })));
    assert.equal(err.code, GUARD.AUTH_UNREACHABLE);
    const info = describeGuardFailure(err);
    assert.equal(info.retryable, true);
    assert.match(info.text, /NOT rejected/);
    assert.equal(info.action, null);
  }
});

test('AAL1 session: MFA_REQUIRED, redirect callback fired once, role never queried', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  let redirects = 0;
  const c = fake({ aal: { currentLevel: 'aal1', nextLevel: 'aal2' } });
  const err = await guardCode(requireOwnerAal2(c, { onMfaRequired: () => redirects++ }));
  assert.equal(err.code, GUARD.MFA_REQUIRED);
  assert.equal(redirects, 1);
  assert.equal(err.details.currentLevel, 'aal1');
  assert.ok(!c.calls.some(x => x.startsWith('from:')));
});

test('AAL2 owner: returns the user and checks the role for that exact user id', async () => {
  const { requireOwnerAal2 } = await load();
  const c = fake();
  const user = await requireOwnerAal2(c);
  assert.equal(user.id, 'owner-id');
  assert.ok(c.calls.includes('from:admin_roles'));
  assert.ok(c.calls.includes('eq:user_id=owner-id'));
});

test('AAL2 but not owner: NOT_OWNER', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  for (const role of [null, { role: 'staff' }]) {
    assert.equal((await guardCode(requireOwnerAal2(fake({ role })))).code, GUARD.NOT_OWNER);
  }
});

test('role lookup failing is ROLE_CHECK_FAILED with the database code (not "not owner")', async () => {
  const { requireOwnerAal2, GUARD } = await load();
  const err = await guardCode(requireOwnerAal2(fake({ role: null, roleError: { code: '42501', message: 'permission denied for table admin_roles' } })));
  assert.equal(err.code, GUARD.ROLE_CHECK_FAILED);
  assert.equal(err.details.code, '42501');
});

test('guard works with clients that have no initialize() (older library builds)', async () => {
  const { requireOwnerAal2 } = await load();
  assert.equal((await requireOwnerAal2(fake({ noInitialize: true }))).id, 'owner-id');
});

test('loadTable: empty result is ok with zero rows; error is NEVER turned into an empty list', async () => {
  const { loadTable } = await load();
  const spec = { table: 'knowledge_articles', columns: 'id', order: [{ column: 'id' }], limit: 1000 };
  const empty = await loadTable(fake({ tables: { knowledge_articles: { data: [], error: null } } }), spec);
  assert.deepEqual([empty.ok, empty.rows], [true, []]);
  const rows = await loadTable(fake({ tables: { knowledge_articles: { data: [{ id: 1 }], error: null } } }), spec);
  assert.equal(rows.rows.length, 1);
  const failed = await loadTable(fake({ tables: { knowledge_articles: { data: null, error: { code: '42501', message: 'permission denied' } } } }), spec);
  assert.equal(failed.ok, false);
  assert.equal(failed.rows, undefined);
  assert.equal(failed.error.code, '42501');
  assert.match(failed.error.hint, /row-level-security|grant/i);
});

test('loadTable: null data without an error, thrown fetch errors and truncation are handled', async () => {
  const { loadTable } = await load();
  const spec = { table: 't', columns: '*', limit: 2 };
  assert.equal((await loadTable(fake({ tables: { t: { data: null, error: null } } }), spec)).error.code, 'BAD_RESPONSE');
  const thrower = { from() { throw new TypeError('Failed to fetch'); } };
  const r = await loadTable(thrower, spec);
  assert.deepEqual([r.ok, r.error.code], [false, 'NETWORK']);
  assert.equal((await loadTable(fake({ tables: { t: { data: [{}, {}], error: null } } }), spec)).truncated, true);
});

test('describeQueryError gives actionable hints for the realistic failure modes', async () => {
  const { describeQueryError } = await load();
  assert.match(describeQueryError({ code: '42703', message: 'column x does not exist' }).hint, /schema drift/);
  assert.match(describeQueryError({ code: 'PGRST301', message: 'JWT expired' }).hint, /token/i);
  assert.match(describeQueryError({ code: '42P01', message: 'relation does not exist' }).hint, /not found/);
  assert.match(describeQueryError(new TypeError('Failed to fetch')).hint, /could not be reached/);
});

test('describeGuardFailure explains origin differences and offers sign-in only when it helps', async () => {
  const { describeGuardFailure, OwnerGuardError, GUARD } = await load();
  const e = new OwnerGuardError(GUARD.NO_SESSION, 'x');
  const preview = describeGuardFailure(e, { origin: 'https://deploy-preview-66--site.netlify.app', productionOrigin: 'https://chef-ahmed-shokry.vercel.app' });
  assert.match(preview.text, /not on https:\/\/chef-ahmed-shokry\.vercel\.app/);
  assert.equal(preview.action.href, './login.html');
  const prod = describeGuardFailure(e, { origin: 'https://chef-ahmed-shokry.vercel.app', productionOrigin: 'https://chef-ahmed-shokry.vercel.app' });
  assert.doesNotMatch(prod.text, /not on/);
  assert.equal(describeGuardFailure(new OwnerGuardError(GUARD.NOT_OWNER, 'x')).action, null);
});

test('collectDiagnostics reports presence only and never leaks tokens, ids or e-mail', async () => {
  const { collectDiagnostics } = await load();
  const store = { 'sb-urizurpevvnlegkwvkzq-auth-token': JSON.stringify({ access_token: SECRET }), other: 'x' };
  const win = {
    location: { origin: 'https://chef-ahmed-shokry.vercel.app' },
    localStorage: Object.assign(Object.create({ setItem() { }, removeItem() { } }), store)
  };
  const d = await collectDiagnostics(fake(), { window: win, productionOrigin: 'https://chef-ahmed-shokry.vercel.app' });
  const dump = JSON.stringify(d);
  assert.equal(d.session, 'present');
  assert.deepEqual(d.storedSessionKeys, ['sb-urizurpevvnlegkwvkzq-auth-token']);
  assert.equal(d.onProductionOrigin, true);
  assert.deepEqual(d.assurance, { current: 'aal2', next: 'aal2' });
  for (const secret of [SECRET, 'SECRET_ACCESS_TOKEN', 'owner-id', 'o@example.test']) assert.ok(!dump.includes(secret), 'leaked ' + secret);
});

test('collectDiagnostics flags unavailable storage and an absent session', async () => {
  const { collectDiagnostics } = await load();
  const blocked = { location: { origin: 'https://x.test' }, get localStorage() { throw new Error('SecurityError'); } };
  const d = await collectDiagnostics(fake({ session: null }), { window: blocked });
  assert.match(d.localStorage, /unavailable/);
  assert.equal(d.storedSessionKeys, 'unreadable');
  assert.equal(d.session, 'absent');
});

test('requireSession classifies failures and never reaches role/AAL checks', async () => {
  const { requireSession, GUARD } = await load();
  const none = fake({ session: null });
  await assert.rejects(() => requireSession(none), e => e.code === GUARD.NO_SESSION);
  assert.deepEqual(none.calls, ['initialize', 'getSession']);
  const outage = fake({ userError: authErr('AuthRetryableFetchError', 0, undefined, 'Failed to fetch') });
  await assert.rejects(() => requireSession(outage), e => e.code === GUARD.AUTH_UNREACHABLE);
  const revoked = fake({ userError: authErr('AuthApiError', 403, 'session_not_found') });
  await assert.rejects(() => requireSession(revoked), e => e.code === GUARD.SESSION_REJECTED);
  const good = fake();
  const user = await requireSession(good);
  assert.equal(user.id, 'owner-id');
  assert.ok(!good.calls.includes('aal') && !good.calls.some(c => c.startsWith('from:')), 'requireSession must not query AAL or tables');
});

test('guard failures expose separate English and Arabic parts (for lang/dir markup)', async () => {
  const { describeGuardFailure, OwnerGuardError, GUARD } = await load();
  const arabic = /[\u0600-\u06FF]/;
  for (const code of Object.values(GUARD)) {
    const info = describeGuardFailure(new OwnerGuardError(code, 'x'), { origin: 'https://a.example', productionOrigin: 'https://b.example' });
    assert.ok(info.en && info.ar, `${code}: both parts present`);
    assert.ok(!arabic.test(info.en.replace(/https?:\/\/\S+/g, '')), `${code}: English part has no Arabic`);
    assert.ok(arabic.test(info.ar), `${code}: Arabic part is Arabic`);
    assert.equal(info.text, `${info.en} · ${info.ar}`);
  }
});

test('diagnostics contain no token, e-mail or user id', async () => {
  const { collectDiagnostics } = await load();
  const store = { 'sb-urizurpevvnlegkwvkzq-auth-token': 'VALUE_MUST_NOT_BE_READ', other: 'x', setItem() {}, removeItem() {} };
  const d = await collectDiagnostics(fake(), { window: { location: { origin: 'https://x.example' }, localStorage: store }, productionOrigin: 'https://x.example' });
  const json = JSON.stringify(d);
  assert.doesNotMatch(json, /SECRET_ACCESS_TOKEN|VALUE_MUST_NOT_BE_READ|owner-id|o@example\.test/);
  assert.deepEqual(d.storedSessionKeys, ['sb-urizurpevvnlegkwvkzq-auth-token']);
});
