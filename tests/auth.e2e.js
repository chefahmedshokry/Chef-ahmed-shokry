// Owner sign-in flows in a real browser with the self-hosted Supabase library.
// The Supabase API is simulated, and every other outside request is blocked and counted.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..');
const csp = JSON.parse(fs.readFileSync(path.join(root, 'vercel.json'))).headers[0].headers[0].value;
const API = 'urizurpevvnlegkwvkzq.supabase.co';
const USER = '11111111-1111-1111-1111-111111111111';
let passes = 0, failures = 0;
const check = (ok, name) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };

const b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
function fakeSupabase({ role = 'owner', enrolled = true } = {}) {
  const state = { calls: [], verified: enrolled };
  const factor = () => ({ id: 'factor-1', factor_type: 'totp', status: state.verified ? 'verified' : 'unverified', friendly_name: 'test' });
  const user = () => ({ id: USER, aud: 'authenticated', role: 'authenticated', email: 'owner@example.com', factors: enrolled || state.verified ? [factor()] : [] });
  const session = aal => {
    const exp = Math.floor(Date.now() / 1000) + 3600;
    const token = `${b64({ alg: 'HS256', typ: 'JWT' })}.${b64({ sub: USER, aal, exp, session_id: 's', amr: [] })}.c2ln`;
    return { access_token: token, token_type: 'bearer', expires_in: 3600, expires_at: exp, refresh_token: 'r', user: user() };
  };
  state.handle = async route => {
    const request = route.request(), url = new URL(request.url()), method = request.method();
    const cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*', 'access-control-expose-headers': 'content-range' };
    if (method === 'OPTIONS') return route.fulfill({ status: 204, headers: cors });
    const send = (body, status = 200, extra = {}) => route.fulfill({ status, headers: { ...cors, ...extra }, contentType: 'application/json', body: body === null ? '' : JSON.stringify(body) });
    const p = url.pathname, body = request.postData() ? request.postDataJSON() : null;
    state.calls.push(method + ' ' + p);
    if (p === '/auth/v1/token') return body.password === 'wrong' ? send({ code: 400, error_code: 'invalid_credentials', msg: 'Invalid login credentials' }, 400) : send(session('aal1'));
    if (p === '/auth/v1/user') return send(user());
    if (p === '/auth/v1/logout') return send(null, 204);
    if (p === '/auth/v1/factors') return send({ id: 'factor-1', type: 'totp', friendly_name: 'test', totp: { qr_code: '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"/>', secret: 'TESTSECRET', uri: 'otpauth://totp/test' } });
    if (p.endsWith('/challenge')) return send({ id: 'challenge-1', type: 'totp', expires_at: Math.floor(Date.now() / 1000) + 300 });
    if (p.endsWith('/verify')) {
      if (body.code !== '123456') return send({ code: 422, error_code: 'mfa_verification_failed', msg: 'Invalid TOTP code entered' }, 422);
      state.verified = true;
      return send(session('aal2'));
    }
    if (p === '/rest/v1/admin_roles') return send(role ? [{ role }] : []);
    if (p.startsWith('/rest/v1/knowledge_')) {
      if (method === 'HEAD') return send(null, 200, { 'content-range': '0-0/3' });
      if (method === 'POST') { state.saved = body; return send(null, 201); }
      return send([]);
    }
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
  const base = `http://localhost:${server.address().port}/auth/`;
  const browser = await chromium.launch();
  const outside = [], errors = [];
  const PREVIEW = 'test-branch-preview.vercel.app';
  async function open(options) {
    const api = fakeSupabase(options), context = await browser.newContext(), page = await context.newPage();
    await context.route('**/*', route => {
      const host = new URL(route.request().url()).hostname;
      if (host === 'localhost') return route.continue();
      if (host === API) return api.handle(route);
      if (host === PREVIEW) {
        const file = path.join(root, new URL(route.request().url()).pathname);
        const contentType = { '.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html' }[path.extname(file)];
        return route.fulfill({ path: file, contentType, headers: { 'Content-Security-Policy': csp } });
      }
      outside.push(host); return route.abort();
    });
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (/Content Security Policy/.test(m.text())) errors.push(m.text()); });
    return { api, page, context };
  }
  const at = (page, name) => page.waitForURL(base + name, { timeout: 8000 }).then(() => true, () => false);
  const has = (page, selector, text) => page.waitForFunction(([s, t]) => document.querySelector(s)?.textContent.includes(t), [selector, text], { timeout: 8000 }).then(() => true, () => false);
  const signIn = async (page, password = 'right') => {
    await page.goto(base + 'login.html');
    await page.fill('#email', 'owner@example.com');
    await page.fill('#password', password);
    await page.click('#submit');
  };
  try {
    let { api, page, context } = await open();
    await signIn(page, 'wrong');
    check(await has(page, '#status', 'Invalid login credentials'), 'wrong password is reported');
    await signIn(page);
    check(await at(page, 'verify-mfa.html'), 'password sign-in leads to MFA');
    await page.goto(base + 'owner.html');
    check(await at(page, 'verify-mfa.html'), 'password-only session cannot open owner page');
    await page.fill('#code', '000000'); await page.click('#verify');
    check(await has(page, '#status', 'Invalid TOTP'), 'wrong MFA code is reported');
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await at(page, 'owner.html') && await has(page, '#identity', 'AAL2 verified'), 'MFA code opens owner page');
    await page.goto(base + 'dashboard.html');
    check(await has(page, '#security-state', 'VERIFIED') && await has(page, '#article-count', '3'), 'dashboard verifies owner and loads counts after reload');
    await page.goto(base + 'content-management.html');
    check(await has(page, '#session-status', 'Secure owner session confirmed') && await has(page, '#records-list', 'No records'), 'content manager loads');
    await page.click('#categories-tab'); await page.click('#new-item');
    await page.fill('#slug', 'test-category'); await page.fill('#category-en', 'Test'); await page.fill('#category-ar', 'اختبار');
    await page.click('#save');
    check(await has(page, '#message', 'Saved securely') && api.saved.is_published === false, 'content manager saves an unpublished draft');
    await page.click('#signout');
    check(await at(page, 'login.html') && api.calls.includes('POST /auth/v1/logout'), 'sign out');
    await page.goto(base + 'owner.html');
    check(await has(page, '#status', 'No saved sign-in session'), 'owner page is closed after sign out');
    await context.close();

    ({ api, page, context } = await open({ enrolled: false }));
    await signIn(page);
    check(await at(page, 'setup-mfa.html'), 'account without MFA is sent to set-up');
    await page.click('#start');
    check(await has(page, '#secret', 'TESTSECRET') && await has(page, '#status', 'Scan the QR code'), 'authenticator set-up shows key');
    check(await page.$eval('#qr', img => img.complete && img.naturalWidth > 0), 'QR image displays under the security policy');
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await at(page, 'owner.html') && await has(page, '#identity', 'AAL2 verified'), 'set-up completes with AAL2');
    await context.close();

    ({ page, context } = await open({ role: null }));
    await signIn(page); await at(page, 'verify-mfa.html');
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await at(page, 'owner.html') && await has(page, '#status', 'not authorised'), 'non-owner is refused');
    await context.close();

    ({ api, page, context } = await open());
    const preview = name => `https://${PREVIEW}/auth/${name}`;
    await page.goto(preview('login.html'));
    await page.fill('#email', 'owner@example.com'); await page.fill('#password', 'right'); await page.click('#submit');
    await page.waitForURL(preview('verify-mfa.html'));
    await page.fill('#code', '123456'); await page.click('#verify');
    check(await page.waitForURL(preview('owner.html')).then(() => true, () => false) && await has(page, '#identity', 'AAL2 verified'), 'preview: sign-in and MFA work');
    await page.goto(preview('content-management.html'));
    await has(page, '#records-list', 'No records');
    await page.click('#categories-tab'); await page.click('#new-item');
    await page.fill('#slug', 'test-category'); await page.fill('#category-en', 'Test'); await page.fill('#category-ar', 'اختبار');
    await page.click('#save');
    check(await has(page, '#message', 'read-only') && !api.saved && !api.calls.some(c => c.startsWith('POST /rest/')), 'preview: saving is blocked before it reaches the database');
    await page.goto(preview('owner.html'));
    await page.click('#signout');
    check(await page.waitForURL(preview('login.html')).then(() => true, () => false) && api.calls.includes('POST /auth/v1/logout'), 'preview: sign out works');
    await context.close();

    ({ api, page, context } = await open({ enrolled: false }));
    await page.goto(preview('login.html'));
    await page.fill('#email', 'owner@example.com'); await page.fill('#password', 'right'); await page.click('#submit');
    await page.waitForURL(preview('setup-mfa.html'));
    await page.click('#start');
    check(await has(page, '#status', 'read-only') && !api.calls.includes('POST /auth/v1/factors'), 'preview: enrolling an authenticator is blocked');
    await context.close();

    check(outside.length === 0, 'no requests to other outside hosts ' + outside.join());
    check(errors.length === 0, 'no page or security-policy errors ' + errors.slice(0, 3).join(' | '));
  } catch (e) { check(false, e.message); }
  console.log(`passes ${passes} failures ${failures}`);
  await browser.close(); server.close(); process.exitCode = failures ? 1 : 0;
});
