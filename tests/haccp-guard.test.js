'use strict';
const assert = require('node:assert/strict');
const test = require('node:test');

const ref = 'abcdefghijklmnopqrst';
const env = { HACCP_STAGING_REF: ref };
const prod = 'urizurpevvnlegkwvkzq';
const pooler = (user, host = 'aws-0-eu-west-2.pooler.supabase.com', query = '') => `postgresql://${user}:x@${host}:5432/postgres${query}`;

test('local and staging targets are accepted', async () => {
  const { check } = await import('../tools/haccp_guard.mjs');
  assert.equal(check('api', 'http://127.0.0.1:54321', {}), 'local');
  assert.equal(check('db', 'postgresql://postgres:postgres@127.0.0.1:54322/postgres', {}), 'local');
  assert.equal(check('api', `https://${ref}.supabase.co`, env), 'staging');
  assert.equal(check('db', pooler('postgres.' + ref), env), 'staging');
});

test('production and look-alikes are refused', async () => {
  const { check } = await import('../tools/haccp_guard.mjs');
  for (const [kind, value, e] of [
    ['api', `https://${prod}.supabase.co`, env],
    ['api', `https://${prod}.supabase.co`, { HACCP_STAGING_REF: prod }],
    ['db', pooler('postgres.' + prod), env],
    ['db', pooler('postgres.wichktbqcwagdolsppgn'), env],
    ['db', pooler('postgres.' + ref, 'aws-0-eu-west-2.pooler.supabase.com', '?host=db.' + prod + '.supabase.co'), env],
    ['db', pooler('postgres.' + ref, 'aws-0-eu-west-2.pooler.supabase.com', '?host=evil.example'), env],
    ['db', pooler('postgres.zzzzzzzzzzzzzzzzzzzz'), env],
    ['db', pooler('postgres.' + ref, 'evil.example'), env],
    ['api', 'https://api.example.com', env],
    ['api', `https://${ref}.supabase.co.evil.example`, env],
    ['api', `https://${ref}.supabase.co`, {}],
    ['db', '', env]
  ]) assert.throws(() => check(kind, value, e), `${kind} ${value}`);
});

test('on this branch the designated staging project is accepted only when named', async () => {
  const { check } = await import('../tools/haccp_guard.mjs');
  const designated = 'wichktbqcwagdolsppgn';
  assert.equal(check('api', `https://${designated}.supabase.co`, { HACCP_STAGING_REF: designated }), 'staging');
  assert.equal(check('db', pooler('postgres.' + designated), { HACCP_STAGING_REF: designated }), 'staging');
  assert.throws(() => check('api', `https://${designated}.supabase.co`, env));
});
