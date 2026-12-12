(function () {
  'use strict';
  var input = document.getElementById('q'), list = document.getElementById('results'), count = document.getElementById('count');
  // Arabic-aware normalisation: ignore diacritics and unify alef / yaa / taa marbuta
  function norm(s) {
    return s.toLowerCase().normalize('NFD').replace(/[̀-ًͯ-ٰٟـ]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  }
  function run() {
    var lang = document.documentElement.dataset.lang, words = norm(input.value).split(/\s+/).filter(Boolean);
    list.textContent = ''; count.textContent = '';
    if (!words.length) return;
    var hits = [];
    (window.SEARCH_INDEX || []).forEach(function (d) {
      var all = norm(d.en.title + ' ' + d.en.text + ' ' + d.ar.title + ' ' + d.ar.text);
      if (!words.every(function (w) { return all.indexOf(w) > -1; })) return;
      var head = norm(d.en.title + ' ' + d.ar.title);
      hits.push({ d: d, score: words.filter(function (w) { return head.indexOf(w) > -1; }).length });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    count.textContent = (lang === 'ar' ? 'عدد النتائج: ' : 'Results: ') + hits.length;
    hits.slice(0, 50).forEach(function (h) {
      var d = h.d[lang], li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('p'), p = document.createElement('p');
      a.href = h.d.url; a.textContent = d.title;
      s.textContent = d.section;
      var at = norm(d.text).indexOf(words[0]), from = Math.max(0, at - 70);
      p.textContent = (from ? '…' : '') + d.text.slice(from, from + 190) + '…';
      li.append(a, s, p); list.appendChild(li);
    });
  }
  input.addEventListener('input', run);
  document.addEventListener('langchange', run);
  input.value = new URLSearchParams(location.search).get('q') || '';
  run();
})();
