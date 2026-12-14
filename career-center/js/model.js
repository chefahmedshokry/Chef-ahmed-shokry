/* CV data model: defaults, validation of imported or saved data, checks, and the CV outline.
   No DOM and no network, so it runs in the browser and in Node tests. */
(function (root) {
  'use strict';
  var VERSION = 1;
  var APP = 'chef-career-center';
  var TEMPLATES = ['executive', 'modern', 'classic', 'minimal', 'twocolumn'];
  var OLD_TEMPLATES = { accent: 'modern', compact: 'minimal' };   // names used by the first release
  var POS = typeof module !== 'undefined' && module.exports ? require('./positions.js') : root.CVPositions;
  var SIDE = ['skills', 'certifications', 'languages', 'awards'];  // narrow column of the two-column template
  var MAX_ITEMS = 30;
  var SHORT = 200, LONG = 3000;

  var PERSONAL = ['name', 'title', 'headline', 'email', 'phone', 'location', 'link', 'nationality', 'visa', 'availability'];
  var LISTS = {
    experience: ['title', 'employer', 'place', 'type', 'startMonth', 'startYear', 'endMonth', 'endYear', 'current', 'team', 'duties', 'achievements'],
    certifications: ['name', 'issuer', 'year'],
    education: ['qualification', 'school', 'year'],
    languages: ['name', 'level'],
    awards: ['name', 'event', 'year'],
    references: ['name', 'role', 'contact']
  };
  var SKILLS = ['cuisines', 'sections', 'kitchen', 'management', 'safety'];
  var TYPES = ['', 'hotel', 'restaurant', 'catering', 'other'];
  var LEVELS = ['', 'native', 'fluent', 'good', 'basic'];

  function str(v, max) {
    if (typeof v !== 'string' && typeof v !== 'number') return '';
    // Drop control characters and direction overrides that could disguise text.
    return String(v).replace(/[\u0000-\u0008\u000B-\u001F\u007F‪-‮]/g, '').slice(0, max || SHORT);
  }
  function obj(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }
  function oneOf(v, list) { return list.indexOf(v) >= 0 ? v : ''; }

  function emptyItem(list) {
    var o = {};
    LISTS[list].forEach(function (k) { o[k] = k === 'current' ? false : ''; });
    return o;
  }
  function emptyVersion() {
    var v = { position: '', personal: {}, summary: '', skills: {}, refsOnRequest: false };
    PERSONAL.forEach(function (k) { v.personal[k] = ''; });
    SKILLS.forEach(function (k) { v.skills[k] = ''; });
    Object.keys(LISTS).forEach(function (l) { v[l] = []; });
    return v;
  }
  function emptyState() {
    return { app: APP, version: VERSION, cvLang: 'en', template: 'classic', versions: { en: emptyVersion(), ar: emptyVersion() } };
  }

  function cleanItem(list, raw) {
    var src = obj(raw), o = emptyItem(list);
    LISTS[list].forEach(function (k) {
      if (k === 'current') o[k] = src[k] === true;
      else o[k] = str(src[k], k === 'achievements' || k === 'duties' ? LONG : SHORT);
    });
    if (list === 'experience') {
      o.type = oneOf(o.type, TYPES);
      ['startMonth', 'endMonth'].forEach(function (k) { if (!/^([1-9]|1[0-2])$/.test(o[k])) o[k] = ''; });
      ['startYear', 'endYear'].forEach(function (k) { if (!/^(19|20)\d\d$/.test(o[k])) o[k] = ''; });
    }
    if (list === 'languages') o.level = oneOf(o.level, LEVELS);
    return o;
  }
  function cleanVersion(raw) {
    var src = obj(raw), v = emptyVersion();
    PERSONAL.forEach(function (k) { v.personal[k] = str(obj(src.personal)[k]); });
    v.summary = str(src.summary, LONG);
    v.position = oneOf(src.position, POS.ids);
    v.refsOnRequest = src.refsOnRequest === true;
    SKILLS.forEach(function (k) { v.skills[k] = str(obj(src.skills)[k], LONG); });
    Object.keys(LISTS).forEach(function (l) {
      if (Array.isArray(src[l])) v[l] = src[l].slice(0, MAX_ITEMS).map(function (i) { return cleanItem(l, i); });
    });
    return v;
  }
  /* Returns a clean state, or null when the data is not a CV file this module wrote. */
  function clean(raw) {
    var src = obj(raw);
    if (src.app !== APP || src.version !== VERSION || !src.versions) return null;
    var s = emptyState();
    s.cvLang = src.cvLang === 'ar' ? 'ar' : 'en';
    var tpl = OLD_TEMPLATES.hasOwnProperty(src.template) ? OLD_TEMPLATES[src.template] : src.template;
    s.template = TEMPLATES.indexOf(tpl) >= 0 ? tpl : 'classic';
    s.versions.en = cleanVersion(obj(src.versions).en);
    s.versions.ar = cleanVersion(obj(src.versions).ar);
    return s;
  }
  function parse(text) {
    try { return clean(JSON.parse(text)); } catch (e) { return null; }
  }

  function isEmpty(v) { return JSON.stringify(cleanVersion(v)) === JSON.stringify(emptyVersion()); }

  function lines(text) {
    return String(text).split(/\r?\n/).map(function (l) { return l.replace(/^\s*[-•*▪–]\s*/, '').trim(); }).filter(Boolean);
  }
  function skillList(text) {
    return String(text).split(/[\n,،;؛]+/).map(function (s) { return s.trim(); }).filter(Boolean);
  }

  function dateValue(year, month) { return year ? Number(year) * 12 + Number(month || 0) : 0; }

  /* Newest first: current jobs, then by end date, then by start date. Undated entries keep their order at the end. */
  function sortExperience(list) {
    return list.map(function (e, i) { return [e, i]; }).sort(function (a, b) {
      var x = a[0], y = b[0];
      var ex = x.current ? 1e9 : dateValue(x.endYear, x.endMonth) || dateValue(x.startYear, x.startMonth);
      var ey = y.current ? 1e9 : dateValue(y.endYear, y.endMonth) || dateValue(y.startYear, y.startMonth);
      return (ey - ex) || (dateValue(y.startYear, y.startMonth) - dateValue(x.startYear, x.startMonth)) || (a[1] - b[1]);
    }).map(function (p) { return p[0]; });
  }

  function range(e, t) {
    function one(y, m) { return !y ? '' : (m ? t.months[Number(m) - 1] + ' ' : '') + y; }
    var from = one(e.startYear, e.startMonth);
    var to = e.current ? t.present : one(e.endYear, e.endMonth);
    return from && to ? from + ' – ' + to : from || to;
  }
  function join(parts) { return parts.filter(Boolean).join(' | '); }

  /* The CV as plain data. The preview, the print view and the text download all use this. */
  function outline(state, t) {
    var v = state.versions[state.cvLang], p = v.personal;
    var cv = {
      name: p.name.trim(),
      title: p.headline.trim() || p.title.trim(),
      contact: [p.email, p.phone, p.location, p.link].map(function (s) { return s.trim(); }).filter(Boolean),
      details: [['nationality', p.nationality], ['visa', p.visa], ['availability', p.availability]]
        .filter(function (d) { return d[1].trim(); }).map(function (d) { return t['cv_' + d[0]] + ': ' + d[1].trim(); }),
      sections: []
    };
    function add(id, data) { data.id = id; data.heading = t['h_' + id]; data.side = SIDE.indexOf(id) >= 0; cv.sections.push(data); }

    if (v.summary.trim()) add('summary', { paragraph: v.summary.trim() });

    var jobs = sortExperience(v.experience.filter(function (e) { return e.title || e.employer || e.duties || e.achievements; }));
    if (jobs.length) add('experience', { entries: jobs.map(function (e) {
      return {
        title: e.title.trim() || e.employer.trim(),
        meta: join([e.title ? e.employer.trim() : '', e.type ? t['type_' + e.type] : '', e.place.trim()]),
        dates: range(e, t),
        note: e.team.trim(),
        duties: lines(e.duties),
        bullets: lines(e.achievements),
        bulletsLabel: lines(e.duties).length && lines(e.achievements).length ? t.keyAchievements : ''
      };
    }) });

    var groups = SKILLS.map(function (k) { return { label: t['skill_' + k], items: skillList(v.skills[k]) }; })
      .filter(function (g) { return g.items.length; });
    if (groups.length) add('skills', { groups: groups });

    var certs = v.certifications.filter(function (c) { return c.name.trim(); });
    if (certs.length) add('certifications', { items: certs.map(function (c) { return join([c.name.trim(), c.issuer.trim(), c.year.trim()]); }) });

    var edu = v.education.filter(function (e) { return e.qualification.trim() || e.school.trim(); });
    if (edu.length) add('education', { items: edu.map(function (e) { return join([e.qualification.trim(), e.school.trim(), e.year.trim()]); }) });

    var langs = v.languages.filter(function (l) { return l.name.trim(); });
    if (langs.length) add('languages', { items: langs.map(function (l) { return join([l.name.trim(), l.level ? t['level_' + l.level] : '']); }) });

    var awards = v.awards.filter(function (a) { return a.name.trim(); });
    if (awards.length) add('awards', { items: awards.map(function (a) { return join([a.name.trim(), a.event.trim(), a.year.trim()]); }) });

    var refs = v.references.filter(function (r) { return r.name.trim(); });
    if (refs.length) add('references', { items: refs.map(function (r) { return join([r.name.trim(), r.role.trim(), r.contact.trim()]); }) });
    else if (v.refsOnRequest) add('references', { paragraph: t.refsOnRequest });

    var order = v.position ? POS.list[v.position].order : POS.defaultOrder;
    cv.sections.sort(function (a, b) { return order.indexOf(a.id) - order.indexOf(b.id); });
    return cv;
  }

  function toText(cv) {
    var out = [cv.name, cv.title, cv.contact.join(' | '), cv.details.join(' | ')].filter(Boolean);
    cv.sections.forEach(function (s) {
      out.push('', s.heading.toUpperCase());
      if (s.paragraph) out.push(s.paragraph);
      (s.entries || []).forEach(function (e) {
        out.push(e.title);
        [e.meta, e.dates, e.note].filter(Boolean).forEach(function (l) { out.push(l); });
        e.duties.forEach(function (b) { out.push('- ' + b); });
        if (e.bulletsLabel) out.push(e.bulletsLabel + ':');
        e.bullets.forEach(function (b) { out.push('- ' + b); });
        out.push('');
      });
      (s.groups || []).forEach(function (g) { out.push(g.label + ': ' + g.items.join(', ')); });
      (s.items || []).forEach(function (i) { out.push('- ' + i); });
    });
    return out.join('\n').replace(/\n{3,}/g, '\n\n').trim() + '\n';
  }

  function validEmail(s) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(s).trim()); }
  function validPhone(s) { var x = String(s).trim(); return /^\+?[0-9٠-٩ ()./-]+$/.test(x) && (x.match(/[0-9٠-٩]/g) || []).length >= 7; }
  function endsEarly(e) {
    if (e.current || !e.startYear || !e.endYear) return false;
    if (e.startYear !== e.endYear) return Number(e.startYear) > Number(e.endYear);
    return !!(e.startMonth && e.endMonth) && Number(e.startMonth) > Number(e.endMonth);
  }

  /* Writing tips. They are advice only and never block printing or saving. */
  function checks(state) {
    var v = state.versions[state.cvLang], p = v.personal, out = [];
    if (!p.name.trim()) out.push('noName');
    if (!p.email.trim() && !p.phone.trim()) out.push('noContact');
    if (p.email.trim() && !validEmail(p.email)) out.push('badEmail');
    if (p.phone.trim() && !validPhone(p.phone)) out.push('badPhone');
    if (!p.title.trim()) out.push('noTitle');
    if (!v.summary.trim()) out.push('noSummary');
    else if (v.summary.trim().length > 700) out.push('longSummary');
    if (!v.experience.length) out.push('noExperience');
    if (v.experience.some(function (e) { return (e.title || e.employer) && !e.startYear; })) out.push('noDates');
    if (v.experience.some(endsEarly)) out.push('badDates');
    if (v.experience.some(function (e) { return e.achievements.trim(); }) &&
        !v.experience.some(function (e) { return /[0-9٠-٩]/.test(e.achievements); })) out.push('noNumbers');
    return out;
  }

  var api = {
    VERSION: VERSION, APP: APP, TEMPLATES: TEMPLATES, PERSONAL: PERSONAL, LISTS: LISTS, SKILLS: SKILLS,
    TYPES: TYPES, LEVELS: LEVELS, MAX_ITEMS: MAX_ITEMS,
    emptyState: emptyState, emptyVersion: emptyVersion, emptyItem: emptyItem, clean: clean, parse: parse,
    cleanVersion: cleanVersion, isEmpty: isEmpty, lines: lines, skillList: skillList,
    sortExperience: sortExperience, validEmail: validEmail, validPhone: validPhone, endsEarly: endsEarly, outline: outline, toText: toText, checks: checks
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CVModel = api;
})(this);
