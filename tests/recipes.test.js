// Guards the recipe honesty rules: every recipe shows a status block; none claims to be tested or verified;
// the kitchen-test log is complete, and any "kitchen-tested" row has every required field.
const fs = require('fs'), path = require('path'), assert = require('assert'), test = require('node:test');
const root = path.resolve(__dirname, '..');
const pages = fs.readdirSync(root).filter(f => f.endsWith('.html'));
test('every recipe has a status block and no positive tested/verified claim', () => {
  let recipes = 0, boxes = 0;
  for (const f of pages) {
    const h = fs.readFileSync(path.join(root, f), 'utf8');
    const codes = (h.match(/class="tag">[A-Z]{2,3}-\d{3}</g) || []).length;
    const bx = h.match(/<div class="callout recipe-status">[\s\S]*?<\/ul>/g) || [];
    assert.strictEqual(bx.length, codes, f + ': status boxes ' + bx.length + ' vs recipes ' + codes);
    recipes += codes; boxes += bx.length;
    for (const b of bx) {
      assert(/paper review only/.test(b) && /Kitchen test: none recorded/.test(b), f + ': missing English status lines');
      assert(/مراجعة ورقية فقط/.test(b) && /لا يوجد اختبار مسجل/.test(b), f + ': missing Arabic status lines');
    }
    const body = h.replace(/<div class="callout recipe-status">[\s\S]*?<\/ul>/g, '');
    if (codes) assert(!/kitchen-tested|Kitchen Tested|kitchen tested/i.test(body), f + ': claims a kitchen test');
  }
  assert.strictEqual(recipes, 83, 'recipe count');
  assert.strictEqual(boxes, 83);
});
test('kitchen-test log is complete and honest', () => {
  const lines = fs.readFileSync(path.join(root, 'docs/kitchen-test-log.csv'), 'utf8').trim().split('\n');
  const head = lines[0].split(','); const rows = lines.slice(1);
  assert.strictEqual(rows.length, 83);
  const idx = n => head.indexOf(n);
  let p1 = 0, p2 = 0;
  for (const r of rows) {
    const c = r.match(/("([^"]|"")*"|[^,]*)(,|$)/g).map(x => x.replace(/,$/, '').replace(/^"|"$/g, ''));
    if (c[idx('priority')] === '1') p1++; else p2++;
    if (c[idx('status')] === 'kitchen-tested')
      for (const k of ['test_date', 'tester', 'raw_weight_g', 'finished_weight_g', 'measured_yield_pct', 'times_min', 'changes_made', 'result_notes'])
        assert(c[idx(k)], c[0] + ': tested row missing ' + k);
  }
  assert.strictEqual(p1, 24); assert.strictEqual(p2, 59);
});
