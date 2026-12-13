(function () {
  'use strict';
  var root = document.documentElement, btn = document.getElementById('langBtn');
  function stored() { try { return localStorage.getItem('cas-lang'); } catch (e) { return null; } }
  function setLang(l) {
    root.lang = l; root.dir = l === 'ar' ? 'rtl' : 'ltr'; root.dataset.lang = l;
    if (btn) btn.textContent = l === 'ar' ? 'English' : 'العربية';
    var title = document.body.getAttribute('data-title-' + l); if (title) document.title = title;
    try { localStorage.setItem('cas-lang', l); } catch (e) {}
    document.dispatchEvent(new CustomEvent('langchange', { detail: l }));
  }
  var q = new URLSearchParams(location.search).get('lang');
  setLang(q === 'ar' || q === 'en' ? q : (stored() === 'ar' ? 'ar' : 'en'));
  if (btn) btn.addEventListener('click', function () { setLang(root.dataset.lang === 'en' ? 'ar' : 'en'); });

  function num(n) { return Math.round(n * 100) / 100; }

  // Recipe cards: scaling and ingredient costing
  document.querySelectorAll('.recipe').forEach(function (card) {
    var factor = card.querySelector('.scale'), rows = card.querySelectorAll('tr[data-qty]');
    function update() {
      var f = CASNum.field(factor), total = 0, priced = 0, note = card.querySelector('.scalewarn');
      var empty = !factor.value.trim(), valid = f > 0;
      note.textContent = valid ? '' : (root.dataset.lang === 'ar'
        ? (empty ? 'أدخل معامل التوسيع. المعروض هو الكميات الأصلية.' : '⚠ معامل غير صالح: لم تُحسب الكميات.')
        : (empty ? 'Enter a scale factor. Original quantities are shown.' : '⚠ Invalid factor: quantities are not calculated.'));
      if (empty) f = 1; else if (!valid) f = NaN;
      rows.forEach(function (tr) {
        var qty = parseFloat(tr.dataset.qty) * f, price = CASNum.field(tr.querySelector('.price'));
        tr.querySelector('.qty').textContent = isNaN(qty) ? '—' : num(qty);
        var line = price >= 0 && qty > 0 ? qty / 1000 * price : NaN;
        tr.querySelector('.line').textContent = isNaN(line) ? '—' : line.toFixed(2);
        if (!isNaN(line)) { total += line; priced++; }
      });
      var y = parseFloat(card.dataset.yield) * f;
      card.querySelector('.yield').textContent = isNaN(y) ? '—' : num(y);
      card.querySelector('.total').textContent = priced ? total.toFixed(2) : '—';
      card.querySelector('.perlitre').textContent = priced && y ? (total / (y / 1000)).toFixed(2) : '—';
      card.querySelector('.priced').textContent = priced + ' / ' + rows.length;
    }
    factor.addEventListener('input', update);
    card.querySelectorAll('.price').forEach(function (i) { i.addEventListener('input', update); });
    document.addEventListener('langchange', update);
    var p = card.querySelector('.print-recipe');
    p.addEventListener('click', function () {
      document.body.classList.add('print-one'); card.classList.add('print-target'); window.print();
    });
    window.addEventListener('afterprint', function () {
      document.body.classList.remove('print-one'); card.classList.remove('print-target');
    });
    update();
  });

  // Knowledge quiz
  var quiz = document.getElementById('quiz');
  if (quiz) {
    quiz.addEventListener('submit', function (e) {
      e.preventDefault();
      var sets = quiz.querySelectorAll('fieldset'), score = 0;
      sets.forEach(function (fs) {
        var chosen = fs.querySelector('input:checked'), ok = chosen && chosen.value === fs.dataset.answer;
        if (ok) score++;
        fs.querySelector('.why').hidden = false;
        fs.querySelector('.mark').textContent = ok ? '✓' : '✗';
      });
      document.getElementById('score').textContent = score + ' / ' + sets.length;
    });
    quiz.addEventListener('reset', function () {
      quiz.querySelectorAll('.why').forEach(function (w) { w.hidden = true; });
      quiz.querySelectorAll('.mark').forEach(function (m) { m.textContent = ''; });
      document.getElementById('score').textContent = '';
    });
  }
})();
