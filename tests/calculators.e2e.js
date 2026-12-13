// Run: node tests/calculators.e2e.js   (needs Playwright with Chromium)
const { chromium } = require('playwright'), path = require('path');
const R = 'file://' + path.resolve(__dirname, '..') + '/';
let failures = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) failures++; };
(async () => {
  const b = await chromium.launch();
  for (const width of [360, 1280]) for (const lang of ['en', 'ar']) {
    const p = await b.newPage({ viewport: { width, height: 800 } }), errors = [], tag = `[${lang} ${width}]`;
    p.on('pageerror', e => errors.push(e.message));
    await p.goto(R + 'tools.html?lang=' + lang);
    const text = id => p.locator('#' + id).innerText();
    await p.fill('#s-from', '10'); await p.fill('#s-to', '25');
    for (const line of ['1.5 kg flour', '1,5 kg flour', '١٫٥ kg flour', '۱٫۵ kg flour']) {
      await p.fill('#s-list', line);
      ok((await text('s-out')).includes('3.75 kg flour') && await p.locator('#s-warn').isHidden(), `${tag} ${line} x2.5 = 3.75 kg`);
    }
    await p.fill('#s-from', '١٠'); await p.fill('#s-to', '۲۵'); await p.fill('#s-list', 'دقيق ١٫٥ كجم');
    ok((await text('s-out')).includes('دقيق: 3.75 كجم'), `${tag} Arabic portions and line`);
    await p.fill('#s-list', 'Flour 1,5 kg\nSalt to taste\nOnion 2 heads\nMilk 1,500 ml');
    const out = await text('s-out'), warn = await text('s-warn');
    ok(out.includes('Flour: 3.75 kg') && !out.includes('12.5'), `${tag} good line still scaled, old bug gone`);
    ok((out.match(/⚠/g) || []).length === 3 && await p.locator('#s-warn').isVisible(), `${tag} three unclear lines marked`);
    ok(warn.includes('3') && warn.includes('Salt to taste') && warn.includes('Onion 2 heads') && warn.includes('1,500'), `${tag} warning lists each unclear line`);
    await p.fill('#s-to', '1,500');
    ok(!(await text('s-out')).includes('Flour') && await p.locator('#s-to[aria-invalid=true]').count() === 1, `${tag} ambiguous portions not calculated`);
    // other calculators: typing a decimal comma used to turn 1,5 into 15
    for (const id of ['y-ap', 'y-ep']) await p.fill('#' + id, '');
    await p.locator('#y-ap').pressSequentially('1,5'); await p.locator('#y-ep').pressSequentially('0,75');
    ok((await text('y-out')).includes('50.0%'), `${tag} yield with decimal commas`);
    await p.fill('#t-val', '-١٨');
    ok((await text('t-out')).includes('-0.4'), `${tag} negative Arabic temperature`);
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${tag} tools page no overflow`);

    await p.goto(R + 'cooking-fundamentals-advanced.html?lang=' + lang);
    const card = p.locator('.recipe').first(), first = card.locator('.qty').first(), base = await first.innerText();
    for (const k of ['2,5', '٢٫٥']) { await card.locator('.scale').fill(k); ok(Number(await first.innerText()) === Number(base) * 2.5, `${tag} recipe scale ${k}`); }
    await card.locator('.scale').fill('abc');
    ok(await first.innerText() === '—' && (await card.locator('.scalewarn').innerText()).includes('⚠'), `${tag} invalid factor warns, shows no quantity`);
    await card.locator('.scale').fill('');
    ok(await first.innerText() === base && (await card.locator('.scalewarn').innerText()).length > 0, `${tag} empty factor says originals are shown`);
    await card.locator('.scale').fill('1'); await card.locator('.price').first().pressSequentially('12,5');
    ok((await card.locator('.total').innerText()) === (Number(base) / 1000 * 12.5).toFixed(2), `${tag} price with decimal comma`);

    await p.goto(R + 'menu-engineering-costing.html?lang=' + lang);
    const sheet = p.locator('#recipe-costing'), row = sheet.locator('tbody tr').first();
    await row.locator('input').nth(1).fill('٥٠٠'); await row.locator('input').nth(2).fill('30,0'); await row.locator('input').nth(3).fill('90');
    ok((await row.locator('.calc').innerText()) === '16.67', `${tag} costing sheet Arabic digits and comma`);
    await row.locator('input').nth(2).fill('abc');
    ok((await sheet.locator('.total').innerText()).includes('⚠'), `${tag} costing total flagged as incomplete`);
    ok(errors.length === 0, `${tag} no script errors ${errors.join(';')}`);
    await p.close();
  }
  await b.close(); console.log('failures', failures); process.exit(failures ? 1 : 0);
})();
