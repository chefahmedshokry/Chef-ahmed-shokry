'use strict';
// Self-test of tests/supabase-real/run.mjs against a LOCAL EMULATOR of Auth and PostgREST over real PostgreSQL.
// This is NOT evidence about Supabase. Run through: bash tools/test_haccp_central.sh supabase-real-selftest.js
if (!process.env.HACCP_PG) {
  const r = require('child_process').spawnSync('bash', [require('path').resolve(__dirname, '..', 'tools', 'test_haccp_central.sh'), 'supabase-real-selftest.js'], { stdio: 'inherit' });
  process.exit(r.status === null ? 1 : r.status);
}
const { execFileSync, spawn } = require('child_process');
const http = require('http');
const path = require('path');
const lit = v => (v === null || v === undefined) ? 'null' : "'" + (typeof v === 'object' ? JSON.stringify(v) : String(v)).replace(/'/g, "''") + "'";
const ident = v => { if (!/^[a-z0-9_]+$/i.test(v)) throw new Error('identifier'); return v; };
const sql = text => execFileSync('psql', ['-d', 'central', '-U', 'postgres', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=verbose', '-qtAX'], { input: text, encoding: 'utf8', stdio: ['pipe', 'pipe', 'pipe'] }).trim();
const as = (claims, body) => sql(`set standard_conforming_strings = on;\nselect set_config('request.jwt.claims', ${lit(claims || {})}, false) \\g /dev/null\nset role ${claims ? 'authenticated' : 'anon'};\n${body};`);
const U = { OWNER: 'a0', EMPLOYEE: 'a4', SUPERVISOR: 'a3', FSM: 'a2', AUDITOR: 'a5' };
for (const k in U) U[k] = '00000000-0000-0000-0000-0000000000' + U[k];
const P = '10000000-0000-0000-0000-000000000001', OUT = '20000000-0000-0000-0000-000000000001';
sql(`insert into auth.users (id) values ${Object.values(U).map(v => `('${v}')`).join(',')};
  insert into public.admin_roles values ('${U.OWNER}', 'owner');
  insert into public.properties (id, name, country_code) values ('${P}', 'Hotel', 'EG');
  insert into public.outlets (id, property_id, name) values ('${OUT}', '${P}', 'Main kitchen');
  select set_config('request.jwt.claims', '{"sub":"${U.OWNER}","role":"authenticated","aal":"aal2"}', false) \\g /dev/null
  update public.profiles set active = true where true;
  insert into public.memberships (user_id, property_id, role) values ('${U.EMPLOYEE}', '${P}', 'employee'), ('${U.SUPERVISOR}', '${P}', 'supervisor'),
    ('${U.FSM}', '${P}', 'food_safety_manager'), ('${U.AUDITOR}', '${P}', 'auditor');`);

const tokens = { };
const token = (id, aal) => { const t = `${id}.${aal}`; tokens[t] = { sub: id, role: 'authenticated', aal }; return t; };
const fail = e => { const m = String(e.stderr || e.message).match(/ERROR:\s+([0-9A-Z]{5}):\s*(.*)/); const code = m ? m[1] : 'XX000';
  return [code.startsWith('PT') ? Number(code.slice(2)) : 400, { code, message: m ? m[2] : String(e.stderr || e.message) }]; };
function handle(method, url, bearer, body) {
  const claims = tokens[bearer] || null, u = new URL(url, 'http://x');
  if (u.pathname === '/auth/v1/token') { const id = U[body.email.split('@')[0]];
    return [200, { access_token: token(id, 'aal1'), user: { id, factors: [{ id, factor_type: 'totp', status: 'verified' }] } }]; }
  if (u.pathname.endsWith('/challenge')) return [200, { id: 'c' }];
  if (u.pathname.endsWith('/verify')) return [200, { access_token: token(claims.sub, 'aal2') }];
  try {
    if (u.pathname.startsWith('/rest/v1/rpc/')) {
      const name = ident(u.pathname.split('/').pop());
      const out = as(claims, `select to_json(public.${name}(${Object.entries(body).map(([k, v]) => `${ident(k)} => ${lit(v)}`).join(', ')}))`);
      return [200, out ? JSON.parse(out) : null];
    }
    const table = ident(u.pathname.split('/').pop());
    if (method === 'POST') { as(claims, `insert into public.${table} (${Object.keys(body).map(ident)}) values (${Object.values(body).map(lit)})`); return [201, []]; }
    const where = [...u.searchParams].filter(([k]) => !['select', 'limit'].includes(k)).map(([k, v]) => `${ident(k)} ${v.startsWith('eq.') ? '= ' + lit(v.slice(3)) : 'is true'}`);
    const q = `select ${u.searchParams.get('select').split(',').map(ident)} from public.${table}${where.length ? ' where ' + where.join(' and ') : ''} limit ${Number(u.searchParams.get('limit') || 100)}`;
    return [200, JSON.parse(as(claims, `select coalesce(json_agg(x), '[]') from (${q}) x`))];
  } catch (e) { return fail(e); }
}
const server = http.createServer((req, res) => {
  let raw = ''; req.on('data', c => raw += c); req.on('end', () => {
    const [status, data] = handle(req.method, req.url, (req.headers.authorization || '').slice(7), raw && JSON.parse(raw));
    res.writeHead(status, { 'content-type': 'application/json' }); res.end(JSON.stringify(data));
  });
});
server.listen(0, '127.0.0.1', () => {
  const env = { ...process.env, HACCP_TEST_URL: `http://127.0.0.1:${server.address().port}`, HACCP_TEST_ANON_KEY: 'anon', HACCP_TEST_CONFIRM: 'disposable-non-production' };
  for (const r of ['EMPLOYEE', 'SUPERVISOR', 'FSM', 'AUDITOR']) Object.assign(env, { [`HACCP_TEST_${r}_EMAIL`]: r + '@test.invalid', [`HACCP_TEST_${r}_PASSWORD`]: 'x', [`HACCP_TEST_${r}_TOTP`]: 'JBSWY3DPEHPK3PXP' });
  spawn('node', [path.join(__dirname, 'supabase-real', 'run.mjs')], { env, stdio: 'inherit' }).on('exit', code => { server.close(); process.exit(code); });
});
