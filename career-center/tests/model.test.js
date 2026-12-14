'use strict';
const test = require('node:test');
const assert = require('node:assert');
const M = require('../js/model.js');
const T = require('../js/i18n.js');

function sample() {
  const s = M.emptyState();
  const v = s.versions.en;
  Object.assign(v.personal, { name: 'Test Chef', title: 'Chef de Partie', email: 'chef@example.com', phone: '+20 100 000 0000' });
  v.summary = 'Example summary.';
  v.experience.push(Object.assign(M.emptyItem('experience'), { title: 'Commis', employer: 'Old Place', startYear: '2018', endYear: '2020', achievements: '- First\n• Second\n\n' }));
  v.experience.push(Object.assign(M.emptyItem('experience'), { title: 'Demi', employer: 'New Place', type: 'hotel', startMonth: '3', startYear: '2021', current: true }));
  v.skills.cuisines = 'Egyptian, French\nItalian';
  return s;
}

test('English and Arabic texts have the same keys and list lengths', () => {
  assert.deepStrictEqual(Object.keys(T.ar).sort(), Object.keys(T.en).sort());
  for (const k of Object.keys(T.en)) if (Array.isArray(T.en[k])) assert.strictEqual(T.ar[k].length, T.en[k].length, k);
});

test('every field, template, type, level and tip has a text in both languages', () => {
  for (const t of [T.en, T.ar]) {
    M.PERSONAL.forEach(k => assert.ok(t[k], k));
    M.TEMPLATES.forEach(k => assert.ok(t['tpl_' + k], k));
    M.TYPES.forEach(k => assert.ok(t['type_' + k], k));
    M.LEVELS.forEach(k => assert.ok(t['level_' + k], k));
    M.SKILLS.forEach(k => assert.ok(t['skill_' + k] && t['sug_' + k], k));
    ['noName', 'noContact', 'badEmail', 'noTitle', 'noSummary', 'longSummary', 'noExperience', 'noDates', 'badDates', 'noNumbers', 'allGood']
      .forEach(k => assert.ok(t[k], k));
  }
});

test('a new CV contains no pre-filled biography or qualifications', () => {
  const s = M.emptyState();
  assert.ok(M.isEmpty(s.versions.en) && M.isEmpty(s.versions.ar));
  assert.deepStrictEqual(M.outline(s, T.en).sections, []);
});

test('outline: newest job first, bullets cleaned, empty sections left out', () => {
  const cv = M.outline(sample(), T.en);
  assert.deepStrictEqual(cv.sections.map(x => x.id), ['summary', 'experience', 'skills']);
  const jobs = cv.sections[1].entries;
  assert.deepStrictEqual(jobs.map(j => j.title), ['Demi', 'Commis']);
  assert.strictEqual(jobs[0].dates, 'Mar 2021 – Present');
  assert.strictEqual(jobs[0].meta, 'New Place | Hotel');
  assert.deepStrictEqual(jobs[1].bullets, ['First', 'Second']);
  assert.deepStrictEqual(cv.sections[2].groups[0].items, ['Egyptian', 'French', 'Italian']);
});

test('Arabic version uses Arabic headings and Arabic list separators', () => {
  const s = M.emptyState();
  s.cvLang = 'ar';
  s.versions.ar.skills.cuisines = 'المصري، الشرقي؛ المتوسطي';
  const cv = M.outline(s, T.ar);
  assert.strictEqual(cv.sections[0].heading, 'المهارات');
  assert.strictEqual(cv.sections[0].groups[0].items.length, 3);
});

test('plain text export contains the content once, with headings', () => {
  const text = M.toText(M.outline(sample(), T.en));
  for (const part of ['Test Chef', 'chef@example.com', 'PROFESSIONAL EXPERIENCE', 'Demi', '- Second', 'Cuisines: Egyptian, French, Italian'])
    assert.ok(text.includes(part), part);
});

test('export then import keeps both languages', () => {
  const s = sample();
  s.versions.ar.personal.name = 'طاهٍ تجريبي';
  s.template = 'compact';
  assert.deepStrictEqual(M.parse(JSON.stringify(s)), s);
});

test('import rejects foreign files and cleans hostile values', () => {
  for (const bad of ['', 'x', '{}', '[]', 'null', '{"app":"other","version":1,"versions":{}}', '{"app":"chef-career-center","version":2,"versions":{}}'])
    assert.strictEqual(M.parse(bad), null, bad);
  const s = M.parse(JSON.stringify({ app: M.APP, version: 1, template: 'evil', cvLang: 'xx', extra: 1, versions: { en: {
    personal: { name: { a: 1 }, title: 'a‮b\u0000c', email: 'x'.repeat(999), unknown: 'y' },
    experience: Array(100).fill({ type: 'palace', startMonth: '13', startYear: '3000', current: 'yes' })
  } } }));
  const v = s.versions.en;
  assert.strictEqual(s.template, 'classic');
  assert.strictEqual(s.cvLang, 'en');
  assert.strictEqual(v.personal.name, '');
  assert.strictEqual(v.personal.title, 'abc');
  assert.strictEqual(v.personal.email.length, 200);
  assert.ok(!('unknown' in v.personal) && !('extra' in s));
  assert.strictEqual(v.experience.length, M.MAX_ITEMS);
  assert.deepStrictEqual([v.experience[0].type, v.experience[0].startMonth, v.experience[0].startYear, v.experience[0].current], ['', '', '', false]);
});

test('tips flag missing details and reversed dates', () => {
  assert.ok(M.checks(M.emptyState()).includes('noName'));
  assert.deepStrictEqual(M.checks(sample()), ['noNumbers']);
  const s = sample();
  s.versions.en.experience[0].endYear = '2010';
  s.versions.en.personal.email = 'nope';
  const c = M.checks(s);
  assert.ok(c.includes('badDates') && c.includes('badEmail'));
});
