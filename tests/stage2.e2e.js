// Run: node tests/stage2.e2e.js
const { chromium } = require('playwright'), path = require('path');
const R = 'file://' + path.resolve(__dirname, '..') + '/';
let passes = 0, failures = 0;
const ok = (c, m) => { if (c) passes++; else { failures++; console.log('FAIL ' + m); } };
const AR = /[؀-ۿ]/;
(async () => {
  const b = await chromium.launch();
  for (const width of [360, 1280]) for (const lang of ['en', 'ar']) {
    const ctx = await b.newContext({ viewport: { width, height: 800 } }), p = await ctx.newPage(), errors = [];
    p.on('pageerror', e => errors.push(e.message));
    const other = lang === 'en' ? 'ar' : 'en', tag = `[${lang} ${width}]`;
    for (const [file, toggle, box, heading, close, openFn, n] of [
      ['index.html', '#langBtn', '#moduleDetail', '#detailContent h3', '#closeDetail', 'openModule', 8],
      ['sauces-emulsions.html', '#lang', '#detail', '#body h2', '#close', 'openChapter', 12]]) {
      await p.goto('about:blank'); await p.goto(R + file + '?lang=' + lang);
      const title = () => p.locator(heading).first().textContent();
      for (let i = 0; i < n; i++) {
        await p.evaluate(([f, i]) => window[f](i), [openFn, i]);
        const first = await title();
        await p.click(toggle);
        const second = await p.locator(heading).count() ? await title() : '';
        ok(await p.locator(box).isVisible() && second && second !== first && AR.test(second) === (other === 'ar'), `${tag} ${file} item ${i + 1} stays open in ${other}`);
        await p.click(toggle);
        ok(await p.locator(box).isVisible() && await title() === first, `${tag} ${file} item ${i + 1} returns to the same text`);
      }
      await p.click(close); await p.click(toggle);
      ok(!await p.locator(box).isVisible(), `${tag} ${file} closed item stays closed`);
      await p.click(toggle);
      await p.goto('about:blank'); await p.goto(R + file + `?lang=${lang}#${file === 'index.html' ? 'lesson' : 'chapter'}-3`);
      await p.click(toggle);
      ok(await p.locator(box).isVisible(), `${tag} ${file} deep-linked item survives the switch`);
    }
    await p.goto(R + 'search.html?lang=' + lang);
    ok(!await p.locator('.filters').isVisible() && !await p.locator('#more').isVisible() && !await p.locator('#clear').isVisible(), `${tag} no controls before a query`);
    await p.fill('#q', lang === 'ar' ? 'ا' : 'a');
    const rows = () => p.locator('#results li').count();
    const total = async () => +(await p.locator('#count').innerText()).match(/\d+/)[0];
    const all = await total();
    ok(all > 100 && await rows() === 50 && await p.locator('#more').isVisible(), `${tag} first 50 of ${all} with a button`);
    await p.click('#more');
    ok(await rows() === 100 && await p.evaluate(() => document.activeElement === document.querySelectorAll('#results li a')[50]), `${tag} show more adds 50 and moves focus`);
    while (await p.locator('#more').isVisible()) await p.click('#more');
    ok(await rows() === all, `${tag} every result reachable ${await rows()}/${all}`);
    ok(new Set(await p.$$eval('#results li a', a => a.map(x => x.getAttribute('href')))).size === all, `${tag} no duplicate results`);
    // filters
    const num = async (sel, value) => +(await p.locator(`${sel} option[value="${value}"]`).textContent()).match(/\((\d+)\)$/)[1];
    for (const type of ['lesson', 'chapter', 'recipe']) {
      await p.selectOption('#f-type', type);
      const want = await num('#f-type', type);
      ok(await total() === want && await rows() === Math.min(50, want), `${tag} type ${type}: ${want}`);
    }
    await p.selectOption('#f-type', ''); await p.selectOption('#f-section', '2');
    const two = await num('#f-section', '2');
    ok(await total() === two && (await p.$$eval('#results li a', a => a.every(x => /^sauces-(emulsions|advanced)\.html/.test(x.getAttribute('href'))))), `${tag} section 02 only`);
    await p.selectOption('#f-type', 'recipe');
    ok(await p.$$eval('#results li a', a => a.length > 0 && a.every(x => /^sauces-advanced\.html#sau-/.test(x.getAttribute('href')))), `${tag} section and type combine`);
    await p.click('#langBtn');
    ok(await p.inputValue('#f-section') === '2' && await p.inputValue('#f-type') === 'recipe' && AR.test(await p.locator('label[for=f-type]').textContent()) === (other === 'ar'), `${tag} filters survive the language switch`);
    await p.click('#langBtn');
    await p.selectOption('#f-type', 'lesson');
    ok(await rows() === 0 && await p.locator('#clear').isVisible() && await p.locator('#count').innerText() !== '', `${tag} empty combination explains itself`);
    await p.click('#clear');
    ok(await total() === all && await p.inputValue('#f-section') === '' && !await p.locator('#clear').isVisible(), `${tag} clear filters`);
    await p.fill('#q', 'koshary');
    ok(await p.locator('#results a[href="international-cuisines.html#cui-001"]').count() === 1, `${tag} koshary finds Koshari`);
    await p.fill('#q', 'zzzzqq');
    ok(await rows() === 0 && !await p.locator('#more').isVisible(), `${tag} no match`);
    await p.fill('#q', '');
    ok(!await p.locator('.filters').isVisible() && await p.locator('#count').innerText() === '', `${tag} cleared query hides controls`);
    await p.fill('#q', 'sauce');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${tag} no horizontal overflow`);
    ok(await p.evaluate(() => [...document.querySelectorAll('.filters select,#more')].every(e => e.getBoundingClientRect().height >= 24)), `${tag} control size`);
    ok(!errors.length, `${tag} script errors ${errors.slice(0, 2)}`);
    await ctx.close();
  }
  await b.close(); console.log('passes', passes, 'failures', failures); process.exit(failures ? 1 : 0);
})();
