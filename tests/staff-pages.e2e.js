// Staff two-step and owner account pages in a real browser with the self-hosted Supabase library.
// The Supabase API is SIMULATED: this checks the pages, not Supabase.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..');
const csp = JSON.parse(fs.readFileSync(path.join(root, 'vercel.json'))).headers[0].headers[0].value;
const API = 'urizurpevvnlegkwvkzq.supabase.co';
const USER = '11111111-1111-1111-1111-111111111111', OTHER = '22222222-2222-2222-2222-222222222222';
let passes = 0, failures = 0;
const check = (ok, name) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };
const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');

function fake({ enrolled = false, role = null } = {}) {
  const state = { calls: [], verified: enrolled, active: false };
  const factors = () => state.verified ? [{ id: 'f1', factor_type: 'totp', status: 'verified', friendly_name: 't' }] : [];
  const user = () => ({ id: USER, aud: 'authenticated', role: 'authenticated', email: 'staff@example.test', factors: factors() });
  const session = aal => {
    const exp = Math.floor(Date.now() / 1000) + 3600;
    return { access_token: `${b64({ alg: 'HS256', typ: 'JWT' })}.${b64({ sub: USER, aal, exp, session_id: 's', amr: [] })}.c2ln`,
      token_type: 'bearer', expires_in: 3600, expires_at: exp, refresh_token: 'r', user: user() };
  };
  state.handle = route => {
    const request = route.request(), url = new URL(request.url()), method = request.method(), p = url.pathname;
    const cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' };
    if (method === 'OPTIONS') return route.fulfill({ status: 204, headers: cors });
    const send = (body, status = 200) => route.fulfill({ status, headers: cors, contentType: 'application/json', body: JSON.stringify(body) });
    const body = request.postData() ? request.postDataJSON() : null;
    state.calls.push(method + ' ' + p);
    if (p === '/auth/v1/token') return send(session(state.startAal || 'aal1'));
    if (p === '/auth/v1/user') return send(user());
    if (p === '/auth/v1/factors') return send({ id: 'f1', type: 'totp', friendly_name: 't', totp: { qr_code: '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"/>', secret: 'TESTSECRET', uri: 'otpauth://totp/test' } });
    if (p.endsWith('/challenge')) return send({ id: 'c1', type: 'totp', expires_at: Math.floor(Date.now() / 1000) + 300 });
    if (p.endsWith('/verify')) {
      if (body.code !== '123456') return send({ code: 422, error_code: 'mfa_verification_failed', msg: 'Invalid TOTP code entered' }, 422);
      state.verified = true; return send(session('aal2'));
    }
    if (p === '/rest/v1/admin_roles') return send(role ? [{ role }] : []);
    if (p === '/rest/v1/rpc/owner_accounts') return send([{ id: OTHER, email: '<b>new</b>@example.test', full_name: 'New', active: state.active }]);
    if (p === '/rest/v1/profiles' && method === 'PATCH') { state.patch = { body, filter: url.searchParams.get('id') }; state.active = body.active; return send([{ id: OTHER }]); }
    return send({ msg: 'unexpected ' + p }, 404);
  };
  return state;
}

const server = http.createServer((q, r) => {
  const file = path.join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  const type = { '.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html' }[path.extname(file)] || 'application/octet-stream';
  fs.readFile(file, (error, data) => { r.writeHead(error ? 404 : 200, { 'Content-Security-Policy': csp, 'Content-Type': type }); r.end(error ? '' : data); });
});

server.listen(0, async () => {
  const base = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  const errors = [], outside = [];
  async function open(options) {
    const api = fake(options), context = await browser.newContext(), page = await context.newPage();
    await context.route('**/*', route => {
      const host = new URL(route.request().url()).hostname;
      if (host === 'localhost') return route.continue();
      if (host === API) return api.handle(route);
      outside.push(host); return route.abort();
    });
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (/Content Security Policy/.test(m.text())) errors.push(m.text()); });
    page.on('dialog', d => d.accept());
    return { api, page, context };
  }
  const has = (page, selector, text) => page.waitForFunction(([s, t]) => document.querySelector(s)?.textContent.includes(t), [selector, text], { timeout: 8000 }).then(() => true, () => false);
  const signIn = async (page, query) => {
    await page.goto(base + 'auth/login.html' + query);
    await page.fill('#email', 'staff@example.test'); await page.fill('#password', 'right'); await page.click('#submit');
  };
  const landed = (page, file) => page.waitForURL(u => u.pathname.endsWith(file), { timeout: 8000 }).then(() => true, () => false);
  try {
    let { api, page, context } = await open();
    await page.goto(base + 'auth/staff-mfa.html');
    check(await has(page, '#status', 'Sign in first'), 'two-step page asks for sign-in');
    await signIn(page, '?next=haccp');
    check(await landed(page, '/haccp-central.html'), 'HACCP sign-in returns to the records page');
    await page.goto(base + 'auth/staff-mfa.html');
    check(await has(page, '#secret', 'TESTSECRET') && await page.getAttribute('#open', 'href') === 'otpauth://totp/test', 'a staff account without a factor is offered enrolment');
    await page.fill('#code', '000000'); await page.click('#verify');
    check(await has(page, '#status', 'Invalid TOTP'), 'wrong code is reported');
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await has(page, '#status', 'Verified') && !(await page.textContent('#secret')).includes('TESTSECRET'), 'verified, and the setup key is cleared');
    await context.close();

    ({ api, page, context } = await open({ enrolled: true }));
    await signIn(page, '?next=haccp'); await landed(page, '/haccp-central.html');
    await page.goto(base + 'auth/staff-mfa.html');
    await page.waitForSelector('#code', { state: 'visible' });
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await has(page, '#status', 'Verified') && !api.calls.includes('POST /auth/v1/factors'), 'an enrolled account only enters a code');
    await context.close();

    ({ api, page, context } = await open({ enrolled: true }));
    await signIn(page, '?next=https://evil.example');
    check(await landed(page, '/verify-mfa.html'), 'any other next value is ignored');
    await context.close();

    ({ api, page, context } = await open({ enrolled: true, role: 'owner' }));
    api.startAal = 'aal2';
    await signIn(page, ''); await landed(page, '/owner.html');
    await page.goto(base + 'auth/staff-accounts.html');
    check(await has(page, '#list', '<b>new</b>@example.test') && await page.locator('#list b').count() === 0, 'accounts are listed as text, not markup');
    await page.click('#list button');
    check(await has(page, '#status', 'Saved') && api.patch.body.active === true && api.patch.filter === 'eq.' + OTHER, 'owner activates one account');
    await context.close();

    check(errors.length === 0, 'no script or CSP errors ' + errors.join('; '));
    check(outside.length === 0, 'no other outside requests ' + outside.join(','));
  } catch (error) { check(false, error.message); }
  await browser.close(); server.close();
  console.log(`passes ${passes} failures ${failures}`);
  process.exit(failures ? 1 : 0);
});
