// Run: node --test tests/search.test.js
const test = require('node:test'), assert = require('node:assert'), fs = require('fs'), path = require('path');
const S = require('../assets/js/search-core.js');
const root = path.resolve(__dirname, '..');
const js = fs.readFileSync(path.join(root, 'assets/js/search-index.js'), 'utf8');
const index = JSON.parse(js.slice(js.indexOf('=') + 1).trim().replace(/;$/, ''));
const page = fs.readFileSync(path.join(root, 'search.html'), 'utf8');
const sections = JSON.parse(page.match(/data-sections="([^"]*)"/)[1].replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&amp;/g, '&'));
const docs = S.prepare(index, sections);
const urls = q => S.match(docs, q).map(p => p.d.url).sort();

test('18 sections, every search entry has one and a type', () => {
  assert.equal(sections.length, 18);
  for (const d of docs) { assert.ok(d.section, d.d.url); assert.ok(['lesson', 'chapter', 'recipe'].includes(d.type)); }
  const count = t => docs.filter(d => d.type === t).length;
  assert.deepEqual([count('lesson'), count('recipe'), count('chapter')], [8, 83, 173]);
});
test('section list matches the Library Index', () => {
  const library = fs.readFileSync(path.join(root, 'library.html'), 'utf8');
  for (const [n, , , files] of sections) for (const f of files) assert.ok(library.includes(`href="${f}`), n + ' ' + f);
});
for (const [name, spellings] of [['koshari', ['koshari', 'Koshary', 'kushari', 'كشري', 'الكشري']], ['hummus', ['hummus', 'hommos', 'houmous']],
  ['tahini', ['tahini', 'tahina']], ['colour', ['colour', 'color']], ['bechamel', ['bechamel', 'Béchamel', 'besamel']], ['بشاميل', ['بشاميل', 'باشاميل', 'البشاميل']],
  ['sous vide', ['sous vide', 'sous-vide', 'sousvide']], ['HACCP', ['haccp', 'هاسب']], ['tagine', ['tagine', 'tajine']]]) {
  test('spellings agree: ' + name, () => {
    const first = urls(spellings[0]);
    for (const s of spellings.slice(1)) {
      const got = urls(s);
      assert.ok(got.length, s + ' finds nothing');
      // Arabic and Latin spellings are separate groups, so compare only within the same script
      if (/[ء-ي]/.test(s) === /[ء-ي]/.test(spellings[0])) assert.deepEqual(got, first, s);
    }
  });
}
test('dish aliases find the recipe', () => {
  for (const q of ['koshary', 'كشري']) assert.ok(urls(q).includes('international-cuisines.html#cui-001'), q);
  for (const q of ['hommos']) assert.ok(urls(q).includes('international-cuisines.html#cui-002'), q);
});
test('nothing found before is lost', () => {
  const old = q => { const n = s => s.toLowerCase().normalize('NFD').replace(/[̀-ًͯ-ٰٟـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
    return index.filter(d => n(q).split(/\s+/).every(w => n(d.en.title + ' ' + d.en.text + ' ' + d.ar.title + ' ' + d.ar.text).includes(w))).map(d => d.url); };
  for (const q of ['sauce', 'hollandaise', 'mise en place', 'المرق', 'تبريد', 'consomme', 'chicken 74', 'الصلصة', 'stock', 'دجاج', 'safety', '63°C']) {
    const now = urls(q); for (const u of old(q)) assert.ok(now.includes(u), q + ' lost ' + u);
  }
});
test('empty query gives nothing', () => { assert.deepEqual(urls('   '), []); });
