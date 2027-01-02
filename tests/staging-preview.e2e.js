// Builds the staging copy, serves it on a *.vercel.app name and watches where the browser goes.
// Supabase is SIMULATED: this proves the configuration is isolated, not that a hosted project works.
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..');
const copy = fs.mkdtempSync(path.join(os.tmpdir(), 'staging-'));
const STAGING = 'abcdefghijklmnopqrst', PROD = 'urizurpevvnlegkwvkzq', HOST = 'haccp-staging-test.vercel.app';
let passes = 0, failures = 0;
const check = (ok, name) => { ok ? passes++ : failures++; console.log((ok ? 'PASS ' : 'FAIL ') + name); };

for (const file of execFileSync('git', ['ls-files', '-z'], { cwd: root }).toString().split('\0').filter(Boolean)) {
  fs.mkdirSync(path.dirname(path.join(copy, file)), { recursive: true });
  fs.copyFileSync(path.join(root, file), path.join(copy, file));
}
execFileSync('python3', [path.join(root, 'tools/staging_preview.py'), copy, STAGING, 'sb_publishable_test'], { stdio: 'inherit' });

(async () => {
  const csp = JSON.parse(fs.readFileSync(path.join(copy, 'vercel.json'))).headers[0].headers[0].value;
  const browser = await chromium.launch();
  const context = await browser.newContext(), page = await context.newPage();
  const hosts = new Set(), posts = [], errors = [];
  await context.route('**/*', route => {
    const request = route.request(), url = new URL(request.url());
    hosts.add(url.hostname);
    if (url.hostname === HOST) {
      const file = path.join(copy, decodeURIComponent(url.pathname));
      const type = { '.js': 'text/javascript', '.css': 'text/css', '.html': 'text/html' }[path.extname(file)] || 'application/octet-stream';
      if (!fs.existsSync(file) || !fs.statSync(file).isFile()) return route.fulfill({ status: 404, body: '' });
      return route.fulfill({ status: 200, headers: { 'Content-Security-Policy': csp, 'Content-Type': type }, body: fs.readFileSync(file) });
    }
    if (url.hostname !== STAGING + '.supabase.co') return route.abort();
    if (request.method() !== 'OPTIONS') posts.push(request.method() + ' ' + url.pathname);
    return route.fulfill({ status: 200, contentType: 'application/json', body: '{}', headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' } });
  });
  page.on('console', m => { if (/Content Security Policy/.test(m.text())) errors.push(m.text()); });
  try {
    await page.goto(`https://${HOST}/auth/login.html`);
    const status = await page.evaluate(async () => {
      const { getClient } = await import('./shared.js');
      return (await getClient().rpc('owner_accounts')).status;
    });
    check(status === 200 && posts.includes('POST /rest/v1/rpc/owner_accounts'), 'a staging preview may write to the staging project');
    await page.goto(`https://${HOST}/haccp-central.html`);
    await page.waitForLoadState('networkidle');
    check(!hosts.has(PROD + '.supabase.co'), 'nothing contacts production');
    check(errors.length === 0, 'no CSP errors ' + errors.join('; '));
  } finally {
    await browser.close();
    fs.rmSync(copy, { recursive: true, force: true });
  }
  console.log(`${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch(error => { console.error(error); process.exit(1); });
