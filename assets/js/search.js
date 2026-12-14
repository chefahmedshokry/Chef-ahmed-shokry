(function () {
  'use strict';
  var input = document.getElementById('q'), list = document.getElementById('results'), count = document.getElementById('count');
  var box = input.closest('[role=search]'), root = document.documentElement, PAGE = 50, shown = PAGE, docs;
  var sections = JSON.parse(box.getAttribute('data-sections'));
  var TEXT = {
    en: { section: 'Section', type: 'Content type', allS: 'All sections', allT: 'All types', lesson: 'Lessons', chapter: 'Chapters', recipe: 'Recipes',
      results: 'Results: ', showing: ' · showing ', more: 'Show more', left: ' remaining', none: 'No results with these filters.', clear: 'Clear filters' },
    ar: { section: 'القسم', type: 'نوع المحتوى', allS: 'كل الأقسام', allT: 'كل الأنواع', lesson: 'الدروس', chapter: 'الفصول', recipe: 'الوصفات',
      results: 'عدد النتائج: ', showing: ' · المعروض ', more: 'عرض المزيد', left: ' متبقية', none: 'لا توجد نتائج بهذه التصفية.', clear: 'إلغاء التصفية' }
  };
  function el(tag, props) { var e = document.createElement(tag); Object.assign(e, props || {}); return e; }

  // Filters and the "show more" button are created here and appear only once there is something to filter.
  var filters = el('div', { className: 'filters', hidden: true });
  function select(id) {
    var wrap = el('div'), label = el('label', { htmlFor: id }), s = el('select', { id: id });
    wrap.append(label, s); filters.append(wrap);
    s.addEventListener('change', function () { shown = PAGE; run(); });
    return { label: label, s: s };
  }
  var bySection = select('f-section'), byType = select('f-type');
  var clear = el('button', { type: 'button', id: 'clear', hidden: true });
  var more = el('button', { type: 'button', id: 'more', hidden: true });
  function mount() { if (!filters.isConnected) { box.append(filters); list.after(clear, more); } }

  function options(control, current, all, items) {
    control.s.textContent = '';
    control.s.append(el('option', { value: '', textContent: all }));
    items.forEach(function (it) { control.s.append(el('option', { value: it[0], textContent: it[1] + ' (' + it[2] + ')' })); });
    control.s.value = current;
  }

  function run(focusAt) {
    var lang = root.dataset.lang, L = TEXT[lang], words = window.CASSearch.parse(input.value);
    var section = bySection.s.value, type = byType.s.value;
    list.textContent = ''; count.textContent = ''; more.hidden = clear.hidden = true;
    filters.hidden = !words.length;
    if (!words.length) return;
    mount();
    docs = docs || window.CASSearch.prepare(window.SEARCH_INDEX || [], sections);
    var found = window.CASSearch.match(docs, input.value);
    function inSection(p) { return !section || String(p.section) === section; }
    function inType(p) { return !type || p.type === type; }
    bySection.label.textContent = L.section; byType.label.textContent = L.type;
    // each menu counts what it would give with the other menu's choice
    options(bySection, section, L.allS, sections.map(function (s) {
      return [String(s[0]), ('0' + s[0]).slice(-2) + ' · ' + s[lang === 'ar' ? 2 : 1], found.filter(function (p) { return p.section === s[0] && inType(p); }).length];
    }));
    options(byType, type, L.allT, ['lesson', 'chapter', 'recipe'].map(function (k) {
      return [k, L[k], found.filter(function (p) { return p.type === k && inSection(p); }).length];
    }));
    var hits = found.filter(function (p) { return inSection(p) && inType(p); });
    var visible = Math.min(shown, hits.length);
    count.textContent = L.results + hits.length + (hits.length > visible ? L.showing + visible : '');
    if (!hits.length && found.length) count.textContent = L.none;
    clear.textContent = L.clear; clear.hidden = !(section || type);
    hits.slice(0, visible).forEach(function (hit) {
      var d = hit.d[lang], li = el('li'), a = el('a', { href: hit.d.url, textContent: d.title });
      var text = window.CASSearch.norm(d.text), at = -1;
      words[0].some(function (v) { at = text.indexOf(v); return at > -1; });
      var from = Math.max(0, at - 70);
      li.append(a, el('p', { textContent: d.section }), el('p', { textContent: (from ? '…' : '') + d.text.slice(from, from + 190) + '…' }));
      list.appendChild(li);
    });
    more.hidden = hits.length <= visible;
    more.textContent = L.more + ' (' + (hits.length - visible) + L.left + ')';
    if (typeof focusAt === 'number' && list.children[focusAt]) list.children[focusAt].querySelector('a').focus();
  }
  more.addEventListener('click', function () { var next = shown; shown += PAGE; run(next); });
  clear.addEventListener('click', function () { bySection.s.value = byType.s.value = ''; shown = PAGE; run(); bySection.s.focus(); });
  input.addEventListener('input', function () { shown = PAGE; run(); });
  document.addEventListener('langchange', function () { run(); });
  input.value = new URLSearchParams(location.search).get('q') || '';
  run();
})();
