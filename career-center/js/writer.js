/* Offline writing helper. Rule based: it only rearranges or corrects what the chef typed.
   It never adds an employer, qualification, number or achievement, and it sends nothing anywhere. */
(function (root) {
  'use strict';

  var VERBS = {
    en: ['Led', 'Managed', 'Supervised', 'Trained', 'Developed', 'Introduced', 'Reduced', 'Improved', 'Increased', 'Organised', 'Standardised', 'Controlled', 'Prepared', 'Delivered'],
    ar: ['قيادة', 'إدارة', 'الإشراف على', 'تدريب', 'تطوير', 'استحداث', 'خفض', 'تحسين', 'زيادة', 'تنظيم', 'توحيد', 'ضبط', 'تحضير', 'تنفيذ']
  };

  var PAST = { managing: 'Managed', leading: 'Led', supervising: 'Supervised', preparing: 'Prepared', training: 'Trained', ordering: 'Ordered', controlling: 'Controlled', maintaining: 'Maintained', developing: 'Developed', creating: 'Created', organising: 'Organised', organizing: 'Organized', checking: 'Checked', planning: 'Planned', cooking: 'Cooked' };
  var ING = { prepare: 'preparing', train: 'training', manage: 'managing', cook: 'cooking', plate: 'plating', order: 'ordering', organise: 'organising', organize: 'organizing', develop: 'developing', create: 'creating', clean: 'cleaning', receive: 'receiving' };

  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  /* A stronger opening for an English line, or null when there is no safe rewrite. */
  function opening(line) {
    var m;
    if ((m = /^(?:i am |i was )?responsible for (\w+ing)\b/i.exec(line)) && PAST[m[1].toLowerCase()]) return PAST[m[1].toLowerCase()] + line.slice(m[0].length);
    if ((m = /^(?:i am |i was )?responsible for /i.exec(line))) return 'Oversaw ' + line.slice(m[0].length);
    if ((m = /^(?:i am |i was )?in charge of /i.exec(line))) return 'Oversaw ' + line.slice(m[0].length);
    if ((m = /^(?:i )?helped (?:to )?(\w+)\b/i.exec(line)) && ING[m[1].toLowerCase()]) return 'Assisted in ' + ING[m[1].toLowerCase()] + line.slice(m[0].length);
    if ((m = /^(?:i )?helped with /i.exec(line))) return 'Assisted with ' + line.slice(m[0].length);
    if ((m = /^(?:my )?duties (?:included|were) /i.exec(line))) return cap(line.slice(m[0].length));
    if ((m = /^i (?=[a-z]+(?:ed|led|ran)\b)/i.exec(line))) return cap(line.slice(m[0].length));
    return null;
  }

  var SPELL_EN = [
    [/\bhygene\b|\bhygine\b/gi, 'hygiene'], [/\brestaurent\b|\bresturant\b|\brestraunt\b/gi, 'restaurant'], [/\bcusine\b|\bcousine\b|\bcuisin\b/gi, 'cuisine'],
    [/\brecepie\b|\breceipe\b/gi, 'recipe'], [/\bmanagment\b|\bmangement\b/gi, 'management'], [/\bexperiance\b/gi, 'experience'], [/\bresponsable\b/gi, 'responsible'],
    [/\bmaintenence\b/gi, 'maintenance'], [/\binventroy\b/gi, 'inventory'], [/\bquallity\b|\bqualty\b/gi, 'quality'], [/\bsanitaion\b/gi, 'sanitation'],
    [/\bbanquiting\b|\bbanqueing\b/gi, 'banqueting'], [/\bmise en plase\b|\bmis en place\b/gi, 'mise en place'], [/\bmenue\b/gi, 'menu'], [/\bkitchin\b/gi, 'kitchen'],
    [/\b(head|sous) chief\b/gi, '$1 chef'], [/\bchief de\b/gi, 'chef de'], [/\ba la carte\b|\balacarte\b/gi, 'à la carte'], [/\bhaccp\b/gi, 'HACCP'], [/\bfifo\b/gi, 'FIFO']
  ];
  // Frequent hamza and spelling slips in kitchen CVs.
  var SPELL_AR = { 'اعداد': 'إعداد', 'ادارة': 'إدارة', 'الادارة': 'الإدارة', 'اشراف': 'إشراف', 'الاشراف': 'الإشراف', 'انتاج': 'إنتاج', 'الانتاج': 'الإنتاج', 'مسئول': 'مسؤول', 'مسئولية': 'مسؤولية', 'طهى': 'طهي', 'اطباق': 'أطباق', 'الاطباق': 'الأطباق', 'اقسام': 'أقسام', 'الاقسام': 'الأقسام', 'الاغذية': 'الأغذية', 'اغذية': 'أغذية', 'الاسعافات': 'الإسعافات' };

  function spelling(line, lang) {
    if (lang === 'ar') {
      return line.replace(/[\u0621-\u064A]+/g, function (w) {
        if (SPELL_AR.hasOwnProperty(w)) return SPELL_AR[w];
        var p = /^([وبل])(.+)$/.exec(w);
        return p && SPELL_AR.hasOwnProperty(p[2]) ? p[1] + SPELL_AR[p[2]] : w;
      });
    }
    var out = line;
    SPELL_EN.forEach(function (r) {
      out = out.replace(r[0], function (found) {
        var fixed = found.replace(new RegExp(r[0].source, 'i'), r[1]);
        return /^[A-Z][a-z]/.test(found) ? cap(fixed) : fixed;
      });
    });
    return out.replace(/\bi\b/g, 'I').replace(/ {2,}/g, ' ').replace(/ +([,.;:])/g, '$1');
  }

  /* Findings per line of a text. `fixed` is present only when a safe rewrite exists. */
  function review(text, lang) {
    var out = [];
    String(text).split('\n').forEach(function (raw, i) {
      var line = raw.replace(/^\s*[-•*▪–]\s*/, '').trim();
      if (!line) return;
      var fixed = spelling(line, lang), issues = [];
      if (fixed !== line) issues.push('spelling');
      if (lang !== 'ar') {
        var better = opening(fixed);
        if (better) { fixed = better; issues.push('opening'); }
        if (/^[a-z]/.test(fixed)) { fixed = cap(fixed); if (issues.indexOf('spelling') < 0) issues.push('capital'); }
      }
      if (line.split(/\s+/).length > 30) issues.push('long');
      if (!/[0-9٠-٩]/.test(line)) issues.push('number');
      if (issues.length) out.push({ index: i, line: line, fixed: fixed !== line ? fixed : null, issues: issues });
    });
    return out;
  }

  function applyLine(text, index, value) {
    var lines = String(text).split('\n');
    lines[index] = value;
    return lines.join('\n');
  }

  /* One achievement sentence from the chef's own answers. Returns '' until there is an action and a task. */
  function achievement(parts, lang) {
    var verb = (parts.verb || '').trim(), what = (parts.what || '').trim().replace(/[.،]+$/, ''), result = (parts.result || '').trim().replace(/[.،]+$/, '');
    if (!verb || !what) return '';
    var s = verb + ' ' + what;
    if (result) s += (lang === 'ar' ? '، ' : ', ') + result;
    return s + '.';
  }

  /* Whole years covered by the dated jobs; overlapping jobs are counted once. */
  function years(experience, now) {
    var spans = [];
    experience.forEach(function (e) {
      if (!e.startYear) return;
      var from = Number(e.startYear) * 12 + Number(e.startMonth || 1) - 1;
      var to = e.current ? now.getFullYear() * 12 + now.getMonth() : e.endYear ? Number(e.endYear) * 12 + Number(e.endMonth || 1) - 1 : 0;
      if (to > from) spans.push([from, to]);
    });
    spans.sort(function (a, b) { return a[0] - b[0]; });
    var total = 0, end = -Infinity;
    spans.forEach(function (s) {
      if (s[1] <= end) return;
      total += s[1] - Math.max(s[0], end); end = s[1];
    });
    return Math.floor(total / 12);
  }

  /* A summary draft built only from facts already in the CV. */
  function summary(v, lang, now) {
    var ar = lang === 'ar', title = v.personal.headline.trim() || v.personal.title.trim();
    var split = function (s) { return String(s).split(/[\n,،;؛]+/).map(function (x) { return x.trim(); }).filter(Boolean); };
    var list = function (a) { return a.join(ar ? '، ' : ', '); };
    var n = years(v.experience, now || new Date());
    var cuisines = split(v.skills.cuisines).slice(0, 4), strengths = split(v.skills.management).concat(split(v.skills.kitchen), split(v.skills.sections)).slice(0, 4);
    var out = [];
    if (ar) {
      var first = title || 'طاهٍ محترف';
      if (n >= 1) first += ' بخبرة ' + (n === 1 ? 'سنة واحدة' : n === 2 ? 'سنتين' : n <= 10 ? n + ' سنوات' : n + ' سنة') + ' في المطابخ الاحترافية';
      out.push(first + '.');
      if (cuisines.length) out.push('خبرة في: ' + list(cuisines) + '.');
      if (strengths.length) out.push('أبرز نقاط القوة: ' + list(strengths) + '.');
    } else {
      var head = title || 'Chef';
      if (n >= 1) head += ' with ' + n + (n === 1 ? ' year' : ' years') + ' of professional kitchen experience';
      out.push(head + '.');
      if (cuisines.length) out.push('Experienced in ' + list(cuisines) + ' cuisine.'.replace(' cuisine', cuisines.some(function (c) { return /cuisine$/i.test(c); }) ? '' : ' cuisine'));
      if (strengths.length) out.push('Key strengths: ' + list(strengths) + '.');
    }
    return out.length > 1 || n >= 1 ? out.join(' ') : '';
  }

  var api = { VERBS: VERBS, opening: opening, spelling: spelling, review: review, applyLine: applyLine, achievement: achievement, years: years, summary: summary };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CVWriter = api;
})(this);
