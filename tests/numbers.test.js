// Run: node --test tests/numbers.test.js
const test = require('node:test'), assert = require('node:assert');
const { parseNumber, parseLine, format, digits } = require('../assets/js/numbers.js');
const scale = (line, k) => { const r = parseLine(line); return r.ok ? (r.before ? r.before + ': ' : '') + format(r.qty * k) + (r.after ? ' ' + r.after : '') : 'WARN:' + r.reason; };

test('required example: 1.5 kg flour x 2.5 = 3.75 kg', () => {
  for (const l of ['1.5 kg flour', '1,5 kg flour', '١٫٥ kg flour', '۱٫۵ kg flour', '1½ kg flour', '1 1/2 kg flour'])
    assert.strictEqual(scale(l, 2.5), '3.75 kg flour', l);
  assert.strictEqual(scale('Flour 1,5 kg', 2.5), 'Flour: 3.75 kg');   // the audit bug returned 12.5
  assert.strictEqual(scale('دقيق ١٫٥ كجم', 2.5), 'دقيق: 3.75 كجم');
  assert.strictEqual(scale('دقيق ١,٥ كيلو', 2.5), 'دقيق: 3.75 كيلو');
});
test('Arabic-Indic and Eastern Arabic digits', () => {
  assert.strictEqual(digits('٠١٢٣٤٥٦٧٨٩ ۰۱۲۳۴۵۶۷۸۹'), '0123456789 0123456789');
  assert.strictEqual(scale('بصل ٥٠٠ جم', 2), 'بصل: 1000 جم');
  assert.strictEqual(scale('۲۵۰ مل حليب', 2), '500 مل حليب');
});
test('common units in English and Arabic', () => {
  for (const u of ['g','grams','kg','mg','ml','l','litres','tsp','tbsp','cup','cups','oz','lb','fl oz','pinch','cloves','pieces','bunch','can',
                   'جم','جرام','غرام','كجم','كيلو','مل','ملل','لتر','ملعقة صغيرة','ملعقة كبيرة','م ك','كوب','أكواب','أونصة','رطل','رشة','فصوص','حبات','قطع','ربطة','علبة']) {
    assert.strictEqual(scale(`Item 2 ${u}`, 3), `Item: 6 ${u}`, u);
    assert.strictEqual(scale(`2 ${u} item`, 3), `6 ${u} item`, u);
  }
});
test('counts, names with digits, percentages', () => {
  assert.strictEqual(scale('Eggs 4', 2.5), 'Eggs: 10');
  assert.strictEqual(scale('2 eggs', 2), '4 eggs');
  assert.strictEqual(scale('Flour T55 500 g', 2), 'Flour T55: 1000 g');
  assert.strictEqual(scale('Cream 35% 200 ml', 2), 'Cream 35%: 400 ml');
  assert.strictEqual(scale('500g sugar.', 2), '1000 g sugar');
});
test('unclear lines warn and are never scaled', () => {
  const cases = { 'Salt to taste':'noqty', 'ملح حسب الرغبة':'noqty', 'Flour 1,500 g':'ambiguous', 'Onion 2-3 pieces':'multi', '2 x 500 g tins':'multi',
    'Milk 1 cup + 2 tbsp':'multi', '1 kg 500 g flour':'multi', 'Flour 1 , 5 kg':'multi', 'Onion 2 heads':'unit', '3x eggs':'unit',
    '2 cups and a half sugar':'words', 'سكر 2 كوب ونصف':'words', 'Salt -5 g':'negative', 'Water 0 ml':'zero', 'Oil 1/0 l':'invalid', 'Flour 1.2.3 kg':'invalid' };
  for (const [line, reason] of Object.entries(cases)) assert.strictEqual(scale(line, 2), 'WARN:' + reason, line);
});
test('numbers in calculator fields', () => {
  const v = s => parseNumber(s).value, e = s => parseNumber(s).error;
  assert.strictEqual(v('1,5'), 1.5); assert.strictEqual(v('١٥'), 15); assert.strictEqual(v('0,500'), 0.5);
  assert.strictEqual(v('1,500.5'), 1500.5); assert.strictEqual(v('1.500,5'), 1500.5); assert.strictEqual(v('١٬٥٠٠'), 1500);
  assert.strictEqual(e('1,500'), 'ambiguous'); assert.strictEqual(e('abc'), 'invalid'); assert.strictEqual(e('1e3'), 'invalid');
  assert.strictEqual(e('-4'), 'negative'); assert.strictEqual(parseNumber('−١٨', { negative: true }).value, -18);
});
test('tiny quantities are not rounded to zero', () => { assert.strictEqual(format(0.0001), '0.0001'); });
