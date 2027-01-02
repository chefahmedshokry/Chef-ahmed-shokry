// End-to-end drill against a REAL Supabase Auth, PostgREST and Postgres: never a mock.
// Source: the local stack started by the Supabase CLI (HACCP_MODE=local) or the disposable staging project
// (HACCP_MODE=staging). Restore and rollback targets are always a fresh local stack.
//   node tests/supabase-stack/drill.mjs <local-stack-workdir> <output-dir>
// Passwords and TOTP secrets are generated here, kept in memory and never printed.
import { execFileSync } from 'node:child_process';
import { createHmac, randomBytes, randomUUID } from 'node:crypto';
import { mkdirSync, readFileSync, readdirSync, writeFileSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { check as guard } from '../../tools/haccp_guard.mjs';

const root = resolve(import.meta.dirname, '../..');
const [workdir, out] = process.argv.slice(2).map(p => p && resolve(p));
if (!workdir || !out) { console.error('usage: drill.mjs <local-stack-workdir> <output-dir>'); process.exit(2); }
mkdirSync(join(out, 'private'), { recursive: true });
const env = process.env, mode = env.HACCP_MODE;

const results = [], phases = ['preflight', 'accounts', 'backup-before', 'migrate', 'mfa', 'onboarding', 'roles', 'isolation', 'concurrency', 'database', 'backup-after', 'restore', 'rollback'];
let phase = 'preflight', stopped = null;
const record = (name, ok, detail) => {
  results.push({ phase, name, status: ok ? 'VERIFIED' : 'FAILED', ...(ok || detail === undefined ? {} : { detail: redact(detail) }) });
  console.log((ok ? 'PASS ' : 'FAIL ') + phase + ': ' + name);
};
const secrets = [];
const redact = value => {
  let text = typeof value === 'string' ? value : JSON.stringify(value);
  for (const s of secrets.filter(Boolean)) text = text.split(s).join('***');
  return String(text).replace(/eyJ[\w.-]+/g, '***').replace(/postgres(ql)?:\/\/\S+/g, '***').slice(0, 2500);
};
const must = (ok, what, detail) => { record(what, ok, detail); if (!ok) throw new Error('cannot continue after: ' + what); };

// ---------------------------------------------------------------- stack and database
const cli = (...args) => execFileSync('supabase', [...args, '--workdir', workdir], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
function localStack() {
  const map = Object.fromEntries(cli('status', '-o', 'env').split('\n').map(l => l.match(/^([A-Z_]+)="?(.*?)"?$/)).filter(Boolean).map(m => [m[1], m[2]]));
  secrets.push(map.ANON_KEY, map.SERVICE_ROLE_KEY);
  return { url: map.API_URL, anon: map.ANON_KEY, service: map.SERVICE_ROLE_KEY, db: map.DB_URL };
}
// A restarted stack is not ready at once, and connections kept open to the old one are dead.
async function freshStack() {
  cli('stop', '--no-backup'); cli('start');
  const stack = localStack();
  for (let attempt = 1; ; attempt++) {
    try { if ((await fetch(stack.url + '/auth/v1/health', { headers: { apikey: stack.anon }, signal: AbortSignal.timeout(5000) })).ok) return stack; }
    catch (error) { if (attempt >= 30) throw error; }
    if (attempt >= 30) throw new Error('the restarted stack did not become ready');
    await new Promise(r => setTimeout(r, 2000));
  }
}

let target;
const psql = (args, input) => execFileSync('psql', [target.db, '-X', '-v', 'ON_ERROR_STOP=1', '-qtA', ...args], { encoding: 'utf8', input, stdio: ['pipe', 'pipe', 'pipe'] }).trim();
const applyFile = file => psql([...(/^begin;/mi.test(readFileSync(file, 'utf8')) ? [] : ['--single-transaction']), '-f', file]);
const backup = (cmd, db, dir) => execFileSync('bash', [join(root, 'tools/haccp_hosted_backup.sh'), cmd, db, dir], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });

// ---------------------------------------------------------------- API
async function http(path, { token, body, method, key } = {}) {
  const apikey = key || target.anon;
  const response = await fetch(target.url + path, { method: method || (body ? 'POST' : 'GET'),
    headers: { apikey, authorization: 'Bearer ' + (token || apikey), 'content-type': 'application/json', prefer: 'return=representation' },
    body: body && JSON.stringify(body), signal: AbortSignal.timeout(30000) });
  const text = await response.text();
  let data; try { data = text ? JSON.parse(text) : null; } catch { data = text; }
  return { ok: response.ok, status: response.status, data };
}
const rpc = (user, name, args) => http('/rest/v1/rpc/' + name, { token: user.token, body: args });
// A refusal must be the expected one: any other error is a failure, not a pass.
const refused = (name, r, code) => record(name, !r.ok && r.data?.code === code, r);
const returned = (name, r, n) => record(name, r.ok && Array.isArray(r.data) && r.data.length === n, r);

const totp = secret => {
  const bits = [...secret.replace(/[\s=]/g, '').toUpperCase()].map(c => 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'.indexOf(c).toString(2).padStart(5, '0')).join('');
  const counter = Buffer.alloc(8); counter.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000)));
  const h = createHmac('sha1', Buffer.from(bits.match(/.{8}/g).map(b => parseInt(b, 2)))).update(counter).digest(), o = h[h.length - 1] & 15;
  return String((h.readUInt32BE(o) & 0x7fffffff) % 1e6).padStart(6, '0');
};
const run = randomBytes(4).toString('hex');
async function createUser(name) {
  const email = `haccp-${name.toLowerCase()}-${run}@example.test`, password = randomBytes(24).toString('base64url');
  secrets.push(password);
  const r = await http('/auth/v1/admin/users', { key: target.service, body: { email, password, email_confirm: true, user_metadata: { full_name: 'Test ' + name } } });
  must(r.ok && r.data.id, 'create synthetic account ' + name, r.status);
  return { name, id: r.data.id, email, password };
}
async function signIn(user) {
  const r = await http('/auth/v1/token?grant_type=password', { body: { email: user.email, password: user.password } });
  must(r.ok, 'sign in ' + user.name, r.status);
  return { ...user, token: r.data.access_token };
}
// enrol exactly as the staff page does, then raise this session to aal2
async function stepUp(user) {
  const factor = await http('/auth/v1/factors', { token: user.token, body: { factor_type: 'totp', friendly_name: 'drill' } });
  must(factor.ok, 'enrol TOTP ' + user.name, factor);
  secrets.push(factor.data.totp.secret);
  const challenge = await http(`/auth/v1/factors/${factor.data.id}/challenge`, { token: user.token, body: {} });
  const bad = await http(`/auth/v1/factors/${factor.data.id}/verify`, { token: user.token, body: { challenge_id: challenge.data.id, code: String((Number(totp(factor.data.totp.secret)) + 500000) % 1e6).padStart(6, '0') } });
  record('a wrong TOTP code is refused for ' + user.name, !bad.ok, bad.status);
  const again = await http(`/auth/v1/factors/${factor.data.id}/challenge`, { token: user.token, body: {} });
  const verified = await http(`/auth/v1/factors/${factor.data.id}/verify`, { token: user.token, body: { challenge_id: again.data.id, code: totp(factor.data.totp.secret) } });
  must(verified.ok, 'verify TOTP ' + user.name, verified.status);
  const claims = JSON.parse(Buffer.from(verified.data.access_token.split('.')[1], 'base64url'));
  record('session reaches aal2 for ' + user.name, claims.aal === 'aal2', claims.aal);
  return { ...user, token: verified.data.access_token };
}

const migrations = readdirSync(join(root, 'supabase/migrations')).sort();
const siteOnly = m => m.startsWith('20261219');

async function main() {
  // ---- preflight: guard first, then refuse anything that is not empty
  if (mode !== 'local' && mode !== 'staging') throw new Error('HACCP_MODE must be local or staging');
  target = mode === 'local' ? localStack() : { url: env.HACCP_STAGING_URL, anon: env.HACCP_STAGING_ANON_KEY, service: env.HACCP_STAGING_SERVICE_ROLE_KEY, db: env.HACCP_STAGING_DB_URL };
  secrets.push(target.anon, target.service, target.db, env.HACCP_STAGING_DB_PASSWORD);
  must(guard('api', target.url) === mode && guard('db', target.db) === mode, 'target passes the production guard');
  must(psql(['-c', "select count(*) from pg_tables where schemaname in ('public','private')"]) === '0', 'target database is empty');
  must(psql(['-c', 'show server_version_num']).startsWith('17'), 'server is PostgreSQL 17');

  // ---- the state production is in today: site tables and accounts, no HACCP
  phase = 'accounts';
  applyFile(join(root, 'tests/supabase-stack/prereq.sql'));
  for (const m of migrations.filter(siteOnly)) applyFile(join(root, 'supabase/migrations', m));
  const owner = await createUser('Owner'), legacy = await createUser('Legacy');
  psql(['-c', `insert into public.admin_roles values ('${owner.id}', 'owner')`]);
  const signup = await http('/auth/v1/signup', { body: { email: `x-${run}@example.test`, password: randomBytes(24).toString('base64url') } });
  record('public sign-up is disabled', !signup.ok, signup.status);

  phase = 'backup-before';
  backup('backup', target.db, join(out, 'private/before'));
  record('backup of the pre-HACCP state', true);

  phase = 'migrate';
  for (const m of migrations.filter(m => !siteOnly(m))) { applyFile(join(root, 'supabase/migrations', m)); record(m, true); }
  psql(['-c', "notify pgrst, 'reload schema'"]);
  await new Promise(r => setTimeout(r, 5000));

  phase = 'mfa';
  const users = { owner, legacy };
  for (const n of ['Admin', 'Manager', 'Auditor', 'Supervisor', 'Employee', 'EmployeeB', 'ManagerB']) users[n.toLowerCase()] = await createUser(n);
  for (const k of Object.keys(users)) users[k] = await signIn(users[k]);
  const weak = { ...users };
  for (const k of ['owner', 'admin', 'manager', 'auditor', 'supervisor', 'managerb']) users[k] = await stepUp(users[k]);
  const { admin, manager, auditor, supervisor, employee, employeeb, managerb } = users, boss = users.owner;

  phase = 'onboarding';
  const mine = (id, token) => http(`/rest/v1/profiles?select=id,active&id=eq.${id}`, { token });
  const before = await mine(legacy.id, users.legacy.token);
  record('an account older than HACCP has an inactive profile', before.data?.length === 1 && before.data[0].active === false, before);
  record('a new account gets an inactive profile', (await mine(employee.id, employee.token)).data?.[0]?.active === false);
  refused('owner without MFA cannot list accounts', await rpc(weak.owner, 'owner_accounts', {}), '42501');
  returned('owner with MFA lists every account', await rpc(boss, 'owner_accounts', {}), 9);
  const activate = (user, id) => http(`/rest/v1/profiles?id=eq.${id}`, { token: user.token, method: 'PATCH', body: { active: true } });
  refused('an account cannot activate itself', await activate(employee, employee.id), '42501');
  returned('owner without MFA changes nothing', await activate(weak.owner, employee.id), 0);
  for (const u of Object.values(users)) returned('owner with MFA activates ' + u.name, await activate(boss, u.id), 1);

  const insert = (user, table, body) => http('/rest/v1/' + table, { token: user.token, body });
  const site = async name => {
    const p = await insert(boss, 'properties', { name, country_code: 'EG' });
    must(p.ok, 'owner creates property ' + name, p);
    const o = await insert(boss, 'outlets', { property_id: p.data[0].id, name: name + ' kitchen' });
    must(o.ok, 'owner creates outlet ' + name, o);
    return { property: p.data[0].id, outlet: o.data[0].id };
  };
  const a = await site('A'), b = await site('B');
  const member = (by, user, where, role) => insert(by, 'memberships', { user_id: user.id, property_id: where.property, role });
  for (const [u, where, role] of [[admin, a, 'admin'], [manager, a, 'food_safety_manager'], [auditor, a, 'auditor'], [supervisor, a, 'supervisor'],
    [employee, a, 'employee'], [managerb, b, 'food_safety_manager'], [employeeb, b, 'employee']]) returned(`owner grants ${role} to ${u.name}`, await member(boss, u, where, role), 1);

  phase = 'roles';
  returned('Administrator with MFA adds staff to own property', await member(admin, users.legacy, a, 'employee'), 1);
  refused('Administrator cannot grant Food Safety Manager', await member(admin, users.legacy, a, 'food_safety_manager'), '42501');
  refused('Administrator cannot act in another property', await member(admin, users.legacy, b, 'employee'), '42501');
  refused('Administrator without MFA cannot add staff', await member(weak.admin, users.legacy, a, 'supervisor'), '42501');
  refused('Administrator cannot list every account', await rpc(admin, 'owner_accounts', {}), '42501');

  const day = new Date(Date.now() - 864e5).toISOString().slice(0, 10);
  const entry = (where = a, clientId = randomUUID()) => ({ p_property: where.property, p_outlet: where.outlet, p_type: 'other', p_date: day,
    p_data: { date: day, station: 'drill', result: 'Observation', notes: clientId }, p_client_id: clientId, p_amends: null });
  const anonymous = await http('/rest/v1/haccp_records?select=id&limit=1');
  record('anonymous cannot read records', anonymous.data?.code === '42501' || (anonymous.ok && anonymous.data.length === 0), anonymous);
  refused('anonymous cannot create', await http('/rest/v1/rpc/create_record', { body: entry() }), '42501');
  refused('a direct table insert is refused', await insert(employee, 'haccp_records', { property_id: a.property, outlet_id: a.outlet, record_type: 'other', record_date: day, data: {} }), '42501');
  const args = entry(), first = await rpc(employee, 'create_record', args), second = await rpc(employee, 'create_record', args);
  must(first.ok, 'employee creates a record', first);
  record('a repeated send returns the same record', second.ok && first.data === second.data, second);
  record('an old account works once activated and given a role', (await rpc(users.legacy, 'create_record', entry())).ok);
  refused('a request queued by someone else is refused (PT401)', await rpc(employee, 'create_record', { ...entry(), p_actor: supervisor.id }), 'PT401');
  const review = (user, id, version = 1) => rpc(user, 'review_record', { p_id: id, p_expected_version: version, p_decision: 'approved', p_comment: '' });
  const own = await rpc(supervisor, 'create_record', entry());
  must(own.ok, 'supervisor creates a record', own);
  refused('a supervisor with MFA cannot approve their own record', await review(supervisor, own.data), '42501');
  refused('an employee cannot approve', await review(employee, first.data), '42501');
  refused('a supervisor without MFA cannot approve', await review(weak.supervisor, first.data), '42501');
  refused('a stale version is refused (PT409)', await review(supervisor, first.data, 0), 'PT409');
  record('a supervisor with MFA approves', (await review(supervisor, first.data)).ok);
  const one = user => http(`/rest/v1/haccp_records?select=id&id=eq.${first.data}`, { token: user.token });
  returned('auditor with MFA reads', await one(auditor), 1);
  returned('auditor without MFA reads nothing', await one(weak.auditor), 0);
  refused('auditor cannot create', await rpc(auditor, 'create_record', entry()), '42501');
  // lock_record answers "not found" to anyone without a writing role, so it does not reveal that a record exists
  const state = async () => JSON.stringify((await http(`/rest/v1/haccp_records?select=status,current_version&id=eq.${first.data}`, { token: manager.token })).data);
  const approved = await state();
  refused('auditor cannot approve', await review(auditor, first.data), 'P0002');
  record('the record is unchanged after the auditor attempt', (await state()) === approved, approved);

  phase = 'isolation';
  const theirs = await rpc(employeeb, 'create_record', entry(b));
  must(theirs.ok, 'property B records', theirs);
  for (const u of [employee, supervisor, manager, admin, auditor]) returned(u.name + ' of A cannot read B', await http(`/rest/v1/haccp_records?select=id&id=eq.${theirs.data}`, { token: u.token }), 0);
  returned('Manager of B cannot read A', await one(managerb), 0);
  const untouched = await state();
  refused('Manager of B cannot void in A', await rpc(managerb, 'void_record', { p_id: first.data, p_expected_version: 1, p_reason: 'cross property' }), 'P0002');
  record('the record is unchanged after the other property tried', untouched.includes('approved') && (await state()) === untouched, untouched);
  refused('employee of A cannot create in B', await rpc(employee, 'create_record', entry(b)), '42501');
  record('Manager of A voids with a reason', (await rpc(manager, 'void_record', { p_id: first.data, p_expected_version: 1, p_reason: 'drill cleanup' })).ok);
  returned('history remains after voiding', await http(`/rest/v1/haccp_record_versions?select=version&record_id=eq.${first.data}`, { token: manager.token }), 1);

  phase = 'concurrency';
  const parallel = await Promise.all(Array.from({ length: 30 }, () => rpc(employee, 'create_record', entry())));
  record('30 parallel creations succeed with distinct ids', parallel.every(r => r.ok) && new Set(parallel.map(r => r.data)).size === 30, parallel.find(r => !r.ok));
  const same = entry(), twice = await Promise.all([rpc(employee, 'create_record', same), rpc(employee, 'create_record', same)]);
  record('two parallel sends of one entry make one record', twice.every(r => r.ok) && twice[0].data === twice[1].data, twice);
  const race = await Promise.all([review(supervisor, parallel[0].data), review(manager, parallel[0].data)]);
  record('of two parallel approvals exactly one wins', race.filter(r => r.ok).length === 1 && race.find(r => !r.ok)?.data?.code === 'PT409', race);

  phase = 'database';
  record('postgres bypasses RLS (needed under FORCE RLS)', psql(['-c', "select rolbypassrls from pg_roles where rolname = 'postgres'"]) === 't');
  record('RLS is enabled on every public table', psql(['-c', "select count(*) from pg_class where relnamespace = 'public'::regnamespace and relkind = 'r' and not relrowsecurity"]) === '0');
  record('verify_integrity reports no problem', psql(['-c', 'select count(*) from public.verify_integrity()']) === '0');

  phase = 'backup-after';
  backup('backup', target.db, join(out, 'private/after'));
  record('backup with data, checkpoint and fingerprint', existsSync(join(out, 'private/after/checkpoint.json')));

  phase = 'restore';
  target = await freshStack();
  process.env.HACCP_RESTORE_DRY_RUN = '1';
  backup('restore', target.db, join(out, 'private/after'));
  delete process.env.HACCP_RESTORE_DRY_RUN;
  record('restore dry run verifies and leaves the target empty', psql(['-c', "select to_regclass('public.haccp_records') is null"]) === 't');
  backup('restore', target.db, join(out, 'private/after'));
  record('restored into a fresh stack: checkpoint, rows, grants, policies and triggers match', true);
  const back = await signIn(employee);
  record('a restored account signs in', Boolean(back.token));

  phase = 'rollback';
  target = await freshStack();
  backup('restore', target.db, join(out, 'private/before'));
  record('rolled back to the pre-HACCP backup: state matches', true);
  record('no HACCP tables remain', psql(['-c', "select to_regclass('public.haccp_records') is null"]) === 't');
  record('the old account still signs in', Boolean((await signIn(legacy)).token));
}

try { await main(); }
catch (error) {
  // Database errors first. CONTEXT and DETAIL lines are left out: they can quote a whole row.
  const lines = String(error.stderr || '').split('\n');
  const errors = lines.filter(l => /(ERROR|FATAL|GUARD):|refus|fails verification|differs from|^[<>] /.test(l)).map(l => l.replace(/^psql:\S*\/([^\/\s]+):/, '$1:'));
  const rest = lines.filter(l => l && !/CONTEXT:|DETAIL:|^COPY /.test(l)).slice(-4);
  stopped = redact((errors.length ? errors : [error.message.split('\n')[0], ...rest]).join(' | '));
  results.push({ phase, name: 'stopped', status: 'FAILED', detail: stopped });
  console.log('FAIL ' + phase + ': ' + stopped);
}
for (const p of phases) if (!results.some(r => r.phase === p)) results.push({ phase: p, name: 'whole phase', status: 'NOT RUN' });
const count = s => results.filter(r => r.status === s).length;
const report = { mode, commit: env.GITHUB_SHA || null, at: new Date().toISOString(), verified: count('VERIFIED'), failed: count('FAILED'), notRun: count('NOT RUN'), results };
writeFileSync(join(out, 'report.json'), JSON.stringify(report, null, 2));
// Annotations can be read through the GitHub API without downloading the report; details are already redacted.
if (env.GITHUB_ACTIONS) {
  const line = text => String(text).replace(/%/g, '%25').replace(/\r/g, '%0D').replace(/\n/g, '%0A');
  console.log(`::notice title=Drill counts::VERIFIED ${report.verified} FAILED ${report.failed} NOT RUN ${report.notRun}`);
  for (const r of results.filter(r => r.status === 'FAILED').slice(0, 9)) console.log(`::error title=Drill ${r.phase}::${line(r.name + (r.detail ? ': ' + r.detail : ''))}`);
}
writeFileSync(join(out, 'report.md'), [`# HACCP ${mode} drill`, `Commit ${report.commit || 'unknown'} · ${report.at}`,
  `**VERIFIED ${report.verified} · FAILED ${report.failed} · NOT RUN ${report.notRun}**`, '', '| Phase | Check | Result |', '|---|---|---|',
  ...results.map(r => `| ${r.phase} | ${r.name} | ${r.status}${r.detail ? ': ' + r.detail.replace(/[|\n\r]/g, ' ') : ''} |`), ''].join('\n'));
process.exit(report.failed || report.notRun ? 1 : 0);
