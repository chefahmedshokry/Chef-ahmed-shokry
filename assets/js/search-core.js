// Search matching, shared by the search page and the tests (and reusable by a later app).
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.CASSearch = factory();
}(this, function () {
  'use strict';
  // ignore case, accents and Arabic diacritics; unify alef, yaa, taa marbuta and Arabic-Indic digits
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[̀-ًͯ-ٰٟـ]/g, '')
      .replace(/[آأإٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه')
      .replace(/ک/g, 'ك').replace(/ی/g, 'ي').replace(/ı/g, 'i')
      .replace(/[٠-٩۰-۹]/g, function (d) { return String(d.charCodeAt(0) & 15); })
      .replace(/['’`]/g, '').replace(/[-‐-–]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  // Spellings of the same word. A query using any one of them finds all of them.
  var ALIASES = [
    ['koshari', 'koshary', 'kushari', 'koshery', 'kosheri'], ['كشري', 'كشرى'],
    ['hummus', 'hommos', 'houmous', 'humous', 'hommus'],
    ['tahina', 'tahini', 'tehina'], ['tabbouleh', 'tabouleh', 'tabouli', 'tabbouli'],
    ['muhammara', 'mhammara', 'mouhamara'], ['musakhan', 'msakhan', 'mussakhan'],
    ['machboos', 'majboos', 'machbous', 'makbous', 'majbous'], ['مجبوس', 'مكبوس', 'مشبوس'],
    ['tagine', 'tajine'], ['طاجن', 'طاجين'], ['fasolada', 'fasoulada'], ['gazpacho', 'gaspacho'],
    ['bechamel', 'béchamel', 'besamel'], ['بشاميل', 'باشاميل', 'بيشاميل'],
    ['hollandaise', 'holandaise'], ['هولنديز', 'هولانديز'], ['mayonnaise', 'mayonaise'], ['مايونيز', 'ميونيز'],
    ['شوكولاته', 'شيكولاته'], ['مكرونه', 'معكرونه'], ['جيلاتين', 'جلاتين'], ['بارميزان', 'بارمزان'],
    ['yogurt', 'yoghurt', 'yoghourt'], ['flavour', 'flavor'], ['colour', 'color'], ['fibre', 'fiber'],
    ['sanitise', 'sanitize'], ['caramelise', 'caramelize'], ['organisation', 'organization'],
    ['gelatine', 'gelatin'], ['eggplant', 'aubergine'], ['zucchini', 'courgette'], ['coriander', 'cilantro'],
    ['shrimp', 'prawn'], ['جمبري', 'روبيان', 'قريدس'], ['chickpea', 'garbanzo'],
    ['sous vide', 'sousvide'], ['سو فيد', 'سوفيد'], ['haccp', 'هاسب', 'هاسيب']
  ].map(function (g) { return g.map(norm); });

  // Turns a query into terms; each term is a list of acceptable spellings.
  function parse(query) {
    var rest = ' ' + norm(query) + ' ', terms = [];
    ALIASES.forEach(function (group) {
      group.slice().sort(function (a, b) { return b.length - a.length; }).forEach(function (v) {
        ['', 'ال'].forEach(function (al) {
          if (al && !/[ء-ي]/.test(v)) return;
          var word = ' ' + al + v + ' ';
          while (rest.indexOf(word) > -1) { rest = rest.replace(word, ' '); terms.push([al + v].concat(group.filter(function (x) { return x !== al + v; }))); }
        });
      });
    });
    rest.split(' ').filter(Boolean).forEach(function (w) {
      // an Arabic word typed with the article also finds it without
      terms.push(w.length > 4 && w.indexOf('ال') === 0 ? [w, w.slice(2)] : [w]);
    });
    return terms;
  }
  function has(text, term) { return term.some(function (v) { return text.indexOf(v) > -1; }); }

  function type(url) {
    if (/^index\.html#lesson-/.test(url)) return 'lesson';
    return /#[a-z]{2,4}-\d{3}$/.test(url) ? 'recipe' : 'chapter';
  }

  function prepare(docs, sections) {
    var bySectionFile = {};
    sections.forEach(function (s) { s[3].forEach(function (f) { bySectionFile[f] = s[0]; }); });
    return docs.map(function (d) {
      return { d: d, type: type(d.url), section: bySectionFile[d.url.split('#')[0]],
        head: norm(d.en.title + ' ' + d.ar.title), all: norm(d.en.title + ' ' + d.en.text + ' ' + d.ar.title + ' ' + d.ar.text) };
    });
  }

  // All matches for a query, best first. Filtering is done by the caller so it can count each option.
  function match(prepared, query) {
    var terms = parse(query);
    if (!terms.length) return [];
    return prepared.filter(function (p) { return terms.every(function (t) { return has(p.all, t); }); })
      .map(function (p, i) { return { p: p, i: i, score: terms.filter(function (t) { return has(p.head, t); }).length }; })
      .sort(function (a, b) { return b.score - a.score || a.i - b.i; })
      .map(function (h) { return h.p; });
  }
  return { norm: norm, parse: parse, type: type, prepare: prepare, match: match, ALIASES: ALIASES };
}));
