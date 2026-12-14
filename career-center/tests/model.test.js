'use strict';
const test = require('node:test');
const assert = require('node:assert');
const M = require('../js/model.js');
const T = require('../js/i18n.js');
const P = require('../js/positions.js');
const W = require('../js/writer.js');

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
    ['noName', 'noContact', 'badEmail', 'badPhone', 'noTitle', 'noSummary', 'longSummary', 'noExperience', 'noDates', 'badDates', 'noNumbers', 'allGood']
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
  for (const part of ['Test Chef', 'chef@example.com', 'PROFESSIONAL EXPERIENCE', 'Demi', '- Second', 'Culinary specialisations: Egyptian, French, Italian'])
    assert.ok(text.includes(part), part);
});

test('export then import keeps both languages', () => {
  const s = sample();
  s.versions.ar.personal.name = 'طاهٍ تجريبي';
  s.template = 'minimal';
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
  assert.strictEqual(v.position, '');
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

test('data saved by the first release still opens, with its template mapped', () => {
  const old = { app: M.APP, version: 1, cvLang: 'en', template: 'compact', versions: { en: { personal: { name: 'Old User' }, skills: { kitchen: 'Sauces' },
    experience: [{ title: 'Commis', achievements: 'Did prep' }] }, ar: {} } };
  const s = M.parse(JSON.stringify(old));
  assert.strictEqual(s.template, 'minimal');
  assert.strictEqual(s.versions.en.personal.name, 'Old User');
  assert.strictEqual(s.versions.en.experience[0].achievements, 'Did prep');
  assert.strictEqual(s.versions.en.experience[0].duties, '');
});

test('nine positions: complete, in both languages, every section ordered once', () => {
  assert.strictEqual(P.ids.length, 9);
  const all = [...P.defaultOrder].sort();
  for (const id of P.ids) {
    const p = P.list[id];
    assert.ok(p.en && p.ar && M.TEMPLATES.includes(p.template), id);
    assert.deepStrictEqual([...p.order].sort(), all, id);
    for (const k of Object.keys(p.terms.en)) assert.ok(M.SKILLS.includes(k) && p.terms.ar[k].length, id + ' ' + k);
  }
});

test('position changes the section order but not the content', () => {
  const s = sample();
  const v = s.versions.en;
  v.education.push({ qualification: 'Diploma', school: 'School', year: '2014' });
  const order = () => M.outline(s, T.en).sections.map(x => x.id);
  v.position = 'executiveChef'; assert.deepStrictEqual(order(), ['summary', 'skills', 'experience', 'education']);
  v.position = 'commisChef'; assert.deepStrictEqual(order(), ['summary', 'education', 'experience', 'skills']);
});

test('awards, references, duties and headline reach the CV and the text file', () => {
  const s = sample();
  const v = s.versions.en;
  v.personal.headline = 'Kitchen leader';
  v.experience[0].duties = 'Ran the pass';
  v.awards.push({ name: 'Bronze medal', event: 'Salon Culinaire', year: '2025' });
  v.refsOnRequest = true;
  let text = M.toText(M.outline(s, T.en));
  for (const x of ['Kitchen leader', 'Ran the pass', 'Key achievements:', 'Bronze medal | Salon Culinaire | 2025', 'References available on request']) assert.ok(text.includes(x), x);
  v.references.push({ name: 'A Referee', role: 'Executive Chef', contact: 'ref@example.com' });
  text = M.toText(M.outline(s, T.en));
  assert.ok(text.includes('A Referee | Executive Chef | ref@example.com') && !text.includes('available on request'));
});

test('email, phone and date validation', () => {
  assert.ok(M.validEmail('a@b.co') && !M.validEmail('a@b'));
  assert.ok(M.validPhone('+971 55 000 0000') && M.validPhone('٠١٠٠١٢٣٤٥٦٧') && !M.validPhone('call me') && !M.validPhone('123'));
  assert.ok(M.endsEarly({ startYear: '2020', endYear: '2019' }) && !M.endsEarly({ startYear: '2020', endYear: '2019', current: true }));
});

test('writer: safe rewrites and spelling in English and Arabic', () => {
  const fix = x => (W.review(x, 'en')[0] || {}).fixed;
  assert.strictEqual(fix('responsible for training 4 commis'), 'Trained 4 commis');
  assert.strictEqual(fix('Responsible for the cold section'), 'Oversaw the cold section');
  assert.strictEqual(fix('helped prepare mezze for 200 guests'), 'Assisted in preparing mezze for 200 guests');
  assert.strictEqual(fix('Ran a la carte in a restaurent with haccp'), 'Ran à la carte in a restaurant with HACCP');
  assert.strictEqual(fix('Led 5 cooks as head chief'), 'Led 5 cooks as head chef');
  assert.strictEqual(fix('Led a team of 12'), null || undefined);
  assert.strictEqual(W.review('اعداد الاطباق وادارة 5 طهاة', 'ar')[0].fixed, 'إعداد الأطباق وإدارة 5 طهاة');
  assert.strictEqual(W.applyLine('a\nb\nc', 1, 'B'), 'a\nB\nc');
});

test('writer never invents facts', () => {
  const empty = M.emptyVersion();
  assert.strictEqual(W.summary(empty, 'en', new Date(2026, 11, 1)), '');
  assert.strictEqual(W.summary(empty, 'ar', new Date(2026, 11, 1)), '');
  assert.strictEqual(W.achievement({ verb: 'Reduced', what: '' }, 'en'), '');
  assert.strictEqual(W.achievement({ verb: 'Reduced', what: 'waste.', result: '' }, 'en'), 'Reduced waste.');
  const v = M.emptyVersion();
  v.personal.title = 'Sous Chef';
  v.experience.push(Object.assign(M.emptyItem('experience'), { startYear: '2016', startMonth: '1', endYear: '2020', endMonth: '1' }),
    Object.assign(M.emptyItem('experience'), { startYear: '2019', startMonth: '1', endYear: '2022', endMonth: '1' }));
  v.skills.cuisines = 'Egyptian';
  assert.strictEqual(W.years(v.experience, new Date()), 6);
  assert.strictEqual(W.summary(v, 'en', new Date(2026, 11, 1)), 'Sous Chef with 6 years of professional kitchen experience. Experienced in Egyptian cuisine.');
});

test('form hints such as (optional) are never printed in the CV', () => {
  for (const lang of ['en', 'ar']) {
    const s = M.emptyState(); s.cvLang = lang;
    Object.assign(s.versions[lang].personal, { nationality: 'x', visa: 'y', availability: 'z' });
    const cv = M.outline(s, T[lang]);
    assert.strictEqual(cv.details.length, 3);
    assert.ok(!/optional|اختياري/.test(cv.details.join()));
  }
});
