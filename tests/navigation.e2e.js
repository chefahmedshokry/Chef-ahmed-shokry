// Run: node tests/navigation.e2e.js
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const root = path.resolve(__dirname, '..'), R = 'file://' + root + '/';
let failures = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) failures++; };
const EXPECT = [['#fundamentals'], ['sauces-emulsions.html'], ['meat-poultry-game.html', 'fish-seafood.html'],
  ['bakery-bread-science.html', 'pastry-desserts-chocolate.html'], ['kitchen-management-leadership.html'], ['food-safety-haccp.html']];
(async () => {
  const b = await chromium.launch();
  for (const width of [360, 1280]) for (const lang of ['en', 'ar']) {
    const p = await b.newPage({ viewport: { width, height: 800 } }), tag = `[${lang} ${width}]`;
    await p.goto(R + 'index.html?lang=' + lang);
    const tiles = await p.$$eval('#categoryGrid > *', els => els.map(e => e.matches('a') ? [e.getAttribute('href')] : [...e.querySelectorAll('a')].map(a => a.getAttribute('href'))));
    ok(JSON.stringify(tiles) === JSON.stringify(EXPECT), `${tag} category targets`);
    for (const h of EXPECT.flat().filter(h => !h.startsWith('#'))) {
      await p.goto(R + 'index.html?lang=' + lang);
      await p.click(`#categoryGrid a[href="${h}"], #categoryGrid a.tile[href="${h}"]`);
      await p.waitForLoadState();
      ok(fs.existsSync(path.join(root, h)) && p.url().includes(h) && await p.locator('h1').count() > 0, `${tag} click opens ${h}`);
    }
    await p.goto(R + 'index.html?lang=' + lang);
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${tag} home no overflow`);
    await p.close();
  }
  await b.close(); console.log('failures', failures); process.exit(failures ? 1 : 0);
})();
