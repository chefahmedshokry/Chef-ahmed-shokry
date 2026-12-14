/* Screen logic. User text is only ever written with textContent / value, never as HTML. */
(function () {
  'use strict';
  var M = window.CVModel, TEXT = window.CVText;
  var KEY = 'chefCareerCenter.cv.v1';
  var $ = function (id) { return document.getElementById(id); };

  var params = new URLSearchParams(location.search);
  var ui = params.get('lang') === 'ar' || (!params.get('lang') && /^ar/i.test(navigator.language || '')) ? 'ar' : 'en';
  var state = M.emptyState();
  var saving = false, dirty = false;

  var restored = null;
  try { restored = M.parse(localStorage.getItem(KEY)); } catch (e) { /* storage blocked */ }
  if (restored) { state = restored; saving = true; }
  else state.cvLang = ui;

  function t(key) { return TEXT[ui][key]; }
  function version() { return state.versions[state.cvLang]; }

  function el(tag, attrs, children) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'value') n.value = attrs[k];
      else if (k === 'checked') n.checked = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (children || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }

  function status(key) { $('status').textContent = key ? t(key) : ''; $('status').setAttribute('data-key', key || ''); }

  function persist() {
    if (!saving) return;
    try { localStorage.setItem(KEY, JSON.stringify(state)); dirty = false; status('saved'); }
    catch (e) { saving = false; $('save').checked = false; status('saveFailed'); }
  }
  function changed() { dirty = true; renderPreview(); persist(); }

  /* ---------- form ---------- */
  var counter = 0;
  function field(label, value, onInput, opts) {
    opts = opts || {};
    var id = 'f' + (++counter);
    var input = opts.options
      ? el('select', { id: id }, opts.options.map(function (o) { return el('option', { value: o[0], text: o[1] }); }))
      : el(opts.rows ? 'textarea' : 'input', { id: id, dir: opts.ltr ? 'ltr' : 'auto', maxlength: opts.rows ? 3000 : 200 });
    if (!opts.options && !opts.rows) input.setAttribute('type', opts.type || 'text');
    if (opts.rows) input.setAttribute('rows', opts.rows);
    if (opts.list) input.setAttribute('list', opts.list);
    if (opts.numeric) input.setAttribute('inputmode', 'numeric');
    if (opts.name) input.setAttribute('data-name', opts.name);
    input.value = value;
    input.addEventListener(opts.options ? 'change' : 'input', function () { onInput(input.value); changed(); });
    return el('div', { class: 'field' + (opts.wide ? ' wide' : '') }, [
      el('label', { for: id, text: label }), input,
      opts.hint ? el('p', { class: 'hint', text: opts.hint }) : null
    ]);
  }

  function section(id, children) {
    var d = el('details', { id: 's-' + id }, [el('summary', { text: t('f_' + id) })].concat([el('div', { class: 'grid' }, children)]));
    d.open = open[id] !== false;
    d.addEventListener('toggle', function () { open[id] = d.open; });
    return d;
  }
  var open = { certifications: false, education: false, languages: false };

  function months() {
    return [['', '—']].concat(t('months').map(function (m, i) { return [String(i + 1), m]; }));
  }

  function itemFields(list, item) {
    function f(key, label, opts) {
      opts = opts || {}; opts.name = list + '.' + key;
      return field(label, item[key], function (v) { item[key] = v; }, opts);
    }
    if (list === 'experience') {
      var endM = f('endMonth', t('endMonth'), { options: months() });
      var endY = f('endYear', t('endYear'), { numeric: true, ltr: true });
      var box = el('input', { type: 'checkbox', 'data-name': 'experience.current', checked: item.current });
      var sync = function () { [endM, endY].forEach(function (w) { w.querySelector('input,select').disabled = item.current; }); };
      box.addEventListener('change', function () { item.current = box.checked; sync(); changed(); });
      sync();
      return [
        f('title', t('jobTitle'), { list: 'titles' }), f('employer', t('employer')),
        f('type', t('type'), { options: M.TYPES.map(function (k) { return [k, t('type_' + k)]; }) }), f('place', t('place')),
        f('startMonth', t('startMonth'), { options: months() }), f('startYear', t('startYear'), { numeric: true, ltr: true }),
        endM, endY,
        el('label', { class: 'check wide' }, [box, el('span', { text: t('current') })]),
        f('team', t('team'), { wide: true }),
        f('achievements', t('achievements'), { rows: 5, wide: true, hint: t('achievementsHint') })
      ];
    }
    if (list === 'certifications') return [f('name', t('certName')), f('issuer', t('issuer')), f('year', t('year'), { ltr: true })];
    if (list === 'education') return [f('qualification', t('qualification')), f('school', t('school')), f('year', t('year'), { ltr: true })];
    return [f('name', t('langName')), f('level', t('level'), { options: M.LEVELS.map(function (k) { return [k, t('level_' + k)]; }) })];
  }

  function repeatable(list) {
    var items = version()[list];
    var blocks = items.map(function (item, i) {
      var remove = el('button', { type: 'button', class: 'remove', text: t('remove'), 'aria-label': t('remove') + ' — ' + t('f_' + list) + ' ' + (i + 1) });
      remove.addEventListener('click', function () {
        var filled = Object.keys(item).some(function (k) { return item[k]; });
        if (filled && !confirm(t('removeAsk'))) return;
        items.splice(i, 1); renderForm(); changed();
      });
      return el('fieldset', { class: 'item wide' }, [el('legend', { text: t('entry') + ' ' + (i + 1) }),
        el('div', { class: 'grid' }, itemFields(list, item)), remove]);
    });
    var add = el('button', { type: 'button', class: 'add wide', id: 'add-' + list, text: '+ ' + t('add_' + list) });
    add.disabled = items.length >= M.MAX_ITEMS;
    add.addEventListener('click', function () {
      items.push(M.emptyItem(list)); open[list] = true; renderForm(); changed();
      var blocksNow = document.querySelectorAll('#s-' + list + ' .item');
      var first = blocksNow[blocksNow.length - 1].querySelector('input,select,textarea');
      if (first) first.focus();
    });
    return section(list, blocks.concat(add));
  }

  function skillsSection() {
    var v = version();
    return section('skills', [el('p', { class: 'hint wide', text: t('skillsHint') })].concat(M.SKILLS.map(function (k) {
      var wrap = field(t('skill_' + k), v.skills[k], function (x) { v.skills[k] = x; }, { rows: 2, wide: true, name: 'skills.' + k });
      var area = wrap.querySelector('textarea');
      // Suggestions follow the CV language, because that is the language being typed.
      var chips = el('div', { class: 'chips' }, TEXT[state.cvLang]['sug_' + k].map(function (s) {
        var b = el('button', { type: 'button', class: 'chip', text: '+ ' + s });
        b.addEventListener('click', function () {
          if (M.skillList(area.value).indexOf(s) >= 0) return;
          var sep = state.cvLang === 'ar' ? '، ' : ', ';
          area.value = area.value.trim() ? area.value.trim().replace(/[,،]+$/, '') + sep + s : s;
          v.skills[k] = area.value; changed();
        });
        return b;
      }));
      wrap.appendChild(chips);
      return wrap;
    })));
  }

  function renderForm() {
    var v = version(), form = $('form');
    counter = 0;
    form.textContent = '';
    var types = { email: 'email', phone: 'tel' };
    form.appendChild(section('personal', M.PERSONAL.map(function (k) {
      return field(t(k), v.personal[k], function (x) { v.personal[k] = x; },
        { type: types[k], ltr: k === 'email' || k === 'phone' || k === 'link', list: k === 'title' ? 'titles' : null, name: 'personal.' + k });
    })));
    form.appendChild(section('summary', [field(t('f_summary'), v.summary, function (x) { v.summary = x; },
      { rows: 5, wide: true, hint: t('summaryHint'), name: 'summary' })]));
    form.appendChild(repeatable('experience'));
    form.appendChild(skillsSection());
    ['certifications', 'education', 'languages'].forEach(function (l) { form.appendChild(repeatable(l)); });
    form.appendChild(el('datalist', { id: 'titles' }, TEXT[state.cvLang].titles.map(function (x) { return el('option', { value: x }); })));
  }

  /* ---------- preview ---------- */
  function outline() { return M.outline(state, TEXT[state.cvLang]); }

  function renderPreview() {
    var cv = outline(), box = $('cv');
    $('copyOther').disabled = M.isEmpty(state.versions[state.cvLang === 'ar' ? 'en' : 'ar']);
    box.textContent = '';
    box.className = 'cv tpl-' + state.template;
    box.lang = state.cvLang;
    box.dir = state.cvLang === 'ar' ? 'rtl' : 'ltr';
    var empty = !cv.name && !cv.title && !cv.contact.length && !cv.details.length && !cv.sections.length;
    if (empty) box.appendChild(el('p', { class: 'empty', text: TEXT[state.cvLang].emptyPreview }));
    else {
      var head = el('header', {}, [
        cv.name ? el('h1', { dir: 'auto', text: cv.name }) : null,
        cv.title ? el('p', { class: 'role', dir: 'auto', text: cv.title }) : null
      ]);
      if (cv.contact.length) {
        var line = el('p', { class: 'contact' });
        cv.contact.forEach(function (c, i) {
          if (i) line.appendChild(document.createTextNode(' | '));
          line.appendChild(el('bdi', { text: c }));
        });
        head.appendChild(line);
      }
      if (cv.details.length) head.appendChild(el('p', { class: 'contact', text: cv.details.join(' | ') }));
      box.appendChild(head);
      cv.sections.forEach(function (s) {
        var sec = el('section', { 'data-section': s.id }, [el('h2', { text: s.heading })]);
        if (s.paragraph) sec.appendChild(el('p', { class: 'para', dir: 'auto', text: s.paragraph }));
        (s.entries || []).forEach(function (e) {
          sec.appendChild(el('div', { class: 'entry' }, [
            el('h3', { dir: 'auto', text: e.title }),
            e.meta ? el('p', { class: 'meta', text: e.meta }) : null,
            e.dates ? el('p', { class: 'dates', text: e.dates }) : null,
            e.note ? el('p', { class: 'note', dir: 'auto', text: e.note }) : null,
            e.bullets.length ? el('ul', {}, e.bullets.map(function (b) { return el('li', {}, [el('bdi', { text: b })]); })) : null
          ]));
        });
        (s.groups || []).forEach(function (g) {
          sec.appendChild(el('p', { class: 'group' }, [el('strong', { text: g.label + ': ' }),
            document.createTextNode(g.items.join(state.cvLang === 'ar' ? '، ' : ', '))]));
        });
        if (s.items) sec.appendChild(el('ul', {}, s.items.map(function (i) { return el('li', { text: i }); })));
        box.appendChild(sec);
      });
    }
    var tips = $('tips'), found = M.checks(state);
    tips.textContent = '';
    (found.length ? found : ['allGood']).forEach(function (k) { tips.appendChild(el('li', { 'data-tip': k, text: t(k) })); });
  }

  /* ---------- page ---------- */
  function applyUi() {
    document.documentElement.lang = ui;
    document.documentElement.dir = ui === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-t]').forEach(function (n) { n.textContent = t(n.getAttribute('data-t')); });
    $('status').textContent = $('status').getAttribute('data-key') ? t($('status').getAttribute('data-key')) : '';
  }
  function renderAll() {
    applyUi();
    $('cvLang').value = state.cvLang;
    $('template').value = state.template;
    $('save').checked = saving;
    renderForm();
    renderPreview();
  }

  function download(name, type, content) {
    var url = URL.createObjectURL(new Blob([content], { type: type }));
    var a = el('a', { href: url, download: name });
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }
  function fileBase() {
    var n = version().personal.name.trim().replace(/[^\p{L}\p{N} _-]+/gu, '').replace(/\s+/g, '-').slice(0, 60);
    return (n ? n + '-' : '') + 'CV-' + state.cvLang;
  }

  $('uiLang').addEventListener('click', function () { ui = ui === 'ar' ? 'en' : 'ar'; renderAll(); });
  $('cvLang').addEventListener('change', function () { state.cvLang = this.value; renderForm(); renderPreview(); persist(); });
  $('template').addEventListener('change', function () { state.template = this.value; renderPreview(); persist(); });
  $('copyOther').addEventListener('click', function () {
    var other = state.cvLang === 'ar' ? 'en' : 'ar';
    if (M.isEmpty(state.versions[other])) return;
    if (!M.isEmpty(version()) && !confirm(t('copyAsk'))) return;
    state.versions[state.cvLang] = M.cleanVersion(state.versions[other]);
    renderForm(); changed();
  });
  $('save').addEventListener('change', function () {
    saving = this.checked;
    if (saving) persist();
    else {
      try { localStorage.removeItem(KEY); } catch (e) { /* storage blocked */ }
      dirty = !(M.isEmpty(state.versions.en) && M.isEmpty(state.versions.ar));
      status('notSaved');
    }
  });
  $('erase').addEventListener('click', function () {
    if (!confirm(t('eraseAsk'))) return;
    try { localStorage.removeItem(KEY); } catch (e) { /* storage blocked */ }
    var lang = state.cvLang;
    state = M.emptyState(); state.cvLang = lang; saving = false; dirty = false;
    status('notSaved'); renderAll();
  });
  $('export').addEventListener('click', function () {
    download(fileBase() + '-backup.json', 'application/json', JSON.stringify(state, null, 2));
    dirty = false;
  });
  $('import').addEventListener('click', function () { $('file').click(); });
  $('file').addEventListener('change', function () {
    var file = this.files[0], input = this;
    if (!file) return;
    var done = function (next) {
      input.value = '';
      if (!next) return status('importBad');
      var has = !(M.isEmpty(state.versions.en) && M.isEmpty(state.versions.ar));
      if (has && !confirm(t('importAsk'))) return;
      state = next; renderAll(); dirty = true; persist(); status('imported');
    };
    if (file.size > 1000000) return done(null);
    file.text().then(function (s) { done(M.parse(s)); }, function () { done(null); });
  });
  $('text').addEventListener('click', function () {
    download(fileBase() + '.txt', 'text/plain;charset=utf-8', '﻿' + M.toText(outline()));
  });
  $('print').addEventListener('click', function () {
    var before = document.title;
    document.title = fileBase();            // browsers use the title as the PDF file name
    window.addEventListener('afterprint', function () { document.title = before; }, { once: true });
    window.print();
  });
  function view(which) {
    document.querySelector('.work').setAttribute('data-view', which);
    $('showEdit').setAttribute('aria-pressed', String(which === 'edit'));
    $('showPreview').setAttribute('aria-pressed', String(which === 'preview'));
  }
  $('showEdit').addEventListener('click', function () { view('edit'); });
  $('showPreview').addEventListener('click', function () { view('preview'); });
  $('form').addEventListener('submit', function (e) { e.preventDefault(); });
  window.addEventListener('beforeunload', function (e) {
    if (dirty && !saving) { e.preventDefault(); e.returnValue = ''; }
  });

  renderAll();
  if (saving) status('saved');
})();
