/* Keeps one interface language across the Career Center and the main site.
   Order: ?lang= in the address, then the choice saved by the main site. Nothing new is stored. */
(function (root) {
  'use strict';
  function valid(v) { return v === 'ar' || v === 'en' ? v : null; }
  function saved() { try { return valid(localStorage.getItem('cas-lang')); } catch (e) { return null; } }
  function withLang(address, lang) {
    var url = new URL(address, location.href);
    url.searchParams.set('lang', lang);
    return url;
  }
  root.CareerLang = {
    initial: function (fallback) { return valid(new URLSearchParams(location.search).get('lang')) || saved() || fallback || 'en'; },
    // Carries the language to the next page through its links.
    links: function (lang) {
      document.querySelectorAll('a[href]').forEach(function (a) {
        var href = a.getAttribute('href');
        if (!/^([a-z]+:|#|\/\/)/i.test(href)) a.setAttribute('href', href.split('?')[0] + '?lang=' + lang);
      });
    },
    // Called when the visitor presses the language button.
    choose: function (lang) {
      if (saved()) { try { localStorage.setItem('cas-lang', lang); } catch (e) { /* storage blocked */ } }
      try { history.replaceState(null, '', withLang(location.href, lang)); } catch (e) { /* file preview */ }
      this.links(lang);
    }
  };
})(this);
