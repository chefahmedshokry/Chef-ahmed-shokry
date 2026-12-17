// Recipe audit regression tests. Run: node --test tests/recipes.test.js
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { test } = require('node:test');
const root = path.resolve(__dirname, '..');

function parseCsv(text) {
  const rows = [];
  let row = [], field = '', quoted = false, afterQuote = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (quoted) {
      if (ch === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') { quoted = false; afterQuote = true; }
      else field += ch;
      continue;
    }
    if (afterQuote) {
      if (ch === ',') { row.push(field); field = ''; afterQuote = false; }
      else if (ch === '\n' || ch === '\r') {
        row.push(field); rows.push(row); row = []; field = ''; afterQuote = false;
        if (ch === '\r' && text[i + 1] === '\n') i++;
      } else {
        throw new Error('Unexpected character after closing CSV quote');
      }
      continue;
    }
    if (ch === '"' && field === '') quoted = true;
    else if (ch === ',') { row.push(field); field = ''; }
    else if (ch === '\n' || ch === '\r') {
      row.push(field); rows.push(row); row = []; field = '';
      if (ch === '\r' && text[i + 1] === '\n') i++;
    } else if (ch === '"') {
      throw new Error('Quote inside unquoted CSV field');
    } else field += ch;
  }
  if (quoted) throw new Error('Unterminated quoted CSV field');
  if (afterQuote || field.length || row.length) { row.push(field); rows.push(row); }
  while (rows.length && rows[rows.length - 1].length === 1 && rows[rows.length - 1][0] === '') rows.pop();
  assert.ok(rows.length > 0, 'CSV is empty');
  const headers = rows.shift();
  assert.ok(headers.every(h => h.trim()), 'CSV contains a blank header');
  assert.strictEqual(new Set(headers).size, headers.length, 'CSV contains duplicate headers');
  return rows.filter(r => r.some(v => v !== '')).map((values, index) => {
    assert.strictEqual(values.length, headers.length, 'CSV row ' + (index + 2) + ' has the wrong number of fields');
    return Object.fromEntries(headers.map((h, i) => [h, values[i]]));
  });
}

test('CSV parser rejects malformed quoting, duplicate headers and inconsistent rows', () => {
  assert.throws(() => parseCsv('a,b\n1,"unterminated'), /Unterminated quoted/);
  assert.throws(() => parseCsv('a,a\n1,2\n'), /duplicate headers/);
  assert.throws(() => parseCsv('a,b\n1,2,3\n'), /wrong number of fields/);
  assert.throws(() => parseCsv('a,b\n1,ab"c\n'), /Quote inside unquoted/);
});

test('all recipe pages expose one bilingual paper-review and not-tested status per recipe', () => {
  const pages = fs.readdirSync(root).filter(f => f.endsWith('.html'));
  let count = 0;
  for (const file of pages) {
    const html = fs.readFileSync(path.join(root, file), 'utf8');
    const codes = html.match(/class="tag">[A-Z]{2,3}-\d{3}</g) || [];
    const blocks = html.match(/<div class="callout recipe-status">[\s\S]*?<\/ul>/g) || [];
    assert.equal(blocks.length, codes.length, file + ': status block count mismatch');
    count += codes.length;
    for (const block of blocks) {
      assert.match(block, /paper review only|listed for paper review/i);
      assert.match(block, /not kitchen-tested|Kitchen test: none recorded/i);
      assert.match(block, /مراجعة ورقية فقط|مدرجة للمراجعة الورقية/);
      assert.match(block, /لم تُختبر مطبخيًا|لا يوجد اختبار مسجل/);
    }
  }
  assert.equal(count, 83);
});

test('kitchen log schema, evidence requirements and current counts are valid', () => {
  const rows = parseCsv(fs.readFileSync(path.join(root, 'docs/kitchen-test-log.csv'), 'utf8'));
  assert.equal(rows.length, 83);
  const cols = ['code','recipe','priority','status','temperature_required','test_date','tester','yield_basis','input_mass_g','input_volume_ml','finished_weight_g','finished_volume_ml','measured_yield_pct','temperature_C','temperature_method','times_min','changes_made','result_notes','owner_approved','owner_approval_date','owner_approval_by','estimated_yield','previous_estimates'];
  for (const col of cols) assert.ok(Object.hasOwn(rows[0], col), 'missing column ' + col);
  const codes = new Set();
  let p1 = 0, p2 = 0, tested = 0;
  for (const row of rows) {
    assert.ok(row.code && !codes.has(row.code), 'duplicate or blank code ' + row.code);
    codes.add(row.code);
    assert.ok(['1','2'].includes(row.priority));
    if (row.priority === '1') p1++; else p2++;
    assert.ok(['yes','no','review-required'].includes(row.temperature_required), row.code + ': invalid temperature_required');
    assert.ok(['not-tested','kitchen-tested'].includes(row.status), row.code + ': invalid status');
    if (row.status === 'kitchen-tested') {
      tested++;
      for (const key of ['test_date','tester','yield_basis','measured_yield_pct','times_min','changes_made','result_notes','owner_approved','owner_approval_date','owner_approval_by'])
        assert.ok(row[key].trim(), row.code + ': missing ' + key);
      assert.match(row.test_date, /^\d{4}-\d{2}-\d{2}$/);
      assert.ok(Number.isFinite(Date.parse(row.test_date)), row.code + ': invalid date');
      assert.equal(new Date(row.test_date).toISOString().slice(0,10), row.test_date, row.code + ': impossible test date');
      assert.ok(['mass','volume','not-comparable'].includes(row.yield_basis));
      if (row.yield_basis === 'mass') {
        assert.ok(Number.isFinite(Number(row.input_mass_g)) && Number(row.input_mass_g) > 0);
        assert.ok(Number.isFinite(Number(row.finished_weight_g)) && Number(row.finished_weight_g) > 0);
        assert.ok(Number.isFinite(Number(row.measured_yield_pct)) && Number(row.measured_yield_pct) > 0);
      } else if (row.yield_basis === 'volume') {
        assert.ok(Number.isFinite(Number(row.input_volume_ml)) && Number(row.input_volume_ml) > 0);
        assert.ok(Number.isFinite(Number(row.finished_volume_ml)) && Number(row.finished_volume_ml) > 0);
        assert.ok(Number.isFinite(Number(row.measured_yield_pct)) && Number(row.measured_yield_pct) > 0);
      } else {
        assert.equal(row.measured_yield_pct, 'not-comparable');
      }
      assert.equal(row.owner_approved, 'yes', row.code + ': owner approval missing');
      assert.match(row.owner_approval_date, /^\d{4}-\d{2}-\d{2}$/);
      assert.ok(Number.isFinite(Date.parse(row.owner_approval_date)), row.code + ': invalid owner approval date');
      assert.equal(new Date(row.owner_approval_date).toISOString().slice(0,10), row.owner_approval_date, row.code + ': impossible owner approval date');
      assert.ok(row.owner_approval_by.trim());
      if (row.yield_basis === 'mass') assert.ok(Number(row.input_mass_g) > 0 && Number(row.finished_weight_g) > 0);
      if (row.yield_basis === 'volume') assert.ok(Number(row.input_volume_ml) > 0 && Number(row.finished_volume_ml) > 0);
      if (row.temperature_required === 'yes') {
        assert.ok(row.temperature_C.trim(), row.code + ': missing temperature');
        assert.ok(row.temperature_method.trim(), row.code + ': missing temperature method');
      }
    } else {
      for (const key of ['test_date','tester','yield_basis','input_mass_g','input_volume_ml','finished_weight_g','finished_volume_ml','measured_yield_pct','temperature_C','temperature_method','times_min','changes_made','result_notes','owner_approved','owner_approval_date','owner_approval_by'])
        assert.equal(row[key], '', row.code + ': not-tested row contains trial evidence');
    }
  }
  assert.equal(p1, 24);
  assert.equal(p2, 59);
  assert.equal(tested, 0);
});

test('generator refuses to claim kitchen testing from incomplete evidence', () => {
  const source = fs.readFileSync(path.join(root, 'tools/gen_recipe_review.py'), 'utf8');
  assert.match(source, /load_existing_log/);
  assert.match(source, /validate_log_row/);
  assert.match(source, /temperature_method/);
  assert.match(source, /Unknown recipe codes/);
  assert.match(source, /owner approval is required before kitchen-tested status/);
  assert.match(source, /measured mass yield does not match/);
  assert.match(source, /measured volume yield does not match/);
});
