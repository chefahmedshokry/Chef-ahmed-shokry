/* Screen logic. User text is only ever written with textContent / value, never as HTML. */
(function () {
  'use strict';
  var M = window.CVModel, TEXT = window.CVText, W = window.CVWriter, POS = window.CVPositions;
  var STEPS = ['start', 'personal', 'summary', 'experience', 'skills', 'credentials', 'extras', 'review'];
  var step = 0;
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
    if (!opts.options && !opts.ltr && !opts.numeric) { input.setAttribute('spellcheck', 'true'); input.setAttribute('lang', state.cvLang); }
    var error = opts.check ? el('p', { class: 'error', id: id + '-e', role: 'alert' }) : null;
    function validate() {
      if (!error) return;
      var bad = input.value.trim() && !opts.check[0](input.value);
      error.textContent = bad ? t(opts.check[1]) : '';
      input.setAttribute('aria-invalid', String(!!bad));
      input.setAttribute('aria-describedby', id + '-e');
    }
    if (!opts.local) input.addEventListener(opts.options ? 'change' : 'input', function () {
      onInput(input.value); changed();
      if (error && error.textContent) validate();
      refreshDates();
    });
    input.addEventListener('blur', validate);
    validate();
    return el('div', { class: 'field' + (opts.wide ? ' wide' : '') }, [
      el('label', { for: id, text: label }), input, error,
      opts.hint ? el('p', { class: 'hint', text: opts.hint }) : null
    ]);
  }

  function section(id, children) {
    var d = el('details', { id: 's-' + id }, [el('summary', { text: t('f_' + id) })].concat([el('div', { class: 'grid' }, children)]));
    d.open = open[id] !== false;
    d.addEventListener('toggle', function () { open[id] = d.open; });
    return d;
  }
  var open = { certifications: false, education: false, languages: false, awards: false, references: false };

  function refreshDates() {
    document.querySelectorAll('#s-experience .item').forEach(function (box, i) {
      var e = version().experience[i], out = box.querySelector('[data-error=dates]');
      if (e && out) out.textContent = M.endsEarly(e) ? t('fieldDates') : '';
    });
  }

  /* ---------- writing assistant ---------- */
  function reviewBox(getText, setText) {
    var out = el('div', { class: 'suggestions', 'aria-live': 'polite' });
    var run = el('button', { type: 'button', class: 'check-wording', text: t('check') });
    function show() {
      out.textContent = '';
      var found = W.review(getText(), state.cvLang);
      if (!found.length) { out.appendChild(el('p', { class: 'hint', text: t('checkOk') })); return; }
      found.forEach(function (s) {
        var row = el('div', { class: 'suggestion' }, [
          el('p', { dir: 'auto', class: 'was', text: s.line }),
          s.fixed ? el('p', { dir: 'auto', class: 'now', text: s.fixed }) : null,
          el('p', { class: 'hint', text: s.issues.map(function (k) { return t('iss_' + k); }).join(' ') })
        ]);
        if (s.fixed) {
          var apply = el('button', { type: 'button', class: 'apply', text: t('apply') });
          apply.addEventListener('click', function () { setText(W.applyLine(getText(), s.index, s.fixed)); changed(); show(); });
          row.appendChild(apply);
        }
        out.appendChild(row);
      });
    }
    run.addEventListener('click', show);
    return el('div', { class: 'wide' }, [run, out]);
  }

  function areaSetter(item, key, name, host) {
    return function (value) { item[key] = value; var a = host().querySelector('[data-name="' + name + '"]'); if (a) a.value = value; };
  }

  function assistant(item) {
    var box = el('details', { class: 'assistant wide' }, [el('summary', { text: t('writer') })]);
    var host = function () { return box.parentNode; };
    var parts = { verb: '', what: '', result: '' };
    var note = el('p', { class: 'error', role: 'alert' });
    var verb = field(t('verb'), '', function () {}, { options: [['', t('verb_')]].concat(W.VERBS[state.cvLang].map(function (v) { return [v, v]; })), name: 'builder.verb', local: true });
    var what = field(t('what'), '', function () {}, { name: 'builder.what', local: true });
    var result = field(t('result'), '', function () {}, { name: 'builder.result', local: true });
    var add = el('button', { type: 'button', class: 'add-line wide', text: t('addLine') });
    add.addEventListener('click', function () {
      parts.verb = verb.querySelector('select').value; parts.what = what.querySelector('input').value; parts.result = result.querySelector('input').value;
      var sentence = W.achievement(parts, state.cvLang);
      if (!sentence) { note.textContent = t('builderNeed'); return; }
      note.textContent = '';
      areaSetter(item, 'achievements', 'experience.achievements', host)((item.achievements.trim() ? item.achievements.replace(/\s+$/, '') + '\n' : '') + sentence);
      verb.querySelector('select').value = ''; what.querySelector('input').value = ''; result.querySelector('input').value = '';
      changed();
    });
    var inner = el('div', { class: 'grid' }, [el('p', { class: 'hint wide', text: t('writerNote') + ' ' + t('spellNote') })]);
    ['duties', 'achievements'].forEach(function (key) {
      var wrap = reviewBox(function () { return item[key]; }, areaSetter(item, key, 'experience.' + key, host));
      wrap.querySelector('button').textContent = t('check') + ' — ' + t(key).replace(/ \(.*/, '');
      wrap.querySelector('button').setAttribute('data-check', key);
      inner.appendChild(wrap);
    });
    inner.appendChild(el('h4', { class: 'wide', text: t('builder') }));
    [verb, what, result, add, note].forEach(function (n) { inner.appendChild(n); });
    box.appendChild(inner);
    return box;
  }

  function summaryAssistant() {
    var v = version();
    var area = function () { return document.querySelector('[data-name="summary"]'); };
    var out = el('div', { class: 'wide', 'aria-live': 'polite' });
    var draft = el('button', { type: 'button', id: 'draft', text: t('draftSummary') });
    draft.addEventListener('click', function () {
      out.textContent = '';
      var s = W.summary(v, state.cvLang, new Date());
      if (!s) { out.appendChild(el('p', { class: 'error', text: t('draftNone') })); return; }
      var use = el('button', { type: 'button', id: 'useDraft', text: t('useDraft') });
      use.addEventListener('click', function () {
        if (v.summary.trim() && !confirm(t('draftReplace'))) return;
        v.summary = s; area().value = s; out.textContent = ''; changed();
      });
      out.appendChild(el('p', { class: 'now', dir: 'auto', text: s }));
      out.appendChild(use);
    });
    var wording = reviewBox(function () { return v.summary; }, function (x) { v.summary = x; area().value = x; });
    return el('div', { class: 'assistant-box wide' }, [el('p', { class: 'hint', text: t('writerNote') }), draft, out, wording]);
  }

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
        el('p', { class: 'error wide', 'data-error': 'dates', role: 'alert', text: M.endsEarly(item) ? t('fieldDates') : '' }),
        f('team', t('team'), { wide: true }),
        f('duties', t('duties'), { rows: 4, wide: true }),
        f('achievements', t('achievements'), { rows: 4, wide: true, hint: t('achievementsHint') }),
        assistant(item)
      ];
    }
    if (list === 'certifications') return [f('name', t('certName')), f('issuer', t('issuer')), f('year', t('year'), { ltr: true })];
    if (list === 'education') return [f('qualification', t('qualification')), f('school', t('school')), f('year', t('year'), { ltr: true })];
    if (list === 'awards') return [f('name', t('awardName')), f('event', t('event')), f('year', t('year'), { ltr: true })];
    if (list === 'references') return [f('name', t('refName')), f('role', t('refRole')), f('contact', t('refContact'))];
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
      var extra = v.position ? POS.list[v.position].terms[state.cvLang][k] || [] : [];
      var terms = extra.concat(TEXT[state.cvLang]['sug_' + k].filter(function (x) { return extra.indexOf(x) < 0; }));
      var chips = el('div', { class: 'chips' }, terms.map(function (s) {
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

  function startStep() {
    var v = version();
    var pos = field(t('position'), v.position, function (x) {
      var before = v.position ? POS.list[v.position][state.cvLang] : '';
      v.position = x;
      if (x) {
        if (!v.personal.title.trim() || v.personal.title === before) v.personal.title = POS.list[x][state.cvLang];
        state.template = POS.list[x].template; $('template').value = state.template;
      }
      setTimeout(function () { renderForm(); renderPreview(); var s = document.querySelector('[data-name=position]'); if (s) s.focus(); }, 0);
    }, { options: [['', t('position_')]].concat(POS.ids.map(function (k) { return [k, POS.list[k][state.cvLang]]; })), name: 'position', hint: t('positionHint'), wide: true });
    return el('div', { class: 'panel grid' }, [pos]);
  }

  function renderForm() {
    var v = version(), form = $('form');
    counter = 0;
    form.textContent = '';
    var types = { email: 'email', phone: 'tel' };
    var checks = { email: [M.validEmail, 'fieldEmail'], phone: [M.validPhone, 'fieldPhone'] };
    var panes = {};
    STEPS.forEach(function (id) { panes[id] = el('div', { class: 'step', 'data-step': id }, [el('h2', { tabindex: '-1', text: t('step_' + id) })]); form.appendChild(panes[id]); });
    panes.start.appendChild(startStep());
    panes.personal.appendChild(section('personal', M.PERSONAL.map(function (k) {
      return field(t(k), v.personal[k], function (x) { v.personal[k] = x; },
        { type: types[k], ltr: k === 'email' || k === 'phone' || k === 'link', list: k === 'title' ? 'titles' : null, name: 'personal.' + k,
          check: checks[k], hint: k === 'headline' ? t('headlineHint') : null });
    })));
    panes.summary.appendChild(section('summary', [field(t('f_summary'), v.summary, function (x) { v.summary = x; },
      { rows: 6, wide: true, hint: t('summaryHint'), name: 'summary' }), summaryAssistant()]));
    panes.experience.appendChild(repeatable('experience'));
    panes.skills.appendChild(skillsSection());
    ['education', 'certifications', 'languages'].forEach(function (l) { panes.credentials.appendChild(repeatable(l)); });
    panes.extras.appendChild(repeatable('awards'));
    var refs = repeatable('references');
    var box = el('input', { type: 'checkbox', 'data-name': 'refsOnRequest', checked: v.refsOnRequest });
    box.addEventListener('change', function () { v.refsOnRequest = box.checked; changed(); });
    refs.querySelector('.grid').insertBefore(el('label', { class: 'check wide' }, [box, el('span', { text: t('refsOption') })]), refs.querySelector('.grid').firstChild);
    refs.querySelector('.grid').insertBefore(el('p', { class: 'hint wide', text: t('refsWarn') }), refs.querySelector('.grid').firstChild);
    panes.extras.appendChild(refs);
    var print = el('button', { type: 'button', class: 'primary', id: 'printReview', text: t('print') });
    print.addEventListener('click', function () { $('print').click(); });
    var see = el('button', { type: 'button', text: t('preview') });
    see.addEventListener('click', function () { view('preview'); });
    panes.review.appendChild(el('div', { class: 'panel' }, [el('h3', { text: t('f_tips') }), el('ul', { id: 'tips' }), el('div', { class: 'row' }, [print, see])]));
    var back = el('button', { type: 'button', id: 'prev', text: t('prev') });
    var next = el('button', { type: 'button', id: 'next', class: 'primary', text: t('next') });
    back.addEventListener('click', function () { go(step - 1, true); });
    next.addEventListener('click', function () { go(step + 1, true); });
    form.appendChild(el('div', { class: 'stepnav' }, [back, next]));
    form.appendChild(el('datalist', { id: 'titles' }, TEXT[state.cvLang].titles.map(function (x) { return el('option', { value: x }); })));
    go(step);
  }

  /* ---------- steps ---------- */
  function renderProgress() {
    var list = $('progress');
    list.textContent = '';
    STEPS.forEach(function (id, i) {
      var b = el('button', { type: 'button', 'data-go': id, text: (i + 1) + '. ' + t('step_' + id) });
      if (i === step) b.setAttribute('aria-current', 'step');
      b.addEventListener('click', function () { go(i, true); });
      list.appendChild(el('li', {}, [b]));
    });
    $('meter').max = STEPS.length; $('meter').value = step + 1;
    $('stepOf').textContent = t('stepOf').replace('{n}', step + 1).replace('{total}', STEPS.length);
  }
  function go(i, focus) {
    step = Math.max(0, Math.min(STEPS.length - 1, i));
    document.querySelectorAll('.step').forEach(function (p) { p.hidden = p.getAttribute('data-step') !== STEPS[step]; });
    $('prev').disabled = step === 0;
    $('next').hidden = step === STEPS.length - 1;
    renderProgress();
    if (focus) { view('edit'); document.querySelector('.step:not([hidden]) h2').focus({ preventScroll: false }); }
  }

  /* ---------- preview ---------- */
  function outline() { return M.outline(state, TEXT[state.cvLang]); }

  function bulletList(items) {
    return items.length ? el('ul', {}, items.map(function (b) { return el('li', {}, [el('bdi', { text: b })]); })) : null;
  }

  /* Printed footer with the name and page number. Browsers without page margin boxes simply omit it. */
  var footerRule = null;
  function pageFooter(name) {
    var sheet = document.querySelector('link[href="cv.css"]').sheet;
    if (!sheet) return;
    var safe = name.replace(/["\\\n\r]/g, ' ').slice(0, 80);
    try {
      if (footerRule !== null) sheet.deleteRule(footerRule);
      footerRule = sheet.insertRule('@page { @bottom-center { content: "' + (safe ? safe + '  ·  ' : '') + '\\2066 " counter(page) " / " counter(pages) "\\2069 "; font: 8pt "CV Arabic", Arial, sans-serif; color: #555; } }', sheet.cssRules.length);
    } catch (e) { footerRule = null; }
  }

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
      var two = state.template === 'twocolumn';
      var main = two ? el('div', { class: 'col-main' }) : box, side = two ? el('div', { class: 'col-side' }) : box;
      if (two) box.appendChild(el('div', { class: 'cols' }, [main, side]));
      cv.sections.forEach(function (s) {
        var sec = el('section', { 'data-section': s.id }, [el('h2', { text: s.heading })]);
        if (s.paragraph) sec.appendChild(el('p', { class: 'para', dir: 'auto', text: s.paragraph }));
        (s.entries || []).forEach(function (e) {
          sec.appendChild(el('div', { class: 'entry' }, [
            el('h3', { dir: 'auto', text: e.title }),
            e.meta ? el('p', { class: 'meta', text: e.meta }) : null,
            e.dates ? el('p', { class: 'dates', text: e.dates }) : null,
            e.note ? el('p', { class: 'note', dir: 'auto', text: e.note }) : null,
            bulletList(e.duties),
            e.bulletsLabel ? el('p', { class: 'sub', text: e.bulletsLabel }) : null,
            bulletList(e.bullets)
          ]));
        });
        (s.groups || []).forEach(function (g) {
          sec.appendChild(el('p', { class: 'group' }, [el('strong', { text: g.label + ': ' }),
            document.createTextNode(g.items.join(state.cvLang === 'ar' ? '، ' : ', '))]));
        });
        if (s.items) sec.appendChild(el('ul', {}, s.items.map(function (i) { return el('li', {}, [el('bdi', { text: i })]); })));
        (s.side ? side : main).appendChild(sec);
      });
    }
    $('tplNote').textContent = t('tplNote_' + state.template);
    pageFooter(cv.name);
    var tips = $('tips'), found = M.checks(state);
    if (!tips) return;
    tips.textContent = '';
    (found.length ? found : ['allGood']).forEach(function (k) { tips.appendChild(el('li', { 'data-tip': k, text: t(k) })); });
  }

  /* ---------- page ---------- */
  function applyUi() {
    document.documentElement.lang = ui;
    document.documentElement.dir = ui === 'ar' ? 'rtl' : 'ltr';
    document.querySelector('.progress').setAttribute('aria-label', t('steps'));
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

  $('importProfile').addEventListener('click', function () {
    var raw;
    try { raw = JSON.parse(localStorage.getItem('chefCareerCenter.professionalProfile.v1') || 'null'); }
    catch (e) { raw = null; }
    if (!raw || raw.app !== 'chef-career-profile' || raw.version !== 1 || !raw.profile) {
      alert(ui === 'ar'
        ? 'لم نعثر على ملف مهني محفوظ. افتح الملف المهني، فعّل «الحفظ على هذا الجهاز»، ثم أعد المحاولة.'
        : 'No saved professional profile was found. Open Professional Profile, enable “Save on this device”, then try again.');
      return;
    }
    var p = raw.profile, v = version();
    if (!confirm(ui === 'ar'
      ? 'سيتم نقل البيانات المتاحة إلى السيرة الحالية. لن تُستبدل الحقول الموجودة، وستُضاف الخبرات والشهادات الجديدة دون تكرار. هل تريد المتابعة؟'
      : 'Available details will be added to this CV. Existing fields will not be overwritten; new experience and credentials will be appended without duplicates. Continue?')) return;
    var changedAny = false;
    var personalMap = { name:'name', headline:'headline', email:'email', phone:'phone', location:'location', link:'link', nationality:'nationality', availability:'availability' };
    Object.keys(personalMap).forEach(function (source) {
      var target = personalMap[source], value = String(p[source] || '').trim();
      if (value && !String(v.personal[target] || '').trim()) { v.personal[target] = value; changedAny = true; }
    });
    if (p.headline && !v.personal.title) { v.personal.title = p.headline; changedAny = true; }
    if (p.summary && !v.summary.trim()) { v.summary = p.summary; changedAny = true; }
    var skillMap = { cuisines:'cuisines', kitchen:'kitchen', leadership:'management', safety:'safety' };
    Object.keys(skillMap).forEach(function (source) {
      var target = skillMap[source], value = String(p[source] || '').trim();
      if (value && !String(v.skills[target] || '').trim()) { v.skills[target] = value; changedAny = true; }
    });
    function lines(value) { return String(value || '').split(/\r?\n/).map(function (x) { return x.trim(); }).filter(Boolean); }
    function parts(line) { return line.split('|').map(function (x) { return x.trim(); }); }
    function addUnique(list, item) {
      var sig = JSON.stringify(item).toLowerCase();
      if (!v[list].some(function (old) { return JSON.stringify(old).toLowerCase() === sig; })) {
        v[list].push(item); changedAny = true;
      }
    }
    lines(p.experience).forEach(function (line) {
      var a = parts(line), item = M.emptyItem('experience'), dates;
      item.title = a[0] || ''; item.employer = a[1] || ''; item.place = a[2] || '';
      dates = (a[3] || '').match(/(?:19|20)\d{2}/g) || [];
      if (dates[0]) item.startYear = dates[0];
      if (dates[1]) item.endYear = dates[1];
      item.current = /present|current|now|حتى الآن|حالي/i.test(a[3] || '');
      if (a.length > 4) item.achievements = a.slice(4).join(' | ');
      addUnique('experience', item);
    });
    [['certifications','certifications',['name','issuer','year']],['education','education',['qualification','school','year']],['awards','awards',['name','event','year']]].forEach(function (spec) {
      lines(p[spec[0]]).forEach(function (line) {
        var a = parts(line), item = M.emptyItem(spec[0]);
        spec[2].forEach(function (k, i) { item[k] = a[i] || ''; });
        addUnique(spec[0], item);
      });
    });
    lines(p.languages).forEach(function (line) {
      var a = line.indexOf('|') >= 0 ? parts(line) : line.split(/\s+[—–-]\s+/).map(function (x) { return x.trim(); });
      var item = M.emptyItem('languages'), level = String(a[1] || '').toLowerCase();
      item.name = a[0] || '';
      if (/native|أم|الأم/.test(level)) item.level = 'native';
      else if (/fluent|طليق|متقدم/.test(level)) item.level = 'fluent';
      else if (/good|جيد/.test(level)) item.level = 'good';
      else if (/basic|أساسي|مبتدئ/.test(level)) item.level = 'basic';
      addUnique('languages', item);
    });
    state.versions[state.cvLang] = M.cleanVersion(v);
    if (!changedAny) {
      alert(ui === 'ar' ? 'لا توجد بيانات جديدة لإضافتها. قد تكون الحقول ممتلئة بالفعل.' : 'There is no new profile data to add. The CV may already contain these details.');
      return;
    }
    renderAll();
    changed();
    $('status').textContent = ui === 'ar'
      ? 'تم استيراد بيانات الملف المهني. راجع السيرة واحفظها إذا رغبت.'
      : 'Professional profile data imported. Review the CV and save it if you wish.';
  });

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
