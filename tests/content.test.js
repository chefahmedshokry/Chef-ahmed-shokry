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
