(function () {
  'use strict';
  function isAr() { return document.documentElement.dataset.lang === 'ar'; }
  function num(el) { return CASNum.field(el); }
  function fx(n) { return isFinite(n) ? n.toFixed(2) : '—'; }

  // Editable forms: add row, print, CSV export, optional line calculations
  document.querySelectorAll('[data-sheet]').forEach(function (box) {
    var body = box.querySelector('tbody'), template = body.rows[0].cloneNode(true), kind = box.dataset.sheet;
    function calc() {
      if (kind !== 'costing') return;
      var total = 0, skipped = 0;
      Array.prototype.forEach.call(body.rows, function (r) {
        var i = r.querySelectorAll('input'), qty = num(i[1]), price = num(i[2]), y = num(i[3]);
        var cost = qty >= 0 && price >= 0 && y > 0 && y <= 100 ? qty / 1000 * price / (y / 100) : NaN;
        // a row with something typed that cannot be used is flagged, so the total is not read as complete
        if (!isFinite(cost) && (i[1].value + i[2].value).trim()) skipped++;
        r.querySelector('.calc').textContent = fx(cost);
        if (isFinite(cost)) total += cost;
      });
      var portions = num(box.querySelector('.portions'));
      box.querySelector('.total').textContent = fx(total) + (skipped ? (isAr() ? ' ⚠ ناقص: ' + skipped + ' بند لم يُحسب' : ' ⚠ incomplete: ' + skipped + ' row(s) not counted') : '');
      box.querySelector('.per').textContent = portions > 0 ? fx(total / portions) : '—';
    }
    box.addEventListener('input', calc);
    box.querySelector('.add').addEventListener('click', function () {
      var row = template.cloneNode(true);
      row.querySelectorAll('input').forEach(function (i) { i.value = ''; });
      body.appendChild(row); calc();
    });
    box.querySelector('.print-sheet').addEventListener('click', function () {
      document.body.classList.add('print-one'); box.classList.add('print-target'); window.print();
    });
    window.addEventListener('afterprint', function () {
      document.body.classList.remove('print-one'); box.classList.remove('print-target');
    });
    box.querySelector('.csv').addEventListener('click', function () {
      var lang = isAr() ? 'ar' : 'en';
      function cell(v) {
        if (/^[=@\t\r]/.test(v) || /^[+-](?![\d.]+$)/.test(v)) v = "'" + v;  // no spreadsheet formulas
        return '"' + v.replace(/"/g, '""') + '"';
      }
      var lines = [Array.prototype.map.call(box.querySelectorAll('thead th'), function (th) {
        var s = th.querySelector('[lang=' + lang + ']'); return cell((s || th).textContent);
      }).join(',')];
      Array.prototype.forEach.call(body.rows, function (r) {
        lines.push(Array.prototype.map.call(r.cells, function (td) {
          var i = td.querySelector('input'); return cell(i ? i.value : td.textContent);
        }).join(','));
      });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob(['﻿' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8' }));
      a.download = box.id + '.csv'; document.body.appendChild(a); a.click(); a.remove();
    });
    document.addEventListener('langchange', calc);
    calc();
  });

  // Menu engineering (Kasavana & Smith method)
  var menu = document.getElementById('menu-analysis');
  if (menu) {
    var rows = menu.querySelector('tbody'), tpl = rows.rows[0].cloneNode(true);
    var names = { s: ['Star', 'نجم'], h: ['Plowhorse', 'حصان العمل'], p: ['Puzzle', 'لغز'], d: ['Dog', 'ضعيف'] };
    var run = function () {
      var data = [], sold = 0, margin = 0, sales = 0, cost = 0;
      Array.prototype.forEach.call(rows.rows, function (r) {
        var i = r.querySelectorAll('input'), price = num(i[1]), c = num(i[2]), n = num(i[3]);
        r.querySelector('.cm').textContent = r.querySelector('.mix').textContent = r.querySelector('.class').textContent = '—';
        if (!(price > 0 && c >= 0 && n >= 0)) return;
        data.push({ r: r, cm: price - c, n: n }); sold += n; margin += (price - c) * n; sales += price * n; cost += c * n;
      });
      var out = menu.querySelector('output');
      if (data.length < 2 || sold === 0) { out.textContent = isAr() ? 'أدخل صنفين على الأقل بقيم صحيحة.' : 'Enter at least two items with valid values.'; return; }
      var avg = margin / sold, threshold = 0.7 / data.length;
      data.forEach(function (d) {
        var mix = d.n / sold, popular = mix >= threshold, high = d.cm >= avg;
        d.r.querySelector('.cm').textContent = fx(d.cm);
        d.r.querySelector('.mix').textContent = (mix * 100).toFixed(1) + '%';
        d.r.querySelector('.class').textContent = names[popular ? (high ? 's' : 'h') : (high ? 'p' : 'd')][isAr() ? 1 : 0];
      });
      out.textContent = isAr()
        ? 'متوسط هامش المساهمة المرجح: ' + fx(avg) + ' · حد الشعبية: ' + (threshold * 100).toFixed(1) + '% · نسبة تكلفة الطعام: ' + (cost / sales * 100).toFixed(1) + '%'
        : 'Weighted average contribution margin: ' + fx(avg) + ' · Popularity threshold: ' + (threshold * 100).toFixed(1) + '% · Food cost: ' + (cost / sales * 100).toFixed(1) + '%';
    };
    menu.addEventListener('input', run);
    menu.querySelector('.add').addEventListener('click', function () {
      var row = tpl.cloneNode(true); row.querySelectorAll('input').forEach(function (i) { i.value = ''; }); rows.appendChild(row); run();
    });
    document.addEventListener('langchange', run);
    run();
  }
})();
