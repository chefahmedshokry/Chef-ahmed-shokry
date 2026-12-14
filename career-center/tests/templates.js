/* Steps, writing assistant, the five templates and their PDFs. Called by cv.e2e.js. */
'use strict';
const fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync } = require('child_process');
const M = require('../js/model.js');
const TEMPLATES = M.TEMPLATES;

/* A clearly fictional chef with several jobs and certificates, in one language. */
function demo(lang) {
  const s = M.emptyState(); s.cvLang = lang;
  const v = s.versions[lang], ar = lang === 'ar', x = (en, a) => ar ? a : en;
  Object.assign(v.personal, { name: x('Sample Chef', 'طاهٍ تجريبي'), title: x('Sous Chef', 'سو شيف'), email: 'sample.chef@example.com', phone: '+971 50 000 0000',
    location: x('Dubai, UAE', 'دبي، الإمارات'), link: 'linkedin.com/in/sample-chef', availability: x('One month notice', 'بعد شهر من الإخطار') });
  v.position = 'sousChef';
  v.summary = x('Sample text for layout testing only. Sous Chef with experience in hotel main kitchens and à la carte service.', 'نص تجريبي لاختبار التنسيق فقط. سو شيف بخبرة في المطابخ الرئيسية بالفنادق وخدمة الطلب من القائمة.');
  [['2022', '', true, 'Example Grand Hotel', 'Sous Chef', 'سو شيف'], ['2019', '2022', false, 'Sample Resort', 'Chef de Partie', 'شيف دي بارتي'], ['2016', '2019', false, 'Demo Restaurant', 'Demi Chef de Partie', 'ديمي شيف دي بارتي']].forEach(j => {
    v.experience.push(Object.assign(M.emptyItem('experience'), { title: x(j[4], j[5]), employer: j[3], type: 'hotel', place: x('Dubai, UAE', 'دبي، الإمارات'), startMonth: '3', startYear: j[0], endMonth: j[1] ? '2' : '', endYear: j[1], current: j[2],
      duties: x('Ran the pass during service\nOrdered and received stock', 'إدارة خط التقديم أثناء الخدمة\nطلب المخزون واستلامه'), achievements: x('Trained 4 commis chefs on the HACCP plan', 'تدريب 4 مساعدين على خطة HACCP') }));
  });
  v.skills.cuisines = x('Mediterranean, Arabic', 'المتوسطي، العربي'); v.skills.sections = x('Sauces, Cold kitchen', 'الصلصات، المطبخ البارد');
  v.skills.management = x('Staff rotas, Ordering', 'جداول العمل، الطلبات'); v.skills.safety = 'HACCP, FIFO';
  for (let i = 1; i <= 3; i++) v.certifications.push({ name: x('Sample Certificate ', 'شهادة تجريبية ') + i, issuer: x('Example Body', 'جهة تجريبية'), year: '202' + i });
  v.education.push({ qualification: x('Sample Diploma', 'دبلوم تجريبي'), school: x('Example School', 'مدرسة تجريبية'), year: '2015' });
  v.languages.push({ name: x('Arabic', 'العربية'), level: 'native' }, { name: x('English', 'الإنجليزية'), level: 'fluent' });
  v.awards.push({ name: x('Sample Medal', 'ميدالية تجريبية'), event: x('Example Competition', 'مسابقة تجريبية'), year: '2024' });
  v.refsOnRequest = true;
  return s;
}

exports.demo = demo;
exports.run = async ({ browser, base, ok, shots, fill, press, reveal }) => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'cvpdf-'));
  async function open(lang, width, state) {
    const ctx = await browser.newContext({ viewport: { width, height: 844 }, hasTouch: width < 600, isMobile: width < 600 });
    const page = await ctx.newPage();
    page.errors = [];
    page.on('console', m => (m.type() === 'error' || m.type() === 'warning') && page.errors.push(m.text()));
    page.on('pageerror', e => page.errors.push(e.message));
    page.on('dialog', d => d.accept());
    await page.goto(base + '?lang=' + lang);
    if (state) {
      await page.setInputFiles('#file', { name: 'demo.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(state)) });
      await page.waitForFunction(() => document.querySelector('[data-name="personal.name"]').value !== '');
    }
    return page;
  }
  const pages = buffer => (buffer.toString('latin1').match(/\/Type\s*\/Page\b/g) || []).length;

  // Five templates, both languages: screen fit, nothing overlapping or cut, A4 PDF with every section.
  for (const lang of ['en', 'ar']) {
    const page = await open(lang, 1280, demo(lang));
    for (const tpl of TEMPLATES) {
      const tag = `[${lang} ${tpl}]`;
      await page.selectOption('#template', tpl);
      ok((await page.textContent('#cv h1')) === demo(lang).versions[lang].personal.name, tag + ' switching template keeps the data');
      ok(await page.locator('#cv section').count() === 8, tag + ' all eight sections');
      if (shots) await page.locator('#cv').screenshot({ path: path.join(shots, `tpl-${lang}-${tpl}.png`) });
      await page.emulateMedia({ media: 'print' });
      await page.setViewportSize({ width: 688, height: 1000 });     // A4 width inside the margins
      const bad = await page.evaluate(() => {
        const cv = document.getElementById('cv').getBoundingClientRect(), out = [];
        const nodes = [...document.querySelectorAll('#cv h1,#cv h2,#cv h3,#cv p,#cv li')].map(n => [n, n.getBoundingClientRect()]);
        nodes.forEach(([n, r], i) => {
          if (r.left < cv.left - 1 || r.right > cv.right + 1 || n.scrollWidth > n.clientWidth + 1) out.push('outside: ' + n.textContent.slice(0, 30));
          nodes.slice(i + 1).forEach(([m, q]) => { if (r.left < q.right - 1 && q.left < r.right - 1 && r.top < q.bottom - 2 && q.top < r.bottom - 2) out.push('overlap: ' + n.textContent.slice(0, 20) + ' / ' + m.textContent.slice(0, 20)); });
        });
        return out;
      });
      ok(!bad.length, tag + ' print layout ' + bad.slice(0, 3).join('; '));
      await page.emulateMedia({ media: null });
      await page.setViewportSize({ width: 1280, height: 844 });
      const file = path.join(shots || tmp, `${lang}-${tpl}.pdf`);
      const pdf = await page.pdf({ preferCSSPageSize: true, printBackground: false });
      fs.writeFileSync(file, pdf);
      ok(/Page size:\s+59[45](\.\d+)? x 84[12]/.test(execFileSync('pdfinfo', [file], { encoding: 'utf8' })), tag + ' A4 page');
      const text = execFileSync('pdftotext', [file, '-'], { encoding: 'utf8' }).replace(/[‎‏‪-‮]/g, '');
      for (const part of ['sample.chef@example.com', '+971 50 000 0000', 'linkedin.com/in/sample-chef', 'Example Grand Hotel', 'Sample Resort', 'Demo Restaurant'])
        ok(text.includes(part), tag + ' PDF contains ' + part);
      ok(new RegExp(`1 / ${pages(pdf)}`).test(text), tag + ' page number footer');
      if (lang === 'en') for (const part of ['PROFESSIONAL SUMMARY', 'PROFESSIONAL EXPERIENCE', 'SKILLS', 'CERTIFICATIONS', 'AWARDS', 'EDUCATION', 'LANGUAGES', 'REFERENCES', 'Sample Certificate 3', 'Key achievements'])
        ok(text.toUpperCase().includes(part.toUpperCase()), tag + ' PDF section ' + part);
      else {
        const fonts = execFileSync('pdffonts', [file], { encoding: 'utf8' });
        ok(/DejaVuSans/.test(fonts) && fonts.split('\n').slice(2).filter(Boolean).every(l => / yes /.test(l)), tag + ' bundled Arabic font embedded');
        ok(!text.includes('�'), tag + ' no replacement characters');
      }
    }
    ok(!page.errors.length, `[${lang}] no console errors ` + page.errors.join(' / '));
    await page.context().close();
  }

  // Phones: every step fits, the steps work, and the CV previews in every template.
  for (const lang of ['en', 'ar']) for (const width of [320, 390]) {
    const tag = `[steps ${lang} ${width}]`;
    const page = await open(lang, width, demo(lang));
    const fits = () => page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    await page.click('[data-go="start"]');
    for (let i = 0; i < 8; i++) {
      ok(await page.locator('.step:visible').count() === 1, tag + ' one step shown ' + i);
      await page.evaluate(() => document.querySelectorAll('.step:not([hidden]) details').forEach(d => d.open = true));
      ok(await fits(), tag + ' no overflow on step ' + i);
      ok(await page.getAttribute('#meter', 'value') === String(i + 1), tag + ' progress ' + i);
      if (shots && width === 390 && (i === 0 || i === 3)) await page.screenshot({ path: path.join(shots, `step-${lang}-${i + 1}.png`), fullPage: false });
      if (i < 7) await page.click('#next');
    }
    ok(await page.isHidden('#next') && await page.isVisible('#printReview'), tag + ' last step offers printing');
    await page.click('#prev');
    ok(await page.getAttribute('#meter', 'value') === '7', tag + ' back');
    await page.click('#showPreview');
    for (const tpl of TEMPLATES) { await page.selectOption('#template', tpl); ok(await fits(), tag + ' preview fits ' + tpl); }
    await page.context().close();
  }

  // Position, validation and the writing assistant, through the interface.
  {
    const page = await open('en', 1280);
    await (await reveal(page, '[data-name="position"]')).selectOption('pastryChef');
    await page.waitForFunction(() => document.querySelector('[data-name="personal.title"]').value === 'Pastry Chef');
    ok(await page.inputValue('#template') === 'modern', 'position suggests a template');
    ok(await page.locator('#cv section').count() === 0, 'choosing a position adds no content');
    ok((await page.textContent('#s-skills')).includes('Chocolate tempering'), 'position wording offered');
    await fill(page, 'personal.email', 'wrong');
    await (await reveal(page, '[data-name="personal.phone"]')).fill('abc');
    await page.locator('[data-name="personal.phone"]').blur();
    ok(await page.getAttribute('[data-name="personal.email"]', 'aria-invalid') === 'true' && (await page.textContent('.step:not([hidden])')).includes('Use digits'), 'inline email and phone messages');
    await fill(page, 'personal.email', 'ok@example.com');
    ok(await page.getAttribute('[data-name="personal.email"]', 'aria-invalid') === 'false', 'message clears when fixed');
    await press(page, '#add-experience');
    await fill(page, 'experience.startYear', '2020');
    await fill(page, 'experience.endYear', '2018');
    ok((await page.textContent('[data-error=dates]')).includes('before the start'), 'date order message');
    await fill(page, 'experience.duties', 'responsible for training 4 commis in the restaurent');
    await press(page, '[data-check="duties"]');
    ok((await page.textContent('.suggestion .now')) === 'Trained 4 commis in the restaurant', 'suggestion shown');
    ok((await page.inputValue('[data-name="experience.duties"]')).startsWith('responsible'), 'nothing changes until applied');
    await page.click('.suggestion .apply');
    ok(await page.inputValue('[data-name="experience.duties"]') === 'Trained 4 commis in the restaurant' && (await page.textContent('#cv')).includes('Trained 4 commis'), 'suggestion applied');
    await press(page, '.add-line');
    ok(await page.inputValue('[data-name="experience.achievements"]') === '', 'empty builder adds nothing');
    await (await reveal(page, '[data-name="builder.verb"]')).selectOption('Reduced');
    await fill(page, 'builder.what', 'pastry waste');
    await fill(page, 'builder.result', 'by 8% in six months');
    await press(page, '.add-line');
    ok(await page.inputValue('[data-name="experience.achievements"]') === 'Reduced pastry waste, by 8% in six months.', 'achievement built from the chef’s words');
    await fill(page, 'experience.endYear', '2023');
    await press(page, '#draft');
    ok((await page.textContent('.step:not([hidden]) .now')).startsWith('Pastry Chef'), 'summary drafted from entered facts');
    ok(await page.inputValue('[data-name="summary"]') === '', 'draft is not used until accepted');
    await page.click('#useDraft');
    ok((await page.inputValue('[data-name="summary"]')).startsWith('Pastry Chef'), 'draft accepted');
    ok(!page.errors.length, 'assistant: no console errors ' + page.errors.join(' / '));
    await page.context().close();
  }
  fs.rmSync(tmp, { recursive: true, force: true });
};
