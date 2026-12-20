// Guards the supply chain of the owner pages: every remote ES module must be loaded from an exact, pinned version.
// Run: node --test tests/dependency-pin.test.js   (offline, no network)
const test = require('node:test'), assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const PINNED = 'https://esm.sh/@supabase/supabase-js@2.117.3';

function files(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(e => e.isDirectory() ? files(path.join(dir, e.name)) : [path.join(dir, e.name)]);
}
const authFiles = files(path.join(ROOT, 'auth')).filter(f => /\.(js|html)$/.test(f));

test('every esm.sh import in auth/ names an exact semver version', () => {
  const found = [];
  for (const f of authFiles) for (const m of fs.readFileSync(f, 'utf8').matchAll(/https:\/\/esm\.sh\/[^"'`\s)]+/g)) found.push([path.relative(ROOT, f), m[0]]);
  assert.ok(found.length > 0, 'expected at least one esm.sh import');
  for (const [f, url] of found) assert.match(url, /@\d+\.\d+\.\d+(?:[/?]|$)/, `${f}: ${url} is not pinned to an exact version`);
});

test('supabase-js is imported exactly once, from the pinned URL', () => {
  const hits = authFiles.filter(f => /esm\.sh\/@supabase\/supabase-js@/.test(fs.readFileSync(f, 'utf8')) && !f.endsWith('README.md'));
  assert.deepEqual(hits.map(f => path.relative(ROOT, f)), ['auth/shared.js']);
  assert.ok(fs.readFileSync(path.join(ROOT, 'auth/shared.js'), 'utf8').includes(`"${PINNED}"`));
});

test('the storage key and session options are left at the library defaults', () => {
  const src = fs.readFileSync(path.join(ROOT, 'auth/shared.js'), 'utf8');
  assert.doesNotMatch(src, /storageKey|storage\s*:/, 'a custom storage key/storage would sign the owner out');
  assert.match(src, /persistSession: true/);
  assert.match(src, /autoRefreshToken: true/);
  assert.match(src, /flowType: "pkce"/);
});

test('no service-role key or secret is present in auth/', () => {
  for (const f of authFiles) {
    const src = fs.readFileSync(f, 'utf8');
    // Prose that warns against service keys is allowed in comments/messages; an actual key value is not.
    assert.doesNotMatch(src, /sb_secret_[A-Za-z0-9_-]{10,}|SERVICE_ROLE_KEY\s*[:=]/i, `${f}: secret-like text`);
    assert.doesNotMatch(src, /eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}/, `${f}: JWT-like string`);
  }
});

test('the CSP allows esm.sh and the project origin only', () => {
  const csp = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'), 'utf8')).headers.flatMap(h => h.headers).find(h => /content-security-policy$/i.test(h.key))?.value || '';
  assert.match(csp, /script-src 'self' 'unsafe-inline' https:\/\/esm\.sh/);
  assert.match(csp, /connect-src 'self' https:\/\/urizurpevvnlegkwvkzq\.supabase\.co/);
});
