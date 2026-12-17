// Recipe audit regression tests. Run: node --test tests/recipes.test.js
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { test } = require('node:test');
const root = path.resolve(__dirname, '..');

function parseCsv(text) {
  const rows = [];
  let row = [], field = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) {
      if (ch === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"' && field === '') quoted = true;
    else if (ch === ',') { row.push(field); field = ''; }
    else if (ch === '\n') { row.push(field.replace(/\r$/, '')); rows.push(row); row = []; field = ''; }
    else field += ch;
  }
  if (field.length || row.length) { row.push(field.replace(/\r$/, '')); rows.push(row); }
  const headers = rows.shift();
  return rows.filter(r => r.some(v => v !== '')).map(values =>
    Object.fromEntries(headers.map((h, i) => [h, values[i] ?? ''])));
}

test('all structured recipe pages expose honest status in both languages', () => {
  const pages = fs.readdirSync(root).filter(f => f.endsWith('.html'));
  let recipeCount = 0;
  for (const file of pages) {
    const html = fs.readFileSync(path.join(root, file), 'utf8');
    const recipeCodes = html.match(/class="tag">[A-Z]{2,3}-\d{3}</g) || [];
    const statusBlocks = html.match(/<div class="callout recipe-status">[\s\S]*?<\/ul>/g) || [];
    assert.equal(statusBlocks.length, recipeCodes.length, file + ': each recipe must have exactly one status block');
    recipeCount += recipeCodes.length;
    for (const block of statusBlocks) {
      assert.match(block, /paper review only|listed for paper review/i);
      assert.match(block, /Kitchen test: none recorded|not kitchen-tested/i);
      assert.match(block, /مراجعة ورقية فقط|مدرجة للمراجعة الورقية/);
      assert.match(block, /لا يوجد اختبار مسجل|لم تُختبر مطبخيًا/);
    }
  }
  assert.equal(recipeCount, 83, 'expected 83 structured recipes');
});

test('CSV schema, recipe count, statuses and trial evidence are consistent', () => {
  const csvText = fs.readFileSync(path.join(root, 'docs/kitchen-test-log.csv'), 'utf8');
  const rows = parseCsv(csvText);
  assert.equal(rows.length, 83);
  const requiredColumns = ['code','recipe','priority','status','core_temp_required','test_date','tester','raw_weight_g','finished_weight_g','measured_yield_pct','core_temp_C','times_min','changes_made','result_notes'];
  for (const col of requiredColumns) assert.ok(Object.hasOwn(rows[0], col), 'missing column ' + col);
  const codes = new Set();
  let p1 = 0, p2 = 0, tested = 0;
  for (const row of rows) {
    assert.ok(row.code && !codes.has(row.code), 'blank or duplicate recipe code: ' + row.code);
    codes.add(row.code);
    assert.ok(['1','2'].includes(row.priority), row.code + ': invalid priority');
    if (row.priority === '1') p1++; else p2++;
    assert.ok(['yes','no'].includes(row.core_temp_required), row.code + ': core_temp_required must be yes/no');
    assert.ok(['not-tested','kitchen-tested'].includes(row.status), row.code + ': invalid status');
    assert.ok(['yes','no'].includes(row.core_temp_required), row.code + ': core_temp_required must be yes/no');
    if (row.status === 'kitchen-tested') {
      tested++;
      for (const key of ['test_date','tester','raw_weight_g','finished_weight_g','measured_yield_pct','times_min','changes_made','result_notes'])
        assert.ok(row[key].trim(), row.code + ': missing ' + key);
      if (row.core_temp_required === 'yes') assert.ok(row.core_temp_C.trim(), row.code + ': core temperature required');
      assert.match(row.test_date, /^\d{4}-\d{2}-\d{2}$/);
      for (const key of ['raw_weight_g','finished_weight_g','measured_yield_pct'])
        assert.ok(Number.isFinite(Number(row[key])) && Number(row[key]) > 0, row.code + ': invalid ' + key);
      if (row.core_temp_required === 'yes') assert.ok(row.core_temp_C.trim(), row.code + ': core temperature required');
    } else {
      for (const key of ['test_date','tester','raw_weight_g','finished_weight_g','measured_yield_pct','core_temp_C','times_min','changes_made','result_notes'])
        assert.equal(row[key], '', row.code + ': not-tested row must not contain trial evidence');
    }
  }
  assert.equal(p1, 24);
  assert.equal(p2, 59);
  assert.equal(tested, 0, 'no recipe may be marked kitchen-tested without real trial evidence');
});
