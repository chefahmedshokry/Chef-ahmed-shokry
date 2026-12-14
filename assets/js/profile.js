/* Keeps image descriptions in the language being shown. */
(function () {
  'use strict';
  function alts() {
    var lang = document.documentElement.dataset.lang === 'ar' ? 'ar' : 'en';
    document.querySelectorAll('img[data-alt-en]').forEach(function (img) { img.alt = img.getAttribute('data-alt-' + lang); });
  }
  document.addEventListener('langchange', alts);
  alts();
})();
