// Run: node --test tests/content.test.js
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..'), read = f => fs.readFileSync(path.join(root, f), 'utf8');

test('each of the 20 cuisine recipes has its own control point', () => {
  const html = read('international-cuisines.html');
  assert.ok(!html.includes('Cook animal foods to the stated core temperature'));
  const src = read('tools/cuisine_controls.py'), codes = [...src.matchAll(/'(CUI-\d{3})': \('([^']+)'/g)];
  assert.strictEqual(codes.length, 20);
  assert.strictEqual(new Set(codes.map(c => c[2])).size, 20);
  for (const c of codes) assert.ok(html.includes(c[2].replace(/&/g, '&amp;').replace(/>/g, '&gt;').replace(/</g, '&lt;')) || html.includes(c[2]), c[1]);
});

test('The Professional Chef is cited as one edition', () => {
  for (const f of fs.readdirSync(root).filter(f => f.endsWith('.html'))) {
    const h = read(f);
    assert.ok(!h.includes('978-0-470-42135-2'), f + ' still links the 9th edition');
    for (const m of h.matchAll(/<i>The Professional Chef<\/i>([^<]*)/g)) assert.ok(m[1].includes('10th ed.'), f + ': ' + m[1]);
  }
});

test('Food Safety: objectives in every chapter, balanced 4-option quiz, verified FDA edition', () => {
  const h = read('food-safety-haccp.html');
  const chapters = [...h.matchAll(/<section class="chapter" id="([^"]+)">([\s\S]*?)<\/section>/g)].filter(m => !['assessment', 'references'].includes(m[1]));
  assert.ok(chapters.length >= 12);
  for (const [, id, body] of chapters) {
    assert.ok(body.includes('Learning objectives') && body.includes('أهداف التعلم'), id + ' lacks bilingual learning objectives');
  }
  const sets = [...h.matchAll(/<fieldset data-answer="(\d)">([\s\S]*?)<\/fieldset>/g)];
  assert.ok(sets.length >= 16);
  const count = [0, 0, 0, 0];
  for (const s of sets) {
    assert.strictEqual((s[2].match(/type="radio"/g) || []).length, 4);
    count[+s[1]]++;
  }
  assert.ok(Math.max(...count) - Math.min(...count) <= 2, 'answer positions unbalanced: ' + count);
  assert.ok(h.includes('Food Code 2026'));
  assert.ok(!/50–60°C/.test(read('sauces-emulsions.html')));
});
