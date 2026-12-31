// Integration checks against a REAL, NON-PRODUCTION Supabase project (Auth, TOTP MFA, PostgREST, RLS).
// It writes records that cannot be deleted, so use a disposable project. Nothing runs without all settings.
//   node tests/supabase-real/run.mjs        exit 0 passed · 1 failed · 2 NOT RUN
// See tests/supabase-real/README.md.
import { createHmac, randomUUID } from 'node:crypto';

const env = process.env;
const need = ['HACCP_TEST_URL', 'HACCP_TEST_ANON_KEY', 'HACCP_TEST_CONFIRM',
  ...['EMPLOYEE', 'SUPERVISOR', 'FSM', 'AUDITOR'].flatMap(r => [`HACCP_TEST_${r}_EMAIL`, `HACCP_TEST_${r}_PASSWORD`]),
  ...['SUPERVISOR', 'FSM', 'AUDITOR'].map(r => `HACCP_TEST_${r}_TOTP`)];
const missing = need.filter(k => !env[k]);
if (missing.length) { console.log('NOT RUN: missing ' + missing.join(', ')); process.exit(2); }
const url = env.HACCP_TEST_URL.replace(/\/$/, '');
if (url.includes('urizurpevvnlegkwvkzq')) { console.error('refusing to run against the production project'); process.exit(1); }
if (env.HACCP_TEST_CONFIRM !== 'disposable-non-production') { console.error('set HACCP_TEST_CONFIRM=disposable-non-production'); process.exit(1); }

let failures = 0, passes = 0;
const check = (name, ok, detail) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name + (ok || detail === undefined ? '' : ' :: ' + JSON.stringify(detail))); };

function totp(secret) {
  const bits = [...secret.replace(/[\s=]/g, '').toUpperCase()].map(c => 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'.indexOf(c).toString(2).padStart(5, '0')).join('');
  const key = Buffer.from(bits.match(/.{8}/g).map(b => parseInt(b, 2)));
  const counter = Buffer.alloc(8); counter.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac('sha1', key).update(counter).digest(), o = h[h.length - 1] & 15;
  return String((h.readUInt32BE(o) & 0x7fffffff) % 1e6).padStart(6, '0');
}
async function http(path, { token, body, method } = {}) {
  const response = await fetch(url + path, { method: method || (body ? 'POST' : 'GET'),
    headers: { apikey: env.HACCP_TEST_ANON_KEY, authorization: 'Bearer ' + (token || env.HACCP_TEST_ANON_KEY), 'content-type': 'application/json', prefer: 'return=representation' },
    body: body && JSON.stringify(body), signal: AbortSignal.timeout(30000) });
  const text = await response.text();
  let data; try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  return { status: response.status, ok: response.ok, data };
}
async function signIn(role) {
  const r = await http('/auth/v1/token?grant_type=password', { body: { email: env[`HACCP_TEST_${role}_EMAIL`], password: env[`HACCP_TEST_${role}_PASSWORD`] } });
  if (!r.ok) throw new Error(`sign-in failed for ${role}: ${r.status}`);
  return { id: r.data.user.id, token: r.data.access_token, factors: r.data.user.factors || [] };
}
async function stepUp(role, user) {
  const factor = user.factors.find(f => f.factor_type === 'totp' && f.status === 'verified');
  if (!factor) throw new Error(role + ' has no verified TOTP factor');
  const challenge = await http(`/auth/v1/factors/${factor.id}/challenge`, { token: user.token, body: {} });
  const verified = await http(`/auth/v1/factors/${factor.id}/verify`, { token: user.token, body: { challenge_id: challenge.data.id, code: totp(env[`HACCP_TEST_${role}_TOTP`]) } });
  if (!verified.ok) throw new Error(`MFA failed for ${role}: ${verified.status}`);
  return { ...user, token: verified.data.access_token };
}
const rpc = (user, name, args) => http('/rest/v1/rpc/' + name, { token: user.token, body: args });

const employee = await signIn('EMPLOYEE');
const supervisorWeak = await signIn('SUPERVISOR'), supervisor = await stepUp('SUPERVISOR', supervisorWeak);
const auditorWeak = await signIn('AUDITOR'), auditor = await stepUp('AUDITOR', auditorWeak);
const fsm = await stepUp('FSM', await signIn('FSM'));

const outlets = await http('/rest/v1/outlets?select=id,property_id&active=is.true&limit=1', { token: employee.token });
check('the employee can list an outlet', outlets.ok && outlets.data.length === 1, outlets.data);
const outlet = outlets.data[0];
const day = new Date(Date.now() - 864e5).toISOString().slice(0, 10);
const entry = (extra = {}, clientId = randomUUID()) => ({ p_property: outlet.property_id, p_outlet: outlet.id, p_type: 'other', p_date: day,
  p_data: { date: day, station: 'integration', result: 'Observation', notes: clientId, ...extra }, p_client_id: clientId, p_amends: null });

const anonymous = await http('/rest/v1/haccp_records?select=id&limit=1');
check('anonymous cannot read records', !anonymous.ok || anonymous.data.length === 0, anonymous);
check('anonymous cannot create', !(await http('/rest/v1/rpc/create_record', { body: entry() })).ok);
const direct = await http('/rest/v1/haccp_records', { token: employee.token, body: { property_id: outlet.property_id, outlet_id: outlet.id, record_type: 'other', record_date: day, data: {} } });
check('a direct table insert is refused', !direct.ok, direct);

const args = entry();
const first = await rpc(employee, 'create_record', args), second = await rpc(employee, 'create_record', args);
check('create returns an id, and a repeated send returns the same one', first.ok && second.ok && first.data === second.data, [first, second]);
const id = first.data;
const review = (user, version) => rpc(user, 'review_record', { p_id: id, p_expected_version: version, p_decision: 'approved', p_comment: '' });
check('the author cannot approve', !(await review(employee, 1)).ok);
check('a supervisor without MFA cannot approve', !(await review(supervisorWeak, 1)).ok);
const stale = await review(supervisor, 0);
check('a stale version is refused with PT409 / HTTP 409', stale.status === 409 && stale.data?.code === 'PT409', stale);
const approved = await review(supervisor, 1);
check('a supervisor with MFA approves the seen version', approved.ok, approved);

const parallel = await Promise.all(Array.from({ length: 20 }, () => rpc(employee, 'create_record', entry())));
check('20 concurrent creations all succeed with distinct ids', parallel.every(r => r.ok) && new Set(parallel.map(r => r.data)).size === 20, parallel.find(r => !r.ok));

const seen = await http(`/rest/v1/haccp_records?select=id&id=eq.${id}`, { token: auditor.token });
check('an auditor with MFA reads', seen.ok && seen.data.length === 1, seen);
const blind = await http(`/rest/v1/haccp_records?select=id&id=eq.${id}`, { token: auditorWeak.token });
check('an auditor without MFA reads nothing', blind.ok && blind.data.length === 0, blind);
check('an auditor cannot create', !(await rpc(auditor, 'create_record', entry())).ok);

const voided = await rpc(fsm, 'void_record', { p_id: id, p_expected_version: 1, p_reason: 'integration test cleanup' });
check('the Food Safety Manager voids with a reason', voided.ok, voided);
const versions = await http(`/rest/v1/haccp_record_versions?select=version&record_id=eq.${id}`, { token: fsm.token });
check('the history is still there after voiding', versions.ok && versions.data.length === 1, versions);

console.log(`passes ${passes} failures ${failures}`);
process.exit(failures ? 1 : 0);
