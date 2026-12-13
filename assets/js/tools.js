(function () {
  'use strict';
  function ar() { return document.documentElement.dataset.lang === 'ar'; }
  function val(id) { return CASNum.field(document.getElementById(id)); }
  function show(id, en, a) { document.getElementById(id).textContent = ar() ? a : en; }
  var need = ['Enter valid values to see the result.', 'أدخل قيمًا صحيحة لعرض النتيجة.'];
  var f = function (n, d) { return n.toFixed(d === undefined ? 2 : d); };
  var calcs = {
    yield: function () {
      var ap = val('y-ap'), ep = val('y-ep'), price = val('y-price'), need_ = val('y-need');
      if (!(ap > 0 && ep > 0 && ep <= ap)) return show('y-out', need[0] + ' (EP ≤ AP)', need[1] + ' (الصالح ≤ المشترى)');
      var y = ep / ap, en = 'Yield ' + f(y * 100, 1) + '%', a = 'نسبة العائد ' + f(y * 100, 1) + '%';
      if (price >= 0) { en += ' · EP cost per kg ' + f(price / y); a += ' · تكلفة كجم الصالح ' + f(price / y); }
      if (need_ > 0) { en += ' · Buy ' + f(need_ / y, 0) + ' g'; a += ' · اشترِ ' + f(need_ / y, 0) + ' جم'; }
      show('y-out', en, a);
    },
    food: function () {
      var cost = val('c-cost'), price = val('c-price'), target = val('c-target'), parts = [[], []];
      if (cost >= 0 && price > 0) {
        parts[0].push('Food cost ' + f(cost / price * 100, 1) + '% · Contribution margin ' + f(price - cost));
        parts[1].push('نسبة تكلفة الطعام ' + f(cost / price * 100, 1) + '% · هامش المساهمة ' + f(price - cost));
      }
      if (cost >= 0 && target > 0 && target <= 100) {
        parts[0].push('Price for target (before tax and service) ' + f(cost / (target / 100)));
        parts[1].push('سعر البيع للنسبة المستهدفة (قبل الضريبة والخدمة) ' + f(cost / (target / 100)));
      }
      show('c-out', parts[0].join(' · ') || need[0], parts[1].join(' · ') || need[1]);
    },
    scale: function () {
      var from = val('s-from'), to = val('s-to'), lines = document.getElementById('s-list').value.split('\n');
      var out = document.getElementById('s-out'), warn = document.getElementById('s-warn');
      out.textContent = ''; warn.textContent = ''; warn.hidden = true;
      if (!(from > 0 && to > 0)) return show('s-out', need[0], need[1]);
      var k = to / from, L = ar() ? 1 : 0, total = 0, bad = [];
      function add(parent, text, cls) { var d = document.createElement('div'); d.dir = 'auto'; d.textContent = text; if (cls) d.className = cls; parent.appendChild(d); }
      add(out, (L ? 'معامل التوسيع ×' : 'Factor ×') + f(k, 3));
      lines.forEach(function (line, i) {
        if (!line.trim()) return;
        total++;
        var r = CASNum.parseLine(line);
        if (r.ok) return add(out, (r.before ? r.before + ': ' : '') + CASNum.format(r.qty * k) + (r.after ? ' ' + r.after : ''));
        var msg = (L ? 'السطر ' : 'Line ') + (i + 1) + ': ' + line.trim() + ' — ' + CASNum.REASONS[r.reason][L];
        bad.push(msg);
        add(out, '⚠ ' + (L ? 'لم تُحسب: ' : 'NOT SCALED: ') + line.trim(), 'unscaled');
      });
      if (!bad.length) return;
      warn.hidden = false;
      add(warn, L ? '⚠ تحذير: ' + bad.length + ' من ' + total + ' سطر لم يُحسب. صححه قبل الاستخدام.'
                  : '⚠ Warning: ' + bad.length + ' of ' + total + ' lines were not scaled. Correct them before use.');
      bad.forEach(function (m) { add(warn, m); });
    },
    temp: function () {
      var v = val('t-val'), u = document.getElementById('t-unit').value;
      if (isNaN(v)) return show('t-out', need[0], need[1]);
      var r = u === 'C' ? f(v * 9 / 5 + 32, 1) + ' °F' : f((v - 32) * 5 / 9, 1) + ' °C';
      show('t-out', r, r);
    }
  };
  function all() { Object.keys(calcs).forEach(function (k) { calcs[k](); }); }
  document.querySelectorAll('[data-calc]').forEach(function (box) {
    box.addEventListener('input', function () { calcs[box.dataset.calc](); });
  });
  document.addEventListener('langchange', all);
  all();
})();
